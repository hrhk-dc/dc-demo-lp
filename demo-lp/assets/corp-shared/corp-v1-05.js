

/* 和モダン10万（akx）専用の動き：ヘッダーの切り替え・予約バー・ヒーローのクロスフェード・流れる写真の帯・パララックス・穏やかな出現。ほかの型には何もしない */
(function () {
  let site = null, t0 = 0, last = '', cf = null, lastMove = 0;
  const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
  const vis = (s) => !!(s && !s.closest('[hidden]') && s.getClientRects().length);
  const mv = () => { lastMove = performance.now(); };
  window.addEventListener('scroll', mv, true); window.addEventListener('touchmove', mv, { passive: true, capture: true }); window.addEventListener('wheel', mv, { passive: true, capture: true });
  function srcs(s) { return Array.from(s.querySelectorAll('.ak-sec img.gs-img, .ak-mq img.gs-img')).map((i) => i.currentSrc || i.src).filter(Boolean); }
  function setup(s) {
    site = s; s.classList.remove('ak-ready');
    const fx = s.querySelector('.ak-fixed'); if (fx && !fx._ak) { fx._ak = 1; const b = fx.querySelector('.ak-burger'); if (b) b.addEventListener('click', () => fx.classList.toggle('open')); fx.querySelectorAll('.ak-panel a').forEach((a) => a.addEventListener('click', () => fx.classList.remove('open'))); }
    /* 流れる写真の帯：同じ写真を背景画像で複製して、継ぎ目なく流し続ける */
    const tr = s.querySelector('.ak-mq-track');
    if (tr && !tr._ak) { tr._ak = 1; const tiles = Array.from(tr.children); for (let k = 0; k < 3; k++) tiles.forEach((t) => { const d = document.createElement('div'); d.className = t.className + ' ak-dup'; d.setAttribute('aria-hidden', 'true'); const im = t.querySelector('img.gs-img'); if (im) d.style.backgroundImage = 'url("' + (im.currentSrc || im.src) + '")'; else d.style.background = 'linear-gradient(160deg,#cfc6b4,#b9b09d)'; tr.appendChild(d); }); const n = tr.children.length / 4; tr.style.setProperty('--n', n); }
    /* ヒーローの写真：数秒ごとにゆっくり別の写真へ（背景画像のレイヤーで重ねる。写真枠の数は増やさない） */
    const hero = s.querySelector('.ak-hero');
    if (hero && !hero._ak) { hero._ak = 1; const list = srcs(s).slice(0, 3); cf = []; list.forEach((u) => { const d = document.createElement('div'); d.className = 'ak-hero-x'; d.style.backgroundImage = 'url("' + u + '")'; hero.insertBefore(d, hero.querySelector('.ak-hero-sh')); cf.push(d); }); }
    const band = s.querySelector('.ak-band-bg'); const hi = s.querySelector('.ak-hero img.gs-img'); if (band && hi) band.style.backgroundImage = 'url("' + (hi.currentSrc || hi.src) + '")';
    /* 流れ続ける帯：自動で流しつつ、指のスワイプ・マウスのドラッグでも動かせる（触っている間と直後は自動を止める）。両端はつなぎ直して最後まで見られる */
    const mq = s.querySelector('.ak-mq');
    if (mq && !mq._ak) {
      mq._ak = 1; mq._x = 0; mq._hold = 0; mq._sync = 0;
      const hold = (ms) => { mq._hold = performance.now() + ms; };
      mq.addEventListener('scroll', () => { if (!mq._own) { mq._x = mq.scrollLeft; hold(1800); } mq._own = false; }, { passive: true });
      mq.addEventListener('touchstart', () => hold(4000), { passive: true });
      mq.addEventListener('touchend', () => hold(1800), { passive: true });
      mq.addEventListener('wheel', () => hold(1800), { passive: true });
      let dn = false, sx = 0, sl = 0, moved = false;
      mq.addEventListener('pointerdown', (e) => { if (e.pointerType !== 'mouse' || e.button !== 0) return; dn = true; moved = false; sx = e.clientX; sl = mq.scrollLeft; mq.classList.add('drag'); hold(4000); try { mq.setPointerCapture(e.pointerId); } catch (x) {} });
      mq.addEventListener('pointermove', (e) => { if (!dn) return; const dx = e.clientX - sx; if (Math.abs(dx) > 3) moved = true; mq.scrollLeft = sl - dx; hold(4000); });
      const up = () => { if (!dn) return; dn = false; mq.classList.remove('drag'); hold(1800); };
      mq.addEventListener('pointerup', up); mq.addEventListener('pointercancel', up); mq.addEventListener('lostpointercapture', up);
      mq.addEventListener('dragstart', (e) => e.preventDefault());
      mq.addEventListener('click', (e) => { if (moved) { e.preventDefault(); e.stopPropagation(); moved = false; } }, true);
      const tr2 = mq.querySelector('.ak-mq-track'); const set0 = () => tr2.scrollWidth / 4; requestAnimationFrame(() => { mq._x = set0(); mq._own = true; mq.scrollLeft = mq._x; });
    }
    t0 = performance.now();
    requestAnimationFrame(() => s.classList.add('ak-ready'));
  }
  let ci = -1, ct = 0;
  function frame() {
    requestAnimationFrame(frame);
    const s = document.querySelector('.smp-gen-site.gnb-warm.glv3.akx');
    if (!s || !vis(s)) { if (s !== site) site = null; return; }
    if (s !== site || s.dataset.akSig !== String(s.children.length)) { s.dataset.akSig = String(s.children.length); setup(s); }
    const now = performance.now(), vh = window.innerHeight;
    const hero = s.querySelector('.ak-hero'); if (!hero) return;
    const hr = hero.getBoundingClientRect();
    const hd = s.querySelector('.ak-hd'); if (hd) hd.classList.toggle('on', hr.bottom < 86);
    const ft = s.querySelector('.ak-ft'), fx = s.querySelector('.ak-fixed');
    if (ft && fx) fx.classList.toggle('end', ft.getBoundingClientRect().top < vh * 0.96); if (fx) fx.classList.toggle('bar', hr.bottom < vh * 0.55);
    /* ヒーローのクロスフェード（画面に見えている間だけ） */
    if (cf && cf.length && hr.bottom > 0 && now - t0 > 5200 && now - ct > 6500) { ct = now; ci = (ci + 1) % (cf.length + 1); cf.forEach((d, i) => d.classList.toggle('on', i === ci - 1 || (ci === cf.length + 1 && false))); if (ci === 0) cf.forEach((d) => d.classList.remove('on')); }
    const mq = s.querySelector('.ak-mq');
    if (mq && mq._ak) {
      const tr2 = mq.firstElementChild, W = tr2.scrollWidth / 4, mr = mq.getBoundingClientRect(), dt = Math.min(48, now - (mq._lt || now)); mq._lt = now;
      if (W > 0 && mr.bottom > 0 && mr.top < vh) {
        const holding = now < mq._hold;
        if (!holding) {
          mq._x = mq.scrollLeft + 0.045 * dt; /* 毎秒およそ45px */
          if (mq._x >= W * 2) mq._x -= W; else if (mq._x < W) mq._x += W;
          mq._own = true; mq.scrollLeft = mq._x;
        }
      }
    }
    /* パララックス（2か所だけ・transformのみ） */
    const px = s.querySelector('.ak-px-bg'); if (px) { const r = px.parentElement.getBoundingClientRect(); if (r.bottom > -50 && r.top < vh + 50) { const p = clamp((vh - r.top) / (vh + r.height), 0, 1); const v = Math.round((p - 0.5) * r.height * 0.22 * 10) / 10; if (px._v !== v) { px._v = v; px.style.transform = 'translate3d(0,' + v + 'px,0)'; } } }
    const bd = s.querySelector('.ak-band-bg'); if (bd) { const r = bd.parentElement.getBoundingClientRect(); if (r.bottom > -50 && r.top < vh + 50) { const p = clamp((vh - r.top) / (vh + r.height), 0, 1); const v = Math.round((p - 0.5) * r.height * 0.3 * 10) / 10; if (bd._v !== v) { bd._v = v; bd.style.transform = 'translate3d(0,' + v + 'px,0)'; } } }
    /* 穏やかな出現：画面に入ったら0.9秒のフェードで必ず出きる（ぼやけ・薄いままは残さない） */
    const rs = s.querySelectorAll('.ak-r:not(.ak-in)');
    for (let i = 0; i < rs.length; i++) { const r = rs[i].getBoundingClientRect(); if (r.top < vh * 0.92 || r.bottom < 0) rs[i].classList.add('ak-in'); }
  }
  requestAnimationFrame(frame);
})();

