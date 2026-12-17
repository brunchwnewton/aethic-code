<div id="pair768" class="f768">
<style>
.f768{border:1px solid #afc8bf;border-radius:8px;margin:1.55rem 0;padding:1.25rem;background:white;font:15px/1.48 system-ui;color:#243e40}
.f768 h4{font:normal 1.65rem/1.2 Georgia,serif;color:#104d48;margin:.3rem 0 .6rem}
.f768 .over{font-size:.75rem;text-transform:uppercase;letter-spacing:.12em;font-weight:700;color:#93421b}
.f768 .tiles,.f768 .sl,.f768 .figures{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:.65rem;margin:1rem 0}
.f768 .tiles>div{border:1.5px solid #c8d8d2;text-align:center;background:#fafaf7;padding:.65rem .15rem;border-radius:5px;font-size:.9rem}
.f768 .tiles>div.on{background:#e6f3ef;border-color:#137167;box-shadow:inset 0 -3px #137167}
.f768 .tiles svg{width:100%;display:block;max-width:165px;margin:0 auto}
.f768 svg text{font:600 16px system-ui;fill:#173c3d;text-anchor:middle;dominant-baseline:middle}
.f768 .btn{display:flex;flex-wrap:wrap;gap:.4rem}
.f768 button{border:1px solid #56877e;padding:.54rem .78rem;color:#104d48;background:#fff;border-radius:5px;font:600 .87rem system-ui;cursor:pointer}
.f768 button:first-child{color:#fff;background:#105b55}
.f768 button:hover{color:white;background:#0c413e}
.f768 :focus-visible{outline:3px solid #c16c3f;outline-offset:2px}
.f768 .say{background:#f6f0e5;border-left:3px solid #b3622c;padding:.82rem;margin-top:1rem}
.f768 .caption{font-size:.89rem;color:#49605d;margin:.72rem 0 0}
.f768 .sl label{font-weight:600;font-size:.88rem}
.f768 .sl input{display:block;width:100%;accent-color:#0b635d;cursor:pointer;margin:.62rem 0}
.f768 output{display:block;color:#8c411a;font-variant-numeric:tabular-nums}
.f768 .wrow{display:grid;grid-template-columns:5.5rem 1fr 6rem;gap:.6rem;align-items:center;margin:.7rem 0}
.f768 .wrow output{text-align:right;font-size:.9rem}
.f768 .track{background:#eff2ee;border-radius:3px}
.f768 .bar{display:block;background:#146d65;height:15px;border-radius:3px}
.f768 .figures>div{border-top:1.5px solid #b3cdc4;font-size:.85rem;padding-top:.55rem}
.f768 .figures output{font-size:1.08rem;font-weight:600;overflow-wrap:anywhere}
@media(max-width:615px){.f768{padding:.82rem}.f768 .tiles{gap:.28rem}.f768 .tiles>div{font-size:.73rem}.f768 .sl{grid-template-columns:1fr;gap:.5rem}.f768 .sl label output{float:right}.f768 .figures{grid-template-columns:1fr}.f768 .figures output{float:right;font-size:.9rem}.f768 .wrow{grid-template-columns:4rem 1fr 5.25rem;gap:.35rem;font-size:.8rem}.f768 .wrow output{font-size:.8rem}}
@media print{.f768 .btn,.f768 input{display:none}.f768{break-inside:avoid}}
</style>
<div class="over">Experiment 1 · The four records</div>
<h4>Change which records belong together</h4>
<div class="tiles" aria-label="The three possible pairings">
<div id="pr0"><strong>P₀ · 12 | 34</strong><svg viewBox="0 0 140 115" role="img" aria-label="1 paired to 2 and 3 paired to 4"><path d="M27 26H113" stroke="#10655e" stroke-width="4"/><path d="M27 89H113" stroke="#ae5a27" stroke-width="4" stroke-dasharray="7 3"/></svg><span>Vector</span></div>
<div id="pr1"><strong>P₁ · 13 | 24</strong><svg viewBox="0 0 140 115" role="img" aria-label="1 paired to 3 and 2 paired to 4"><path d="M27 26V89" stroke="#10655e" stroke-width="4"/><path d="M113 26V89" stroke="#ae5a27" stroke-width="4" stroke-dasharray="7 3"/></svg><span>First spinor</span></div>
<div id="pr2"><strong>P₂ · 14 | 23</strong><svg viewBox="0 0 140 115" role="img" aria-label="1 paired to 4 and 2 paired to 3"><path d="M27 26L113 89" stroke="#10655e" stroke-width="4"/><path d="M113 26L27 89" stroke="#ae5a27" stroke-width="4" stroke-dasharray="7 3"/></svg><span>Second spinor</span></div>
</div>
<div class="btn"><button type="button" id="pr-cycle">Apply J′ then J</button><button type="button" id="pr-j">J only</button><button type="button" id="pr-k">J′ only</button><button type="button" id="pr-e">Exchange E</button><button type="button" id="pr-reset">Reset</button></div>
<div class="say" id="pr-say" aria-live="polite"></div>
<p class="caption">E changes labels within the description while leaving the pairing intact. Three applications of the combined move return all four labels. The names under the diagrams refer to the triality table in §3.</p>
<script>
(()=>{
const get=id=>document.getElementById('pr'+id);
const slots=[[27,26],[113,26],[27,89],[113,89]];
for(let i=0;i<3;i++){
 const svg=get(i).querySelector('svg');
 for(let k=0;k<4;k++){
  const [x,y]=slots[k];
  const dot=document.createElementNS('http://www.w3.org/2000/svg','circle');
  const txt=document.createElementNS('http://www.w3.org/2000/svg','text');
  for(const [name,val] of Object.entries({cx:x,cy:y,r:16,fill:'white',stroke:'#708f89'}))dot.setAttribute(name,val);
  txt.setAttribute('x',x);txt.setAttribute('y',y+1);txt.textContent=k+1;
  svg.appendChild(dot);svg.appendChild(txt);
 }
}
const id=[1,2,3,4],J=[4,3,1,2],K=[4,1,2,3],E=[3,4,1,2],apply=(a,b)=>b.map(i=>a[i-1]);
let cur=id;
function show(label){
 const ix=cur[cur.indexOf(1)^1]-2;
 for(let k=0;k<3;k++){get(k).classList.toggle('on',ix===k);get(k).setAttribute('aria-current',ix===k?'true':'false')}
 get('-say').textContent=label+' · '+cur.slice(0,2).join('')+' | '+cur.slice(2).join('')+' belongs to '+['P₀','P₁','P₂'][ix]+'.';
}
for(const [key,move,label] of [['cycle',apply(J,K),'J′ then J'],['j',J,'J'],['k',K,'J′'],['e',E,'E']]){
 get('-'+key).onclick=()=>{cur=apply(move,cur);show(label)}
}
get('-reset').onclick=()=>{cur=id;show('Start')};show('Start');
})();
</script>
</div>
