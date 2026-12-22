s=open('verify.py').read()
exec(s[:s.index('x=subprocess')]+s[s.index('def api'):s.index('def send')]+s[s.index('p=page();rows'):s.index('assert len(keys)')])
from datetime import datetime
print(len(keys),len(set(keys)),len(set(i[1] for i in keys)),p['totalElements'])
print([(a,b) for a,b in zip(keys,keys[1:]) if a<b][:3])
norm=[(datetime.fromisoformat(t.replace('Z','+00:00')),uid) for t,uid in keys]
print('timestamp ties',len(norm)-len(set(t for t,_ in norm)), 'inversions',[(a,b) for a,b in zip(norm,norm[1:]) if a<b][:3])
print(keys[0],keys[-1],len(page(p['totalPages'])['data']))
