

/* 確認用：URLの末尾に #mdbg を付けた時だけ、世界観10万の表示サイズの実測値を画面左上に出す（普段は何もしない） */
(() => {
  'use strict';
  if (!/mdbg/.test(location.hash)) return;
  const errs = []; window.addEventListener('error', (e) => errs.push(String(e.message).slice(0, 60)));
  const box = document.createElement('pre');
  box.style.cssText = 'position:fixed;left:4px;top:4px;z-index:2147483647;margin:0;padding:6px 8px;background:rgba(0,0,0,.82);color:#0f0;font:11px/1.35 monospace;white-space:pre;pointer-events:none;max-width:96vw;overflow:hidden';
  const mk = (css) => { const d = document.createElement('div'); d.style.cssText = 'position:fixed;left:0;top:0;width:1px;visibility:hidden;pointer-events:none;' + css; document.documentElement.appendChild(d); return d; };
  let pf, pv, pl, ps, pd;
  const R = (e) => { if (!e) return '-'; const r = e.getBoundingClientRect(); return Math.round(r.top) + '..' + Math.round(r.bottom); };
  const tick = () => {
    if (!document.body) return;
    if (!box.isConnected) { document.body.appendChild(box); pf = mk('bottom:0'); pv = mk('height:100vh'); pl = mk('height:100lvh'); ps = mk('height:100svh'); pd = mk('height:100dvh'); }
    const s = document.querySelector('.smp-gen-site.gworld.glv3'), ov = document.querySelector('.smp-gen-overlay');
    const hero = s && s.querySelector('.gw-hero'); let nx = hero && hero.nextElementSibling; while (nx && !nx.getBoundingClientRect().height) nx = nx.nextElementSibling;
    const op = document.querySelector('.m6-open'), c = document.querySelector('.mfl-c');
    const ua = navigator.userAgent, iosv = (ua.match(/OS (\d+_\d+)/) || [])[1] || '-', app = (ua.match(/(Line|Instagram|FBAN|FBAV|Twitter|CriOS|GSA|Safari)[\/ ]?[\w.]*/i) || [])[0] || '-';
    box.textContent = [
      'iOS ' + iosv + ' / ' + app,
      'innerH ' + innerHeight + '  vv ' + (window.visualViewport ? Math.round(visualViewport.height) + '@' + Math.round(visualViewport.offsetTop) : '-') + '  screen ' + screen.height,
      'fixed0 ' + Math.round(pf.getBoundingClientRect().height) + ' vh ' + Math.round(pv.getBoundingClientRect().height) + ' lvh ' + Math.round(pl.getBoundingClientRect().height) + ' svh ' + Math.round(ps.getBoundingClientRect().height) + ' dvh ' + Math.round(pd.getBoundingClientRect().height),
      'overlay ' + (ov && !ov.hidden ? R(ov) + ' ch' + ov.clientHeight + ' st' + Math.round(ov.scrollTop) : 'closed') + '  winY ' + Math.round(scrollY),
      'hero ' + R(hero) + (hero ? ' sk' + (hero.style.getPropertyValue('--mskirt') || '0') : '') + '  next ' + R(nx),
      'white ' + (op ? R(op) + ' ' + getComputedStyle(op).position + ' ' + op.className.replace('m6-open', '').trim() : 'gone'),
      'cf ' + (c ? 'cards ' + document.querySelectorAll('.mfl-c').length + ' ' + (c.style.transform || '').slice(0, 40) : (s && s.querySelector('.gw-mosaic') ? 'NOT BUILT' : '-')),
      'err ' + (errs.join(' | ') || 'none')
    ].join('\n');
  };
  setInterval(tick, 300);
})();

