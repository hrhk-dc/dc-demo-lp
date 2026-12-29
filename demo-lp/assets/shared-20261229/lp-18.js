

/* 世界観10万：開いた瞬間、白い画面とヒーローを「実際に見えている範囲」ぴったりにする。
   アプリ内ブラウザ（上下にバー）では、画面に固定した枠(position:fixed)や100vhはバーの裏まで含んだ大きさになり、
   それに合わせると下にはみ出す。そこで visualViewport（いま見えている範囲）の高さを使う。すそ（バーの裏まで伸ばす分）は付けない。 */
(() => {
  'use strict';
  /* 見えている高さ＝いまブラウザのバーに隠れずに表示されている範囲（visualViewport の高さ。無い時は innerHeight）。
     100svh や固定の物差しは、アプリ内ブラウザでは実際より小さい／大きい値になることがあるので使わない。枠の中なら枠の高さを上限にする */
  const visible = (ov) => {
    let v = window.visualViewport && window.visualViewport.height > 200 ? window.visualViewport.height : window.innerHeight;
    if (ov && ov.clientHeight > 200) v = Math.min(v, ov.clientHeight);
    return Math.round(v);
  };
  window.__mvis = visible;
  const fit = () => {
    const sites = document.querySelectorAll('.smp-gen-site.gworld.glv3'); if (!sites.length) return;
    const w = window.innerWidth;
    sites.forEach((s) => {
      const hero = s.querySelector('.gw-hero'); if (!hero) return;
      const ov = s.closest('.smp-gen-overlay');
      const inModal = !!(ov && !ov.hidden && getComputedStyle(ov).position === 'fixed');
      const v = visible(inModal ? ov : null);
      const sy = ov ? ov.scrollTop : (window.pageYOffset || 0);
      const first = !hero.__mfit; hero.__mfit = true;
      const top = hero.getBoundingClientRect().top + sy - (inModal ? ov.getBoundingClientRect().top : 0);
      const want = Math.max(220, Math.round(v - Math.max(0, top)));
      /* スクロール中は縮めない（見える高さが増えた時だけ伸ばす） */
      if (first || (sy <= 24 ? want !== +hero.dataset.mfit : want > +hero.dataset.mfit) || Math.abs(w - (+hero.dataset.mw || 0)) > 40) {
        hero.style.setProperty('min-height', want + 'px', 'important'); hero.style.setProperty('height', want + 'px', 'important');
        hero.style.setProperty('--mskirt', '0px');
        Array.from(hero.children).forEach((e) => { if (/gw-hero-in|gw-scroll|gw-hero-meta/.test(e.className)) e.style.removeProperty('margin-bottom'); });
        hero.dataset.mfit = String(want); hero.dataset.mw = String(w);
        fitIn(s, hero);
      }
    });
  };
  /* ヒーローが短い時、中身（キャッチ〜ボタン）が上のロゴの裏に隠れないよう、下へずらす→それでも入らなければ少し縮める */
  const fitIn = (s, hero) => {
    const inn = hero.querySelector(':scope > .gw-hero-in'); if (!inn) return;
    inn.style.removeProperty('margin-bottom'); inn.style.removeProperty('scale'); inn.style.removeProperty('transform-origin');
    const hr = hero.getBoundingClientRect(), hd = s.querySelector('.gw-header'), hdr = hd && hd.getBoundingClientRect();
    const lim = (hdr && hdr.top <= hr.top + 6 && hdr.bottom > hr.top) ? hdr.bottom + 10 : hr.top + 10;
    let t = Infinity, b = -Infinity;
    inn.querySelectorAll('*').forEach((e) => { if (e.children.length && !/^(A|BUTTON)$/.test(e.tagName) && !Array.from(e.childNodes).some((x) => x.nodeType === 3 && x.textContent.trim())) return; const r = e.getBoundingClientRect(); if (r.height < 2 || r.width < 2) return; const c = getComputedStyle(e); if (c.visibility === 'hidden' || +c.opacity === 0) return; t = Math.min(t, r.top); b = Math.max(b, r.bottom); });
    if (!isFinite(t)) return;
    const need = lim - t; if (need <= 0) return;
    const room = Math.max(0, (hr.bottom - 14) - b), shift = Math.min(need, room);
    if (shift > 0) inn.style.setProperty('margin-bottom', (-shift) + 'px', 'important');
    const rest = need - shift; if (rest <= 0) return;
    const ir = inn.getBoundingClientRect(), cb = b + shift, f = Math.max(0.6, (cb - lim) / (cb - (t + shift)));
    inn.style.setProperty('transform-origin', '50% ' + Math.round(cb - ir.top) + 'px', 'important'); inn.style.setProperty('scale', f.toFixed(3), 'important'); /* 中身の下端を基準に縮める（下端は動かさない） */
  };
  /* 一番上にいる間だけ写真の続きを見せる */
  const ext = () => {
    document.querySelectorAll('.smp-gen-site.gworld.glv3 .gw-hero').forEach((hero) => {
      if (!hero.querySelector(':scope > .mx-skirt')) { const k = document.createElement('i'); k.className = 'mx-skirt'; k.setAttribute('aria-hidden', 'true'); hero.appendChild(k); }
      const ov = hero.closest('.smp-gen-overlay'), inM = !!(ov && !ov.hidden && getComputedStyle(ov).position === 'fixed');
      const sy = inM ? ov.scrollTop : (window.pageYOffset || 0), top = hero.getBoundingClientRect().top - (inM ? ov.getBoundingClientRect().top : 0);
      /* スクロールに合わせて少しずつ縮める（急に消さない）。200px分を、約130pxのスクロールでなめらかに引っ込める */
      const p = Math.min(1, Math.max(0, sy / 130)), e = Math.round(200 * (1 - p) * (1 - p));
      hero.style.setProperty('--mxe', String(e)); hero.classList.toggle('mx-ext', e > 0);
    });
  };
  let exr = 0; window.addEventListener('scroll', () => { if (!exr) exr = requestAnimationFrame(() => { exr = 0; ext(); }); }, { passive: true, capture: true }); setInterval(ext, 300);
  window.__mfit = fit;
  setTimeout(() => document.querySelectorAll('.smp-gen-site.gworld.glv3 .gw-hero').forEach((hh) => { hh.dataset.mfit = ''; }), 2600); /* 出だしの動きが落ち着いた後にもう一度測る */
  fit(); ext(); let n = 0; const iv = setInterval(() => { fit(); if (++n > 40) { clearInterval(iv); setInterval(fit, 1000); } }, 250);
  window.addEventListener('resize', fit); window.addEventListener('orientationchange', () => setTimeout(fit, 300));
  if (window.visualViewport) window.visualViewport.addEventListener('resize', fit);
})();

