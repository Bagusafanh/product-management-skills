import http from 'node:http';
import {readFile,stat} from 'node:fs/promises';
import {resolve,sep,extname} from 'node:path';
import {fileURLToPath} from 'node:url';
import {root,loadConfig} from './config.mjs';
const production=process.argv.includes('--production');
if(!production)await loadConfig();
const base=fileURLToPath(new URL(production?'dist/':'',root));
if(production)await stat(resolve(base,'index.html')).catch(()=>{throw Error('Run npm run build before npm run preview.');});
const types={'.html':'text/html; charset=utf-8','.js':'text/javascript; charset=utf-8','.css':'text/css; charset=utf-8','.json':'application/json; charset=utf-8','.svg':'image/svg+xml','.png':'image/png','.jpg':'image/jpeg','.woff2':'font/woff2'};
const server=http.createServer(async(req,res)=>{
 const headers={'Cache-Control':'no-store','X-Content-Type-Options':'nosniff'};
 if(!['GET','HEAD'].includes(req.method)){res.writeHead(405,{...headers,Allow:'GET, HEAD'}).end();return;}
 try{
  let path=decodeURIComponent(new URL(req.url,'http://localhost').pathname);
  if(!production){
   if(path==='/')path='/tooling/index.html';
   if(!path.startsWith('/prototype/')&&!path.startsWith('/tooling/')&&!['/project.config.json','/changelog.json'].includes(path)){res.writeHead(404,headers).end('Not found');return;}
  }
  if(path.endsWith('/'))path+='index.html';
  const file=resolve(base,'.'+path);
  if(!file.startsWith(base.endsWith(sep)?base:base+sep)||path.split('/').some(part=>part.startsWith('.'))){res.writeHead(404,headers).end('Not found');return;}
  const body=await readFile(file);res.writeHead(200,{...headers,'Content-Type':types[extname(file)]||'application/octet-stream'}).end(req.method==='HEAD'?undefined:body);
 }catch{res.writeHead(404,headers).end('Not found');}
});
server.listen(process.env.PORT===undefined?(production?4181:4180):Number(process.env.PORT),'127.0.0.1',()=>console.log(`${production?'Deployment preview':'Local presentation'}: http://127.0.0.1:${server.address().port}`));
