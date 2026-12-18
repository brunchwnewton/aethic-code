<section id="hop-response" aria-labelledby="lr-title">
<style>
#hop-response{background:#fffefa;border:1px solid #b7ceca;margin:2em 0;padding:clamp(14px,3.8vw,28px);font:16px/1.45 system-ui,sans-serif;color:#192e33;break-inside:avoid;--accent:#07615c}
#hop-response h3{color:#0d4947;font:normal clamp(25px,3.5vw,31px)/1.16 Georgia,serif;margin:6px 0 14px}
#hop-response .lr-over{color:#914220;font-size:11px;letter-spacing:.14em;font-weight:bold;text-transform:uppercase}
#hop-response label{font-weight:600;font-size:14px;display:block}
#hop-response select{width:100%;background:white;color:#104d48;font:inherit;border:1px solid #8bada6;border-radius:4px;padding:.45em;margin:6px 0}
#hop-response input{accent-color:var(--accent);width:100%;margin:9px 0 0}
#hop-response output{float:right;color:#914220;font-variant-numeric:tabular-nums}
#hop-response [hidden]{display:none!important}
#hop-response .lr-controls{display:flex;flex-wrap:wrap;gap:16px;margin:14px 0}
#hop-response .lr-controls>div{flex:1 1 185px}
#hop-response .lr-quick{display:flex;flex-wrap:wrap;gap:5px}
#hop-response button{background:#f5f7f1;color:#104d48;border:1px solid #9cbab1;border-radius:99px;padding:6px 12px;font:600 13px system-ui;cursor:pointer}
#hop-response button:hover,#hop-response button:focus-visible{background:#104d48;color:white}
#hop-response .lr-summary{display:grid;grid-template-columns:repeat(auto-fit,minmax(118px,1fr));border-top:1px solid #cedad5;margin:20px 0 12px;padding-top:15px;gap:10px}
#hop-response .lr-summary span{display:block;color:#43605a;font:600 12px/1.4 system-ui}
#hop-response .lr-summary b{font:normal 23px/1.33 Georgia,serif;font-variant-numeric:tabular-nums;color:#0d4947}
#hop-response svg{display:block;width:100%;height:auto;max-width:635px;margin:auto;font:15px system-ui,sans-serif}
#hop-response .lr-result{padding:14px 16px;background:#eaf3ee;margin:8px 0 0;border-left:3px solid #397a6e}
#hop-response .lr-note{font-size:13px;color:#4b615b;margin:12px 0 0}
#hop-response .lr-result strong{display:block}
@media(max-width:530px){#hop-response svg{font-size:18px}#hop-response select{font-size:14px}#hop-response .lr-quick button{font-size:12px}}
@media print{#hop-response .lr-quick,#hop-response input{display:none}}
</style>
<div class="lr-over">Interactive comparison &nbsp; / &nbsp; 24 curvature components</div>
<h3 id="lr-title">What does a second record change?</h3>
<label for="lr-mode">How the localization changes</label>
<select id="lr-mode">
<option value="pass" selected>Pass the line onward</option>
<option value="joint">Require the same line to pass every test</option>
<option value="axes">Rotate about independent random axes</option>
<option value="fixed">Repeat one fixed rotation</option>
</select>
<div class="lr-controls">
<div id="lr-rotate" hidden><label for="lr-deg">Angle per rotation <output id="lr-arc" for="lr-deg">120°</output></label><input id="lr-deg" type="range" min="0" max="180" value="120" step="1"></div>
<div><label for="lr-number"><span id="lr-label">Successive comparisons</span> <output id="lr-steps" for="lr-number">1</output></label><input id="lr-number" type="range" min="1" max="12" value="1" step="1"></div>
</div>
<div class="lr-quick" aria-label="Examples">
<button type="button" id="lr-one">One overlap</button><button type="button" id="lr-two">Two witnesses</button><button type="button" id="lr-tie">Direct tie</button><button type="button" id="lr-five">72°</button><button type="button" id="lr-third">120° × 3</button><button type="button" id="lr-same">Same axis × 3</button>
</div>
<div class="lr-summary" aria-live="polite">
<div><span>Mean alignment</span><b id="lr-mean">0.3333</b></div>
<div><span>Visible components</span><b id="lr-rank">24 of 24</b></div>
<div><span>Largest deviation</span><b id="lr-error">0%</b></div>
</div>
<svg viewBox="0 0 514 221" role="img" aria-labelledby="lr-svgtitle lr-desc">
<title id="lr-svgtitle">Normalized responses in the four sectors</title>
<desc id="lr-desc">Each bar reaches the isotropic value one.</desc>
<rect x="0" y="0" width="514" height="221" fill="#fffefa"/>
<g stroke="#e8eee9" stroke-width="16"><path d="M171 35H432 M171 78H432 M171 121H432 M171 164H432"/></g>
<g stroke-width="16" stroke="#0b6460">
<line id="lr-bar0" x1="171" x2="258" y1="35" y2="35"/>
<line id="lr-bar1" x1="171" x2="258" y1="78" y2="78"/>
<line id="lr-bar2" x1="171" x2="258" y1="121" y2="121" stroke="#ae5428"/>
<line id="lr-bar3" x1="171" x2="258" y1="164" y2="164"/>
</g>
<g stroke="#93aaa2"><path d="M171 10V183 M345 10V183 M432 10V183"/></g>
<path d="M258 8V183" stroke="#242e31" stroke-width="1.8" stroke-dasharray="3 3"/>
<g fill="#214445">
<text x="1" y="41">Trace × 1</text><text x="1" y="84">Traceless × 5</text><text x="1" y="127" fill="#92421c">Antisym. × 3</text><text x="1" y="170">Remaining × 15</text>
<g text-anchor="end" font-variant-numeric="tabular-nums">
<text x="511" y="41" id="lr-val0">1.000</text><text x="511" y="84" id="lr-val1">1.000</text><text x="511" y="127" fill="#92421c" id="lr-val2">1.000</text><text x="511" y="170" id="lr-val3">1.000</text>
</g>
<g text-anchor="middle" fill="#475d5a"><text x="171" y="206">0</text><text x="258" y="206">1 · ideal</text><text x="345" y="206">2</text><text x="432" y="206">3</text></g>
</g>
</svg>
<div class="lr-result" aria-live="polite"><strong id="lr-head">Isotropic · sin² θW = 1/4 under the phase rule</strong><span id="lr-verdict">The comparison retains one third of the original direction on average. Reversing the test plane cancels this contribution to the quadratic cost.</span></div>
<p class="lr-note" id="lr-caption">Numbers compare the four responses with the target value of one. The orange bar tracks the three components lost by a direct identification.</p>
<noscript><p>The initial chart shows one overlap. Enable JavaScript to compare cases. All four formulas and their interpretation appear in the text.</p></noscript>
<script>
(function(){
 const g=k=>document.getElementById('lr-'+k);
 const text=(k,v)=>g(k).textContent=String(v);
 const tiny=x=>Math.abs(x)<1e-13?0:x;
 const rounded=(x,p)=>x!==0&&Math.abs(x)<Math.pow(10,-p)?x.toExponential(1):x.toFixed(p);
 function render(){
  const mode=g('mode').value,n=+g('number').value,deg=+g('deg').value,t=deg*Math.PI/180;
  const axial=mode==='axes',fixed=mode==='fixed',joint=mode==='joint';
  g('rotate').hidden=!(axial||fixed);
  text('label',joint?'Witnesses':mode==='pass'?'Successive comparisons':'Rotations');
  text('steps',n);text('arc',deg+'°');
  const q=tiny((1+2*Math.cos(t)+2*Math.cos(2*t))/5);
  const one=tiny((1+2*Math.cos(t))/3);
  const d=joint?n*(n-1)/((n+2)*(n+3)):axial?Math.pow(q,n):fixed?1:0;
  const mean=joint?n/(n+2):axial?Math.pow(one,n):fixed?tiny((1+2*Math.cos(n*t))/3):Math.pow(1/3,n);
  const vals=[1+2*d,1+d/5,1-d,1];
  text('rank',(d===1?21:24)+' of 24');
  text('mean',rounded(mean,4));
  text('error',!d?'0%':rounded(200*Math.abs(d),2)+'%');
  vals.forEach((v,i)=>{g('bar'+i).setAttribute('x2',String(171+87*v));text('val'+i,v.toFixed(3))});
  text('desc','Trace, symmetric traceless, antisymmetric and remaining sectors have values '+vals.map(v=>v.toFixed(4)).join(', ')+'.');
  text('head',!d?'Isotropic · sin² θW = 1/4 under the phase rule':d===1?'Three directions are invisible':'Full rank · a preferred comparison survives');
  let msg='';
  if(fixed)msg='One fixed rotation changes which three combinations disappear. Its eigenvalues stay the same.'+((deg*n)%360===0?' This sequence returns to the original frame.':'');
  else if(axial)msg=!d?'An isotropic distribution of axes at this angle cancels the quadrupole exactly. Higher moments can still differ.':d===1?'This leaves the internal line tied to the first lane.':(one===0?'The mean direction vanishes. ':'')+'The remaining quadrupole is '+rounded(d,5)+'. Each independent rotation multiplies it by '+rounded(q,3)+'.';
  else if(joint)msg=n===1?'One successful comparison passes the phase test. Add a second witness to test the effect of requiring agreement.':'The witnesses test the very same candidate. Their likelihoods multiply, favoring the original lane more sharply.';
  else msg=n===1?'The comparison retains one third of the original direction on average. Reversing the test plane cancels this contribution to the quadratic cost.':'The next line is prepared from the previous one. The mean shrinks by a factor of three at each step. The quadratic response remains isotropic.';
  text('verdict',msg);
  text('caption','Bars show normalized eigenvalues, rounded to three decimals. Orange tracks the three missing modes of the directly tied case.'+(fixed?' The sector labels refer to the rotated frame. Mean alignment is averaged over starting lanes.':axial?' The matching hyperbolic leg length is '+(deg===180?'unbounded':(2*Math.atanh(Math.sqrt(Math.tan(t/4)))).toFixed(4)) + '.':''));
 }
 function preset(id,mode,n,deg){g(id).onclick=()=>{g('mode').value=mode;g('number').value=n;g('deg').value=deg;render()}}
 preset('one','pass',1,120);preset('two','joint',2,120);preset('tie','fixed',1,0);preset('five','axes',1,72);preset('third','axes',3,120);preset('same','fixed',3,120);
 g('mode').onchange=render;g('number').oninput=render;g('deg').oninput=render;render();
})();
</script>
</section>
