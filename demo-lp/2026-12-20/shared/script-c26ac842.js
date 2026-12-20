

/* MISERU+ 10万円(.glv3) 専用 演出拡張 m4（m3の上に重ねる）
   オープニング／写真が留まって切り替わる章／マスクで拭う写真の出現／多層パララックス／英字の横流れ／慣性スクロール
   生成ごとに初期化・モーダルを閉じたら破棄。prefers-reduced-motion では動かさない。 */
(() => {
  'use strict';
  const rm = window.matchMedia('(prefers-reduced-motion: reduce)');
  const clamp = (v, a, b) => (v < a ? a : v > b ? b : v);
  const lerp = (a, b, t) => a + (b - a) * t;
  let ctl = null;
  class M4 {
    constructor(root) {
      this.root = root; this.dead = false; this.raf = 0; this.cl = [];
      this.mob = window.innerWidth <= 760;
      this.clips = []; this.layers = []; this.flows = []; this.stage = null;
      this.init();
    }
    on(t, ev, fn, o) { t.addEventListener(ev, fn, o); this.cl.push(() => t.removeEventListener(ev, fn, o)); }
    init() {
      if (rm.matches) return;
      const r = this.root;
      r.classList.add('m4-active');
      this.cl.push(() => r.classList.remove('m4-active', 'm4-open', 'm4-opened'));
      this.opening();
      this.buildStage();
      this.setupClips();
      this.setupLayers();
      this.setupFlows();
      /* 和モダン10万：ホイールを横取りしてJSで動かす慣性スクロールは、メインスレッドが混むと止まり際に細かく揺れるため使わない（ブラウザ本来の滑らかなスクロールにする） */
      if (!this.mob && window.matchMedia('(pointer:fine)').matches && !this.root.classList.contains('gnb-warm')) this.smoothScroll();
      this.on(window, 'resize', () => { this.mob = window.innerWidth <= 760; }, { passive: true });
      this.on(rm, 'change', (e) => { if (e.matches) this.destroy(); });
      const loop = () => { if (this.dead) return; this.tick(); this.raf = requestAnimationFrame(loop); };
      this.tick(true);
      this.raf = requestAnimationFrame(loop);
    }
    /* オープニング：ヒーロー写真が拡大状態から収まり、キャッチが1行ずつせり上がる */
    opening() {
      const r = this.root;
      const hero = r.querySelector('.gs-hero, .gc-hero, .gw-hero, .st-hero, .lp-hero3');
      if (!hero) return;
      hero.classList.add('m4-hero');
      const lines = [];
      hero.querySelectorAll('.gw-kick, .gw-h1, .gs-hero-catch, .gc-hero-in > *, .st-hero-catch, .lp-kicker, .lp-catch3, .lp-name3, .lp-hero3 .gs-btn, .gw-shopname, .gw-btns, .gw-meta' + (r.classList.contains('gnb-pop') ? ', .st-hero-tag, .st-hero-en, .st-hero-name, .st-btns' : '')).forEach((el) => {
        el.classList.add('m4-rise'); lines.push(el);
      });
      lines.forEach((el, i) => el.style.setProperty('--m4d', (0.35 + i * 0.12).toFixed(2) + 's'));
      r.classList.add('m4-open');
      const t = setTimeout(() => { r.classList.add('m4-opened'); }, 2600);
      this.cl.push(() => {
        clearTimeout(t); hero.classList.remove('m4-hero');
        lines.forEach((el) => { el.classList.remove('m4-rise'); el.style.removeProperty('--m4d'); });
      });
    }
    /* 写真が画面に留まり、文章側のスクロールに合わせて写真が切り替わる章 */
    buildStage() {
      const r = this.root;
      if (r.classList.contains('gcorp')) return; /* コーポレート：参考サイト（greenandhome）に合わせ、写真を画面に留める章は使わない */
      if (r.classList.contains('gnb-pop')) return; /* ポップ・EC（10万円）はm6の左右2分割の章に置き換え */
      const isLp = false; /* LP(10万)の写真が留まる章は m6 の左右2分割の章に置き換え */
      if (r.classList.contains('gworld')) return; /* 世界観はm6の左右2分割の章に置き換え */
      if (!r.classList.contains('gworld') && !r.classList.contains('gnb-warm') && !isLp) return; /* 写真が留まる章は、世界観と和モダン（10万の強みの章）。他の型は各型の構成確認後に対象を広げる */
      const textSec = isLp ? r.querySelector('.lp-flow3') : r.querySelector('.gw-whysec, .gs-sec, .gc-sec, .st-sec, .lp-sec');
      const textItems = textSec ? Array.from(textSec.querySelectorAll(isLp ? '.gs-step' : '.gw-why, .gs-card, .gc-why, .gc-biz, .st-row, .lp-plate')) : [];
      const group = isLp ? r.querySelector('.lp-gallery3 .lp-plates') : r.querySelector('.gw-trio, .gs-plates, .gc-strip, .lp-plates');
      if (!textSec || !group || textItems.length < 2) return;
      const photos = Array.from(group.children).filter((c) => /(gw-ph|gs-photo|gc-ph|lp-plate)/.test(c.className));
      if (photos.length < 2) return;
      const body = textItems[0].parentElement;
      const holder = group.closest('section') || group;
      const stage = document.createElement('div'); stage.className = 'm4-stage';
      const pin = document.createElement('div'); pin.className = 'm4-stage-pin';
      const dots = document.createElement('div'); dots.className = 'm4-stage-dots';
      dots.innerHTML = photos.map(() => '<i></i>').join('');
      stage.appendChild(pin);
      photos.forEach((p) => { p.classList.add('m4-sp'); pin.appendChild(p); });
      pin.appendChild(dots);
      const wrap = document.createElement('div'); wrap.className = 'm4-scrolly';
      body.parentElement.insertBefore(wrap, body);
      wrap.appendChild(stage); wrap.appendChild(body);
      body.classList.add('m4-scrolly-text');
      textItems.forEach((t) => t.classList.add('m4-step'));
      holder.classList.add('m4-hidden-src');
      this.stage = { wrap, pin, photos, dots: Array.from(dots.children), items: textItems, cur: photos.map(() => 0) };
      this.cl.push(() => {
        photos.forEach((p) => { p.classList.remove('m4-sp', 'on'); p.style.clipPath = ''; p.style.removeProperty('--m4z'); group.appendChild(p); });
        wrap.parentElement.insertBefore(body, wrap); wrap.remove();
        body.classList.remove('m4-scrolly-text');
        textItems.forEach((t) => t.classList.remove('m4-step', 'on'));
        holder.classList.remove('m4-hidden-src');
      });
    }
    /* コーポレート用：事業内容（.gc-biz）の文章に合わせて、各事業の写真が留まったまま切り替わる */
    buildStageCorp() {
      const r = this.root;
      const sec = r.querySelector('.gc-bizsec');
      const items = sec ? Array.from(sec.querySelectorAll('.gc-biz')) : [];
      const photos = items.map((b) => b.querySelector('.gc-biz-ic > .gc-ph')).filter(Boolean);
      if (items.length < 2 || photos.length !== items.length) return;
      const homes = photos.map((p) => ({ p, parent: p.parentElement, next: p.nextSibling }));
      const body = items[0].parentElement;
      const stage = document.createElement('div'); stage.className = 'm4-stage';
      const pin = document.createElement('div'); pin.className = 'm4-stage-pin';
      const dots = document.createElement('div'); dots.className = 'm4-stage-dots';
      dots.innerHTML = photos.map(() => '<i></i>').join('');
      stage.appendChild(pin);
      photos.forEach((p) => { p.classList.add('m4-sp'); pin.appendChild(p); });
      pin.appendChild(dots);
      const wrap = document.createElement('div'); wrap.className = 'm4-scrolly';
      body.parentElement.insertBefore(wrap, body);
      wrap.appendChild(stage); wrap.appendChild(body);
      body.classList.add('m4-scrolly-text');
      items.forEach((t) => t.classList.add('m4-step'));
      this.stage = { wrap, pin, photos, dots: Array.from(dots.children), items, cur: photos.map(() => 0) };
      this.cl.push(() => {
        homes.forEach(({ p, parent, next }) => { p.classList.remove('m4-sp', 'on'); p.style.clipPath = ''; p.style.removeProperty('--m4z'); parent.insertBefore(p, next && next.parentNode === parent ? next : null); });
        wrap.parentElement.insertBefore(body, wrap); wrap.remove();
        body.classList.remove('m4-scrolly-text');
        items.forEach((t) => t.classList.remove('m4-step', 'on'));
      });
    }
    /* 写真がマスクで拭われるように現れる */
    setupClips() {
      if (this.root.classList.contains('wk')) return; /* 和モダン10万：写真は自前の出し方（めくれ・幕）で出す。スクロール位置で途中まで拭われたまま止まらないように */
      this.root.querySelectorAll('.gw-ph, .gs-photo, .gc-ph, .st-row-ph, .lp-plate').forEach((el) => {
        if (el.closest('.gw-hero, .gs-hero, .gc-hero, .st-hero, .lp-hero3') || el.classList.contains('m4-sp') || el.classList.contains('off')) return;
        if (this.root.classList.contains('gnb-pop') && el.classList.contains('gs-photo') && el.closest('.st-row-ph')) return; /* ポップ：行の写真は外枠側だけで拭う */
        this.clips.push({ el, cur: 0 });
        this.cl.push(() => { el.style.clipPath = ''; });
      });
    }
    /* 多層パララックス（m3のtransformと衝突しないよう translate プロパティで別層を動かす） */
    setupLayers() {
      const add = (sel, pc, sp) => this.root.querySelectorAll(sel).forEach((el) => {
        if (el.closest('.m4-stage')) return;
        this.layers.push({ el, pc, sp, cur: 0 });
        this.cl.push(() => { el.style.translate = ''; });
      });
      add('.gw-sh-n, .gs-h-en, .gc-sh-n', -26, -8);
      add('.gw-sh-jp, .gs-h-jp, .gc-sh-jp, .lp-h-jp', 14, 4);
      add('.gw-art, .gw-seal, .gw-glow', 60, 20);
      add('.gw-why:nth-child(2), .gw-pr:nth-child(even)', -18, 0);
      add('.gw-band .gw-wrap, .gw-shopname', 22, 8);
    }
    /* 大きな英字が横に流れる */
    setupFlows() {
      this.root.querySelectorAll('.gw-sh-gw, .gs-h-gw, .gc-sh-gw, .gw-ft-big, .gw-ft-name, .lp-h-en').forEach((el, i) => {
        const dir = i % 2 ? 1 : -1;
        /* LPの章タイトルは画面端に寄せて組んでいるため、端の外へは流さず内側へだけ流す */
        const inward = el.classList.contains('lp-h-en') ? (getComputedStyle(el.closest('.lp-h') || el).textAlign === 'right' ? -1 : 1) : 0;
        this.flows.push({ el, dir, inward, cur: 0 });
        this.cl.push(() => { el.style.translate = ''; });
      });
    }
    /* 慣性の効いたなめらかなスクロール（PC・マウスのみ） */
    smoothScroll() {
      let se = null; let n = this.root.parentElement;
      while (n && n !== document.body && n !== document.documentElement) { const cs = getComputedStyle(n); if (/(auto|scroll)/.test(cs.overflowY)) { se = n; break; } n = n.parentElement; }
      if (!se) se = document.scrollingElement || document.documentElement;
      const sTarget = (se === document.scrollingElement || se === document.documentElement) ? window : se;
      this.ss = { y: se.scrollTop, t: se.scrollTop, on: false };
      const onWheel = (e) => {
        if (e.ctrlKey || e.defaultPrevented || !this.root.contains(e.target)) return;
        let n = e.target;
        while (n && n !== this.root) { const s = getComputedStyle(n); if (/(auto|scroll)/.test(s.overflowY) && n.scrollHeight > n.clientHeight + 2) return; n = n.parentElement; }
        e.preventDefault();
        if (!this.ss.on) { this.ss.y = se.scrollTop; this.ss.t = se.scrollTop; }
        const d = e.deltaMode === 1 ? e.deltaY * 32 : e.deltaY;
        this.ss.t = clamp(this.ss.t + d, 0, se.scrollHeight - se.clientHeight);
        this.ss.on = true;
      };
      this.on(window, 'wheel', onWheel, { passive: false });
      this.on(sTarget, 'scroll', () => { if (!this.ss.on) { this.ss.y = se.scrollTop; this.ss.t = se.scrollTop; } }, { passive: true });
      this.se = se;
    }
    tick(now) {
      const vh = window.innerHeight; const e = now ? 1 : 0.1;
      if (this.ss && this.ss.on) {
        this.ss.y = lerp(this.ss.y, this.ss.t, 0.09);
        if (Math.abs(this.ss.t - this.ss.y) < 0.5) { this.ss.y = this.ss.t; this.ss.on = false; }
        this.se.scrollTop = this.ss.y;
      }
      const s = this.stage;
      if (s) {
        let active = 0;
        s.items.forEach((it, i) => {
          const rc = it.getBoundingClientRect();
          if (rc.top + rc.height * 0.5 < vh * 0.62) active = i;
        });
        const idx = Math.min(active, s.photos.length - 1);
        s.photos.forEach((p, i) => {
          const tgt = i <= idx ? 1 : 0;
          s.cur[i] = lerp(s.cur[i], tgt, now ? 1 : 0.12);
          const c = s.cur[i];
          p.style.clipPath = i === 0 ? 'none' : `inset(${((1 - c) * 100).toFixed(2)}% 0 0 0)`;
          p.style.setProperty('--m4z', (1.12 - 0.12 * c).toFixed(4));
          p.classList.toggle('on', i === idx);
        });
        s.dots.forEach((d, i) => d.classList.toggle('on', i === idx));
        s.items.forEach((it, i) => it.classList.toggle('on', i === active));
      }
      for (const c of this.clips) {
        if (c.el.closest('.m6-split')) continue; /* 2分割の写真は m6 の角折りが切り抜きを管理する（ここで消すとめくりがちらつく） */
        const rc = c.el.getBoundingClientRect();
        if (rc.top > vh * 1.2 || rc.bottom < -vh * 0.2) continue;
        const p = clamp((vh * 0.95 - rc.top) / (vh * 0.5), 0, 1);
        c.cur = lerp(c.cur, 1 - Math.pow(1 - p, 3), e * 1.3);
        c.el.style.clipPath = c.cur > 0.998 ? 'none' : `inset(${((1 - c.cur) * 100).toFixed(2)}% 0 0 0)`;
      }
      for (const l of this.layers) {
        const rc = l.el.getBoundingClientRect();
        const rel = (rc.top + rc.height / 2) / vh;
        if (rel < -0.6 || rel > 1.6) continue;
        const v = clamp((0.5 - rel) * 2, -1, 1) * (this.mob ? l.sp : l.pc);
        l.cur = lerp(l.cur, v, e);
        l.el.style.translate = `0 ${l.cur.toFixed(2)}px`;
      }
      for (const f of this.flows) {
        const rc = f.el.getBoundingClientRect();
        if (rc.top > vh || rc.bottom < 0) continue;
        const p = clamp((vh - rc.top) / (vh + rc.height), 0, 1);
        const v = f.inward ? p * (this.mob ? 16 : 56) * f.inward : (p - 0.5) * (this.mob ? 40 : 120) * f.dir;
        f.cur = lerp(f.cur, v, e);
        f.el.style.translate = `${f.cur.toFixed(2)}px 0`;
      }
    }
    destroy() {
      if (this.dead) return; this.dead = true;
      cancelAnimationFrame(this.raf);
      this.cl.slice().reverse().forEach((fn) => { try { fn(); } catch (_) {} });
      this.cl = [];
    }
  }
  function sync() {
    const ov = document.querySelector('.smp-gen-overlay');
    const closed = ov && ov.hasAttribute('hidden') && !(window.__w6Solo && window.__w6Solo());
    const site = !closed ? document.querySelector('.smp-gen-site.glv3:not(.cx3)') : null;
    if (!site) { if (ctl) { ctl.destroy(); ctl = null; } return; }
    if (ctl && ctl.root === site && !ctl.dead) return;
    if (ctl) ctl.destroy();
    ctl = new M4(site);
  }
  const mo = new MutationObserver(sync);
  const start = () => { mo.observe(document.body, { childList: true, subtree: true, attributes: true, attributeFilter: ['hidden'] }); sync(); };
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start); else start();
})();

