const show = (what, n) => { for (const d of document.querySelectorAll(`[data-count=${what}]`)) { d.textContent = n.toLocaleString(); d.parentElement.hidden = false; } };
// Visits: once a day per browser. If the counter doesn't answer, no number is shown.
(async () => {
  const day = new Date().toISOString().slice(0, 10), KEY = 'koru-visit'; let had = false;
  try { had = localStorage.getItem(KEY) === day; } catch {}
  const count = location.hostname === 'koru-reader.github.io' && !had && !navigator.webdriver;
  try {
    const r = await fetch(`https://abacus.jasoncameron.dev/${count ? 'hit' : 'get'}/koru-reader.github.io/visits`); if (!r.ok) return;
    const n = (await r.json()).value; if (!(n > 0)) return;
    if (count) try { localStorage.setItem(KEY, day); } catch {}
    show('visits', n);
  } catch {}
})();
// Downloads: a click on a download button on this site, once a day per browser (GitHub's own count also has every
// in-app update and every check of a release, so it isn't a count of people).
(async () => {
  const day = new Date().toISOString().slice(0, 10), KEY = 'koru-dl', live = location.hostname === 'koru-reader.github.io' && !navigator.webdriver;
  const url = what => `https://abacus.jasoncameron.dev/${what}/koru-reader.github.io/downloads`;
  try { const r = await fetch(url('get')); if (r.ok) { const n = (await r.json()).value; if (n > 0) show('downloads', n); } } catch {}
  document.addEventListener('click', e => {
    if (!live || !e.target.closest('[data-dl]')) return;
    try { if (localStorage.getItem(KEY) === day) return; localStorage.setItem(KEY, day); } catch {}
    fetch(url('hit'), { keepalive: true }).catch(() => {});
  });
})();
// Finds the newest downloads on GitHub. Without it (or without GitHub answering) the links already in the page still work.
(async () => {
  let list;
  try { const r = await fetch('https://api.github.com/repos/Koru-reader/koru-reader.github.io/releases?per_page=40'); if (!r.ok) return; list = await r.json(); } catch { return; }
  const num = v => v.split('.').map(Number), order = (x, y) => { const a = num(x.v), b = num(y.v); return b[0] - a[0] || b[1] - a[1] || b[2] - a[2]; };
  const pick = (tag, file) => list.filter(r => !r.draft && !r.prerelease && tag.test(r.tag_name))
    .map(r => ({ v: tag.exec(r.tag_name)[1], a: r.assets.find(a => file.test(a.name)) })).filter(x => x.a).sort(order)[0];
  function put(kind, x, text) {
    if (!x || !x.a.browser_download_url.startsWith('https://github.com/Koru-reader/koru-reader.github.io/')) return;
    for (const b of document.querySelectorAll(`[data-dl=${kind}]`)) {
      b.href = x.a.browser_download_url; b.classList.remove('off'); b.removeAttribute('aria-disabled');
      const t = b.querySelector('span'), s = t.querySelector('small');
      s.textContent = `Version ${x.v}, ${Math.round(x.a.size / 1048576)} MB`;
      if (text) t.firstChild.textContent = text;
    }
    for (const n of document.querySelectorAll(`[data-when=${kind}]`)) n.textContent = n.dataset.ready;
  }
  put('win', pick(/^v(\d+\.\d+\.\d+)$/, /^Koru-Setup-[\d.]+\.exe$/));
  put('android', pick(/^v(\d+\.\d+\.\d+)$/, /^Koru\.apk$/));
  put('studio', pick(/^studio-v(\d+\.\d+\.\d+)$/, /^Koru-Studio-Setup-[\d.]+\.exe$/), 'Download Studio');   // by itself, once Studio is released
})();
