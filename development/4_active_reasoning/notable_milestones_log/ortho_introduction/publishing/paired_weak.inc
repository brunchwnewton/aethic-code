<section id="weak-lab" aria-label="Four independent electroweak comparisons">
<style>
#weak-lab{margin:2rem 0;background:#f4f6ed;border:1px solid #bbcfc6;border-radius:10px;padding:clamp(14px,3.4vw,29px);font:16px/1.48 system-ui,sans-serif;font-variant-numeric:tabular-nums}
#weak-lab h3{font:normal 28px/1.13 Georgia,serif;color:var(--pine);margin:6px 0 10px}
#weak-lab h4{font-size:18px;line-height:1.25;color:var(--pine);margin:0 0 .45rem}
#weak-lab p{margin:.35rem 0 .85rem}
#weak-lab .wk-cap{letter-spacing:.14em;text-transform:uppercase;color:var(--copper);font-weight:700;font-size:12px}
#weak-lab .wk-unit{border-top:1px solid #adc8bd;padding:20px 0 9px;margin-top:16px}
#weak-lab .wk-two{display:grid;grid-template-columns:1fr 1fr;gap:16px}
#weak-lab label{font-size:15px;font-weight:600;display:block}
#weak-lab output{color:var(--pine);float:right;font-weight:700}
#weak-lab input[type=range]{margin:4px 0;display:block;width:100%;height:28px;accent-color:var(--pine)}
#weak-lab input[type=checkbox]{width:17px;height:17px;accent-color:var(--pine);vertical-align:middle;margin:1px 6px 4px 0}
#weak-lab button{appearance:none;cursor:pointer;background:#fffefa;border:1px solid var(--pine);color:var(--pine);font:600 14px/1.2 system-ui;padding:9px 12px;border-radius:5px;margin:4px 4px 8px 0}
#weak-lab button:hover{background:var(--pine);color:white}
#weak-lab :focus-visible{outline:3px solid #94431c;outline-offset:2px}
#weak-lab .wk-stack{margin:16px 0 8px;display:flex;overflow:hidden;height:24px;border-radius:4px;background:#d9e2e0}
#weak-lab .wk-stack span{height:100%;flex-shrink:0}
#weak-lab .wk-g{background:#086763}
#weak-lab .wk-w{background:#a65322}
#weak-lab .wk-z{background:#4d547a}
#weak-lab .wk-key{display:flex;flex-wrap:wrap;gap:5px 22px;font-size:15px;margin-bottom:14px}
#weak-lab .wk-key i{display:inline-block;width:10px;height:10px;margin-right:6px;border-radius:2px}
#weak-lab .wk-note{font-size:14px;line-height:1.45;color:#384f50;margin:8px 0 0}
#weak-lab .wk-box{padding:12px 14px;background:#fffefa;border-left:3px solid var(--pine);margin-top:10px;font-size:15px}
#weak-lab .wk-box strong{display:block;font-size:17px;margin-bottom:4px}
#weak-lab .wk-fig{font-size:14px}
#weak-lab .wk-fig b{font:normal 26px/1.3 Georgia,serif;display:block;color:var(--pine);font-variant-numeric:tabular-nums}
@media(max-width:535px){#weak-lab .wk-two{grid-template-columns:1fr;gap:5px}#weak-lab .wk-key{gap:4px 13px}}
</style>
<div class="wk-cap">Interactive test &nbsp; / &nbsp; §§3–5</div>
<h3>What changes when the reading changes?</h3>
<p>These experiments are independent. Each uses the same example with sin² θ<sub>W</sub> = 0.23129 at tree level.</p>
<noscript>Enable JavaScript to vary the examples. The initial values are shown below.</noscript>
<div class="wk-unit">
<h4>1 &nbsp; Carry an ordinary Z source to a new axis</h4>
<p>The second reading has its own photon, W and Z. Watch what a source prepared in the first reading can excite in the second.</p>
<label for="wk-angle">Relative axis angle <output id="wk-deg" for="wk-angle">180°</output></label>
<input id="wk-angle" type="range" value="180" min="0" max="180" step="1">
<button id="wk-ordinary" type="button">Ordinary</button>
<button id="wk-right" type="button">Right angle</button>
<button id="wk-other" type="button">Full exchange</button>
<label><input id="wk-follow" type="checkbox">Let the source follow the new local Z direction</label>
<div class="wk-stack" aria-hidden="true"><span class="wk-g" id="wk-gbar" style="width:71.118%"></span><span class="wk-w" id="wk-wbar" style="width:0%"></span><span class="wk-z" id="wk-zbar" style="width:28.882%"></span></div>
<div class="wk-key" aria-live="polite">
<span><i class="wk-g"></i>Photon <b id="wk-g">71.118%</b></span>
<span><i class="wk-w"></i>W pair <b id="wk-w">0.000%</b></span>
<span><i class="wk-z"></i>Z <b id="wk-z">28.882%</b></span>
</div>
<div class="wk-box"><strong id="wk-tail">The photon carries the long-range part.</strong><span id="wk-explain">The source retains its original direction. The new local Z remains massive.</span></div>
<p class="wk-note">The bar gives squared projections in a common field frame. Only the photon coefficient survives in 4πd times the response at large distance. The source transport requires a physical reference.</p>
</div>
<div class="wk-unit">
<h4>2 &nbsp; Put two columns in one mass operator</h4>
<p>Hold the scalar magnitude fixed and nonzero. Compare selecting one combination with counting both alternatives in the same kinetic term.</p>
<div class="wk-two">
<div><label for="wk-p">First weight p <output id="wk-pout" for="wk-p">0.50</output></label>
<input id="wk-p" type="range" value="50" min="0" max="100" step="1"></div>
<div><label for="wk-overlap">Overlap |γ| <output id="wk-cout" for="wk-overlap">1.00</output></label>
<input id="wk-overlap" type="range" value="100" min="0" max="100" step="1"></div>
</div>
<button type="button" id="wk-single">One column</button>
<button type="button" id="wk-pure">Coherent pair</button>
<button type="button" id="wk-mix">Equal independent weights</button>
<div class="wk-box" aria-live="polite"><strong id="wk-num">One massless photon</strong>
<div class="wk-two wk-fig"><div>det K<b id="wk-det">0.000000</b></div><div>Light mass² / pure Z mass²<b id="wk-light">0.000000</b></div></div>
</div>
<p class="wk-note">The two transverse W masses stay fixed here. Changing laboratory records need not change this kinetic term.</p>
</div>
<div class="wk-unit">
<h4>3 &nbsp; Change only the source and detector response</h4>
<p>Return to a fixed pure vacuum. The photon keeps its entire weight. The W and Z masses never change during this test.</p>
<label for="wk-t">Record filter s m<sub>Z</sub>² <output for="wk-t" id="wk-tout">9</output></label>
<input id="wk-t" type="range" value="9" min="0" max="99" step="1">
<div class="wk-box wk-two wk-fig" aria-live="polite">
<div>Retained Z weight<b id="wk-rz">1.000%</b></div>
<div>Retained W weight<b id="wk-rw">1.595%</b></div>
</div>
<p class="wk-note">The same filter acts at both ends. At the far end of the slider the Z weight is one ten-thousandth. Its disappearance requires the limiting filter.</p>
</div>
<div class="wk-unit">
<h4>4 &nbsp; Remove propagation and keep the local interaction</h4>
<p>Use a fixed source with no detector filter. Reduce the kinetic coefficient of the neutral vector. The response at zero momentum stays at 100%.</p>
<label for="wk-xi">Derivative amplitude ξ <output for="wk-xi" id="wk-xout">1.00</output></label>
<input id="wk-xi" type="range" value="100" min="0" max="100" step="1">
<button id="wk-reference" type="button">Ordinary</button>
<button id="wk-short" type="button">Tenth of the range</button>
<button id="wk-local" type="button">Local interaction only</button>
<div class="wk-box" aria-live="polite"><strong id="wk-presence">A propagating Z remains.</strong>
<div class="wk-two wk-fig"><div>Range / ordinary range<b id="wk-length">1.00</b></div>
<div>Pole mass / ordinary mass<b id="wk-pole">1.00</b></div></div>
<p class="wk-note" id="wk-slope">The normalized momentum slope is 100.00% of its ordinary value.</p></div>
<p class="wk-note">Only the quadratic dynamics change here. At zero range the static response becomes a contact term. The relation between ξ and localization is an open question.</p>
</div>
<button type="button" id="wk-reset">Reset all four</button>
<script>
(()=>{
const get=k=>document.getElementById('wk-'+k), write=(k,x)=>{get(k).textContent=x}, S=.23129, C=1-S;
const percent=q=>(100*q).toFixed(3)+'%';
function axis(){
 const theta=Number(get('angle').value), follow=get('follow').checked, u=follow?1:Math.cos(theta*Math.PI/180);
 write('deg',theta+'°');
 const g=S*C*(1-u)**2, w=C*(1-u*u), z=(S+C*u)**2;
 for(const [k,x] of [['g',g],['w',w],['z',z]]){
   write(k,x>0&&x<.000005?'<0.001%':percent(x)); get(k+'bar').style.width=100*x+'%';
 }
 write('tail',g>0?'The photon carries the long-range part.':'The long-range coefficient vanishes.');
 write('explain',follow?'The source tracks the new local Z at every angle.':theta===0?'The source and local Z are aligned.':'The source retains its original direction. The new local Z remains massive.');
}
function channel(){
 const p=get('p').value/100, h=get('overlap').value/100, d=p*(1-p)*(1-h*h), x=16*S*C*d;
 const light=x/(2*(1+Math.sqrt(1-x)));
 write('pout',p.toFixed(2));write('cout',h.toFixed(2));write('det',d.toFixed(6));write('light',light.toFixed(6));
 write('num',d===0?'One massless photon':'No massless photon in this trial vacuum');
}
function filter(){
 const t=Number(get('t').value);
 write('tout',t);write('rz',percent(1/(1+t)**2));write('rw',percent(1/(1+C*t)**2));
}
function choose(p,h){get('p').value=p;get('overlap').value=h;channel()}
get('p').oninput=get('overlap').oninput=channel;
get('t').oninput=filter;get('angle').oninput=get('follow').onchange=axis;
for(const [k,x] of [['ordinary',0],['right',90],['other',180]])get(k).onclick=()=>{get('angle').value=x;axis()};
get('single').onclick=()=>choose(100,0);get('pure').onclick=()=>choose(50,100);get('mix').onclick=()=>choose(50,0);
function kinetic(){
 const x=get('xi').value/100;
 write('xout',x.toFixed(2));write('length',x.toFixed(2));
 write('pole',x===0?'No finite pole':(1/x).toFixed(2));
 write('presence',x===0?'Only the local interaction remains.':'A propagating Z remains.');
 write('slope','The normalized momentum slope is '+(x*x*100).toFixed(2)+'% of its ordinary value.');
}
get('xi').oninput=kinetic;
for(const [k,x] of [['reference',100],['short',10],['local',0]])get(k).onclick=()=>{get('xi').value=x;kinetic()};
get('reset').onclick=()=>{get('xi').value=100;kinetic();get('angle').value=180;get('follow').checked=false;get('t').value=9;axis();filter();choose(50,100)};
axis();filter();channel();kinetic();
})();
</script>
</section>
