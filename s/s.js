// A Koru link's page. What was shared is in the part of the address after the #, which browsers never send to any server: it's
// only read here, in this browser. Anyone can write such a link, so everything in it is checked and only ever shown as text.
(() => {
  const $ = id => document.getElementById(id), phone = /Android/i.test(navigator.userAgent), pc = /Windows/i.test(navigator.userAgent);
  const text = v => typeof v === 'string' ? v.replace(/[\u0000-\u001f\u007f\u200b-\u200f\u202a-\u202e\u2066-\u2069]/g, ' ').trim().slice(0, 160) : '';
  function read() {
    const d = location.hash.slice(1); if (!/^[A-Za-z0-9_-]{8,4000}$/.test(d)) return null;
    try {
      const a = JSON.parse(new TextDecoder('utf-8', { fatal: true }).decode(Uint8Array.from(atob(d.replace(/-/g, '+').replace(/_/g, '/')), c => c.charCodeAt(0))));
      if (!Array.isArray(a) || a[0] !== 1 || !text(a[3])) return null;
      return { d, title: text(a[3]), cover: typeof a[4] === 'string' && /^https:\/\/[^\s"'<>\\]{4,700}$/.test(a[4]) ? a[4] : '' };
    } catch { return null; }
  }
  function draw() {
    const s = read();
    $('open').hidden = !s; $('hint').hidden = true;
    $('cover').hidden = true; $('fox').hidden = false;
    for (const k of ['win', 'android']) for (const b of document.querySelectorAll(`.get [data-dl=${k}]`)) b.hidden = k === 'win' ? phone : pc;
    if (!s) { $('title').textContent = 'This link is missing its series'; $('lead').textContent = 'It may have been cut short when it was copied. Ask for it again, or have a look at Koru.'; return; }
    document.title = s.title + ' · Koru';
    $('title').textContent = s.title;
    $('lead').textContent = 'Someone shared this with you from Koru, a manga and manhwa reader for Windows and Android.';
    if (s.cover) { const im = $('cover'); im.onload = () => { if (im.naturalWidth > 40) { im.hidden = false; $('fox').hidden = true; } }; im.referrerPolicy = 'no-referrer'; im.src = s.cover; }
    $('open').href = 'koru-reader://s/' + s.d;
  }
  // nothing on the page can tell whether Koru is there: if the page is still in front a moment later, it says what to do
  $('open').addEventListener('click', () => { setTimeout(() => { if (!document.hidden) $('hint').hidden = false; }, 1800); });
  addEventListener('hashchange', draw); draw();
})();
