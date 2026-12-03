const grid = document.getElementById('grid');
const empty = document.getElementById('empty');
const q = document.getElementById('q');
let apps = [];

function render() {
  const t = q.value.trim().toLowerCase();
  const list = apps.filter(a => (a.name + ' ' + (a.description || '')).toLowerCase().includes(t));
  grid.replaceChildren(...list.map(card));
  empty.hidden = list.length > 0;
}

function card(a) {
  const el = document.createElement('a');
  el.className = 'card';
  el.href = a.repo;
  el.target = '_blank';
  el.rel = 'noopener';

  const img = document.createElement('img');
  img.src = a.logo; img.alt = a.name; img.loading = 'lazy';

  const h = document.createElement('h2'); h.textContent = a.name;
  const p = document.createElement('p'); p.textContent = a.description || '';

  const dl = document.createElement('a');
  dl.className = 'dl';
  dl.href = a.logo;
  dl.download = a.logo.split('/').pop();
  dl.title = 'Tải logo';
  dl.setAttribute('aria-label', 'Tải logo ' + a.name);
  dl.textContent = '⬇';
  dl.addEventListener('click', e => e.stopPropagation()); // không mở repo khi bấm tải

  el.append(img, h, p, dl);
  return el;
}

q.addEventListener('input', render);
fetch('apps.json').then(r => r.json()).then(d => { apps = d; render(); });
