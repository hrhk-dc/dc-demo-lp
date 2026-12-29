

/* 和モダン10万（wk）専用の動き。ほかの型・ほかのプランには何もしない。
   扉が開く／縦書きの店名が現れる／ヘッダーの出し入れ／ヒーローの奥行き・火の粉／重なるカードと紙のめくれ／留まって広がる写真／写真の帯（自動で流れ、指やマウスで動かせる）／
   お品書きの写真プレビュー／流れの進み具合。文字は画面に入ったら最後まで出きる（薄いまま止まらない）。 */
(function () {
  const SEL = '.smp-gen-site.gnb-warm.glv3.wk';
  const RM = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const FINE = matchMedia('(hover:hover) and (pointer:fine)').matches;
  const cl = (v, a = 0, b = 1) => Math.max(a, Math.min(b, v));
  let st = null;
  const vis = (s) => !!(s && s.getClientRects().length && !s.closest('[hidden]'));
  function imgSrc(el) { const i = el && el.querySelector('img.gs-img'); return i ? (i.currentSrc || i.src) : ''; }
  function setup(s) {
    if (st && st.io) st.io.disconnect();
    const $ = (q) => s.querySelector(q), $$ = (q) => Array.from(s.querySelectorAll(q));
    const S = { s, sig: s.dataset.wkSig, $, $$, t0: performance.now(), lastY: null, curls: [], P: [] };
    st = S;
    s.classList.add('wk-js'); s.classList.remove('wk-go');
    /* 扉 */
    const ld = $('.wk-ld');
    if (RM || !ld) { s.classList.add('wk-go'); }
    else {
      s.classList.add('wk-run'); ld.classList.remove('s1', 's2');
      setTimeout(() => ld.classList.add('s1'), 60);
      setTimeout(() => { ld.classList.add('s2'); s.classList.add('wk-go'); }, 620);
      setTimeout(() => s.classList.remove('wk-run'), 1700);
    }
    /* 画面に入ったら出す（一度出たら戻さない） */
    /* 本文：スクロールに合わせて段落・行ごとに出す（一度出たら戻さない） */
    $$('.wk-ab-b.wk-up').forEach((e) => e.classList.remove('wk-up'));
    ['.wk-ab-b > *', '.wk-fl', '.wk-mside .wk-tag', '.wk-fs > li', '.wk-qa > div', '.wk-dl tr', '.wk-btns', '.wk-big', '.wk-csub', '.wk-form > *', '.wk-fi > *', '.wk-ft-sns', '.wk-cp'].forEach((q) => {
      $$(q).forEach((e) => { if (e.classList.contains('wk-up') || e.closest('.wk-rl')) return; e.classList.add('wk-tx'); const sib = e.parentElement ? [...e.parentElement.children].filter((c) => c.classList.contains('wk-tx')) : []; e.style.setProperty('--ti', Math.min(6, Math.max(0, sib.indexOf(e)))); });
    });
    S.rv = $$('.wk-up,.wk-rl,.wk-img,.wk-fwm,.wk-kick,.wk-cur2,.wk-tx');
    S.txT = performance.now(); S.txY = null;
    S.io = new IntersectionObserver((es) => es.forEach((e) => { if (e.isIntersecting) { e.target.classList.add('in'); S.io.unobserve(e.target); } }), { rootMargin: '0px 0px -8% 0px', threshold: 0.12 });
    S.rv.forEach((el) => S.io.observe(el));
    /* メニュー */
    const fx = $('.wk-fixed'), bur = $('.wk-burger');
    if (bur) bur.addEventListener('click', () => { const o = !fx.classList.contains('open'); fx.classList.toggle('open', o); bur.setAttribute('aria-expanded', o); });
    $$('.wk-ov a').forEach((a) => a.addEventListener('click', () => { fx.classList.remove('open'); bur && bur.setAttribute('aria-expanded', 'false'); }));
    s.addEventListener('keydown', (e) => { if (e.key === 'Escape' && fx && fx.classList.contains('open')) { e.stopPropagation(); fx.classList.remove('open'); bur && bur.setAttribute('aria-expanded', 'false'); bur && bur.focus(); } });
    /* よくある質問（最初は開いた状態。押すと閉じる・開く） */
    $$('.wk-qa button').forEach((b) => b.addEventListener('click', () => { const o = b.getAttribute('aria-expanded') !== 'true'; b.setAttribute('aria-expanded', o); b.parentElement.classList.toggle('open', o); }));
    /* ご予約の背景にヒーローの写真を薄く */
    const bg = $('.wk-bgp'), hs = imgSrc($('.wk-hm'));
    if (bg && hs) bg.style.backgroundImage = 'url("' + hs + '")';
    /* 紙のめくれ：影と裏の部品を足す */
    $$('.wk-card').forEach((card, i) => {
      const cov = card.querySelector('.wk-cover'); if (!cov) return;
      if (RM) { cov.classList.add('gone'); return; }
      let sh = cov.querySelector('.wk-fsh'); if (!sh) { sh = document.createElement('div'); sh.className = 'wk-fsh'; sh.style.cssText = 'position:absolute;inset:0;background:rgba(0,0,0,.42);clip-path:polygon(0 0,0 0,0 0)'; cov.insertBefore(sh, cov.querySelector('.wk-flap')); }
      S.curls.push({ i, off: 0, card, cov, cv: cov.querySelector('.wk-cv'), fl: cov.querySelector('.wk-flap'), sh, cur: 0, last: -1 });
    });
    /* 写真の帯：前後に複製して途切れなく。自動で流れ、触っている間と直後は止める */
    const trk = $('.wk-trk');
    S.trk = trk;
    if (trk && !trk._wk) {
      /* 写真：カバーフロー（中央の1枚が正面、左右は奥へ傾く）。1.8秒ごとに次へ。触っている間は止め、少しして再開 */
      trk._wk = 1; trk.classList.add('wk-cf');
      const its0 = Array.from(trk.children);
      S.NI = its0.length;
      ['b', 'a'].forEach((w) => { const fr = document.createDocumentFragment(); its0.forEach((it) => { const c = it.cloneNode(true); c.classList.add('ak-dup'); c.setAttribute('aria-hidden', 'true'); c.querySelectorAll('img').forEach((im) => { im.alt = ''; im.removeAttribute('loading'); }); fr.appendChild(c); }); if (w === 'b') trk.insertBefore(fr, trk.firstChild); else trk.appendChild(fr); });
      S.its = Array.from(trk.children); S.its.forEach((it, i) => { it._k = i; });
      S.hold = 0; const hold = (ms) => { S.hold = performance.now() + (ms || 3000); };
      S.pitch = () => (S.its[1].offsetLeft - S.its[0].offsetLeft) || 1;
      S.cIdx = () => (trk.scrollLeft + trk.clientWidth / 2 - S.its[0].offsetLeft - S.its[0].offsetWidth / 2) / S.pitch();
      S.toIdx = (k) => S.its[0].offsetLeft + k * S.pitch() + S.its[0].offsetWidth / 2 - trk.clientWidth / 2;
      S.SETW = () => S.pitch() * S.NI;
      S.wrapT = () => { if (S.tw || !S.NI) return; const k = S.cIdx(), sw = S.SETW(); if (k < S.NI - 0.5) trk.scrollLeft += sw; else if (k >= S.NI * 2 - 0.5) trk.scrollLeft -= sw; };
      S.go = (k) => { const c = S.cIdx(); S.wrapT(); const k2 = Math.round(k + (S.cIdx() - c)); S.tw = { a: trk.scrollLeft, b: S.toIdx(k2), t0: performance.now(), d: RM ? 1 : 760 }; };
      S.near = () => { S.wrapT(); S.go(Math.round(S.cIdx())); };
      requestAnimationFrame(() => { trk.scrollLeft = S.toIdx(S.NI); S.nextAt = performance.now() + 1800; });
      let sT = 0;
      const settle = (ms) => { clearTimeout(sT); sT = setTimeout(() => { if (S.dg || S.touching) return; S.man = 0; S.near(); hold(3000); }, ms || 150); };
      trk.addEventListener('scroll', () => { if (S.man) settle(150); }, { passive: true });
      trk.addEventListener('touchstart', () => { S.tw = null; S.touching = 1; S.man = 1; hold(3000); }, { passive: true });
      const tend = () => { S.touching = 0; hold(3000); settle(220); };
      trk.addEventListener('touchend', tend, { passive: true }); trk.addEventListener('touchcancel', tend, { passive: true });
      trk.addEventListener('wheel', (e) => { if (Math.abs(e.deltaX) > Math.abs(e.deltaY)) { S.tw = null; S.man = 1; hold(3000); settle(180); } }, { passive: true });
      let moved = false;
      trk.addEventListener('pointerdown', (e) => { if (e.pointerType !== 'mouse' || e.button !== 0) return; S.tw = null; S.dg = { x: e.clientX, l: trk.scrollLeft }; moved = false; hold(3000); try { trk.setPointerCapture(e.pointerId); } catch (x) {} });
      trk.addEventListener('pointermove', (e) => { if (!S.dg) return; const dx = e.clientX - S.dg.x; if (Math.abs(dx) > 4) { moved = true; trk.classList.add('drag'); } trk.scrollLeft = S.dg.l - dx; hold(3000); });
      const up = () => { if (!S.dg) return; const dx = trk.scrollLeft - S.dg.l; S.dg = null; trk.classList.remove('drag'); hold(3000); if (moved) { const k = S.cIdx(), f = Math.abs(k - Math.round(k)) > 0.15 ? (dx > 0 ? Math.ceil(k) : Math.floor(k)) : Math.round(k); S.go(f); } };
      trk.addEventListener('pointerup', up); trk.addEventListener('pointercancel', up); trk.addEventListener('lostpointercapture', up);
      trk.addEventListener('dragstart', (e) => e.preventDefault());
      trk.addEventListener('click', (e) => { if (moved) { e.preventDefault(); e.stopPropagation(); moved = false; return; } const it = e.target.closest('.wk-it'); if (it && Math.abs(it._k - S.cIdx()) > 0.4) { e.preventDefault(); hold(3000); S.go(it._k); } }, true);
      const step = (dir) => { hold(3000); S.go(Math.round(S.cIdx()) + dir); };
      const rp = $('.wk-rp'), rn = $('.wk-rn'); if (rp) rp.addEventListener('click', () => step(-1)); if (rn) rn.addEventListener('click', () => step(1));
    }
    /* お品書き：小さな写真（帯の写真を使う）と、PCでは指した品の写真が浮かぶ */
    const srcs = Array.from(new Set($$('.wk-trk img.gs-img, .wk-stk img.gs-img, .wk-ap img.gs-img').map((im) => im.currentSrc || im.src).filter(Boolean)));
    $$('.wk-ml li').forEach((li, i) => { const th = li.querySelector('.wk-th'); const u = srcs[i % (srcs.length || 1)]; if (th && u) th.style.backgroundImage = 'url("' + u + '")'; li._u = u; });
    const mp = $('.wk-mp'), mn = $('.wk-mn');
    if (FINE && mp && mn) {
      let on = false, tx = 0, ty = 0, px = 0, py = 0;
      const loop = () => { px += (tx - px) * 0.14; py += (ty - py) * 0.14; const v = cl((tx - px) * 0.04, -8, 8); mp.style.transform = 'translate3d(' + px + 'px,' + py + 'px,0) rotate(' + v + 'deg) scale(' + (on ? 1 : 0.6) + ')'; if (on || Math.abs(tx - px) > 0.5) requestAnimationFrame(loop); };
      $$('.wk-ml li').forEach((li) => {
        li.addEventListener('mouseenter', (e) => { if (innerWidth < 900 || !li._u) return; mp.style.backgroundImage = 'url("' + li._u + '")'; const r = mn.getBoundingClientRect(); const was = on; on = true; mp.classList.add('on'); tx = Math.min(r.width - 260, e.clientX - r.left + 40); ty = e.clientY - r.top - 150; if (!was) { px = tx; py = ty; requestAnimationFrame(loop); } });
        li.addEventListener('mousemove', (e) => { const r = mn.getBoundingClientRect(); tx = Math.min(r.width - 260, e.clientX - r.left + 40); ty = e.clientY - r.top - 150; });
        li.addEventListener('mouseleave', () => { on = false; mp.classList.remove('on'); });
      });
    }


    /* 背後の写真：サイトの写真を背景用に並べる（写真の枚数は増えない。同じ写真を薄く使う） */
    const pool = Array.from(new Set($$('.wk-ap img.gs-img, .wk-stk img.gs-img, .wk-trk img.gs-img, .wk-spi img.gs-img, .wk-hm img.gs-img').map((im) => im.currentSrc || im.src).filter(Boolean)));
    S.amb = $('.wk-amb'); S.ambL = {};
    const lay = (u) => { if (!S.amb || !u) return null; if (S.ambL[u]) return S.ambL[u]; const d = document.createElement('i'); d.style.backgroundImage = 'url("' + u + '")'; S.amb.appendChild(d); S.ambL[u] = d; return d; };
    S.lay = lay; S.pool = pool;
    S.secSrc = new Map();
    const pick = (sel, k) => { const im = $(sel); return im ? (im.currentSrc || im.src) : pool[k % (pool.length || 1)]; };
    [['#wk-about', '.wk-ap .a2 img.gs-img', 1], ['#wk-gal', '.wk-trk .wk-it:nth-child(1) img.gs-img', 2], ['#wk-flow', '.wk-hm img.gs-img', 3], ['#wk-faq', '.wk-ap .a1 img.gs-img', 4], ['#wk-access', '.wk-spi img.gs-img', 5]].forEach(([q, sel, k]) => { const el = $(q); if (el) S.secSrc.set(el, pick(sel, k)); });
    S.ambOn = null;
    /* ヒーロー：ほかの写真2枚を重ね、ゆっくり入れ替える */
    const hero0 = $('.wk-hero'), dots = $('.wk-hdots');
    if (hero0 && !RM) {
      const hsrc = (($('.wk-hm img.gs-img') || {}).currentSrc) || '';
      const alt = pool.filter((u) => u !== hsrc).slice(0, 2);
      S.hx = alt.map((u) => { const d = document.createElement('div'); d.className = 'wk-hx'; d.style.backgroundImage = 'url("' + u + '")'; hero0.insertBefore(d, $('.wk-glow')); return d; });
      if (dots) { dots.innerHTML = '<b class="on"></b>' + S.hx.map(() => '<b></b>').join(''); }
      S.hi = 0; S.ht = performance.now() + 5200;
    }
    const fb = $('.wk-ftbg'); if (fb && pool[0]) fb.style.backgroundImage = 'url("' + (hs || pool[0]) + '")';
    /* カーソル（PCの細かいポインターだけ）・磁力・ページ上へ */
    S.cur = $('.wk-cur'); S.chap = $('.wk-chap'); S.prog = $('.wk-prog i');
    S.chaps = $$('[data-chap]');
    const tp = $('.wk-top'); if (tp) tp.addEventListener('click', () => { const h = $('.wk-hero'); if (h) h.scrollIntoView({ behavior: RM ? 'auto' : 'smooth', block: 'start' }); });
    if (FINE && !RM && S.cur) {
      s.classList.add('wk-fine');
      S.cx2 = -100; S.cy2 = -100; S.tx2 = -100; S.ty2 = -100;
      const lab = S.cur.querySelector('span');
      s.addEventListener('pointermove', (e) => { if (e.pointerType !== 'mouse') return; const fr = $('.wk-fixed').getBoundingClientRect(); S.tx2 = e.clientX - fr.left; S.ty2 = e.clientY - fr.top; S.cur.classList.remove('out');
        const t = e.target.closest ? e.target : null; let mode = '', txt = '';
        if (t && t.closest('.wk-trk')) { mode = 'big'; txt = 'Drag'; } else if (t && t.closest('.wk-ap .wk-ph,.wk-cin .wk-ph')) { mode = 'big'; txt = 'View'; } else if (t && t.closest('a,button')) mode = 'lnk';
        S.cur.classList.toggle('big', mode === 'big'); S.cur.classList.toggle('lnk', mode === 'lnk'); if (txt) lab.textContent = txt; }, { passive: true });
      s.addEventListener('pointerleave', () => S.cur.classList.add('out'));
      $$('.wk-mag').forEach((m) => {
        m.addEventListener('pointermove', (e) => { const r = m.getBoundingClientRect(); const dx = (e.clientX - r.left - r.width / 2) / r.width, dy = (e.clientY - r.top - r.height / 2) / r.height; m.style.transform = 'translate(' + (dx * 10).toFixed(1) + 'px,' + (dy * 8).toFixed(1) + 'px)'; });
        m.addEventListener('pointerleave', () => { m.style.transform = ''; });
      });
    }
    if (FINE && !RM) { S.mx = 0; S.my = 0; S.tmx = 0; S.tmy = 0; s.addEventListener('mousemove', (e) => { S.tmx = e.clientX / innerWidth * 2 - 1; S.tmy = e.clientY / innerHeight * 2 - 1; }, { passive: true }); }
  }
  /* 紙のめくれ：右下の角から左上へ。表紙の見えている部分と、折り返した裏（反転した形）を多角形で描く */
  function clipHalf(poly, C, u, d, keepGE) {
    const out = [], f = (p) => (p[0] - C[0]) * u[0] + (p[1] - C[1]) * u[1] - d;
    for (let i = 0; i < poly.length; i++) {
      const a = poly[i], b = poly[(i + 1) % poly.length], fa = f(a), fb = f(b), ina = keepGE ? fa >= 0 : fa < 0, inb = keepGE ? fb >= 0 : fb < 0;
      if (ina) out.push(a);
      if (ina !== inb) { const t = fa / (fa - fb); out.push([a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t]); }
    }
    return out;
  }
  const pstr = (pts, W, H) => pts.length < 3 ? 'polygon(0 0,0 0,0 0)' : 'polygon(' + pts.map((p) => (p[0] / W * 100).toFixed(2) + '% ' + (p[1] / H * 100).toFixed(2) + '%').join(',') + ')';
  function setCurl(c, k) {
    if (Math.abs(c.last - k) < 0.0008) return; c.last = k;
    if (k >= 0.999) { c.cov.classList.add('gone'); return; }
    c.cov.classList.remove('gone');
    const W = c.cov.offsetWidth, H = c.cov.offsetHeight; if (!W || !H) return;
    const L = Math.hypot(W, H), u = [-W / L, -H / L], C = [W, H];
    const e = k * k * (3 - 2 * k), d = e * L * 1.02;
    const R = [[0, 0], [W, 0], [W, H], [0, H]];
    if (d <= 0.5) { c.cv.style.clipPath = ''; c.fl.style.clipPath = c.sh.style.clipPath = 'polygon(0 0,0 0,0 0)'; return; }
    const keep = clipHalf(R, C, u, d, true), gone = clipHalf(R, C, u, d, false);
    const refl = gone.map((p) => { const s = (p[0] - C[0]) * u[0] + (p[1] - C[1]) * u[1] - d; return [p[0] - 2 * s * u[0], p[1] - 2 * s * u[1]]; });
    c.cv.style.clipPath = pstr(keep, W, H);
    c.fl.style.clipPath = pstr(refl, W, H);
    c.sh.style.clipPath = pstr(refl.map((p) => [p[0] - 10, p[1] + 14]), W, H);
    c.fl.style.background = 'linear-gradient(' + (Math.atan2(u[1], u[0]) * 180 / Math.PI + 90) + 'deg,#bfb197 0%,#e9dfcc 26%,#fbf5e9 44%,#efe5d3 62%,#cbbda3 100%)';
  }
  function frame() {
    requestAnimationFrame(frame);
    const s = document.querySelector(SEL);
    if (!s || !vis(s) || document.hidden) return;
    const h0 = s.querySelector('.wk-hero');
    if (!st || st.s !== s || st.hero !== h0 || !s.classList.contains('wk-js')) { setup(s); st.hero = h0; }
    const S = st, $ = S.$, $$h = S.$$, vh = innerHeight, vw = innerWidth, now = performance.now();
    const hero = $('.wk-hero'); if (!hero) return;
    const hr = hero.getBoundingClientRect(), y = -hr.top;
    const fx = $('.wk-fixed');
    /* ヘッダー：下へは隠れ、上へ戻ると出る。ヒーローの間は常に出す */
    if (S.lastY === null) S.lastY = y;
    if (fx) {
      fx.classList.toggle('sc', y > 40);
      if (fx.classList.contains('open') || y < vh * 0.9 || y < S.lastY - 2) fx.classList.remove('hide'); else if (y > S.lastY + 2) fx.classList.add('hide');
      const ct = $('.wk-ct2'), ft = $('.wk-ft'), cr = ct ? ct.getBoundingClientRect() : null, fr = ft ? ft.getBoundingClientRect() : null;
      const sk = $('.wk-stk'), sr = sk ? sk.getBoundingClientRect() : null;
      fx.classList.toggle('fab', y > vh * 0.85 && !(cr && cr.top < vh && cr.bottom > 0) && !(fr && fr.top < vh - 40) && !(sr && sr.top < vh && sr.bottom > vh * 0.3)); /* 強みのカードの間は、文字にかからないよう下の予約バーを隠す */
    }
    S.lastY = y;
    /* 遅れて出る要素の取りこぼし防止：画面より上に過ぎたものは出しておく */
    { const sy = Math.round(s.getBoundingClientRect().top); if (S.txY !== sy) { S.txY = sy; S.txT = now; } }
    { const still = S.still = now - S.txT > 160, lim = still ? vh + 20 : vh * 0.88;
      for (let i = 0; i < S.rv.length; i++) { const el = S.rv[i]; if (el.classList.contains('in')) continue; const r = el.getBoundingClientRect(); if ((r.top < lim && r.height > 0) || r.bottom < 0) el.classList.add('in'); } }

    /* 進み具合の線と、いまの章（PC） */
    { const sr = s.getBoundingClientRect(), tot = Math.max(1, sr.height - vh), pp = cl(-sr.top / tot); if (S.prog && S._pp !== pp) { S._pp = pp; S.prog.style.setProperty('--p', pp.toFixed(4)); }
      if (S.chap && S.chaps) { let cur = null; for (const c of S.chaps) { const r = c.getBoundingClientRect(); if (r.top < vh * 0.5 && r.bottom > vh * 0.5) { cur = c; break; } }
        if (fx) fx.classList.toggle('chap', !!cur && y > vh * 0.9);
        if (cur && S._ch !== cur) { S._ch = cur; S.chap.querySelector('b').textContent = cur.dataset.chap; S.chap.querySelector('span').textContent = cur.dataset.name; } } }
    if (S.cur && S.cx2 !== undefined) { S.cx2 += (S.tx2 - S.cx2) * 0.2; S.cy2 += (S.ty2 - S.cy2) * 0.2; S.cur.style.transform = 'translate3d(' + S.cx2.toFixed(1) + 'px,' + S.cy2.toFixed(1) + 'px,0)'; }

    /* 背後の写真：いまの章に合わせて入れ替える（強みの章は前に来ているカードの写真） */
    if (S.amb) {
      let want = null;
      if (y > vh * 0.6) {
        for (const [el, u] of S.secSrc) { const r = el.getBoundingClientRect(); if (r.top < vh * 0.55 && r.bottom > vh * 0.45) { want = u; break; } }
        const fe = $('#wk-feat');
        if (!want && fe) { const r = fe.getBoundingClientRect(); if (r.top < vh * 0.55 && r.bottom > vh * 0.45) { let best = null, bd = 1e9; S.$$('.wk-card').forEach((c) => { const t = c.getBoundingClientRect().top; const d = Math.abs(t - 100); if (t < vh * 0.7 && d < bd) { bd = d; best = c; } }); const im = best && best.querySelector('img.gs-img'); if (im) want = im.currentSrc || im.src; } }
      }
      if (want !== S.ambOn) { S.ambOn = want; Object.values(S.ambL).forEach((d) => d.classList.remove('on')); if (want) { const d = S.lay(want); if (d) requestAnimationFrame(() => d.classList.add('on')); } }
    }
    /* ヒーローの写真の入れ替え（見えている間だけ） */
    if (S.hx && S.hx.length && y < vh && now > S.ht) {
      S.ht = now + 6400; S.hi = (S.hi + 1) % (S.hx.length + 1);
      S.hx.forEach((d, i) => d.classList.toggle('on', i === S.hi - 1));
      const ds = $$h('.wk-hdots b'); ds.forEach((b, i) => { b.classList.remove('on'); if (i === S.hi) { void b.offsetWidth; b.classList.add('on'); } });
    }
    /* 概要の写真の奥行き・流れる帯・カードの写真の視差 */
    { const ap = $('.wk-ap'); if (ap) { const r = ap.getBoundingClientRect(); if (r.bottom > 0 && r.top < vh) { const c = (r.top + r.height / 2 - vh / 2); ap.style.setProperty('--py1', (c * -0.05).toFixed(1) + 'px'); ap.style.setProperty('--py2', (c * 0.09).toFixed(1) + 'px'); } } }
    for (const cd of (S.curlEls || [])) { const r = cd.getBoundingClientRect(); if (r.bottom > 0 && r.top < vh) { const v = ((r.top + r.height / 2 - vh / 2) * -0.06).toFixed(1); if (cd._cy !== v) { cd._cy = v; cd.style.setProperty('--cy', v + 'px'); } } }
    /* ご予約の大きな英字 */
    if (RM) { const sp = $('.wk-space'); if (sp) sp.classList.add('on'); return; }
    /* ヒーロー */
    if (y < vh * 1.05) {
      const hm = $('.wk-hm'), hc = $('.wk-hc'), ht = $('.wk-ht');
      if (S.mx !== undefined) { S.mx += (S.tmx - S.mx) * 0.06; S.my += (S.tmy - S.my) * 0.06; }
      const mx = S.mx || 0, my = S.my || 0;
      if (hm) hm.style.transform = 'translate3d(0,' + (y * 0.32).toFixed(1) + 'px,0) perspective(1600px) rotateY(' + (mx * 2).toFixed(2) + 'deg) rotateX(' + (-my * 1.5).toFixed(2) + 'deg) scale(1.03)';
      const hl2 = $('.wk-hl'); if (hl2) hl2.style.transform = 'translate3d(0,' + Math.min(y * 0.08, 60).toFixed(1) + 'px,0)';
      if (ht) ht.style.transform = 'translate3d(' + (-mx * 14).toFixed(1) + 'px,' + (-my * 10).toFixed(1) + 'px,0)';
    }
    /* 重なるカード：次のカードが来ると奥へ倒れて暗くなる */
    const ce = S.curlEls || (S.curlEls = S.$$('.wk-card'));
    for (let i = 0; i < ce.length - 1; i++) {
      const a = ce[i].getBoundingClientRect(), nt = ce[i + 1].getBoundingClientRect().top, p = cl(1 - (nt - a.top) / a.height);
      const cin = ce[i].firstElementChild; const v = Math.round(p * 1000) / 1000;
      if (cin._p !== v) { cin._p = v; cin.style.transform = v ? 'perspective(1400px) rotateX(' + (v * 8).toFixed(2) + 'deg) translateZ(' + (-v * 50).toFixed(1) + 'px) scale(' + (1 - v * 0.05).toFixed(3) + ')' : ''; cin.querySelector('.wk-dim').style.opacity = (v * 0.55).toFixed(3); }
    }
    /* 紙のめくれ（元の紙めくり）：カードが上に着いて全体が見えたら、スクロールに合わせて右下の角から紙がめくれる。
       スクロールを止めたら最後までめくり切る（途中で止まらない）。一度めくれたら戻さない */
    const stk = $('.wk-stk');
    if (stk && S.curls.length) {
      if (S.scEl === undefined) { let q = stk.parentElement; while (q && q !== document.body && q !== document.documentElement) { const cs = getComputedStyle(q); if (/(auto|scroll)/.test(cs.overflowY) && q.scrollHeight > q.clientHeight + 2) break; q = q.parentElement; } S.scEl = (q && q !== document.body && q !== document.documentElement) ? q : null; }
      let top0 = 0; if (S.scEl) { const cs = getComputedStyle(S.scEl); top0 = S.scEl.getBoundingClientRect().top + (parseFloat(cs.borderTopWidth) || 0) + (parseFloat(cs.paddingTop) || 0); }
      const sr = stk.getBoundingClientRect(), gp = parseFloat(getComputedStyle(stk).rowGap) || 0, D = vh * 0.4;
      const dtp = Math.min(120, now - (S.pT || now)); S.pT = now;
      let nat = sr.top;
      for (let j = 0; j < S.curls.length; j++) {
        const c = S.curls[j], h = c.card.offsetHeight;
        if (c.stT == null) { const t = parseFloat(getComputedStyle(c.card).top); c.stT = isFinite(t) && t > 0 ? t : 84 + j * 16; }
        if (c.cur < 1) {
          const p = cl((c.stT - (nat - top0)) / D);
          const nx = S.curls[j + 1], r = c.card.getBoundingClientRect(), over = nx ? nx.card.getBoundingClientRect().top < r.bottom - 8 : false;
          let tgt = over ? 1 : p;
          if (S.still && (p > 0.005 || nat - top0 <= c.stT + 2)) tgt = 1;
          if (tgt > c.cur) { c.cur = Math.min(tgt, c.cur + Math.max((tgt - c.cur) * (S.still ? 0.14 : 0.25), dtp / 800)); if (tgt - c.cur < 0.003) c.cur = tgt; }
          setCurl(c, c.cur);
        }
        nat += h + gp;
      }
    }
    /* 留まって広がる写真 */
    const space = $('.wk-space'), spi = $('.wk-spi');
    if (space && spi) {
      const r = space.getBoundingClientRect();
      if (r.bottom > -50 && r.top < vh + 50) {
        const p = cl(-r.top / Math.max(1, r.height - vh)), e = 1 - Math.pow(1 - cl(p / 0.62), 3), q = Math.round(e * 1000) / 1000;
        if (spi._q !== q) { spi._q = q; spi.style.clipPath = 'inset(' + ((1 - q) * 14).toFixed(2) + '% ' + ((1 - q) * 12).toFixed(2) + '% round ' + ((1 - q) * 4).toFixed(1) + 'px)'; spi.style.setProperty('--ss', (1.2 - 0.19 * q).toFixed(3)); spi.style.setProperty('--o', q); }
        if (p > 0.3 || (S.still && r.top < vh * 0.5)) space.classList.add('on');
      }
    }
    /* 写真のカバーフロー：1.8秒ごとに次へ（見えている間だけ。触っている間は止める） */
    const trk = S.trk;
    if (trk && S.its && S.NI) {
      const tr = trk.getBoundingClientRect();
      if (S.tw) { const q = Math.min(1, (now - S.tw.t0) / S.tw.d), e = q < 0.5 ? 4 * q * q * q : 1 - Math.pow(-2 * q + 2, 3) / 2; trk.scrollLeft = S.tw.a + (S.tw.b - S.tw.a) * e; if (q >= 1) { S.tw = null; S.wrapT(); } }
      if (tr.bottom > 0 && tr.top < vh) {
        if (now < S.hold || S.dg || S.touching || S.man) S.nextAt = Math.max(S.nextAt || 0, (S.hold || now) + 300);
        else if (!RM && !S.tw && now >= (S.nextAt || 0)) { S.nextAt = now + 1800; S.go(Math.round(S.cIdx()) + 1); }
        const c0 = S.cIdx(), W = S.its[0].offsetWidth;
        const rc = $('.wk-rcount b'); const ki = ((Math.round(c0) % S.NI) + S.NI) % S.NI; if (rc) { const t = (ki < 9 ? '0' : '') + (ki + 1); if (rc.textContent !== t) rc.textContent = t; }
        const pg = $('.wk-pg i'); if (pg) { const fr = (((c0 % S.NI) + S.NI) % S.NI); pg.style.width = (100 / S.NI) + '%'; pg.style.transform = 'translateX(' + (Math.min(fr, S.NI - 1) * 100).toFixed(1) + '%)'; }
        for (const it of S.its) {
          const dd = it._k - c0, ad = Math.abs(dd);
          if (ad > 4.2) { if (it._far !== 1) { it._far = 1; it._key = null; it.style.opacity = '0'; it.style.setProperty('--cv', 'hidden'); } continue; }
          it._far = 0;
          const sg = dd < 0 ? -1 : 1, m1 = Math.min(ad, 1), m3 = Math.max(0, Math.min(ad, 3.2) - 1);
          const tx = -sg * (0.26 * m1 + 0.71 * m3) * W, rot = -sg * m1 * 46, sc = 1 - m1 * 0.2 - m3 * 0.06;
          const key = Math.round(dd * 400);
          if (it._key === key) continue; it._key = key;
          it.style.transform = 'translate3d(' + tx.toFixed(1) + 'px,0,0) perspective(1100px) rotateY(' + rot.toFixed(2) + 'deg) scale(' + sc.toFixed(3) + ')';
          it.style.zIndex = String(100 - Math.round(ad * 10));
          it.style.opacity = String(Math.max(0, Math.min(1, 3.4 - ad)).toFixed(3));
          it.style.setProperty('--cd', Math.min(ad, 1.6) * 0.38);
          it.style.setProperty('--co', Math.max(0, 1 - ad * 1.6).toFixed(3)); it.style.setProperty('--cv', ad < 0.55 ? 'visible' : 'hidden');
        }
      }
    }
    /* ご利用の流れ */
    const fs = $('.wk-fs');
    if (fs) { const r = fs.getBoundingClientRect(); if (r.bottom > 0 && r.top < vh) { const p = cl((vh * 0.75 - r.top) / (r.height * 0.9 + 40)); fs.style.setProperty('--p', p.toFixed(3)); const li = fs.children; for (let i = 0; i < li.length; i++) li[i].classList.toggle('on', p >= i / (li.length - 1) - 0.02); } }
  }
  requestAnimationFrame(frame);
})();

