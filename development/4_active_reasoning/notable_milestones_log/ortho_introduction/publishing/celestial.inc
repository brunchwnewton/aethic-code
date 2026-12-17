<div class="pairs767" id="c-lab">
<style>
.pairs767{margin:1.35rem 0;padding:1.2rem;border:1px solid #b9cfca;background:#fff;font:15px/1.48 system-ui;color:#183f40;box-shadow:0 3px 0 #103f400b}
.pairs767 .cap{font-size:.8rem;color:#785030;letter-spacing:.09em;font-weight:700;text-transform:uppercase}
.pairs767 h4{font:normal 1.56rem/1.12 Georgia,serif;margin:.3rem 0 .65rem;color:#103f40}
.pairs767 .sliders{margin:1.15rem 0;display:grid;gap:1rem;grid-template-columns:repeat(3,minmax(0,1fr))}
.pairs767 label{display:block;font-weight:600;font-size:.88rem}
.pairs767 output{display:block;color:#8a421b;font-size:1.06rem;padding:.25rem 0;font-variant-numeric:tabular-nums}
.pairs767 input{margin:0;width:100%;accent-color:#0d6058;cursor:pointer}
.pairs767 .figs{display:grid;grid-template-columns:1fr 1fr;gap:.6rem}
.pairs767 figure{margin:0;background:#f0f6f3;padding:.8em;min-width:0}
.pairs767 figure+figure{background:#f9f3e9}
.pairs767 figcaption{font:bold .9rem/1.3 system-ui}
.pairs767 svg{width:100%;height:auto;display:block;overflow:visible}
.pairs767 svg text{font:13px system-ui;fill:#345857}
.pairs767 .readings{display:grid;grid-template-columns:repeat(3,1fr);gap:.6em;margin:1rem 0}
.pairs767 .readings>div{min-width:0;border-top:2px solid #b2c9bf;padding-top:.6rem;font-size:.85rem}
.pairs767 .readings span{display:block;color:#0c504c;font-size:1.3rem;font-variant-numeric:tabular-nums}
.pairs767 .choices{display:flex;flex-wrap:wrap;gap:.5rem}
.pairs767 button{background:#fff;border:1px solid #72a19b;border-radius:4px;color:#0c504c;font:600 .86rem system-ui;padding:.53rem .75rem;cursor:pointer}
.pairs767 button:hover,.pairs767 button[aria-pressed=true]{background:#104d48;border-color:#104d48;color:#fff}
.pairs767 .foot{margin:.8rem 0 0;font-size:.9rem}
.pairs767 .status{background:#eaf1f0;padding:.8rem;border-left:3px solid #42968b}
@media(max-width:610px){.pairs767{padding:.86rem}.pairs767 .figs,.pairs767 .sliders{grid-template-columns:1fr}.pairs767 .sliders{gap:.45rem}.pairs767 label output{float:right;padding:0}.pairs767 .readings>div{font-size:.78rem}.pairs767 .readings span{font-size:1rem}}
@media print{.pairs767 .choices,.pairs767 input{display:none}.pairs767 figure{break-inside:avoid}}
</style>
<div class="cap">Interactive · two reference nodes</div>
<h4>What disappears when the source is held?</h4>
<p>Use the same conditioning strength on the local null family and the response model. The second panel shows why a ray that agrees at its own node can still miss a different observer.</p>
<div class="choices">
<button id="c-open" type="button">Open</button>
<button id="c-part" type="button">Partial hold</button>
<button id="c-held" type="button">Fully held</button>
<button id="c-reset" type="button">Reset all</button>
</div>
<div class="sliders">
<label>Relative scale ε <output id="c-eout" for="c-e"></output><input id="c-e" type="range" min="0" max="100" value="50"></label>
<label>Initial half-angle <output id="c-dout" for="c-d"></output><input id="c-d" type="range" min="0" max="75" value="45"></label>
<label>Node separation χ <output id="c-xout" for="c-x"></output><input id="c-x" type="range" min="0" max="60" value="30"></label>
</div>
<div class="figs">
<figure>
<figcaption>Local lane directions</figcaption>
<svg role="img" aria-label="Two symmetric lanes relative to the local axis with dashed initial directions" viewBox="0 0 278 226">
<path d="M34 113 H251" stroke="#8aa8a1" stroke-dasharray="4 4"/>
<path d="M103 18 A98 98 0 0 1 103 208" stroke="#a6c5bb" fill="none"/>
<path id="c-ghost" stroke="#708784" stroke-width="1.7" fill="none" stroke-dasharray="4 5"/>
<path id="c-fill" fill="#c5ded7"/>
<path id="c-top" stroke="#106b62" stroke-width="3" fill="none"/>
<path id="c-bot" stroke="#aa5023" stroke-width="3" fill="none"/>
<circle id="c-t" r="5" fill="#106b62"/><circle id="c-b" r="5" fill="#aa5023"/>
<circle cx="79" cy="113" r="4" fill="#1c4243"/>
<text x="16" y="118">Node</text>
<text x="194" y="103">Mean</text>
<text x="192" y="22">Initial</text><path d="M191 30h37" stroke="#708784" stroke-width="1.7" stroke-dasharray="4 5"/>
<text id="c-angle" x="139" y="222" text-anchor="middle" style="font-weight:600"></text>
</svg>
The dashed rays show the starting split. The colored rays meet as ε goes to zero.
</figure>
<figure>
<figcaption>One locally agreeing ray</figcaption>
<svg role="img" aria-label="Gnomonic image of a line with an impact distance from a different observer" viewBox="0 0 278 226">
<path d="M23 172 H253 M23 103 H253 M23 34 H253" fill="none" stroke="#d6c9b2" stroke-dasharray="3 5"/>
<text x="10" y="107">1</text><text x="10" y="38">2</text>
<path id="c-impact" stroke="#b45928" stroke-width="2.6" fill="none"/>
<path id="c-ray" stroke="#0c6158" stroke-width="3" fill="none"/>
<path id="c-tip" fill="#0c6158"/>
<circle cx="109" cy="172" r="4" fill="#1c4243"/>
<circle id="c-node" cx="109" r="4.5" fill="#0c6158"/>
<text x="109" y="191" text-anchor="middle">Observer</text>
<text id="c-raylabel" x="109" text-anchor="middle">Emitting node</text>
<text id="c-dist" x="139" y="222" text-anchor="middle" style="font-weight:600"></text>
</svg>
The other observer measures an offset set by χ. Distances are in units of the leaf radius.
</figure>
</div>
<div class="readings">
<div>Mobility μ<span id="c-mu"></span></div>
<div>Initial spin acceleration<span id="c-acc"></span></div>
<div>Light pole weight<span id="c-res"></span></div>
</div>
<div id="c-msg" class="status" aria-live="polite"></div>
<p class="foot">The acceleration uses the null counterexample in §4. The last number is the weight of the lighter pole in the second detector of §7. All values are dimensionless. These are separate examples.</p>
<script>
(()=>{
 const el=k=>document.getElementById('c-'+k), set=(k,v)=>el(k).textContent=v, attr=(k,p,v)=>el(k).setAttribute(p,v), deg=Math.PI/180;
 const pos=(d,r=98)=>[79+r*Math.cos(d),113-r*Math.sin(d)];
 function render(){
 const e=+el('e').value/100,d=+el('d').value*deg,x=+el('x').value*deg,mu=e*e,
 a=Math.atan(e*Math.tan(d)),X=Math.tan(x),h=172-X*69;
 const gap=1+2*mu,l=Math.hypot(gap,2*mu),R=2*mu*mu/(l*(l+gap));
 set('eout',e.toFixed(2));set('dout',el('d').value+'°');set('xout',el('x').value+'°');
 attr('ghost','d','M'+pos(d)+' L79 113 L'+pos(-d));
 attr('fill','d','M'+pos(a)+' L79 113 L'+pos(-a)+' Z');
 [['top','t',a],['bot','b',-a]].forEach(([k,s,t])=>{const [X,Y]=pos(t);attr(k,'d','M79 113 L'+X+' '+Y);attr(s,'cx',X);attr(s,'cy',Y)});
 set('angle','Lane separation '+(2*a/deg).toFixed(1)+'°');
 attr('ray','d','M31 '+h+' H244');attr('tip','d','M236 '+(h-5)+' l14 5 -14 5 Z');
 attr('impact','d','M109 172 V'+h);attr('node','cy',h);attr('raylabel','y',h-10);
 set('dist','Impact '+X.toFixed(3)+' ℓ');
 set('mu',mu.toFixed(4));set('acc',(mu*135/136).toFixed(5));set('res',R.toFixed(6));
 const status=e===0?'The source is held. Its spin coordinate is fixed, even while the conjugate momentum changes.':e===1?'The source is free to move in the original eight-dimensional geometry.':'The source can still move. The spin acceleration here is '+(100*mu).toFixed(2)+'% of the free value.';
 set('msg',status+(X===0?' The nodes coincide, so the offset is zero.':' The other node still sees a finite impact.'));
 for(const [k,v] of [['open',1],['part',.5],['held',0]])attr(k,'aria-pressed',String(v===e));
 }
 for(const k of ['e','d','x'])el(k).addEventListener('input',render);
 for(const [k,v] of [['open',100],['part',50],['held',0],['reset',50]])el(k).onclick=()=>{el('e').value=v;if(k==='reset'){el('d').value=45;el('x').value=30}render()};
 render();
})();
</script></div>
