

/* MISERU+ 10万円(.glv3) 専用 映像演出 m5（m3・m4の上に重ねる）
   ヒーローのケンバーンズ／数秒ごとにふわりと切り替わるスライド／大きな写真の緩やかなドリフト
   写真枠は増やさず、既存の写真を重ねて見せるだけ。生成ごとに初期化・閉じたら破棄・reduced-motionでは動かさない */
(() => {
  'use strict';
  const rm = window.matchMedia('(prefers-reduced-motion: reduce)');
  let ctl = null;
  class M5 {
    constructor(root) { this.root = root; this.dead = false; this.cl = []; this.timer = 0; this.init(); }
    init() {
      if (rm.matches) return;
      const r = this.root;
      r.classList.add('m5-active');
      this.cl.push(() => r.classList.remove('m5-active'));
      this.slides();
      this.drift();
      const onRm = (e) => { if (e.matches) this.destroy(); };
      rm.addEventListener('change', onRm); this.cl.push(() => rm.removeEventListener('change', onRm));
    }
    slides() {
      const r = this.root;
      const frame = r.querySelector('.gw-hero > .gw-ph, .gs-hero .gs-photo, .gc-hero > .gc-ph.hero, .st-hero-ph, .lp-hero3-ph');
      if (!frame) return;
      const own = frame.querySelector('img');
      const srcs = [];
      if (own && (own.currentSrc || own.src)) srcs.push(own.currentSrc || own.src);
      r.querySelectorAll('img').forEach((im) => {
        if (im === own || !im.closest('.gw-ph, .gs-photo, .gc-ph, .st-row-ph, .lp-plate')) return;
        const s = im.currentSrc || im.src; if (s && !srcs.includes(s)) srcs.push(s);
      });
      const max = window.innerWidth <= 760 ? 3 : 4;
      const list = srcs.slice(0, r.classList.contains('gworld') ? 1 : max); /* 世界観：見せ場で同じ写真を繰り返さない */
      const box = document.createElement('div');
      box.className = 'm5-slides'; box.setAttribute('aria-hidden', 'true');
      if (list.length) {
        box.innerHTML = list.map((s, i) => `<i class="m5-s k${i % 4}${i === 0 ? ' on' : ''}" style="background-image:url('${s.replace(/'/g, "%27")}')"></i>`).join('');
      } else {
        box.innerHTML = '<i class="m5-s k0 on m5-ph"></i>'; /* 写真なし：プレースホルダーのままケンバーンズのみ */
      }
      frame.appendChild(box);
      frame.classList.add('m5-hero');
      this.cl.push(() => { box.remove(); frame.classList.remove('m5-hero'); });
      const items = Array.from(box.children);
      if (items.length < 2) return;
      let idx = 0, visible = true;
      const io = new IntersectionObserver((es) => { visible = es[0].isIntersecting; }, { threshold: 0.05 });
      io.observe(frame); this.cl.push(() => io.disconnect());
      const step = () => {
        if (this.dead) return;
        if (visible && !document.hidden) {
          const prev = items[idx]; idx = (idx + 1) % items.length;
          const next = items[idx];
          next.classList.remove('on'); void next.offsetWidth; next.classList.add('on');
          setTimeout(() => { if (!this.dead && prev !== items[idx]) prev.classList.remove('on'); }, 1800);
        }
        this.timer = setTimeout(step, 5600);
      };
      this.timer = setTimeout(step, 5600);
      this.cl.push(() => clearTimeout(this.timer));
    }
    drift() {
      const sel = '.gw-menu .gw-ph img, .gw-mosaic > .gw-ph:first-child img, .gw-triosec .gw-ph:first-child img, .gs-over-ph img, .st-row-ph img, .gnb-warm .st-intro-ph img, .gnb-warm .st-band img, .gc-strip .gc-ph:first-child img, .gcorp .gc-cases .gc-case:first-child .gc-ph img, .gcorp .m4-stage .gc-ph img, .lp-inter .gs-photo img, .lp-photos3 .lp-plate:first-child img' + (this.root.classList.contains('gnb-pop') ? ', .st-intro-ph img, .st-prods > .st-prod:first-child .gs-photo img' : ''); /* ポップ・EC：強みの写真は写真が留まる章へ移るため、導入の横長写真と看板商品の写真を動かす */
      this.root.querySelectorAll(sel).forEach((im, i) => {
        im.classList.add('m5-drift', 'd' + (i % 3));
        this.cl.push(() => im.classList.remove('m5-drift', 'd0', 'd1', 'd2'));
      });
    }
    destroy() {
      if (this.dead) return; this.dead = true;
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
    ctl = new M5(site);
  }
  const mo = new MutationObserver(sync);
  const start = () => { mo.observe(document.body, { childList: true, subtree: true, attributes: true, attributeFilter: ['hidden'] }); sync(); };
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start); else start();
})();

