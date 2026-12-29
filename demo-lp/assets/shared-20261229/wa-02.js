
(() => {
  'use strict';
  const reduceMotionQuery = window.matchMedia('(prefers-reduced-motion: reduce)');
  let activeController = null;
  const clamp = (v, min, max) => (v < min ? min : v > max ? max : v);
  const lerp = (start, end, factor) => start + (end - start) * factor;
  class Glv3ScrollMotion {
    constructor(root) {
      this.root = root;
      this.rafId = null;
      this.destroyed = false;
      this.isMobile = window.innerWidth <= 760;
      this.scrollContainer = this.findScrollContainer(root);
      this.items = { parallax: [], zoom: [], headings: [], pins: [], hFlows: [] };
      this.cleanups = [];
      this.init();
    }
    findScrollContainer(el) {
      let cur = el.parentElement;
      while (cur && cur !== document.body && cur !== document.documentElement) {
        const style = window.getComputedStyle(cur);
        if (/(auto|scroll)/.test(style.overflowY)) return cur;
        cur = cur.parentElement;
      }
      return window;
    }
    getViewportHeight() {
      /* 和モダン10万：毎フレーム高さを読み直すと、そのたびにページ全体の配置計算が走って重い。大きさが変わった時だけ読み直す */
      if (this.root.classList.contains('gnb-warm')) {
        if (!this._vhC) { this._vhC = { v: 0, dirty: true }; const f = () => { this._vhC.dirty = true; }; window.addEventListener('resize', f, { passive: true }); this.cleanups.push(() => window.removeEventListener('resize', f)); }
        if (this._vhC.dirty) { this._vhC.v = this.scrollContainer === window ? window.innerHeight : this.scrollContainer.clientHeight; this._vhC.dirty = false; }
        return this._vhC.v;
      }
      return this.scrollContainer === window ? window.innerHeight : this.scrollContainer.clientHeight;
    }
    getContainerTop() {
      return this.scrollContainer === window ? 0 : this.scrollContainer.getBoundingClientRect().top;
    }
    init() {
      if (reduceMotionQuery.matches) return;
      this.root.classList.add('m3-active');
      this.setupLineReveal();
      this.setupZoomTargets();
      this.setupParallaxTargets();
      this.setupStickyPins();
      this.setupHorizontalFlows();
      const onResize = () => { this.isMobile = window.innerWidth <= 760; };
      window.addEventListener('resize', onResize, { passive: true });
      this.cleanups.push(() => window.removeEventListener('resize', onResize));
      const onReduceChange = (e) => { if (e.matches) this.destroy(); };
      reduceMotionQuery.addEventListener('change', onReduceChange);
      this.cleanups.push(() => reduceMotionQuery.removeEventListener('change', onReduceChange));
      this.tick(true);
      const loop = () => {
        if (this.destroyed) return;
        this.tick(false);
        this.rafId = requestAnimationFrame(loop);
      };
      this.rafId = requestAnimationFrame(loop);
    }
    setupLineReveal() {
      const selector = [
        '.gs-hero-catch', '.gc-h1', '.gw-h1', '.st-hero-catch', '.lp-catch3',
        '.gs-h-jp', '.gs-h-en', '.gc-sh-jp', '.gc-sh-n', '.gw-sh-jp', '.gw-sh-n',
        '.lp-h-jp', '.lp-h-en', '.st-jp', '.st-en', '.st-intro-h'
      ].join(',');
      const targets = this.root.querySelectorAll(selector);
      targets.forEach((el) => {
        if (el.dataset.m3Split) return;
        el.dataset.m3Split = '1';
        const originalHTML = el.innerHTML;
        const rawLines = originalHTML.split(/<br\s*\/?>|\n/i).map((s) => s.trim()).filter(Boolean);
        if (rawLines.length === 0) return;
        el.innerHTML = rawLines.map((line) => `<span class="m3-line-mask"><span class="m3-line-in">${line}</span></span>`).join('');
        const lineEls = Array.from(el.querySelectorAll('.m3-line-in'));
        this.items.headings.push({ trigger: el, lines: lineEls, current: lineEls.map(() => 0) });
        this.cleanups.push(() => { el.innerHTML = originalHTML; delete el.dataset.m3Split; });
      });
    }
    setupZoomTargets() {
      const frames = this.root.querySelectorAll('.gs-photo, .gc-ph, .gw-ph');
      frames.forEach((frame) => {
        if (frame.classList.contains('off')) return;
        const img = frame.querySelector('img');
        if (img) {
          img.classList.add('m3-zoom-inner');
          this.items.zoom.push({ frame, target: img, current: 1 });
          this.cleanups.push(() => { img.classList.remove('m3-zoom-inner'); img.style.transform = ''; });
        } else {
          const wrapper = document.createElement('div');
          wrapper.className = 'm3-zoom-inner';
          while (frame.firstChild) { wrapper.appendChild(frame.firstChild); }
          frame.appendChild(wrapper);
          this.items.zoom.push({ frame, target: wrapper, current: 1 });
          this.cleanups.push(() => {
            while (wrapper.firstChild) { frame.appendChild(wrapper.firstChild); }
            wrapper.remove();
          });
        }
      });
    }
    setupParallaxTargets() {
      const addPx = (el, rangePc, rangeSp) => {
        if (!el || el.dataset.m3Px) return;
        el.dataset.m3Px = '1';
        el.classList.add('m3-px-target');
        this.items.parallax.push({ el, rangePc, rangeSp, current: 0 });
        this.cleanups.push(() => { el.classList.remove('m3-px-target'); el.style.transform = ''; delete el.dataset.m3Px; });
      };
      this.root.querySelectorAll('.gs-hero .gs-photo, .gc-hero .gc-ph.hero, .gw-hero .gw-ph, .st-hero-ph, .lp-hero3-ph').forEach((el) => addPx(el, 48, 18));
      this.root.querySelectorAll('.gs-over-ph, .st-row-ph, .gc-biz-ic, .gw-menu .gw-ph').forEach((el) => addPx(el, 26, 10));
      this.root.querySelectorAll('.gs-over-tx, .st-row-tx').forEach((el) => addPx(el, -18, 0));
      this.root.querySelectorAll('.gs-plates, .gc-cases, .gc-strip, .gw-trio, .lp-plates').forEach((group) => {
        const cols = Array.from(group.children);
        const speeds = [-22, 28, -14, 24, -18];
        cols.forEach((col, idx) => { addPx(col, speeds[idx % speeds.length], 0); });
      });
      this.root.querySelectorAll('.gs-h-gw, .gc-sh-gw, .gw-sh-gw, .gs-hero-ghost').forEach((el) => addPx(el, -36, -12));
    }
    setupStickyPins() {
      const sections = Array.from(this.root.querySelectorAll('.gs-sec, .gc-sec, .gw-sec, .st-sec, .lp-sec'));
      const candidates = sections.map((sec) => {
        /* ポップ・EC 10万円のみ：ストーリー構成は見出しが .st-wrap の中にあるため、それも対象にする */
        const popHead = this.root.classList.contains('gnb-pop') ? ', :scope > .st-wrap > .st-head' : '';
        const head = sec.querySelector(':scope > .gs-h, :scope > .gc-sh, :scope > .gw-sh, :scope > .gw-wrap > .gw-sh, :scope > .gc-wrap > .gc-sh, :scope > .st-head, :scope > .lp-wrap > .lp-h' + popHead);
        const contentItems = sec.querySelectorAll('.gs-card, .gs-dish, .gs-pillar, .gs-tl li, .gs-plate, .gs-edgrid > .gs-photo, .gc-biz, .gc-why, .gc-case, .gc-pr, .gw-why, .gw-pr, .gw-mosaic > .gw-ph, .st-row, .st-prod, .lp-plate');
        return { sec, head, items: Array.from(contentItems) };
      }).filter((c) => c.head && c.items.length >= 3).slice(0, 2);
      candidates.forEach(({ sec, head, items }, idx) => {
        head.classList.add('m3-pin-head');
        if (idx === 0) head.classList.add('m3-sp-pin');
        const bar = document.createElement('span');
        bar.className = 'm3-pin-progress';
        bar.innerHTML = '<i></i>';
        head.appendChild(bar);
        const barFill = bar.querySelector('i');
        items.forEach((it) => it.classList.add('m3-pin-item'));
        this.items.pins.push({ sec, head, barFill, items, currentProgress: 0, itemCurrents: items.map(() => 0) });
        this.cleanups.push(() => {
          head.classList.remove('m3-pin-head', 'm3-sp-pin');
          bar.remove();
          items.forEach((it) => { it.classList.remove('m3-pin-item'); it.style.transform = ''; it.style.opacity = ''; });
        });
      });
    }
    setupHorizontalFlows() {
      this.root.querySelectorAll('.gs-marquee-track').forEach((track) => {
        if (track.closest('.gq')) return; /* 世界観10万（.gq）：帯は縦スクロールに連動させず、横に一定の速さで流すだけ */
        const isRev = Boolean(track.closest('.rev'));
        this.items.hFlows.push({ trigger: track.parentElement || track, el: track, distance: isRev ? 140 : -140, baseOffset: isRev ? -140 : 0, current: isRev ? -140 : 0, marquee: true, rev: isRev, t0: performance.now() });
        this.cleanups.push(() => { track.style.transform = ''; });
      });
      this.root.querySelectorAll('.gs-ft-mark, .gc-ft-word, .gw-ft-word, .st-cta-en').forEach((el) => {
        el.classList.add('m3-hflow');
        this.items.hFlows.push({ trigger: el, el, distance: -80, baseOffset: 40, current: 40 });
        this.cleanups.push(() => { el.classList.remove('m3-hflow'); el.style.transform = ''; });
      });
    }
    tick(immediate) {
      const vh = this.getViewportHeight();
      const cTop = this.getContainerTop();
      /* 和モダン10万：遅れて追う補間はスクロールとずれて揺れて見えるため、スクロール位置にそのまま合わせる（滑らかさは慣性スクロール側で出す） */
      const ease = (immediate || this.root.classList.contains('gnb-warm')) ? 1 : 0.12;
      /* 和モダン10万：縦のパララックスと写真の拡大は、JSで毎フレーム位置を書くため実機ではスクロールより1フレーム遅れて揺れて見える。和モダン10万では止めて、写真はスクロールにぴったり付いて動かす */
      const w6still = this.root.classList.contains('gnb-warm');
      for (let i = 0; !w6still && i < this.items.parallax.length; i++) {
        const item = this.items.parallax[i];
        const rect = item.el.getBoundingClientRect();
        const relCenter = (rect.top - cTop + rect.height * 0.5) / vh;
        if (relCenter < -0.5 || relCenter > 1.5) continue;
        const norm = clamp((0.5 - relCenter) * 2, -1, 1);
        const range = this.isMobile ? item.rangeSp : item.rangePc;
        const targetY = norm * range;
        item.current = lerp(item.current, targetY, ease);
        item.el.style.transform = `translate3d(0, ${item.current.toFixed(2)}px, 0)`;
      }
      const maxScale = this.isMobile ? 1.07 : 1.11;
      for (let i = 0; !w6still && i < this.items.zoom.length; i++) {
        const item = this.items.zoom[i];
        /* 和モダン10万：強みの留まる写真はズームしない（毎フレームの書き込みがカクつきの元になるため） */
        if (item.inSplit === undefined) item.inSplit = !!item.target.closest('.gnb-warm .m6-split-ph');
        if (item.inSplit) continue;
        const rect = item.frame.getBoundingClientRect();
        const top = rect.top - cTop;
        if (top > vh || top + rect.height < 0) continue;
        const progress = clamp((vh - top) / (vh + rect.height), 0, 1);
        const targetScale = 1 + (maxScale - 1) * progress;
        item.current = lerp(item.current, targetScale, ease);
        item.target.style.transform = `scale3d(${item.current.toFixed(4)}, ${item.current.toFixed(4)}, 1)`;
      }
      for (let i = 0; i < this.items.headings.length; i++) {
        const item = this.items.headings[i];
        const rect = item.trigger.getBoundingClientRect();
        const top = rect.top - cTop;
        if (top > vh * 1.1 || rect.bottom - cTop < -100) continue;
        const baseProg = clamp((vh * 0.95 - top) / (vh * 0.4), 0, 1);
        for (let j = 0; j < item.lines.length; j++) {
          const stagger = j * 0.14;
          const lineProg = clamp((baseProg - stagger) / Math.max(0.2, 1 - stagger), 0, 1);
          const easedProg = 1 - Math.pow(1 - lineProg, 2.2);
          item.current[j] = lerp(item.current[j], easedProg, ease * 1.2);
          const p = item.current[j];
          const yPct = (1 - p) * 105;
          item.lines[j].style.transform = `translate3d(0, ${yPct.toFixed(2)}%, 0)`;
          item.lines[j].style.opacity = (0.15 + p * 0.85).toFixed(3);
        }
      }
      for (let i = 0; i < this.items.pins.length; i++) {
        const pin = this.items.pins[i];
        const rect = pin.sec.getBoundingClientRect();
        const top = rect.top - cTop;
        const scrollable = Math.max(1, rect.height - vh * 0.55);
        const rawProg = clamp((vh * 0.25 - top) / scrollable, 0, 1);
        pin.currentProgress = lerp(pin.currentProgress, rawProg, ease);
        if (pin.barFill) { pin.barFill.style.transform = `scaleX(${pin.currentProgress.toFixed(4)})`; }
        const total = pin.items.length;
        for (let j = 0; j < total; j++) {
          const itemStart = (j / total) * 0.72;
          const itemProg = clamp((pin.currentProgress - itemStart) / 0.28, 0, 1);
          pin.itemCurrents[j] = lerp(pin.itemCurrents[j], itemProg, ease * 1.2);
          const p = pin.itemCurrents[j];
          const y = (1 - p) * (this.isMobile ? 16 : 26);
          pin.items[j].style.transform = `translate3d(0, ${y.toFixed(2)}px, 0)`;
          pin.items[j].style.opacity = (0.35 + p * 0.65).toFixed(3);
        }
      }
      for (let i = 0; i < this.items.hFlows.length; i++) {
        const flow = this.items.hFlows[i];
        const rect = flow.trigger.getBoundingClientRect();
        const top = rect.top - cTop;
        if (top > vh || top + rect.height < 0) continue;
        const progress = clamp((vh - top) / (vh + rect.height), 0, 1);
        const targetX = flow.baseOffset + flow.distance * progress;
        flow.current = lerp(flow.current, targetX, ease);
        let driftX = 0;
        if (flow.marquee && !(window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches)) {
          /* プロ：マーキーはスクロールしなくても常に流れる（時間で進む分＋スクロール連動分） */
          const half = Math.max(1, flow.el.scrollWidth / 2);
          const d = ((performance.now() - flow.t0) / 1000 * 38) % half;
          driftX = flow.rev ? d : -d;
          let x = (flow.current + driftX) % half;
          if (x > 0) x -= half;
          driftX = x - flow.current;
        }
        flow.el.style.transform = `translate3d(${(flow.current + driftX).toFixed(2)}px, 0, 0)`;
      }
    }
    destroy() {
      if (this.destroyed) return;
      this.destroyed = true;
      if (this.rafId) cancelAnimationFrame(this.rafId);
      this.cleanups.forEach((fn) => { try { fn(); } catch (_) {} });
      this.cleanups = [];
      this.root.classList.remove('m3-active');
    }
  }
  function syncGlv3Motion() {
    const overlay = document.querySelector('.smp-gen-overlay');
    const isClosed = overlay && overlay.hasAttribute('hidden') && !(window.__w6Solo && window.__w6Solo());
    const glv3Site = !isClosed ? document.querySelector('.smp-gen-site.glv3:not(.cx3)') : null;
    if (!glv3Site) {
      if (activeController) { activeController.destroy(); activeController = null; }
      return;
    }
    if (activeController && activeController.root === glv3Site && !activeController.destroyed) { return; }
    if (activeController) { activeController.destroy(); }
    activeController = new Glv3ScrollMotion(glv3Site);
  }
  const observer = new MutationObserver(() => { syncGlv3Motion(); });
  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', () => {
      observer.observe(document.body, { childList: true, subtree: true, attributes: true, attributeFilter: ['hidden', 'class'] });
      syncGlv3Motion();
    });
  } else {
    observer.observe(document.body, { childList: true, subtree: true, attributes: true, attributeFilter: ['hidden', 'class'] });
    syncGlv3Motion();
  }
})();
