

(function(){
  // ===== AI chatbot config: swap endpoint here when moving to production / another backend =====
  var MCB_CONFIG = { endpoint: "https://miseru-chatbot-copy.hrhk.workers.dev" };
  var btn = document.getElementById('mcb-btn');
  var panel = document.getElementById('mcb-panel');
  var closeBtn = document.getElementById('mcb-close');
  var msgs = document.getElementById('mcb-msgs');
  var form = document.getElementById('mcb-form');
  var input = document.getElementById('mcb-input');
  var sendBtn = document.getElementById('mcb-send');
  var greeted = false;
  var busy = false;

  function addMsg(text, who){
    var d = document.createElement('div');
    d.className = 'mcb-msg ' + (who === 'user' ? 'mcb-user' : 'mcb-bot');
    d.textContent = text;
    msgs.appendChild(d);
    msgs.scrollTop = msgs.scrollHeight;
    return d;
  }
  function openPanel(){
    panel.classList.add('mcb-open');
    btn.setAttribute('aria-expanded','true');
    if(!greeted){
      greeted = true;
      addMsg('こんにちは。MISERU+のAIアシスタントです。料金プランや制作の流れ、会社についてなど、お気軽にご質問ください。','bot');
    }
    setTimeout(function(){ input.focus(); }, 50);
  }
  function closePanel(){
    panel.classList.remove('mcb-open');
    btn.setAttribute('aria-expanded','false');
  }
  btn.addEventListener('click', function(){
    if(panel.classList.contains('mcb-open')) closePanel(); else openPanel();
  });
  closeBtn.addEventListener('click', closePanel);
  // Tap/click outside the open chat (panel + launcher/mascot/bubble) closes it.
  document.addEventListener('click', function(e){
    if(!panel.classList.contains('mcb-open')) return;
    var path = e.composedPath ? e.composedPath() : [];
    var launcher = document.getElementById('mcb-launcher');
    if(path.indexOf(panel) !== -1 || path.indexOf(launcher) !== -1) return;
    closePanel();
  });

  // Option guide data: the option chips answer locally from this table so the
  // content and prices always match the current option price list.
  var MCB_OPTIONS = {
    line: { q: '公式LINE構築について教えて', text: '公式LINE構築は、公式LINEアカウントの作成・設定と、ホームページへの公式LINE QRコード掲載までを行うオプションです。再来店のきっかけづくりとリピート率アップをお手伝いします。\n料金：50,000円' },
    reserve: { q: '予約システム導入について教えて', text: '予約システム導入は、ホームページ内で24時間予約を受け付けられるシステムを導入するオプションです。営業時間外の予約も取りこぼしません。\n料金：100,000円' },
    cms: { q: 'CMS機能について教えて', text: 'CMS機能は、ホームページのお知らせやページ内容をご自身で更新できるようにする機能を導入するオプションです。\n料金：150,000円' },
    page: { q: 'ページ追加について教えて', text: 'ページ追加は、プランのページ数にページを追加するオプションです。追加したページへは、ナビゲーションバーと右上の三本線のボタンの両方から移動できます。\n料金：1ページあたり20,000円' },
    logo: { q: 'ロゴ作成について教えて', text: 'ロゴ作成は、お店・会社のロゴデザインを制作するオプションです。\n料金：50,000円' },
    lang: { q: '多言語対応について教えて', text: '多言語対応は、英語・中国語・韓国語など、外国語のページを用意するオプションです。訪日客や外国人のお客様にも情報が届きます。\n料金：1言語あたり50,000円' }
  };
  // Fallback answers used only when the AI endpoint cannot be reached.
  var MCB_FAQ = [
    { keys: ['料金','プラン','価格','いくら','費用','制作費'], text: 'MISERU+の料金プラン（制作費・税込）は3つです。\n・シンプル（制作費1万円）：デザインはシンプル、画像はトップ写真＋2枚まで\n・こだわり（制作費5万円）：デザインはこだわり、画像はトップ写真＋5枚まで\n・プロ（制作費10万円）：デザインはプロ、画像はトップ写真＋10枚まで、動きあり\n\nこのほか、公開後の管理・サポートのための月額料金10,000円（税込）が毎月かかります（ご自身で公開・運用される場合は月額料金はかかりません）。\n詳しくはお問い合わせください。' },
    { keys: ['共通','含まれる','内容','項目'], text: '全プラン共通で、アクセス情報の掲載、電話番号の掲載、営業時間の掲載、よくある質問の掲載、SEO対策（検索エンジン最適化）、お問い合わせフォームの設置、メニュー表の掲載（1点）、お店の強みの紹介（1点）、店舗詳細情報の掲載、レスポンシブデザイン（スマートフォン対応）、ページ表示速度の最適化の11項目が含まれます。' },
    { keys: ['期間','公開','どれくらい','いつ','かかる'], text: '公開までの目安は、素材がすべてそろってから約1か月です。' },
    { keys: ['チラシ','パンフレット','印刷'], text: 'チラシ・パンフレットのデザイン制作も行っています（22,000円〜、印刷費は別途）。' },
    { keys: ['会社','連絡先','電話','住所','メール','所在地'], text: '株式会社DC\n所在地：〒335-0022 埼玉県戸田市上戸田2-40-13-203\n電話：080-7462-1509（受付 10:00〜17:00／土・日を除く）\nメール：hrhk@dc-hm.com' },
    { keys: ['公式LINE','LINE構築'], text: MCB_OPTIONS.line.text },
    { keys: ['予約システム'], text: MCB_OPTIONS.reserve.text },
    { keys: ['CMS'], text: MCB_OPTIONS.cms.text },
    { keys: ['ページ追加','追加ページ'], text: MCB_OPTIONS.page.text },
    { keys: ['ロゴ'], text: MCB_OPTIONS.logo.text },
    { keys: ['多言語'], text: MCB_OPTIONS.lang.text },
    { keys: ['システム開発','業務システム','Webシステム','システム'], text: 'システム開発も承っています。業務システムやWebシステム、業務効率化のためのツールなど、お店や会社の課題に合わせて開発します。詳しくはお問い合わせください。' }
  ];
  function faqAnswer(q){
    for(var i=0;i<MCB_FAQ.length;i++){
      for(var j=0;j<MCB_FAQ[i].keys.length;j++){
        if(q.indexOf(MCB_FAQ[i].keys[j]) !== -1) return MCB_FAQ[i].text;
      }
    }
    return '申し訳ありません、その内容はここではお答えできませんでした。詳しくは公式LINEからご連絡ください。';
  }

  function ask(q){
    if(busy || !q) return;
    busy = true;
    sendBtn.disabled = true;
    addMsg(q, 'user');
    var typing = addMsg('入力中…', 'bot');
    typing.classList.add('mcb-typing');
    function finish(text){
      typing.remove();
      addMsg(text, 'bot');
      busy = false;
      sendBtn.disabled = false;
      input.focus();
    }
    fetch(MCB_CONFIG.endpoint, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ message: q })
    }).then(function(res){
      return res.json().then(function(data){ return { ok: res.ok, data: data }; });
    }).then(function(r){
      if(r.ok && r.data && r.data.reply){ finish(r.data.reply); }
      else if(r.data && r.data.reply){ finish(r.data.reply); }
      else { finish(faqAnswer(q)); }
    }).catch(function(){
      finish(faqAnswer(q));
    });
  }

  form.addEventListener('submit', function(e){
    e.preventDefault();
    var q = input.value.trim();
    if(!q) return;
    input.value = '';
    ask(q);
  });
  document.querySelectorAll('[data-mcb-q]').forEach(function(chip){
    chip.addEventListener('click', function(){ ask(chip.getAttribute('data-mcb-q')); });
  });
  function askOption(key){
    var opt = MCB_OPTIONS[key];
    if(!opt || busy) return;
    busy = true;
    sendBtn.disabled = true;
    addMsg(opt.q, 'user');
    var typing = addMsg('入力中…', 'bot');
    typing.classList.add('mcb-typing');
    setTimeout(function(){
      typing.remove();
      addMsg(opt.text, 'bot');
      busy = false;
      sendBtn.disabled = false;
      input.focus();
    }, 600);
  }
  document.querySelectorAll('[data-mcb-opt]').forEach(function(chip){
    chip.addEventListener('click', function(){ askOption(chip.getAttribute('data-mcb-opt')); });
  });
})();

