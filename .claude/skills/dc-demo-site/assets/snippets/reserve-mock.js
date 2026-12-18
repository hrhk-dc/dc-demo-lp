/* ネット予約のイメージ（見本。送信はしない。料金・プランのタグは付けない）
   open-status.js の HOURS / WD / toMin / nowJST を先に読み込んでおくこと。
   HTML側に必要なもの：
     <form class="rv-box" onsubmit="return false">
       <div class="chips" id="rv-days"></div>
       <button type="button" id="rv-minus">−</button><output id="rv-n">2人</output><button type="button" id="rv-plus">＋</button>
       <div class="chips" id="rv-times"></div>
       <button type="submit" id="rv-go">この内容で予約する</button>
       <p id="rv-msg" role="status"></p>
     </form>
   美容室・整体では「人数」を「メニュー」の選択に置き換える。 */
(function(){
  const days=document.getElementById("rv-days"),times=document.getElementById("rv-times");
  let n=2,selDay=null,selTime=null;const {d}=nowJST();
  for(let i=0;i<10;i++){const dd=(d+i)%7,dt=new Date(Date.now()+i*864e5);const b=document.createElement("button");b.type="button";
    b.innerHTML=`${i===0?"今日":i===1?"明日":(dt.getMonth()+1)+"/"+dt.getDate()}<small>${WD[dd]}</small>`;
    if(!(HOURS[dd]||[]).length){b.disabled=true;b.title="定休日"}
    b.onclick=()=>{selDay=dd;days.querySelectorAll("button").forEach(x=>x.setAttribute("aria-pressed","false"));b.setAttribute("aria-pressed","true");buildTimes()};
    b.setAttribute("aria-pressed","false");days.appendChild(b)}
  function buildTimes(){times.innerHTML="";selTime=null;for(const[s,e]of HOURS[selDay]||[]){for(let t=toMin(s);t<=toMin(e)-60;t+=30){const b=document.createElement("button");b.type="button";const lbl=`${Math.floor(t/60)}:${String(t%60).padStart(2,"0")}`;b.textContent=lbl;b.setAttribute("aria-pressed","false");b.onclick=()=>{selTime=lbl;times.querySelectorAll("button").forEach(x=>x.setAttribute("aria-pressed","false"));b.setAttribute("aria-pressed","true")};times.appendChild(b)}}}
  const first=[...days.querySelectorAll("button")].find(b=>!b.disabled);first&&first.click();
  const out=document.getElementById("rv-n");
  document.getElementById("rv-minus").onclick=()=>{n=Math.max(1,n-1);out.textContent=n+"人"};
  document.getElementById("rv-plus").onclick=()=>{n=Math.min(12,n+1);out.textContent=n+"人"};
  document.getElementById("rv-go").onclick=()=>{document.getElementById("rv-msg").textContent=selTime?`${n}人・${selTime}で受け付けるイメージです（サンプルのため予約は送信されません）`:"時間を選んでください"};
})();
