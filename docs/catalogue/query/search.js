'use strict';
const el = id => document.getElementById(id);
const query = el('q'), kind = el('kind'), perPage = 10;
let files = [], matches = [], page = 0;

function copy(button, value) {
  const original = button.textContent;
  button.disabled = true;
  navigator.clipboard.writeText(value).then(() => {
    button.textContent = 'Copied';
  }).catch(() => {
    button.textContent = 'Clipboard unavailable';
  }).finally(() => setTimeout(() => {
    button.textContent = original;
    button.disabled = button === el('copy') && !matches.length;
  }, 1600));
}
for (const b of document.querySelectorAll('[data-copy]')) {
  b.onclick = () => copy(b, el(b.dataset.copy).textContent);
}

function element(tag, text, url) {
  const node = document.createElement(tag);
  node.textContent = text;
  if (url) node.href = url;
  return node;
}
function row(r) {
  const li = element('li', '');
  const details = element('div', '');
  const ids = r.applies_to.split('|');
  if (['shader','curve'].includes(r.kind)) {
    details.append(element('strong', r.title));
    const uses = element('small','For ');
    for (const id of ids) uses.append(element('a', id, '../?asset=' + encodeURIComponent(id)), ' ');
    details.append(uses);
  } else {
    details.append(element('a', r.title, '../?asset=' + encodeURIComponent(r.asset_id)));
  }
  const facts = [r.download_url.split('/').pop()];
  if (r.level) facts.push('LOD ' + r.level);
  if (r.triangles) facts.push(Number(r.triangles).toLocaleString('en-US') + ' triangles');
  if (r.width_px) facts.push(r.width_px + ' × ' + r.height_px);
  if (r.clips) facts.push(r.clips.split('|').length + ' clips');
  if (r.fps) facts.push(r.fps + ' fps');
  if (r.motion && !r.clips) facts.push(r.motion.replaceAll('|', ' + '));
  details.append(element('small', facts.join(' · ')));
  const size = r.bytes < 1000000 ? Math.ceil(r.bytes / 1000) + ' KB' : (r.bytes / 1000000).toFixed(1) + ' MB';
  const link = element('a', r.format + ' ↗', r.download_url);
  link.setAttribute('aria-label', 'Download ' + facts[0]);
  link.append(element('small',size));
  li.append(element('span', r.kind), details, link);
  return li;
}
function visible() { return matches.slice(page * perPage, (page + 1) * perPage); }
function render() {
  const count = matches.length;
  el('results').replaceChildren(...visible().map(row));
  el('total').textContent = count ? count.toLocaleString('en-US') + (count === 1 ? ' file' : ' files') : 'No files found. Try another term or reset.';
  el('copy').disabled = !count;
  el('prev').disabled = page === 0;
  el('next').disabled = (page + 1) * perPage >= count;
  el('page').textContent = count ? (page + 1) + ' / ' + Math.ceil(count / perPage) : '';
}
function filter() {
  const params = new URLSearchParams();
  if (query.value) params.set('q', query.value);
  if (kind.value) params.set('kind', kind.value);
  history.replaceState(null, '', location.pathname + (params.size ? '?' + params : '') + location.hash);
  const terms = query.value.trim().toLowerCase().split(/[\s_-]+/);
  matches = files.filter(({r, text}) => {
    const type = kind.value === 'motion' ? r.motion : !kind.value || r.kind === kind.value;
    return type && terms.every(term => text.includes(term));
  }).map(item => item.r);
  page = 0;
  render();
}
function preset(url) {
  const params = new URL(url).searchParams;
  query.value = params.get('q') || '';
  kind.value = params.get('kind') || '';
  if (!kind.value) kind.value = '';
  filter();
}
function fields(line) {
  // The generator enforces one physical line per record. Respect CSV quotes and doubled quotes.
  return Array.from((line + ',').matchAll(/(?:"((?:[^"]|"")*)"|([^,]*)),/g),
    m => m[1] === undefined ? m[2] : m[1].replaceAll('""','"'));
}
async function start() {
  const response = await fetch('../assets.csv');
  if (!response.ok) throw new Error('Missing catalogue');
  const [header, ...lines] = (await response.text()).trimEnd().split(/\r?\n/);
  const keys = fields(header);
  if (!keys.includes('applies_to')) throw new Error('Old catalogue');
  files = lines.map(line => {
    const values = fields(line);
    if (values.length !== keys.length) throw new Error('Invalid row');
    const r = Object.fromEntries(keys.map((key,i) => [key, values[i]]));
    const text = [r.title,r.asset_id,r.category,r.collection,r.kind,r.applies_to,r.surface,
      r.clips,r.motion,r.texture_map,r.format,r.download_url.split('/').pop(),
      r.level && 'lod' + r.level, r.width_px, r.height_px].join(' ').toLowerCase();
    return {r, text};
  });
  preset(location.href);
  query.oninput = kind.onchange = filter;
  el('clear').onclick = () => { query.value = kind.value = ''; filter(); query.focus(); };
  for (const a of document.querySelectorAll('.presets a')) a.onclick = event => {
    if (event.ctrlKey || event.metaKey || event.shiftKey) return;
    event.preventDefault();
    preset(a.href);
  };
  for (const [id,step] of [['prev',-1],['next',1]]) el(id).onclick = () => {
    page += step;
    render();
    el('total').scrollIntoView({block:'start', behavior:'instant'});
  };
  el('copy').onclick = () => copy(el('copy'), JSON.stringify(visible()));
}
start().catch(() => { el('total').textContent = 'Could not load the index. Refresh or use the CSV link above.'; });
