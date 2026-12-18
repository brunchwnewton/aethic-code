<section id="spindle-lab" aria-label="Spindle return experiment">
<style>
#spindle-lab,#weight-lab{font:16px/1.5 system-ui,sans-serif;border:1px solid #aac9bd;background:#fffefa;padding:clamp(13px,3vw,26px);margin:1.5rem 0;color:#183638;break-inside:avoid}
.sp-over{font-size:11px;font-weight:700;letter-spacing:.16em;color:#934921}
.sp-large{font:normal 29px/1.17 Georgia,serif;color:#0d4947;margin:6px 0 16px}
.sp-buts{display:flex;flex-wrap:wrap;gap:6px;margin:.7em 0}
.sp-buts button{background:#eff6f1;color:#0e4845;border:1px solid #a9c6bb;font:600 14px system-ui;cursor:pointer;padding:8px 13px;border-radius:6px}
.sp-buts button:hover,.sp-buts button:focus-visible{background:#0e4845;color:white}
.sp-controls{display:flex;flex-wrap:wrap;gap:12px 24px;padding:12px 0}
.sp-controls>div{flex:1 1 220px}
.sp-controls label{font-size:14px;display:block;font-weight:650}
.sp-controls output{float:right;color:#974519;font-variant-numeric:tabular-nums}
.sp-controls input[type=range]{width:100%;margin:10px 0;accent-color:#12625b}
#spindle-lab select{padding:7px;color:#114b48;background:#fff;border:1px solid #92aea5;border-radius:5px;font:inherit;width:100%;margin:.45em 0}
#spindle-lab input[type=checkbox]{accent-color:#11645a;width:16px;height:16px;margin:0 .35em 0 0;vertical-align:middle}
.sp-panels{display:flex;align-items:center;flex-wrap:wrap;gap:8px 20px;padding:10px 0}
.sp-panels>div{flex:1 1 230px;min-width:0}
.sp-panels svg{width:100%;max-width:344px;height:auto;display:block;margin:auto}
.sp-summary{display:flex;flex-wrap:wrap;gap:10px 16px;padding:.7em 0;border-block:1px solid #cedad5}
.sp-summary>div{flex:1 1 117px}
.sp-summary small{display:block;font:600 12px/1.3 system-ui;color:#42655b}
.sp-summary b{font:normal 23px/1.6 Georgia,serif;color:#0d4947}
.sp-note{font-size:14px;color:#435d5c;margin:.8em 0 .15em}
.sp-out{background:#edf4ef;border-left:3px solid #32736a;padding:14px 16px;margin-top:14px}
.sp-row{display:flex;justify-content:space-between;gap:6px;margin:1em 0 4px;font-size:15px;font-variant-numeric:tabular-nums}
.sp-track{background:#e0ebe5;height:11px;border-radius:5px;overflow:hidden}
.sp-track>div{height:100%;background:#0e6359}
@media print{.sp-controls,.sp-buts,#sp-mode,#sp-method{display:none}}
</style>
<div class="sp-over">ENTRY 782 &nbsp; / &nbsp; LOCALIZATION EXPERIMENT</div>
<div class="sp-large">Bring the axis home</div>
<p class="sp-note">Start on the line labelled τ. Each dot inside the triangle gives a distribution across the three original lines. At a corner only one component survives.</p>
<div class="sp-buts">
<button id="sp-cycle" type="button">Cycle forward</button><button id="sp-inverse" type="button">Cycle back</button><button id="sp-mirror" type="button">Change real line</button><button id="sp-miss" type="button">Shorter leg</button><button id="sp-id" type="button">Keep the sign</button>
</div>
<div class="sp-controls">
<div><label for="sp-angle">Orientation φ <output for="sp-angle" id="sp-deg">60°</output></label>
<input id="sp-angle" type="range" min="-75" max="75" step="1" value="60">
<label for="sp-match"><input id="sp-match" type="checkbox" checked>Return each Cartesian line</label></div>
<div><label for="sp-leg">Outward arc L <output for="sp-leg" id="sp-lval">45.00°</output></label>
<input id="sp-leg" type="range" min="0" max="90" step="0.01" value="45" disabled>
<div class="sp-note" style="margin:0">Release the return constraint to vary L.</div></div>
</div>
<label id="sp-method" for="sp-mode">What happens at the turn?</label>
<select id="sp-mode"><option value="switch">Reverse the sign, keep the reference</option><option value="stay">Keep the same sign on both legs</option><option value="carry">Reverse and conjugate all references</option></select>
<div class="sp-panels">
<div>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 285" role="img" aria-labelledby="sp-tt sp-dd" font-family="DejaVu Sans,sans-serif" font-size="16" fill="#1a4644">
<title id="sp-tt">Weights in the retained frame</title><desc id="sp-dd">The returned line is the electron-labelled corner.</desc>
<path d="M160 40 L41 246 H279 Z" fill="#edf5ee" stroke="#719d92" stroke-width="1.4"/>
<path d="M160 40V246 M41 246L219.5 143 M279 246L100.5 143" stroke="#acc9bf" stroke-dasharray="4 4" fill="none"/>
<path d="M100.5 143H219.5L160 246Z" fill="none" stroke="#caddd4"/>
<path id="sp-track" d="M160.000 40.000L160.001 40.094L160.007 40.376L160.022 40.846L160.052 41.502L160.102 42.343L160.176 43.368L160.280 44.574L160.416 45.958L160.591 47.519L160.808 49.253L161.071 51.156L161.385 53.224L161.754 55.453L162.180 57.839L162.668 60.377L163.221 63.062L163.842 65.888L164.533 68.849L165.297 71.940L166.136 75.155L167.053 78.487L168.049 81.929L169.125 85.475L170.283 89.117L171.524 92.849L172.847 96.664L174.254 100.553L175.744 104.509L177.317 108.525L178.972 112.594L180.708 116.706L182.524 120.856L184.419 125.034L186.389 129.233L188.434 133.446L190.550 137.664L192.734 141.881L194.984 146.088L197.296 150.278L199.667 154.444L202.091 158.579L204.566 162.675L207.087 166.727L209.648 170.726L212.245 174.666L214.874 178.542L217.527 182.347L220.200 186.076L222.888 189.723L225.583 193.282L228.281 196.748L230.975 200.118L233.658 203.386L236.324 206.548L238.968 209.601L241.581 212.541L244.159 215.364L246.693 218.069L249.178 220.652L251.606 223.111L253.972 225.445L256.268 227.652L258.489 229.731L260.627 231.681L262.677 233.502L264.632 235.193L266.487 236.755L268.234 238.189L269.869 239.495L271.386 240.674L272.780 241.729L274.045 242.661L275.177 243.471L276.170 244.163L277.021 244.740L277.725 245.204L278.278 245.558L278.677 245.806L278.919 245.952L279.000 246.000" stroke="#c08860" stroke-width="2.5" fill="none" stroke-dasharray="5 4"/>
<g fill="#09564e"><circle cx="160" cy="40" r="6"/><circle cx="279" cy="246" r="6"/><circle cx="41" cy="246" r="6"/></g>
<g text-anchor="middle" font-weight="bold"><text x="160" y="20">τ · F₀</text><text x="278" y="274">e · F₁</text><text x="42" y="274">μ · F₂</text></g>
<circle id="sp-ring" cx="279" cy="246" r="12" stroke="#a7471b" fill="#fffefa" stroke-width="2.3"/><circle id="sp-dot" cx="279" cy="246" r="6" fill="#a7471b"/>
</svg>
</div>
<div>
<div class="sp-over">RETURNED WEIGHTS</div>
<div class="sp-row"><span>τ &nbsp; Initial line</span><strong id="sp-v0">0.00%</strong></div><div class="sp-track"><div id="sp-b0" style="width:0%"></div></div>
<div class="sp-row"><span>e &nbsp; Next line</span><strong id="sp-v1">100.00%</strong></div><div class="sp-track"><div id="sp-b1" style="width:100%"></div></div>
<div class="sp-row"><span>μ &nbsp; Previous line</span><strong id="sp-v2">0.00%</strong></div><div class="sp-track"><div id="sp-b2" style="width:0%"></div></div>
<p class="sp-note">The dashed curve varies φ from zero with the same controls. It compares different returns. It does not trace a particle trajectory.</p>
</div></div>
<div class="sp-summary"><div><small>Strength g = tan φ</small><b id="sp-g">1.7321</b></div><div><small>Minimum λ</small><b id="sp-min">1.5000</b></div><div><small>Cartesian leakage</small><b id="sp-leak">0.00%</b></div></div>
<div class="sp-out" id="sp-status" aria-live="polite">Exact forward cycle. The returned real structure fixes F₁.</div>
<p class="sp-note">The minimum weight uses the proposed record calibration. Cartesian leakage is the squared off-diagonal amplitude on the moving plane. These are comparisons of internal lines in an idealized return experiment.</p>
<noscript>Enable JavaScript for other returns. The table above shows four exact cases.</noscript>
<script>
(()=>{
 const el=id=>document.getElementById('sp-'+id), put=(id,v)=>el(id).textContent=v,rad=Math.PI/180;
 function evalReturn(phi,L,mode){
  const g=Math.tan(phi),r=Math.hypot(1,g),s=Math.sin(r*L),c=Math.cos(r*L);
  const a=mode==='switch'?1-2*g*g*s*s/(r*r):1;
  const b=mode==='switch'?2*g*s*c/r:0,d=mode==='switch'?2*g*s*s/(r*r):0;
  const probs=[0,1,2].map(j=>{
    const t=2*Math.PI*j/3;
    return ((1+2*(a*Math.cos(t)+d*Math.sin(t)))**2+(2*b*Math.cos(t))**2)/9
  });
  const [p,q,v]=probs;
  return {probs,x:160*p+279*q+41*v,y:40*p+246*(q+v),b,g}
 }
 function show(){
  const ph=+el('angle').value,phi=ph*rad,auto=el('match').checked,mode=el('mode').value;
  el('leg').disabled=auto;
  const leg=auto?90*Math.cos(phi):+el('leg').value;
  if(auto)el('leg').value=leg.toFixed(2);
  put('deg',ph+'°');put('lval',leg.toFixed(2)+'°');
  const h=evalReturn(phi,leg*rad,mode);
  const percent=x=>(x*100).toFixed(2)+'%';
  h.probs.forEach((p,j)=>{put('v'+j,percent(p));el('b'+j).style.width=percent(p)});
  for(const id of ['ring','dot']){el(id).setAttribute('cx',h.x);el(id).setAttribute('cy',h.y)}
  let path='';
  for(let k=0;k<=80;k++){const f=phi*k/80,o=evalReturn(f,(auto?90*Math.cos(f):leg)*rad,mode);path+=(k?'L':'M')+o.x.toFixed(3)+' '+o.y.toFixed(3)+' '}
  el('track').setAttribute('d',path);
  put('g',h.g.toFixed(4));put('min',((1+Math.hypot(1,h.g))/2).toFixed(4));put('leak',percent(h.b*h.b));
  put('dd','Returned weights for tau, electron and muon labels are '+h.probs.map(percent).join(', ')+'.');
  let msg=mode==='stay'?'The reverse leg undoes the outward transport.':mode==='carry'?'Conjugating the retained comparison too cancels the effect.':h.probs[1]>1-1e-12?'Exact forward cycle. The returned real structure fixes F₁.':h.probs[2]>1-1e-12?'Exact reverse cycle. The returned real structure fixes F₂.':h.probs[0]>1-1e-12?'The state has returned to its starting line.':Math.abs(h.b)>1e-9?'Some Cartesian components mix. The comparison no longer keeps every original axis.':Math.abs(ph)===30?'A different line is real ('+(ph>0?'F₂':'F₁')+'). The transported state still spans several original components.':'All Cartesian lines return. The state overlaps several original flavor lines.';
  put('status',msg)
 }
 for(const id of ['angle','leg'])el(id).oninput=show;
 for(const id of ['mode','match'])el(id).onchange=show;
 function preset(id,ang,match,mode,leg=45){el(id).onclick=()=>{el('angle').value=ang;el('match').checked=match;el('mode').value=mode;el('leg').value=leg;show()}}
 preset('cycle',60,true,'switch');preset('inverse',-60,true,'switch');preset('mirror',30,true,'switch');preset('miss',60,false,'switch',30);preset('id',60,true,'stay');show();
})();
</script>
</section>
