<div id="lab-fiber" class="trial811">
<h3>What disappears along the circle?</h3>
<p>Change the reference imbalance. The green curve shows the fraction of the original circle length. The orange curve gives the bright-port probability after one compensated circuit.</p>
<label for="fiber-in">Signed imbalance <output id="fiber-val" for="fiber-in">0.50</output></label>
<input id="fiber-in" type="range" min="-100" max="100" step="1" value="50">
<svg viewBox="0 0 460 232" role="img" aria-label="Circle length peaks at balance while the compensated output vanishes there.">
<g fill="none" stroke="#d2ded7"><path d="M47 26H425 M47 105H425 M47 184H425 M236 26V184"/></g>
<path d="M47 184 A189 158 0 0 1 425 184" fill="none" stroke="#116157" stroke-width="3.5"/>
<path id="fiber-curve" fill="none" stroke="#b65a2b" stroke-width="3" stroke-dasharray="6 4"/>
<path id="fiber-pointer" stroke="#4b5868" stroke-width="1.5" fill="none"/>
<circle id="fiber-pos" r="6" fill="#116157" stroke="white" stroke-width="1.5"/>
<circle id="fiber-light" r="5" fill="#b65a2b" stroke="white" stroke-width="1.5"/>
<g text-anchor="middle"><text x="52" y="213">−1</text><text x="236" y="213">Balance</text><text x="419" y="213">+1</text></g>
<g text-anchor="end"><text x="34" y="31">1</text><text x="34" y="190">0</text></g></svg>
<div class="vals" aria-live="polite"><div>Circle length / π<strong id="fiber-length"></strong></div><div>Phase / π (lift)<strong id="fiber-phase"></strong></div><div>Bright port<strong id="fiber-prob"></strong></div></div>
<p class="tip" id="fiber-reading"></p>
<button id="fiber-low" type="button">Second column</button>
<button id="fiber-mid" type="button">Balance</button>
<button id="fiber-high" type="button">First column</button>
<p><strong>Same setting in the two-tag experiment</strong></p>
<div class="vals"><div>Path visibility<strong id="fiber-vis"></strong></div><div>Best pure-tag contrast<strong id="fiber-disc"></strong></div><div>Random-tag contrast<strong id="fiber-random"></strong></div></div>
<p class="tip">These compare pure markers with a fully readable random tag at matching visibility. They are a second experiment. The graph above uses a compensated loop. See §22 for the preparation.</p>
<script>
(function(){
 const g=k=>document.getElementById('fiber-'+k),w=g('in'),P=s=>Math.sin(s*Math.PI/2)**2;
 let d='';for(let i=-100;i<=100;i++){let s=i/100;d+=(i===-100?'M':'L')+(236+189*s)+' '+(184-158*P(s))}
 g('curve').setAttribute('d',d);
 function run(){let s=+w.value/100,r=Math.sqrt(Math.max(0,1-s*s)),x=236+189*s;
  g('val').textContent=s.toFixed(2);g('length').textContent=r.toFixed(4);g('phase').textContent=(1-s).toFixed(2);g('prob').textContent=P(s).toFixed(4);
  g('vis').textContent=Math.abs(s).toFixed(4);g('disc').textContent=r.toFixed(4);g('random').textContent=(1-Math.abs(s)).toFixed(4);
  g('pointer').setAttribute('d','M'+x+' 19V191');
  for(const [id,y] of [['pos',r],['light',P(s)]]){g(id).setAttribute('cx',x);g(id).setAttribute('cy',184-158*y)}
  g('reading').textContent=Math.abs(s)===1?'One column remains. The phase is zero modulo a full turn. The path stays on one ray.':s===0?'The full projective position survives in correlations. Each subsystem alone is completely unpolarized.':'Both columns survive. The circle is shorter, and still distinguishes positions along the fiber.';
 }
 w.oninput=run;
 for(const [id,v] of [['low',-100],['mid',0],['high',100]])g(id).onclick=()=>{w.value=v;run()};run();
})();
</script>
</div>
