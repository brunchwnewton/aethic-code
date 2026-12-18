<section id="weight-lab" aria-label="Weight and scale experiment">
<div class="sp-over">REFERENCE EXCHANGE &nbsp; / &nbsp; FIXED CHART</div>
<div class="sp-large">Reflect the weight about the midpoint</div>
<div class="sp-controls">
<div><label for="mw-l">Weight λ <output id="mw-lout" for="mw-l">1.50</output></label><input id="mw-l" type="range" min="-1" max="2" value="1.5" step="0.01"></div>
<div><label for="mw-A">Overall scale A <output id="mw-aout" for="mw-A">1.00</output></label><input id="mw-A" type="range" min=".25" max="4" value="1" step=".01"></div>
</div>
<svg xmlns="http://www.w3.org/2000/svg" style="display:block;width:100%;max-width:610px;margin:auto" viewBox="0 0 520 116" role="img" aria-label="Signed metric weight and reflected weight on an affine line" font-size="15" font-family="DejaVu Sans,sans-serif" fill="#173d3b">
<rect x="338" y="13" width="156" height="69" fill="#e1eee7"/>
<text x="416" y="30" text-anchor="middle" font-size="13">Primary branch</text>
<path d="M26 58H494" stroke="#748f86" stroke-width="2"/>
<path d="M26 54V64 M182 48V68 M260 13V82 M338 48V68 M494 54V64" stroke="#234c44" stroke-width="1.5"/>
<g text-anchor="middle"><text x="26" y="100">−1</text><text x="182" y="100">0 · G−</text><text x="260" y="100">½</text><text x="338" y="100">1 · G+</text><text x="494" y="100">2</text></g>
<circle id="mw-mirror" cx="104" cy="58" r="10" fill="#fffefa" stroke="#a44a21" stroke-width="2.4"/>
<circle id="mw-point" cx="416" cy="58" r="6" fill="#075f58"/>
</svg>
<p class="sp-note">The solid point marks λ. The open ring marks 1 − λ. This control holds coordinates fixed.</p>
<div class="sp-buts"><button type="button" id="mw-flip">Reflect</button><button type="button" id="mw-neg">G−</button><button type="button" id="mw-mid">Midpoint</button><button type="button" id="mw-pos">G+</button><button type="button" id="mw-back">Reset</button></div>
<div class="sp-summary"><div><small>Coefficient of G+</small><b id="mw-plus">1.5000</b></div><div><small>Coefficient of G−</small><b id="mw-minus">−0.5000</b></div><div><small>Contrast 2λ − 1</small><b id="mw-d">2.00</b></div><div><small>Radius ratio</small><b id="mw-r">1.000</b></div></div>
<div class="sp-out" id="mw-desc" aria-live="polite">The negative endpoint has a negative coefficient. The two coefficients sum to A.</div>
<p class="sp-note" id="mw-ratios">Relative Newton coupling depends on the action normalization.</p>
<script>
(()=>{
 const e=id=>document.getElementById('mw-'+id),put=(id,v)=>e(id).textContent=v;
 function draw(){
  let l=+e('l').value,A=+e('A').value;
  put('lout',l.toFixed(2));put('aout',A.toFixed(2));put('plus',(l*A).toFixed(4));put('minus',((1-l)*A).toFixed(4));put('d',(2*l-1).toFixed(2));put('r',Math.sqrt(A).toFixed(3));
  e('mirror').setAttribute('cx',182+156*(1-l));e('point').setAttribute('cx',182+156*l);
  put('desc',l===.5?'Equal weights. The mass term vanishes. Charge can remain.':l===1?'Positive reference. The analytic charged P1 profile has no radial zero here.':l===0?'Negative reference. The mass coefficient is −1.':l>1?'Signed extrapolation on the primary branch. The coefficients sum to A.':l<0?'Reflection of a primary weight into the extended family.':'Convex interpolation inside the extended family.');
  put('ratios','Relative Newton coupling if the action coefficient is fixed, '+A.toFixed(3)+'. If core mass is fixed under the static closure, '+Math.sqrt(A).toFixed(3)+'. If the coupling is held fixed, 1.000.')
 }
 e('l').oninput=e('A').oninput=draw;
 for(const [k,v] of [['neg',0],['mid',.5],['pos',1]])e(k).onclick=()=>{e('l').value=v;draw()};
 e('flip').onclick=()=>{e('l').value=(1-e('l').value).toFixed(2);draw()};
 e('back').onclick=()=>{e('l').value=1.5;e('A').value=1;draw()};draw()
})();
</script></section>
