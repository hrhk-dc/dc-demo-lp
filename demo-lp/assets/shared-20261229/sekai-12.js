

/* ポップ・EC 10万円（フォルダ型）：①各フォルダを「最後まで読める位置」で上に留める（背の高いフォルダは下端で留まり、次のフォルダが重なる）
   ②ヒーローを過ぎたら白いヘッダーバーを出す */
(function () {
  let cur = null, ro = null, sc = null;
  function scroller(site) { /* 実際にスクロールしている入れ物（モーダル）。無ければ null＝ページ自体のスクロール（ページ単体の表示） */
    let c = site.parentElement;
    while (c && c !== document.body && c !== document.documentElement) {
      if (/(auto|scroll)/.test(getComputedStyle(c).overflowY) && c.scrollHeight > c.clientHeight + 1) return c;
      c = c.parentElement;
    }
    return null;
  }
  function barH() { const b = cur && cur.querySelector('.pf-bar'); return b ? b.offsetHeight : 64; }
  function setTops(site) {
    const vh = sc ? sc.clientHeight : window.innerHeight;
    site.style.setProperty('--pf-bh', barH() + 'px');
    const fill = Math.max(0, vh - barH() - 20);
    site.querySelectorAll('.pf-folder').forEach((f) => {
      /* 各フォルダはヘッダーの下から画面下端まで届く高さにそろえる（短いフォルダが長いフォルダに被さった時、下の残りがはみ出して見えないように） */
      if (f.style.minHeight !== fill + 'px') f.style.minHeight = fill + 'px';
      f.style.setProperty('--pft', Math.min(0, vh - barH() - f.offsetHeight - 20) + 'px');
    });
  }
  /* 写真の帯：①縦スクロールで章が画面を通過する間に左へ流れる ②横スワイプ・ドラッグ・横ホイールでも動かせる（複製は作らない）。
     横に動かした分は「ずらし量」として持ち、縦スクロールの流れに足す。端を越えた分はずらし量から差し引くので、縦スクロールに戻っても位置が飛んだり、端で止まったまま動かない区間ができたりしない */
  const SH = new WeakMap();
  function stripX(st) {
    const tr = st.firstElementChild; if (!tr) return;
    const vh = sc ? sc.clientHeight : window.innerHeight;
    const r = st.getBoundingClientRect(); const over = Math.max(0, tr.scrollWidth - st.clientWidth);
    const p = Math.min(1, Math.max(0, (vh - r.top) / (vh + r.height)));
    const o = SH.get(st) || { m: 0 }; const base = -over * p;
    const x = Math.min(0, Math.max(-over, base + o.m)); o.m = x - base; SH.set(st, o);
    tr.style.transform = 'translate3d(' + x.toFixed(1) + 'px,0,0)';
  }
  function strips() { cur.querySelectorAll('.pf-strip').forEach(stripX); }
  function bindStrip(st) {
    if (st.dataset.pfDrag) return; st.dataset.pfDrag = '1';
    let down = null, moved = false;
    const nudge = (dx) => { const o = SH.get(st) || { m: 0 }; o.m += dx; SH.set(st, o); stripX(st); };
    st.addEventListener('pointerdown', (e) => { if (e.button) return; down = { x: e.clientX, y: e.clientY, id: e.pointerId, h: null }; moved = false; });
    st.addEventListener('pointermove', (e) => {
      if (!down || e.pointerId !== down.id) return;
      const dx = e.clientX - down.x, dy = e.clientY - down.y;
      if (down.h === null) { if (Math.abs(dx) < 6 && Math.abs(dy) < 6) return; down.h = Math.abs(dx) > Math.abs(dy); if (down.h) { try { st.setPointerCapture(e.pointerId); } catch (_) {} st.classList.add('pf-dragging'); } }
      if (!down.h) return;
      e.preventDefault(); moved = true; nudge(dx); down.x = e.clientX; down.y = e.clientY;
    });
    const up = (e) => { if (down && e.pointerId === down.id) { down = null; st.classList.remove('pf-dragging'); } };
    st.addEventListener('pointerup', up); st.addEventListener('pointercancel', up);
    st.addEventListener('click', (e) => { if (moved) { e.preventDefault(); e.stopPropagation(); moved = false; } }, true);
    st.addEventListener('dragstart', (e) => e.preventDefault());
    st.addEventListener('wheel', (e) => { if (Math.abs(e.deltaX) > Math.abs(e.deltaY)) { e.preventDefault(); nudge(-e.deltaX); } }, { passive: false });
  }
  function onScroll() {
    if (!cur) return;
    strips();
    const sh = cur.querySelector('.pf-sheet'); if (!sh) return;
    cur.classList.toggle('pf-scrolled', sh.getBoundingClientRect().top < barH() + 10);
  }
  function fonts() { /* 参考サイトと同じ書体（Zen Kaku Gothic New・Staatliches・YakuHanJP）を、ポップ・EC 10万円を開いた時だけ読み込む */
    if (document.getElementById('pf-fonts')) return;
    [['pf-fonts', 'https://fonts.googleapis.com/css2?family=Staatliches&family=Zen+Kaku+Gothic+New:wght@500;700;900&display=block'], ['pf-yakuhan', 'https://cdn.jsdelivr.net/npm/yakuhanjp@4.1.1/dist/css/yakuhanjp.css']].forEach(([id, href]) => {
      const l = document.createElement('link'); l.id = id; l.rel = 'stylesheet'; l.href = href; document.head.appendChild(l);
    });
  }
  function sync() {
    const st = document.querySelector('.smp-gen-site.gnb-pop.glv3 .pf-stage');
    const site = st ? st.closest('.smp-gen-site') : null;
    if (site && site === cur) { /* 表示の仕方（モーダル／ページ単体）が変わったら、スクロールを拾う先を切り替える */
      const s2 = scroller(site);
      if (s2 !== sc) { (sc || window).removeEventListener('scroll', onScroll); sc = s2; (sc || window).addEventListener('scroll', onScroll, { passive: true }); setTops(site); onScroll(); }
      return;
    }
    if (site === cur) return;
    if (ro) { ro.disconnect(); ro = null; }
    if (sc) sc.removeEventListener('scroll', onScroll); window.removeEventListener('scroll', onScroll); sc = null;
    cur = site; if (!site) return;
    fonts();
    sc = scroller(site);
    (sc || window).addEventListener('scroll', onScroll, { passive: true }); /* ページ単体の表示ではページ自体のスクロール */
    site.querySelectorAll('.pf-strip').forEach(bindStrip);
    if (window.ResizeObserver) { ro = new ResizeObserver(() => setTops(site)); site.querySelectorAll('.pf-folder').forEach((f) => ro.observe(f)); }
    setTops(site); onScroll();
  }
  window.addEventListener('resize', () => { if (cur) { setTops(cur); onScroll(); } });
  const start = () => { new MutationObserver(sync).observe(document.body, { childList: true, subtree: true, attributes: true, attributeFilter: ['hidden'] }); setInterval(sync, 1000); sync(); };
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start); else start();
})();

