

/* コーポレート型 10万円（.cx3）専用の動き 2026-12-19 第2版
   オープニング（00→100のカウントと上下に開く幕）／見出しが1文字ずつ立ち上がる／ヒーロー写真がマウスとスクロールで動く／
   写真の背景の視差／紹介文は画面に入ると1文字ずつ時間で点り、最後まで点りきる／見出し・本文は画面に入った時に一度だけ下から現れ、必ず濃くはっきり止まる／数字のカウントアップと円の線／カードが傾き光が付いてくる／ボタンが吸い付く／
   強みは背景の写真ごと入れ替わる／全幅写真が円の窓から開き店名が浮かぶ／追従するカーソルの輪（PC・マウスのみ）。
   横に動く部分（導入事例のカバーフロー・英字の帯）は縦スクロールに連動させない（カバーフローは1.8秒ごとに自動で次へ、手動操作中は止めて少し後に再開。帯は自動で流れる）。
   ヘッダーは透過。下にスクロールすると右上のハンバーガーにまとまる（輪は読み進めた量）。
   モーダルでも単体ページでも動く。幅の切り替えはサイトの実幅で行う。reduced-motion では動きを付けず、すべて表示したまま。 */
(() => {
  const RM = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const FINE = window.matchMedia && window.matchMedia('(hover: hover) and (pointer: fine)').matches;
  let ctl = null;
  const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
  const ss = (a, b, v) => { const t = clamp((v - a) / (b - a), 0, 1); return t * t * (3 - 2 * t); };
  class CX {
    constructor(site) {
      this.site = site; this.dead = false; this.cl = []; this.raf = 0;
      this.fit(); this.nav(); this.gallery(); this.hdInit();
      if (RM) { site.classList.add('cx-in'); return; }
      site.classList.add('cx-mo');
      const q = (s) => site.querySelector(s), qa = (s) => Array.from(site.querySelectorAll(s));
      this.items = qa('[data-cx],[data-cxl],[data-cxi]');
      this.counts = qa('[data-count]').map((el) => ({ el, box: el.closest('.cx-nums') || el, txt: el.textContent, done: false }));  /* 位置はカードの動きに左右されない外枠で判定 */
      this.counts.forEach((c) => { c.el.textContent = c.txt.replace(/[0-9]/g, '0'); });
      this.hero = q('.cx-hero'); this.pars = qa('.cx-bg.cx-par');
      this.stmt();
      this.fx = { items: qa('.cx-fx-item'), steps: qa('.cx-fx-step'), nav: qa('.cx-fx-nav span'), idx: 0 };
      this.wide = q('.cx-wide');
      this.opening();
      /* 自分のスクロール（ページかモーダル）だけに反応する。背景のページなど他の要素のスクロールは無視 */
      const on = (e) => { if (e && e.type === 'scroll' && !this.ownScroll(e.target)) return; if (!this.raf) this.raf = requestAnimationFrame(() => { this.raf = 0; this.tick(); }); };
      this.on = on;
      document.addEventListener('scroll', on, { passive: true, capture: true }); window.addEventListener('resize', on);
      this.cl.push(() => { document.removeEventListener('scroll', on, { capture: true }); window.removeEventListener('resize', on); cancelAnimationFrame(this.raf); clearTimeout(this.idle); });
      if (FINE) { this.pointer(); }
      this.tick(); setTimeout(() => this.tick(), 500);
    }
    ownScroll(t) { return t === document || t === document.documentElement || t === document.body || t === window || (t && t.classList && t.classList.contains('smp-gen-overlay')); }
    get sc() { const ov = this.site.closest('.smp-gen-overlay'); return (ov && !ov.hasAttribute('hidden') && ov.scrollHeight > ov.clientHeight + 2) ? ov : null; }
    vh() { return this.sc ? this.sc.clientHeight : window.innerHeight; }
    top0() { return this.sc ? this.sc.getBoundingClientRect().top : 0; }
    fit() {
      const s = this.site;
      const f = () => {
        const w = s.clientWidth || window.innerWidth;
        s.style.setProperty('--cx-w', w + 'px');
        s.classList.toggle('cx-md', w < 1100); s.classList.toggle('cx-nv', w < 900); s.classList.toggle('cx-sm', w < 768);
        if (this.on) this.on();
      };
      f(); window.addEventListener('resize', f); this.cl.push(() => window.removeEventListener('resize', f));
      if (window.ResizeObserver) { let lw = 0; const ro = new ResizeObserver(() => { const w = s.clientWidth; if (w !== lw) { lw = w; f(); } }); ro.observe(s); this.cl.push(() => ro.disconnect()); }
    }
    opening() {
      const s = this.site;
      if (s.dataset.cxOp) { s.classList.add('cx-in'); return; }
      s.dataset.cxOp = '1';
      const shop = (s.querySelector('.cx-logo-tx') || {}).textContent || '';
      const op = document.createElement('div'); op.className = 'cx-op'; op.setAttribute('aria-hidden', 'true');
      op.innerHTML = '<b><span></span></b><i></i><small>000</small>'; op.querySelector('b span').textContent = shop;
      s.insertBefore(op, s.firstChild);
      const num = op.querySelector('small'), t0 = performance.now(), D = 1100;
      const step = (now) => { if (this.dead || !op.isConnected) return; const k = clamp((now - t0) / D, 0, 1), e = 1 - Math.pow(1 - k, 3); num.textContent = String(Math.round(e * 100)).padStart(3, '0'); op.style.setProperty('--op', e.toFixed(3)); if (k < 1) requestAnimationFrame(step); };
      requestAnimationFrame(step);
      const t1 = setTimeout(() => op.classList.add('out'), 1250);
      const t2 = setTimeout(() => s.classList.add('cx-in'), 1450);
      const t3 = setTimeout(() => op.remove(), 2600);
      this.cl.push(() => { clearTimeout(t1); clearTimeout(t2); clearTimeout(t3); op.remove(); });
    }
    stmt() {
      const el = this.site.querySelector('[data-cxs]'); this.st = null; if (!el) return;
      const txt = el.textContent; el.setAttribute('aria-label', txt);
      el.innerHTML = Array.from(txt).map((c, i) => '<span class="cx-ch" aria-hidden="true" style="--ci:' + i + '">' + c.replace(/&/g, '&amp;').replace(/</g, '&lt;') + '</span>').join('');
      this.st = { el, chs: Array.from(el.children) };
      this.cl.push(() => { el.textContent = txt; el.removeAttribute('aria-label'); });
    }
    tick() {
      if (this.dead) return;
      const vh = this.vh(), t0 = this.top0(), s = this.site;
      const sr = this.sc || document.scrollingElement, y = sr.scrollTop;
      const atEnd = y + (this.sc ? sr.clientHeight : window.innerHeight) >= sr.scrollHeight - 4;
      /* 入場：スクロール中は画面の下から10%に入ったら一度だけ。スクロールが止まったら、画面に少しでも見えているものは全部出しきる */
      const reveal = (lim) => { for (const el of this.items) {
        if (el.__in) continue;
        const r = el.getBoundingClientRect(), top = r.top - t0;
        if (top < lim && r.bottom - t0 > 0) { el.__in = true; el.classList.add('is-in'); }
        else if (top < lim) { el.__in = true; el.classList.add('is-in'); }
      } };
      reveal(atEnd ? vh : vh * 0.9);
      clearTimeout(this.idle); this.idle = setTimeout(() => { if (!this.dead) { reveal(this.vh() + 90); for (const c of this.counts) { if (!c.done && c.box.getBoundingClientRect().top - this.top0() < this.vh()) { c.done = true; this.count(c); } } if (this.st && !this.st.done && this.st.el.getBoundingClientRect().top - this.top0() < this.vh()) { this.st.done = true; this.st.el.classList.add('is-in'); } } }, 280);
      for (const c of this.counts) {
        if (c.done) continue;
        const r = c.box.getBoundingClientRect(); if (r.top - t0 < vh * 0.9 || atEnd) { c.done = true; this.count(c); }
      }
      if (this.hero) {
        const hr = this.hero.getBoundingClientRect(), p = clamp(-(hr.top - t0) / hr.height, 0, 1);
        this.hero.style.setProperty('--hp', p.toFixed(4)); this.hero.style.setProperty('--hy', (p * hr.height * 0.22).toFixed(1) + 'px');
      }
      for (const b of this.pars) {
        const sec = b.parentElement, r = sec.getBoundingClientRect(), top = r.top - t0;
        if (top > vh || top + r.height < 0) continue;
        const k = clamp((vh - top) / (vh + r.height), 0, 1);
        b.style.setProperty('--py', ((k - 0.5) * Math.min(r.height, vh * 1.4) * 0.16).toFixed(1) + 'px');
      }
      /* 紹介文：画面に入ったら1文字ずつ時間で点り、最後まで点りきる（スクロール位置で止まらない） */
      if (this.st && !this.st.done) {
        const top = this.st.el.getBoundingClientRect().top - t0;
        if (top < vh * 0.82 || atEnd) { this.st.done = true; this.st.el.classList.add('is-in'); }
      }
      const fx = this.fx;
      if (fx.steps.length) {
        let idx = 0;
        fx.steps.forEach((e, i) => { const r = e.getBoundingClientRect(); if (r.top - t0 < vh * 0.5) idx = i; });
        if (idx !== fx.idx || !fx.init) {
          fx.idx = idx; fx.init = true;
          fx.items.forEach((e, i) => e.classList.toggle('on', i === idx));
          fx.steps.forEach((e, i) => e.classList.toggle('on', i === idx));
          fx.nav.forEach((e, i) => e.classList.toggle('on', i === idx));
        }
        const f0 = fx.steps[0].getBoundingClientRect(), f1 = fx.steps[fx.steps.length - 1].getBoundingClientRect();
        const sec = fx.steps[0].closest('.cx-whysec'); if (sec) sec.classList.toggle('fx-on', f0.top - t0 < vh * 0.62 && f1.bottom - t0 > vh * 0.7);
      }
      if (this.wide) {
        const r = this.wide.getBoundingClientRect(), dist = Math.max(1, r.height - vh), p = clamp(-(r.top - t0) / dist, 0, 1);
        const pe = clamp((vh - (r.top - t0)) / vh, 0, 1) * 0.25 + p * 0.75;
        const wc = ss(0.02, 0.55, pe); this.wide.style.setProperty('--wc', wc.toFixed(4));
        /* 店名は、円の窓に全部入る大きさまで開いたら現れる（窓の端で文字が欠けない） */
        const ww = this.wide.querySelector('.cx-wide-word'), pin = this.wide.querySelector('.cx-wide-pin');
        let fit = 0.82;
        if (ww && pin) { const W = pin.clientWidth, Hh = pin.clientHeight, ref = Math.sqrt(W * W + Hh * Hh) / Math.SQRT2, need = Math.hypot(ww.offsetWidth / 2, ww.offsetHeight / 2) + 12; fit = clamp((need / ref * 100 - 22) / 53, 0, 1); }
        this.wide.classList.toggle('wd-on', wc >= fit);
      }
    }
    /* ヘッダー：下にスクロールしたら右上のハンバーガーにまとめる（動きを減らす設定でも同じ）。輪は読み進めた量 */
    hdInit() {
      const s = this.site;
      const f = () => {
        if (this.dead) return;
        const sc = this.sc, sr = sc || document.scrollingElement;
        const top = s.getBoundingClientRect().top - this.top0();
        const col = top < -60;
        if (col !== s.classList.contains('cx-col')) {
          s.classList.toggle('cx-col', col);
          if (!col && !s.classList.contains('cx-nv')) { const h = s.querySelector('.cx-ham[open]'); if (h) h.open = false; }
        }
        const vh = sc ? sc.clientHeight : window.innerHeight, max = Math.max(1, s.offsetHeight - vh);
        s.style.setProperty('--cx-pg', clamp(-top / max, 0, 1).toFixed(4));
      };
      let r = 0; const on = (e) => { if (e && e.type === 'scroll' && !this.ownScroll(e.target)) return; if (!r) r = requestAnimationFrame(() => { r = 0; f(); }); };
      document.addEventListener('scroll', on, { passive: true, capture: true }); window.addEventListener('resize', on);
      /* メニューの外を押したら閉じる */
      const out = (e) => { const h = s.querySelector('.cx-ham[open]'); if (h && !h.contains(e.target)) h.open = false; };
      document.addEventListener('pointerdown', out);
      this.cl.push(() => { document.removeEventListener('scroll', on, { capture: true }); window.removeEventListener('resize', on); document.removeEventListener('pointerdown', out); cancelAnimationFrame(r); });
      f(); setTimeout(f, 300);
    }
    hdH() { const h = this.site.querySelector('.cx-hd'); return h ? h.offsetHeight : 70; }
    count(c) {
      const target = parseFloat(c.txt.replace(/,/g, '')); const comma = c.txt.indexOf(',') >= 0; const t0 = performance.now(); const d = 1400;
      const step = (now) => {
        if (this.dead) return; const k = clamp((now - t0) / d, 0, 1); const e = 1 - Math.pow(1 - k, 4);
        const v = Math.round(target * e); c.el.textContent = comma ? v.toLocaleString('en-US') : String(v);
        if (k < 1) requestAnimationFrame(step); else c.el.textContent = c.txt;
      };
      requestAnimationFrame(step);
    }
    /* PC・マウス：ヒーローの写真と光がマウスに付いてくる／カードの傾きと光／ボタンが吸い付く／カーソルの輪 */
    pointer() {
      const s = this.site;
      const cur = document.createElement('div'); cur.className = 'cx-cur'; cur.setAttribute('aria-hidden', 'true'); s.appendChild(cur);
      this.cl.push(() => cur.remove());
      const m = { tx: 0, ty: 0, x: 0, y: 0, raf: 0 };
      const loop = () => {
        m.raf = 0; m.x += (m.tx - m.x) * 0.08; m.y += (m.ty - m.y) * 0.08;
        if (this.hero) { this.hero.style.setProperty('--mx', m.x.toFixed(4)); this.hero.style.setProperty('--my', m.y.toFixed(4)); }
        if (Math.abs(m.tx - m.x) > 0.001 || Math.abs(m.ty - m.y) > 0.001) m.raf = requestAnimationFrame(loop);
      };
      const mv = (e) => {
        if (this.dead) return;
        const inSite = s.contains(e.target) && !s.classList.contains('cx-sm');
        cur.classList.toggle('on', inSite);
        if (inSite) {
          cur.style.setProperty('--cx-cx', e.clientX + 'px'); cur.style.setProperty('--cx-cy', e.clientY + 'px');
          const big = e.target.closest('a,button,summary,.cx-biz,.cx-wk');
          cur.classList.toggle('big', !!big); cur.style.setProperty('--cx-cs', big ? (e.target.closest('.cx-biz,.cx-wk') ? '2.2' : '1.5') : '1');
        }
        if (this.hero) {
          const r = this.hero.getBoundingClientRect();
          if (e.clientY >= r.top && e.clientY <= r.bottom) { m.tx = ((e.clientX - r.left) / r.width - 0.5) * 2; m.ty = ((e.clientY - r.top) / r.height - 0.5) * 2; if (!m.raf) m.raf = requestAnimationFrame(loop); }
        }
        const card = e.target.closest('[data-cxt]');
        if (card && s.contains(card)) {
          const r = card.getBoundingClientRect(), px = (e.clientX - r.left) / r.width, py = (e.clientY - r.top) / r.height;
          card.classList.add('tilt'); card.style.setProperty('--ry', ((px - 0.5) * 7).toFixed(2) + 'deg'); card.style.setProperty('--rx', ((0.5 - py) * 6).toFixed(2) + 'deg');
          card.style.setProperty('--sx', (px * 100).toFixed(1) + '%'); card.style.setProperty('--sy', (py * 100).toFixed(1) + '%');
          if (this.tc && this.tc !== card) this.untilt(this.tc); this.tc = card;
        } else if (this.tc) { this.untilt(this.tc); this.tc = null; }
        const btn = e.target.closest('.cx-btn,.cx-hd-cta');
        if (btn && s.contains(btn)) {
          const r = btn.getBoundingClientRect();
          btn.style.setProperty('--mgx', ((e.clientX - r.left - r.width / 2) * 0.22).toFixed(1) + 'px'); btn.style.setProperty('--mgy', ((e.clientY - r.top - r.height / 2) * 0.3).toFixed(1) + 'px');
          if (this.mb && this.mb !== btn) this.unmag(this.mb); this.mb = btn;
        } else if (this.mb) { this.unmag(this.mb); this.mb = null; }
      };
      const lv = () => { cur.classList.remove('on'); };
      window.addEventListener('pointermove', mv, { passive: true }); document.addEventListener('pointerleave', lv);
      this.cl.push(() => { window.removeEventListener('pointermove', mv); document.removeEventListener('pointerleave', lv); cancelAnimationFrame(m.raf); });
    }
    untilt(c) { c.classList.remove('tilt'); c.style.setProperty('--rx', '0deg'); c.style.setProperty('--ry', '0deg'); }
    unmag(b) { b.style.setProperty('--mgx', '0px'); b.style.setProperty('--mgy', '0px'); }
    nav() {
      const s = this.site;
      const go = (e) => {
        const a = e.target.closest('[data-to]'); if (!a || !s.contains(a)) return;
        e.preventDefault(); const id = a.getAttribute('data-to');
        const t = id === 'top' ? s : s.querySelector('#gc-s-' + id); if (!t) return;
        const ham = s.querySelector('.cx-ham[open]'); if (ham) ham.open = false;
        const sc = this.sc, beh = RM ? 'auto' : 'smooth';
        if (id === 'top') { (sc || window).scrollTo({ top: sc ? 0 : s.getBoundingClientRect().top + window.scrollY, behavior: beh }); return; }
        const hd = (s.querySelector('.cx-hd') || {}).offsetHeight || 70;
        if (sc) sc.scrollTo({ top: sc.scrollTop + t.getBoundingClientRect().top - this.top0() - hd + 1, behavior: beh });
        else window.scrollTo({ top: window.scrollY + t.getBoundingClientRect().top - hd + 1, behavior: beh });
      };
      s.addEventListener('click', go); this.cl.push(() => s.removeEventListener('click', go));
    }
    gallery() {
      /* 導入事例・物件のカバーフロー。1.8秒ごとに自動で次へ（ループ）。
         手動（矢印・ドラッグ・スワイプ・トラックパッドの横スクロール・キーボードの左右・横の写真をクリック）の間は自動を止め、
         触り終えて3秒たつと自動を再開（最初の送りはその1.8秒後）。縦スクロールには連動しない。動きを減らす設定の時は滑らかに動かさず、ぱっと切り替える */
      const s = this.site, wk = s.querySelector('.cx-wk'), tr = s.querySelector('.cx-wk-track'); if (!wk || !tr) return;
      const cards = Array.from(tr.children), n = cards.length; if (n < 2) return;
      const cnt = s.querySelector('.cx-wk-cnt b'), bar = s.querySelector('.cx-wk-bar');
      const prev = s.querySelector('.cx-wk-b.prev'), next = s.querySelector('.cx-wk-b.next');
      const AUTO = 1800, RESUME = 3000, LOOP = n >= 4;
      wk.classList.add('cf'); wk.scrollLeft = 0;
      let pos = 0, tgt = 0, drag = null, moved = 0, hold = 0, last = performance.now(), wheel = 0, wt = 0, raf = 0, shown = -1;
      const W = () => cards[0].offsetWidth || 300, STEP = () => Math.max(80, W() * (s.classList.contains('cx-sm') ? 0.8 : 0.66));  /* 指の動きと写真の動きをそろえる */
      const idx = () => { const r = Math.round(tgt); return LOOP ? ((r % n) + n) % n : clamp(r, 0, n - 1); };
      const lay = () => {
        const w = W(), sm = s.classList.contains('cx-sm');
        const gx = sm ? 0.8 : 0.66, fx = sm ? 0.18 : 0.24;
        cards.forEach((c, i) => {
          let d = i - pos; if (LOOP) { d = ((d % n) + n) % n; if (d > n / 2) d -= n; }
          const a = Math.abs(d), sg = d < 0 ? -1 : 1, ne = Math.min(a, 1), fa = Math.max(a - 1, 0);
          const x = sg * (ne * gx * w + fa * fx * w), z = -(ne * 260 + fa * 120), ry = -sg * ne * 38, k = 1 - ne * 0.12 - Math.min(fa, 2) * 0.04;
          const t = 'translateX(-50%) perspective(1400px) translate3d(' + x.toFixed(1) + 'px,0,' + z.toFixed(1) + 'px) rotateY(' + ry.toFixed(2) + 'deg) scale(' + k.toFixed(3) + ')';
          c.style.transform = t; c.style.webkitTransform = t;
          c.style.zIndex = String(100 - Math.round(a * 10));
          /* 一番奥（反対側へ回り込む位置）は見えない所で入れ替える。それ以外は常に不透明（薄い写真は作らない） */
          const lim = LOOP ? n / 2 - 0.5 : n;
          const op = clamp((lim + 0.5 - a) / 0.5, 0, 1);
          c.style.opacity = op >= 0.999 ? '' : op.toFixed(3);
          c.style.visibility = op < 0.01 ? 'hidden' : '';
          c.style.setProperty('--cf-sh', (Math.min(a, 1.5) * 0.42).toFixed(3));
          c.setAttribute('aria-hidden', a > 0.5 ? 'true' : 'false');
        });
        const k = idx();
        if (k !== shown) {
          shown = k;
          cards.forEach((c, i) => { if (i === k) c.setAttribute('aria-current', 'true'); else c.removeAttribute('aria-current'); });
          if (cnt) cnt.textContent = String(k + 1).padStart(2, '0');
          if (bar) { bar.style.setProperty('--cx-wkw', (100 / n).toFixed(2) + '%'); bar.style.setProperty('--cx-wkx', (k * 100) + '%'); }
        }
      };
      let lt = 0;
      const run = (now) => {
        raf = 0; if (this.dead) return;
        const dt = lt ? Math.min(100, now - lt) : 16.7; lt = now;  /* 端末の描画速度によらず同じ速さで止まる */
        pos = RM ? tgt : pos + (tgt - pos) * (1 - Math.pow(drag ? 0.5 : 0.86, dt / 16.7));
        if (Math.abs(tgt - pos) < 0.001) pos = tgt;
        lay();
        if (pos !== tgt || drag) raf = requestAnimationFrame(run); else lt = 0;
      };
      const kick = () => { if (!raf) raf = requestAnimationFrame(run); };
      const go = (i) => { tgt = LOOP ? Math.round(i) : clamp(Math.round(i), 0, n - 1); kick(); };
      const pause = () => { hold = performance.now() + RESUME; last = performance.now(); };
      const onP = () => { pause(); go(tgt - 1); }, onN = () => { pause(); go(tgt + 1); };
      if (prev) prev.addEventListener('click', onP); if (next) next.addEventListener('click', onN);
      const key = (e) => { if (e.key === 'ArrowLeft') { e.preventDefault(); onP(); } else if (e.key === 'ArrowRight') { e.preventDefault(); onN(); } };
      wk.addEventListener('keydown', key);
      /* 指・マウスの横ドラッグ。縦の動きはページのスクロールに任せる（touch-action:pan-y） */
      const pd = (e) => { if (e.pointerType === 'mouse' && e.button !== 0) return; drag = { id: e.pointerId, x: e.clientX, y: e.clientY, t0: tgt, on: false, lx: e.clientX, lt: performance.now(), v: 0 }; moved = 0; };
      const pm = (e) => {
        if (!drag || e.pointerId !== drag.id) return;
        const dx = e.clientX - drag.x, dy = e.clientY - drag.y;
        if (!drag.on) { if (Math.abs(dx) > 8 && Math.abs(dx) > Math.abs(dy)) { drag.on = true; wk.classList.add('drag'); try { wk.setPointerCapture(e.pointerId); } catch (_) {} } else { if (Math.abs(dy) > 10) drag = null; return; } }
        moved = Math.max(moved, Math.abs(dx)); pause();
        const now = performance.now(); drag.v = (e.clientX - drag.lx) / Math.max(1, now - drag.lt); drag.lx = e.clientX; drag.lt = now;
        tgt = drag.t0 - dx / STEP(); if (!LOOP) tgt = clamp(tgt, -0.3, n - 0.7); kick();
        if (e.cancelable) e.preventDefault();
      };
      const pu = (e) => {
        if (!drag || (e && e.pointerId !== drag.id)) return; const d = drag; drag = null; wk.classList.remove('drag'); if (!d.on) return; pause();
        /* 少し動かすか素早く払えば1枚。指（スマホ）は1回で1枚まで、マウスは大きく引いた分だけ */
        const mv = tgt - d.t0, fl = -d.v, base = Math.round(d.t0);
        if (Math.abs(mv) < 0.12 && Math.abs(fl) < 0.3) { go(base); return; }
        const sg = Math.abs(mv) >= 0.12 ? Math.sign(mv) : Math.sign(fl);
        const k = (e && e.pointerType !== 'mouse') || Math.abs(mv) < 1.5 ? 1 : Math.round(Math.abs(mv));
        go(base + sg * k);
      };
      wk.addEventListener('pointerdown', pd); wk.addEventListener('pointermove', pm, { passive: false }); wk.addEventListener('pointerup', pu); wk.addEventListener('pointercancel', pu);
      /* 横の写真を押すとその写真へ */
      const clk = (e) => { if (moved > 6) { e.preventDefault(); return; } const c = e.target.closest('.cx-wk-card'); if (!c) return; const i = cards.indexOf(c); if (i === idx()) return; let d = i - idx(); if (LOOP) { d = ((d % n) + n) % n; if (d > n / 2) d -= n; } pause(); go(Math.round(tgt) + d); };
      wk.addEventListener('click', clk);
      /* トラックパッドの横スクロール（縦のスクロールはそのままページへ） */
      const wh = (e) => {
        const dx = e.deltaX || (e.shiftKey ? e.deltaY : 0); if (!dx || Math.abs(dx) < Math.abs(e.deltaY) * (e.shiftKey ? 0 : 1)) return;
        e.preventDefault(); pause(); wheel += dx;
        const st = STEP() * 0.6; if (Math.abs(wheel) >= st) { go(Math.round(tgt) + (wheel > 0 ? 1 : -1)); wheel = 0; }
        clearTimeout(wt); wt = setTimeout(() => { wheel = 0; }, 180);
      };
      wk.addEventListener('wheel', wh, { passive: false });
      /* 自動送り：画面に見えている時だけ、1.8秒ごとに1枚ずつ次へ */
      const vis = () => { const r = wk.getBoundingClientRect(), vh = window.innerHeight || document.documentElement.clientHeight; return r.height > 0 && r.bottom > 0 && r.top < vh && !wk.closest('[hidden]'); };
      const iv = setInterval(() => {
        const now = performance.now();
        if (drag || document.hidden || now < hold || !vis()) { last = now; return; }  /* 止めている間・見えていない間は数え直す（再開したら1.8秒後に次へ） */
        if (now - last >= AUTO) { last = now; go(Math.round(tgt) + 1); }
      }, 50);
      const rs = () => { shown = -1; lay(); };
      window.addEventListener('resize', rs);
      pos = tgt = 0; lay();
      this.cf = { get idx() { return idx(); }, get pos() { return pos; }, get hold() { return hold; } };
      this.cl.push(() => {
        clearInterval(iv); clearTimeout(wt); cancelAnimationFrame(raf); window.removeEventListener('resize', rs);
        if (prev) prev.removeEventListener('click', onP); if (next) next.removeEventListener('click', onN);
        wk.removeEventListener('keydown', key); wk.removeEventListener('pointerdown', pd); wk.removeEventListener('pointermove', pm); wk.removeEventListener('pointerup', pu); wk.removeEventListener('pointercancel', pu);
        wk.removeEventListener('click', clk); wk.removeEventListener('wheel', wh);
        wk.classList.remove('cf', 'drag'); cards.forEach((c) => { c.style.transform = c.style.webkitTransform = c.style.zIndex = c.style.opacity = c.style.visibility = ''; c.style.removeProperty('--cf-sh'); c.removeAttribute('aria-hidden'); c.removeAttribute('aria-current'); });
      });
    }
    destroy() {
      if (this.dead) return; this.dead = true; this.cl.forEach((f) => { try { f(); } catch (_) {} }); this.cl = [];
      this.site.classList.remove('cx-mo', 'cx-in', 'cx-col', 'cx-md', 'cx-nv', 'cx-sm'); delete this.site.dataset.cxOp;
      (this.items || []).forEach((el) => { el.classList.remove('is-in'); el.__in = false; });
      if (this.st) this.st.el.classList.remove('is-in');
      (this.counts || []).forEach((c) => { c.el.textContent = c.txt; });
    }
  }
  function visibleSite() {
    const s = document.querySelector('.smp-gen-site.cx3');
    if (!s || s.closest('[hidden]') || !s.getClientRects().length) return null;
    return s;
  }
  function sync() {
    const s = visibleSite();
    const gen = s ? s.querySelector('.cx-hero') : null;
    if (ctl && (ctl.site !== s || ctl.gen !== gen)) { ctl.destroy(); ctl = null; }
    if (s && !ctl) { ctl = new CX(s); ctl.gen = gen; }
  }
  const mo = new MutationObserver(() => { clearTimeout(sync.t); sync.t = setTimeout(sync, 60); });
  const start = () => { mo.observe(document.body, { childList: true, subtree: true, attributes: true, attributeFilter: ['hidden'] }); sync(); };
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start); else start();
})();

