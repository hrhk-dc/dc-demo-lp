

/* MISERU+ 10万円(.glv3) 全型共通：スクロールで現れる文字（見出し・本文）を、時間ではなくスクロール位置に連動させる
   スクロールすればすぐ出て、止まればその位置で止まり、戻せば戻る。ぼかしもスクロール位置に連動。
   各型の出現の仕組み（m6-f / tq / lq など）で「出す対象」になっている文字要素を見つけ、時間の transition を止めて
   不透明度（とぼかし）をスクロール位置から毎フレーム決める。写真・ヒーロー・オープニング等は対象外。
   生成ごとに適用・表示されなくなったら元に戻す。 */
(() => {
  'use strict';
  const PHOTO = /(^|\s|-)(ph|photo|photos|slide|slides|scene|collage|img|zoom|stage|bg|art|wave|marquee|track|seal)(\s|$|-)/i;
  const START = 1.0, END = 0.72, BLUR = 8; /* 要素の上端が画面の下端(1.0)に来たら出始め、画面の72%の高さで出切る */
  let cur = null;
  const clamp = (v, a, b) => (v < a ? a : v > b ? b : v);
  function collect(site) {
    const out = [];
    if (site.classList.contains('gq')) return out; /* 世界観10万（.gq）は独自の出現（時間で0.8秒）を使うため対象外 */
    if (site.classList.contains('lay-lp')) return out; /* LP10万（.lay-lp）は独自の出現（画面に入ったら一度だけ出きる）を使うため対象外 */
    site.querySelectorAll('*').forEach((el) => {
      if (el.closest('.m6-open, .gs-floatbar, header, .gw-header, .gw-hero, .gs-hero, .gc-hero, .lp-hero3, .st-hero, .m6-split')) return; /* 2分割の言葉は各型の2分割の処理が濃さを決める（二重に書き換えない） */
      const cs = getComputedStyle(el);
      if (!/(opacity|filter|all)/.test(cs.transitionProperty)) return;
      const d = cs.transitionDuration.split(',').map((t) => parseFloat(t) * (t.trim().endsWith('ms') ? 0.001 : 1));
      const max = Math.max(...d); if (max < 0.5 || max > 3) return;
      const cls = typeof el.className === 'string' ? el.className : '';
      if (PHOTO.test(cls) || el.querySelector('img, .gs-photo, .gw-ph, .gc-ph')) return;
      if (!el.textContent.trim()) return;
      out.push({ el, blur: /(filter|all)/.test(cs.transitionProperty) && /blur/.test(cs.filter + ' ' + (el.matches('.m6-f') ? 'blur' : '')) || el.matches('.m6-f'), p: -1 });
    });
    return out;
  }
  function start(site) {
    if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) return null; /* 動きを減らす設定では各型の通常表示のまま */
    if (site.querySelector('.pk-stage')) return null; /* ポップ・EC 10万（.pk-stage）は独自の出現（画面に入ったら時間で出きる）を使うので対象外 */
    if (site.classList.contains('wk')) return null; /* 和モダン10万（wk）は独自の出現（画面に入ったら出きって止まる）を使うので対象外 */
    if (site.classList.contains('lay-lp')) return null; /* LP10万も独自の出現を使うので対象外 */
    const items = collect(site); let raf = 0, dead = false;
    const wd = site.classList.contains('gworld'); const end = wd ? 0.94 : END; /* 世界観：ぼかしは使わず、画面の下から6%でくっきり出きる */ /* 世界観10万：少しスクロールしたらすぐ出きる（画面の下から10%で出きる） */
    items.forEach((it) => { it.el.style.setProperty('transition', 'none', 'important'); if (wd) it.blur = false; });
    let fc = 0; const seen = new Set(items.map((it) => it.el));
    const loop = () => {
      if (dead) return;
      if (wd && (++fc % 45) === 0) collect(site).forEach((it) => { if (seen.has(it.el)) return; seen.add(it.el); it.blur = false; it.el.style.setProperty('transition', 'none', 'important'); items.push(it); }); /* 後から文字用のクラスが付いた要素も同じ動きにする */
      const vh = window.innerHeight;
      for (const it of items) {
        const r = it.el.getBoundingClientRect();
        if (!r.width && !r.height) continue;
        const p = clamp((START * vh - r.top) / ((START - end) * vh), 0, 1);
        if (Math.abs(p - it.p) < 0.004) continue; it.p = p;
        it.el.style.setProperty('opacity', p.toFixed(3), 'important');
        if (wd) it.el.style.setProperty('filter', 'none', 'important');
        else if (it.blur) it.el.style.setProperty('filter', p >= 0.999 ? 'none' : `blur(${((1 - p) * BLUR).toFixed(2)}px)`, 'important');
      }
      raf = requestAnimationFrame(loop);
    };
    raf = requestAnimationFrame(loop);
    site.dataset.m12 = String(items.length);
    return () => { dead = true; cancelAnimationFrame(raf); items.forEach((it) => { ['transition', 'opacity', 'filter'].forEach((k) => it.el.style.removeProperty(k)); }); delete site.dataset.m12; };
  }
  function visibleSite() {
    const site = document.querySelector('.smp-gen-site.glv3:not(.cx3)'); /* モーダル内でも、ページ単体の表示でも、サンプルが見えていれば適用 */
    if (!site || site.closest('[hidden]') || !site.getClientRects().length) return null;
    return site;
  }
  function sync() {
    const site = visibleSite();
    const gen = site ? site.querySelector('section') : null; /* 再生成で中身が入れ替わったら作り直す（オープニングの出入りでは作り直さない） */
    if (cur && (cur.site !== site || cur.gen !== gen)) { clearTimeout(cur.t); if (cur.undo) cur.undo(); cur = null; }
    if (!site || cur) return;
    cur = { site, gen, undo: null };
    const c = cur;
    c.t = setTimeout(() => { if (cur === c && site.isConnected) c.undo = start(site); }, 300); /* 各型の仕組みが文字に出現用のクラスを付け終えてから */
  }
  const mo = new MutationObserver(sync);
  const boot = () => { mo.observe(document.body, { childList: true, subtree: true, attributes: true, attributeFilter: ['hidden'] }); sync(); };
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot); else boot();
})();

