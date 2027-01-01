'use strict';
const hub='https://huggingface.co/datasets/fedefirefox96/WingMates-3D-Assets', git='https://github.com/fedefirefox/wingmates/blob/main/';
const $=id=>document.getElementById(id);
const {models,maps}=window.library;
$('copy-index').onclick=async()=>{
  const button=$('copy-index');
  const index=$('json-index').href;
  try{
    await navigator.clipboard.writeText(index);
    button.textContent='URL copied';
  }catch{
    button.textContent=index;
  }
};
const url=path=>hub+'/resolve/main/'+path;
const dl=path=>url(path)+'?download=true';
const node=(tag,text,cls)=>{const e=document.createElement(tag);if(cls)e.className=cls;if(text)e.textContent=text;return e};
const link=(name,href)=>{const e=node('a',name);e.href=href;return e};
const image=r=>{const e=node('img');e.alt=r.title;e.loading='lazy';e.src=url(r.preview);return e};
const int=n=>n.toLocaleString('en-US');
const size=n=>n>1e6?(n/1e6).toFixed(1)+' MB':Math.ceil(n/1000)+' KB';
const textureRows=Object.entries(maps).map(([name,files])=>({
  id:'map-'+name.toLowerCase(), title:name.startsWith('Edge')?name.slice(4)+' edge wear':name==='wing'?'Wing vessel mask':name.replace('Camp','Camp ')+' maps',
  collection:name.startsWith('Edge')?'Edge wear':name==='wing'?'Dragons':name.startsWith('Camp')?'Campsite':'Materials',category:'Textures',
  preview:name.startsWith('Edge')?files[0].file:'previews/map-'+name.toLowerCase()+'.jpg',files,materials:[name],clips:[],lods:[],surface:'Texture maps',
  triangles:0,bytes:files.reduce((s,f)=>s+f.bytes,0)
}));
const rows=[...models,...textureRows];
const featured=['blue-dragon','black-dragon','golden-dragon','ember','build-183','piece-013','terrain-480','piece-039','piece-024','build-209','piece-030','piece-017'];
const rank=r=>featured.includes(r.id)?featured.indexOf(r.id):featured.length;
rows.sort((a,b)=>rank(a)-rank(b));
const byId=new Map(rows.map(r=>[r.id,r]));
const kinds=r=>[r.surface,r.rigged?'Rig & clips':'',r.lods.length?'LODs':'',r.shader?'Shader':'',r.edges?'Edge overlays':'',r.actions?'Action packs':'',r.rest?'Resting motion':''].filter(Boolean);
for(const key of ['collection','category']){
  for(const value of [...new Set(rows.map(r=>r[key]))].sort())$(key).add(new Option(value,value));
}
let limit=24,filtered=[],previous;
const summary=r=>r.files?r.files.length+(r.files.length===1?' map':' maps')+' · '+r.files[0].px.join(' × '):int(r.triangles)+' triangles · '+size(r.bytes);
function display(){
  $('cards').replaceChildren();
  for(const r of filtered.slice(0,limit)){
    const card=node('a',null,'card');card.href='?asset='+r.id;
    const info=node('div',null,'info');
    info.append(node('span',r.collection+' / '+(r.rigged?'Rig · LODs · shader':r.category+(r.lods.length?' · LODs':'')+(r.edges?' · Edges':'')),'eyebrow'),node('strong',r.title),node('small',summary(r)),node('small',r.surface+' · CC BY-NC 4.0'));
    card.append(image(r),info);$('cards').append(card);
    card.onclick=e=>{if(e.ctrlKey||e.metaKey)return;e.preventDefault();previous=card;show(r,true)};
  }
  $('count').textContent=filtered.length?'Showing '+Math.min(limit,filtered.length)+' of '+filtered.length+' results':'No matches. Try a shorter search or reset filters.';
  $('more').hidden=limit>=filtered.length;
}
function apply(){
  const q=$('search').value.trim().toLowerCase().split(/\s+/);
  filtered=rows.filter(r=>{
    if(['collection','category'].some(k=>$(k).value&&r[k]!==$(k).value))return false;
    if($('type').value&&!kinds(r).includes($('type').value))return false;
    const hay=[r.id,r.title,r.collection,r.category,...r.materials,...r.clips,...kinds(r),r.file_name||'',
      ...(r.actions||[]).flatMap(a=>[a.file_name,...a.clips]),
      ...(r.edges||[]).flatMap(e=>[e.file_name,...e.materials,'edge wear']),
      ...r.lods.map(l=>l.file_name),r.rest?'breath breathing blink blinking coiled resting morph eyelids':'',r.rigged&&r.id!=='ember'?'texture normal 4K maps':'',r.rigged?'dragon wingbeat flight animation skin hlsl wings':r.files?'texture '+r.files.map(f=>f.file).join(' '):'static model glb'].join(' ').toLowerCase();
    return q.every(w=>hay.includes(w));
  });
  if($('sort').selectedIndex)filtered.sort([null,(a,b)=>a.title.localeCompare(b.title),(a,b)=>(a.triangles||Infinity)-(b.triangles||Infinity),(a,b)=>a.bytes-b.bytes][$('sort').selectedIndex]);
  limit=24;display();
}
function show(r,write){
  if(write)history.pushState(null,'','?asset='+r.id);
  const inside=$('inside'),actions=node('div',null,'actions'),title=node('h2',r.title);title.id='name';
  const hero=image(r);hero.loading='eager';inside.replaceChildren(hero,node('p',r.collection+' / '+r.category,'eyebrow'),title,node('p',summary(r)),actions);
  if(r.files){
    for(const f of r.files)actions.append(link(f.file.split('/').pop().split('_').pop()+' · '+size(f.bytes),dl(f.file)));
    if(r.collection==='Edge wear'){
      inside.append(node('p','Use linear sampling for both maps. Red controls coverage, green controls brightness and blue controls roughness. Normal data is tangent space.'),
        link('Overlay setup',hub+'/blob/main/edging/README.md'),' · ',link('HLSL shader',git+'generators/edge-wear.hlsl'));
    }else{
    inside.append(node('p',r.collection==='Dragons'?'Red carries primary vessels. Green carries the fine network. Fit it to the spread wing in rest space.':r.collection==='Campsite'?'Use sRGB for colour and linear data for the DirectX normal and ORM maps. The packed channels hold occlusion, roughness and metallic.':'Seamless material. Assign BaseColor as sRGB and both Normal and Roughness as data. Check normal direction and tiling at the intended scale.'));
    inside.append(link('Texture guide',hub+'/blob/main/textures/README.md'));
    if(r.collection!=='Campsite')inside.append(' · ',link('Python generator',git+'generators/'+(r.collection==='Dragons'?'wing_mask':'materials')+'.py'));
    }
  }else{
    actions.append(link('View in 3D ↗',hub+'/blob/main/'+r.file_name),link('Download GLB'+(r.lods.length?' · LOD0':''),dl(r.file_name)));
    for(const [i,lod] of r.lods.entries())actions.append(link('LOD'+(lod.level||i+1)+' · '+int(lod.triangles)+' triangles',dl(lod.file_name)));
    inside.append(node('p',r.metres.join(' × ')+' m · X, Y, Z · Y up'+(r.rigged?' · Rest mesh':'')+' · '+r.surface));
    if(r.edges){
      for(const [i,e] of r.edges.entries()){
        actions.append(link('Edge overlay'+(r.edges.length>1?' '+(i+1):'')+' · '+size(e.bytes),dl(e.file_name)));
      }
      inside.append(node('p','Keep the overlay aligned with the base mesh. Turn off collision. Match each material suffix to its maps.'));
      for(const m of ['Stone','Wood','Iron']){
        if(r.edges.some(e=>e.materials.some(slot=>slot.endsWith(m))))inside.append(link(m+' wear maps','?asset=map-edge'+m.toLowerCase()),' · ');
      }
      inside.append(link('Edge shader',git+'generators/edge-wear.hlsl'),' · ',link('Setup',hub+'/blob/main/edging/README.md'));
    }
    if(r.actions){
      inside.append(node('h3','Extra action packs'),node('p','Each pack includes the Blue Dragon at LOD2. The ten revised actions share names with the standard clips.'));
      for(const a of r.actions){
        inside.append(link((a.fps===60?'Combat and flight':'Revised actions')+' · '+a.fps+' fps · '+size(a.bytes),dl(a.file_name)),node('p',a.clips.join(', ')));
      }
    }
    if(r.rigged){
      if(r.rest){
        const rest=r.rest,description=node('details'),view=image({title:r.title+' at rest',preview:rest.preview});
        description.append(node('summary','Resting pose \u00b7 breathing and blinking'),view,
          node('p',rest.metres.join(' \u00d7 ')+' m. The coiled model uses '+(r.id==='black-dragon'?'5':'3')+' times the flight scale. Play Rest or Blink. For independent timing use the CSV or Python generator.'),
          node('p','Breath every '+rest.breath+' s \u00b7 Blink every '+rest.blink+' s'),
          link('Preview resting GLB',hub+'/blob/main/'+rest.file_name),' \u00b7 ',link('Motion CSV',dl(rest.motion)),' \u00b7 ',link('Python controls',git+'generators/dragon_rest.py'));
        description.open=true;
        actions.append(link('Resting GLB \u00b7 '+size(rest.bytes),dl(rest.file_name)));
        inside.append(description);
      }
      if(r.id!=='ember'&&!r.actions)inside.append(link('See compatible action packs on Blue Dragon','?asset=blue-dragon'));
      if(r.id!=='ember'){
        inside.append(node('p','Six embedded maps cover the hide, head and wings. LOD0 uses 4K, LOD1 uses 2K and LOD2 uses 1K.'),
          link('Extract textures',git+'generators/dragon_maps.py'),' \u00b7 ',link('Surface and motion HLSL',git+'generators/dragon-surface.hlsl'));
      }
      inside.append(node('p',r.bones+' joints · '+r.clips.length+' clips. '+r.clips.join(', ')+'. Each LOD includes the rig and all clips. Set switch distances in your engine.'),
       node('p','The scale shader, wing mask and additive wingbeat curves are optional. They are separate from the GLB. Base geometry and motion use CC0 sources by Daniel Gruginski and Grab3D.'),
       link(r.id==='ember'?'Scale shader':'Download HLSL',dl(r.shader)),' · ',link('Wing mask', '?asset=map-wing'),' · ',link('Wingbeat CSV',dl('dragon/wingbeat.csv')),' · ',link('Motion code',git+'generators/wingbeat.py'),' · ',link('Setup and credits',hub+'/blob/main/dragon/README.md'));
    }else{
      const notes={
        'Campsite':'Static prop with embedded 1K maps. The Poly Haven inputs remain CC0.',
        'Workshop tools':'Static equipment with embedded colour, normal and packed surface maps.',
        'Village figures':'Static character for posing or custom rigging. The engine skeleton is excluded.',
        'Village frames':'Use your own infill and fittings. Scanned vendor parts have been removed.',
        'Forest stand-ins':'Simplified geometry for planning tree cover and checking scale.',
        'Dragon studies':'Static prototype. Fit and skin the separate wing plates before animating them.'
      };
      inside.append(node('p',notes[r.collection]||'Static mesh with vertex colours and UVs. Replace the colours with your own surfaces.'));
      if(r.lods.length)inside.append(node('p','Keep the same transform when switching detail levels. Choose switch distances for your camera.'));
      if(r.id.startsWith('terrain-'))inside.append(node('p','Frame the selection after import. Preserve the construction origin when joining sections.'));
      inside.append(node('p','Material slots · '+r.materials.join(', ')));
      if(r.collection==='Bridges')inside.append(link('Bridge assembly guide',git+'CATALOGUE.md#bridges'),node('br'));
      for(const m of r.materials)if(maps[m])inside.append(link(m+' maps','?asset=map-'+m.toLowerCase()),'  ');
    }
  }
  const credit=r.title+' by WingMates · '+location.href+' · CC BY-NC 4.0 https://creativecommons.org/licenses/by-nc/4.0/';
  const copy=node('button','Copy credit');copy.onclick=async()=>{try{await navigator.clipboard.writeText(credit);copy.textContent='Credit copied'}catch{copy.textContent=credit}};
  const line=node('div',null,'actions');line.append(link('CC BY-NC 4.0',hub+'/blob/main/LICENSE.md'),copy);
  inside.append(node('p','Credit WingMates and describe your changes. Commercial use requires separate permission.'),line);
  const proof=node('details');proof.append(node('summary','Verify SHA-256'));
  for(const file of r.files||[r,...r.lods,...(r.edges||[]),...(r.actions||[]),...(r.rest?[r.rest]:[])])proof.append(node('p',file.file||file.file_name),node('code',file.sha256));
  inside.append(proof);
  if(!$('detail').open)$('detail').showModal();$('detail').scrollTop=0;
}
function route(){const r=byId.get(new URLSearchParams(location.search).get('asset'));if(r)show(r,false);else $('detail').close()}
$('close').onclick=()=>$('detail').close();
$('detail').onclose=()=>{if(location.search)history.replaceState(null,'',location.pathname);previous?.focus({preventScroll:true})};
$('filters').oninput=apply;$('filters').onsubmit=e=>e.preventDefault();
$('clear').onclick=()=>{$('filters').reset();apply();$('search').focus()};
$('more').onclick=()=>{limit+=24;display()};
window.onpopstate=route;apply();route();
