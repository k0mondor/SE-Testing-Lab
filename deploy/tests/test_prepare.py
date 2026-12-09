import importlib.util
import tempfile
import unittest
from pathlib import Path
from xml.etree import ElementTree as ET

source=Path(__file__).resolve().parents[1]/"prepare.py"
spec=importlib.util.spec_from_file_location("prepare",source)
module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)

class PrepareTests(unittest.TestCase):
    def fixture(self, root):
        script=root/"app/script";(script/"deploy/env").mkdir(parents=True)
        (script/"xaccount.example").write_text("SC_ADMIN_EMAIL=\nSC_ADMIN_PASSWORD=\nSC_TENANT_ADMIN_PASSWORD=\nSC_CUSTOMER_USER_PASSWORD=\nINFRA_PG_USER=postgres\nINFRA_PG_PASSWORD=\nINFRA_PG_DB=sconnect\n")
        (script/"deploy/env/core.env").write_text("SPRING_DATASOURCE_URL=jdbc:postgresql://${INFRA_DB_HOST:-localhost}:${INFRA_PG_PORT:-5432}/${INFRA_PG_DB:-sconnect}\nCACHE_TYPE=redis\n")
    def test_fresh_local_configuration_uses_lf_and_random_secret(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);self.fixture(root);module.prepare(root,"http://127.0.0.1:7897","testdb")
            env=(root/"deploy/.local/core.env").read_bytes()
            self.assertNotIn(b"\r",env);self.assertIn(b"postgres:5432/testdb",env)
            self.assertNotIn(b"SC_ADMIN_PASSWORD=\n",env)
            xml=ET.parse(root/"deploy/.local/maven-settings.xml")
            self.assertIn("host.docker.internal",ET.tostring(xml.getroot()).decode())
    def test_repeat_preserves_credentials_and_core_environment(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);self.fixture(root);module.prepare(root)
            paths=[root/"app/script/xaccount",root/"deploy/.local/core.env"]
            before=[p.read_bytes() for p in paths];module.prepare(root,database="otherdb")
            self.assertEqual(before,[p.read_bytes() for p in paths])
    def test_database_injection_is_rejected(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);self.fixture(root)
            with self.assertRaises(ValueError):module.prepare(root,database="db;DROP DATABASE x")
    def test_authenticated_proxy_is_rejected(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);self.fixture(root)
            with self.assertRaises(ValueError):module.prepare(root,"http://user:secret@localhost:7897")

if __name__=="__main__":unittest.main()
