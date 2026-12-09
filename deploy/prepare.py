"""Generate local-only configuration; never print credentials."""
import argparse, secrets, re, json
from pathlib import Path
from urllib.parse import urlsplit
from xml.etree.ElementTree import Element, SubElement, tostring

def prepare(repo, proxy=None, database="sconnect"):
    if not re.fullmatch(r"[a-z][a-z0-9_]{0,62}", database):
        raise ValueError("Invalid PostgreSQL database name")
    local=repo/"deploy/.local"; local.mkdir(parents=True,exist_ok=True)
    account=repo/"app/script/xaccount"
    if not account.exists():
        text=(account.parent/"xaccount.example").read_text(encoding="utf-8")
        values={"SC_ADMIN_EMAIL":"admin@sconnect.local", "SC_ADMIN_PASSWORD":secrets.token_hex(16),
                "SC_TENANT_ADMIN_PASSWORD":secrets.token_hex(16),"SC_CUSTOMER_USER_PASSWORD":secrets.token_hex(16),
                "INFRA_PG_PASSWORD":secrets.token_hex(16)}
        for k,v in values.items(): text=re.sub(r"^"+k+r"=$", k+"="+v,text,flags=re.M)
        account.write_bytes(text.encode("utf-8"))
    core=local/"core.env"
    if not core.exists():
        values={}
        for line in account.read_text(encoding="utf-8").splitlines():
            if line and not line.startswith("#") and "=" in line:
                k,v=line.split("=",1); values[k]=v
        values.update(INFRA_DB_HOST="postgres",INFRA_PG_PORT="5432",INFRA_PG_DB=database,
            INFRA_PG_EVENTS_DB="sconnect_events",INFRA_CASSANDRA_HOST="cassandra",INFRA_CASSANDRA_PORT="9042",
            INFRA_KAFKA_HOSTS="kafka-1:29092,kafka-2:29092,kafka-3:29092",INFRA_ZOOKEEPER_HOST="zookeeper",
            INFRA_ZOOKEEPER_PORT="2181",INFRA_REDIS_HOST="redis",INFRA_REDIS_PORT="6379",CORE_HTTP_PORT="28280",
            CACHE_KEY_PREFIX=database+":")
        pattern=re.compile(r"\$\{([A-Za-z_][A-Za-z0-9_]*):-([^${}]*)\}")
        for line in (repo/"app/script/deploy/env/core.env").read_text(encoding="utf-8").splitlines():
            if not line or line.startswith("#") or "=" not in line: continue
            k,v=line.split("=",1)
            for _ in range(10):
                new=pattern.sub(lambda m:values.get(m[1]) or m[2],v)
                if new==v: break
                v=new
            if "${" in v: raise ValueError("Unresolved setting: "+k)
            values[k]=v
        core.write_bytes("".join(k+"="+v+"\n" for k,v in values.items()).encode("utf-8"))
    settings=local/"maven-settings.xml"
    if proxy is not None or not settings.exists():
        root=Element("settings",xmlns="http://maven.apache.org/SETTINGS/1.2.0")
        if proxy:
            url=urlsplit(proxy)
            if url.scheme!="http" or not url.hostname or not url.port or url.username:
                raise ValueError("Use http://host:port without credentials")
            host="host.docker.internal" if url.hostname in ("localhost","127.0.0.1") else url.hostname
            proxies=SubElement(root,"proxies")
            for protocol in ("http","https"):
                row=SubElement(proxies,"proxy")
                for k,v in dict(id="local-"+protocol,active="true",protocol=protocol,host=host,port=str(url.port),nonProxyHosts="localhost|127.*").items():
                    SubElement(row,k).text=v
        settings.write_bytes(tostring(root,encoding="utf-8",xml_declaration=True))
    return local

if __name__=="__main__":
    ap=argparse.ArgumentParser();ap.add_argument("--repo",type=Path,default=Path(__file__).resolve().parents[1]);ap.add_argument("--proxy-url");ap.add_argument("--database",default="sconnect")
    a=ap.parse_args();prepare(a.repo.resolve(),a.proxy_url,a.database)
    print("Local configuration prepared; existing credentials and core.env preserved.")
