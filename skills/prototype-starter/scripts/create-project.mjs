import {cp,lstat,mkdir,readdir} from 'node:fs/promises';
import {resolve} from 'node:path';
const args=process.argv.slice(2);
if(args.length!==2||args[0]!=='--dest'||!args[1].trim()){
 console.error('Usage: node create-project.mjs --dest <new-or-empty-project-folder>');process.exitCode=1;
}else{
 try{
  const destination=resolve(args[1]);
  const existing=await lstat(destination).catch(error=>{if(error.code==='ENOENT')return null;throw error;});
  if(existing&&(!existing.isDirectory()||existing.isSymbolicLink()||(await readdir(destination)).length))throw Error('Destination must be a new or empty directory. Existing project files were not changed.');
  await mkdir(destination,{recursive:true});
  const template=new URL('../assets/starter/',import.meta.url);
  for(const entry of await readdir(template))await cp(new URL(entry,template),resolve(destination,entry),{recursive:true,errorOnExist:true,force:false});
  console.log(`Starter created at ${destination}\nNext: read README.md, implement the brief, then run npm run dev.\nDeployment builds exclude the local sidebar and changelog.`);
 }catch(error){console.error(error.message);process.exitCode=1;}
}
