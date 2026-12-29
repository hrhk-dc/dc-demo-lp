

/* LP 10万：ページ単体で表示した時（モーダルを閉じた状態でサンプルが見えている時）も動き（m3〜m6）を止めない。和モダンの判定はそのまま残し、LPを足すだけ */
(function () {
  const prev = window.__w6Solo;
  window.__w6Solo = function () {
    if (prev && prev()) return true;
    const site = document.querySelector('.smp-gen-site.lay-lp.glv3');
    return !!(site && !site.closest('[hidden]') && site.getClientRects().length);
  };
})();

