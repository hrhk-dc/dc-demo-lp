

/* MISERU+ 世界観10万(.gworld.glv3)：ギャラリーのカバーフロー（和だちサンプルと同じ見た目・動き）。
   iPhone Safariで確実に動くよう、ネイティブの横スクロール(scroll-snap)には頼らず、
   ポインタ/タッチの横ドラッグをJSで直接読み取って位置(tgt)を動かす。縦スクロールはブラウザに任せる(touch-action:pan-y)。
   写真はギャラリーの写真枠を移すだけ（複製しない＝枚数は変わらない）。 */
(() => {
  'use strict';
  const RM = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  const cl = (v, a, b) => Math.min(b, Math.max(a, v));
  const raf = window.requestAnimationFrame ? (f) => requestAnimationFrame(f) : (f) => setTimeout(f, 16);
  const mk = (site) => {
    const sec = site.querySelector('.gw-gallerysec'); if (!sec || sec.__mfl) return;
    const m = sec.querySelector('.gw-mosaic'); if (!m) return;
    /* 保存されたページ（組み立て後のHTML）を開いた時：残っている古いカバーフローから写真を戻して、組み立て直す */
    sec.querySelectorAll('.mfl').forEach((old) => { old.querySelectorAll('.mfl-c > .gw-ph').forEach((f) => m.appendChild(f)); old.remove(); });
    const figs = Array.from(m.querySelectorAll(':scope > .gw-ph')); if (figs.length < 2) return;
    sec.__mfl = true; sec.dataset.mfl = '1';
    const root = document.createElement('div'); root.className = 'mfl'; root.tabIndex = 0; root.setAttribute('role', 'region'); root.setAttribute('aria-label', 'ギャラリー（横にスワイプ）');
    const stage = document.createElement('div'); stage.className = 'mfl-st';
    const cs = figs.map((f) => { const c = document.createElement('div'); c.className = 'mfl-c'; c.appendChild(f); const sh = document.createElement('div'); sh.className = 'sh'; c.appendChild(sh); stage.appendChild(c); return c; });
    root.appendChild(stage);
    const nav = document.createElement('div'); nav.className = 'mfl-nav';
    const arrow = (k) => { const b = document.createElement('button'); b.type = 'button'; b.className = 'mfl-b'; b.setAttribute('aria-label', k === 'prev' ? '前の写真' : '次の写真'); b.innerHTML = k === 'prev' ? '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.4"><path d="M20 12H4M10 6l-6 6 6 6"/></svg>' : '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.4"><path d="M4 12h16M14 6l6 6-6 6"/></svg>'; return b; };
    const bp = arrow('prev'), bn = arrow('next'), cnt = document.createElement('span'); cnt.className = 'mfl-n'; cnt.setAttribute('aria-hidden', 'true');
    nav.append(bp, cnt, bn); root.appendChild(nav);
    const host = m.closest('.m13-scroller') || m; host.parentElement.insertBefore(root, host); m.style.display = 'none'; if (host !== m) host.style.display = 'none'; /* 横スクロールの入れ物(m13)の外に置く */
    const n = cs.length;
    let pos = (n - 1) / 2 | 0, tgt = pos, vis = true, drag = null, hold = 0, moved = 0;
    const W = () => cs[0].offsetWidth || 300, STEP = () => Math.max(60, W() * .5);
    const lay = () => {
      const w = W(), dy = (stage.offsetHeight || 0) * 0.05;
      cs.forEach((c, i) => {
        let d = ((i - pos) % n + n) % n; if (d > n / 2) d -= n; /* ループ：一番近い向きの距離 */
        const a = Math.abs(d), sg = d < 0 ? -1 : 1, ne = Math.min(a, 1), fa = Math.max(a - 1, 0);
        const x = sg * (ne * .56 * w + fa * .2 * w), z = -(ne * 240 + fa * 90), ry = -sg * ne * 54, k = 1 - ne * .08 - Math.min(fa, 3) * .02;
        /* 奥行き(perspective)は親ではなく各写真の変形の中に入れる（iPhoneのSafariは親の perspective が効かず平らに並ぶため）。
           消失点は和だちと同じ「舞台の中央・高さ45%」。 */
        const t = 'translate(-50%,-50%) translateY(' + (-dy).toFixed(1) + 'px) perspective(1400px) translateY(' + dy.toFixed(1) + 'px) translate3d(' + x.toFixed(1) + 'px,0,' + z.toFixed(1) + 'px) rotateY(' + ry.toFixed(2) + 'deg) scale(' + k.toFixed(3) + ')';
        c.style.transform = t; c.style.webkitTransform = t;
        c.style.zIndex = String(100 - Math.round(a * 10));
        c.style.opacity = String(Math.max(0, Math.min(1, (n / 2 - 0.4 - a) / 0.6))); /* 反対側へ回り込む一番奥の写真は見えないところで入れ替える */
        c.lastElementChild.style.opacity = String(Math.min(a, 2) * .3);
        c.setAttribute('aria-hidden', a > .5 ? 'true' : 'false');
      });
      cnt.textContent = ((Math.round(tgt) % n + n) % n + 1) + ' / ' + n;
    };
    const loop = () => { if (!document.contains(root)) return; if (vis || Math.abs(tgt - pos) > 0.001) { pos = RM ? tgt : pos + (tgt - pos) * .16; if (Math.abs(tgt - pos) < .001) pos = tgt; lay(); } raf(loop); };
    if (window.IntersectionObserver) new IntersectionObserver((es) => { vis = es[es.length - 1].isIntersecting; }, { rootMargin: '200px' }).observe(root);
    const go = (i) => { tgt = Math.round(i); }; /* ループするので端で止めない */
    const stop = () => { hold = performance.now() + 6000; };
    bp.addEventListener('click', () => { stop(); go(tgt - 1); }); bn.addEventListener('click', () => { stop(); go(tgt + 1); });
    root.addEventListener('keydown', (e) => { if (e.key === 'ArrowLeft') { e.preventDefault(); stop(); go(tgt - 1); } if (e.key === 'ArrowRight') { e.preventDefault(); stop(); go(tgt + 1); } });
    /* 横ドラッグ：指/マウスの動きをそのまま位置に反映し、離したら一番近い1枚に止める */
    stage.addEventListener('pointerdown', (e) => { if (e.pointerType === 'mouse' && e.button !== 0) return; stop(); drag = { id: e.pointerId, x: e.clientX, y: e.clientY, t0: tgt, on: false, last: e.clientX, lt: performance.now(), v: 0 }; moved = 0; });
    stage.addEventListener('pointermove', (e) => {
      if (!drag || e.pointerId !== drag.id) return;
      const dx = e.clientX - drag.x, dy = e.clientY - drag.y;
      if (!drag.on) { if (Math.abs(dx) > 8 && Math.abs(dx) > Math.abs(dy)) { drag.on = true; if (e.pointerType === 'mouse') { try { stage.setPointerCapture(e.pointerId); } catch (_) {} } stage.classList.add('drag'); } else return; }
      moved = Math.max(moved, Math.abs(dx));
      const now = performance.now(); drag.v = (e.clientX - drag.last) / Math.max(1, now - drag.lt); drag.last = e.clientX; drag.lt = now;
      tgt = drag.t0 - dx / STEP();
      if (e.cancelable) e.preventDefault();
    });
    const end = (e) => { if (!drag || (e && e.pointerId !== drag.id)) return; const d = drag; drag = null; stage.classList.remove('drag'); if (d.on) go(tgt - cl(d.v, -1.5, 1.5) * 0.6); };
    stage.addEventListener('pointerup', end); stage.addEventListener('pointercancel', end);
    /* 古いタッチ専用ブラウザ向けの保険（Pointer Events が無い場合） */
    if (!window.PointerEvent) {
      let t0 = null;
      stage.addEventListener('touchstart', (e) => { const t = e.touches[0]; t0 = { x: t.clientX, y: t.clientY, s: tgt, on: false }; moved = 0; stop(); }, { passive: true });
      stage.addEventListener('touchmove', (e) => { if (!t0) return; const t = e.touches[0], dx = t.clientX - t0.x, dy = t.clientY - t0.y; if (!t0.on) { if (Math.abs(dx) > 8 && Math.abs(dx) > Math.abs(dy)) t0.on = true; else return; } moved = Math.max(moved, Math.abs(dx)); tgt = t0.s - dx / STEP(); if (e.cancelable) e.preventDefault(); }, { passive: false });
      stage.addEventListener('touchend', () => { if (t0 && t0.on) go(tgt); t0 = null; });
    }
    stage.addEventListener('click', (e) => { if (moved > 6) return; const r = stage.getBoundingClientRect(), dx = e.clientX - (r.left + r.width / 2); if (Math.abs(dx) >= W() / 2) { stop(); go(tgt + (dx > 0 ? 1 : -1)); } });
    /* 自動送り：何もしなくても約2.8秒ごとに1枚ずつ次へ（ループ）。触った後は6秒で再開。マウスを乗せている間だけ止める。
       「動きを減らす」設定の端末でも切り替えは続ける（その時は滑らかに動かさず、ぱっと切り替える）。
       画面に見えているかは位置を直接測って判断する（アプリ内ブラウザでも確実に動くように） */
    { let last = performance.now(), hov = false;
      root.addEventListener('pointerenter', (e) => { if (e.pointerType === 'mouse') hov = true; }); root.addEventListener('pointerleave', (e) => { if (e.pointerType === 'mouse') { hov = false; stop(); } });
      const onScreen = () => { const r = root.getBoundingClientRect(), vh = window.innerHeight || document.documentElement.clientHeight; return r.height > 0 && r.bottom > 0 && r.top < vh; };
      const AUTO = root.closest('.gq') ? 1800 : 2800; /* 世界観10万（.gq）は1.8秒ごとに次の写真へ */
      const t = () => { if (!document.contains(root)) return; const now = performance.now(), ok = onScreen() && !hov && !drag && !document.hidden && now > hold; if (ok && now - last > AUTO) { last = now; vis = true; go(Math.round(tgt) + 1); } else if (!ok && now - last > AUTO) last = now - AUTO * 0.54; setTimeout(t, AUTO < 2000 ? 50 : 250); }; t(); }
    lay(); raf(loop);
  };
  const scan = () => document.querySelectorAll('.smp-gen-site.gworld.glv3').forEach(mk);
  scan(); setInterval(scan, 500);
})();

