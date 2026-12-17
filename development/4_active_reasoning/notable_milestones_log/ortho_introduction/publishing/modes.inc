<section class="mlab" id="scrub-lab" aria-labelledby="labTitle">
<style>
.mlab{margin:2rem 0;background:#f3f5ef;border:1px solid #bbcfc8;border-radius:12px;padding:clamp(12px,3vw,26px);color:#183838;font:15px/1.48 system-ui}
.mlab h3{margin:0 0 8px;font:600 1.45rem Georgia,serif}
.mlab p{margin:8px 0 12px}
.mlab .mrow{display:grid;grid-template-columns:minmax(200px,1.25fr) minmax(180px,1fr);align-items:center;gap:18px}
.mlab label{display:block;font-weight:550;margin:9px 0}
.mlab output{color:#833b19;font-weight:650;font-variant-numeric:tabular-nums}
.mlab label output{float:right}
.mlab input{width:100%;accent-color:#08615a;display:block;margin:7px 0 15px}
.mlab svg{display:block;width:100%;font:13px system-ui;background:#fffefa;border-radius:6px}
.mlab button{font:inherit;font-size:14px;color:#134d49;border:1px solid #8aafa5;background:#fffefa;border-radius:5px;padding:5px 8px;cursor:pointer;margin:3px}
.mlab button:hover{background:#e1e8df}
.mlab .results{border-block:1px solid #c4d4cd;display:flex;flex-wrap:wrap;gap:14px 24px;margin:16px 0 12px;padding:10px 0}
.mlab .results small{display:block;font-size:13px}
.mlab .results output{font-size:18px}
.mlab .caption{font-size:13px;color:#365956}
@media(max-width:620px){.mlab .mrow{grid-template-columns:1fr}.mlab svg{max-width:360px;margin:auto}}
</style>
<h3 id="labTitle">Move the anchor and its surroundings</h3>
<p>Follow the fitted real form between two localizations. The two axes of the plot are coordinates of the <em>background</em>. The two bodies remain fixed in the complex opening.</p>
<div class="mrow">
<svg viewBox="0 0 340 252" role="img" aria-label="Fitted path of the real background with its two ends and current selection">
<g fill="none" stroke="#d9e3de"><path d="M49 17V214H317M49 115.5H317M49 17H317V214M183 17V214"/></g>
<g fill="#345b52"><text x="30" y="219">0</text><text x="16" y="120">0.6</text><text x="16" y="22">1.2</text><text x="46" y="232">0</text><text x="297" y="232">0.9</text><text x="150" y="241">Anchor s</text><text x="61" y="36">Transverse r</text></g>
<path id="mmPath" stroke="#0b6961" fill="none" stroke-linecap="round" stroke-width="3.5"/>
<g stroke="#0b6961" stroke-width="2" fill="#fffefa"><circle id="mmA" cx="49" r="5"/><circle id="mmB" cx="317" r="5"/></g>
<circle id="mmNow" r="6.8" stroke="#fffefa" stroke-width="2.2" fill="#b74e1e"/>
</svg>
<div>
<label for="mmL">Localization λ <output id="mmLt"></output></label>
<input id="mmL" type="range" min="0" max="100" value="50">
<label for="mmC">Shared change <output id="mmCt"></output></label>
<input id="mmC" type="range" min="0" max="100" value="100">
<label for="mmD">Displacement b <output id="mmDt"></output></label>
<input id="mmD" type="range" min="0" max="120" value="60">
<button type="button" id="mmLock">Keep surroundings</button>
<button type="button" id="mmMove">Change both</button>
<button type="button" id="mmReset">Reset</button>
</div>
</div>
<div class="results" aria-live="polite">
<div><small>Current (s, r)</small><output id="mmFit"></output></div>
<div><small>End-to-end Δr</small><output id="mmShift"></output></div>
<div><small>Joint rank</small><output id="mmRank"></output></div>
<div><small>Absolute determinant</small><output id="mmDet"></output></div>
</div>
<p id="mmExplain"></p>
<p class="caption">The orange point follows λ. The outlined endpoints determine the two-reading test in §7. With shared change c, the weights are w₁ = λ, w₂ = ½ + c(λ − ½), w₀ = 1 − w₁ and w₃ = 1 − w₂. Here a = 0.9. The graph uses the continuous limits at the endpoints.</p>
<noscript>The interactive plot requires JavaScript. With separate surroundings the rank is six. With fully correlated weights and b = 0.6 the rank is eight.</noscript>
<script>
(()=>{
 const el=k=>document.getElementById('mm'+k), val=k=>Number(el(k).value)/100;
 const set=(k,v)=>{el(k).textContent=v};
 const att=(k,t,v)=>el(k).setAttribute(t,v);
 const fit=(x,t)=>.25*Math.log((1-t+t*Math.exp(2*x))/(1-t+t*Math.exp(-2*x)));
 function draw(){
  let t=val('L'),c=val('C'),b=val('D');
  const s=f=>fit(.9,f),r=f=>fit(b,.5+c*(f-.5));
  const x=f=>49+268*s(f)/.9,y=f=>214-197*r(f)/1.2;
  for(const k of ['L','C','D'])set(k+'t',val(k).toFixed(2));
  att('Path','d',Array.from({length:121},(_,i)=>(i?'L':'M')+x(i/120).toFixed(3)+' '+y(i/120).toFixed(3)).join(''));
  att('A','cy',y(0));att('B','cy',y(1));att('Now','cx',x(t));att('Now','cy',y(t));
  let delta=r(1)-r(0),det=Math.pow(Math.cosh(.9)*Math.sinh(delta),2);
  set('Fit','('+s(t).toFixed(3)+', '+r(t).toFixed(3)+')');set('Shift',delta.toFixed(5));
  set('Rank',delta>0?'8 / 8':'6 / 8');set('Det',det>0&&det<.0001?det.toExponential(3):det.toFixed(5));
  set('Explain',delta===0?'The endpoints have the same transverse fit. Two imaginary components remain hidden.':delta<.08?'The last two components can be recovered in exact arithmetic, but the small change strongly amplifies noise.':'The transverse fit changes between the two endpoints. Their calibrated readings together recover all eight components of one common input.');
 }
 for(const k of ['L','C','D'])el(k).oninput=draw;
 el('Lock').onclick=()=>{el('C').value=0;draw()};
 el('Move').onclick=()=>{el('C').value=100;draw()};
 el('Reset').onclick=()=>{el('L').value=50;el('C').value=100;el('D').value=60;draw()};
 draw();
})();
</script>
</section>
