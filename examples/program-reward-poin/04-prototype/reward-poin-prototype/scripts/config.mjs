import {readFile} from 'node:fs/promises';
export const root=new URL('../',import.meta.url);
const id=value=>typeof value==='string'&&/^[a-z0-9][a-z0-9_-]*$/.test(value);
export function validate(config,history){
 if(!config.title||!Array.isArray(config.flows)||!config.flows.length)throw Error('Add a project title and at least one flow.');
 if(!config.prototypeUrl?.startsWith('/prototype/')||config.prototypeUrl.includes('..')||config.prototypeUrl.includes('?')||config.prototypeUrl.includes('#'))throw Error('prototypeUrl must be a local /prototype/ path without query or fragment.');
 const flows=new Set();
 for(const flow of config.flows){
  if(!id(flow.id)||!flow.name||flows.has(flow.id)||!flow.scenarios?.length)throw Error('Every flow needs a unique ID, name, and scenarios.');
  flows.add(flow.id);const scenarios=new Set();
  for(const scenario of flow.scenarios){if(!id(scenario.id)||!scenario.name||scenarios.has(scenario.id))throw Error('Scenario IDs must be unique within a flow, with a name.');scenarios.add(scenario.id);}
 }
 if(!/^\d+\.\d+\.\d+$/.test(history.currentVersion)||!history.releases?.length||history.releases[0].version!==history.currentVersion)throw Error('Use x.y.z versions; the first changelog release must match currentVersion.');
 const versions=new Set();
 for(const release of history.releases){
  if(!/^\d+\.\d+\.\d+$/.test(release.version)||versions.has(release.version)||!/^\d{4}-\d{2}-\d{2}$/.test(release.date)||!release.title||!release.changes?.length||release.changes.some(c=>typeof c!=='string'||!c.trim()))throw Error('Each release needs a unique version, YYYY-MM-DD date, title, and changes.');
  versions.add(release.version);
 }
 return {config,history};
}
export async function loadConfig(){return validate(...await Promise.all(['project.config.json','changelog.json'].map(file=>readFile(new URL(file,root),'utf8').then(JSON.parse))));}
