const $=selector=>document.querySelector(selector);
const frame=$('#prototype');
let config,history,flow,scenario;
const text=(tag,value,className)=>{const element=document.createElement(tag);element.textContent=value;if(className)element.className=className;return element;};
function choices(container,items,selected,select){
 container.replaceChildren(...items.map(item=>{
  const button=document.createElement('button');button.type='button';button.className='choice';button.setAttribute('aria-pressed',String(item.id===selected));
  button.append(text('strong',item.name),text('small',item.description||''));button.addEventListener('click',()=>select(item));return button;
 }));
}
function render(){
 choices($('#flows'),config.flows,flow.id,item=>{flow=item;scenario=item.scenarios[0];render();loadScenario();});
 choices($('#scenarios'),flow.scenarios,scenario.id,item=>{scenario=item;render();loadScenario();});
 $('#selection-label').textContent=`${flow.name} / ${scenario.name}`;
}
function loadScenario(){
 const url=new URL(config.prototypeUrl,location.origin);
 url.searchParams.set('flow',flow.id);url.searchParams.set('scenario',scenario.id);
 // Each load starts a fresh in-memory demo. The prototype also supports reset messages.
 frame.src=url.pathname+url.search;$('#workspace-status').textContent='Loading scenario…';
}
function sendReset(){frame.contentWindow.postMessage({type:'prototype:reset',flow:flow.id,scenario:scenario.id},location.origin);}
window.addEventListener('message',event=>{
 if(event.origin!==location.origin||event.source!==frame.contentWindow)return;
 if(event.data?.type==='prototype:ready'){sendReset();$('#workspace-status').textContent='Scenario ready.';}
});
frame.addEventListener('load',()=>{$('#workspace-status').textContent='Preview loaded. Use Reset to restart the selected scenario.';});
$('#reset').addEventListener('click',loadScenario);
$('#preview-width').addEventListener('change',event=>{frame.style.width=event.target.value==='fluid'?'100%':`${event.target.value}px`;});
const dialog=$('#version-dialog');
$('#versions').addEventListener('click',()=>dialog.showModal());
$('#close-history').addEventListener('click',()=>dialog.close());
dialog.addEventListener('click',event=>{if(event.target===dialog){const r=dialog.getBoundingClientRect();if(event.clientX<r.left||event.clientX>r.right||event.clientY<r.top||event.clientY>r.bottom)dialog.close();}});
try{
 [config,history]=await Promise.all(['/project.config.json','/changelog.json'].map(async path=>{const response=await fetch(path);if(!response.ok)throw Error(`Could not load ${path}`);return response.json();}));
 document.title=`${config.title} · Local prototype`;$('#project-title').textContent=config.title;$('#project-description').textContent=config.description;
 $('#current-version').textContent=`v${history.currentVersion}`;
 history.releases.forEach(release=>{
  const details=document.createElement('details');details.className='release';details.open=release.version===history.currentVersion;
  const summary=document.createElement('summary'),time=text('time',release.date);time.dateTime=release.date;
  summary.append(text('strong',`v${release.version}`),time);if(release.version===history.currentVersion)summary.append(text('em','Current'));
  const list=document.createElement('ul');release.changes.forEach(change=>list.append(text('li',change)));
  details.append(summary,text('h3',release.title),list);$('#releases').append(details);
 });
 flow=config.flows[0];scenario=flow.scenarios[0];render();loadScenario();
}catch(error){$('#project-title').textContent='Project needs attention';$('#workspace-status').textContent=error.message;$('#reset').disabled=true;$('#versions').disabled=true;}
