<style>
.rc{background:#f0f5f1;border:1px solid #bfd3c8;border-radius:12px;padding:clamp(14px,3vw,26px);margin:1.6em 0;font:16px/1.55 system-ui;color:#163e3c;font-variant-numeric:tabular-nums}
.rc h4{font:normal 1.5em Georgia;color:#123f3c;margin:0 0 14px}
.rc label{display:block;font-weight:600}
.rc input{display:block;width:100%;accent-color:#126361;margin:12px 0 18px}
.rc button{background:#fffefa;color:#15413d;padding:7px 12px;border:1px solid #8caea5;border-radius:6px;cursor:pointer;margin:2px;font:inherit}
.rc button:hover,.rc button:focus-visible{background:#d5e8e4}
.rc .rc-row{display:flex;gap:14px;flex-wrap:wrap;margin:16px 0;align-items:center}
.rc-row>div{flex:1 1 180px}
.rc-row svg{max-width:285px;width:100%;display:block;margin:auto}
.rc .rc-scores{display:flex;gap:8px;flex-wrap:wrap;margin:15px 0}
.rc-scores>div{flex:1 1 90px;padding:10px;background:#fffefa;border-radius:5px;text-align:center;font-size:14px}
.rc-scores b{display:block;font-size:19px;font-weight:600;color:#87431d}
.rc .rc-mat{display:grid;grid-template-columns:repeat(3,1fr);text-align:center;font:500 clamp(14px,2vw,18px)/2.5 monospace;background:#fffefa;padding:6px;border-inline:2px solid #275c56;border-radius:10px}
.rc small{display:block;font-size:14px;color:#476660;margin-top:12px}
</style>
<div class="rc" id="matrix-lab">
<h4>Turn one direction inside L</h4>
<div class="rc-row"><div>
<label for="rc-angle">Relative angle ϑ · <span id="rc-deg"></span></label><input type="range" min="0" max="180" value="60" id="rc-angle">
<label for="rc-size">Pair length R · <span id="rc-sizeout"></span></label><input type="range" min="0" max="1.5" step="0.01" value="1" id="rc-size">
</div><div><div class="rc-mat" aria-label="Matrix X in the diagonal basis">
<span>1</span><span>0</span><span id="rc-c1"></span><span>0</span><span>−1</span><span id="rc-c2"></span><span id="rc-n1"></span><span id="rc-n2"></span><span>0</span>
</div></div></div>
<button type="button" id="rc-aligned">Aligned</button><button type="button" id="rc-perp">Perpendicular</button><button type="button" id="rc-opp">Opposed</button><button type="button" id="rc-null">Set R = 1</button>
<div class="rc-scores" aria-live="polite"><div>½ tr X²<b id="rc-Q"></b></div><div>⅓ tr X³<b id="rc-D"></b></div><div>det X<b id="rc-det"></b></div></div>
<small>Try all three angles at R = 1. Every arrow is metric-null. Only the perpendicular case has zero determinant here, and even there X² has a nonzero bottom diagonal entry.</small>
</div>
<script>
(()=>{const g=k=>document.getElementById('rc-'+k),show=(k,v)=>g(k).textContent=v,fmt=x=>(Math.round(x*1e10)/1e10).toFixed(4);
function draw(){const z=+g('angle').value,R=+g('size').value,h=z*Math.PI/360,a=R*Math.cos(h),b=R*Math.sin(h),x=[[1,0,a],[0,-1,b],[-a,-b,0]];
let q=0,d=0;for(let i=0;i<3;i++)for(let j=0;j<3;j++){q+=x[i][j]*x[j][i];for(let k=0;k<3;k++)d+=x[i][j]*x[j][k]*x[k][i]}
show('deg',z+'°');show('sizeout',R.toFixed(2));for(let [k,v] of Object.entries({c1:a,c2:b,n1:-a,n2:-b,Q:q/2,D:d/3,det:b*b-a*a}))show(k,fmt(v))}
g('angle').oninput=g('size').oninput=draw;
for(let [k,v] of Object.entries({aligned:0,perp:90,opp:180}))g(k).onclick=()=>{g('angle').value=v;draw()};
g('null').onclick=()=>{g('size').value=1;draw()};draw()})();
</script>
<!--CUT-->
<div class="rc" id="chart-lab">
<h4>One ray, two normalizations</h4>
<label for="rc-chi">Sphere angle χ · <span id="rc-chio"></span></label><input type="range" id="rc-chi" min="0" max="85" value="45">
<div class="rc-scores"><div>|ξ₁|<b id="rc-den"></b></div><div>sinh ρ = tan χ<b id="rc-tan"></b></div><div>ρ<b id="rc-rho"></b></div><div>sec² χ<b id="rc-sec"></b></div></div>
<button type="button" id="rc-turn">Apply one quarter-turn</button> <span id="rc-step"></span>
<div class="rc-scores" aria-live="polite"><div>T<b id="rc-T"></b></div><div>α<b id="rc-A"></b></div><div>β<b id="rc-B"></b></div><div>Fixed ψ<b id="rc-psi"></b></div></div>
<small>The slider changes the denominator. The button applies the local change of labels in §6 with the extra clock convention U = T. After four presses all readings return.</small></div>
<script>
(()=>{const g=k=>document.getElementById('rc-'+k),show=(k,v)=>g(k).textContent=v;let T=10,A=40,B=100,i=0;
function view(){let x=+g('chi').value,c=x*Math.PI/180;show('chio',x+'°');show('den',Math.cos(c).toFixed(4));show('tan',Math.tan(c).toFixed(4));show('rho',Math.asinh(Math.tan(c)).toFixed(4));show('sec',(1/Math.cos(c)**2).toFixed(4));show('step','Step '+i+' mod 4');for(let [k,v] of Object.entries({T,A,B,psi:B-(T+A)/2}))show(k,v+'°')}
g('turn').onclick=()=>{[T,A,B]=[-A,T,B-A];i=(i+1)%4;view()};g('chi').oninput=view;view()})();
</script>
<!--CUT-->
<div class="rc" id="spin-lab">
<h4>Cycle the labels, keep the triangle</h4>
<div class="rc-row"><div>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 280 280" role="img" aria-label="Transverse projections of the three real directions. The copper line shows the comparison vector.">
<circle cx="140" cy="140" r="96" fill="#fffefa" stroke="#7eaaa2" stroke-width="1.5"/>
<path d="M140 14V266 M14 140H266" stroke="#95aaa3" stroke-dasharray="3 5"/>
<path d="M140 44L223.14 188L56.86 188Z" fill="none" stroke="#95aaa3" stroke-width="2" stroke-dasharray="5 4"/>
<polygon id="rc-poly" points="140,44 223.14,188 56.86,188" fill="#c6e6da" fill-opacity=".65" stroke="#16635c" stroke-width="2"/>
<line id="rc-compare" x1="140" y1="140" x2="124.6" y2="71.7" stroke="#b25b26" stroke-linecap="round" stroke-width="5"/>
<circle cx="140" cy="140" r="5" fill="#153e40"/>
<g font-family="DejaVu Sans,sans-serif" font-size="16" text-anchor="middle" fill="white">
<g id="rc-e0" transform="translate(140 44)"><circle r="19" fill="#125451"/><text y="5">E₀</text></g>
<g id="rc-e1" transform="translate(223.14 188)"><circle r="19" fill="#87431d"/><text y="5">E₁</text></g>
<g id="rc-e2" transform="translate(56.86 188)"><circle r="19" fill="#494b80"/><text y="5">E₂</text></g>
</g></svg></div>
<div><label for="rc-phase">Common spinor phase θ · <span id="rc-po"></span></label><input id="rc-phase" type="range" min="0" max="180" value="0">
<button type="button" id="rc-b0">0°</button><button type="button" id="rc-b1">60°</button><button type="button" id="rc-b2">120°</button><button type="button" id="rc-b3">180°</button>
<br><br><label for="rc-delta">Relative δ · <span id="rc-do"></span> rad</label><input id="rc-delta" type="range" min="0" max="0.26179939" step="any" value="0.2222222222222222">
<button type="button" id="rc-template">Set δ to 2/9</button></div></div>
<div class="rc-scores"><div>x₀<b id="rc-x0"></b></div><div>x₁<b id="rc-x1"></b></div><div>x₂<b id="rc-x2"></b></div></div>
<small>View along the normal. The dashed triangle is the initial one. A common turn carries the copper comparison vector and the real triad together. Only the relative angle changes these three amplitudes, computed for equal lengths.</small></div>
<script>
(()=>{const g=k=>document.getElementById('rc-'+k),out=(k,v)=>g(k).textContent=v;
function draw(){const th=+g('phase').value,d=+g('delta').value,p=th*Math.PI/90,pts=[];
out('po',th+'°');out('do',d.toFixed(6));g('compare').setAttribute('x2',140+70*Math.sin(p-d));g('compare').setAttribute('y2',140-70*Math.cos(p-d));
for(let j=0;j<3;j++){let r=p+2*Math.PI*j/3,x=140+96*Math.sin(r),y=140-96*Math.cos(r);pts.push(x+','+y);g('e'+j).setAttribute('transform','translate('+x+' '+y+')');out('x'+j,(1+Math.SQRT2*Math.cos(r-p+d)).toFixed(6))}
g('poly').setAttribute('points',pts.join(' '))}
for(let i=0;i<4;i++)g('b'+i).onclick=()=>{g('phase').value=60*i;draw()};g('template').onclick=()=>{g('delta').value=2/9;draw()};g('phase').oninput=g('delta').oninput=draw;draw()})();
</script>
<!--CUT-->
<div class="rc" id="loop-lab">
<h4>Hold the three pairs fixed, turn the loop</h4>
<label for="rc-loop">Loop angle · <span id="rc-lo"></span> rad</label>
<input type="range" id="rc-loop" min="0" max="1.5707963267948966" step="any" value="0.6666666666666666">
<button type="button" id="rc-ideal">2/3 rad</button><button type="button" id="rc-loss">Zero amplitude</button><button type="button" id="rc-even">Equal edges on four lines</button>
<div class="rc-scores"><div>Each pair G<b>0.500000</b></div><div>Q of either sum<b>1.500000</b></div><div>Determinant D<b id="rc-loopD"></b></div><div>Phase δ<b id="rc-ld"></b></div></div>
<div class="rc-scores" aria-live="polite"><div>τ slot<b id="rc-tau"></b></div><div>e slot<b id="rc-el"></b></div><div>μ slot<b id="rc-mu"></b></div></div>
<div id="rc-msg"></div>
<small>Both sums give the same amplitudes. For interior angles the negative line belongs to the τ slot for equal weights and the e slot for the signed weights. The labels follow the trial assignment.</small>
<div class="rc-scores"><div>Fourth reference · lower y/x<b id="rc-minus"></b></div><div>Fourth reference · upper y/x<b id="rc-plus"></b></div></div>
<small>These are the two allowed ratios in §14 for x = z. The fourth reference tests the geometric assumption independently of the mass scale. The endpoint angles are limiting values.</small>
</div>
<script>
(()=>{const g=k=>document.getElementById('rc-'+k),show=(k,v)=>g(k).textContent=(Math.abs(v)<1e-9?0:v).toFixed(6);
function draw(){let a=+g('loop').value,t=a/3,c=Math.cos(a);show('lo',a);show('ld',t);show('loopD',c/Math.SQRT2);show('minus',2-2*c);show('plus',2+2*c);
['tau','el','mu'].forEach((k,i)=>show(k,1+Math.SQRT2*Math.cos(t+i*2*Math.PI/3)));
g('msg').textContent=a<1e-10?'Two eigenvalues coincide.':a>Math.PI/4+1e-9?'The electron amplitude has changed sign. The positive-root ratio no longer follows.':Math.abs(a-Math.PI/4)<1e-9?'The comparison matrix I + X loses rank.':'All three amplitudes are positive.'}
g('loop').oninput=draw;for(let [k,v] of Object.entries({ideal:2/3,loss:Math.PI/4,even:Math.PI/3}))g(k).onclick=()=>{g('loop').value=v;draw()};draw()})();
</script>
