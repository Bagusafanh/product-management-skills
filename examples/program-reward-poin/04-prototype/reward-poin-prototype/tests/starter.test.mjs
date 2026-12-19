import {test} from 'node:test';
import assert from 'node:assert/strict';
import {spawn} from 'node:child_process';
import {readFile,readdir} from 'node:fs/promises';
import {fileURLToPath} from 'node:url';
import {root,validate,loadConfig} from '../scripts/config.mjs';
const cwd=fileURLToPath(root);
function command(file,args=[]){return new Promise((resolve,reject)=>{const child=spawn(process.execPath,[file,...args],{cwd});let output='';child.stdout.on('data',s=>output+=s);child.stderr.on('data',s=>output+=s);child.on('error',reject);child.on('exit',code=>code===0?resolve(output):reject(Error(output)));});}
async function server(production=false){
 const child=spawn(process.execPath,['scripts/serve.mjs',...(production?['--production']:[])],{cwd,env:{...process.env,PORT:'0'}});
 const url=await new Promise((resolve,reject)=>{let output='';const timer=setTimeout(()=>{child.kill();reject(Error('Server startup timed out'));},8000);child.on('error',error=>{clearTimeout(timer);reject(error);});child.on('exit',code=>{clearTimeout(timer);reject(Error(`Server exited ${code}: ${output}`));});child.stderr.on('data',s=>output+=s);child.stdout.on('data',s=>{output+=s;const match=output.match(/http:\/\/127\.0\.0\.1:\d+/);if(match){clearTimeout(timer);resolve(match[0]);}});});
 return {url,stop:()=>new Promise(resolve=>{child.once('exit',resolve);child.kill();})};
}
test('configuration represents valid flows and a truthful current release',async()=>{
 const {config,history}=await loadConfig();assert.equal(config.flows.length,2);assert.equal(history.currentVersion,'1.1.0');
 const broken=structuredClone(config);broken.flows.push(structuredClone(broken.flows[0]));assert.throws(()=>validate(broken,history),/unique ID/);
 const duplicate=structuredClone(config);duplicate.flows[0].scenarios.push(duplicate.flows[0].scenarios[0]);assert.throws(()=>validate(duplicate,history),/unique within/);
 assert.throws(()=>validate({...config,prototypeUrl:'https://example.com'},history),/local/);
 assert.throws(()=>validate(config,{...history,currentVersion:'9.9.9'}),/first changelog/);
});
test('local server presents controls, while deployment serves only the prototype',async()=>{
 await command('scripts/build.mjs');
 const files=await readdir(new URL('dist/',root));assert.deepEqual(files.sort(),['app.js','index.html','styles.css']);
 for(const name of files)assert.equal(await readFile(new URL('dist/'+name,root),'utf8'),await readFile(new URL('prototype/'+name,root),'utf8'));
 const dev=await server();
 try{
  const html=await fetch(dev.url).then(r=>r.text());assert.match(html,/Presentation controls/);assert.match(html,/Version history/);
  assert.equal((await fetch(dev.url+'/prototype/?flow=tukar-poin&scenario=error')).status,200);
  assert.equal((await fetch(dev.url+'/project.config.json')).status,200);
  assert.equal((await fetch(dev.url+'/AGENTS.md')).status,404);
  assert.equal((await fetch(dev.url+'/prototype/%2e%2e%2fREADME.md')).status,404);
 }finally{await dev.stop();}
 const deployed=await server(true);
 try{
  const html=await fetch(deployed.url).then(r=>r.text());assert.match(html,/Prototype Program Reward Poin/);assert.doesNotMatch(html,/Presentation controls|Version history/);
  for(const path of ['/tooling/index.html','/tooling/shell.js','/project.config.json','/changelog.json','/AGENTS.md','/optional-skill/prototype-starter/SKILL.md'])assert.equal((await fetch(deployed.url+path)).status,404,path);
  assert.equal((await fetch(deployed.url+'/app.js')).status,200);
 }finally{await deployed.stop();}
});
