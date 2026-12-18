<style>
.px{margin:1.5em 0;background:#eef4f0;color:#163e3d;font:16px/1.55 system-ui;border:1px solid #abc5b9;border-radius:12px;padding:clamp(14px,3.5vw,26px);font-variant-numeric:tabular-nums}
.px h4{font:normal 1.55em/1.18 Georgia;margin:0 0 12px;color:#124241}
.px label{display:block;font-weight:600;margin:10px 0 4px}.px input{width:100%;accent-color:#146760;min-height:22px;margin:6px 0 10px}
.px button{background:#fffefa;color:#174742;border:1px solid #709589;padding:6px 10px;border-radius:5px;margin:3px 3px 3px 0;cursor:pointer;font:inherit}
.px button:hover,.px button:focus-visible{background:#d2e4dc}
.px .px-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(142px,100%),1fr));gap:9px;margin:15px 0}
.px .px-grid div{text-align:center;padding:11px 6px;background:#fffefa;font-size:14px;border-radius:6px}
.px .px-grid b{display:block;font-weight:600;font-size:20px;color:#83371a}
.px small{display:block;margin-top:13px;color:#405c58;font-size:14px}
.px .px-duo{display:flex;flex-wrap:wrap;gap:20px;align-items:center}
.px .px-duo>div{flex:1 1 200px}
.px svg{display:block;margin:auto;width:100%;max-width:265px}
.px .px-line{background:#d1e2db;height:9px;border-radius:4px;margin:5px 0 14px;overflow:hidden}
.px .px-line i{display:block;height:100%;background:#12645f}
.px .px-lab{display:flex;gap:10px;justify-content:space-between}
</style>
<div class="px" id="pi-lab">
<h4>Which four readings survive?</h4>
<div class="px-duo"><div><label for="pi-a">Axis θ · <span id="pi-ao"></span></label><input type="range" min="0" max="180" step="any" id="pi-a" value="0">
<label for="pi-h">Imaginary shift h · <span id="pi-ho"></span></label><input type="range" min="-1" max="1" step="any" id="pi-h" value="0"></div>
<div><button type="button" id="pi-start">P1 reference</button><button type="button" id="pi-free">Lowest local cost</button><button type="button" id="pi-turn">Quarter turn</button>
<small>One retained input has (a, b, d, f) = (1, ½, 2, 1) and (x, y, r, t) = (1, 2, 1, −1). Its full interval is fixed at 2.75.</small></div></div>
<div class="px-grid" aria-live="polite"><div>a′<b>1</b></div><div>m′<b id="pi-m"></b></div><div>κ′<b id="pi-k"></b></div><div>ρ′<b id="pi-r"></b></div></div>
<div class="px-grid"><div>Selected interval<b id="pi-interval"></b></div><div>Complementary<b id="pi-rest"></b></div><div>Material cost (§5)<b id="pi-cost"></b></div></div>
<div id="pi-pass"></div>
<small>The test at the bottom holds the original source and translation fibers fixed. A tilted preference requires a fresh check of the base if the conditioning changes.</small>
</div>
<script>
(()=>{const g=k=>document.getElementById('pi-'+k),o=(k,v)=>g(k).textContent=v;
function draw(){let a=+g('a').value,h=+g('h').value,c=Math.cos(a*Math.PI/180),s=Math.sin(a*Math.PI/180),m=1.5-.5*h+.5*h*h,x=c+2*s,r=c-s+h*(s-2*c),l=3+m*m+2*x*r;
let cost=(344+16*h+32*h*h)*c*c+2*(24-80*h-16*h*h)*s*c+(136-48*h+176*h*h)*s*s;
o('ao',a.toFixed(3)+'°');o('ho',h.toFixed(4));
for(let [k,v] of Object.entries({m,k:x,r,interval:l,rest:2.75-l,cost}))o(k,v.toFixed(4));
o('pass',Math.abs(s)<1e-10&&Math.abs(h)<1e-10?'Passes the original vertical test.':'A discarded translation is now visible to the projector.')}
g('a').oninput=g('h').oninput=draw;for(let [k,a,h] of [['start',0,0],['free',94.20193386384094,.10127095608244514],['turn',90,0]])g(k).onclick=()=>{g('a').value=a;g('h').value=h;draw()};draw()})();
</script>
<!--CUT-->
<div class="px" id="focus-lab">
<h4>Two centrades share a selection</h4>
<div class="px-duo"><div>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 270 270" role="img" aria-label="Two weighted points on the doubled-angle circle. Their mean picks the preferred axis unless it lies at the center.">
<circle cx="135" cy="135" r="106" stroke="#90aba3" stroke-width="1.5" fill="#fffefa"/>
<path d="M15 135H255 M135 15V255" stroke="#92aca2" stroke-dasharray="3 5"/>
<line id="fc-chord" x1="241" y1="135" x2="82" y2="43.2" stroke="#a39884" stroke-width="2"/>
<line id="fc-result" x1="135" y1="135" x2="161.5" y2="89.1" stroke-width="4" stroke-linecap="round" stroke="#12584f"/>
<circle cx="135" cy="135" r="3" fill="#425350"/><circle cx="241" cy="135" r="6.5" fill="#454c82"/>
<circle id="fc-b" cx="82" cy="43.2" r="6.5" fill="#a04c24"/><circle id="fc-mean" cx="161.5" cy="89.1" r="6" fill="#12584f" stroke="white" stroke-width="1.5"/>
<g font-family="DejaVu Sans,sans-serif" font-size="12" fill="#364d46" text-anchor="middle"><text x="135" y="16">90°</text><text x="134" y="263">270°</text><text x="17" y="121">180°</text><text x="251" y="120">0°</text></g>
</svg>
</div><div>
<label for="fc-d">Separation of axes · <span id="fc-do"></span></label><input type="range" id="fc-d" min="0" max="90" value="60">
<label for="fc-p">First record weight · <span id="fc-po"></span></label><input type="range" id="fc-p" min="0" max="100" value="50">
<button type="button" id="fc-same">Aligned</button><button type="button" id="fc-two">Two equal</button><button type="button" id="fc-clash">Exact clash</button><button type="button" id="fc-index">Favor second</button>
<small>The purple point is fixed. The copper point moves at twice the separation angle. The green mean sets the axis by half of its angle.</small>
</div></div>
<div class="px-grid" aria-live="polite"><div>Selected θ<b id="fc-angle"></b></div><div>Agreement ρ<b id="fc-rho"></b></div><div>Variance Δ<b id="fc-delta"></b></div><div>Cost to hold P1<b id="fc-cost"></b></div></div>
<div id="fc-explain"></div><small><a href="#weak-lab">Go to the weak comparison below and select “Use two-centrade variance”</a>. The button changes only the test input. A physical transfer law is still needed.</small>
</div>
<script>
(()=>{const g=k=>document.getElementById('fc-'+k),o=(k,v)=>g(k).textContent=v;
function draw(){let d=+g('d').value,p=+g('p').value/100,c=Math.cos(d*Math.PI/90),s=Math.sin(d*Math.PI/90),x=p+(1-p)*c,y=(1-p)*s,r=Math.min(1,Math.hypot(x,y)),delta=1-r*r;
o('do',d+'°');o('po',(p*100).toFixed(0)+'%');o('rho',r.toFixed(5));o('delta',delta.toFixed(5));o('cost',Math.max(0,104*(r-x)).toFixed(4));
o('angle',r<1e-10?'Any axis':(Math.atan2(y,x)*90/Math.PI).toFixed(2)+'°');
for(let [k,xx,yy] of [['chord',c,s],['result',x,y],['b',c,s],['mean',x,y]]){
let dot=k==='b'||k==='mean';g(k).setAttribute(dot?'cx':'x2',135+106*xx);g(k).setAttribute(dot?'cy':'y2',135-106*yy)}
o('explain',r<1e-10?'The axis preference cancels completely. Only the imaginary shift is fixed.':delta<1e-10?'The retained records are pure in the axis comparison.':'The preferred axis and a nonzero disagreement can coexist.')}
g('p').oninput=g('d').oninput=draw;
for(let [k,d,p] of [['same',0,50],['two',60,50],['clash',90,50],['index',90,25]])g(k).onclick=()=>{g('p').value=p;g('d').value=d;draw()};draw()})();
</script>
<!--CUT-->
<div class="px" id="weak-lab">
<h4>Change range and visibility separately</h4>
<label for="wk-d">Axis variance Δ · <span id="wk-do"></span></label><input type="range" min="0" max="1" step="any" id="wk-d" value=".25">
<button type="button" id="wk-use">Use two-centrade variance</button><button type="button" id="wk-quarter">Set Δ to ¼</button>
<div class="px-grid" aria-live="polite"><div>m<sub>Z</sub> / M<sub>*</sub><b id="wk-m"></b></div><div>Range in 1 / M<sub>*</sub><b id="wk-l"></b></div><div>m<sub>h</sub> / m<sub>h,*</sub><b id="wk-h"></b></div></div>
<div class="px-lab"><span>Relative probe residue</span><b id="wk-rel"></b></div><div class="px-line"><i id="wk-br"></i></div>
<div class="px-lab"><span>Mean probe residue</span><b id="wk-mean"></b></div><div class="px-line"><i id="wk-bm" style="background:#a04c24"></i></div>
<div class="px-lab"><span>Cross residue</span><b id="wk-cross"></b></div><div class="px-line"><i id="wk-bc" style="background:#4b508b"></i></div>
<div id="wk-msg"></div>
<small>Tree-level illustration at fixed original potential, with residues divided by R*. The bars show three matrix entries. They are not probabilities. At Δ = 0 the canonical normalization fails and the physical predictions are withheld.</small>
</div>
<script>
(()=>{const g=k=>document.getElementById('wk-'+k),o=(k,v)=>g(k).textContent=v;
function draw(){const d=+g('d').value,m=Math.sqrt(d);o('do',d.toFixed(5));
o('m',d?m.toFixed(5):'—');o('l',d?(1/m).toFixed(4):'—');o('h',d?(1/m).toFixed(4):'—');
for(let [k,b,v] of [['rel','br',d*d],['mean','bm',(1-d)*(1-d)],['cross','bc',d*(1-d)]]){o(k,d?v.toFixed(6):'—');g(b).style.width=(d?v*100:0)+'%'}
o('msg',d?'Both probes share a pole whenever both overlaps are nonzero.':'The scalar kinetic coefficient has vanished. This endpoint requires a new analysis.')}
g('d').oninput=draw;g('quarter').onclick=()=>{g('d').value=.25;draw()};g('use').onclick=()=>{let p=+document.getElementById('fc-p').value/100,d=+document.getElementById('fc-d').value*Math.PI/180;g('d').value=Math.max(0,Math.min(1,4*p*(1-p)*Math.sin(d)**2));draw()};draw()})();
</script>

<!--CUT-->
<div class="px" id="weight-lab">
<h4>Let the two weights settle</h4>
<p>The two reference axes sit 30° to either side of the P1 axis. Both start with equal prior weight.</p>
<label for="bt-b">Inverse cost scale β / β<sub>c</sub> · <span id="bt-bo"></span></label>
<input type="range" id="bt-b" min="0.05" max="4" step="0.01" value="2">
<button type="button" id="bt-half">Below threshold</button><button type="button" id="bt-at">Threshold</button><button type="button" id="bt-after">Twice threshold</button><button type="button" id="bt-swap">Reflect branch</button>
<div class="px-grid" aria-live="polite"><div>Free plane weights<b id="bt-p"></b></div><div>Free plane θ<b id="bt-a"></b></div><div>Free variance Δ<b id="bt-d"></b></div></div>
<div class="px-lab"><span>Free plane · first weight</span><span id="bt-w"></span></div><div class="px-line"><i id="bt-bar"></i></div>
<div class="px-lab"><span>Fixed P1 · first weight</span><span>50%</span></div><div class="px-line"><i style="width:50%;background:#4b508b"></i></div>
<div id="bt-msg"></div><small>The fixed plane keeps θ = 0 and Δ = ¾. These are record weights. The gravitational mass coefficient is held separate.</small>
</div>
<script>
(()=>{const g=k=>document.getElementById('bt-'+k),o=(k,v)=>g(k).textContent=v;let sign=1;
function draw(){let b=+g('b').value,q=0;
if(b>1){let l=0,r=1;for(let i=0;i<58;i++){let x=(l+r)/2;if(Math.atanh(x)*Math.sqrt(1+3*x*x)>b*x)r=x;else l=x}q=sign*(l+r)/2}
let p=50*(1+q),a=-Math.atan(Math.sqrt(3)*q)*90/Math.PI,d=.75*(1-q*q);
o('bo',b.toFixed(2));o('p',p.toFixed(1)+' / '+(100-p).toFixed(1)+'%');o('a',a.toFixed(2)+'°');o('d',d.toFixed(5));o('w',p.toFixed(2)+'%');g('bar').style.width=p+'%';
g('swap').disabled=b<=1;
o('msg',b>1?'Two minima have the same cost. Reflect the branch to see the other choice.':'Both choices of gravity constraint give the same weights in this range.')}
g('b').oninput=draw;for(let [k,b] of [['half',.5],['at',1],['after',2]])g(k).onclick=()=>{g('b').value=b;draw()};g('swap').onclick=()=>{sign=-sign;draw()};draw()})();
</script>
