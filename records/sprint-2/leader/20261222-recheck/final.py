import requests as r,json,subprocess,os,sys,threading,concurrent.futures as cf
from pathlib import Path
root=Path('../../s2-rc537762a').resolve()
sys.path.insert(0,str(root))
from app.deliverable.productservices.simulation.reference import reference_values
base='http://127.0.0.1:28343'
a=json.loads((root/'deploy/.local/leader-accounts.json').read_text())
def login(k):
 v=a[k];t=r.post(base+'/api/auth/login',json={'username':v['email'],'password':v['password']},timeout=15)
 assert t.status_code==200,(k,t.status_code)
 return t.json()['token']
tokens=[login(k) for k in ['engineer','same','other']]
env=dict(os.environ,SIM_CORE_URL=base,PYTHONPATH=str(root),SIM_ENGINEER_TOKEN=tokens[0],SIM_ENGINEER_TOKEN_B=tokens[1],SIM_ENGINEER_TOKEN_C=tokens[2])
x=subprocess.run([sys.executable,'-B','tests/e2e/verify_t2_contract.py'],env=env)
print('script exit',x.returncode);assert x.returncode==0
def api(url,data=None,k=0):
 t=r.request('GET' if data is None else 'POST',base+'/api/simulation/'+url,headers={'Authorization':'Bearer '+tokens[k],'Content-Type':'application/json'},data=data,timeout=20)
 return t.status_code,t.json()
def page(n=0):
 c,j=api('history?page=%d&pageSize=100'%n);assert c==200;return j
def send(f):
 b='{"caseId":"two-bus-20kv-v1"'+('' if f=='omit' else ',"loadFactor":'+('1e309' if f=='overflow' else json.dumps(f)))+'}'
 return api('run',b)
def check(f,p):
 c,j=p
 if f!='omit' and (type(f) not in (int,float) or not .5<=f<=1.5):
  print(f,c,j['error']['code']);assert c==400 and j['error']['code']=='INVALID_INPUT';return
 f=1 if f=='omit' else f
 assert c==200 and j['converged'] and j['loadFactor']==f
 ref=reference_values(f)
 for k,col,tol in [('buses','voltagePu',1e-8),('lines','loadingPercent',1e-5)]:
  assert len(j[k])==len(ref[k]) and {v['id'] for v in j[k]}==set(ref[k])
  for v in j[k]:assert abs(v[col]-ref[k][v['id']])<=tol
 c,d=api('history/'+j['runId']);assert c==200 and d['status']=='SUCCESS' and d['createdAt'] and d['loadFactor']==f and d['result']==j
 print(f,j['runId'],j['buses'],j['lines']);return j['runId']
for n,fs in enumerate([['omit'],[1.5],[1.51],[.5],[.49],['1.0'],[True],[None],['overflow'],[1.51,1],[1,1.51,.75],[1,1],[.6,1,1.4],[1.25],[.75],[1]],1):
 print('Y-R-%02d'%n)
 before=page();ids=[]
 if n==13:
  gate=threading.Barrier(3)
  with cf.ThreadPoolExecutor(3) as pool:out=list(pool.map(lambda f:(gate.wait(),send(f))[1],fs))
 for i,f in enumerate(fs):
  uid=check(f,out[i] if n==13 else send(f))
  if uid:ids.append(uid)
  if n!=13:assert page()['totalElements']==before['totalElements']+len(ids)
 after=page();assert after['totalElements']==before['totalElements']+len(ids) and len(set(ids))==len(ids) and {v['runId'] for v in after['data'][:len(ids)]}==set(ids)
 print('PASS API',before['totalElements'],after['totalElements'])
p=page();rows=sum([page(i)['data'] for i in range(p['totalPages'])],[])
from datetime import datetime
keys=[(datetime.fromisoformat(v['createdAt'].replace('Z','+00:00')),v['runId']) for v in rows]
assert len(keys)==len(set(k[1] for k in keys))==p['totalElements'] and keys==sorted(keys,reverse=True)
assert not page(p['totalPages'])['data']
print('PASS paging',len(keys),keys[0],keys[-1],'same timestamp pairs',len(keys)-len(set(k[0] for k in keys)))
