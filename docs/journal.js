// Keep each full-size frame available as a regular link without JavaScript.
(() => {
  const dialog = $('#viewer'), glass = $('#glass'), photo = $('#plate-image');
  if(!$('#journal'))return;
  const plates = [...document.querySelectorAll('#journal [data-plate]')];
  if($('#fold-tree')){
    const site=path=>new URL(path,document.querySelector('script[src$="journal.js"]').src).href;
    function redirectOldTopic(){
      const link=[...document.querySelectorAll('a[data-topic]')].find(a=>a.dataset.topic===location.hash.slice(1));
      if(link)location.replace(link.href);
    }
    window.addEventListener('hashchange',redirectOldTopic);
    redirectOldTopic();
    const fold=$('#fold-tree'), groups=[...document.querySelectorAll('.task-group')];
    const branches = [...document.querySelectorAll('.skill-branches details')];
    function dismiss(except){
      for(const other of branches)if(other!==except)other.open=false;
    }
    for(const branch of branches)branch.addEventListener('toggle',()=>{if(branch.open)dismiss(branch);});
    document.addEventListener('click',e=>{if(!e.target.closest('.skill-branches'))dismiss()});
    document.addEventListener('keydown',e=>{if(e.key==='Escape')dismiss()});
    const player=$('#reel-player'), clips=[...document.querySelectorAll('[data-reel]')];
    clips.forEach((btn,index)=>btn.onclick=()=>{
      const [topic,poster,clip,route,title,how,check]=data.showcase[index];
      clips.forEach(b=>b.setAttribute('aria-pressed',String(b===btn)));
      player.poster=site('assets/journal/'+poster);
      player.src=site('assets/journal/'+clip+'.mp4');
      player.setAttribute('aria-label',topic+' in Build 23, silent gameplay');
      player.play().catch(()=>{});
      $('#reel-title').textContent=title;
      $('#reel-method').textContent=how;
      $('#reel-check').textContent=check;
      $('#reel-link').href=site('journal/'+route+'/index.html');
      $('#reel-link').replaceChildren('Open the '+topic.toLowerCase()+' study ',ico('arrow'));
    });
    const sync=()=>{fold.textContent=groups.some(g=>g.open)?'Collapse all':'Expand all';};
    fold.hidden=false;
    fold.onclick=()=>{
      const open=!groups.some(g=>g.open);
      groups.forEach(g=>g.open=open);
      sync();
    };
    groups.forEach(g=>g.addEventListener('toggle',sync));
    const image=$('#face-take'), video=$('#face-film'), note=$('#face-note');
    const takes=[...document.querySelectorAll('[data-take]')], first=note.textContent, alt=image.alt;
    for(const button of takes)button.onclick=()=>{
      const film=button.dataset.take==='film', early=button.dataset.take==='early';
      takes.forEach(b=>b.setAttribute('aria-pressed',String(b===button)));
      image.hidden=film;video.hidden=!film;
      if(film)video.play().catch(()=>{});
      else{
        video.pause();
        image.src=site('assets/journal/'+(early?'early-durza':'durza')+'.webp');
        image.alt=early?alt:'Durza with hollow cheeks and the glint of red in his eyes.';
      }
      note.textContent=film?'Watch his upper lip and eyelids as he speaks. The shadow beneath the cheek stays in place.':
        early?first:'The shadow now cuts sharply below the cheekbone. A pinpoint of red catches the light inside each socket.';
    };
  }
  const jump=$('.topic-menu');
  if(jump){
    document.addEventListener('click',e=>{if(!jump.contains(e.target))jump.open=false;});
    document.addEventListener('keydown',e=>{if(e.key==='Escape'&&jump.open){jump.open=false;jump.querySelector('summary').focus();}});
  }
  const collection=plates;
  for(const book of document.querySelectorAll('#journal .fieldbook')){
    const figures = [...book.querySelectorAll('figure[data-tab]')];
    const choices = el('div',null,'choices');
    choices.setAttribute('role','group');
    choices.setAttribute('aria-label',book.getAttribute('aria-label'));
    const select = index=>figures.forEach((figure,i)=>{
      figure.hidden = i!==index;
      if(figure.hidden)figure.querySelector('video')?.pause();
      choices.children[i].setAttribute('aria-pressed',String(i===index));
    });
    figures.forEach((figure,i)=>{
      const button=el('button',figure.dataset.tab);
      button.onclick=()=>{
        select(i);
        history.replaceState(null,'','#'+figure.id);
      };
      choices.append(button);
    });
    book.querySelector('h4').after(choices);
    function locate(){
      const chosen=figures.findIndex(f=>'#'+f.id===location.hash);
      if(chosen>=0){
        select(chosen);
        book.scrollIntoView({block:'start',behavior:'instant'});
      }else if(location.hash==='#speed'&&$('#speed'))$('#speed').open=true;
    }
    select(0);
    locate();
    window.addEventListener('hashchange',locate);
    window.addEventListener('load',locate,{once:true});
  }
  const zoomOut = $('#plate-less'), zoomIn = $('#plate-more'), fit = $('#plate-reset');
  const close = $('#plate-close');
  let current = 0, opener, scale = 1, x = 0, y = 0;
  const pointers = new Map();
  let start, moved, span;
  const limit = (v, range) => Math.max(-range, Math.min(range, v));
  function paint(){
    const w = glass.clientWidth, h = glass.clientHeight;
    // The two archery captures share one sheet. Fit the selected 16:9 panel.
    const panel = photo.dataset.panel;
    const nw = panel ? 16 : photo.naturalWidth||w, nh = panel ? 9 : photo.naturalHeight||h;
    const ratio = Math.min(w/nw,h/nh);
    photo.style.width = panel ? nw*ratio+'px' : '';
    photo.style.height = panel ? nh*ratio+'px' : '';
    photo.style.objectPosition = panel||'';
    x = limit(x, Math.max(0,(nw*ratio*scale-w)/2));
    y = limit(y, Math.max(0,(nh*ratio*scale-h)/2));
    photo.style.transform = 'translate('+x+'px,'+y+'px) scale('+scale+')';
    glass.classList.toggle('magnified',scale>1);
    fit.textContent = Math.round(scale*100)+'%';
    zoomOut.disabled = scale===1;
    zoomIn.disabled = scale===6;
  }
  function zoom(value, cx, cy){
    const rect = glass.getBoundingClientRect();
    const dx = cx==null ? 0 : cx-rect.left-rect.width/2;
    const dy = cy==null ? 0 : cy-rect.top-rect.height/2;
    const next = Math.max(1,Math.min(6,value));
    x = dx-(dx-x)*next/scale;
    y = dy-(dy-y)*next/scale;
    scale = next;
    paint();
  }
  const compare = $('#plate-compare');
  const study = plates.filter(p=>p.closest('.strip-row'));
  const variants = [...compare.children];
  const column = link=>study.indexOf(link)%variants.length;
  variants.forEach((btn,i)=>btn.onclick=()=>{
    display(current+i-column(collection[current]));
  });
  function display(i){
    const previous = collection[current];
    current = (i+collection.length)%collection.length;
    const link = collection[current], img = link.querySelector('img');
    compare.hidden = !study.includes(link);
    variants.forEach((btn,j)=>btn.setAttribute('aria-pressed',String(j===column(link))));
    $('#plate-title').textContent = link.dataset.plate;
    $('#plate-count').textContent = (current+1)+' / '+collection.length;
    $('#plate-caption').textContent = link.dataset.description ||
      link.closest('figure')?.querySelector('figcaption p')?.textContent || img?.alt || '';
    photo.alt = img?.alt || link.dataset.plate;
    if(link.dataset.panel)photo.dataset.panel=link.dataset.panel;
    else delete photo.dataset.panel;
    photo.src = link.href;
    pointers.clear();
    if(compare.hidden || !study.includes(previous) || !opener){
      x = y = 0;
      scale = 1;
    }
    paint();
  }
  photo.onload = paint;
  plates.forEach(link => {
    link.setAttribute('aria-haspopup','dialog');
    link.setAttribute('aria-label','Enlarge '+link.dataset.plate);
    link.addEventListener('click',e => {
      if(e.ctrlKey||e.shiftKey||e.metaKey||e.altKey)return;
      e.preventDefault();
      document.querySelectorAll('#journal video').forEach(v=>v.pause());
      opener = null;
      dialog.showModal();
      display(collection.indexOf(link));
      opener = link;
      close.focus({preventScroll:true});
    });
  });
  close.onclick = () => dialog.close();
  dialog.onclose = () => { pointers.clear(); opener?.focus({preventScroll:true}); };
  zoomOut.onclick = () => zoom(scale/1.5);
  zoomIn.onclick = () => zoom(scale*1.5);
  fit.onclick = () => zoom(1);
  $('#plate-prev').onclick = () => display(current-1);
  $('#plate-next').onclick = () => display(current+1);
  dialog.addEventListener('keydown',e=>{
    if(e.ctrlKey||e.metaKey||e.altKey)return;
    switch(e.key){
      case 'ArrowUp': case 'ArrowDown': {
        if(compare.hidden)return;
        const rowStep = (e.key==='ArrowUp'?-1:1)*variants.length;
        const target = (study.indexOf(collection[current])+rowStep+study.length)%study.length;
        display(collection.indexOf(study[target]));
        break;
      }
      case 'ArrowRight': display(current+1); break;
      case 'ArrowLeft': display(current-1); break;
      case '+': case '=': zoom(scale*1.5); break;
      case '-': zoom(scale/1.5); break;
      case '0': zoom(1); break;
      default: return;
    }
    e.preventDefault();
  });
  const distance = () => {
    const [a,b] = pointers.values();
    return Math.max(1, Math.hypot(b.x-a.x,b.y-a.y));
  };
  glass.addEventListener('pointerdown',e=>{
    if(e.button!==0)return;
    glass.setPointerCapture(e.pointerId);
    pointers.set(e.pointerId,{x:e.clientX,y:e.clientY});
    if(pointers.size===1){start={x:e.clientX,y:e.clientY};moved=false;}
    else{moved=true;span=distance();}
  });
  glass.addEventListener('pointermove',e=>{
    const last = pointers.get(e.pointerId);
    if(!last)return;
    pointers.set(e.pointerId,{x:e.clientX,y:e.clientY});
    if(pointers.size===2){
      const [a,b] = pointers.values(), d = distance();
      zoom(scale*d/span,(a.x+b.x)/2,(a.y+b.y)/2);
      span=d;
    }else if(pointers.size===1){
      moved ||= Math.hypot(e.clientX-start.x,e.clientY-start.y)>5;
      if(moved){x+=e.clientX-last.x;y+=e.clientY-last.y;paint();}
    }
  });
  glass.addEventListener('pointerup',e=>{
    if(!pointers.delete(e.pointerId))return;
    if(!pointers.size&&!moved)zoom(scale>1?1:2.5,e.clientX,e.clientY);
  });
  glass.addEventListener('lostpointercapture',e=>pointers.delete(e.pointerId));
  glass.addEventListener('wheel',e=>{
    if(e.ctrlKey||e.metaKey)return;
    e.preventDefault();
    zoom(scale*Math.exp(-e.deltaY*.002),e.clientX,e.clientY);
  },{passive:false});
  window.addEventListener('resize',()=>{if(dialog.open)paint()});

  // Download video only when a reader explicitly starts it.
  for(const link of plates.filter(p=>p.dataset.clip)){
    const image = link.querySelector('img');
    const video = el('video');
    video.controls = video.loop = video.muted = video.playsInline = true;
    video.preload = 'none';
    video.poster = image.src;
    video.hidden = true;
    video.setAttribute('aria-label',link.dataset.plate+' in motion, silent game footage');
    const row = el('div',null,'media-actions'), play = el('button'), enlarge = el('button','Enlarge still ↗');
    play.append(ico('film'),' Play clip');
    play.setAttribute('aria-label','Play clip of '+link.dataset.plate);
    enlarge.setAttribute('aria-label','Enlarge still of '+link.dataset.plate);
    enlarge.onclick = () => {link.click(); opener=enlarge;};
    function toggle(active){
      if(!active)video.pause();
      link.hidden=active;
      video.hidden=!active;
      play.replaceChildren(ico('film'),active?' Show still':' Play clip');
      play.setAttribute('aria-label',(active?'Show still of ':'Play clip of ')+link.dataset.plate);
      if(active){
        if(!video.hasAttribute('src'))video.src=link.dataset.clip;
        video.play().catch(err=>{if(err.name!=='AbortError')toggle(false)});
      }
    }
    play.onclick = () => toggle(video.hidden);
    row.append(play,enlarge);
    link.after(video,row);
  }
  const videos = [...document.querySelectorAll('#journal video')];
  videos.forEach(v=>v.addEventListener('play',()=>videos.forEach(other=>{if(other!==v)other.pause()})));
  if('IntersectionObserver' in window){
    const observer = new IntersectionObserver(entries=>entries.forEach(entry=>{
      if(!entry.isIntersecting)entry.target.pause();
    }));
    videos.forEach(v=>observer.observe(v));
  }
})();
