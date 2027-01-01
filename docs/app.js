'use strict';
const $ = s=>document.querySelector(s);
const data=window.wingmates;
const base='https://github.com/fedefirefox/wingmates/blob/main/plugins/wingmates/skills/';
const paths={
  play:'M8 3h8q7 0 7 6v6q0 6-7 6H8q-7 0-7-6V9q0-6 7-6Zm2 5 6 4-6 4V8Z',
  tree:'M12 8V3m0 5-3-3 3-3 3 3-3 3Zm0 0v5H5v3m7-3h7v3M5 16l3 3-3 3-3-3 3-3Zm14 0 3 3-3 3-3-3 3-3Z',
  github:'M12 1.7a10.5 10.5 0 0 0-3.32 20.46c.52.09.72-.23.72-.5v-2c-2.93.63-3.55-1.24-3.55-1.24-.47-1.22-1.16-1.54-1.16-1.54-.95-.65.07-.64.07-.64 1.05.08 1.61 1.08 1.61 1.08.94 1.61 2.46 1.15 3.06.88.09-.68.36-1.15.67-1.42-2.33-.27-4.78-1.17-4.78-5.2 0-1.15.41-2.09 1.08-2.82-.11-.26-.47-1.33.11-2.78 0 0 .89-.29 2.9 1.08a10 10 0 0 1 5.25 0c2.01-1.37 2.9-1.08 2.9-1.08.58 1.45.22 2.52.11 2.78.67.73 1.08 1.67 1.08 2.82 0 4.04-2.46 4.92-4.8 5.18.38.33.72.97.72 1.96v2.95c0 .28.19.6.73.5A10.5 10.5 0 0 0 12 1.7Z',
  book:'M12 6C8 3 5 4 2 4v15c3 0 6-1 10 2 4-3 7-2 10-2V4c-3 0-6-1-10 2Zm0 0v15',
  arrow:'M3 12h17m-6-6 6 6-6 6',external:'M5 19 19 5M6 5h13v13',
  x:'m6 6 12 12M18 6 6 18',menu:'M3 6h18M3 12h18M3 18h18',
  plus:'M5 12h14M12 5v14',download:'M12 2v13M7 10l5 5 5-5M3 16v5h18v-5',
  cube:'m12 2 9 5v10l-9 5-9-5V7l9-5ZM3 7l9 5 9-5m-9 5v10M7.5 4.5l9 5',
  person:'M9 15c-3 2-7 2-7 6h20c0-4-4-4-7-6m-3 0c-3 0-5-4-5-7a5 5 0 1 1 10 0c0 3-2 7-5 7Zm-5-7c2 0 5-1 6-3 1 2 2 3 4 3',
  mountain:'m1 20 9-17 6 11 3-5 4 11H1Zm5-9 3 1 1-2 2 2 2-1m2 3 3 6',
  sword:'m5 17 14-14h3v3L8 20m-6-5 7 7M3 21l3-3M14 16l4 4m-3-1 5-5M9 8 5 4H2v3l4 4',
  flag:'M5 22V3c5-5 9 4 16 0v11c-7 4-11-5-16 0',
  film:'M3 4h18v16H3zM7 4v16M17 4v16M3 9h4m10 0h4M3 15h4m10 0h4',
  talk:'M21 15a3 3 0 0 1-3 3H9l-6 4V6a3 3 0 0 1 3-3h12a3 3 0 0 1 3 3ZM7 9h10M7 13h6',
  search:'M17 10a7 7 0 1 1-14 0 7 7 0 0 1 14 0Zm-2 5 6 6',
  sort:'M7 21V3L3 7m4-4 4 4m6-4v18l-4-4m4 4 4-4',
  copy:'M8 8h13v13H8zM16 4V2H3v14h2'
};
function icon(name){
  const special=name==='github'?'fill="currentColor" stroke="none"':'fill="none" stroke="currentColor"';
  return '<svg viewBox="0 0 24 24" aria-hidden="true" '+special+' stroke-width="1.65" stroke-linecap="round" stroke-linejoin="round"><path d="'+paths[name]+'"/></svg>';
}
const el=(tag,text,cls)=>{const node=document.createElement(tag);if(text!=null)node.textContent=text;if(cls)node.className=cls;return node};
const ico=name=>{const i=el('i');i.dataset.i=name;i.innerHTML=icon(name);return i};
document.querySelectorAll('[data-i]').forEach(i=>i.innerHTML=icon(i.dataset.i));
const nav=$('nav'),menu=$('.menubtn');
function navOpen(open){menu.setAttribute('aria-expanded',String(open));nav.classList.toggle('active',open);menu.querySelector('i').innerHTML=icon(open?'x':'menu')}
menu.onclick=()=>navOpen(!nav.classList.contains('active'));
nav.onclick=()=>navOpen(false);
document.addEventListener('keydown',e=>{if(e.key==='Escape'&&nav.classList.contains('active')){navOpen(false);menu.focus()}});
document.addEventListener('click',e=>{if(!e.composedPath().includes($('header'))&&nav.classList.contains('active'))navOpen(false)});
const home=!!$('#branches');
const all=[data.tree.root];
const branchNames={guide:'Workflow'};
for (const {title,icon,skills} of data.tree.branches){
  const branch=el('article',null,'branch'),head=el('h3',title),nodes=el('div',null,'nodes');
  head.prepend(ico(icon));branch.append(head,nodes);
  for(const item of skills){
    all.push(item);branchNames[item[0]]=title;
    const b=el('button',item[1]);b.dataset.skill=item[0];b.prepend(el('b'));b.append(ico('arrow'));nodes.append(b);
  }
  if(home)$('#branches').append(branch);
}
if(home)$('#total').textContent=all.length+' skills across '+data.tree.branches.length+' branches · v'+data.version;
const filters=['All tools','Python','Blender','Unreal','C++17'];
const isMatch=(tool,filter)=>filter==='All tools'||(filter==='Python'?tool.name.endsWith('.py'):tool.host.includes(filter));
const toolID=tool=>tool.name.split('.')[0];
const previews={guide:[['Start a game','references/start.md'],['Team protocol','references/team.md'],['3D asset walkthrough','references/asset-workflow.md']],
  'asset-intake':[['Art direction','references/art-direction.md']],
  performance:[['Continuous LOD field guide','references/continuous-lod.md']],
  flight:[['Flight tests','references/motion.md']], 'faces-hair':[['Portrait diagnosis','references/portrait.md']]};
if(home)for(const filter of filters){
  const count=data.tools.filter(t=>isMatch(t,filter)).length;
  const btn=el('button',filter+' · '+count);
  btn.setAttribute('aria-pressed',String(filter===filters[0]));
  btn.onclick=()=>{
    for(const b of $('#tool-filters').children)b.setAttribute('aria-pressed',String(b===btn));
    for(const [i,node] of [...$('#tool-list').children].entries())node.hidden=!isMatch(data.tools[i],filter);
  };
  $('#tool-filters').append(btn);
}
if(home)for(const tool of data.tools){
  const b=el('button');
  b.dataset.tool=toolID(tool);
  b.append(el('small',tool.host),el('strong',tool.title),el('code',tool.name),ico('arrow'));
  $('#tool-list').append(b);
}
const dialog=$('#lesson');
let active=0,trigger=null;
function resource(label,href){
  const link=el('a',label,'line');link.href=href;
  link.append(ico(href.startsWith('#')?'arrow':'external'));$('#resources').append(link);
}
function show(kind,key){
  const tool=kind==='tool'&&data.tools.find(t=>toolID(t)===key);
  const item=kind==='case'&&Object.hasOwn(data.examples,key)&&data.examples[key];
  if((kind==='tool'&&!tool)||(kind==='case'&&!item))return false;
  const id=tool?tool.skill:key;
  active=all.findIndex(s=>s[0]===id);
  if(active<0)return false;
  const [,label,question,story,test]=all[active];
  $('#lessonbranch').textContent=tool?tool.host+' / '+tool.name:item?'Wings of Alagaësia / '+item.title:branchNames[id]+' / '+label;
  $('#dialogtitle').textContent=tool?tool.title:item?item.q:question;
  $('#story').replaceChildren(document.createTextNode(tool?tool.problem:item?item.detail:story));
  if(tool)$('#story').append(el('code',tool.usage,'usage'));
  $('#check').textContent=tool?tool.check:item?item.check:test;
  $('#readskill').href=base+id+'/SKILL.md';$('#resources').replaceChildren();
  if(tool){
    resource('Open '+tool.name+' on GitHub',base+id+'/scripts/'+tool.name);
    resource('Read the complete guide',new URL('skills/'+id+'/index.html',document.querySelector('script[src$="app.js"]').src).href);
    resource('Explore '+label,'#skill-'+id);
  } else if(item){
    resource('Explore '+label,'#skill-'+id);
  } else {
    resource('Read the complete guide',new URL('skills/'+id+'/index.html',document.querySelector('script[src$="app.js"]').src).href);
    for(const [name,path] of previews[id]||[])resource(name,base+id+'/'+path);
    for(const t of data.tools.filter(t=>t.skill===id))resource(t.name,'#tool-'+toolID(t));
    if(data.examples[id])resource('See the game example','#case-'+id);
  }
  if(!dialog.open)dialog.showModal();
  dialog.scrollTop=0;$('.close').focus({preventScroll:true});
  return true;
}
function followHash(){
  const match=location.hash.match(/^#(skill|case|tool)-([a-z_-]+)$/);
  if(match&&show(match[1],match[2]))return;
  if(dialog.open)dialog.close();
}
function choose(kind,key,replace=false){
  const fallback=!home?'#main':kind==='tool'?'#toolkit':kind==='case'?'#case-study':'#skills';
  const dest='#'+kind+'-'+key;
  if(replace)history.replaceState(history.state,'',dest);
  else if(location.hash!==dest)history.pushState({from:location.hash||fallback},'',dest);
  show(kind,key);
}
document.querySelectorAll('[data-skill],[data-tool],[data-case]').forEach(b=>{
  b.setAttribute('aria-haspopup','dialog');
  const kind=['skill','tool','case'].find(k=>b.dataset[k]);
  b.onclick=()=>{trigger=b;choose(kind,b.dataset[kind])};
});
$('#resources').onclick=e=>{
  const link=e.target.closest('a');
  if(!link||!link.getAttribute('href').startsWith('#')||e.metaKey||e.ctrlKey||e.shiftKey)return;
  e.preventDefault();
  const [,kind,id]=link.hash.match(/^#(skill|case|tool)-([a-z_-]+)$/);
  choose(kind,id,true);
};
window.addEventListener('hashchange',followHash);
dialog.onclose=()=>{
  if(/^#(skill|case|tool)-/.test(location.hash))history.replaceState(null,'',history.state?.from||'#skills');
  if(trigger)trigger.focus({preventScroll:true});
};
$('.close').onclick=()=>dialog.close();
dialog.onclick=e=>{if(e.target===dialog)dialog.close()};
$('#next').onclick=()=>choose('skill',all[(active+1)%all.length][0],true);
followHash();
if($('#entries')){
let ascending=false,expanded=false;
const statuses={public:'Public playtest',playtest:'Private playtest',checkpoint:'Checkpoint',trial:'Trial',development:'In development'};
const plain=str=>str.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/[’']/g,'');
function journal(){
  const term=plain($('#query').value.trim()),status=$('#status').value;
  const matches=data.journal.filter(a=> (!status||a[1]===status)&&plain('Build '+a[0].slice(1).replace(/^0/,'')+' '+a.join(' ')).includes(term));
  if(ascending)matches.reverse();
  const list=$('#entries');list.replaceChildren();
  const subset=expanded?matches:matches.slice(0,6);
  $('#result').textContent=matches.length?'Showing '+subset.length+' of '+matches.length+(matches.length===1?' entry':' entries'):'No matches. Try a different search or stage.';
  for(const [id,state,theme,title,a,b] of subset){
    const d=el('details'),s=el('summary');
    s.append(el('b','Build '+id.slice(1).replace(/^0/,'')),el('strong',title),el('span',theme,'theme'),el('span',statuses[state]),ico('plus'));
    d.append(s,el('p',a+' '+b));list.append(d);
  }
  $('#more').hidden=matches.length<=6;
  $('#more').textContent=expanded?'Show fewer entries':'Show all '+matches.length+' entries';
}
$('#query').oninput=$('#status').onchange=()=>{expanded=false;journal()};
$('#reverse').onclick=()=>{ascending=!ascending;$('#reverse span').textContent=ascending?'Oldest first':'Newest first';journal()};
$('#more').onclick=()=>{expanded=!expanded;journal();if(!expanded)$('#entries').scrollIntoView()};
journal();
}
if($('#install')){
const hosts={
  claude:['In Claude Code, run these commands one at a time.','/plugin marketplace add fedefirefox/wingmates\n/plugin install wingmates@wingmates-lab','Reload plugins or open a new session. Try /wingmates:guide to plan your first handoff.'],
  codex:['Run in a terminal with the Codex CLI installed.','codex plugin marketplace add fedefirefox/wingmates\ncodex plugin add wingmates@wingmates-lab','Start a new session, then choose WingMates and ask it to plan a Blender-to-Unreal test.']
};
let reset;
function host(id){
  const [where,commands,hint]=hosts[id];
  document.querySelectorAll('[data-host]').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.host===id)));
  $('#where').textContent=where;$('#commands').textContent=commands;$('#hint').textContent=hint;
  $('#copy span').textContent='Copy commands';
}
document.querySelectorAll('[data-host]').forEach(b=>b.onclick=()=>host(b.dataset.host));
host('claude');
$('#copy span').setAttribute('aria-live','polite');
$('#copy').onclick=async()=>{
  clearTimeout(reset);
  try{await navigator.clipboard.writeText($('#commands').textContent);$('#copy span').textContent='Copied'}
  catch{const r=document.createRange();r.selectNodeContents($('#commands'));const s=window.getSelection();s.removeAllRanges();s.addRange(r);$('#copy span').textContent='Selected — copy manually'}
  reset=setTimeout(()=>$('#copy span').textContent='Copy commands',3000);
};
}
