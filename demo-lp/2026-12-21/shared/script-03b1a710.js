

(function(){
var PLANS={
 '10000':{name:'シンプル（制作費1万円）',design:'シンプルデザイン',level:1,photos:2,anim:false},
 '50000':{name:'こだわり（制作費5万円）',design:'普通より凝ったデザイン',level:2,photos:5,anim:false},
 '100000':{name:'プロ（制作費10万円）',design:'プロデザイナーによる本格デザイン',level:3,photos:10,anim:true}
};
/* block: [label, class, isPhoto(1)] */
var TYPES=[
{name:'世界観',for:'飲食・美容・写真館・バー（雰囲気で選ばれるお店）',theme:'gold',rows:[
 [['ここにメイン写真が入ります','tall',1]],
 [['お店の名前・大見出し','solid']],
 [['こだわり',''],['こだわり',''],['こだわり','']],
 [['メニュー・コース・料金','mid']],
 [['写真ギャラリー','',1],['写真ギャラリー','',1],['写真ギャラリー','',1]],
 [['アクセス・地図',''],['予約ボタン','btn']]]},
{name:'コーポレート',for:'企業・BtoB・不動産・実績訴求',theme:'',rows:[
 [['会社名・メニュー','solid']],
 [['キャッチコピー','mid'],['オフィス・現場の写真','mid',1]],
 [['実績の数字','solid'],['実績の数字','solid'],['実績の数字','solid']],
 [['事業内容',''],['事業内容','']],
 [['導入事例・物件の写真','',1],['導入事例・物件の写真','',1],['導入事例・物件の写真','',1]],
 [['お問い合わせ','btn']]]},
{name:'LP',for:'整体・士業・採用・キャンペーン・工務店',theme:'',rows:[
 [['強いキャッチコピー','solid mid']],
 [['説明文','']],
 [['申し込みボタン','btn']],
 [['実績の数字','solid'],['実績の数字','solid']],
 [['流れ 01〜03','mid']],
 [['実績・サービスのカード',''],['実績・サービスのカード','']],
 [['よくある質問','']],
 [['無料相談ボタン','btn']]]},
{name:'和モダン',for:'旅館・和食・居酒屋・町中華',theme:'warm',rows:[
 [['店名・見出し','solid mid'],['和室・料理の写真','mid',1]],
 [['おもてなしの文章','']],
 [['お品書き（メニュー表）','board mid']],
 [['料理の写真','',1],['お部屋の写真','',1],['料理の写真','',1]],
 [['営業時間・店舗情報','']],
 [['予約ボタン','btn']]]},
{name:'ポップ・EC',for:'雑貨・アパレル・ケーキ・カフェ・教室',theme:'pastel',rows:[
 [['見出し・お店の名前','solid mid'],['写真','mid',1]],
 [['カテゴリ・絞り込み','solid']],
 [['商品写真','',1],['商品写真','',1],['商品写真','',1]],
 [['商品写真','',1],['商品写真','',1],['商品写真','',1]],
 [['おすすめ商品の写真','mid',1],['商品名・価格','mid']],
 [['購入・予約ボタン','btn']]]}
];
/* 「載せたい内容」は任意の選択肢のみ。全プラン共通の内容（マスト）＝メニュー・料金表／営業時間・定休日／アクセス・Googleマップ／電話番号／お問い合わせフォーム／お店の強み・こだわり／店舗・会社詳細／よくある質問 は、選択肢から外し、生成サンプルに常時組み込む */
var CONTENTS=['予約システム導入','注文システム','公式LINEの作成・設定（公式LINE構築代行）','Googleビジネスプロフィール構築代行','SNS連携（Instagram・QRコード追加など）','写真ギャラリー','プロカメラマンによる撮影','店内・料理などの動画撮影','お知らせ更新機能（お店で更新できる）','ブログ更新機能（お店で記事を投稿できる）','お店で文章・画像を更新できる機能（CMS機能）','スタッフ紹介','施工事例・実績','商品紹介・新作情報','季節のお知らせ','クーポン','採用情報','会社概要','ロゴデザイン作成','サイト下部の制作クレジット削除（ウォーターマーク削除）','英語など外国語のページ（英語・多言語ページ）','.comドメインの取得・設定','独自ドメインのメールアドレス','自動AIチャットボット機能','追加ページ','サイトへの画像追加'];
var state={plan:PLANS['10000'],type:null,contents:[],nav:'bar'};
var COUNTS={'追加ページ':{max:10,unit:'ページ'},'サイトへの画像追加':{max:20,unit:'枚'},'プロカメラマンによる撮影':{max:20,unit:'枚'},'店内・料理などの動画撮影':{max:12,unit:'10秒',per:'10秒あたり',disp:function(n){return n+'（'+(n*10)+'秒）';}},'英語など外国語のページ（英語・多言語ページ）':{max:10,unit:'言語'}};
function cntDisp(name,n){var sp=COUNTS[name];return sp.disp?sp.disp(n):n+sp.unit;}
function perText(name){var sp=COUNTS[name];return sp.per||('1'+sp.unit);}
state.counts={};
function contentLabel(name){var c=state.counts[name];if(c&&COUNTS[name]){return name+' ×'+cntDisp(name,c)+(name==='サイトへの画像追加'?'（追加分）':'');}return name;}
function makeNavBlock(){
  if(state.contents.indexOf('追加ページ')<0)return null;
  var r=document.createElement('span');r.className='wf-r';
  var b=document.createElement('span');b.className='wf-b solid';b.textContent='ナビゲーションバー（追加ページへのリンク）';r.appendChild(b);
  var ham=document.createElement('span');ham.className='wf-b solid nav-ham';ham.textContent='☰ メニュー';r.appendChild(ham);
  return r;
}
function optionalContents(){return state.contents.slice();}
function appendPairs(wf,labels){for(var i=0;i<labels.length;i+=2){if(i+1<labels.length){var r=document.createElement('span');r.className='wf-r';var x1=document.createElement('span');x1.className='wf-b';x1.textContent=labels[i];r.appendChild(x1);var x2=document.createElement('span');x2.className='wf-b';x2.textContent=labels[i+1];r.appendChild(x2);wf.appendChild(r);}else{var x3=document.createElement('span');x3.className='wf-b';x3.textContent=labels[i];wf.appendChild(x3);}}}
var typesEl=document.getElementById('smp-types');
var planSel=document.getElementById('smp-plan');
var planDesc=document.getElementById('smp-plan-desc');
var hidden=document.getElementById('smp-type-value');
if(!typesEl||!planSel)return;
function planSummaryHTML(plan){return planSummary(plan).split('／').map(function(t){return '<span class="nwb">'+t+'</span>';}).join('／');}
function planSummary(plan){return 'デザイン：'+plan.design+'／画像：トップ写真＋'+plan.photos+'枚まで'+(plan.anim?'／動きあり（アニメーション対応）':'')+'';}
function makeBlock(def,ctx){
  if(def[2]){ctx.used++;if(ctx.used>ctx.quota){return null;}}
  var b=document.createElement('span');
  var cls='wf-b'+(def[1]?' '+def[1]:'');
  if(def[2]){cls+=' wf-photo';}
  b.className=cls;b.textContent=def[0];
  if(def[2]){b.setAttribute('data-pidx',String(ctx.used-1));}
  return b;
}
function buildWf(type,plan,withExtra){
  var imgAdd=(state.contents.indexOf('サイトへの画像追加')>=0)?(state.counts['サイトへの画像追加']||0):0;
  var ctx={used:0,quota:1+plan.photos+imgAdd};
  var wf=document.createElement('span');
  wf.className='smp-wf lv'+plan.level+(type.theme?' '+type.theme:'');
  if(withExtra){var navB=makeNavBlock();if(navB)wf.appendChild(navB);}
  type.rows.forEach(function(row){
    if(row.length===1){var b1=makeBlock(row[0],ctx);if(b1)wf.appendChild(b1);}
    else{var r=document.createElement('span');r.className='wf-r';row.forEach(function(def){var b2=makeBlock(def,ctx);if(b2)r.appendChild(b2);});if(r.childNodes.length)wf.appendChild(r);}
  });
  if(withExtra){
    var anim=document.createElement('span');
    if(plan.anim){anim.className='wf-b solid anim';anim.textContent='動き（アニメーション）対応';}
    else{anim.className='wf-b off';anim.textContent='動き（アニメーション）はプロ（制作費10万円）のみ対応';}
    wf.appendChild(anim);
    var opt=optionalContents();
    if(opt.length){
      var head=document.createElement('span');head.className='wf-b solid';head.textContent='＋ 載せたい内容';wf.appendChild(head);
      appendPairs(wf,opt.map(contentLabel));
    }
  }
  if(window.smpDecorateWf)window.smpDecorateWf(wf);
  return wf;
}
/* 型カード：選んだプラン（1万・5万・10万）の、その型の実際のデザイン見本を出す。画像が無い時は従来のワイヤーフレームに戻す。 */
var TYPE_THUMB={'世界観':'world','コーポレート':'corp','LP':'lp','和モダン':'wa','ポップ・EC':'pop'};
function buildThumb(type,plan){
  var key=TYPE_THUMB[type.name];
  if(!key)return buildWf(type,plan,false);
  var wrap=document.createElement('span');
  wrap.className='smp-type-thumb lv'+plan.level;
  var img=new Image();
  img.alt=type.name+'の'+planPrice(plan)+'プランのデザイン見本';
  img.decoding='async';img.draggable=false;
  img.onerror=function(){if(wrap.parentNode)wrap.parentNode.replaceChild(buildWf(type,plan,false),wrap);};
  img.src='/assets/type-thumbs/lv'+plan.level+'-'+key+'.webp';
  wrap.appendChild(img);
  return wrap;
}
function planPrice(plan){return plan.level===1?'1万円':(plan.level===2?'5万円':'10万円');}
function renderCards(){
  var sl=typesEl.scrollLeft;
  typesEl.innerHTML='';
  TYPES.forEach(function(type){
    var card=document.createElement('button');
    card.type='button';card.className='smp-type';
    card.setAttribute('data-type-name',type.name);card.setAttribute('data-type-for',type.for);
    var selected=state.type&&state.type.name===type.name;
    if(selected)card.classList.add('is-selected');
    card.setAttribute('aria-pressed',selected?'true':'false');
    var check=document.createElement('span');check.className='smp-type-check';check.textContent='選択中';card.appendChild(check);
    card.appendChild(buildThumb(type,state.plan));
    var nm=document.createElement('span');nm.className='smp-type-name';nm.textContent=type.name;card.appendChild(nm);
    var fr=document.createElement('span');fr.className='smp-type-for';fr.textContent=type.for;card.appendChild(fr);
    var pl=document.createElement('span');pl.className='smp-type-plan';pl.innerHTML=planSummaryHTML(state.plan);card.appendChild(pl);
    card.addEventListener('click',function(){
      state.type=type;
      if(hidden)hidden.value=type.name;
      renderCards();renderTotal();
      centerSelected(true);
    });
    typesEl.appendChild(card);
  });
  typesEl.scrollLeft=sl;
  if(state.type)centerSelected(false);
  else if(!typesEl.getAttribute('data-rest')&&typesEl.clientWidth>0&&window.matchMedia&&window.matchMedia('(min-width:521px)').matches){var c0=typesEl.querySelector('.smp-type');if(c0&&c0.offsetLeft>0){typesEl.setAttribute('data-rest','1');typesEl.scrollLeft=c0.offsetLeft-2;}}
}
function typeCards(){return Array.prototype.slice.call(typesEl.querySelectorAll('.smp-type'));}
function centerCard(c,smooth){
  if(!c)return;
  var left=c.offsetLeft-(typesEl.clientWidth-c.offsetWidth)/2;
  typesEl.scrollTo({left:Math.max(0,left),behavior:smooth?'smooth':'auto'});
}
function centerSelected(smooth){
  var c=typesEl.querySelector('.smp-type.is-selected');
  centerCard(c,smooth);
}
function stepCard(dir){
  var cs=typeCards();if(!cs.length)return;
  var mid=typesEl.scrollLeft+typesEl.clientWidth/2,best=0,bd=1e9;
  cs.forEach(function(c,i){var d=Math.abs(c.offsetLeft+c.offsetWidth/2-mid);if(d<bd){bd=d;best=i;}});
  centerCard(cs[Math.max(0,Math.min(cs.length-1,best+dir))],true);
}
planSel.addEventListener('change',function(){
  state.plan=PLANS[planSel.value]||PLANS['10000'];
  if(planDesc)planDesc.innerHTML=planSummaryHTML(state.plan);
  renderCards();renderTotal();
});
var prev=document.getElementById('smp-slide-prev'),next=document.getElementById('smp-slide-next');
if(prev)prev.addEventListener('click',function(){stepCard(-1);});
if(next)next.addEventListener('click',function(){stepCard(1);});
/* contents tab */
var tab=document.getElementById('smp-contents-tab');
var panel=document.getElementById('smp-contents-panel');
var chipsEl=document.getElementById('smp-contents-chips');
var countEl=document.getElementById('smp-contents-count');
var cHidden=document.getElementById('smp-contents-value');
if(tab&&panel){
  tab.addEventListener('click',function(){
    var open=panel.hidden;
    panel.hidden=!open;
    tab.setAttribute('aria-expanded',open?'true':'false');
  });
}
function syncContents(){
  state.contents.sort(function(a,b){return CONTENTS.indexOf(a)-CONTENTS.indexOf(b);});
  if(countEl)countEl.textContent=state.contents.length+'件選択中';
  if(cHidden)cHidden.value=state.contents.map(contentLabel).join('、');
  renderCards();
  renderTotal();
}
var BADGES={'SNS連携（Instagram・QRコード追加など）':['一番人気','1'],'予約システム導入':['二番人気','2'],'自動AIチャットボット機能':['三番人気','3'],'追加ページ':['おすすめ','rec'],'.comドメインの取得・設定':['おすすめ','rec'],'英語など外国語のページ（英語・多言語ページ）':['おすすめ','rec']};
if(chipsEl){
  CONTENTS.forEach(function(name){
    var spec=COUNTS[name];
    var chip=document.createElement('button');
    chip.type='button';chip.className='smp-chip';chip.textContent=name;chip.setAttribute('aria-pressed','false');
    var BG=BADGES[name];if(BG){chip.setAttribute('data-badge',BG[0]);chip.setAttribute('data-badge-rank',BG[1]);}
    if(!spec){
      chip.addEventListener('click',function(){
        var idx=state.contents.indexOf(name);
        if(idx>=0){state.contents.splice(idx,1);chip.classList.remove('is-on');chip.setAttribute('aria-pressed','false');}
        else{state.contents.push(name);chip.classList.add('is-on');chip.setAttribute('aria-pressed','true');}
        syncContents();
      });
      chipsEl.appendChild(chip);
      return;
    }
    var wrap=document.createElement('span');wrap.className='smp-chip-wrap';
    var stepper=document.createElement('span');stepper.className='smp-stepper';
    var minus=document.createElement('button');minus.type='button';minus.className='smp-step-btn';minus.textContent='−';minus.setAttribute('aria-label',name+'の数を減らす');
    var val=document.createElement('span');val.className='smp-step-val';
    var plus=document.createElement('button');plus.type='button';plus.className='smp-step-btn';plus.textContent='＋';plus.setAttribute('aria-label',name+'の数を増やす');
    function refresh(){
      var on=state.contents.indexOf(name)>=0;
      chip.classList.toggle('is-on',on);chip.setAttribute('aria-pressed',on?'true':'false');
      stepper.classList.toggle('is-on',on);
      if(on)val.textContent=cntDisp(name,state.counts[name]);
    }
    chip.addEventListener('click',function(){
      var idx=state.contents.indexOf(name);
      if(idx>=0){state.contents.splice(idx,1);delete state.counts[name];}
      else{state.contents.push(name);state.counts[name]=1;}
      refresh();syncContents();
    });
    minus.addEventListener('click',function(){
      if(state.contents.indexOf(name)<0)return;
      var v=(state.counts[name]||1)-1;
      if(v<=0){state.contents.splice(state.contents.indexOf(name),1);delete state.counts[name];}
      else{state.counts[name]=v;}
      refresh();syncContents();
    });
    plus.addEventListener('click',function(){
      if(state.contents.indexOf(name)<0)return;
      var v=(state.counts[name]||1)+1;
      if(v>spec.max)v=spec.max;
      state.counts[name]=v;
      refresh();syncContents();
    });
    stepper.appendChild(minus);stepper.appendChild(val);stepper.appendChild(plus);
    wrap.appendChild(chip);wrap.appendChild(stepper);
    chipsEl.appendChild(wrap);
  });
}
/* ===== 総計・内訳（単価は「オプション単価表」最新版が正本） ===== */
var PRICES={'予約システム導入':100000,'注文システム':100000,'公式LINEの作成・設定（公式LINE構築代行）':50000,'Googleビジネスプロフィール構築代行':50000,'SNS連携（Instagram・QRコード追加など）':20000,'プロカメラマンによる撮影':10000,'店内・料理などの動画撮影':10000,'お知らせ更新機能（お店で更新できる）':30000,'ブログ更新機能（お店で記事を投稿できる）':30000,'お店で文章・画像を更新できる機能（CMS機能）':150000,'ロゴデザイン作成':50000,'サイト下部の制作クレジット削除（ウォーターマーク削除）':50000,'英語など外国語のページ（英語・多言語ページ）':50000,'.comドメインの取得・設定':10000,'独自ドメインのメールアドレス':10000,'自動AIチャットボット機能':50000,'追加ページ':20000,'サイトへの画像追加':5000};
/* 基本料があるオプション（金額＝基本料＋単価×数量）。単価は PRICES 側に持つ */
var PRICE_BASE={'プロカメラマンによる撮影':50000,'店内・料理などの動画撮影':50000};
/* 載せたい内容のチップを料金順に並べ替え（無料→有料は安い順、同額は現行順）。CONTENTS自体の順は変えない */
(function(){
  if(!chipsEl)return;
  var kids=Array.prototype.slice.call(chipsEl.children);
  function nm(k){var c=k.tagName==='BUTTON'?k:k.querySelector('.smp-chip');return c?c.textContent:'';}
  function pr(k){var n=nm(k);return (PRICES[n]||0)+(PRICE_BASE[n]||0);}
  var sorted=kids.map(function(k,i){return {k:k,i:i,p:pr(k)};}).sort(function(x,y){return x.p-y.p||x.i-y.i;});
  /* 表示だけ金額グループに組み替え（見出し＋チップ。チップ/ステッパーの組は崩さない）。選択・数量・calcTotalには触れない */
  var NOTES={'プロカメラマンによる撮影':'基本料50,000円＋写真1枚10,000円','店内・料理などの動画撮影':'基本料50,000円＋10秒あたり10,000円','英語など外国語のページ（英語・多言語ページ）':'1言語につき50,000円（言語数を選べます）'};
  function gl(p,has){return p===0?'0円（プランに含む）':p.toLocaleString('ja-JP')+'円'+(has?'から':'');}
  chipsEl.classList.add('is-grouped');
  var curKey=null,curList=null;
  sorted.forEach(function(o){
    var n=nm(o.k);var key=o.p+(PRICE_BASE[n]?'b':'');
    if(key!==curKey){
      curKey=key;
      var g=document.createElement('div');g.className='smp-grp';g.setAttribute('role','group');g.setAttribute('aria-label',gl(o.p,!!PRICE_BASE[n]));
      var h=document.createElement('div');h.className='smp-grp-h';h.textContent=gl(o.p,!!PRICE_BASE[n]);
      curList=document.createElement('div');curList.className='smp-grp-list';
      g.appendChild(h);g.appendChild(curList);chipsEl.appendChild(g);
    }
    if(NOTES[n]&&o.k.tagName!=='BUTTON'){var nt=document.createElement('span');nt.className='smp-chip-note';nt.textContent=NOTES[n];o.k.appendChild(nt);}
    curList.appendChild(o.k);
  });
})();
/* 購入割引の対象外オプション（単価表の注記どおり、ドメイン代・独自ドメインメールは割引対象外） */
var NO_DISCOUNT={'.comドメインの取得・設定':true,'独自ドメインのメールアドレス':true};
var PRICE_NOTES={'英語など外国語のページ（英語・多言語ページ）':'「英語など外国語のページ（英語・多言語ページ）」は1言語につき50,000円です。選んだ言語数に応じて計算しています。','プロカメラマンによる撮影':'「プロカメラマンによる撮影」は、撮影基本料50,000円＋使用する写真1枚につき10,000円です。','店内・料理などの動画撮影':'「店内・料理などの動画撮影」は、撮影・編集基本料50,000円＋10秒ごとに10,000円です。','.comドメインの取得・設定':'「.comドメインの取得・設定」は10,000円／年のため、初年度分で計算しています。ドメイン代は購入割引の対象外です。','独自ドメインのメールアドレス':'「独自ドメインのメールアドレス」（10,000円）は購入割引の対象外です。'};
var tBtn=document.getElementById('smp-total-btn');
var tPanel=document.getElementById('smp-total-panel');
function yen(n){return n.toLocaleString('ja-JP')+'円';}
function calcTotal(){
  var planPrice=parseInt(planSel.value,10)||10000;
  var rows=[];var opt=0;var optDisc=0;
  state.contents.forEach(function(name){
    var unit=PRICES[name];
    if(unit==null){rows.push({label:contentLabel(name),amount:null});return;}
    var cnt=COUNTS[name]?(state.counts[name]||1):1;
    var base=PRICE_BASE[name]||0;
    var amt=base+unit*cnt;
    opt+=amt;
    if(!NO_DISCOUNT[name])optDisc+=amt;
    rows.push({name:name,label:contentLabel(name),amount:amt,unit:unit,cnt:cnt,base:base});
  });
  /* 割引ルール（DC明示）: 判定は購入総額（プラン＋オプション）で行い、割引はオプション分のみ。
     総額10万円以上→オプション1割引／20万円以上→2割引／30万円以上→3割引。
     ただし単価表の注記どおり、ドメイン代・独自ドメインメールは割引の対象外とする */
  var gross=planPrice+opt;
  var rate=gross>=300000?0.3:(gross>=200000?0.2:(gross>=100000?0.1:0));
  var disc=Math.floor(optDisc*rate);
  /* 特急対応：割引を適用した後の「合計金額」に＋50%（割引→特急の順。月額料金は対象外） */
  var subtotal=gross-disc;
  var expEl=document.getElementById('smp-buy-express');
  var express=!!(expEl&&expEl.checked);
  var surcharge=express?Math.floor(subtotal*0.5):0;
  return {planPrice:planPrice,rows:rows,opt:opt,optDisc:optDisc,gross:gross,rate:rate,disc:disc,subtotal:subtotal,express:express,surcharge:surcharge,total:subtotal+surcharge};
}
function tRow(label,amt,cls){
  var r=document.createElement('div');r.className='smp-total-row'+(cls?' '+cls:'');
  var l=document.createElement('span');l.textContent=label;r.appendChild(l);
  var a=document.createElement('span');a.className='amt';a.textContent=amt;r.appendChild(a);
  return r;
}
function renderTotalInto(panel){
  if(!panel)return;
  var c=calcTotal();
  panel.innerHTML='';
  panel.appendChild(tRow('基本料金：'+state.plan.name,yen(c.planPrice),'sub'));
  if(c.rows.length){
    c.rows.forEach(function(row){
      if(row.amount==null){panel.appendChild(tRow(row.label,'0円（プランに含む）'));}
      else if(row.base){panel.appendChild(tRow(row.label+'（基本料 '+yen(row.base)+'＋'+perText(row.name)+' '+yen(row.unit)+'）',yen(row.amount)));}
      else if(row.cnt>1){panel.appendChild(tRow(row.label+'（'+perText(row.name)+' '+yen(row.unit)+'）',yen(row.amount)));}
      else{panel.appendChild(tRow(row.label,yen(row.amount)));}
    });
  }else{
    panel.appendChild(tRow('オプション','選ばれていません'));
  }
  panel.appendChild(tRow('オプション小計',yen(c.opt),'sub'));
  if(c.rate>0&&c.disc>0){panel.appendChild(tRow('オプション割引（'+Math.round(c.rate*10)+'割引）','−'+yen(c.disc),'disc'));}
  else if(c.rate>0){panel.appendChild(tRow('オプション割引','対象外','disc'));var dn0=document.createElement('div');dn0.className='smp-total-row-note';dn0.textContent='※ 割引の対象になるオプションがありません（ドメイン代・独自ドメインメールは割引の対象外です）。';panel.appendChild(dn0);}
  else{panel.appendChild(tRow('オプション割引','対象外','disc'));var dn=document.createElement('div');dn.className='smp-total-row-note';dn.textContent='※ ご購入総額10万円以上で、オプション割引の対象になります。';panel.appendChild(dn);}
  if(c.express){
    panel.appendChild(tRow('小計（割引後の合計金額）',yen(c.subtotal),'sub'));
    panel.appendChild(tRow('特急対応（割引後の合計金額の50%）','＋'+yen(c.surcharge),'sub'));
  }
  panel.appendChild(tRow('総計（税込）',yen(c.total),'grand'));
  var pubEl0=document.getElementById('smp-buy-publish');
  var selfPub0=pubEl0?!pubEl0.checked:false;
  var pay0=selectedPay();
  if(selfPub0){panel.appendChild(tRow('月額料金','なし（ご自身で公開・運用）','sub'));}
  else{
    panel.appendChild(tRow('月額料金10,000円（毎月）','10,000円／月（税込）','sub'));
    var mn=document.createElement('div');mn.className='smp-total-row-note';
    mn.textContent=pay0==='銀行振込'?'※ 銀行振込の場合、月額料金は毎月の請求書払いです。':(pay0==='クレジットカード'?'※ 月額料金は、毎月カードに自動で請求されます。':'※ 月額料金は、お支払い方法に合わせて毎月お支払いいただきます。');
    panel.appendChild(mn);
  }
  var notes=['※ 総計は、初回にお支払いいただく制作費・オプション料金の合計です（月額料金は含みません）。','※ 金額はオプション単価表をもとにした目安です。正式なお見積もりはお問い合わせください。'];
  if(c.express)notes.push('※ 特急対応は、オプション割引を引いた後の合計金額に50%を加算しています。');
  else notes.push('※ 特急対応（合計金額＋50%）をご希望の場合は、購入手続きの画面で選べます。');
  state.contents.forEach(function(name){if(PRICE_NOTES[name])notes.push('※ '+PRICE_NOTES[name]);});
  var np=document.createElement('p');np.className='smp-total-note';np.textContent=notes.join(' ');
  panel.appendChild(np);
}
function renderTotal(){
  if(!tPanel||tPanel.hidden)return;
  renderTotalInto(tPanel);
}
if(tBtn&&tPanel){
  tBtn.addEventListener('click',function(){
    var open=tPanel.hidden;
    tPanel.hidden=!open;
    tBtn.setAttribute('aria-expanded',open?'true':'false');
    tBtn.textContent=open?'総計・内訳を閉じる':'総計・内訳を表示';
    if(open)renderTotal();
  });
}
/* ===== 作成モーダル内「購入手続き」導線（フッター右下のボタン＋購入画面） ===== */
var genOverlayEl=document.getElementById('smp-gen-overlay');
var gBuyBtn=document.getElementById('smp-gen-buy-btn');
var buyOverlay=document.getElementById('smp-buy-overlay');
var buySum=document.getElementById('smp-buy-sum');
var buyTotalPanel=document.getElementById('smp-buy-total-panel');
var buyForm=document.getElementById('smp-buy-form');
var buyFormView=document.getElementById('smp-buy-form-view');
var buyDoneView=document.getElementById('smp-buy-done-view');
function buySelText(id){var e=document.getElementById(id);if(!e||e.selectedIndex<0)return '';var o=e.options[e.selectedIndex];return o?o.textContent:'';}
function buySumRow(k,v){
  var r=document.createElement('div');r.className='smp-buy-sum-row';
  var ke=document.createElement('span');ke.className='k';ke.textContent=k;r.appendChild(ke);
  var ve=document.createElement('span');ve.className='v';ve.textContent=v;r.appendChild(ve);
  return r;
}
function buildBuySummary(){
  if(!buySum)return;
  buySum.innerHTML='';
  buySum.appendChild(buySumRow('選んだ型',state.type?state.type.name+'（'+state.type.for+'）':'未選択（任意）'));
  buySum.appendChild(buySumRow('選んだプラン',state.plan.name+'（'+planSummary(state.plan)+'）'));
  var contents=state.contents.length?state.contents.map(function(n){return contentLabel(n);}).join('、'):'なし（プランの基本内容のみ）';
  buySum.appendChild(buySumRow('載せたい内容',contents));
  var genreEl=document.getElementById('smp-genre'),industryEl=document.getElementById('smp-industry');
  var genre=(genreEl&&genreEl.value)?buySelText('smp-genre'):'';
  var industry=(industryEl&&industryEl.value)?buySelText('smp-industry'):'';
  var indText=[genre,industry].filter(function(s){return !!s;}).join(' ／ ');
  if(indText)buySum.appendChild(buySumRow('業種',indText));
  var pubSum=document.getElementById('smp-buy-publish');
  buySum.appendChild(buySumRow('公開・運用',pubSum&&!pubSum.checked?'ご自身で公開・運用（月額料金なし）':'DCにお任せ（月額10,000円・毎月）'));
  var expSum=document.getElementById('smp-buy-express');
  buySum.appendChild(buySumRow('特急対応',expSum&&expSum.checked?'希望する（合計金額＋50%）':'なし'));
  var colors=[];
  var bg=buySelText('smp-bgcolor');if(bg)colors.push('背景色：'+bg);
  var mc=buySelText('smp-maincolor');if(mc)colors.push('メインカラー：'+mc);
  var sc=buySelText('smp-subcolor');if(sc)colors.push('サブカラー：'+sc);
  if(colors.length)buySum.appendChild(buySumRow('カラー',colors.join(' ／ ')));
}
function openBuy(){
  if(!buyOverlay)return;
  buildBuySummary();
  if(buyTotalPanel)renderTotalInto(buyTotalPanel);
  renderGrand();
  hideSendErr();
  if(buyFormView)buyFormView.hidden=false;
  if(buyDoneView)buyDoneView.hidden=true;
  buyOverlay.hidden=false;
  buyOverlay.scrollTop=0;
  syncContract();
  if(window.requestAnimationFrame)requestAnimationFrame(syncTerms);
}
function closeBuy(){
  if(buyOverlay)buyOverlay.hidden=true;
  var co=document.getElementById('smp-contract-overlay');if(co)co.hidden=true;
  var to=document.getElementById('smp-terms-overlay');if(to)to.hidden=true;
}
if(gBuyBtn)gBuyBtn.addEventListener('click',openBuy);
['smp-buy-x','smp-buy-back','smp-buy-done-close'].forEach(function(id){
  var b=document.getElementById(id);
  if(b)b.addEventListener('click',closeBuy);
});
var genTotalPanel=document.getElementById('smp-gen-total-panel');
if(typeof genOverlayEl!=='undefined'&&genOverlayEl&&window.MutationObserver){
  new MutationObserver(function(){
    if(genOverlayEl.hidden){closeBuy();}
    /* 総計・内訳はフォーム側には出さず、生成モーダル内のボタン群エリアに表示する。
       モーダルが開くたび（＝サンプルを作り直すたび）に最新の選択内容で描画する。 */
    else if(genTotalPanel){renderTotalInto(genTotalPanel);}
  }).observe(genOverlayEl,{attributes:true,attributeFilter:['hidden']});
}
if(buyForm){
  buyForm.addEventListener('submit',function(ev){
    ev.preventDefault();
    if(smpBusy)return;
    hideSendErr();
    var ok=true;
    function mark(id,bad){
      var f=document.getElementById(id);
      var wrap=f?f.closest('.smp-buy-f'):null;
      if(wrap)wrap.classList.toggle('bad',bad);
      if(bad)ok=false;
    }
    var nameEl=document.getElementById('smp-buy-name');
    var emailEl=document.getElementById('smp-buy-email');
    var telEl=document.getElementById('smp-buy-tel');
    var agreeEl=document.getElementById('smp-buy-agree');
    mark('smp-buy-name',!nameEl||!nameEl.value.trim());
    mark('smp-buy-email',!emailEl||!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(emailEl.value.trim()));
    mark('smp-buy-tel',!!(telEl&&telEl.value.trim()&&!/^[0-9\-+() ]+$/.test(telEl.value.trim())));
    mark('smp-buy-agree',!agreeEl||!agreeEl.checked);
    ['smp-buy-c1','smp-buy-c2','smp-buy-c3'].forEach(function(id){var ce=document.getElementById(id);mark(id,!ce||!ce.checked);});
    var contractWrap=buyForm.querySelector('.smp-buy-f[data-f="contract"]');
    if(contractWrap)contractWrap.classList.toggle('bad',!contractComplete);
    if(!contractComplete)ok=false;
    var termsWrap=buyForm.querySelector('.smp-buy-f[data-f="terms"]');
    if(termsWrap)termsWrap.classList.toggle('bad',!termsRead);
    if(!termsRead)ok=false;
    var payVal=selectedPay();
    var payWrap=buyForm.querySelector('.smp-buy-f[data-f="pay"]');
    if(payWrap)payWrap.classList.toggle('bad',!payVal);
    if(!payVal)ok=false;
    var publishEl=document.getElementById('smp-buy-publish');
    var selfPublish=publishEl?!publishEl.checked:false;
    if(payVal==='クレジットカード'&&!selfPublish){
      var subAgreeEl=document.getElementById('smp-buy-sub-agree');
      mark('smp-buy-sub-agree',!subAgreeEl||!subAgreeEl.checked);
    }
    buyMissingShown=!ok;
    updateBuyRemain();
    if(!ok){
      var firstBad=buyForm.querySelector('.smp-buy-f.bad');
      if(firstBad)firstBad.scrollIntoView({block:'center',behavior:'smooth'});
      return;
    }
    var c=calcTotal();
    var shopEl=document.getElementById('smp-buy-shop');
    var invItems=[{kind:'plan',label:'基本料金：'+state.plan.name,amount:c.planPrice}];
    c.rows.forEach(function(row){if(row.amount==null)return;var lab=row.label;if(row.base)lab+='（基本料 '+yen(row.base)+'＋'+perText(row.name)+' '+yen(row.unit)+'）';else if(row.cnt>1)lab+='（'+perText(row.name)+' '+yen(row.unit)+'）';invItems.push({kind:'option',name:row.name,qty:row.cnt,label:lab,amount:row.amount});});
    if(c.disc>0)invItems.push({kind:'discount',label:'オプション割引（'+Math.round(c.rate*10)+'割引）',amount:-c.disc});
    if(c.express&&c.surcharge>0)invItems.push({kind:'express',label:'特急対応（割引後の合計金額の50%）',amount:c.surcharge}); /* 明細表示用。サーバーは加算せず金額一致のみ検証 */
    var gv2=function(id){var e=document.getElementById(id);return e?e.value.trim():'';};
    var contractData={date:gv2('smp-d-date'),shop:gv2('smp-d-shop'),corp:gv2('smp-d-corp'),name:gv2('smp-d-name'),address:gv2('smp-d-address'),shoploc:gv2('smp-d-shoploc'),tel:gv2('smp-d-tel'),email:gv2('smp-d-email'),checker:gv2('smp-d-checker'),sign:gv2('smp-d-sign')};
    var orderPayload={name:nameEl.value.trim(),shop:shopEl?shopEl.value.trim():'',email:emailEl.value.trim(),total:c.total,paymentMethod:payVal,planName:state.plan.name+'（'+planSummary(state.plan)+'）',items:invItems,contract:contractData,note:gv2('smp-buy-note2'),selfPublish:selfPublish,express:c.express};
    var placeInfo=window.miseruPlaceInfo?window.miseruPlaceInfo():null;
    if(placeInfo)orderPayload.placeInfo=placeInfo;
    var mailStatus=document.getElementById('smp-buy-mail-status');
    function showBuyDone(mode,mailFailed){
      var doneText=document.getElementById('smp-buy-done-text');
      var tt=yen(c.total);
      if(doneText){
        doneText.innerHTML='';
        var ln=function(t){doneText.appendChild(document.createTextNode(t));};
        var br=function(){doneText.appendChild(document.createElement('br'));};
        ln('お申し込みありがとうございます。');br();
        if(mode==='card'){
          ln('総計（税込）'+tt+'のクレジットカード決済が完了し、お申し込みを受け付けました。');br();
          if(mailFailed)ln('ご案内メールの送信に時間がかかっています。決済は完了していますので、担当者から改めてご連絡いたします。');
          else ln('領収書とヒアリングシートのご案内を、ご記入いただいたメールアドレス宛にお送りします。');
        }else if(mode==='bank'){
          ln('総計（税込）'+tt+'のお申し込みを受け付けました。');br();
          ln('請求書を、ご記入いただいたメールアドレス宛にお送りします。');br();
          ln('請求書の内容をご確認のうえ、記載の期日までに、下記の口座へお振込みください。ご入金の確認後に制作を始めます。');
        }else{
          ln('総計（税込）'+tt+'のお申し込みを受け付けました。');br();
          ln('お支払い方法について、担当者よりご連絡いたします。');
        }
        br();
        if(selfPublish)ln('月額料金はかかりません（ご自身で公開・運用）。');
        else if(mode==='bank')ln('月額料金10,000円（税込）は、毎月の請求書払いです。');
        else if(mode==='card')ln('月額料金10,000円（税込）は、毎月カードに自動で請求されます。');
        else ln('月額料金10,000円（税込）のお支払い方法も、あわせてご連絡いたします。');
      }
      if(buyFormView)buyFormView.hidden=true;
      if(buyDoneView)buyDoneView.hidden=false;
      if(buyOverlay)buyOverlay.scrollTop=0;
      var doneBank=document.getElementById('smp-buy-done-bank');
      if(doneBank)doneBank.hidden=mode!=='bank';
    }
    function showReceiptNo(res){
      var rEl=document.getElementById('smp-buy-done-receipt');
      if(!rEl||!res||typeof res.receiptNo!=='string'||!/^[0-9]{4}$/.test(res.receiptNo))return;
      rEl.textContent='受付番号: '+res.receiptNo;
      rEl.hidden=false;
    }
    function postOrder(payload,onOk,onNg){
      fetch(ORDER_MAIL_CONFIG.endpoint,{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(payload)})
      .then(function(r){return r.json();})
      .then(function(res){if(res&&res.ok){if(onOk)onOk(res);}else if(onNg)onNg(res);})
      .catch(function(){if(onNg)onNg(null);});
    }
    var addr=emailEl.value.trim();
    if(payVal==='クレジットカード'){
      /* カード払い：トークン化→ワーカーでSquare決済→成功した場合のみ注文を確定する */
      smpSetBusy(true,'決済処理中…');
      submitCardOrder(orderPayload,postOrder,function(res){
        smpSetBusy(false);
        /* emailSent:false = 決済は完了済みだがメール未送信。「送信済み」とは表示せず、担当者から連絡する旨を出す。duplicate:true は通常どおり完了扱い */
        var mailFailed=!!(res&&res.emailSent===false);
        showBuyDone('card',mailFailed);
        showReceiptNo(res);
        if(mailStatus)mailStatus.textContent=mailFailed?'決済は完了しています。ご案内メールの送信が確認できなかったため、担当者から改めてご連絡いたします。お急ぎの場合はお問い合わせフォームまたは公式LINEからご連絡ください。':'ご案内メール（領収書・ヒアリングシートのご案内）を、ご記入いただいたメールアドレス（'+addr+'）宛に送信しました。';
      });
      return;
    }
    /* 銀行振込・その他：送信が成功した後にだけ完了画面を出す。失敗時は完了にせず、再試行を案内する。
       同じ内容の再試行は同じ idempotencyKey で送り、二重受付を防ぐ。 */
    var sig=JSON.stringify(orderPayload);
    if(!BANK_IDEM.key||BANK_IDEM.sig!==sig){BANK_IDEM.key=newIdemKey();BANK_IDEM.sig=sig;}
    orderPayload.idempotencyKey=BANK_IDEM.key;
    smpSetBusy(true,'送信中…');
    postOrder(orderPayload,
      function(res){
        smpSetBusy(false);BANK_IDEM.key=null;BANK_IDEM.sig=null;
        showBuyDone(payVal==='銀行振込'?'bank':'other');
        showReceiptNo(res);
        if(mailStatus)mailStatus.textContent=(payVal==='銀行振込'?'ご案内メール（請求書・ヒアリングシートのご案内）':'ご案内メール')+'を、ご記入いただいたメールアドレス（'+addr+'）宛に送信しました。届かない場合は、迷惑メールフォルダもご確認ください。';
      },
      function(){
        smpSetBusy(false);
        showSendErr('送信できませんでした。お申し込みはまだ完了していません。通信環境をご確認のうえ、もう一度「この内容で申し込む」を押してください（同じ内容を再送しても、二重に受け付けられることはありません）。解決しない場合は、お問い合わせフォームまたは公式LINEからご連絡ください。');
      });
  });
  ['smp-buy-name','smp-buy-email','smp-buy-tel','smp-buy-agree','smp-buy-sub-agree','smp-buy-c1','smp-buy-c2','smp-buy-c3'].forEach(function(id){
    var f=document.getElementById(id);
    if(!f)return;
    var clear=function(){var w=f.closest('.smp-buy-f');if(w)w.classList.remove('bad');};
    f.addEventListener('input',clear);
    f.addEventListener('change',clear);
  });
}
/* ===== 購入画面：お支払い方法の選択・口座表示・完了メール送信 ===== */
var ORDER_MAIL_CONFIG={endpoint:'https://miseru-order-mail-copy.hrhk.workers.dev'};
var paySelect=document.getElementById('smp-buy-pay');
var bankBox=document.getElementById('smp-buy-bank');
function selectedPay(){
  return paySelect?paySelect.value:'';
}
function syncPay(){
  if(bankBox)bankBox.hidden=selectedPay()!=='銀行振込';
}
if(paySelect)paySelect.addEventListener('change',function(){
  syncPay();
  var w=paySelect.closest('.smp-buy-f');
  if(w)w.classList.remove('bad');
});
syncPay();
/* ===== 購入画面：契約書・第2部の主な契約条件の確認状態の制御 ===== */
var docFieldIds=['smp-d-date','smp-d-shop','smp-d-name','smp-d-address','smp-d-tel','smp-d-email','smp-d-checker','smp-d-sign'];
var docAgreeIds=['smp-d-agree1','smp-d-agree2'];
var contractStatus=document.getElementById('smp-buy-contract-status');
var contractStatusVal=document.getElementById('smp-buy-contract-status-val');
var termsBox=document.getElementById('smp-buy-terms-box');
var termsStatus=document.getElementById('smp-buy-terms-status');
var termsStatusVal=document.getElementById('smp-buy-terms-status-val');
var termsHint=document.getElementById('smp-buy-terms-hint');
var submitBtn=document.getElementById('smp-buy-submit');
var submitNote=document.getElementById('smp-buy-submit-note');
var termsRead=false;
var contractComplete=false;
var smpBusy=false;
var BANK_IDEM={key:null,sig:null};
function smpSetBusy(on,label){
  smpBusy=on;
  if(submitBtn){
    submitBtn.classList.toggle('is-busy',!!on);
    if(on)submitBtn.textContent=label||'送信中…';
    else submitBtn.textContent=selectedPay()==='クレジットカード'?'カードで支払って申し込む':'この内容で申し込む';
  }
  syncBuySubmit();
}
function showSendErr(msg){var e=document.getElementById('smp-buy-senderr');if(!e)return;e.textContent=msg;e.hidden=false;e.scrollIntoView({block:'center',behavior:'smooth'});}
function hideSendErr(){var e=document.getElementById('smp-buy-senderr');if(e){e.hidden=true;e.textContent='';}}
var sbCover=document.getElementById('smp-buy-sbcover');
if(sbCover)sbCover.addEventListener('click',function(){if(buyForm.requestSubmit)buyForm.requestSubmit();else buyForm.dispatchEvent(new Event('submit',{cancelable:true}));});
if(buyForm){buyForm.addEventListener('input',updateBuyRemain);buyForm.addEventListener('change',updateBuyRemain);}
function buyMissing(){
  var m=[];
  function v(id){var e=document.getElementById(id);return e?e.value.trim():'';}
  if(!v('smp-buy-name'))m.push('お名前');
  if(!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v('smp-buy-email')))m.push('メールアドレス');
  var tv=v('smp-buy-tel');
  if(tv&&!/^[0-9\-+() ]+$/.test(tv))m.push('電話番号（形式）');
  var pv=paySelect?paySelect.value:'';
  if(!pv)m.push('お支払い方法');
  var pubEl=document.getElementById('smp-buy-publish');
  var subEl=document.getElementById('smp-buy-sub-agree');
  if(pv==='クレジットカード'&&!(pubEl&&!pubEl.checked)&&!(subEl&&subEl.checked))m.push('月額料金の自動課金への同意');
  if(!contractComplete)m.push('契約書の確認');
  [['smp-buy-c1','契約条件への同意'],['smp-buy-c2','返金されないことの了承'],['smp-buy-c3','解約が1か月後に効力を生じることの了承']].forEach(function(p){var ce=document.getElementById(p[0]);if(!(ce&&ce.checked))m.push(p[1]);});
  if(!termsRead)m.push('第2部の主な契約条件の確認');
  var pr=document.getElementById('smp-buy-agree');
  if(!(pr&&pr.checked))m.push('個人情報の取り扱いへの同意');
  return m;
}
var buyMissingShown=false;
function updateBuyRemain(){
  var m=buyMissing();
  var r=document.getElementById('smp-buy-remain');
  if(r){r.hidden=!m.length;r.textContent=m.length?'あと'+m.length+'項目：'+m.join('／'):'';}
  var box=document.getElementById('smp-buy-missing');
  if(box){
    if(buyMissingShown&&m.length){
      box.innerHTML='';
      box.appendChild(document.createTextNode('次の項目が未完了です。'));
      var ul=document.createElement('ul');
      m.forEach(function(t){var li=document.createElement('li');li.textContent=t;ul.appendChild(li);});
      box.appendChild(ul);box.hidden=false;
    }else{box.hidden=true;if(!m.length)buyMissingShown=false;}
  }
}
function syncBuySubmit(){
  var privacyEl=document.getElementById('smp-buy-agree');
  var ok=!!(contractComplete&&termsRead&&privacyEl&&privacyEl.checked);
  if(submitBtn)submitBtn.disabled=!ok||smpBusy;
  if(submitNote)submitNote.style.display=ok?'none':'';
  updateBuyRemain();
}
function smpMarkContract(){
  docFieldIds.forEach(function(id){
    var f=document.getElementById(id);if(!f)return;
    var bad=!f.value.trim();
    if(!bad&&id==='smp-d-email')bad=!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(f.value.trim());
    f.classList.toggle('ct-bad',bad);
    if(bad)f.setAttribute('aria-invalid','true');else f.removeAttribute('aria-invalid');
  });
}
function syncContract(){
  smpMarkContract();
  var filled=docFieldIds.every(function(id){var f=document.getElementById(id);return !!(f&&f.value.trim());});
  if(filled){var emEl=document.getElementById('smp-d-email');if(!emEl||!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(emEl.value.trim()))filled=false;}
  if(filled){var agreed=docAgreeIds.every(function(id){var c=document.getElementById(id);return !!(c&&c.checked);});if(!agreed)filled=false;}
  contractComplete=filled;
  if(contractStatus)contractStatus.classList.toggle('off',!filled);
  if(contractStatusVal)contractStatusVal.textContent=filled?'✓ 確認済み':'未完了';
  if(filled){var cw=document.querySelector('.smp-buy-f[data-f="contract"]');if(cw)cw.classList.remove('bad');}
  syncBuySubmit();
}
function syncTerms(){
  if(!termsBox||termsRead)return;
  if(termsBox.clientHeight===0)return;
  if(termsBox.scrollTop+termsBox.clientHeight>=termsBox.scrollHeight-4){
    termsRead=true;
    if(termsStatus)termsStatus.classList.remove('off');
    if(termsStatusVal)termsStatusVal.textContent='✓ 確認済み';
    if(termsHint){termsHint.textContent='※ 最後まで確認できました。';termsHint.classList.add('done');}
    var tw=document.querySelector('.smp-buy-f[data-f="terms"]');if(tw)tw.classList.remove('bad');
    var ss=document.getElementById('smp-terms-screen-status');
    if(ss){ss.textContent='※ 最後まで確認できました。購入画面に戻ると「確認済み」と表示されます。';ss.classList.add('done');}
    syncBuySubmit();
  }
}
['smp-d-date','smp-d-shop','smp-d-corp','smp-d-name','smp-d-address','smp-d-shoploc','smp-d-tel','smp-d-email','smp-d-checker','smp-d-sign'].forEach(function(id){
  var f=document.getElementById(id);
  if(!f)return;
  f.addEventListener('input',syncContract);
  f.addEventListener('change',syncContract);
});
docAgreeIds.forEach(function(id){
  var c=document.getElementById(id);
  if(c)c.addEventListener('change',syncContract);
});
var privacyAgreeCb=document.getElementById('smp-buy-agree');
if(privacyAgreeCb)privacyAgreeCb.addEventListener('change',syncBuySubmit);
if(termsBox)termsBox.addEventListener('scroll',syncTerms);
(function(){var de=document.getElementById('smp-d-date');if(de&&!de.value){var d=new Date();de.value=d.getFullYear()+'年'+(d.getMonth()+1)+'月'+d.getDate()+'日';}})();
syncContract();
/* ===== 購入画面：アコーディオンと契約書・契約条件の別画面 ===== */
function smpAcc(btnId,panelId,onOpen){
  var b=document.getElementById(btnId),p=document.getElementById(panelId);
  if(!b||!p)return;
  b.addEventListener('click',function(){
    var open=p.hidden;
    p.hidden=!open;
    b.setAttribute('aria-expanded',open?'true':'false');
    var ic=b.querySelector('.smp-acc-ic');
    if(ic)ic.textContent=open?'－':'＋';
    if(open&&onOpen)onOpen();
  });
}
smpAcc('smp-buy-acc-sum-btn','smp-buy-sum',function(){buildBuySummary();});
smpAcc('smp-buy-acc-total-btn','smp-buy-total-panel',function(){renderTotalInto(buyTotalPanel);});
function smpResetAcc(){
  [['smp-buy-acc-sum-btn','smp-buy-sum'],['smp-buy-acc-total-btn','smp-buy-total-panel']].forEach(function(pair){
    var b=document.getElementById(pair[0]),p=document.getElementById(pair[1]);
    if(p)p.hidden=true;
    if(b){b.setAttribute('aria-expanded','false');var ic=b.querySelector('.smp-acc-ic');if(ic)ic.textContent='＋';}
  });
}
if(gBuyBtn)gBuyBtn.addEventListener('click',smpResetAcc);
var contractOverlay=document.getElementById('smp-contract-overlay');
var termsOverlay=document.getElementById('smp-terms-overlay');
function openLayer(o){if(!o)return;o.hidden=false;o.scrollTop=0;}
function closeLayer(o){if(o)o.hidden=true;}
var smpPairs=[['smp-buy-name','smp-d-name'],['smp-buy-shop','smp-d-shop'],['smp-buy-email','smp-d-email'],['smp-buy-tel','smp-d-tel']];
smpPairs.forEach(function(pair){
  var a=document.getElementById(pair[0]),b=document.getElementById(pair[1]);
  if(!a||!b)return;
  a.addEventListener('input',function(){b.value=a.value;});
  b.addEventListener('input',function(){a.value=b.value;var w=a.closest('.smp-buy-f');if(w)w.classList.remove('bad');});
});
var dNameEl=document.getElementById('smp-d-name'),dSignEl=document.getElementById('smp-d-sign');
if(dNameEl&&dSignEl){
  dNameEl.addEventListener('input',function(){dSignEl.value=dNameEl.value;});
  dSignEl.addEventListener('input',function(){
    dNameEl.value=dSignEl.value;
    var pf=document.getElementById('smp-buy-name');
    if(pf){pf.value=dSignEl.value;var w=pf.closest('.smp-buy-f');if(w)w.classList.remove('bad');}
  });
}
var contractOpenBtn=document.getElementById('smp-contract-open');
if(contractOpenBtn)contractOpenBtn.addEventListener('click',function(){
  smpPairs.forEach(function(pair){
    var a=document.getElementById(pair[0]),b=document.getElementById(pair[1]);
    if(a&&b&&a.value)b.value=a.value;
  });
  var dn=document.getElementById('smp-d-name'),ds=document.getElementById('smp-d-sign');
  if(dn&&ds&&dn.value&&!ds.value)ds.value=dn.value;
  openLayer(contractOverlay);
  syncContract();
});
['smp-contract-x','smp-contract-done'].forEach(function(id){
  var b=document.getElementById(id);
  if(b)b.addEventListener('click',function(){closeLayer(contractOverlay);syncContract();});
});
var termsOpenBtn=document.getElementById('smp-terms-open');
if(termsOpenBtn)termsOpenBtn.addEventListener('click',function(){
  openLayer(termsOverlay);
  if(window.requestAnimationFrame)requestAnimationFrame(syncTerms);
});
['smp-terms-x','smp-terms-done'].forEach(function(id){
  var b=document.getElementById(id);
  if(b)b.addEventListener('click',function(){closeLayer(termsOverlay);});
});
/* ===== 購入画面：同意3項目（契約書内のチェックと連動）・特急・月額表示の再計算 ===== */
(function(){
  var c1=document.getElementById('smp-buy-c1'),c2=document.getElementById('smp-buy-c2'),c3=document.getElementById('smp-buy-c3');
  var a1=document.getElementById('smp-d-agree1'),a2=document.getElementById('smp-d-agree2');
  if(c1&&a1){
    c1.addEventListener('change',function(){a1.checked=c1.checked;syncContract();});
    a1.addEventListener('change',function(){c1.checked=a1.checked;if(c1.checked){var w=c1.closest('.smp-buy-f');if(w)w.classList.remove('bad');}updateBuyRemain();});
  }
  if(c2&&c3&&a2){
    var from=function(){a2.checked=c2.checked&&c3.checked;syncContract();};
    c2.addEventListener('change',from);c3.addEventListener('change',from);
    a2.addEventListener('change',function(){c2.checked=a2.checked;c3.checked=a2.checked;updateBuyRemain();});
  }
})();
function renderGrand(){
  var g=document.getElementById('smp-buy-grand');if(!g)return;
  var c=calcTotal();g.innerHTML='';
  if(c.express){g.appendChild(tRow('小計（割引後の合計金額）',yen(c.subtotal),'sub'));g.appendChild(tRow('特急対応（割引後の合計金額の50%）','＋'+yen(c.surcharge),'sub'));}
  g.appendChild(tRow('総計（税込・初回のお支払い）',yen(c.total),'grand'));
  var pe=document.getElementById('smp-buy-publish');var selfPub=pe?!pe.checked:false;
  if(selfPub){g.appendChild(tRow('月額料金','なし（ご自身で公開・運用）','sub'));}
  else{
    g.appendChild(tRow('月額料金10,000円（毎月）','10,000円／月（税込）','sub'));
    var p=selectedPay();var mn=document.createElement('div');mn.className='smp-total-row-note';
    mn.textContent=p==='銀行振込'?'※ 銀行振込の場合、月額料金は毎月の請求書払いです。':(p==='クレジットカード'?'※ 月額料金は、毎月カードに自動で請求されます。':'※ 月額料金のお支払い方法は、お支払い方法の選択に合わせてご案内します。');
    g.appendChild(mn);
  }
}
function refreshTotals(){
  renderGrand();
  if(buyTotalPanel)renderTotalInto(buyTotalPanel);
  var gp=document.getElementById('smp-gen-total-panel');if(gp&&genOverlayEl&&!genOverlayEl.hidden)renderTotalInto(gp);
  renderTotal();
  buildBuySummary();
}
['smp-buy-express','smp-buy-publish','smp-buy-pay'].forEach(function(id){var e=document.getElementById(id);if(e)e.addEventListener('change',refreshTotals);});
renderGrand();
/* ===== 購入画面：Square カード決済（Web Payments SDK） =====
   カード情報は Square のホステッド入力欄でトークン化され、当サイトには触れない。
   Application ID / Location ID / 環境はワーカーの /config から取得する（未設定時は準備中表示）。 */
var SQUARE_STATE={status:'idle',card:null,payments:null,config:null,idemKey:null};
var cardStatusEl=document.getElementById('smp-card-status');
function setCardStatus(msg,info){
  if(!cardStatusEl)return;
  cardStatusEl.textContent=msg||'';
  cardStatusEl.classList.toggle('info',!!info);
}
function newIdemKey(){
  if(window.crypto&&crypto.randomUUID)return crypto.randomUUID();
  return 'xxxxxxxx-xxxx-4xxx-yxxx-xxxxxxxxxxxx'.replace(/[xy]/g,function(ch){var r=(Math.random()*16)|0;var v=ch==='x'?r:((r&0x3)|0x8);return v.toString(16);});
}
function loadSquareSdk(src,done){
  if(window.Square){done(null);return;}
  var s=document.createElement('script');
  s.src=src;s.async=true;
  s.onload=function(){done(null);};
  s.onerror=function(){done(new Error('sdk_load_failed'));};
  document.head.appendChild(s);
}
function initSquare(){
  if(SQUARE_STATE.status==='loading'||SQUARE_STATE.status==='ready'||SQUARE_STATE.status==='unconfigured')return;
  SQUARE_STATE.status='loading';
  setCardStatus('カード入力欄を準備しています…',true);
  fetch(ORDER_MAIL_CONFIG.endpoint+'/config')
  .then(function(r){return r.json();})
  .then(function(cfg){
    if(!cfg||!cfg.configured||!cfg.applicationId||!cfg.locationId){
      SQUARE_STATE.status='unconfigured';
      setCardStatus('カード決済は現在準備中です。お支払い方法に「銀行振込」をお選びください。',false);
      return;
    }
    SQUARE_STATE.config=cfg;
    var src=cfg.environment==='production'?'https://web.squarecdn.com/v1/square.js':'https://sandbox.web.squarecdn.com/v1/square.js';
    loadSquareSdk(src,function(err){
      if(err){SQUARE_STATE.status='error';setCardStatus('カード入力欄を読み込めませんでした。通信環境をご確認のうえ、再度お試しください。',false);return;}
      try{
        var payments=window.Square.payments(cfg.applicationId,cfg.locationId);
        SQUARE_STATE.payments=payments;
        payments.card({style:{'.input-container':{borderColor:'#8fa9c4',borderRadius:'10px'},'.input-container.is-focus':{borderColor:'#1a6fc9'},'.input-container.is-error':{borderColor:'#c43a3a'},'.message-text':{color:'#c43a3a'},'.message-icon':{color:'#c43a3a'},input:{color:'#1d2a38',fontSize:'17px'},'input::placeholder':{color:'#8fa5ba'}}}).then(function(card){
          SQUARE_STATE.card=card;
          card.attach('#smp-card-container').then(function(){
            SQUARE_STATE.status='ready';
            setCardStatus('',false);
          }).catch(function(){SQUARE_STATE.status='error';setCardStatus('カード入力欄の表示に失敗しました。時間をおいて再度お試しください。',false);});
        }).catch(function(){SQUARE_STATE.status='error';setCardStatus('カード入力欄の表示に失敗しました。時間をおいて再度お試しください。',false);});
      }catch(e){SQUARE_STATE.status='error';setCardStatus('カード入力欄の表示に失敗しました。時間をおいて再度お試しください。',false);}
    });
  })
  .catch(function(){SQUARE_STATE.status='error';setCardStatus('決済設定の取得に失敗しました。通信環境をご確認のうえ、再度お試しください。',false);});
}
function syncPublish(){
  var publishEl=document.getElementById('smp-buy-publish');
  var selfPublish=publishEl?!publishEl.checked:false;
  var subWrap=document.querySelector('.smp-buy-f[data-f="subagree"]');
  if(subWrap){subWrap.hidden=selfPublish;if(selfPublish)subWrap.classList.remove('bad');}
  if(typeof updateBuyRemain==='function')updateBuyRemain();
}
var publishCb=document.getElementById('smp-buy-publish');
if(publishCb)publishCb.addEventListener('change',syncPublish);
syncPublish();
function syncCardUI(){
  var isCard=selectedPay()==='クレジットカード';
  var cardBoxEl=document.getElementById('smp-buy-card');
  if(cardBoxEl)cardBoxEl.hidden=!isCard;
  var sb=document.getElementById('smp-buy-submit');
  if(sb)sb.textContent=isCard?'カードで支払って申し込む':'この内容で申し込む';
  if(isCard)initSquare();
}
if(paySelect)paySelect.addEventListener('change',syncCardUI);
syncCardUI();
updateBuyRemain();
function submitCardOrder(payload,postOrder,onSuccess){
  var submitBtnEl=document.getElementById('smp-buy-submit');
  function fail(msg){
    setCardStatus(msg,false);
    smpSetBusy(false);
    var box=document.getElementById('smp-buy-card');
    if(box)box.scrollIntoView({block:'center',behavior:'smooth'});
  }
  if(SQUARE_STATE.status==='unconfigured'){fail('カード決済は現在準備中です。お支払い方法に「銀行振込」をお選びください。');return;}
  if(SQUARE_STATE.status!=='ready'||!SQUARE_STATE.card){fail('カード入力欄の準備ができていません。少し待ってから再度お試しいただくか、別の支払い方法をお選びください。');return;}
  setCardStatus('カード決済を処理中です…',true);
  if(!SQUARE_STATE.idemKey)SQUARE_STATE.idemKey=newIdemKey();
  function proceedWithToken(token){
    payload.paymentSourceId=token;
    payload.idempotencyKey=SQUARE_STATE.idemKey;
    postOrder(payload,function(res){
      SQUARE_STATE.idemKey=null;
      setCardStatus('',false);
      onSuccess(res);
    },function(res){
      var msg='カード決済を完了できませんでした。カード情報をご確認のうえ、再度お試しください。この時点ではお申し込みは確定していません。';
      if(res&&res.error==='payment_not_configured')msg='カード決済は現在準備中です。別の支払い方法をお選びください。';
      fail(msg);
    });
  }
  function plainTokenize(){
    SQUARE_STATE.card.tokenize().then(function(result){
      if(!result||result.status!=='OK'){
        var msg='カード情報をご確認ください。';
        if(result&&result.errors&&result.errors.length&&result.errors[0].message)msg=result.errors[0].message;
        fail(msg);
        return;
      }
      proceedWithToken(result.token);
    }).catch(function(){fail('カード情報の確認中にエラーが発生しました。再度お試しください。');});
  }
  /* 自分で公開・運用するお客様は月額自動課金の対象外で、カード保存も行わないため、
     本人確認付き（保存前提）のトークン化はせず、通常のトークン化のみ行う。 */
  if(payload.selfPublish){plainTokenize();return;}
  /* 月額自動課金のためのカード保存に備え、本人確認（SCA）付きでトークン化する。
     確認付きトークン化に失敗した場合は、通常のトークン化にフォールバックして注文を止めない。 */
  var verificationDetails={
    amount:String(Math.floor(Number(payload.total)||0)),
    billingContact:{givenName:String(payload.name||''),email:String(payload.email||''),countryCode:'JP'},
    currencyCode:'JPY',
    intent:'CHARGE_AND_STORE',
    customerInitiated:true,
    sellerKeyedIn:false
  };
  SQUARE_STATE.card.tokenize(verificationDetails).then(function(result){
    if(!result||result.status!=='OK'){plainTokenize();return;}
    proceedWithToken(result.token);
  }).catch(function(){plainTokenize();});
}
var gSelStock=document.getElementById('smp-genre');
if(gSelStock)gSelStock.addEventListener('change',function(){renderCards();renderTotal();});
['smp-stock-on','smp-stock-off'].forEach(function(id){var r=document.getElementById(id);if(r)r.addEventListener('change',function(){renderCards();renderTotal();});});
/* ===== 入力の保持（戻る操作・再読み込み用）：sessionStorage（このタブの間だけ）。
   同意チェック・契約条件の確認・カード情報・作成済みサンプル画面は保存しない ===== */
(function(){
  var KEY='miseru_smp_v1',restoring=false,timer=null;
  var IDS=['smp-genre','smp-industry','smp-shopname','smp-catch','smp-gmaplink','smp-gmap-name','smp-gmap-coords','smp-maincolor','smp-subcolor','smp-bgcolor','smp-plan','smp-buy-name','smp-buy-shop','smp-buy-email','smp-buy-tel','smp-buy-when','smp-buy-note2','smp-buy-pay','smp-d-shop','smp-d-corp','smp-d-name','smp-d-address','smp-d-shoploc','smp-d-tel','smp-d-email','smp-d-checker','smp-d-sign'];
  function el(id){return document.getElementById(id);}
  function fire(e,t){e.dispatchEvent(new Event(t,{bubbles:true}));}
  function save(){
    if(restoring)return;
    try{
      var o={v:{},t:state.type?state.type.name:'',c:state.contents.slice(),n:JSON.parse(JSON.stringify(state.counts)),pub:!!(el('smp-buy-publish')&&el('smp-buy-publish').checked),exp:!!(el('smp-buy-express')&&el('smp-buy-express').checked),stock:!!(el('smp-stock-on')&&el('smp-stock-on').checked)};
      IDS.forEach(function(id){var e=el(id);if(e)o.v[id]=e.value;});
      sessionStorage.setItem(KEY,JSON.stringify(o));
    }catch(e){}
  }
  function sched(){if(restoring)return;clearTimeout(timer);timer=setTimeout(save,60);}
  function restore(){
    var raw=null,o=null;
    try{raw=sessionStorage.getItem(KEY);}catch(e){}
    if(!raw)return;
    try{o=JSON.parse(raw);}catch(e){return;}
    if(!o||!o.v)return;
    restoring=true;
    try{
      var v=o.v;
      function setv(id,fireIt){var e=el(id);if(e&&v[id]!=null){e.value=v[id];if(fireIt)fire(e,fireIt);}}
      setv('smp-genre','change');setv('smp-industry','change');
      ['smp-shopname','smp-catch','smp-gmaplink','smp-gmap-name','smp-gmap-coords'].forEach(function(id){setv(id);});
      ['smp-maincolor','smp-subcolor','smp-bgcolor'].forEach(function(id){setv(id,'change');});
      var so=el('smp-stock-on'),sf=el('smp-stock-off');
      if(o.stock&&so){so.checked=true;fire(so,'change');}else if(sf){sf.checked=true;}
      if(v['smp-plan']&&PLANS[v['smp-plan']]){planSel.value=v['smp-plan'];fire(planSel,'change');}
      if(o.t){var tp=TYPES.filter(function(x){return x.name===o.t;})[0];if(tp){state.type=tp;if(hidden)hidden.value=tp.name;}}
      (o.c||[]).forEach(function(name){
        if(CONTENTS.indexOf(name)<0)return;
        var chip=null;
        Array.prototype.forEach.call(chipsEl.querySelectorAll('.smp-chip'),function(ch){if(ch.textContent===name)chip=ch;});
        if(!chip)return;
        chip.click();
        var want=(o.n&&o.n[name])||1;
        if(COUNTS[name]&&chip.parentNode){var btns=chip.parentNode.querySelectorAll('.smp-step-btn');for(var k=1;k<want&&btns[1];k++)btns[1].click();}
      });
      ['smp-buy-name','smp-buy-shop','smp-buy-email','smp-buy-tel','smp-buy-when','smp-buy-note2','smp-d-shop','smp-d-corp','smp-d-name','smp-d-address','smp-d-shoploc','smp-d-tel','smp-d-email','smp-d-checker','smp-d-sign'].forEach(function(id){setv(id);});
      setv('smp-buy-pay','change');
      var pb=el('smp-buy-publish');if(pb){pb.checked=o.pub!==false;fire(pb,'change');}
      var ex=el('smp-buy-express');if(ex){ex.checked=!!o.exp;fire(ex,'change');}
      syncContract();
    }catch(e){}
    restoring=false;
  }
  restore();
  ['input','change','click'].forEach(function(t){document.addEventListener(t,sched,true);});
  window.addEventListener('pagehide',save);
})();
renderCards();syncContents();
})();

