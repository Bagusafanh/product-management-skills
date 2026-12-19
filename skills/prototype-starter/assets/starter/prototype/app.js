const app=document.querySelector('#app');
const params=new URLSearchParams(location.search);
const validFlows=new Set(['guided','direct']);
const validScenarios=new Set(['new','returning','loading','success','error']);
let flow=validFlows.has(params.get('flow'))?params.get('flow'):'guided';
let scenario=validScenarios.has(params.get('scenario'))?params.get('scenario'):'new';
let name='',timer;
function show(state){
 clearTimeout(timer);
 const heading=flow==='guided'?'A little guidance. One simple request.':'Your request, in one step.';
 app.innerHTML=`<span class="eyebrow">EXAMPLE PROJECT</span><h1>${heading}</h1><p>A small interactive example. Replace this experience with your own project and design system.</p><section class="card" id="screen"></section><small>Demo only. No information is sent or saved.</small>`;
 const screen=document.querySelector('#screen');
 if(state==='success'){
  screen.innerHTML='<span class="badge">Completed</span><h2 style="margin-top:18px">Your request is ready.</h2><p id="thanks"></p><button type="button">Start another request</button>';
  document.querySelector('#thanks').textContent=`Thanks, ${name||'Alex'}. This is an example success state.`;
  screen.querySelector('button').onclick=reset;
 }else if(state==='error'){
  screen.innerHTML='<span class="badge">Something went wrong</span><h2 style="margin-top:18px">Please try again.</h2><p>Your details are still here. This example shows how someone can recover.</p><button type="button">Try again</button>';
  screen.querySelector('button').onclick=()=>show('form');
 }else if(state==='loading'){
  screen.innerHTML='<h2>Preparing your request…</h2><p>Please wait a moment.</p><div class="loading" role="status" aria-label="Loading"></div>';
 }else if(state==='intro'){
  screen.innerHTML='<span class="badge">Step 1 of 2</span><h2 style="margin-top:18px">Let’s get started.</h2><p>We’ll ask for a name, then show a confirmation.</p><button type="button">Continue</button>';
  screen.querySelector('button').onclick=()=>show('form');
 }else{
  screen.innerHTML=`<span class="badge">${flow==='guided'?'Step 2 of 2':'Your details'}</span><form><label>Your name<input name="name" autocomplete="off" placeholder="Enter a sample name" required maxlength="60"></label><button type="submit">Send request</button></form>`;
  screen.querySelector('input').value=name;
  screen.querySelector('form').onsubmit=event=>{event.preventDefault();name=screen.querySelector('input').value.trim();if(!name){screen.querySelector('input').setCustomValidity('Enter a sample name.');screen.querySelector('input').reportValidity();return;}show('loading');timer=setTimeout(()=>show('success'),900);};
  screen.querySelector('input').oninput=event=>event.target.setCustomValidity('');
 }
}
function reset(){name=['returning','error'].includes(scenario)?'Alex':'';show(['success','error','loading'].includes(scenario)?scenario:flow==='guided'&&scenario==='new'?'intro':'form');}
window.addEventListener('message',event=>{
 if(event.source!==window.parent||event.origin!==location.origin||event.data?.type!=='prototype:reset')return;
 if(!validFlows.has(event.data.flow)||!validScenarios.has(event.data.scenario))return;
 flow=event.data.flow;scenario=event.data.scenario;reset();
});
reset();
if(window.parent!==window)window.parent.postMessage({type:'prototype:ready'},location.origin);
