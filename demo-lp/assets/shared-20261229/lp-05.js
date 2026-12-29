

/* 和モダン10万円（tennomeshiの作り）専用：オープニング、留まったままの場面切り替え、SKIP、店内スライダー、菱形メニュー。
   和モダン10万（.gnb-warm.glv3）でだけ動く。reduced-motion では場面を縦に並べたまま動かさない。 */
(() => {
  'use strict';
  const rm = window.matchMedia('(prefers-reduced-motion: reduce)');
  const clamp = (v, a, b) => (v < a ? a : v > b ? b : v);
  let ctl = null;
  class TN {
    constructor(r) { this.r = r; this.cl = []; this.dead = false; this.init(); }
    on(el, ev, fn) { el.addEventListener(ev, fn); this.cl.push(() => el.removeEventListener(ev, fn)); }
    init() {
      const r = this.r;
      /* 前回の表示や保存されたページに残った状態を消してから始める */
      r.querySelectorAll('.tn-open, .tn-cover').forEach((e) => e.remove());
      r.querySelectorAll('.tn-scene').forEach((sc) => { sc.style.removeProperty('opacity'); sc.classList.remove('on'); });
      const fx = r.querySelector('.tn-fixed');
      if (fx) this.on(fx.querySelector('.tn-menu'), 'click', () => fx.classList.toggle('open'));
      if (rm.matches) return;
      r.classList.add('tn-on'); this.cl.push(() => r.classList.remove('tn-on'));
      this.opening();
      this.intro = r.querySelector('.tn-intro');
      this.scenes = this.intro ? Array.from(this.intro.querySelectorAll('.tn-scene')) : [];
      const skip = r.querySelector('.tn-skip');
      if (skip && this.intro) this.on(skip, 'click', (e) => {
        e.preventDefault();
        /* 雲が画面を覆う場面を経てから、自動で本文へ進む */
        const sc = (y) => { let c = this.intro.parentElement; while (c && c !== document.body && !/(auto|scroll)/.test(getComputedStyle(c).overflowY)) c = c.parentElement; (c && c !== document.body ? c : window).scrollTo({ top: y, behavior: 'auto' }); };
        const rc = this.intro.getBoundingClientRect(); const vh = window.innerHeight; const total = rc.height - vh; const n = this.scenes.length;
        const cur = (() => { let c = this.intro.parentElement; while (c && c !== document.body && !/(auto|scroll)/.test(getComputedStyle(c).overflowY)) c = c.parentElement; return c && c !== document.body ? c.scrollTop : window.scrollY; })();
        const base = cur + rc.top;
        sc(base + total * ((n - 1) / n) + total / n * 0.7);
        const t = setTimeout(() => { const nx = this.intro.nextElementSibling; if (nx) nx.scrollIntoView({ behavior: 'smooth' }); }, 1300);
        this.cl.push(() => clearTimeout(t));
      });
      const io = new IntersectionObserver((es) => es.forEach((en) => { if (en.isIntersecting) { en.target.classList.add('tq-v'); if (en.target.classList.contains('gs-photo')) en.target.classList.add('tn-in'); io.unobserve(en.target); } }), { rootMargin: '0px 0px -10% 0px' });
      r.querySelectorAll('.wq-sec .wa-head, .wq-sec .wa-card, .wq-sec .wa-photos > .gs-photo, .wq-sec .wa-about .gs-photo, .wq-sec .wa-menu-ph .gs-photo, .wq-sec .wa-menu li, .wq-sec .wa-steps li, .wq-sec .wa-qa > div, .wq-sec .wa-about-tx, .wq-sec .wa-quote, .wq-slider, .tn-collage > .gs-photo, .tq-slider, .tq-art, .tq-vh, .tq-body, .tq-points li, .tq-shina li, .tq-steps li, .tq-qa > div, .tq-map, .tq-info, .tq-lead').forEach((p) => io.observe(p));
      this.cl.push(() => { io.disconnect(); r.querySelectorAll('.tq-v').forEach((p) => p.classList.remove('tq-v', 'tn-in')); });
      this.slider();
      /* 場面のつなぎ：雲が覆って次の場面が現れる（スクロール連動のクロスフェード） */
      const stage = this.intro ? this.intro.querySelector('.tn-stage') : null;
      if (stage) {
        const cv = document.createElement('div'); cv.className = 'tn-cover'; cv.setAttribute('aria-hidden', 'true');
        const cl = r.querySelector('.tn-svg-cloud'); const html = cl ? cl.outerHTML : '';
        cv.innerHTML = '<div class="a">' + html + '</div><div class="b">' + html + '</div><div class="c">' + html + '</div>';
        stage.appendChild(cv); this.cover = cv; this.cl.push(() => cv.remove());
      }
      /* 線画は描かれるように：線の長さを1として扱う */
      r.querySelectorAll('.tn-copy-art path, .tn-gaku path, .tq-ink path').forEach((pa) => { pa.setAttribute('pathLength', '1'); });
      this.px = Array.from(r.querySelectorAll('.tn-collage > .gs-photo, .tn-menu-ph .gs-photo, .wq-sec .wa-photos > .gs-photo, .wq-sec .wa-about .gs-photo, .wq-sec .wa-menu-ph .gs-photo, .wq-body .wa-hero-vis .gs-photo')); this.wms = Array.from(r.querySelectorAll('.tq-wm, .tq-biglogo, .wq-wm'));
      this.seps = Array.from(r.querySelectorAll('.tn-cloudsep'));
      this.cl.push(() => { this.px.forEach((f) => { f.style.removeProperty('--py'); f.style.removeProperty('--pz'); }); this.seps.forEach((c) => c.style.removeProperty('--cx')); });
      /* 進行が止まらないように：毎フレームに加えてスクロールのたびにも計算し、1回の失敗で止めない */
      const safeTick = () => { try { this.tick(); } catch (err) { if (!this.warned) { this.warned = true; try { console.warn('[tn] tick', err); } catch (_) {} } } };
      let sc = this.intro ? this.intro.parentElement : null; while (sc && sc !== document.body && !/(auto|scroll)/.test(getComputedStyle(sc).overflowY)) sc = sc.parentElement;
      this.scEl = sc && sc !== document.body ? sc : null;
      const onSc = () => { this.fast = 3; safeTick(); };
      this.on(window, 'scroll', onSc); if (this.scEl) this.on(this.scEl, 'scroll', onSc); this.on(window, 'resize', onSc);
      const loop = () => { if (this.dead) return; safeTick(); this.raf = requestAnimationFrame(loop); };
      this.raf = requestAnimationFrame(loop);
    }
    opening() {
      const el = document.createElement('div'); el.className = 'tn-open'; el.setAttribute('aria-hidden', 'true');
      const logo = (this.r.querySelector('.tn-l-logo') || {}).textContent || '';
      el.innerHTML = '<p class="tn-open-logo"><b></b><i class="tn-seal"></i></p><svg viewBox="0 0 120 200"><path d="M30 195C8 160 52 140 30 100S52 40 30 6"/><path d="M62 195C40 160 84 140 62 100S84 40 62 6"/><path d="M94 195C72 160 116 140 94 100S116 40 94 6"/></svg>';
      el.querySelector('b').textContent = logo;
      this.r.insertBefore(el, this.r.firstChild);
      const t1 = setTimeout(() => el.classList.add('s1'), 200), t2 = setTimeout(() => el.classList.add('s2'), 3000), t3 = setTimeout(() => el.remove(), 4300);
      this.cl.push(() => { clearTimeout(t1); clearTimeout(t2); clearTimeout(t3); el.remove(); });
    }
    slider() {
      const sl = this.r.querySelector('.tn-slider'); if (!sl) return;
      const ph = Array.from(sl.querySelectorAll('.tn-slides > .gs-photo')), dots = Array.from(sl.querySelectorAll('.tn-dot')), bar = sl.querySelector('.tn-bar');
      if (ph.length < 2) return;
      let i = 0, t0 = performance.now(); const dur = 5200;
      const go = (n) => { i = (n + ph.length) % ph.length; ph.forEach((p, k) => p.classList.toggle('on', k === i)); dots.forEach((d, k) => d.classList.toggle('on', k === i)); t0 = performance.now(); };
      dots.forEach((d, k) => this.on(d, 'click', () => go(k)));
      go(0);
      this.sl = { go, bar, get i() { return i; }, get t0() { return t0; }, dur };
      this.cl.push(() => ph.forEach((p) => p.classList.remove('on')));
    }
    tick() {
      if (this.intro && this.scenes.length) {
        const rc = this.intro.getBoundingClientRect();
        let vh = window.innerHeight || 0;
        if (this.scEl) { const sr = this.scEl.getBoundingClientRect(); if (sr.height > 100 && sr.height < vh) vh = sr.height; }
        if (!(vh > 100)) vh = 800;
        const top0 = this.scEl ? rc.top - this.scEl.getBoundingClientRect().top : rc.top;
        const range = Math.max(1, rc.height - vh);
        /* sticky が効かない表示（ページ側のoverflow指定など）でも場面が画面に留まるよう、外れていたら JS で留める */
        const stg = this.stage || (this.stage = this.intro.querySelector('.tn-stage'));
        if (stg) {
          const want = clamp(-top0, 0, range);
          if (!this.pin) { const off = stg.getBoundingClientRect().top - (this.scEl ? this.scEl.getBoundingClientRect().top : 0); if (want > 20 && want < range - 20 && Math.abs(off) > 4) { this.pin = true; stg.classList.add('tn-pin'); this.cl.push(() => { stg.classList.remove('tn-pin'); stg.style.removeProperty('transform'); }); } }
          if (this.pin) stg.style.transform = 'translate3d(0,' + want.toFixed(1) + 'px,0)';
        }
        let p = -top0 / range; if (!isFinite(p)) p = 0; p = clamp(p, 0, 1);
        const n = this.scenes.length; /* hero, steam, maki, copy×4, end */
        /* なめらかに追従（スクラブ再生のような遅れ） */
        /* なめらかに追従。ただし差が大きい時やスクロール直後は速く追いつき、遅れで空白にならないように */
        if (this.sp == null || !isFinite(this.sp)) this.sp = p;
        const gap = Math.abs(p - this.sp); const kk = (this.fast > 0 || gap > 0.06) ? 0.35 : 0.1; if (this.fast > 0) this.fast--;
        this.sp = this.sp + (p - this.sp) * kk; if (Math.abs(p - this.sp) < 0.0005) this.sp = p;
        const q = this.sp;
        const seg = 1 / n; const idx = Math.min(n - 1, Math.floor(q / seg));
        const local = (q - idx * seg) / seg;
        const sm = (x) => x * x * (3 - 2 * x);
        this.scenes.forEach((s, k) => {
          /* 境目の前後14%で前後の場面をクロスフェード */
          const c = (q / seg) - k; let o;
          if (c < -0.22) o = 0; else if (c < 0.12) o = sm((c + 0.22) / 0.34); else if (c < 0.88) o = 1; else if (c < 1.22) o = 1 - sm((c - 0.88) / 0.34); else o = 0;
          if (k === 0 && c < 0) o = 1; if (k === n - 1 && c > 0.88) o = 1;
          s.style.opacity = o.toFixed(3); s.classList.toggle('on', o > 0.5);
          s.style.setProperty('--d', clamp((c + 0.15) / 0.55, 0, 1).toFixed(3));
          s.style.setProperty('--f', clamp((c + 0.22) / 0.3, 0, 1).toFixed(3));
        });
        /* どの位置でも必ず1つの場面がはっきり見えるように */
        let mx = 0, mi = 0; this.scenes.forEach((s2, k3) => { const o2 = +s2.style.opacity || 0; if (o2 > mx) { mx = o2; mi = k3; } });
        if (mx < 0.85) { const k2 = Math.min(n - 1, Math.max(0, Math.round(q / seg - 0.5))); const t2 = this.scenes[mx > 0.3 ? mi : k2]; t2.style.opacity = '1'; t2.classList.add('on'); }
        if (this.cover) { const b = (q / seg) % 1; const near = Math.min(b, 1 - b); const cov = (q / seg > 0.5) && (idx < n - 1 || b < 0.5) ? clamp(1 - near / 0.16, 0, 1) * 0.85 : 0; this.cover.style.setProperty('--cv', sm(cov).toFixed(3)); this.cover.style.setProperty('--cx', q.toFixed(4)); }
        const st = this.intro.style;
        st.setProperty('--lp', idx === 0 ? clamp((local - .35) / .6, 0, 1).toFixed(3) : '1');
        st.setProperty('--sp', idx === 1 ? local.toFixed(3) : (idx > 1 ? '1' : '0'));
        st.setProperty('--ep', idx === n - 1 ? clamp(local * 1.6, 0, 1).toFixed(3) : '0');
      }
      if (this.px) {
        const vh = window.innerHeight;
        this.px.forEach((f) => { const r2 = f.getBoundingClientRect(); if (r2.bottom < -200 || r2.top > vh + 200) return; const t = clamp((r2.top + r2.height / 2 - vh / 2) / vh, -1, 1); f.style.setProperty('--py', (t * 6).toFixed(2) + '%'); f.style.setProperty('--pz', (1.12 - Math.abs(t) * 0.05).toFixed(3)); });
        this.wms.forEach((w) => { const r2 = w.parentElement.getBoundingClientRect(); if (r2.bottom < -200 || r2.top > vh + 200) return; w.style.setProperty('--wy', (((r2.top + r2.height / 2) - vh / 2) / vh * -60).toFixed(1) + 'px'); });
        this.seps.forEach((c) => { const r2 = c.getBoundingClientRect(); if (r2.bottom < -200 || r2.top > vh + 200) return; c.style.setProperty('--cx', ((r2.top / vh) - 0.5).toFixed(3)); });
      }
      if (this.sl) {
        const e = (performance.now() - this.sl.t0) / this.sl.dur;
        if (this.sl.bar) this.sl.bar.style.setProperty('--tb', clamp(e, 0, 1).toFixed(3));
        if (e >= 1) this.sl.go(this.sl.i + 1);
      }
    }
    destroy() {
      if (this.dead) return; this.dead = true; cancelAnimationFrame(this.raf); this.cl.slice().reverse().forEach((f) => { try { f(); } catch (_) {} });
      /* 止める時は場面の透明度・進み具合を残さない（残すと場面が見えないまま固まる） */
      (this.scenes || []).forEach((sc) => { sc.style.removeProperty('opacity'); sc.style.removeProperty('--d'); sc.style.removeProperty('--f'); sc.classList.remove('on'); });
      if (this.intro) ['--lp', '--sp', '--ep'].forEach((v) => this.intro.style.removeProperty(v));
    }
  }
  function sync() {
    /* モーダルの開閉ではなく、サンプル自体が表示されているかで判断（モーダル内でも、ページ単体の表示でも動く） */
    let site = document.querySelector('.smp-gen-site.gnb-warm.glv3');
    if (site && (site.closest('[hidden]') || !site.getClientRects().length)) site = null;
    if (!site || !site.querySelector('.tn-intro')) { if (ctl) { ctl.destroy(); ctl = null; } return; }
    if (ctl && ctl.r === site && !ctl.dead) return;
    if (ctl) ctl.destroy(); ctl = new TN(site);
  }
  const mo = new MutationObserver(sync);
  const start = () => { mo.observe(document.body, { childList: true, subtree: true, attributes: true, attributeFilter: ['hidden'] }); window.addEventListener('resize', sync); setInterval(sync, 1000); sync(); };
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start); else start();
})();

