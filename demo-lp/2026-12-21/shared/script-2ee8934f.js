

/* MISERU+ 10万円(.glv3) 専用 m6：見せ方と動きの作法
   オープニング（白画面にロゴがぼかしから現れる）／文字のぼかし解除フェード／左右2分割で留まる章（世界観）／
   写真が中央から広がり縦書きが黒→白に反転する章（世界観）／写真の帯の横流れ（世界観）
   生成ごとに初期化・閉じたら破棄・reduced-motionでは動かさない */
(() => {
  'use strict';
  const rm = window.matchMedia('(prefers-reduced-motion: reduce)');
  const clamp = (v, a, b) => (v < a ? a : v > b ? b : v);
  let ctl = null;
  class M6 {
    constructor(root) { this.root = root; this.dead = false; this.cl = []; this.raf = 0; this.split = null; this.x = null; this.strip = null; this.init(); }
    init() {
      if (rm.matches) return;
      const r = this.root;
      r.classList.add('m6-active'); this.cl.push(() => r.classList.remove('m6-active'));
      this.opening(); this.fades();
      if (r.classList.contains('gworld')) { this.buildSplit(); this.buildStrip(); }
      if (r.classList.contains('lay-lp') && r.querySelector('.lp-hero3')) this.lpEq(); /* LP(10万)：EC型LP（参考：equelle LP）の見せ方。白黒のオープニング、角丸フレームのヒーロー、下部中央に固定の楕円ボタン、文字ごとにせり上がる英字見出し */
      if (r.classList.contains('gnb-warm')) this.bindWarm(); /* 和モダン10万：構成側で組んだ部品に、共通の動き（split／expand／strip）を結び付ける */
      if (r.classList.contains('gcorp')) { this.buildHeroCorp(); this.buildStripCorp(); } /* コーポレート：白地に写真が散らばるコラージュのヒーロー（要素ごとに速さの違う視差）と、縦スクロールで左へ流れる写真の帯 */
      const onRm = (e) => { if (e.matches) this.destroy(); };
      rm.addEventListener('change', onRm); this.cl.push(() => rm.removeEventListener('change', onRm));
      const loop = () => { if (this.dead) return; this.tick(); this.raf = requestAnimationFrame(loop); };
      this.raf = requestAnimationFrame(loop);
    }
    opening() {
      const r = this.root;
      if (r.classList.contains('lay-lp') && r.querySelector('.lp-hero3')) return; /* LPは lpEq の黒いオープニング */
      if (r.classList.contains('gcorp')) { /* コーポレート：開いた直後は写真1枚で全面を覆い、文字なし。消えたら白地のトップへ */
        const im = r.querySelector('.gc-hero .gc-ph img'); const src = im ? (im.currentSrc || im.src) : '';
        const el = document.createElement('div'); el.className = 'm6-open m6-open-ph'; el.setAttribute('aria-hidden', 'true');
        if (src) el.style.backgroundImage = `url("${src}")`;
        r.insertBefore(el, r.firstChild); r.classList.add('gch-pre');
        const t1 = setTimeout(() => el.classList.add('s2'), 1700);
        const t2 = setTimeout(() => { r.classList.remove('gch-pre'); r.classList.add('gch-go'); }, 2100);
        const t3 = setTimeout(() => el.remove(), 3000);
        this.cl.push(() => { clearTimeout(t1); clearTimeout(t2); clearTimeout(t3); el.remove(); r.classList.remove('gch-pre', 'gch-go'); });
        return;
      }
      const name = (r.querySelector('.gw-logo-tx, .gs-logo > span:last-child, .gc-logo, .st-logo, .lp-logo, .wa-logo > span:last-child, .pp-logo > span:last-child') || {}).textContent || '';
      const el = document.createElement('div'); el.className = 'm6-open'; el.setAttribute('aria-hidden', 'true');
      const b = document.createElement('b'); b.textContent = name.trim(); el.appendChild(b);
      r.insertBefore(el, r.firstChild);
      let T = [120, 2300, 3500];
      if (r.classList.contains('gworld')) { /* 世界観：ヒーローの中だけを覆い、早く消える */
        const hero = r.querySelector('.gw-hero');
        const fit = () => { if (!hero) return; const ov = r.closest('.smp-gen-overlay'); const vh = ov ? Math.min(ov.clientHeight, window.innerHeight) : window.innerHeight; hero.style.setProperty('min-height', Math.max(vh - (ov ? hero.offsetTop : 0), window.innerHeight) + 'px', 'important'); };
        if (window.__mfit) window.__mfit(); else fit(); window.addEventListener('resize', fit); this.cl.push(() => window.removeEventListener('resize', fit));
        if (window.__mfit) window.__mfit(); /* 白い画面は、画面（見えている範囲）全体を覆う固定表示にして、下に何も見えないようにする */
        el.classList.add('mw-open'); try { el.style.setProperty('--mw-bg', getComputedStyle(el).backgroundColor); } catch (_) {}
        const ovm = r.closest('.smp-gen-overlay');
        el.classList.add('mw-inmodal'); /* 白い画面は「見えている範囲」ぴったり（下にはみ出さない） */
        const put = () => { const inm = ovm && getComputedStyle(ovm).position === 'fixed'; const q = inm ? ovm.getBoundingClientRect() : { top: 0, left: 0, width: window.innerWidth }; const vh = window.__mvis ? window.__mvis(inm ? ovm : null) : window.innerHeight; el.style.setProperty('top', Math.round(q.top) + 'px', 'important'); el.style.setProperty('left', Math.round(q.left) + 'px', 'important'); el.style.setProperty('width', Math.round((inm && ovm.clientWidth) || q.width) + 'px', 'important'); el.style.setProperty('height', Math.round(vh - Math.max(0, q.top)) + 'px', 'important'); el.style.setProperty('right', 'auto', 'important'); el.style.setProperty('bottom', 'auto', 'important'); };
        put(); const pv = setInterval(() => { if (!document.contains(el)) clearInterval(pv); else put(); }, 100); this.cl.push(() => clearInterval(pv));
        T = [60, 900, 1500];
      }
      const t1 = setTimeout(() => el.classList.add('s1'), T[0]);
      const t2 = setTimeout(() => el.classList.add('s2'), T[1]);
      const t3 = setTimeout(() => el.remove(), T[2]);
      this.cl.push(() => { clearTimeout(t1); clearTimeout(t2); clearTimeout(t3); el.remove(); });
    }
    fades() {
      const sel = '.gw-sh-jp, .gw-sh-n, .gw-sh-gw, .gw-band-catch, .gw-band-name, .gw-sec p, .gw-pr, .gw-faq, .gw-shop > *, .gs-h-jp, .gs-sec p, .gc-sh-jp, .gc-sec p, .st-sec p, .lp-sec p'
        + (this.root.classList.contains('gcorp') ? ', .gc-pr, .gc-faq, .gc-shop dl > div, .gc-shop tr, .gc-num, .gc-biz, .gc-sh-gw, .gc-sh-n' : '')
        + (this.root.classList.contains('gnb-pop') ? ', .st-jp, .st-no, .st-en, .st-intro-en, .st-intro-lb, .st-intro-tx p, .st-flow li, .st-qa > div, .st-prod, .st-cta-en' : '');
      const els = Array.from(this.root.querySelectorAll(sel)).filter((e) => !e.closest('.gw-hero, .gw-header, .gw-why, .m6-split, .gw-form, .gs-hero, .gc-hero, .st-hero, .m6-x-pin, .pp-form'));
      const io = new IntersectionObserver((es) => es.forEach((en) => { if (en.isIntersecting) { en.target.classList.add('m6-in'); io.unobserve(en.target); } }), { rootMargin: '0px 0px -12% 0px' });
      els.forEach((e) => { e.classList.add('m6-f'); io.observe(e); });
      this.cl.push(() => { io.disconnect(); els.forEach((e) => e.classList.remove('m6-f', 'm6-in')); });
    }
    buildSplit() {
      const r = this.root;
      const sec = r.querySelector('.gw-whysec'); const trio = r.querySelector('.gw-trio');
      if (!sec || !trio) return;
      const whys = Array.from(sec.querySelectorAll('.gw-why')); const phs = Array.from(trio.children).filter((c) => c.classList.contains('gw-ph'));
      if (whys.length < 2 || phs.length < 2) return;
      const n = Math.min(whys.length, phs.length);
      const whyParent = whys[0].parentElement; const trioSec = trio.closest('section');
      const wrap = document.createElement('div'); wrap.className = 'm6-split'; wrap.style.setProperty('--n', n);
      wrap.innerHTML = '<div class="m6-split-pin"><div class="m6-split-ph"></div><div class="m6-split-tx"></div><span class="m6-split-bar"><i></i></span></div>';
      const phBox = wrap.querySelector('.m6-split-ph'), txBox = wrap.querySelector('.m6-split-tx');
      phs.forEach((p) => phBox.appendChild(p)); whys.forEach((w) => txBox.appendChild(w));
      const gwWrap = sec.querySelector('.gw-wrap') || whyParent.parentElement;
      gwWrap.insertBefore(wrap, gwWrap.firstChild); /* スクロール直後に左右2分割の章が来るよう、章の先頭に置く */
      const hero = r.querySelector('.gw-hero'); const secNext = sec.nextSibling; const secParent = sec.parentElement;
      if (hero && hero.nextSibling !== sec) { hero.parentElement.insertBefore(sec, hero.nextSibling); this.cl.push(() => { secParent.insertBefore(sec, secNext); }); }
      whyParent.style.display = 'none'; if (trioSec) trioSec.style.display = 'none';
      this.split = { wrap, phs, whys, n, bar: wrap.querySelector('.m6-split-bar') };
      this.cl.push(() => {
        phs.forEach((p) => { p.classList.remove('on', 'past'); trio.appendChild(p); });
        whys.forEach((w) => { w.classList.remove('on'); whyParent.appendChild(w); });
        whyParent.style.display = ''; if (trioSec) trioSec.style.display = ''; wrap.remove();
      });
    }
    buildExpand() {
      const r = this.root;
      const band = r.querySelector('.gw-band'); if (!band) return;
      const mov = r.querySelector('.gw-mosaic > .gw-ph'); /* ギャラリーの1枚をこの章へ移して使う（同じ写真を二度見せない） */
      const movParent = mov ? mov.parentElement : null; const movNext = mov ? mov.nextSibling : null;
      const src = '';
      const kids = Array.from(band.children);
      const pin = document.createElement('div'); pin.className = 'm6-x-pin';
      const ph = document.createElement('div'); ph.className = 'm6-x-ph';
      if (mov) { ph.appendChild(mov); mov.classList.add('m6-x-frame'); this.cl.push(() => { mov.classList.remove('m6-x-frame'); movParent.insertBefore(mov, movNext); }); }
      else ph.style.background = 'linear-gradient(160deg,#55504a,#2a2724)';
      pin.appendChild(ph);
      kids.forEach((k) => pin.appendChild(k));
      band.appendChild(pin); band.classList.add('m6-x');
      this.x = { band, pin };
      this.cl.push(() => { kids.forEach((k) => band.appendChild(k)); pin.remove(); band.classList.remove('m6-x'); band.style.removeProperty('--p'); });
    }
    buildStrip() {
      const m = this.root.querySelector('.gw-mosaic'); if (!m) return;
      this.strip = { m, sec: m.closest('section') || m };
      this.cl.push(() => { m.style.transform = ''; });
    }
    bindWarm() {
      const r = this.root;
      const w = r.querySelector('.m6w-split');
      if (w) {
        const phs = Array.from(w.querySelectorAll('.m6-split-ph > .gs-photo')); const whys = Array.from(w.querySelectorAll('.m6-split-tx > .m6w-why'));
        if (phs.length > 1 && whys.length > 1) {
          w.classList.add('m6-split');
          this.split = { wrap: w, phs, whys, n: Math.min(phs.length, whys.length), bar: w.querySelector('.m6-split-bar') };
          this.cl.push(() => { w.classList.remove('m6-split'); phs.forEach((e) => e.classList.remove('on', 'past')); whys.forEach((e) => e.classList.remove('on')); });
        }
      }
      const x = r.querySelector('.m6w-x');
      if (x) { x.classList.add('m6-x'); this.x = { band: x, pin: x.querySelector('.m6-x-pin') }; this.cl.push(() => { x.classList.remove('m6-x'); x.style.removeProperty('--p'); }); }
      const m = r.querySelector('.m6w-strip');
      if (m) { this.strip = { m, sec: m.closest('section') || m }; this.cl.push(() => { m.style.transform = ''; }); }
    }
    buildHeroCorp() {
      const r = this.root; const hero = r.querySelector('.gc-hero'); if (!hero) return;
      /* 写真の候補：同じ写真を見せ場で繰り返さないよう重複を除き、ヒーロー写真自体は除く */
      const srcOf = (im) => (im ? (im.currentSrc || im.getAttribute('src') || im.src || '') : '');
      const heroSrc = srcOf(hero.querySelector('.gc-ph img'));
      const pool = [];
      r.querySelectorAll('.gc-strip .gc-ph img, .gc-case .gc-ph img, .gc-biz .gc-ph img').forEach((im) => { const u = srcOf(im); if (u && u !== heroSrc && !pool.includes(u)) pool.push(u); });
      /* ヒーローのコラージュ：写真枠は増やさず、写真列（導入事例の続き）の先頭4枚の写真枠をヒーローへ移す。ヒーロー写真と合わせて5枚。図形は淡緑の細い輪・ジグザグ・家型・グレーのグラデーション四角 */
      const col = document.createElement('div'); col.className = 'gch-col';
      const moved = [];
      Array.from(r.querySelectorAll('.gc-strip > .gc-strip-i')).slice(0, 4).forEach((it, n) => {
        const f = it.querySelector(':scope > .gc-ph'); if (!f) return;
        moved.push({ f, it }); f.classList.add('gch-p', 'gch-p' + (n + 1)); col.appendChild(f); it.classList.add('m6-gone');
      });
      ['ring', 'zig', 'home', 'sq'].forEach((n) => { const d = document.createElement('i'); d.className = 'gch-s gch-' + n; d.setAttribute('aria-hidden', 'true'); col.appendChild(d); });
      this.cl.push(() => { moved.forEach(({ f, it }) => { f.classList.remove('gch-p', 'gch-p1', 'gch-p2', 'gch-p3', 'gch-p4'); f.style.translate = ''; it.insertBefore(f, it.firstChild); it.classList.remove('m6-gone'); }); });
      const used = [heroSrc, ...moved.map(({ f }) => srcOf(f.querySelector('img')))];
      const rest = pool.filter((u) => !used.includes(u)); let k = 0;
      hero.insertBefore(col, hero.firstChild);
      /* 参考サイトの書体：Zen Kaku Gothic New・Poppins・YakuHanJP（コーポレート10万円の表示中だけ読み込む） */
      const fontLinks = [['gch-f1', 'https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600&family=Zen+Kaku+Gothic+New:wght@300;400;500;700&display=swap'], ['gch-f2', 'https://cdn.jsdelivr.net/npm/yakuhanjp@4.1.1/dist/css/yakuhanjp.css']].map(([id, href]) => {
        if (document.getElementById(id)) return null; const l = document.createElement('link'); l.id = id; l.rel = 'stylesheet'; l.href = href; document.head.appendChild(l); return l; }).filter(Boolean);
      this.cl.push(() => fontLinks.forEach((l) => l.remove()));
      /* 黒いコンセプト区間：コラージュに使っていない写真を背景に。写真が画面の約半分まで縮み暗くなり、その上に白い見出しが読める。2.1画面分で進む */
      const csec = r.querySelector('.gc-whysec'); let cst = null;
      if (csec) {
        const csrc = rest[k] || pool[pool.length - 1] || heroSrc;
        cst = document.createElement('div'); cst.className = 'gch-cst'; cst.setAttribute('aria-hidden', 'false');
        cst.innerHTML = '<div class="gch-cst-in"><i class="gch-cst-ph" aria-hidden="true"></i><div class="gch-cst-tx"></div></div>';
        if (csrc) cst.querySelector('.gch-cst-ph').style.backgroundImage = `url("${csrc}")`;
        const sh = csec.querySelector('.gc-sh'); const shParent = sh ? sh.parentElement : null; const shNext = sh ? sh.nextSibling : null;
        if (sh) cst.querySelector('.gch-cst-tx').appendChild(sh);
        csec.insertBefore(cst, csec.firstChild);
        this.cl.push(() => { if (sh && shParent) shParent.insertBefore(sh, shNext && shNext.parentNode === shParent ? shNext : null); cst.remove(); });
      }
      /* 視差：大きめの写真はゆっくり、小さな写真・図形・キャッチは速く */
      const items = [[hero.querySelector('.gc-ph.hero'), 0.05], [hero.querySelector('.gc-hero-in'), 0.12], ...Array.from(col.children).map((e, i) => [e, [0.14, 0.2, 0.26, 0.1, 0.3, 0.22, 0.12, 0.28][i]])];
      const sc = r.closest('#smp-gen-overlay') || window;
      /* 寸法の基準：デザイン幅1440pxに対するサンプル自体の幅（表示枠は最大920pxのため画面幅ではなく要素の幅で比例させる） */
      const setU = () => r.style.setProperty('--g-u', ((r.clientWidth || 1440) / 1440).toFixed(5) + 'px');
      setU(); window.addEventListener('resize', setU);
      this.cl.push(() => { window.removeEventListener('resize', setU); r.style.removeProperty('--g-u'); });
      let raf = 0;
      const ft = r.querySelector('.gc-footer');
      const self = this; const clampN = (v, a, b) => Math.min(b, Math.max(a, v));
      /* 事業内容のカードは写真入りのため共通の文字連動（m12）の対象外。カード自体は時間で出さず、見出しを文字として連動の対象にする */
      r.querySelectorAll('.gc-biz > h4').forEach((h) => h.classList.add('m6-f'));
      const upd = () => { raf = 0; const vh = window.innerHeight; const vw = r.clientWidth || window.innerWidth;
        if (cst) { const rc = cst.getBoundingClientRect(); const sh = cst.firstElementChild ? cst.firstElementChild.offsetHeight : vh; const p = clampN((-rc.top + 60) / Math.max(1, rc.height - sh), 0, 1); cst.style.setProperty('--p', p.toFixed(4)); }
        const g = self.gstrip; if (g) { const rc = g.sec.getBoundingClientRect(); const p = clampN((vh - rc.top) / (vh + rc.height), 0, 1); const amt = clampN(vw * 0.097, 40, 140); const base = -amt * (p * 2 - 0.5);
          /* 横に動かした分（dx）を縦スクロールの流れに足す。動ける範囲（写真列の端から端）を超えないよう、その都度 dx を範囲内に収める */
          const pr = g.sec.getBoundingClientRect(), tr = g.m.getBoundingClientRect(), now = new DOMMatrix(getComputedStyle(g.m).transform).m41; const l0 = tr.left - now - pr.left, r0 = tr.right - now - pr.right; const lo = Math.min(-amt * 1.5, -r0 - 20), hi = Math.max(amt * 0.5, Math.min(0, 20 - l0)); g.dx = clampN(g.dx || 0, lo - base, hi - base); g.m.style.transform = `translate3d(${(base + g.dx).toFixed(1)}px,0,0)`; }
        const t = base - hero.getBoundingClientRect().top; items.forEach(([e, v]) => { if (e) e.style.translate = `0 ${(-t * v).toFixed(1)}px`; }); if (ft) r.classList.toggle('gch-ftin', ft.getBoundingClientRect().top < window.innerHeight * 0.55); };
      const base = hero.getBoundingClientRect().top;
      const on = () => { if (!raf) raf = requestAnimationFrame(upd); }; this.gkick = on;
      /* モーダル内でもページ単体の表示でも追従するよう、入れ物とページの両方のスクロールを見る */
      sc.addEventListener('scroll', on, { passive: true }); if (sc !== window) window.addEventListener('scroll', on, { passive: true }); window.addEventListener('resize', on); upd();
      this.cl.push(() => { sc.removeEventListener('scroll', on); window.removeEventListener('scroll', on); window.removeEventListener('resize', on); cancelAnimationFrame(raf); r.classList.remove('gch-ftin'); items.forEach(([e]) => { if (e) e.style.translate = ''; }); col.remove(); });
    }
    buildSplitCorp() {
      const r = this.root;
      const sec = r.querySelector('.gc-whysec'); const strip = r.querySelector('.gc-strip');
      if (!sec || !strip) return;
      const whys = Array.from(sec.querySelectorAll('.gc-why'));
      const items = Array.from(strip.querySelectorAll(':scope > .gc-strip-i')).slice(0, whys.length);
      const phs = items.map((it) => it.querySelector(':scope > .gc-ph')).filter(Boolean);
      const n = Math.min(whys.length, phs.length);
      if (n < 2) return;
      const whyParent = whys[0].parentElement;
      const wrap = document.createElement('div'); wrap.className = 'm6-split'; wrap.style.setProperty('--n', n);
      wrap.innerHTML = '<div class="m6-split-pin"><div class="m6-split-ph"></div><div class="m6-split-tx"></div><span class="m6-split-bar"><i></i></span></div>';
      const phBox = wrap.querySelector('.m6-split-ph'), txBox = wrap.querySelector('.m6-split-tx');
      phs.slice(0, n).forEach((p) => phBox.appendChild(p)); whys.slice(0, n).forEach((w) => txBox.appendChild(w));
      items.slice(0, n).forEach((it) => it.classList.add('m6-gone'));
      const gw = sec.querySelector('.gc-wrap');
      gw.insertBefore(wrap, gw.firstChild);
      const hero = r.querySelector('.gc-hero'); const secNext = sec.nextSibling; const secParent = sec.parentElement;
      if (hero && hero.nextSibling !== sec) { hero.parentElement.insertBefore(sec, hero.nextSibling); this.cl.push(() => { secParent.insertBefore(sec, secNext); }); }
      whyParent.style.display = 'none';
      this.split = { wrap, phs: phs.slice(0, n), whys: whys.slice(0, n), n, bar: wrap.querySelector('.m6-split-bar') };
      this.cl.push(() => {
        phs.slice(0, n).forEach((p, i) => { p.classList.remove('on', 'past'); items[i].appendChild(p); items[i].classList.remove('m6-gone'); });
        whys.slice(0, n).forEach((w) => { w.classList.remove('on'); whyParent.appendChild(w); });
        whyParent.style.display = ''; wrap.remove();
      });
    }
    buildExpandCorp() {
      const r = this.root;
      const hero = r.querySelector('.gc-hero'); const tx = hero && hero.querySelector('.gc-hero-in');
      if (!tx) return;
      const img = r.querySelector('.gc-casesec .gc-ph img') || hero.querySelector('.gc-ph img');
      const src = img ? (img.currentSrc || img.src) : '';
      const sec = document.createElement('section'); sec.className = 'gc-sec m6-xc';
      const pin = document.createElement('div'); pin.className = 'm6-x-pin';
      const ph = document.createElement('div'); ph.className = 'm6-x-ph';
      if (src) ph.style.backgroundImage = `url("${src}")`; else ph.style.background = 'linear-gradient(160deg,#55504a,#2a2724)';
      pin.appendChild(ph);
      const txNext = tx.nextSibling;
      pin.appendChild(tx); sec.appendChild(pin); sec.classList.add('m6-x');
      const after = r.querySelector('.gc-whysec') || hero;
      after.parentElement.insertBefore(sec, after.nextSibling);
      this.x = { band: sec, pin };
      this.cl.push(() => { hero.insertBefore(tx, txNext && txNext.parentNode === hero ? txNext : null); sec.remove(); });
    }
    buildStripCorp() {
      const r = this.root;
      const csec = r.querySelector('.gc-casesec'); const cases = r.querySelector('.gc-cases'); const strip = r.querySelector('.gc-strip');
      if (!csec || !cases) return;
      const kids = Array.from(cases.children).concat(strip ? Array.from(strip.children).filter((k) => !k.classList.contains('m6-gone')) : []);
      const homes = kids.map((k) => ({ k, parent: k.parentElement }));
      const track = document.createElement('div'); track.className = 'm6-ctrack';
      kids.forEach((k) => track.appendChild(k));
      /* 帯の写真は横に画面外へ並ぶため、遅延読み込み（loading=lazy）のままだと画面に入らず読み込まれない。帯の中だけすぐ読み込む */
      track.querySelectorAll('img[loading="lazy"]').forEach((im) => { im.loading = 'eager'; const s = im.getAttribute('src'); if (s && !im.complete) { im.src = ''; im.src = s; } });
      ['ring', 'tri', 'zig'].forEach((n, i) => { const d = document.createElement('i'); d.className = 'gch-tr gch-tr-' + n; d.setAttribute('aria-hidden', 'true'); track.insertBefore(d, track.children[[1, 3, 5][i]] || null); });
      cases.parentElement.insertBefore(track, cases);
      cases.style.display = 'none'; if (strip) strip.style.display = 'none';
      this.gstrip = { m: track, sec: csec, dx: 0 }; /* コーポレート：移動量は参考サイトの値 clamp(40px,9.7vw,140px) で、buildHeroCorp の視差と同じ処理で動かす */
      /* 横スクロール（ドラッグ・スワイプ・横ホイール）は全型共通の m13 が担当（ここで二重に付けると取り合って動かなくなるため付けない） */
      this.cl.push(() => { homes.forEach(({ k, parent }) => parent.appendChild(k)); track.remove(); cases.style.display = ''; if (strip) strip.style.display = ''; });
    }
    /* ---- LP(10万)：EC型LPの見せ方 ---- */
    lpEq() {
      const r = this.root; r.classList.add('lp-eq'); this.cl.push(() => r.classList.remove('lp-eq', 'lp-eq-sc', 'lp-eq-form'));
      const name = ((r.querySelector('.gs-logo > span:last-child') || {}).textContent || '').trim();
      const chars = (t) => Array.from(t).map((c, i) => `<span class="lq-c" style="--i:${i}">${c === ' ' ? '&nbsp;' : c.replace(/[<>&]/g, '')}</span>`).join('');
      /* オープニング：黒画面に細い角丸枠が描かれ、下に店名の透かし文字 */
      const op = document.createElement('div'); op.className = 'lq-open'; op.setAttribute('aria-hidden', 'true');
      op.innerHTML = '<i class="lq-drop"></i><svg viewBox="0 0 200 300" preserveAspectRatio="none"><rect x="1" y="1" width="198" height="298" rx="22" ry="22"/></svg><b>' + chars(name) + '</b>';
      r.insertBefore(op, r.firstChild);
      const t1 = setTimeout(() => op.classList.add('s1'), 80), t2 = setTimeout(() => op.classList.add('s2'), 2200), t3 = setTimeout(() => op.remove(), 3100);
      this.cl.push(() => { clearTimeout(t1); clearTimeout(t2); clearTimeout(t3); op.remove(); });
      /* ヒーロー：店名の大きな透かし文字 */
      const hero = r.querySelector('.lp-hero3');
      const wm = document.createElement('div'); wm.className = 'lq-wm'; wm.setAttribute('aria-hidden', 'true'); wm.innerHTML = chars(name);
      hero.appendChild(wm); this.cl.push(() => wm.remove());
      /* ヘッダー：右に英字リンク2つ（ページ内の章へ） */
      const hd = r.querySelector('.gs-header'); let nav = null;
      if (hd) { nav = document.createElement('nav'); nav.className = 'lq-nav'; nav.innerHTML = '<a href="javascript:void(0)" data-to=".lp-about3">Concept</a><a href="javascript:void(0)" data-to=".lp-contactsec, .gs-form, .lp-flow3">Contact</a>'; hd.appendChild(nav); this.cl.push(() => nav.remove()); }
      /* 特長：各項目に横長の角丸写真（PHOTOS の組み写真から先頭2枚を移す。写真枠の数は変わらない） */
      const cardsF = Array.from(r.querySelectorAll('.lp-pillars .gs-card'));
      const platesF = Array.from(r.querySelectorAll('.lp-photos3 .lp-plates > .lp-plate')).slice(0, Math.min(cardsF.length, 2));
      const plBack = platesF.map((p) => [p, p.parentElement, p.nextSibling]);
      cardsF.forEach((c, i) => { c.classList.add('lq-feat'); const h = c.querySelector('h4'); if (platesF[i]) c.insertBefore(platesF[i], h); });
      if (platesF.length) r.classList.add('lq-has-feat');
      this.cl.push(() => { cardsF.forEach((c) => c.classList.remove('lq-feat')); plBack.forEach(([p, par, nx]) => par.insertBefore(p, nx && nx.parentNode === par ? nx : null)); r.classList.remove('lq-has-feat'); });
      /* 掲載欄：画面幅いっぱいの写真の下に置く（全幅写真の章をメニューの直前へ） */
      const inter = r.querySelector('.lp-inter'); const menuS = r.querySelector('.lp-menusec');
      if (inter && menuS) { const ip = inter.parentElement, inx = inter.nextSibling; menuS.parentElement.insertBefore(inter, menuS); inter.classList.add('lq-menu-ph'); this.cl.push(() => { inter.classList.remove('lq-menu-ph'); if (!menuS.isConnected) return; /* 作り直した後は戻さない（古い写真が次のサンプルに混ざるのを防ぐ） */ ip.insertBefore(inter, inx && inx.parentNode === ip ? inx : null); }); }
      /* フッター：画面幅いっぱいの暖色の写真の後に、ロゴ・楕円ボタン・Back to TOP を縦に */
      const ft = r.querySelector('.gs-footer');
      if (ft) {
        const gi = r.querySelector('.lp-gallery3 img, .lp-hero3-ph img'); const src = gi ? (gi.currentSrc || gi.src) : '';
        const band = document.createElement('div'); band.className = 'lq-ftph'; band.setAttribute('aria-hidden', 'true'); if (src) band.style.backgroundImage = `url("${src}")`;
        ft.parentElement.insertBefore(band, ft);
        const top = document.createElement('div'); top.className = 'lq-fttop';
        top.innerHTML = '<span class="lq-ftlogo"><i class="lq-drop"></i>' + name.replace(/[<>&]/g, '') + '</span><nav class="lq-ftnav"><a href="javascript:void(0)" data-to=".lp-about3">Concept</a><a href="javascript:void(0)" data-to=".lp-contactsec">Contact</a></nav><a class="lq-ftbtn" href="javascript:void(0)" data-to=".lp-contactsec">ご予約・お問い合わせ</a><a class="lq-backtop" href="javascript:void(0)" data-to=".lp-hero3">Back to TOP</a>';
        ft.insertBefore(top, ft.firstChild);
        this.cl.push(() => { band.remove(); top.remove(); });
      }
      
      /* よくある質問は全型・全プランで最初から開いた状態（閉じる動きは残す） */
      /* Q&A：回答の冒頭1文だけ色で強調 */
      const leads = [];
      r.querySelectorAll('.gs-faq p.a').forEach((p) => {
        const tn = Array.from(p.childNodes).find((n) => n.nodeType === 3 && n.textContent.trim()); if (!tn) return;
        const t = tn.textContent; const k = t.indexOf('。'); const cut = k >= 0 ? k + 1 : t.length;
        const sp = document.createElement('span'); sp.className = 'lq-lead'; sp.textContent = t.slice(0, cut);
        const rest = document.createTextNode(t.slice(cut)); p.insertBefore(sp, tn); p.insertBefore(rest, tn); p.removeChild(tn); leads.push([p, sp, rest, t]);
      });
      this.cl.push(() => leads.forEach(([p, sp, rest, t]) => { const n = document.createTextNode(t); p.insertBefore(n, sp); sp.remove(); rest.remove(); }));
      /* 英字見出し：文字ごとにずれてせり上がる */
      const ens = Array.from(r.querySelectorAll('.lp-sec .lp-h-en'));
      const backs = ens.map((e) => [e, e.innerHTML]);
      ens.forEach((e) => { e.innerHTML = chars(e.textContent.trim()); e.classList.add('lq-split'); });
      const io = new IntersectionObserver((es) => es.forEach((en) => { if (en.isIntersecting) { en.target.classList.add('lq-in'); io.unobserve(en.target); } }), { rootMargin: '0px 0px -10% 0px' });
      ens.forEach((e) => io.observe(e));
      this.cl.push(() => { io.disconnect(); backs.forEach(([e, h]) => { e.innerHTML = h; e.classList.remove('lq-split', 'lq-in'); }); });
      /* スクロール：ヘッダー背景、フォームの章では固定ボタンとヘッダーを隠す */
      let sc = r.parentElement; while (sc && sc !== document.body && !/(auto|scroll)/.test(getComputedStyle(sc).overflowY)) sc = sc.parentElement;
      const tgt = (sc && sc !== document.body) ? sc : window;
      const form = r.querySelector('.lp-contactsec, .gs-form');
      const formSec = form ? (form.closest('section') || form) : null;
      const onSc = () => {
        const y = tgt === window ? window.scrollY : tgt.scrollTop; const top = r.getBoundingClientRect().top;
        r.classList.toggle('lp-eq-sc', -top > 60 || (tgt !== window && y - r.offsetTop > 60));
        if (formSec) { const b = formSec.getBoundingClientRect(); r.classList.toggle('lp-eq-form', b.top < window.innerHeight * 0.7 && b.bottom > window.innerHeight * 0.3); }
      };
      tgt.addEventListener('scroll', onSc, { passive: true }); if (tgt !== window) window.addEventListener('scroll', onSc, { passive: true }); onSc(); /* ページ単体の表示（窓のスクロール）でも効くように */
      /* 文字の出現をスクロール位置に連動（時間では出さない）。進めば出て、止まればそこで止まり、戻せば戻る。ぼかし・英字の1文字ずつも同じ */
      r.classList.add('lq-scroll'); this.cl.push(() => r.classList.remove('lq-scroll'));
      const txt = () => Array.from(r.querySelectorAll('.lp-sec .m6-f, .lp-sec .lq-split, .gs-cta .m6-f')).filter((e) => !e.closest('.lp-hero3, .gs-header, .gs-floatbar'));
      let tEls = txt(); let rq = 0; let tCount = 0;
      const tick = () => {
        rq = 0; const vh = window.innerHeight;
        if (++tCount % 30 === 0) tEls = txt();
        tEls.forEach((e) => {
          const b = e.getBoundingClientRect(); if (!b.height && !b.width) return;
          const p = Math.max(0, Math.min(1, (vh * 0.98 - b.top) / (vh * 0.3)));
          if (e.classList.contains('lq-split')) {
            const cs = e.querySelectorAll('.lq-c'); const n = cs.length; const k = n > 1 ? Math.min(0.06, 0.55 / (n - 1)) : 0; const span = 1 - k * (n - 1);
            cs.forEach((c, i) => { const q = Math.max(0, Math.min(1, (p - k * i) / span)); c.style.setProperty('--cp', q.toFixed(3)); });
          } else e.style.setProperty('--sp', p.toFixed(3));
        });
      };
      const kick = () => { if (!rq) rq = requestAnimationFrame(tick); };
      tgt.addEventListener('scroll', kick, { passive: true }); if (tgt !== window) window.addEventListener('scroll', kick, { passive: true }); window.addEventListener('resize', kick);
      const tIv = setInterval(kick, 400); kick();
      this.cl.push(() => { tgt.removeEventListener('scroll', kick); window.removeEventListener('scroll', kick); window.removeEventListener('resize', kick); clearInterval(tIv); cancelAnimationFrame(rq); tEls.forEach((e) => { e.style.removeProperty('--sp'); e.querySelectorAll('.lq-c').forEach((c) => c.style.removeProperty('--cp')); }); });
                                                      this.lpLux(); /* LP(10万)：LPらしい世界水準の作り（lq3） */
      const onNav = (ev) => { const a = ev.target.closest('.lq-nav a, .lq-ftnav a, .lq-ftbtn, .lq-backtop'); if (!a) return; const t = r.querySelector(a.dataset.to); if (t) t.scrollIntoView({ behavior: 'smooth', block: 'start' }); };
      r.addEventListener('click', onNav);
      this.cl.push(() => { tgt.removeEventListener('scroll', onSc); window.removeEventListener('scroll', onSc); r.removeEventListener('click', onNav); });
    }
    lpLux() {
      /* LP(10万)：LPらしい世界水準の作り。明るい紙色の地に角丸のパネル、太い和文ゴシック＋Inter Tight、差し色はお客さんのメイン色。
         主役＝余白つきの写真カードがスクロールで全面に広がるヒーロー。補助＝紹介文の文字の濃さ・強みカードの重なり・数字のカウントアップ・流れの進捗線（すべてスクロール位置に連動、止まれば止まる） */
      const r = this.root; r.classList.add('lq3');
      const made = []; const undo = [];
      const esc = (t) => String(t).replace(/[<>&"]/g, (c) => ({ '<': '&lt;', '>': '&gt;', '&': '&amp;', '"': '&quot;' }[c]));
      const mk = (tag, cls, html) => { const e = document.createElement(tag); e.className = cls; if (html != null) e.innerHTML = html; made.push(e); return e; };
      const name = ((r.querySelector('.gs-logo > span:last-child') || {}).textContent || '').trim();
      const tel = ((r.querySelector('.gs-telink, .gs-fb-tel, .gs-cta-tel') || {}).textContent || '').trim();
      const telHref = 'tel:' + tel.replace(/[^\d+]/g, '');
      const calm = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
      /* 差し色：お客さんのメイン色（白・淡色・真っ黒なら朱） */
      const hex = (getComputedStyle(r).getPropertyValue('--gs-main') || '').trim();
      const lum = (h) => { const m = /^#?([0-9a-f]{6})$/i.exec(h); if (!m) return -1; const n = parseInt(m[1], 16); const c = [(n >> 16) & 255, (n >> 8) & 255, n & 255].map((v) => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); }); return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]; };
      const L = lum(hex); r.style.setProperty('--y-ac', (L > 0.025 && L < 0.42) ? hex : '#e2532c');
      undo.push(() => r.style.removeProperty('--y-ac'));
      /* ヒーロー：写真カードを固定の1画面（.lq3-pin）に入れる */
      const hero = r.querySelector('.lp-hero3'); let pin = null;
      if (hero) {
        pin = mk('div', 'lq3-pin'); Array.from(hero.childNodes).forEach((n) => pin.appendChild(n)); hero.appendChild(pin);
        undo.push(() => { if (!pin) return; Array.from(pin.childNodes).forEach((n) => hero.insertBefore(n, pin)); pin.remove(); });
        const inn = hero.querySelector('.lp-hero3-in .lp-btns');
        if (inn && tel) { const t = mk('a', 'lq3-htel', esc(tel)); t.href = telHref; inn.appendChild(t); }
      }
      /* 章見出し：(01) の番号 */
      let no = 0;
      r.querySelectorAll('.lp-sec .lp-h').forEach((h) => {
        if (!h.querySelector('.lp-h-en, .lp-h-jp')) return;
        no += 1; const n = mk('i', 'lq3-no', '(' + String(no).padStart(2, '0') + ')'); const en = h.querySelector('.lp-h-en');
        if (en) en.after(n); else h.insertBefore(n, h.firstChild);
      });
      /* お店について：大きな紹介文を1文字ずつ（スクロールで濃くなる）＋申し込みへの導線 */
      const ab = r.querySelector('.lp-about3'); const words = [];
      const big = ab && ab.querySelector('.lp-about-c');
      if (big && !calm) {
        const tw = document.createTreeWalker(big, NodeFilter.SHOW_TEXT); const nodes = []; while (tw.nextNode()) nodes.push(tw.currentNode);
        nodes.forEach((nd) => {
          const f = document.createDocumentFragment(); const orig = nd;
          Array.from(nd.textContent).forEach((ch) => { const s = document.createElement('span'); s.className = 'lq3-w'; s.textContent = ch; s.style.setProperty('--k', String(words.length)); f.appendChild(s); words.push(s); });
          const box = document.createElement('span'); box.className = 'lq3-wbox'; box.appendChild(f); nd.replaceWith(box);
          undo.push(() => { if (box.isConnected) box.replaceWith(orig); });
        });
        big.classList.add('lq3-split'); undo.push(() => big.classList.remove('lq3-split'));
      }
      if (ab) { const m = ab.querySelector('.lp-edi-m'); if (m) { const go = mk('a', 'lq3-go', '<span>ご予約・お問い合わせ</span>'); go.href = 'javascript:void(0)'; go.dataset.to = '.lp-contactsec'; m.appendChild(go); } }
      /* 強み：01・02 の番号 */
      const feats = Array.from(r.querySelectorAll('.lp-pillars .gs-card.lq-feat'));
      feats.forEach((c, i) => { const k = mk('b', 'lq3-fno', String(i + 1).padStart(2, '0')); k.setAttribute('aria-hidden', 'true'); c.insertBefore(k, c.querySelector('h4')); });
      /* 数字：カウントアップ（画面に入った時に一度だけ、時間で進む） */
      const nums = Array.from(r.querySelectorAll('.lp-numsec3 .lp-num b')).map((b) => {
        const t = b.textContent; const m = /^([\d,]+(?:\.\d+)?)(.*)$/.exec(t.trim()); if (!m) return null;
        const v = parseFloat(m[1].replace(/,/g, '')); const dec = (m[1].split('.')[1] || '').length; const comma = m[1].indexOf(',') >= 0;
        b.innerHTML = '<span class="lq3-n">' + esc(m[1]) + '</span><small class="lq3-u">' + esc(m[2]) + '</small>';
        undo.push(() => { b.textContent = t; });
        b.style.setProperty('--nc', String(m[1].length + (m[2].trim() ? 0.5 : 0))); undo.push(() => b.style.removeProperty('--nc'));
        return { b, n: b.querySelector('.lq3-n'), v, dec, comma, last: -1 };
      }).filter(Boolean);
      const fmt = (o, x) => { let s = x.toFixed(o.dec); if (o.comma) s = s.replace(/\B(?=(\d{3})+(?!\d))/g, ','); return s; };
      let numGo = 0; let numRaf = 0; if (!calm) nums.forEach((o) => { const w = o.n.getBoundingClientRect().width; const t = o.n.textContent; const fz = parseFloat(getComputedStyle(o.n).fontSize) || 0; o.n.style.minWidth = (w > 0 && fz > 0) ? ((w + 1) / fz).toFixed(3) + 'em' : 'calc(' + (t.replace(/\D/g, '').length) + 'ch + ' + (t.replace(/\d/g, '').length * 0.32).toFixed(2) + 'em)'; o.n.classList.add('lq3-nw'); o.n.textContent = fmt(o, 0); });
      /* フォーム：段階表示（1 入力・2 確認・3 完了） */
      const form = r.querySelector('.lp-contactsec .lp-form');
      if (form) form.insertBefore(mk('ol', 'lq3-steps', '<li class="on"><b>1</b>入力</li><li><b>2</b>確認</li><li><b>3</b>完了</li>'), form.firstChild);
      /* お問い合わせ：大きな電話番号 */
      const cs = r.querySelector('.lp-contactsec');
      if (cs && tel) { const hd = cs.querySelector('.lp-h'); const t = mk('div', 'lq3-tel', '<small>お電話でのご予約・お問い合わせ</small><a href="' + esc(telHref) + '">' + esc(tel) + '</a>'); if (hd) hd.after(t); }
      /* フッター：画面幅いっぱいの店名 */
      const ft = r.querySelector('.gs-footer');
      let markCs = []; if (ft && name) { const g = mk('p', 'lq3-mark', Array.from(name).map((c, i) => '<span style="--i:' + i + '">' + (c === ' ' ? '&nbsp;' : esc(c)) + '</span>').join('')); g.setAttribute('aria-hidden', 'true'); g.style.setProperty('--n', String(Math.max(3, Array.from(name).length))); ft.appendChild(g); markCs = Array.from(g.children); }
      /* 背景の写真：既存の写真（11枚）を背景・飾りとして使い回す（写真の枠は増やさない） */
      const imgs = Array.from(r.querySelectorAll('.gs-photo img')).map((i) => i.currentSrc || i.getAttribute('src') || '').filter(Boolean);
      const pick = (q, k) => { const im = r.querySelector(q); const u = im ? (im.currentSrc || im.getAttribute('src') || '') : ''; return u || (imgs.length ? imgs[k % imgs.length] : ''); };
      const cssUrl = (u) => 'url("' + String(u).replace(/["\\\n]/g, '') + '")';
      const setBg = (el, u) => { if (!el || !u) return; el.style.setProperty('--lq3-bg', cssUrl(u)); el.classList.add('lq3-hasbg'); undo.push(() => { el.style.removeProperty('--lq3-bg'); el.classList.remove('lq3-hasbg'); }); };
      const numSec = r.querySelector('.lp-numsec3'); const ctaP = r.querySelector('.gs-cta'); const contact = r.querySelector('.lp-contactsec');
      if (imgs.length) {
        setBg(numSec, pick('.lp-gallery3 .lp-plate:nth-child(2) .gs-photo img', 3));
        setBg(ctaP, pick('.lp-hero3 .gs-photo img', 0));
        setBg(contact, pick('.lq-menu-ph .gs-photo img', 5));
      }
      /* お店について：写真2枚が奥行きをつけて浮かぶ（飾り） */
      const floats = [];
      if (ab && imgs.length > 2) {
        const fl = mk('div', 'lq3-float'); fl.setAttribute('aria-hidden', 'true');
        [pick('.lp-gallery3 .lp-plate:nth-child(3) .gs-photo img', 7), pick('.lp-row3 .gs-photo:nth-child(2) img', 9)].forEach((u, i) => { const e = document.createElement('i'); e.className = 'lq3-fi lq3-fi' + i; e.style.backgroundImage = cssUrl(u); fl.appendChild(e); floats.push(e); });
        ab.appendChild(fl);
      }
      /* ヒーローの下：店名とキャッチが左右逆に流れる大きな帯（時間で一定に流れる。縦スクロールには連動しない） */
      let marq = null;
      if (hero && name) {
        const ct = ((r.querySelector('.lp-catch3') || {}).textContent || '').trim();
        const unit = '<span>' + esc(name) + '</span><b></b><span>' + esc(ct || name) + '</span><b></b>';
        marq = mk('div', 'lq3-marq', '<div class="lq3-mrow">' + unit.repeat(6) + '</div><div class="lq3-mrow lq3-mo">' + unit.repeat(6) + '</div>');
        marq.setAttribute('aria-hidden', 'true'); hero.after(marq);
        if (pin) { const cue = mk('span', 'lq3-cue', 'Scroll'); cue.setAttribute('aria-hidden', 'true'); pin.appendChild(cue); }
      }
      /* 写真が窓のように開いて現れる */
      const revs = Array.from(r.querySelectorAll('.lp-sec .gs-photo, .lp-row3 .gs-photo, .lq-menu-ph .gs-photo')).filter((e) => !e.closest('.lp-hero3'));
      revs.forEach((e) => e.classList.add('lq3-rv')); undo.push(() => revs.forEach((e) => { e.classList.remove('lq3-rv'); e.style.removeProperty('--rv'); }));
      /* 流れの4枚：順番にせり上がる */
      const stepEls = Array.from(r.querySelectorAll('.lp-flow3 .gs-step')); stepEls.forEach((e, i) => e.style.setProperty('--i', String(i)));
      undo.push(() => { stepEls.forEach((e) => e.style.removeProperty('--i')); const s2 = r.querySelector('.lp-flow3 .gs-steps'); if (s2) s2.classList.remove('lq3-on'); });
      /* ボタンがカーソルに吸い寄せられる・黒いパネルで光が追いかける（PCのみ） */
      const fine = window.matchMedia && window.matchMedia('(hover: hover) and (pointer: fine)').matches;
      const MAG = '.gs-btn, .lq3-go, .gs-fb-main, .gs-cta-tel, .lq3-htel, .gs-header .gs-tel, .lq-ftbtn';
      let magEl = null;
      const onMove = (ev) => {
        if (!fine || calm || !ev.target.closest) return;
        const b = ev.target.closest(MAG); if (b !== magEl) { if (magEl) magEl.style.removeProperty('translate'); magEl = b; }
        if (b) { const q = b.getBoundingClientRect(); b.style.translate = ((ev.clientX - q.left - q.width / 2) * 0.18).toFixed(1) + 'px ' + ((ev.clientY - q.top - q.height / 2) * 0.28).toFixed(1) + 'px'; }
        const pn = ev.target.closest('.lp-contactsec, .gs-cta'); if (pn) { const q = pn.getBoundingClientRect(); pn.style.setProperty('--mx', (ev.clientX - q.left).toFixed(0) + 'px'); pn.style.setProperty('--my', (ev.clientY - q.top).toFixed(0) + 'px'); }
      };
      const onLeave = () => { if (magEl) { magEl.style.removeProperty('translate'); magEl = null; } };
      r.addEventListener('pointermove', onMove, { passive: true }); r.addEventListener('pointerleave', onLeave);
      undo.push(() => { r.removeEventListener('pointermove', onMove); r.removeEventListener('pointerleave', onLeave); onLeave(); });
      const hdr0 = r.querySelector('.gs-header');
      /* 上のバー：最初は透過。バーが画面の上に抜けたら、右上のハンバーガー1つにまとめる（開くと章の一覧・電話・申し込み）。ボタンは高さ0の追従枠に入れて、ページの並びを動かさない */
      const hb = hdr0 ? mk('button', 'lq3-hb', '<span></span><span></span><span></span>') : null; let menu = null;
      const setOpen = (on) => { if (!hb) return; r.classList.toggle('lq3-mopen', !!on); hb.setAttribute('aria-expanded', on ? 'true' : 'false'); hb.setAttribute('aria-label', on ? 'メニューを閉じる' : 'メニューを開く'); if (menu) menu.setAttribute('aria-hidden', on ? 'false' : 'true'); };
      if (hb) {
        hb.type = 'button'; hb.setAttribute('aria-controls', 'lq3-menu');
        const secs = Array.from(r.querySelectorAll('.lp-sec')).filter((sec) => sec.querySelector('.lp-h-jp') && !sec.closest('.lp-hero3'));
        const rows = secs.map((sec, i) => {
          const jp = (sec.querySelector('.lp-h-jp').textContent || '').replace(/\s+/g, ' ').trim();
          const en = ((sec.querySelector('.lp-h-en') || {}).textContent || '').replace(/\s+/g, '').trim();
          return '<a href="javascript:void(0)" data-m="' + i + '"><i>' + String(i + 1).padStart(2, '0') + '</i><b>' + esc(jp) + '</b>' + (en ? '<small>' + esc(en) + '</small>' : '') + '</a>';
        }).join('');
        menu = mk('nav', 'lq3-menu', '<p class="lq3-mh">MENU</p><div class="lq3-ml">' + rows + '</div><div class="lq3-mb">' + (tel ? '<a class="lq3-mtel" href="' + esc(telHref) + '">' + esc(tel) + '</a>' : '') + '<a class="lq3-mcta" href="javascript:void(0)" data-m="cta">ご予約・お問い合わせ</a></div>');
        menu.id = 'lq3-menu'; menu.setAttribute('aria-label', 'ページ内メニュー');
        const bar = mk('div', 'lq3-bar'); bar.appendChild(hb); bar.appendChild(menu); r.insertBefore(bar, r.firstChild); setOpen(false);
        const onMenu = (ev) => {
          if (ev.target.closest('.lq3-hb')) { setOpen(!r.classList.contains('lq3-mopen')); return; }
          const a = ev.target.closest('.lq3-menu a[data-m]');
          if (a) { const m = a.dataset.m; const t = m === 'cta' ? r.querySelector('.lp-contactsec') : secs[+m]; setOpen(false); if (t) t.scrollIntoView({ behavior: calm ? 'auto' : 'smooth', block: 'start' }); return; }
          if (r.classList.contains('lq3-mopen') && !ev.target.closest('.lq3-menu')) setOpen(false);
        };
        const onKey = (ev) => { if (ev.key === 'Escape' && r.classList.contains('lq3-mopen')) { ev.stopImmediatePropagation(); ev.preventDefault(); setOpen(false); hb.focus(); } };
        r.addEventListener('click', onMenu); window.addEventListener('keydown', onKey, true);
        undo.push(() => { r.removeEventListener('click', onMenu); window.removeEventListener('keydown', onKey, true); r.classList.remove('lq3-mopen'); });
      }
      /* 地図の枠：文字を白い札にまとめる（地図らしい模様の上でも読める） */
      const mapfb = r.querySelector('.lp-infosec .lp-mapfb');
      if (mapfb && !mapfb.querySelector('.lq3-mapl')) { const l = document.createElement('span'); l.className = 'lq3-mapl'; while (mapfb.firstChild) l.appendChild(mapfb.firstChild); mapfb.appendChild(l); undo.push(() => { while (l.firstChild) mapfb.insertBefore(l.firstChild, l); l.remove(); }); }
      /* フッターのSNS：名前からアイコンの種類を決める（Instagram・X・Facebook・LINE・YouTube・TikTok、その他は地球マーク） */
      const snsMap = [[/instagram|インスタ/i, 'ig'], [/^(x|twitter|ツイッター)$/i, 'x'], [/facebook|フェイスブック/i, 'fb'], [/line/i, 'line'], [/youtube|ユーチューブ/i, 'yt'], [/tiktok|ティックトック/i, 'tt']];
      const snsA = Array.from(r.querySelectorAll('.gs-footer .gs-sns a'));
      snsA.forEach((a) => { const t = (a.textContent || '').trim(); const hit = snsMap.find((m) => m[0].test(t)); a.classList.add('lq3-s-' + (hit ? hit[1] : 'web')); });
      undo.push(() => snsA.forEach((a) => a.className = a.className.replace(/\s*lq3-s-\w+/g, '')));
      /* 文字の出現：見出し・本文は、画面に入った所で一度だけ、下から自然に浮き上がって出る（時間で最後まで出し切る）。止めた位置で薄いまま残らない */
      const TSEL = '.lp-sec .lp-h-en, .lp-sec .lq3-no, .lp-sec .lp-h-jp, .lp-sec p, .lp-sec h4, .lp-sec summary, .lp-sec dl, .lp-sec .lp-mi, .lp-sec .lq3-tel, .lp-sec .lq3-steps, .gs-cta h2, .gs-cta h3, .gs-cta p, .gs-cta .gs-cta-btns';
      let tx = calm ? [] : Array.from(r.querySelectorAll(TSEL)).filter((e) => !e.closest('.lp-hero3, .gs-header, .lq3-bar, .gs-floatbar, .lp-flow3 .gs-step, .lp-field, .lp-about-c, .lp-numsec3 .lp-num'));
      tx = tx.filter((e) => !tx.some((o) => o !== e && o.contains(e)));
      tx.forEach((e) => e.classList.add('lq3-t'));
      const txAll = tx.slice(); undo.push(() => txAll.forEach((e) => { e.classList.remove('lq3-t', 'lq3-on', 'lq3-now'); e.style.removeProperty('--d'); }));
      if (big) undo.push(() => big.classList.remove('lq3-on'));
      /* スクロールの基準（モーダル内のスクロール領域／ページ単体なら窓） */
      let sc = r; while (sc && sc !== document.body && sc !== document.documentElement) { const o = getComputedStyle(sc).overflowY; if (/(auto|scroll)/.test(o) && sc.scrollHeight > sc.clientHeight + 4) break; sc = sc.parentElement; }
      const win = !sc || sc === document.body || sc === document.documentElement;
      const vp = () => { if (win || !sc.isConnected || !sc.contains(r) || sc.clientHeight < 120) return { top: 0, h: window.innerHeight }; const b = sc.getBoundingClientRect(); const top = Math.max(0, b.top); return { top, h: Math.max(200, Math.min(window.innerHeight, b.bottom) - top) }; };
      const hdr = r.querySelector('.gs-header');
      const steps = r.querySelector('.lp-flow3 .gs-steps');
      const cl = (x) => Math.max(0, Math.min(1, x)); const ease = (x) => x * x * (3 - 2 * x);
      let rq = 0; let off0 = -1; let marqW = 0;
      const tick = () => {
        rq = 0; const v = vp();
        r.style.setProperty('--lq-vh', v.h + 'px'); r.style.setProperty('--y-vw', (r.clientWidth / 100).toFixed(2) + 'px');
        const inSc = !(win || !sc.isConnected || !sc.contains(r) || sc.clientHeight < 120);
        if (inSc && off0 < 0) off0 = Math.round(Math.max(0, Math.min(v.h * 0.3, r.getBoundingClientRect().top - v.top + (sc.scrollTop || 0))));
        r.style.setProperty('--lq-off', (inSc ? Math.max(0, off0) : 0) + 'px');
        if (hdr) r.style.setProperty('--lq-hh', Math.round(hdr.getBoundingClientRect().height) + 'px');
        if (hb) { const hb2 = hdr ? hdr.getBoundingClientRect().bottom < v.top + 2 : true; r.classList.toggle('lq3-hbon', hb2); if (!hb2 && r.classList.contains('lq3-mopen')) setOpen(false); }
        if (hero) { const b = hero.getBoundingClientRect(); const run = Math.max(1, b.height - v.h); const p = calm ? 1 : cl((v.top - b.top) / run); hero.style.setProperty('--hp', ease(cl(p / 0.72)).toFixed(4)); hero.style.setProperty('--hq', cl((p - 0.6) / 0.25).toFixed(3)); r.classList.toggle('lq3-inhero', b.bottom - v.top > v.h * 0.55); }
        if (words.length && !big.classList.contains('lq3-on')) { const b = big.getBoundingClientRect(); if (b.top < v.top + v.h * 0.82 || b.bottom < v.top) big.classList.add('lq3-on'); }
        feats.forEach((c, i) => { const nx = feats[i + 1]; let q = 0; if (nx && !calm) { const a = c.getBoundingClientRect(); const bn = nx.getBoundingClientRect(); q = cl(1 - (bn.top - a.top) / Math.max(1, a.height)); } c.style.setProperty('--ks', (1 - 0.06 * q).toFixed(4)); c.style.setProperty('--kd', q.toFixed(3)); });
        if (!numGo && nums.length) { const b = nums[0].b.getBoundingClientRect(); if (calm) { numGo = 1; nums.forEach((o) => { o.n.textContent = fmt(o, o.v); }); } else if (b.top < v.top + v.h * 0.9 && b.bottom > v.top) { numGo = 1; const t0 = performance.now(); const run = (t) => { const k = cl((t - t0) / 1600); const e = 1 - Math.pow(1 - k, 3); nums.forEach((o) => { o.n.textContent = fmt(o, o.v * e); }); if (k < 1) numRaf = requestAnimationFrame(run); }; numRaf = requestAnimationFrame(run); } }
        revs.forEach((e) => { const b = e.getBoundingClientRect(); if (b.bottom < v.top - 50 || b.top > v.top + v.h + 50) return; e.style.setProperty('--rv', (calm ? 1 : ease(cl((v.top + v.h - b.top) / (v.h * 0.55)))).toFixed(3)); });
        if (marq) { const b = marq.getBoundingClientRect(); marq.classList.toggle('lq3-off', b.bottom < v.top - 40 || b.top > v.top + v.h + 40); const mw = Math.round(b.width); if (mw && mw !== marqW) { marqW = mw; const sm = mw < 761; Array.from(marq.children).forEach((row, i) => { const half = row.scrollWidth / 2; if (half > 0) row.style.animationDuration = (half / ((sm ? 30 : 46) - i * 6)).toFixed(1) + 's'; }); } }
        if (ft) { const b = ft.getBoundingClientRect(); r.classList.toggle('lq3-infoot', b.top < v.top + v.h * 0.82); }
        if (numSec) { const b = numSec.getBoundingClientRect(); numSec.style.setProperty('--npy', (calm ? 0 : ((b.top + b.height / 2) - (v.top + v.h / 2)) * -0.18).toFixed(1) + 'px'); }
        if (ctaP) { const b = ctaP.getBoundingClientRect(); ctaP.style.setProperty('--cz', (calm ? 1 : ease(cl((v.top + v.h - b.top) / (v.h + b.height * 0.5)))).toFixed(3)); }
        floats.forEach((e, i) => { const b = ab.getBoundingClientRect(); const c = (b.top + b.height / 2) - (v.top + v.h / 2); e.style.translate = '0 ' + (calm ? 0 : c * (i ? -0.22 : -0.1)).toFixed(1) + 'px'; });
        if (markCs.length) { const g = markCs[0].parentElement; if (!g.classList.contains('lq3-on')) { const b = g.getBoundingClientRect(); if (calm || b.top < v.top + v.h * 0.96) g.classList.add('lq3-on'); } }
        if (tx.length) { let k = 0; tx = tx.filter((e) => { const b = e.getBoundingClientRect(); if (!b.width && !b.height) { e.classList.add('lq3-on', 'lq3-now'); return false; } if (b.bottom < v.top) { e.classList.add('lq3-on', 'lq3-now'); return false; } if (b.top < v.top + v.h * 0.93) { e.style.setProperty('--d', (Math.min(k, 6) * 0.07).toFixed(2) + 's'); k += 1; e.classList.add('lq3-on'); return false; } return true; }); }
        if (steps && !steps.classList.contains('lq3-on')) { const b = steps.getBoundingClientRect(); if (calm || b.top < v.top + v.h * 0.82) steps.classList.add('lq3-on'); }
      };
      const kick = () => { if (!rq) rq = requestAnimationFrame(tick); };
      const tgt = win ? window : sc;
      tgt.addEventListener('scroll', kick, { passive: true }); if (tgt !== window) window.addEventListener('scroll', kick, { passive: true });
      window.addEventListener('resize', kick); const iv = setInterval(kick, 500); tick();
      const onGo = (ev) => { const a = ev.target.closest('.lq3-go'); if (!a) return; const t = r.querySelector(a.dataset.to); if (t) t.scrollIntoView({ behavior: calm ? 'auto' : 'smooth', block: 'start' }); };
      r.addEventListener('click', onGo);
      this.cl.push(() => {
        tgt.removeEventListener('scroll', kick); window.removeEventListener('scroll', kick); window.removeEventListener('resize', kick); clearInterval(iv); cancelAnimationFrame(rq); cancelAnimationFrame(numRaf);
        r.removeEventListener('click', onGo); made.forEach((e) => { if (e !== pin) e.remove(); }); undo.reverse().forEach((f) => f()); r.classList.remove('lq3', 'lq3-inhero', 'lq3-infoot', 'lq3-mopen', 'lq3-hbon');
        ['--lq-vh', '--lq-hh', '--lq-off', '--y-vw'].forEach((p) => r.style.removeProperty(p));
      });
    }
    prog(el) {
      const rc = el.getBoundingClientRect(); const vh = window.innerHeight;
      return clamp(-rc.top / Math.max(1, rc.height - vh), 0, 1);
    }
    tick() {
      const s = this.split;
      if (s) {
        const p = this.prog(s.wrap);
        const idx = Math.min(s.n - 1, Math.floor(p * s.n * 0.999));
        const pi = s.phs.length ? idx % s.phs.length : 0; const loopd = idx >= s.phs.length;
        s.phs.forEach((e, i) => { e.classList.toggle('on', i === pi); e.classList.toggle('past', loopd ? i !== pi : i < pi); });
        s.whys.forEach((e, i) => e.classList.toggle('on', i === idx));
        s.bar.style.setProperty('--p', p.toFixed(4));
        /* 和モダン10万：紙の右下の角をつまんでめくる「角折り」。斜めの折り目で角が折り返され、裏（和紙）が見え、折り目の下に影が落ち、
           スクロールに合わせて折り目が左上へ進んで下の写真が現れる。写真の画素は使わず、写真の切り抜き形と紙の要素の位置だけを動かすので、どの表示でも確実に動く。 */
        if (s.flip === undefined) {
          s.flip = (this.root.classList.contains('gnb-warm') || this.root.classList.contains('gworld')) && s.phs.length > 1; /* 世界観10万も同じ角折りを使う */
          if (s.flip) {
            const host = s.phs[0].parentElement; s.wrap.classList.add('w6-fold');
            const mk = (c, par) => { const d = document.createElement('div'); d.className = c; d.setAttribute('aria-hidden', 'true'); (par || host).appendChild(d); return d; };
            /* 和モダン10万：写真の面が画面に留まっている間にスクロール量でめくる。勢いよくスクロールしても通り過ぎないよう、
               「壱が出た所・弐が出た所・参が出た所」に止まり位置（スクロールスナップ、通過禁止）を置き、そこで一度スクロールが止まる */
            if (this.root.classList.contains('gnb-warm')) {
              const stops = [0.15, 1.25, 2.45].map((xv) => { const d = document.createElement('i'); d.className = 'w6-snap'; d.setAttribute('aria-hidden', 'true'); d.dataset.x = xv; s.wrap.appendChild(d); return d; });
              const place = () => { const H = s.wrap.offsetHeight, vh = window.innerHeight; stops.forEach((d) => { d.style.top = Math.round(Number(d.dataset.x) / s.n * Math.max(0, H - vh)) + 'px'; }); };
              place(); window.addEventListener('resize', place);
              const html = document.documentElement; html.classList.add('w6-snapon'); const ov = document.querySelector('.smp-gen-overlay'); if (ov) ov.classList.add('w6-snapon');
              this.cl.push(() => { window.removeEventListener('resize', place); stops.forEach((d) => d.remove()); html.classList.remove('w6-snapon'); if (ov) ov.classList.remove('w6-snapon'); });
            }
            s.fBand = mk('w6-fband'); s.fSh2 = mk('w6-fsh w6-fsh2'); s.fSh = mk('w6-fsh'); s.fWrap = mk('w6-fwrap'); s.fFlap = mk('w6-fflap', s.fWrap); s.fPaper = mk('w6-fpaper', s.fFlap); s.fEdge = mk('w6-fedge', s.fFlap);
            this.cl.push(() => { [s.fBand, s.fSh, s.fSh2, s.fWrap].forEach((d) => d.remove()); s.wrap.classList.remove('w6-fold'); s.phs.forEach((e) => { e.style.removeProperty('clip-path'); e.style.removeProperty('visibility'); e.style.removeProperty('z-index'); }); });
          }
        }
        if (s.flip) {
          /* ページ側の overflow 指定などで sticky が効かない表示でも、写真の面を画面に留める */
          const pin = s.wrap.querySelector('.m6-split-pin');
          if (pin) { const wr = s.wrap.getBoundingClientRect(); const vh2 = window.innerHeight; const want = clamp(-wr.top, 0, Math.max(0, wr.height - vh2));
            if (false && !s.pinJs && want > 30 && want < wr.height - vh2 - 30) { const pr = pin.getBoundingClientRect(); if (Math.abs(pr.top) > 4) { s.pinJs = true; pin.classList.add('w6-pinjs'); this.cl.push(() => { pin.classList.remove('w6-pinjs'); pin.style.removeProperty('transform'); }); } }
            if (s.pinJs) pin.style.transform = 'translate3d(0,' + want.toFixed(1) + 'px,0)'; }
          /* スクロールの1回ごとの段差をならすため、表示するめくれ位置をスクロール位置へ毎フレーム少しずつ寄せる（止まればすぐ止まり、戻せば戻る） */
          const N = s.phs.length; const xt = p * s.n;
          if (s.fx === undefined || Math.abs(xt - s.fx) > 1.5) s.fx = xt; else { s.fx += (xt - s.fx) * 0.24; if (Math.abs(xt - s.fx) < 0.0005) s.fx = xt; }
          let x = s.fx; let pi = 0, pk = 0;
          if (s.sw) { const g = clamp(s.sw.g, 0, N - 1); pi = Math.min(N - 1, Math.floor(g)); pk = g - pi; if (pi >= N - 1) { pi = N - 1; pk = 0; } x = g + 0.5; }
          else for (let i = 0; i < N - 1; i++) { const f = clamp((x - (i + 0.4)) / 0.7, 0, 1); if (f >= 1) pi = i + 1; else { if (f > 0) { pi = i; pk = f; } break; } }
          /* 強みの言葉（壱・弐・参）も、スクロール位置に合わせて濃さとぼかしが連続して変わる */
          const wq = this.root.classList.contains('gworld'); /* 世界観：言葉は切り替わる境目の近くだけで入れ替わり、それ以外はくっきり止まる */ s.whys.forEach((e, i) => { let dd = x - (i + 0.5); if (wq && ((i === s.whys.length - 1 && dd > 0) || (i === 0 && dd < 0))) dd = 0; /* 最初と最後の言葉は区間の端でもくっきり */ const o = wq ? (Math.abs(dd) <= 0.5 ? 1 : 0) /* 世界観：言葉はぼかさず、境目でくっきり入れ替える（止まった時にぼやけた文字を残さない） */ : clamp(1.6 - 2.4 * Math.abs(x - (i + 0.5)), 0, 1); const k2 = Math.round(o * 1000) / 1000; if (e._w6q === k2) return; e._w6q = k2; e.style.setProperty('opacity', String(k2), 'important'); e.style.setProperty('filter', (k2 >= 1 || wq) ? 'none' : 'blur(' + ((1 - k2) * 8).toFixed(2) + 'px)', 'important'); });
          const host = s.phs[0].parentElement; const W = host.clientWidth, H = host.clientHeight;
          const key = pi + ':' + pk.toFixed(4) + ':' + W + 'x' + H;
          if (s.fKey !== key) {
            s.fKey = key;
            s.phs.forEach((e, i) => { const vis = i === pi || (pk > 0 && i === pi + 1); e.style.visibility = vis ? 'visible' : 'hidden'; e.style.zIndex = i === pi ? '3' : '2'; if (i !== pi) e.style.removeProperty('clip-path'); });
            const cur = s.phs[pi];
            if (!(pk > 0)) { cur.style.removeProperty('clip-path'); s.fWrap.style.display = 'none'; s.fBand.style.display = 'none'; s.fSh.style.display = 'none'; s.fSh2.style.display = 'none'; }
            else {
              const k = pk * pk * (3 - 2 * pk);
              const a = Math.atan2(H, W) + 0.28 * (1 - k) - 0.05; const dx = -Math.cos(a), dy = -Math.sin(a);
              const ext = W * Math.cos(a) + H * Math.sin(a); const L = k * (ext + 30);
              const sd = (P) => (P[0] - W) * dx + (P[1] - H) * dy;
              const cut = (poly, keepGE) => { const o = []; for (let j = 0; j < poly.length; j++) { const A = poly[j], B = poly[(j + 1) % poly.length]; const va = sd(A) - L, vb = sd(B) - L; const ia = keepGE ? va >= 0 : va < 0, ib = keepGE ? vb >= 0 : vb < 0; if (ia) o.push(A); if (ia !== ib) { const t = va / (va - vb); o.push([A[0] + (B[0] - A[0]) * t, A[1] + (B[1] - A[1]) * t]); } } return o; };
              const rect = [[0, 0], [W, 0], [W, H], [0, H]];
              const stay = cut(rect, true), fold = cut(rect, false);
              const flap = fold.map((P) => { const t = 2 * (L - sd(P)); return [P[0] + t * dx, P[1] + t * dy]; });
              const poly = (ps) => ps.length >= 3 ? 'polygon(' + ps.map((q) => q[0].toFixed(1) + 'px ' + q[1].toFixed(1) + 'px').join(',') + ')' : 'polygon(0 0,0 0,0 0)';
              cur.style.setProperty('clip-path', poly(stay), 'important');
              const Fx = W + L * dx, Fy = H + L * dy; const rot = Math.atan2(dx, -dy) * 180 / Math.PI; const D = Math.hypot(W, H) * 2.2;
              s.fWrap.style.display = 'block'; s.fFlap.style.clipPath = poly(flap);
              /* 折り返した紙の影：ぼかしフィルターは毎フレームの再計算が重いので、少しずらした同じ形を2枚重ねて柔らかい影にする */
              const ctr = flap.reduce((m, q) => [m[0] + q[0] / flap.length, m[1] + q[1] / flap.length], [0, 0]);
              const grow = (ps, sc, ox, oy) => ps.map((q) => [ctr[0] + (q[0] - ctr[0]) * sc + ox, ctr[1] + (q[1] - ctr[1]) * sc + oy]);
              const bnd = Math.sin(Math.PI * k);
              s.fSh.style.display = 'block'; s.fSh.style.clipPath = poly(grow(flap, 1.02, -4 - 5 * bnd, -3 - 4 * bnd));
              s.fSh2.style.display = 'block'; s.fSh2.style.clipPath = poly(grow(flap, 1.06, -9 - 12 * bnd, -7 - 9 * bnd));
              const bend = Math.sin(Math.PI * k);
              s.fPaper.style.transform = 'translate(' + (Fx - D / 2).toFixed(1) + 'px,' + (Fy - D).toFixed(1) + 'px) rotate(' + rot.toFixed(2) + 'deg)';
              s.fPaper.style.width = D + 'px'; s.fPaper.style.height = D + 'px'; s.fPaper.style.setProperty('--bend', bend.toFixed(3));
              s.fEdge.style.transform = s.fPaper.style.transform; s.fEdge.style.width = D + 'px'; s.fEdge.style.height = D + 'px';
              s.fWrap.style.setProperty('--sh', (10 + 26 * bend).toFixed(1) + 'px');
              s.fBand.style.display = 'block'; s.fBand.style.width = D + 'px'; s.fBand.style.height = (30 + 90 * bend).toFixed(1) + 'px';
              s.fBand.style.transform = 'translate(' + (Fx - D / 2).toFixed(1) + 'px,' + Fy.toFixed(1) + 'px) rotate(' + rot.toFixed(2) + 'deg)';
              s.fBand.style.opacity = (0.55 + 0.45 * bend).toFixed(3);
            }
          }
        }
      }
      if (this.x) {
        const p = this.prog(this.x.band);
        const e = p < 0.15 ? 0 : clamp((p - 0.15) / 0.7, 0, 1);
        this.x.band.style.setProperty('--p', (1 - Math.pow(1 - e, 2)).toFixed(4));
      }
      if (this.strip) {
        const rc = this.strip.sec.getBoundingClientRect(); const vh = window.innerHeight;
        const p = clamp((vh - rc.top) / (vh + rc.height), 0, 1);
        const over = Math.max(0, this.strip.m.scrollWidth - this.strip.sec.clientWidth * 0.9);
        this.strip.m.style.transform = `translate3d(${(-over * p).toFixed(1)}px,0,0)`;
      }
    }
    destroy() {
      if (this.dead) return; this.dead = true; cancelAnimationFrame(this.raf);
      this.cl.slice().reverse().forEach((fn) => { try { fn(); } catch (_) {} }); this.cl = [];
    }
  }
  function sync() {
    const ov = document.querySelector('.smp-gen-overlay');
    const closed = ov && ov.hasAttribute('hidden') && !(window.__w6Solo && window.__w6Solo());
    const site = !closed ? document.querySelector('.smp-gen-site.glv3:not(.cx3)') : null;
    if (!site) { if (ctl) { ctl.destroy(); ctl = null; } return; }
    if (ctl && ctl.root === site && !ctl.dead) return;
    if (ctl) ctl.destroy();
    ctl = new M6(site);
  }
  const mo = new MutationObserver(sync);
  const start = () => { mo.observe(document.body, { childList: true, subtree: true, attributes: true, attributeFilter: ['hidden'] }); sync(); };
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start); else start();
})();

