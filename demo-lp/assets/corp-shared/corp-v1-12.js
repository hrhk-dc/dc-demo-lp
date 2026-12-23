

/* ポップ・EC 10万円（.pk-stage・フォルダ型）の動き。見出し・本文・写真は画面に入ったら時間で最後まで出きる（止めても薄いまま残らない）。
   ①白いカードが重なったら丸いヘッダーを出す ②ヒーローの花がスクロールで回りながら沈む ③見出しの行・本文・写真の額
   ④フォルダは上に留まって重なり、奥のフォルダは少し縮んで暗くなる（中身が長いフォルダは最後まで読めてから留まる）
   ⑤流れの線が伸びて番号が灯る ⑥商品棚：矢印・ドラッグ・スワイプ・進み具合・絞り込み ⑦流れる店名はスクロールの速さで傾く（横に流れる帯は自動で流れるだけで、縦のスクロールでは横に動かさない） */
(function () {
  let cur = null, curSt = null, sc = null, raf = 0, it = null, lastY = null, sk = 0;
  const RM = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  const clamp = (v, a, b) => (v < a ? a : v > b ? b : v);
  function scroller(site) {
    let c = site.parentElement;
    while (c && c !== document.body && c !== document.documentElement) {
      if (/(auto|scroll)/.test(getComputedStyle(c).overflowY) && c.scrollHeight > c.clientHeight + 1) return c;
      c = c.parentElement;
    }
    return null;
  }
  const vh = () => (sc ? sc.clientHeight : window.innerHeight);
  /* 貼り付き（sticky）の基準と同じ所から測る：スクロール枠の枠線と上の余白の内側 */
  const top0 = () => (sc ? sc.getBoundingClientRect().top + sc.clientTop + (sc.__pkPad != null ? sc.__pkPad : (sc.__pkPad = parseFloat(getComputedStyle(sc).paddingTop) || 0)) : 0);
  const sy = () => (sc ? sc.scrollTop : window.scrollY);
  function prog(el, a, b) { const y = (el.getBoundingClientRect().top - top0()) / vh(); return clamp((a - y) / (a - b), 0, 1); }
  function set(el, k, v, u) { const s = v.toFixed(3) + (u || ''); const m = el.__pk || (el.__pk = {}); if (m[k] !== s) { m[k] = s; el.style.setProperty(k, s); } }
  function fonts() {
    if (document.getElementById('pk-fonts')) return;
    const l = document.createElement('link'); l.id = 'pk-fonts'; l.rel = 'stylesheet';
    l.href = 'https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@700;800&family=Zen+Kaku+Gothic+New:wght@500;700;900&display=swap';
    document.head.appendChild(l);
  }
  function collect(site) {
    const q = (s) => Array.from(site.querySelectorAll(s));
    return {
      hero: site.querySelector('.pk-hero'), heroFl: site.querySelector('.pk-hero-fl'), win: site.querySelector('.pk-hero-win'), hbg: site.querySelector('.pk-hero-bg'), rails: q('.pk-stage [data-pk-rail]'), prog: site.querySelector('.pk-progress'), stage: site.querySelector('.pk-stage'), intro: site.querySelector('.pk-intro'), bar: site.querySelector('.pk-bar'),
      up: q('.pk-stage [data-pk="up"]'), heads: q('.pk-stage .pk-h').map((h) => ({ h, ls: Array.from(h.querySelectorAll('[data-pk="ln"]')) })),
      clip: q('.pk-stage [data-pk="clip"]'), par: q('.pk-stage [data-pk-par]'), folders: q('.pk-stage .pk-folder'),
      flow: site.querySelector('.pk-steps'), steps: q('.pk-steps li'), prods: q('.pk-prod'), mq: site.querySelector('.pk-mq-t'),
      rv: q('.pk-stage [data-pk="up"], .pk-stage [data-pk="clip"], .pk-stage .pk-h, .pk-stage .pk-prod, .pk-stage .pk-chips, .pk-stage .pk-card > .pk-note:not([data-pk]), .pk-stage .pk-opts .m6-f'),
      shelf: site.querySelector('.pk-shelf'), pbar: site.querySelector('.pk-prog')
    };
  }
  function frame() {
    raf = 0; if (!cur || !it) return;
    const V = vh(), T = top0();
    if (it.intro) cur.classList.toggle('pk-scrolled', it.intro.getBoundingClientRect().top - T < 90);
    /* フォルダの留まる位置：短いものはヘッダーの下、長いものは下端が画面の下に来た所で留まる */
    const barH = it.bar ? it.bar.offsetTop + it.bar.offsetHeight + 14 : 96;
    const tops = it.folders.map((f) => { const st = Math.min(barH, V - f.offsetHeight - 16); set(f, '--st', st, 'px'); return st; });
    /* 背の高い紙は、上（barH）に来たらつまみ・見出しの帯をそこで止め、中身だけを紙の中で流す。紙の終わりが来たら一緒に上へ抜ける */
    it.folders.forEach((f) => {
      const inn = f.firstElementChild, ft = f.getBoundingClientRect().top - T, fh = inn.querySelector('.pk-fhead'), bd = fh && fh.parentElement;
      const cap = fh ? Math.max(0, f.offsetHeight - (bd.offsetTop + fh.offsetTop + fh.offsetHeight) - 140) : 0;
      const pin = clamp(Math.round(barH - ft), 0, cap);
      set(inn, '--pin', pin, 'px'); inn.classList.toggle('pk-pinned', pin > 0);
    });
    reveal();
    if (RM) return;
    if (it.bar && it.stage) { const r = it.stage.getBoundingClientRect(); set(it.bar, '--pg', clamp((T - r.top) / Math.max(1, r.height - V), 0, 1)); }
    if (it.heroFl && it.hero) { const y = sy(), d = clamp(y / V, 0, 1.2); set(it.heroFl, '--hy', d * 120, 'px'); set(it.heroFl, '--hr', d * 60, 'deg'); if (it.win) set(it.win, '--sy', -d * 80, 'px'); if (it.hbg) set(it.hbg, '--bgy', d * 120, 'px'); }
    it.par.forEach((el) => { const r = el.parentElement.getBoundingClientRect(), c = (r.top - T + r.height / 2) / V - 0.5, f = parseFloat(el.getAttribute('data-pk-par')) || 0.07; el.style.transform = 'translate3d(0,' + (-c * f * 100).toFixed(2) + '%,0)'; });
    /* 奥のフォルダ：次のフォルダが上がってくるほど少し暗く、中身は薄く（はみ出して見える文字を消す） */
    it.folders.forEach((f, i) => {
      set(f, '--tp', prog(f, 1.0, 0.72));
      const inn = f.firstElementChild, nx = it.folders[i + 1];
      if (!nx) { set(inn, '--br', 1); inn.classList.remove('pk-covered'); return; }
      const nTop = nx.getBoundingClientRect().top - T, st = tops[i + 1], d = clamp(1 - (nTop - st) / Math.max(1, V * 0.55), 0, 1);
      set(inn, '--br', 1 - d * 0.08); inn.classList.toggle('pk-covered', d >= 0.97);
    });
  }
  /* 出現：画面に少しでも入ったら（もう通り過ぎた所も）一度だけ、時間で最後まで出きる。同じ時に入ったものは少しずつ遅らせて順に出す */
  function reveal() {
    if (!it) return;
    const V = vh(), T = top0(); let k = 0;
    if (it.rv.length) it.rv = it.rv.filter((el) => {
      const r = el.getBoundingClientRect(); if (!r.width && !r.height) return true;
      if (r.top - T >= V) return true;
      if (r.bottom - T > 0) { el.style.setProperty('--rd', String(Math.min(k++, 6))); setTimeout(() => el.style.removeProperty('--rd'), 1900); }
      el.classList.add('is-in'); return false;
    });
    if (it.flow && !it.flow.classList.contains('is-in') && it.flow.getBoundingClientRect().top - T < V) {
      it.flow.classList.add('is-in'); it.steps.forEach((li, i) => setTimeout(() => li.classList.add('on'), 260 + i * 300));
    }
  }
  const onScroll = () => { if (!raf) raf = requestAnimationFrame(frame); };
  function shelfBar() {
    const s = it && it.shelf, b = it && it.pbar; if (!s || !b) return;
    const mx = s.scrollWidth - s.clientWidth, w = mx > 0 ? s.clientWidth / s.scrollWidth : 1;
    b.style.setProperty('--w', w.toFixed(3)); b.style.setProperty('--x', (mx > 0 ? (s.scrollLeft / mx) * (1 / w - 1) : 0).toFixed(3));
  }
  function bindShelf(site) {
    const s = site.querySelector('.pk-shelf'); if (!s || s.dataset.pkb) return; s.dataset.pkb = '1';
    s.addEventListener('scroll', shelfBar, { passive: true });
    const step = () => { const c = s.querySelector('.pk-prod:not(.out)'); return c ? c.offsetWidth + (parseFloat(getComputedStyle(c.parentElement).columnGap) || 20) : 300; };
    site.querySelectorAll('.pk-sarr').forEach((b) => b.addEventListener('click', () => s.scrollBy({ left: step() * (+b.dataset.d), behavior: 'smooth' })));
    let down = null, moved = false;
    s.addEventListener('pointerdown', (e) => { if (e.pointerType !== 'mouse' || e.button) return; down = { x: e.clientX, l: s.scrollLeft }; moved = false; });
    window.addEventListener('pointermove', (e) => { if (!down) return; const dx = e.clientX - down.x; if (!moved && Math.abs(dx) > 5) { moved = true; s.classList.add('drag'); } if (moved) s.scrollLeft = down.l - dx; });
    window.addEventListener('pointerup', () => { if (!down) return; down = null; if (moved) { s.classList.remove('drag'); const st = step(); s.scrollTo({ left: Math.round(s.scrollLeft / st) * st, behavior: 'smooth' }); } });
    s.addEventListener('click', (e) => { if (moved) { e.preventDefault(); e.stopPropagation(); moved = false; } }, true);
    s.addEventListener('dragstart', (e) => e.preventDefault());
    site.querySelectorAll('.pk-chip').forEach((c) => c.addEventListener('click', () => {
      site.querySelectorAll('.pk-chip').forEach((x) => x.classList.toggle('on', x === c));
      const f = c.dataset.f;
      site.querySelectorAll('.pk-prod').forEach((p) => { const show = !f || (' ' + p.dataset.tags + ' ').indexOf(' ' + f + ' ') >= 0; p.classList.toggle('out', !show); p.classList.remove('in2'); if (show) { void p.offsetWidth; p.classList.add('in2'); } });
      s.scrollTo({ left: 0 }); shelfBar(); onScroll();
    }));
  }
  /* 追加の項目（クーポン・SNS連携など）は、フォルダの後ろ（流れる店名の前）へ移す */
  function bindHero(site) {
    const h = site.querySelector('.pk-hero'); if (!h || h.dataset.pkb || RM) return; h.dataset.pkb = '1';
    const els = Array.from(h.querySelectorAll('[data-pk-depth]'));
    h.addEventListener('pointermove', (e) => { if (e.pointerType !== 'mouse') return; const r = h.getBoundingClientRect(), x = (e.clientX - r.left) / r.width - 0.5, y = (e.clientY - r.top) / r.height - 0.5;
      els.forEach((el) => { const d = parseFloat(el.dataset.pkDepth) || 0.5; el.style.setProperty('--mx', (-x * d * 46).toFixed(1) + 'px'); el.style.setProperty('--my', (-y * d * 34).toFixed(1) + 'px'); }); });
    h.addEventListener('pointerleave', () => els.forEach((el) => { el.style.setProperty('--mx', '0px'); el.style.setProperty('--my', '0px'); }));
  }
  function bindTilt(site) {
    if (RM) return;
    site.querySelectorAll('.pk-stage [data-pk-tilt]').forEach((el) => {
      if (el.dataset.pkt) return; el.dataset.pkt = '1';
      el.addEventListener('pointermove', (e) => { if (e.pointerType !== 'mouse') return; const r = el.getBoundingClientRect(), x = (e.clientX - r.left) / r.width - 0.5, y = (e.clientY - r.top) / r.height - 0.5; el.classList.add('tilting'); el.style.transform = 'perspective(800px) rotateY(' + (x * 12).toFixed(2) + 'deg) rotateX(' + (-y * 10).toFixed(2) + 'deg) scale(1.03)'; });
      el.addEventListener('pointerleave', () => { el.classList.remove('tilting'); el.style.transform = ''; });
    });
  }
  function place(site) {
    const st = site.querySelector('.pk-stage'), mq = st && st.querySelector('.pk-mq'); if (!mq) return;
    const secs = site.querySelectorAll(':scope > .gs-sec'); if (!secs.length) return;
    let box = st.querySelector(':scope > .pk-opts'); if (!box) { box = document.createElement('div'); box.className = 'pk-opts'; st.insertBefore(box, mq); }
    secs.forEach((s) => box.appendChild(s));
  }
  function sizes() { if (cur) cur.style.setProperty('--pk-vh', vh() + 'px'); }
  function detach() { (sc || window).removeEventListener('scroll', onScroll); sc = null; it = null; lastY = null; }
  function sync() {
    const st = document.querySelector('.smp-gen-site.gnb-pop.glv3 .pk-stage');
    const site = st ? st.closest('.smp-gen-site') : null;
    if (st && st === curSt) {
      const s2 = scroller(site);
      if (s2 !== sc) { (sc || window).removeEventListener('scroll', onScroll); sc = s2; (sc || window).addEventListener('scroll', onScroll, { passive: true }); sizes(); onScroll(); }
      return;
    }
    if (!st && !curSt) return;
    detach(); cur = site; curSt = st; if (!site) return;
    fonts(); place(site);
    sc = scroller(site); it = collect(site); sizes();
    site.querySelectorAll('.pk-stage .pk-h').forEach((h) => h.querySelectorAll('[data-pk="ln"]').forEach((l, i) => l.style.setProperty('--li', String(i))));
    if (RM) { it.rv.forEach((el) => el.classList.add('is-in')); it.rv = []; if (it.flow) it.flow.classList.add('is-in'); it.steps.forEach((li) => li.classList.add('on')); }
    site.classList.add('pk-rv-on');
    (sc || window).addEventListener('scroll', onScroll, { passive: true });
    bindShelf(site); bindHero(site); bindTilt(site); shelfBar(); frame();
  }
  window.addEventListener('resize', () => { if (cur) { sizes(); shelfBar(); onScroll(); } });
  setInterval(() => { if (it) reveal(); }, 300);
  const start = () => { new MutationObserver(sync).observe(document.body, { childList: true, subtree: true, attributes: true, attributeFilter: ['hidden'] }); setInterval(sync, 1000); sync(); };
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start); else start();
})();

