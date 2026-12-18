<style>
.mx{padding:clamp(14px,3vw,26px);margin:1.5em 0;background:#edf3ef;border:1px solid #bacfc6;border-radius:12px;font:16px/1.5 system-ui;color:#123d39;font-variant-numeric:tabular-nums}
.mx h4{font:normal 1.5em Georgia;margin:0 0 14px}
.mx label{display:block;font-weight:600}.mx input{width:100%;accent-color:#11645e;margin:14px 0}
.mx select,.mx button{font:inherit;padding:6px 9px;border:1px solid #789a93;border-radius:5px;color:#123d39;background:white;margin:4px 3px 4px 0;max-width:100%}.mx button:hover,.mx button:focus-visible{background:#d8ebe3;cursor:pointer}
.mx .read{display:grid;gap:9px;grid-template-columns:repeat(auto-fit,minmax(min(140px,100%),1fr));margin:12px 0}
.mx .read div{padding:11px;background:#fffefa;border-radius:5px;text-align:center;font-size:14px}
.mx .read strong{display:block;font-size:20px;color:#86451f}
.mx .strip{height:12px;border-radius:3px;background:#d2e1db;position:relative;margin:7px 0 10px}
.mx .strip span{height:100%;background:#0d6359;display:block;position:absolute;border-radius:3px}
.mx .strip:after{content:"";position:absolute;left:50%;height:18px;width:1px;background:#405354;top:-3px}
.mx .str{display:flex;justify-content:space-between;gap:5px}
.mx small{display:block;color:#485e5a;margin-top:12px;font-size:14px}
</style>
<div class="mx" id="record-lab">
<h4>Keep the difference, adjust the common reading</h4>
<label for="mx-pair">Pair <span id="mx-ids"></span> · projected direction <span id="mx-nh"></span></label>
<input type="range" id="mx-pair" min="1" max="10" value="1">
<label for="mx-entry">One varied component in the ordinary frame</label>
<select id="mx-entry"><option value="4">mm · transverse</option><option value="0">aa</option><option value="1">am</option><option value="2">ax</option><option value="3">ar</option><option value="5">mx</option><option value="6">mr</option><option value="7">xx</option><option value="8">xr</option><option value="9">rr</option></select>
<label for="mx-strain">Component variation · <span id="mx-h"></span></label><input id="mx-strain" type="range" min="-0.1" max="0.1" step=".005" value=".08">
<label for="mx-shared">First response including orientation · <span id="mx-sh"></span></label><input id="mx-shared" type="range" min="-.8" max=".8" step="any" value=".12">
<button id="mx-balance" type="button">Let orientation adjust</button><button id="mx-home" type="button">First example</button>
<div class="str"><span>First record</span><b id="mx-o1"></b></div><div class="strip"><span id="mx-bar1"></span></div>
<div class="str"><span>Partner record</span><b id="mx-o2"></b></div><div class="strip"><span id="mx-bar2"></span></div>
<div class="read" aria-live="polite"><div>Difference<strong id="mx-diff"></strong></div><div>Pair cost<strong id="mx-cost"></strong></div><div>Minimum cost<strong id="mx-min"></strong></div></div>
<small>These are first variations with zero target shift. Moving the common reading changes both bars equally. Balancing puts them at opposite values. The difference stays fixed. The bars share an automatic scale centered at zero.</small>
</div>
<script>
(()=>{const g=k=>document.getElementById('mx-'+k),v=k=>+g(k).value,o=(k,t)=>g(k).textContent=t,data=__TABLE__;
function show(balance=false){
const i=v('pair')-1,[n,row]=data[i],h=v('strain'),d=row[v('entry')]*h;
if(balance===true)g('shared').value=-d/2;
let a=v('shared'),b=a+d,m=Math.max(.05,Math.abs(a),Math.abs(b));
o('ids',(i+1)+' and '+(i+21));o('nh','('+n.join(', ')+')');o('h',h.toFixed(3));o('sh',a.toFixed(5));
for(let [k,t] of [['1',a],['2',b]]){
 o('o'+k,t.toFixed(5));let style=g('bar'+k).style;
 style.width=(Math.abs(t)*50/m)+'%';style.left=(50+Math.min(t,0)*50/m)+'%';style.background=t<0?'#984a22':'#11665e'}
o('diff',d.toFixed(5));o('cost',((a*a+b*b)/2).toFixed(7));o('min',(d*d/4).toFixed(7))}
for(let k of ['pair','strain','shared','entry'])g(k).oninput=()=>show();
g('home').onclick=()=>{for(let [k,t] of Object.entries({pair:1,strain:.08,shared:.12,entry:4}))g(k).value=t;show()};
g('balance').onclick=()=>show(true);show()})();
</script>
<!--CUT-->
<div class="mx" id="joint-lab">
<h4>How far does a second set of records move λ?</h4>
<label for="mx-goal">Preferred signed contrast · <span id="mx-aim"></span></label>
<input id="mx-goal" type="range" min="1" max="3" step=".01" value="3">
<label for="mx-stiff">Record stiffness K · <span id="mx-ko"></span></label>
<input id="mx-stiff" type="range" min="0" max=".30" step=".01" value=".16">
<button type="button" id="mx-off">Old comparison alone</button><button type="button" id="mx-agree">Agreement</button><button type="button" id="mx-shift">Worked example</button>
<div class="read" aria-live="polite"><div>Stationary ϖ<strong id="mx-contrast"></strong></div><div>Weight λ<strong id="mx-plus"></strong></div><div>Weight 1 − λ<strong id="mx-minus"></strong></div></div>
<div class="str"><span>ϖ = 1</span><span>Old optimum · 2</span><span>3</span></div>
<div class="strip"><span id="mx-shiftbar"></span></div>
<small>Fixed frame mismatch factor 2 and phase agreement 1. The colored interval measures the shift from the old optimum. The equation is strictly increasing over these control ranges. The preferred value and stiffness are trial inputs.</small>
</div>
<script>
(()=>{const g=k=>document.getElementById('mx-'+k),o=(k,t)=>g(k).textContent=t;
function show(){
let d=+g('goal').value,k=+g('stiff').value,lo=1,hi=3;
for(let i=0;i<55;i++){let v=(lo+hi)/2;if(v-2+k*v*v*(v-d)<0)lo=v;else hi=v}
let v=(lo+hi)/2;o('aim',d.toFixed(2));o('ko',k.toFixed(2));o('contrast',v.toFixed(6));o('plus',((1+v)/2).toFixed(6));o('minus',((1-v)/2).toFixed(6));
let s=g('shiftbar').style;s.width=(Math.abs(v-2)*50)+'%';s.left=(Math.min(50,(v-1)*50))+'%';s.background=v<2?'#984a22':'#11665e'}
for(let [b,d,k] of [['off',3,0],['agree',2,.16],['shift',3,.16]])g(b).onclick=()=>{g('goal').value=d;g('stiff').value=k;show()};
g('goal').oninput=g('stiff').oninput=show;show()})();
</script>
