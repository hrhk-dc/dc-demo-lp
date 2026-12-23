

/* 和モダン10万：強みの写真の「止めてスワイプでめくる」。この場所に来るとページのスクロールを一度止め、スワイプ（指・マウスのドラッグ・ホイール）で角折りのめくりを進める。
   3枚目まで見て、さらに先へスワイプするとスクロールが再開する。下から戻ってきた時は3枚目から逆にめくり、1枚目より前へスワイプすると上へ戻れる。 */
window.W6Swipe = class {
  constructor(wrap, N) {
    this.wrap = wrap; this.N = N; this.g = 0; this.locked = false; this.prev = null; this.anim = null; this.dead = false; this.cl = [];
    let n = wrap.parentElement; this.sc = window;
    while (n && n !== document.body && n !== document.documentElement) { const cs = getComputedStyle(n); if (/(auto|scroll)/.test(cs.overflowY) && n.scrollHeight > n.clientHeight + 2) { this.sc = n; break; } n = n.parentElement; }
    const on = (t, ev, f, o) => { t.addEventListener(ev, f, o); this.cl.push(() => t.removeEventListener(ev, f, o)); };
    /* スクロールしている入れ物（モーダルの枠か、ページ単体ならウィンドウ）を、実際のスクロールの発生元から毎回決める */
    on(document, 'scroll', (e) => { const t = e.target; const sc = (t === document || t === document.documentElement || t === document.body) ? window : t; if (sc !== window && !(sc.contains && sc.contains(this.wrap))) return; if (sc !== this.sc) { this.sc = sc; this.prev = null; } this.onScroll(); }, { passive: true, capture: true });
    on(window, 'wheel', (e) => this.onWheel(e), { passive: false });
    on(window, 'touchmove', (e) => { if (this.locked && e.cancelable) e.preventDefault(); }, { passive: false });
    on(wrap, 'pointerdown', (e) => this.down(e));
    on(window, 'pointermove', (e) => this.move(e), { passive: false });
    on(window, 'pointerup', (e) => this.up(e)); on(window, 'pointercancel', (e) => this.up(e));
    on(window, 'keydown', (e) => { if (!this.locked) return; if (['ArrowDown', 'PageDown', ' ', 'ArrowRight'].includes(e.key)) { e.preventDefault(); this.step(1); } else if (['ArrowUp', 'PageUp', 'ArrowLeft'].includes(e.key)) { e.preventDefault(); this.step(-1); } });
  }
  top() { const r = this.wrap.getBoundingClientRect(); const ct = this.sc === window ? 0 : this.sc.getBoundingClientRect().top; return r.top - ct; }
  scrollY() { return this.sc === window ? window.scrollY : this.sc.scrollTop; }
  setY(y) { if (this.sc === window) window.scrollTo(0, y); else this.sc.scrollTop = y; }
  lock(from) {
    this.locked = true; this.lockY = this.scrollY() + this.top(); this.setY(this.lockY);
    this.g = from === 'below' ? this.N - 1 : 0; this.wrap.classList.add('w6-locked'); this.quietUntil = performance.now() + 380; this.acc = 0;
  }
  unlock() { this.locked = false; this.wrap.classList.remove('w6-locked'); this.drag = null; }
  onScroll() {
    const t = this.top();
    if (this.locked) { if (Math.abs(t) > 0.5) this.setY(this.lockY); this.prev = 0; return; }
    if (this.prev !== null) {
      if (this.prev > 1 && t <= 1) this.lock('above');
      else if (this.prev < -1 && t >= -1) this.lock('below');
    }
    this.prev = this.top();
  }
  snapTo(target) {
    const g0 = this.g, t0 = performance.now(), d = 420; this.anim = true;
    const f = (now) => { if (this.dead) return; const u = Math.min(1, (now - t0) / d); const e = 1 - Math.pow(1 - u, 3); this.g = g0 + (target - g0) * e; if (u < 1) requestAnimationFrame(f); else { this.g = target; this.anim = false; this.quietUntil = performance.now() + 260; } };
    requestAnimationFrame(f);
  }
  step(dir) {
    if (this.anim) return;
    const cur = Math.round(this.g);
    if (dir > 0 && cur >= this.N - 1) { this.unlock(); this.setY(this.lockY + 2); this.prev = -2; return; }
    if (dir < 0 && cur <= 0) { this.unlock(); this.setY(this.lockY - 2); this.prev = 2; return; }
    this.snapTo(cur + dir);
  }
  onWheel(e) {
    if (!this.locked) return;
    e.preventDefault();
    const now = performance.now(); if (this.anim || now < this.quietUntil) { this.quietUntil = Math.max(this.quietUntil, now + 120); return; }
    const d = e.deltaMode === 1 ? e.deltaY * 32 : (Math.abs(e.deltaY) >= Math.abs(e.deltaX) ? e.deltaY : e.deltaX);
    this.acc += d; if (Math.abs(this.acc) > 40) { const dir = Math.sign(this.acc); this.acc = 0; this.step(dir); }
  }
  down(e) { if (!this.locked || this.anim || (e.button !== undefined && e.button > 0)) return; this.drag = { x: e.clientX, y: e.clientY, g0: this.g, id: e.pointerId }; try { this.wrap.setPointerCapture(e.pointerId); } catch (_) {} }
  move(e) {
    const d = this.drag; if (!d || e.pointerId !== d.id || !this.locked) return;
    if (e.cancelable) e.preventDefault();
    const dx = e.clientX - d.x, dy = e.clientY - d.y; const v = Math.abs(dy) >= Math.abs(dx) ? -dy : -dx;
    const span = Math.max(220, this.wrap.clientHeight * 0.5);
    this.g = Math.max(-0.35, Math.min(this.N - 1 + 0.35, d.g0 + v / span));
  }
  up(e) {
    const d = this.drag; if (!d || e.pointerId !== d.id) return; this.drag = null;
    const moved = this.g - d.g0; const base = Math.round(d.g0);
    if (Math.abs(moved) < 0.15) { this.snapTo(base); return; }
    const dir = Math.sign(moved);
    if (dir > 0 && base >= this.N - 1) { this.g = this.N - 1; this.unlock(); this.setY(this.lockY + 2); this.prev = -2; return; }
    if (dir < 0 && base <= 0) { this.g = 0; this.unlock(); this.setY(this.lockY - 2); this.prev = 2; return; }
    this.snapTo(Math.max(0, Math.min(this.N - 1, base + dir)));
  }
  destroy() { this.dead = true; this.unlock(); this.cl.forEach((f) => f()); }
};

/* 和モダン10万をページ単体で表示した時（モーダルを閉じた状態でサンプルが見えている時）も、動き（m3〜m6）を止めない */
window.__w6Busy = (function () { let t = 0, v = false; return function () { const n = performance.now(); if (n - t > 600) { t = n; const site = document.querySelector('.smp-gen-site.gnb-warm.glv3'); v = !!(site && !site.closest('[hidden]') && site.getClientRects().length); } return v; }; })();
/* 和モダン10万：文字の出現をスクロール位置に連動させる（時間で出さない）。画面下から入ってくる量に合わせて不透明度とぼかしが決まり、
   止まればその状態で止まり、戻せば戻る。画面に近い文字だけを毎フレーム計算し、値が変わった時だけ書き込む。 */
(function () {
  let els = [], site = null, lastScan = 0, lastMove = 0;
  const mv = () => { lastMove = performance.now(); }; window.addEventListener('scroll', mv, true); window.addEventListener('touchmove', mv, { passive: true, capture: true }); window.addEventListener('wheel', mv, { passive: true, capture: true });
  const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
  function scan() { site = document.querySelector('.smp-gen-site.gnb-warm.glv3:not(.wk)'); /* 和モダン10万（wk）は独自の出現 */ els = site ? Array.from(site.querySelectorAll('.m6-f')).filter((e) => !e.closest('.m6-split-pin')) : []; if (site) site.classList.add('w6-stext'); }
  function frame() {
    requestAnimationFrame(frame);
    const now = performance.now();
    if (now - lastScan > 1000) { lastScan = now; const cur = document.querySelector('.smp-gen-site.gnb-warm.glv3'); if (cur !== site || !els.length || (cur && !cur.contains(els[0]))) scan(); }
    if (!site || !els.length || !(window.__w6Busy && window.__w6Busy())) return;
    const vh = window.innerHeight; const idle = now - lastMove > 140;
    for (let i = 0; i < els.length; i++) {
      const e = els[i]; const r = e.getBoundingClientRect();
      let q;
      if (r.bottom < 0) q = 1; else if (r.top > vh * 1.2) q = 0;
      else {
        q = clamp((vh * 0.98 - r.top) / (vh * 0.14), 0, 1);
        if (r.bottom <= vh * 0.98 || (idle && r.top < vh * 0.94)) q = 1; /* 全体が画面に入った／スクロールが止まった時は、ぼやけ・薄さを残さず必ず出きる */
      }
      const k = Math.round(q * 1000) / 1000;
      if (e._w6q === k) continue; e._w6q = k;
      e.style.setProperty('opacity', String(k), 'important');
      e.style.setProperty('filter', k >= 1 ? 'none' : 'blur(' + ((1 - k) * 10).toFixed(2) + 'px)', 'important');
    }
  }
  requestAnimationFrame(frame);
})();
window.__w6Solo = function () { const site = document.querySelector('.smp-gen-site.gnb-warm.glv3'); return !!(site && !site.closest('[hidden]') && site.getClientRects().length); };
/* コーポレート10万もページ単体で表示した時に動き（m3〜m6・m12）を止めない（判定に1件足すだけ） */
(function () { const prev = window.__w6Solo; window.__w6Solo = function () { if (prev && prev()) return true; const s = document.querySelector('.smp-gen-site.gcorp.glv3:not(.cx3)'); return !!(s && !s.closest('[hidden]') && s.getClientRects().length); }; })();
/* 和モダン10万：強みの写真の「紙のページめくり」（Canvas 2D）。写真は画面に表示済みの img をそのまま描くので、配信元の設定（CORS）に左右されない。
   右下の角から左上へ、紙が円筒状にしなって曲がりながらめくれる。細い帯ごとに曲がりの角度で縮め・裏返し、裏は和紙色に写真がうっすら透ける。陰影・光・下に落ちる影も帯ごとに付ける。値はスクロール位置から渡される。 */
window.W6Curl = (function () {
  const ready = (im) => new Promise((res, rej) => { if (!im) return rej(new Error('no img')); if (im.complete && im.naturalWidth) return res(im); im.addEventListener('load', () => res(im), { once: true }); im.addEventListener('error', () => rej(new Error('load')), { once: true }); });
  class Curl {
    constructor(host, photos) {
      this.host = host; this.photos = photos; this.ok = false; this.state = null; this.gl = true; this.pr = true;
      const cv = document.createElement('canvas'); cv.className = 'w6-curl'; cv.setAttribute('aria-hidden', 'true'); this.cv = cv; this.ctx = cv.getContext('2d');
      Promise.all(photos.map((p) => ready(p.querySelector('img')))).then((ims) => {
        this.ims = ims; host.appendChild(cv); host.classList.add('w6-curl-on'); this.ok = true; this.size();
        const st = this.state; this.state = null; this.set(st ? st[0] : 0, st ? st[1] : 0);
        this.ro = new ResizeObserver(() => { this.size(); const s2 = this.state; this.state = null; if (s2) this.set(s2[0], s2[1]); }); this.ro.observe(host);
      }).catch(() => {});
    }
    size() {
      const r = this.host.getBoundingClientRect(); const dpr = Math.min(2, window.devicePixelRatio || 1);
      this.W = Math.max(1, r.width); this.H = Math.max(1, r.height); this.dpr = dpr;
      this.cv.width = Math.round(this.W * dpr); this.cv.height = Math.round(this.H * dpr);
      /* 写真を画面サイズに切り抜いた絵を1回だけ作っておき、めくりの帯はそこから描く（毎回の縮小を避けて軽く） */
      this.pages = this.ims.map((im) => {
        const c = document.createElement('canvas'); c.width = this.cv.width; c.height = this.cv.height; const x = c.getContext('2d');
        const ar = im.naturalWidth / im.naturalHeight, cr = this.W / this.H; let sx = 0, sy = 0, sw = im.naturalWidth, sh = im.naturalHeight;
        if (ar > cr) { sw = sh * cr; sx = (im.naturalWidth - sw) / 2; } else { sh = sw / cr; sy = (im.naturalHeight - sh) / 2; }
        try { x.drawImage(im, sx, sy, sw, sh, 0, 0, c.width, c.height); } catch (_) {}
        return c;
      });
    }
    set(i, k) {
      if (!this.ok) { this.state = [i, k]; return; }
      if (this.state && this.state[0] === i && Math.abs(this.state[1] - k) < 1e-4) return; this.state = [i, k];
      const n = this.pages.length; i = Math.max(0, Math.min(n - 1, i));
      const ctx = this.ctx, W = this.W, H = this.H, dpr = this.dpr, pg = this.pages;
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0); ctx.clearRect(0, 0, W, H);
      const page = (c) => ctx.drawImage(c, 0, 0, W, H);
      if (!(k > 0) || i + 1 >= n) { page(pg[i]); return; }
      const diag = Math.hypot(W, H);
      const R = diag * (0.07 + 0.07 * Math.sin(Math.PI * k));
      const ang = Math.atan2(H, W) + 0.22 * (1 - k) - 0.06;
      const dx = -Math.cos(ang), dy = -Math.sin(ang), ex = -dy, ey = dx; const Cx = W, Cy = H;
      const L = k * (diag + Math.PI * R + 40); const BIG = diag * 3;
      const band = (a0, a1) => { ctx.beginPath(); ctx.moveTo(Cx + a0 * dx - BIG * ex, Cy + a0 * dy - BIG * ey); ctx.lineTo(Cx + a1 * dx - BIG * ex, Cy + a1 * dy - BIG * ey); ctx.lineTo(Cx + a1 * dx + BIG * ex, Cy + a1 * dy + BIG * ey); ctx.lineTo(Cx + a0 * dx + BIG * ex, Cy + a0 * dy + BIG * ey); ctx.closePath(); };
      /* 1) めくれの下から出てくる次の写真と、めくれた紙が落とす影 */
      ctx.save(); band(-BIG, L); ctx.clip(); page(pg[i + 1]);
      const g = ctx.createLinearGradient(Cx + L * dx, Cy + L * dy, Cx + (L - R * 2.2) * dx, Cy + (L - R * 2.2) * dy);
      g.addColorStop(0, 'rgba(20,14,8,.5)'); g.addColorStop(0.35, 'rgba(20,14,8,.18)'); g.addColorStop(1, 'rgba(20,14,8,0)');
      ctx.fillStyle = g; ctx.fillRect(0, 0, W, H); ctx.restore();
      /* 2) まだめくれていない平らな部分 */
      ctx.save(); band(L, BIG); ctx.clip(); page(pg[i]);
      const g2 = ctx.createLinearGradient(Cx + L * dx, Cy + L * dy, Cx + (L + R * 0.8) * dx, Cy + (L + R * 0.8) * dy);
      g2.addColorStop(0, 'rgba(20,14,8,.16)'); g2.addColorStop(1, 'rgba(20,14,8,0)'); ctx.fillStyle = g2; ctx.fillRect(0, 0, W, H); ctx.restore();
      /* 3) 曲がっている部分：折り目側から角に向かって、細い帯ごとに描く（奥から手前の順） */
      const step = Math.max(1.5, Math.min(4, (Math.PI * R) / 90)); const PR = Math.PI * R;
      for (let u = 0; u < L + step; u += step) {
        const a0 = L - u - step, a1 = L - u, ac = (a0 + a1) / 2, uc = L - ac;
        if (a1 < -step) break;
        let ap, kk, th;
        if (uc < PR) { th = uc / R; ap = L - R * Math.sin(th); kk = Math.cos(th); } else { th = Math.PI; ap = L + (uc - PR); kk = -1; }
        if (Math.abs(kk) < 0.02) kk = kk < 0 ? -0.02 : 0.02;
        const m = kk - 1, cd = Cx * dx + Cy * dy; const tt = (ap - ac) - m * (cd + ac);
        ctx.save();
        ctx.transform(1 + m * dx * dx, m * dx * dy, m * dx * dy, 1 + m * dy * dy, tt * dx, tt * dy);
        ctx.beginPath(); ctx.rect(0, 0, W, H); ctx.clip(); band(a0 - 0.8, a1 + 0.8); ctx.clip();
        if (kk > 0) {
          page(pg[i]);
          const dark = (1 - kk) * 0.38; const spec = Math.pow(Math.max(0, 1 - Math.abs(kk - 0.45) * 2.4), 4) * 0.28;
          if (dark > 0.005) { ctx.fillStyle = 'rgba(25,18,10,' + dark.toFixed(3) + ')'; ctx.fillRect(0, 0, W, H); }
          if (spec > 0.005) { ctx.fillStyle = 'rgba(255,250,238,' + spec.toFixed(3) + ')'; ctx.fillRect(0, 0, W, H); }
        } else {
          ctx.fillStyle = '#F1EDE3'; ctx.fillRect(0, 0, W, H);
          ctx.globalAlpha = 0.14; page(pg[i]); ctx.globalAlpha = 1;
          const lit = 0.8 + 0.2 * (-kk); const dark = (1 - lit) * 0.9; const spec = Math.pow(Math.max(0, 1 - Math.abs(-kk - 0.5) * 2.4), 4) * 0.22;
          if (dark > 0.005) { ctx.fillStyle = 'rgba(60,45,30,' + dark.toFixed(3) + ')'; ctx.fillRect(0, 0, W, H); }
          if (spec > 0.005) { ctx.fillStyle = 'rgba(255,255,250,' + spec.toFixed(3) + ')'; ctx.fillRect(0, 0, W, H); }
        }
        ctx.restore();
      }
    }
    destroy() { if (this.ro) this.ro.disconnect(); if (this.cv) this.cv.remove(); this.host.classList.remove('w6-curl-on'); }
  }
  return Curl;
})();

