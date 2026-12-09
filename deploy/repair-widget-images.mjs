import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
const root=process.argv[2];
if(!root) throw Error('Specify internal build data root');
const placeholder='iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mP8/x8AAwMCAO+jRZkAAAAASUVORK5CYII=';
const changes=[];
function visit(obj,file,key='') {
 if(Array.isArray(obj)) {obj.forEach((v,i)=>visit(v,file,key+'/'+i));return;}
 if(!obj || typeof obj!=='object') return;
 if(obj.type==='IMAGE' && typeof obj.data==='string') {
  const raw=obj.data;const normalized=raw.replace(/=+$/,'');
  const decoded=Buffer.from(raw,'base64');
  if(!/^[A-Za-z0-9+/]*={0,2}$/.test(raw) || normalized.length%4===1 || decoded.toString('base64').replace(/=+$/,'')!==normalized) {
   changes.push({file,key,reason:'invalid base64',originalSha256:crypto.createHash('sha256').update(raw).digest('hex')});
   obj.data=placeholder;
  }
 }
 for(const [k,v] of Object.entries(obj))visit(v,file,key+'/'+k);
}
function scan(dir) {
 for(const entry of fs.readdirSync(dir,{withFileTypes:true})) {
  const f=path.join(dir,entry.name);
  if(entry.isDirectory())scan(f);
  else if(f.endsWith('.json')) {
   let obj;try{obj=JSON.parse(fs.readFileSync(f,'utf8'));}catch{continue;}
   const n=changes.length;visit(obj,path.relative(root,f));
   if(changes.length!==n){fs.copyFileSync(f,f+'.before-image-repair');fs.writeFileSync(f,JSON.stringify(obj,null,2)+'\n');}
  }
 }
}
scan(root);console.log(JSON.stringify({scope:root,changes},null,2));
