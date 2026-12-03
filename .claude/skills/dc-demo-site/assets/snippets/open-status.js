/* 営業中バッジ（日本時間で判定）
   HTML側に必要なもの：
     <p class="status" id="status" role="status"><span class="dot"></span><span id="status-text">営業時間を確認しています</span></p>
     営業時間表の各行に <tr data-d="1">（0=日曜〜6=土曜）
   CSS例は assets/samples/soba-yuzuki/index.html の「営業状況バッジ」を参照。
   HOURS は place.json の hours から作る。休みの日は []、通し営業は1区間、中休みありは2区間。 */
const HOURS={0:[["11:00","15:00"]],1:[["11:00","15:00"],["17:30","20:00"]],2:[],3:[["11:00","15:00"],["17:30","20:00"]],4:[["11:00","15:00"],["17:30","20:00"]],5:[["11:00","15:00"],["17:30","20:00"]],6:[["11:00","20:00"]]};
const WD=["日","月","火","水","木","金","土"];
const toMin=s=>{const[h,m]=s.split(":").map(Number);return h*60+m};
function nowJST(){const p=new Intl.DateTimeFormat("en-US",{timeZone:"Asia/Tokyo",weekday:"short",hour:"2-digit",minute:"2-digit",hour12:false}).formatToParts(new Date());const g=t=>p.find(x=>x.type===t).value;return{d:["Sun","Mon","Tue","Wed","Thu","Fri","Sat"].indexOf(g("weekday")),m:(+g("hour")%24)*60+ +g("minute")}}
function nextOpen(d,m){for(let i=0;i<8;i++){const dd=(d+i)%7;for(const[s]of HOURS[dd]||[]){if(i>0||toMin(s)>m)return i===0?`本日 ${s}から`:i===1?`明日 ${s}から`:`${WD[dd]}曜 ${s}から`}}return""}
function renderStatus(){
  const {d,m}=nowJST(),el=document.getElementById("status"),tx=document.getElementById("status-text");
  const slots=HOURS[d]||[];const cur=slots.find(([s,e])=>m>=toMin(s)&&m<toMin(e));
  el.classList.remove("open","closed");
  if(cur){el.classList.add("open");tx.innerHTML=`<b>営業中</b>　${cur[1]}まで`}
  else if(!slots.length){el.classList.add("closed");tx.innerHTML=`<b>本日定休日</b>　${nextOpen(d,m)}`}
  else{el.classList.add("closed");tx.innerHTML=`<b>準備中</b>　${nextOpen(d,m)}`}
  document.querySelectorAll("tr[data-d]").forEach(r=>r.classList.toggle("today",+r.dataset.d===d));
}
renderStatus();setInterval(renderStatus,60000);
