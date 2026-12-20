

/* 世界観10万（.gworld.glv3.gq）v3：章の見出しが行ごとに幕のように上がる／写真が拭き取るように現れる（中で視差）／
   背景の写真がゆっくり動く／序章の文章は画面に入ったら一文字ずつ灯る（時間で出し切る）／大きな英字が横に流れる／生成りの章が紙のように持ち上がる／
   雰囲気の章（主役）は窓の写真がスクロールで全面に開く／ヒーローの文字がスクロールで奥へ退く／
   横に流れる帯・大きな英字は縦スクロールに連動させず、一定の速さで横に流れるだけ／
   PCだけ：左端の章のしおり・ボタンが指先に寄る・メニュー名に触れると写真が浮かぶ・カーソルの輪。
   動きを減らす設定の時・JSが動かない時は、全部見えている状態（写真も開いた状態）のまま。 */
(() => {
  'use strict';
  const RM = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  const FINE = window.matchMedia && matchMedia('(hover: hover) and (pointer: fine)').matches;
  const raf = window.requestAnimationFrame ? (f) => requestAnimationFrame(f) : (f) => setTimeout(f, 16);
  const cl = (v) => Math.max(0, Math.min(1, v));
  const io = (p) => (p < 0.5 ? 4 * p * p * p : 1 - Math.pow(-2 * p + 2, 3) / 2);
  const RN = ['I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII'];
  const CT = ['Prologue', 'Philosophy', 'Atmosphere', 'Menu', 'Gallery', 'Visit', 'Q&A', 'Reservation'];
  /* 上のヘッダー：透過。写真を過ぎたら右上の丸いハンバーガーだけにまとめる。押すと全画面のメニューが開く（動きを減らす設定でも使える） */
  const NAV = [['why', 'II', 'Philosophy', '強み・こだわり'], ['menu', 'IV', 'Menu', 'メニュー・料金表'], ['gallery', 'V', 'Gallery', 'ギャラリー'], ['access', 'VI', 'Visit', '店舗情報・アクセス'], ['faq', 'VII', 'Q&amp;A', 'よくある質問'], ['contact', 'VIII', 'Reservation', 'ご予約・お問い合わせ']];
  const menu = (site) => {
    const hd = site.querySelector('.gw-header'); if (!hd || hd.querySelector('.gq-drawer')) return;
    const shop = ((hd.querySelector('.gw-logo-tx') || {}).textContent || '').trim();
    const himg = site.querySelector('.gq-hero img'); const hsrc = himg ? (himg.currentSrc || himg.src || '') : '';
    const ARW = '<svg class="gq-arw" viewBox="0 0 24 24" aria-hidden="true"><path d="M4 12h15M14 7l5 5-5 5"/></svg>';
    const dr = document.createElement('div'); dr.className = 'gq-drawer'; dr.id = 'gq-drawer-' + Math.random().toString(36).slice(2, 8);
    dr.setAttribute('role', 'dialog'); dr.setAttribute('aria-modal', 'true'); dr.setAttribute('aria-label', 'メニュー'); dr.setAttribute('aria-hidden', 'true');
    const esc = (t) => t.replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
    dr.innerHTML = (hsrc ? '<div class="gq-dr-bg" aria-hidden="true" style="background-image:url(&quot;' + esc(hsrc) + '&quot;)"></div>' : '')
      + '<div class="gq-dr-in"><p class="gq-dr-shop">' + esc(shop) + '</p><nav class="gq-dr-nav" aria-label="サイト内メニュー">'
      + NAV.map((n, i) => '<a href="#gw-s-' + n[0] + '" data-to="gw-s-' + n[0] + '" style="--i:' + i + '"><span class="gq-dr-n">' + n[1] + '</span><em>' + n[2] + '</em><span class="gq-dr-jp">' + n[3] + '</span></a>').join('')
      + '</nav><div class="gq-dr-foot"><p><em>Open</em>営業時間はお問い合わせください　<em>Closed</em>要確認</p><a class="gq-dr-tel" href="#">要確認</a>'
      + '<a class="gq-btn pri gq-dr-cta" href="#gw-s-contact" data-to="gw-s-contact"><span>ご予約・お問い合わせ</span>' + ARW + '</a></div></div>';
    hd.appendChild(dr);
    const btn = () => hd.querySelector('.m8-menu');
    let lockEl = null, lockPrev = '';
    const set = (open) => {
      const ov = site.closest('.smp-gen-overlay');
      const sc = (ov && getComputedStyle(ov).position === 'fixed') ? ov : document.documentElement;
      if (open) {
        const vh = sc === ov ? ov.clientHeight : window.innerHeight, top = Math.max(0, hd.getBoundingClientRect().top - (sc === ov ? ov.getBoundingClientRect().top : 0));
        dr.style.setProperty('--gq-dh', vh + 'px'); hd.style.setProperty('--gq-dt', (-top) + 'px'); hd.__dt = top;
        const bb = btn(); if (bb) { const r = bb.getBoundingClientRect(), hr = hd.getBoundingClientRect(); dr.style.setProperty('--gq-cx', Math.round(r.left + r.width / 2 - hr.left) + 'px'); dr.style.setProperty('--gq-cy', (site.classList.contains('gq-hdc') ? Math.round(r.top + r.height / 2 - hr.top + top) : 52) + 'px'); }
        if (!lockEl) { lockEl = sc; lockPrev = sc.style.overflow; sc.style.overflow = 'hidden'; }
      } else if (lockEl) { lockEl.style.overflow = lockPrev; lockEl = null; }
      site.classList.toggle('gq-mopen', open); dr.setAttribute('aria-hidden', open ? 'false' : 'true');
      const b = btn(); if (b) { b.setAttribute('aria-expanded', open ? 'true' : 'false'); b.setAttribute('aria-controls', dr.id); b.setAttribute('aria-label', open ? 'メニューを閉じる' : 'メニューを開く'); }
      if (open) { const a = dr.querySelector('.gq-dr-nav a'); if (a) setTimeout(() => { try { a.focus({ preventScroll: true }); } catch (e) {} }, 60); }
      else if (b && dr.contains(document.activeElement)) { try { b.focus({ preventScroll: true }); } catch (e) {} }
    };
    /* 元の「Menu」ボタン（共通コードが作る）を押した時は、フッターへ飛ぶ代わりにメニューを開閉する */
    site.addEventListener('click', (e) => {
      const b = e.target.closest && e.target.closest('.gw-header .m8-menu'); if (!b || !site.contains(b)) return;
      e.preventDefault(); e.stopPropagation(); set(!site.classList.contains('gq-mopen'));
    }, true);
    dr.addEventListener('click', (e) => {
      const a = e.target.closest('a[data-to]'); if (!a) return;
      e.preventDefault(); const t = site.querySelector('#' + a.dataset.to); set(false);
      if (t) {
        setTimeout(() => t.scrollIntoView({ behavior: RM ? 'auto' : 'smooth', block: 'start' }), RM ? 0 : 260);
        /* 途中で上の写真の読み込み等で位置がずれた時は、最後にぴったり合わせ直す */
        let moved = false; const mv = () => { moved = true; }; ['wheel', 'touchstart', 'keydown', 'pointerdown'].forEach((ev) => window.addEventListener(ev, mv, { capture: true, passive: true, once: true }));
        const fix = () => { if (moved) return; const ov2 = site.closest('.smp-gen-overlay'); const base = ov2 && getComputedStyle(ov2).position === 'fixed' ? ov2.getBoundingClientRect().top : 0; const off = Math.abs(t.getBoundingClientRect().top - base); if (off > 4 && off < 240) t.scrollIntoView({ behavior: 'auto', block: 'start' }); };
        [1300, 2000, 2800].forEach((ms) => setTimeout(fix, ms));
      }
    });
    site.addEventListener('keydown', (e) => { if (e.key === 'Escape' && site.classList.contains('gq-mopen')) { e.preventDefault(); e.stopPropagation(); set(false); } });
    const sync = () => { const b = btn(); if (b && !b.hasAttribute('aria-expanded')) set(site.classList.contains('gq-mopen')); };
    sync(); setTimeout(sync, 400); setTimeout(sync, 1500);
  };
  const setup = (site) => {
    const key = site.querySelector('.gq-sec'); if (!key || site.__gqk === key) return; site.__gqk = key;
    if (!RM) site.classList.add('gq-js');
    menu(site);
    const t0 = Date.now();
    const $$ = (s) => Array.from(site.querySelectorAll(s));
    const rvs = $$('.gq-rv,.gq-mask,.gq-wipe,.gq-sr').filter((e) => !e.classList.contains('gq-h1st'));
    const firsts = $$('.gq-h1st');
    const exps = $$('.gq-exp:not(.noph)');
    const pars = $$('.gq-row-ph .gq-ph, .gq-menu-ph .gq-ph');
    const bgs = $$('.gq-bg > i, .gq-band > i');
    const ctbg = site.querySelector('.gq-ct-bg');
    const hero = site.querySelector('.gq-hero');
    const lifts = $$('.gq-lift');
    const drifts = $$('.gq-drift');
    const chaps = $$('[data-gqc]');
    const rail = site.querySelector('.gq-rail'), railN = rail && rail.querySelector('.gq-rail-n'), railT = rail && rail.querySelector('.gq-rail-t');
    const ft = site.querySelector('.gq-ft');
    let lastC = -1;
    let ticking = false;
    const tick = () => {
      ticking = false;
      if (!site.isConnected) return;
      const ov = site.closest('.smp-gen-overlay');
      const inM = !!(ov && !ov.hidden && getComputedStyle(ov).position === 'fixed');
      const vh = inM ? ov.clientHeight : ((window.visualViewport && window.visualViewport.height) || window.innerHeight);
      { const hdr = site.querySelector('.gw-header'); if (hdr) { const t = Math.round(hdr.getBoundingClientRect().top - (inM ? ov.getBoundingClientRect().top : 0)); if (t !== hdr.__dt) { hdr.__dt = t; hdr.style.setProperty('--gq-dt', (-t) + 'px'); } } }
      const hero0 = site.querySelector('.gq-hero');
      if (hero0) { const r = hero0.getBoundingClientRect(); site.classList.toggle('gq-hdc', r.bottom < vh * 0.72); }
      if (RM) return;
      const late = Date.now() - t0 > 4500;
      for (const e of rvs) { if (e.classList.contains('in')) continue; const r = e.getBoundingClientRect(); if ((r.top < vh * 0.88 || (late && r.top < vh)) && r.bottom > 0) e.classList.add('in'); }
      if (firsts.length && !firsts[0].classList.contains('in')) {
        const op = site.querySelector('.m6-open');
        const gone = !op || op.classList.contains('s2') || getComputedStyle(op).display === 'none' || +getComputedStyle(op).opacity < 0.6;
        if (gone || Date.now() - t0 > 3600) firsts.forEach((e) => e.classList.add('in'));
      }
      if (hero) { const r = hero.getBoundingClientRect(); const hp = cl(-r.top / Math.max(1, r.height)); hero.style.setProperty('--q-hp', hp.toFixed(3)); if (hp > 0.42) site.classList.add('gq-hrec'); else if (hp < 0.34) site.classList.remove('gq-hrec'); }
      for (const x of exps) {
        const r = x.getBoundingClientRect();
        const p = cl((vh * 0.35 - r.top) / Math.max(1, r.height - vh * 0.65));
        x.style.setProperty('--q-p', io(p).toFixed(4));
        /* 文字は時間で出し切る（止めた位置で薄いまま残さない）：開き切る手前で出し、戻した時だけ隠す */
        if (p >= 0.8) x.classList.add('gq-pin'); else if (p < 0.68) x.classList.remove('gq-pin');
        if (p >= 0.32) x.classList.add('gq-pmid'); else if (p < 0.22) x.classList.remove('gq-pmid');
      }
      const mid = (r) => (r.top + r.height / 2 - vh / 2) / vh;
      for (const f of pars) { const r = f.getBoundingClientRect(); if (r.bottom < -100 || r.top > vh + 100) continue; f.style.setProperty('--q-py', (mid(r) * -r.height * 0.07).toFixed(1) + 'px'); }
      for (const b of bgs) { const r = b.parentElement.getBoundingClientRect(); if (r.bottom < -100 || r.top > vh + 100) continue; b.style.setProperty('--q-by', (mid(r) * -r.height * 0.14).toFixed(1) + 'px'); }
      if (ctbg) { const r = ctbg.parentElement.getBoundingClientRect(); ctbg.style.setProperty('--q-cy', (mid(r) * -60).toFixed(1) + 'px'); }
      for (const l of lifts) { const r = l.getBoundingClientRect(); l.style.setProperty('--q-l', io(cl((vh - r.top) / (vh * 0.75))).toFixed(4)); }
      for (const d of drifts) { const r = d.getBoundingClientRect(); if (r.bottom < -200 || r.top > vh + 200) continue; d.style.setProperty('--q-dy', (Math.max(-1, Math.min(1, mid(r))) * 14).toFixed(1) + 'px'); }
      /* 章のしおり */
      if (rail) {
        let c = -1; for (const s of chaps) { const r = s.getBoundingClientRect(); if (r.top < vh * 0.5) c = +s.dataset.gqc; }
        const hr = hero ? hero.getBoundingClientRect() : null, fr = ft ? ft.getBoundingClientRect() : null;
        const show = c >= 0 && c !== 2 && c !== 4 && (!hr || hr.bottom < vh * 0.4) && (!fr || fr.top > vh * 0.6);
        rail.classList.toggle('on', show);
        if (c >= 0 && c !== lastC) { railN.textContent = RN[c]; railT.textContent = CT[c]; lastC = c; }
        const sr = site.getBoundingClientRect(); rail.style.setProperty('--q-rp', cl(-sr.top / Math.max(1, sr.height - vh)).toFixed(4));
      }
    };
    const on = () => { if (!ticking) { ticking = true; raf(tick); } };
    cur = on;
    let n = 0; const iv = setInterval(() => { if (cur !== on || !site.isConnected || ++n > 60) { clearInterval(iv); return; } on(); }, 250);
    on();
    if (!FINE || RM) return;
    /* ボタンが指先に少し寄る */
    $$('.gq-mag').forEach((b) => {
      b.addEventListener('pointermove', (e) => { const r = b.getBoundingClientRect(); b.style.setProperty('--mx', ((e.clientX - r.left - r.width / 2) * 0.22).toFixed(1) + 'px'); b.style.setProperty('--my', ((e.clientY - r.top - r.height / 2) * 0.3).toFixed(1) + 'px'); });
      b.addEventListener('pointerleave', () => { b.style.setProperty('--mx', '0px'); b.style.setProperty('--my', '0px'); });
    });
    /* メニュー名に触れると写真が浮かぶ */
    const mr = site.querySelector('.gq-menu-r'), hov = mr && mr.querySelector('.gq-hov');
    if (mr && hov) {
      const hi = hov.querySelector('i'); let px = 0;
      mr.addEventListener('pointermove', (e) => {
        const li = e.target.closest && e.target.closest('.gq-list li[data-gqh]');
        if (!li) { hov.classList.remove('on'); return; }
        const src = li.dataset.gqh; if (hi.dataset.s !== src) { hi.style.backgroundImage = 'url("' + src + '")'; hi.dataset.s = src; }
        const r = mr.getBoundingClientRect(), x = e.clientX - r.left, y = e.clientY - r.top;
        hov.style.setProperty('--hx', x.toFixed(0) + 'px'); hov.style.setProperty('--hy', y.toFixed(0) + 'px');
        hov.style.setProperty('--hr', Math.max(-6, Math.min(6, (e.clientX - px) * 0.4)).toFixed(1) + 'deg'); px = e.clientX;
        hov.classList.add('on');
      });
      mr.addEventListener('pointerleave', () => hov.classList.remove('on'));
    }
  };
  let cur = null; const fire = () => { if (cur) cur(); };
  window.addEventListener('scroll', fire, { passive: true, capture: true });
  window.addEventListener('resize', fire, { passive: true });
  if (window.visualViewport) window.visualViewport.addEventListener('resize', fire, { passive: true });
  /* カーソルの輪（PCのみ・世界観10万のサンプルの上だけ） */
  if (FINE && !RM) {
    let ring = null;
    document.addEventListener('pointermove', (e) => {
      const s = e.target && e.target.closest && e.target.closest('.smp-gen-site.gworld.glv3.gq');
      if (!s) { if (ring) ring.classList.remove('on'); return; }
      if (!ring) { ring = document.createElement('div'); ring.className = 'gq-cur'; ring.setAttribute('aria-hidden', 'true'); document.body.appendChild(ring); }
      ring.style.setProperty('--cx', e.clientX + 'px'); ring.style.setProperty('--cy', e.clientY + 'px');
      ring.classList.add('on');
      ring.classList.toggle('big', !!e.target.closest('a,button,summary,.mfl-c,[data-gqh],.gq-row-ph'));
    }, { passive: true });
  }
  const scan = () => document.querySelectorAll('.smp-gen-site.gworld.glv3.gq').forEach(setup);
  const mo = new MutationObserver(() => scan());
  const start = () => { scan(); mo.observe(document.body, { childList: true, subtree: true, attributes: true, attributeFilter: ['class'] }); };
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start); else start();
})();

