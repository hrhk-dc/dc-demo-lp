

/* m8 世界観10万(.gworld.glv3)：固定ヘッダーと下部バーの状態、メニューボタン、章コピーの複数列、2分割の右写真と本文エリアのせり上がり
   生成ごとに初期化・閉じたら破棄・reduced-motionでは動きを付けない（見た目の状態切替のみ） */
(() => {
  'use strict';
  const rm = window.matchMedia('(prefers-reduced-motion: reduce)');
  const clamp = (v, a, b) => (v < a ? a : v > b ? b : v);
  let ctl = null;
  class M8 {
    constructor(root) { this.root = root; this.dead = false; this.cl = []; this.raf = 0; this.init(); }
    init() {
      const r = this.root;
      this.menuBtn(); this.cols();
      const loop = () => { if (this.dead) return; this.tick(); this.raf = requestAnimationFrame(loop); };
      this.raf = requestAnimationFrame(loop);
      this.cl.push(() => r.classList.remove('m8-past', 'm8-end', 'm8-ondark'));
    }
    menuBtn() {
      const h = this.root.querySelector('.gw-header'); if (!h) return;
      const b = document.createElement('button'); b.type = 'button'; b.className = 'm8-menu'; b.innerHTML = '<i></i>Menu';
      const nav = h.querySelector('.gw-nav');
      b.addEventListener('click', () => { const t = this.root.querySelector('.gw-footer .gw-ft-map, .gw-footer'); if (t) t.scrollIntoView({ behavior: rm.matches ? 'auto' : 'smooth' }); });
      h.appendChild(b); this.cl.push(() => b.remove());
      void nav;
    }
    cols() {
      this.root.querySelectorAll('.gw-sec:not(.gw-contact) .gw-sh-jp').forEach((el) => {
        if (el.dataset.m8) return;
        const txt = el.textContent.trim(); if (!txt) return;
        const orig = el.innerHTML; el.dataset.m8 = '1';
        let parts = txt.split(/[・、]/).filter(Boolean);
        if (parts.length < 2 && txt.length > 6) { const m = Math.ceil(txt.length / 2); parts = [txt.slice(0, m), txt.slice(m)]; }
        el.innerHTML = parts.slice(0, 3).map((t) => `<span class="m8-col">${t}</span>`).join('');
        el.setAttribute('aria-label', txt);
        this.cl.push(() => { el.innerHTML = orig; delete el.dataset.m8; el.removeAttribute('aria-label'); });
      });
    }
    splitRight() {
      const wrap = this.root.querySelector('.m6-split'); if (!wrap) return;
      const ph = wrap.querySelector('.m6-split-ph'); const pin = wrap.querySelector('.m6-split-pin');
      const frames = Array.from(ph.querySelectorAll(':scope > .gw-ph'));
      const srcs = frames.map((f) => { const im = f.querySelector('img'); return im ? (im.currentSrc || im.src) : ''; });
      const box = document.createElement('div'); box.className = 'm8-right'; box.setAttribute('aria-hidden', 'true');
      box.innerHTML = frames.map((f, i) => { const s = srcs[(i + 1) % srcs.length]; return `<i style="${s ? `background-image:url('${s.replace(/'/g, '%27')}')` : 'background:#d9d4cb'}"></i>`; }).join('');
      pin.insertBefore(box, ph.nextSibling);
      this.split = { wrap, frames, right: Array.from(box.children) };
      this.cl.push(() => box.remove());
    }
    tick() {
      const r = this.root; const vh = window.innerHeight;
      const hero = r.querySelector('.gw-hero');
      const past = hero ? hero.getBoundingClientRect().bottom < 2 : true;
      r.classList.toggle('m8-past', past);
      const ct = r.querySelector('.gw-contact');
      const end = ct ? ct.getBoundingClientRect().top < vh * 0.85 : false;
      r.classList.toggle('m8-end', end);
      const tnow = performance.now(); if (this._tchk && tnow - this._tchk < 160) return; this._tchk = tnow; /* 重い判定は0.16秒ごと（毎フレームの強制レイアウトを避ける） */
      let dark = false;
      const hd = r.querySelector('.gw-header');
      if (hd) {
        const hr = hd.getBoundingClientRect(); hd.style.visibility = 'hidden';
        const under = document.elementFromPoint(hr.left + 60, hr.top + hr.height / 2);
        hd.style.visibility = '';
        if (under && r.contains(under)) {
          const ph = under.closest('.gw-ph, .gw-hero, .m6-x-ph, .m6-split-ph, .gw-contact, .gw-footer');
          if (ph) { dark = true; if (ph.classList.contains('m6-x-ph')) { const xp = parseFloat(getComputedStyle(ph.closest('.m6-x')).getPropertyValue('--p') || 0); dark = xp > 0.25; } }
        }
      }
      r.classList.toggle('m8-ondark', dark);
      r.querySelectorAll('.m6-f:not(.m6-in)').forEach((e) => { const rc = e.getBoundingClientRect(); if (rc.top < vh * 0.96 && rc.bottom > 0) e.classList.add('m6-in'); });
      const s = this.split;
      if (s) {
        const rc = s.wrap.getBoundingClientRect();
        const rise = clamp((-rc.top) / (vh * 0.35), 0, 1);
        s.wrap.style.setProperty('--m8r', (1 - Math.pow(1 - rise, 3)).toFixed(4));
        const idx = s.frames.findIndex((f) => f.classList.contains('on'));
        s.right.forEach((e, i) => { e.classList.toggle('on', i === idx); e.classList.toggle('past', i < idx); });
      }
    }
    destroy() { if (this.dead) return; this.dead = true; cancelAnimationFrame(this.raf); this.cl.slice().reverse().forEach((fn) => { try { fn(); } catch (_) {} }); this.cl = []; }
  }
  function sync() {
    const ov = document.querySelector('.smp-gen-overlay');
    const closed = ov && ov.hasAttribute('hidden') && !(window.__w6Solo && window.__w6Solo());
    const site = !closed ? document.querySelector('.smp-gen-site.glv3.gworld') : null;
    if (!site) { if (ctl) { ctl.destroy(); ctl = null; } return; }
    if (ctl && ctl.root === site && !ctl.dead) return;
    if (ctl) ctl.destroy();
    ctl = new M8(site);
  }
  const mo = new MutationObserver(sync);
  const start = () => { mo.observe(document.body, { childList: true, subtree: true, attributes: true, attributeFilter: ['hidden'] }); sync(); };
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start); else start();
})();

