

/* MISERU+ 10万円(.glv3) 全型共通：スクロールで横に流れる写真の帯を、横スクロール（スワイプ・ドラッグ・トラックパッドの横移動）でも動かせるようにする
   各型の「縦スクロールで横に流れる」動き（transform）はそのまま。横に動かした分は translate で上乗せし、毎フレーム
   「帯の端が枠の内側に入り込まない範囲」に収め直すので、縦スクロールに戻っても位置が破綻しない。
   生成ごとに初期化・表示されなくなったら破棄。 */
(() => {
  'use strict';
  const SEL = '.gw-mosaic, .m6w-strip, .m6-ctrack';
  let ctl = null;
  class M13 {
    constructor(site) { this.site = site; this.gen = site.querySelector('section'); this.dead = false; this.cl = []; this.items = []; this.raf = 0; this.t = setTimeout(() => this.init(), 400); }
    init() {
      if (this.dead) return;
      this.site.querySelectorAll(SEL).forEach((m) => {
        if (m.matches('.gworld .gw-mosaic, .gcorp .m6-ctrack')) { this.native(m); return; } /* コーポレートの帯もブラウザ本来の横スクロールで動かす */
        const sec = m.closest('section') || m.parentElement;
        const it = { m, sec, x: 0, v: 0, drag: null, moved: 0 };
        m.classList.add('m13-drag');
        const down = (e) => {
          if (e.button !== undefined && e.button !== 0) return;
          it.drag = { id: e.pointerId, sx: e.clientX, sy: e.clientY, x0: it.x, lock: e.pointerType === 'mouse' ? 'x' : null, lx: e.clientX, lt: performance.now() };
          it.moved = 0; it.v = 0;
        };
        const move = (e) => {
          const d = it.drag; if (!d || d.id !== e.pointerId) return;
          const dx = e.clientX - d.sx, dy = e.clientY - d.sy;
          if (!d.lock) { if (Math.abs(dx) < 6 && Math.abs(dy) < 6) return; d.lock = Math.abs(dx) > Math.abs(dy) ? 'x' : 'y'; if (d.lock === 'x') { try { m.setPointerCapture(e.pointerId); } catch (_) {} } }
          if (d.lock !== 'x') return;
          e.preventDefault();
          it.x = d.x0 + dx; it.moved = Math.max(it.moved, Math.abs(dx));
          const now = performance.now(); it.v = (e.clientX - d.lx) / Math.max(1, now - d.lt) * 16; d.lx = e.clientX; d.lt = now;
          m.classList.add('m13-dragging');
        };
        const up = (e) => { const d = it.drag; if (!d || d.id !== e.pointerId) return; it.drag = null; m.classList.remove('m13-dragging'); try { m.releasePointerCapture(e.pointerId); } catch (_) {} };
        const click = (e) => { if (it.moved > 6) { e.preventDefault(); e.stopPropagation(); it.moved = 0; } };
        const wheel = (e) => { if (Math.abs(e.deltaX) > Math.abs(e.deltaY) && Math.abs(e.deltaX) > 1) { e.preventDefault(); it.x -= e.deltaX; it.v = 0; } };
        const dragstart = (e) => e.preventDefault();
        m.addEventListener('pointerdown', down);
        m.addEventListener('pointermove', move);
        m.addEventListener('pointerup', up); m.addEventListener('pointercancel', up);
        m.addEventListener('click', click, true);
        m.addEventListener('wheel', wheel, { passive: false });
        m.addEventListener('dragstart', dragstart);
        this.cl.push(() => {
          m.removeEventListener('pointerdown', down); m.removeEventListener('pointermove', move); m.removeEventListener('pointerup', up); m.removeEventListener('pointercancel', up);
          m.removeEventListener('click', click, true); m.removeEventListener('wheel', wheel); m.removeEventListener('dragstart', dragstart);
          m.classList.remove('m13-drag', 'm13-dragging'); m.style.removeProperty('translate');
        });
        this.items.push(it);
      });
      if (!this.items.length && !this.nat) { this.tries = (this.tries || 0) + 1; if (this.tries < 30) this.t = setTimeout(() => this.init(), 300); return; } /* 帯が型の仕組みで後から作られる（端末が遅い時など）場合に備え、見つかるまで少し待って探し直す */
      const loop = () => { if (this.dead) return; this.tick(); this.raf = requestAnimationFrame(loop); };
      this.raf = requestAnimationFrame(loop);
    }
    /* 世界観：帯を横スクロールできる入れ物に入れ、縦スクロールでの流れは scrollLeft で再現する（スワイプ・トラックパッドはブラウザ本来の横スクロール、マウスはドラッグ） */
    native(m) {
      const sec = m.closest('section') || m.parentElement;
      const sc = document.createElement('div'); sc.className = 'm13-scroller';
      m.parentElement.insertBefore(sc, m); sc.appendChild(m);
      /* 帯の写真は横の画面外に並ぶので、遅延読み込みのままだと出てこない。帯の中はすぐ読み込む */
      m.querySelectorAll('img').forEach((im) => { if (im.loading === 'lazy') { im.loading = 'eager'; const u = im.getAttribute('src'); if (u && !im.complete) { im.src = ''; im.src = u; } } });
      const n = { m, sc, sec, user: 0, auto: 0, set: -1, drag: null, moved: 0, v: 0 };
      const onScroll = () => { if (Math.abs(sc.scrollLeft - n.set) > 1) { n.user = sc.scrollLeft - n.auto; n.v = 0; n.lastUser = performance.now(); } };
      /* 指で触れている間は、縦スクロールの流れが scrollLeft を書き戻して指の動きとぶつからないようにする（コーポレートのみ tickNative で使う） */
      const tS = () => { n.touching = true; n.lastUser = performance.now(); }, tE = () => { n.touching = false; n.lastUser = performance.now(); };
      sc.addEventListener('touchstart', tS, { passive: true }); sc.addEventListener('touchend', tE, { passive: true }); sc.addEventListener('touchcancel', tE, { passive: true });
      const down = (e) => { if (e.pointerType !== 'mouse' || e.button !== 0) return; n.drag = { sx: e.clientX, u0: n.user, id: e.pointerId, lx: e.clientX, lt: performance.now() }; n.moved = 0; n.v = 0; try { sc.setPointerCapture(e.pointerId); } catch (_) {} sc.classList.add('m13-dragging'); };
      const move = (e) => { const d = n.drag; if (!d || d.id !== e.pointerId) return; const dx = e.clientX - d.sx; n.user = d.u0 - dx; n.moved = Math.max(n.moved, Math.abs(dx)); const now = performance.now(); n.v = -(e.clientX - d.lx) / Math.max(1, now - d.lt) * 16; d.lx = e.clientX; d.lt = now; e.preventDefault(); };
      const up = (e) => { if (!n.drag || n.drag.id !== e.pointerId) return; n.drag = null; sc.classList.remove('m13-dragging'); try { sc.releasePointerCapture(e.pointerId); } catch (_) {} };
      const click = (e) => { if (n.moved > 6) { e.preventDefault(); e.stopPropagation(); n.moved = 0; } };
      const wheel = (e) => { if (Math.abs(e.deltaX) > Math.abs(e.deltaY)) e.stopPropagation(); }; /* 横の動きは慣性スクロール側に渡さずブラウザ本来の横スクロールに任せる */
      sc.addEventListener('scroll', onScroll, { passive: true });
      sc.addEventListener('pointerdown', down); sc.addEventListener('pointermove', move); sc.addEventListener('pointerup', up); sc.addEventListener('pointercancel', up);
      sc.addEventListener('click', click, true); sc.addEventListener('wheel', wheel, { passive: true }); sc.addEventListener('dragstart', (e) => e.preventDefault());
      this.cl.push(() => { sc.parentElement.insertBefore(m, sc); sc.remove(); });
      this.nat = n;
    }
    tickNative() {
      const n = this.nat; if (!n) return;
      if (!n.drag && Math.abs(n.v) > 0.2) { n.user += n.v; n.v *= 0.92; }
      const vh = window.innerHeight; const rc = n.sec.getBoundingClientRect();
      let p = Math.min(1, Math.max(0, (vh - rc.top) / (vh + rc.height)));
      /* コーポレート：帯が画面にある間に最後の写真まで流れ切るよう、帯の上端が画面の90%→20%を通る間で 0→1 にする */
      if (n.corp === undefined) n.corp = n.m.matches('.gcorp .m6-ctrack');
      if (n.corp) { const st = n.sc.getBoundingClientRect().top; p = Math.min(1, Math.max(0, (vh * 0.9 - st) / (vh * 0.4))); /* 帯の上端が画面の90%→50%の間で流れ切る（余裕をもって最後まで届く） */ }
      const max = Math.max(0, n.sc.scrollWidth - n.sc.clientWidth);
      n.auto = max * p;
      /* コーポレート：指で操作中・直後（慣性スクロール中）は書き戻さず、今の位置を受け入れる */
      if (n.corp && (n.touching || performance.now() - (n.lastUser || 0) < 160)) { n.user = Math.min(max, Math.max(0, n.sc.scrollLeft)) - n.auto; n.set = n.sc.scrollLeft; return; }
      const want = Math.min(max, Math.max(0, n.auto + n.user));
      n.user = want - n.auto; /* 端を越えた分は捨てる：縦スクロールに戻っても位置が飛ばない */
      if (Math.abs(n.sc.scrollLeft - want) > 0.5) { n.set = want; n.sc.scrollLeft = want; }
    }
    tick() {
      this.tickNative();
      for (const it of this.items) {
        if (!it.drag && Math.abs(it.v) > 0.2) { it.x += it.v; it.v *= 0.92; } else if (!it.drag) it.v = 0; /* 指を離した後の慣性 */
        const s = it.sec.getBoundingClientRect(); const r = it.m.getBoundingClientRect();
        const ap = it.applied || 0; const left = r.left - ap, right = r.right - ap; /* 横に動かす前（縦スクロールの動きだけ）の位置 */
        /* 帯の端が枠の内側に入り込まない範囲だけ動かせる。縦スクロールの動きで既に端が入っている側へは動かさない */
        let max = Math.max(0, s.left - left), min = Math.min(0, s.right - right);
        if (right - left <= s.width + 1) { min = 0; max = 0; }
        const x = Math.min(max, Math.max(min, it.x));
        if (x !== it.x) { it.x = x; if (!it.drag) it.v = 0; }
        if (it.applied !== x) { it.m.style.setProperty('translate', `${x.toFixed(1)}px 0`, 'important'); it.applied = x; }
      }
    }
    destroy() { if (this.dead) return; this.dead = true; clearTimeout(this.t); cancelAnimationFrame(this.raf); this.cl.forEach((f) => { try { f(); } catch (_) {} }); this.cl = []; }
  }
  function visibleSite() {
    const site = document.querySelector('.smp-gen-site.glv3:not(.cx3)');
    if (!site || site.closest('[hidden]') || !site.getClientRects().length) return null;
    return site;
  }
  function sync() {
    const site = visibleSite();
    if (ctl && (ctl.site !== site || ctl.gen !== (site && site.querySelector('section')))) { ctl.destroy(); ctl = null; } /* オープニング等で先頭要素が出入りしても作り直さない */
    if (site && !ctl) ctl = new M13(site);
  }
  const mo = new MutationObserver(sync);
  const start = () => { mo.observe(document.body, { childList: true, subtree: true, attributes: true, attributeFilter: ['hidden'] }); sync(); };
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start); else start();
})();

