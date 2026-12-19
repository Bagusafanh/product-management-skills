import {cp,mkdir,readdir,rm} from 'node:fs/promises';
import {fileURLToPath} from 'node:url';
import {root,loadConfig} from './config.mjs';
await loadConfig();
// Allowlist: only prototype/ becomes the deployed site. Never copy tooling or config.
async function check(dir){for(const entry of await readdir(dir,{withFileTypes:true})){if(entry.isSymbolicLink())throw Error('Remove symbolic links before building.');if(entry.name.startsWith('.'))throw Error('Keep hidden files and secrets outside prototype/.');if(entry.isDirectory())await check(new URL(`${entry.name}/`,dir));}}
const input=new URL('prototype/',root),output=new URL('dist/',root);
await check(input);await rm(output,{recursive:true,force:true});await mkdir(output,{recursive:true});await cp(input,output,{recursive:true});
console.log(`Built ${fileURLToPath(output)} — prototype only; no sidebar or changelog.`);
