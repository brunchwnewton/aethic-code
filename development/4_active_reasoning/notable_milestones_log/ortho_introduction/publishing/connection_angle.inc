<section id="angle-lab" aria-label="Weinberg angle and scalar conditioning explorer">
<style>
#angle-lab{font:16px/1.46 system-ui,sans-serif;--sea:#09645d;--rust:#9b461c;--iris:#595a94;font-variant-numeric:tabular-nums;background:#edf3f0;border:1px solid #bfd1cb;padding:clamp(12px,3vw,26px);margin:2em 0;border-radius:12px;color:#213f40}
#angle-lab h3{font:normal 30px/1.1 Georgia,serif;margin:.3em 0 .4em;color:#104b48}
#angle-lab h4{font-size:18px;line-height:1.3;margin:1.3em 0 .5em}
#angle-lab p{margin:.6em 0}
#angle-lab .ca-cap{font-size:12px;letter-spacing:.14em;text-transform:uppercase;font-weight:bold;color:var(--rust)}
#angle-lab .ca-split{display:grid;grid-template-columns:minmax(0,1.2fr) minmax(0,1fr);gap:17px;align-items:center;margin:16px 0}
#angle-lab svg{display:block;width:100%;max-width:470px;margin:auto;border-radius:8px;background:#fffefa;font:15px system-ui,sans-serif;fill:#27464a}
#angle-lab label{display:block;font-size:15px;font-weight:600;margin:12px 0 0}
#angle-lab output{color:var(--sea);font-weight:700;float:right;margin-left:6px}
#angle-lab input{width:100%;height:25px;accent-color:var(--sea);margin:4px 0;cursor:pointer}
#angle-lab button{border:1px solid #48726f;background:white;color:#165454;border-radius:6px;margin:4px 3px 3px 0;padding:8px 10px;font:600 14px/1.2 system-ui;cursor:pointer}
#angle-lab button:hover,#angle-lab button:active{background:var(--sea);color:white}
#angle-lab :focus-visible{outline:3px solid #9b461c;outline-offset:3px}
#angle-lab .ca-metrics{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px;margin:.7em 0}
#angle-lab .ca-metrics div{background:#fffefa;padding:12px;border-radius:6px;font-size:14px}
#angle-lab .ca-metrics b{display:block;color:var(--sea);font:normal clamp(21px,3.3vw,28px)/1.35 Georgia,serif;font-variant-numeric:tabular-nums}
#angle-lab .ca-key{display:flex;flex-wrap:wrap;gap:6px 16px;font-size:14px;font-weight:600;margin:.6em 0}
#angle-lab .ca-note{font-size:14px;line-height:1.46}
#angle-lab .ca-rule{padding-top:19px;border-top:1px solid #afc7bf;margin-top:24px}
#angle-lab .ca-result{border-left:3px solid var(--rust);background:#fffefa;padding:10px 13px;margin:12px 0}
#angle-lab .ca-em{color:var(--sea)}#angle-lab .ca-ref{color:var(--iris)}#angle-lab .ca-h{color:var(--rust)}
@media(max-width:740px){#angle-lab .ca-split{grid-template-columns:1fr;gap:6px}#angle-lab .ca-metrics div{padding:8px;font-size:13px}}
@media(max-width:430px){#angle-lab .ca-metrics{grid-template-columns:1fr}#angle-lab .ca-metrics div{display:flex;align-items:center;justify-content:space-between}}
@media print{#angle-lab .ca-split{grid-template-columns:1fr 1fr}#angle-lab input,#angle-lab button{display:none}}
</style>
<div class="ca-cap">Interactive · two comparisons</div>
<h3>How far apart are the photons?</h3>
<p>Turn up the response shared by the two readings. Then decide how much the selected photon counts when the scalar reference is chosen.</p>
<noscript>Enable JavaScript for the controls. The example in the text uses θ = 28.75°, β = 14.37° and a locked magnitude.</noscript>
<div class="ca-split">
<div>
<svg viewBox="0 0 370 326" role="img" aria-labelledby="ca-diagram">
<title id="ca-diagram">Unit directions in the canonical neutral plane</title>
<defs><marker id="ca-tip" markerWidth="6" markerHeight="6" viewBox="0 0 6 6" refX="5" refY="3" orient="auto"><path d="M0 0L6 3L0 6Z" fill="#09645d"/></marker></defs>
<g transform="translate(158 169)">
<circle r="132" stroke="#cfdfd9" stroke-width="1.5" fill="none"/>
<path d="M-145 0H178 M0 -145V141" stroke="#b0c8c0" stroke-width="1.2"/>
<path id="ca-wedge" d="M115.732 -63.482 A132 132 0 0 1 115.732 63.482 L0 0 Z" fill="#d4ebe5"/>
<path id="ca-chord" d="M115.732 -63.482 L115.732 63.482" stroke="#778f88" stroke-width="1.5" stroke-dasharray="4 4"/>
<path id="ca-arc" d="M51.729 -28.375 A59 59 0 0 1 51.729 28.375" stroke="#09645d" stroke-width="1.5" fill="none"/>
<path id="ca-upper" d="M0 0 L115.732 -63.482" stroke="#09645d" stroke-width="3" marker-end="url(#ca-tip)"/>
<path id="ca-lower" d="M0 0 L115.732 63.482" stroke="#09645d" stroke-dasharray="6 3" stroke-width="2.5" marker-end="url(#ca-tip)"/>
<path d="M0 0H132" stroke="#515585" stroke-width="2.3"/>
<path id="ca-zline" d="M0 0 L-63.482 -115.732" stroke="#595a94" stroke-width="3"/>
<path id="ca-perp" d="M14.028 -7.695 l-7.695 -14.028 l-14.028 7.695" stroke="#595a94" stroke-width="1.3" fill="none"/>
<path id="ca-scalar" d="M0 0 L100.745 -25.816" stroke="#ae501a" stroke-width="3" stroke-dasharray="4 3"/>
<circle id="ca-mark" cx="100.74484865634372" cy="-25.816186186390883" r="5" fill="#ae501a" stroke="#fff" stroke-width="1.5"/>
<circle r="3.5" fill="#173c42"/>
<g font-weight="600"><text x="163" y="5" fill="#595a94">B</text><text x="6" y="-141">W³</text>
<text id="ca-tagp" x="121.73247745270477" y="-67.48223107814647" fill="#09645d">A+</text><text id="ca-tagm" x="121.73247745270477" y="75.48223107814647" fill="#09645d">A−</text>
<text id="ca-tagz" x="-68.48223107814647" y="-119.73247745270476" fill="#595a94" text-anchor="end">Z+</text></g>
</g>
</svg>
<div class="ca-key"><span class="ca-em">A+ and A−</span><span class="ca-ref">B and Z+</span><span class="ca-h">● Retained direction</span></div>
</div>
<div>
<label for="ca-share">Shared / separate <output id="ca-hval" for="ca-share">1.1618</output></label>
<input id="ca-share" type="range" min="0" max="4" step="0.00001" value="1.16179">
<button id="ca-isotropic" type="button">Equal kinetic terms</button>
<button id="ca-guide" type="button">Guide angle</button>
<label for="ca-weight">Photon weight <output id="ca-wval" for="ca-weight">50%</output></label>
<input id="ca-weight" type="range" min="5" max="100" value="50">
<button id="ca-bisect" type="button">Equal weights</button>
<button id="ca-follow" type="button">Photon alone</button>
<p class="ca-note">The green wedge spans 2θ. Its center is B. The orange marker measures β upward from B. The Z direction stays perpendicular to A+.</p>
</div>
</div>
<div class="ca-metrics" aria-live="polite">
<div>Weak angle θ<b id="ca-theta">28.75°</b></div><div>Scalar target β<b id="ca-beta">14.37°</b></div><div>sin² θ<b id="ca-s2">0.23129</b></div>
</div>
<div class="ca-cap ca-rule">One scalar or two?</div>
<h3>Keep the local mass, change the shape</h3>
<p>The curves share their minimum and curvature at the selected target. Move away from it and their slopes separate. The plot is normalized to compare shapes independently of the mass scale.</p>
<div class="ca-split">
<div>
<svg viewBox="0 0 370 292" role="img" aria-label="Literal and smooth scalar potentials near the first vacuum, at equal local curvature">
<path d="M39 39H350 M39 141H350" stroke="#d7e3dc" stroke-dasharray="4 3"/>
<path d="M39 26V243H350" stroke="#92a9a4" fill="none"/>
<path d="M221.94 32V244" stroke="#92a9a4" stroke-dasharray="3 4"/>
<text x="14" y="44">1</text><text x="6" y="146">½</text><text x="14" y="247">0</text>
<text x="42" y="21" font-size="14">Normalized potential</text>
<path id="ca-lit" d="M39.000 39.000 L40.829 43.102 L42.659 47.163 L44.488 51.182 L46.318 55.159 L48.147 59.094 L49.976 62.988 L51.806 66.840 L53.635 70.649 L55.465 74.418 L57.294 78.144 L59.124 81.828 L60.953 85.471 L62.782 89.071 L64.612 92.630 L66.441 96.147 L68.271 99.622 L70.100 103.054 L71.929 106.445 L73.759 109.794 L75.588 113.101 L77.418 116.366 L79.247 119.589 L81.076 122.770 L82.906 125.909 L84.735 129.006 L86.565 132.061 L88.394 135.075 L90.224 138.046 L92.053 140.975 L93.882 143.862 L95.712 146.707 L97.541 149.510 L99.371 152.271 L101.200 154.991 L103.029 157.668 L104.859 160.303 L106.688 162.897 L108.518 165.449 L110.347 167.958 L112.176 170.426 L114.006 172.852 L115.835 175.236 L117.665 177.578 L119.494 179.879 L121.324 182.137 L123.153 184.354 L124.982 186.529 L126.812 188.663 L128.641 190.754 L130.471 192.804 L132.300 194.813 L134.129 196.779 L135.959 198.705 L137.788 200.588 L139.618 202.430 L141.447 204.231 L143.276 205.990 L145.106 207.707 L146.935 209.383 L148.765 211.018 L150.594 212.611 L152.424 214.164 L154.253 215.674 L156.082 217.144 L157.912 218.572 L159.741 219.960 L161.571 221.306 L163.400 222.611 L165.229 223.875 L167.059 225.098 L168.888 226.280 L170.718 227.422 L172.547 228.522 L174.376 229.582 L176.206 230.601 L178.035 231.579 L179.865 232.516 L181.694 233.413 L183.524 234.270 L185.353 235.086 L187.182 235.862 L189.012 236.597 L190.841 237.292 L192.671 237.946 L194.500 238.561 L196.329 239.135 L198.159 239.670 L199.988 240.164 L201.818 240.618 L203.647 241.033 L205.476 241.408 L207.306 241.743 L209.135 242.038 L210.965 242.294 L212.794 242.510 L214.624 242.686 L216.453 242.824 L218.282 242.922 L220.112 242.980 L221.941 243.000 L223.771 242.980 L225.600 242.922 L227.429 242.824 L229.259 242.688 L231.088 242.513 L232.918 242.299 L234.747 242.046 L236.576 241.755 L238.406 241.426 L240.235 241.058 L242.065 240.652 L243.894 240.207 L245.724 239.725 L247.553 239.204 L249.382 238.646 L251.212 238.049 L253.041 237.415 L254.871 236.743 L256.700 236.034 L258.529 235.287 L260.359 234.503 L262.188 233.681 L264.018 232.822 L265.847 231.926 L267.676 230.993 L269.506 230.023 L271.335 229.016 L273.165 227.973 L274.994 226.892 L276.824 225.776 L278.653 224.623 L280.482 223.433 L282.312 222.208 L284.141 220.946 L285.971 219.648 L287.800 218.314 L289.629 216.945 L291.459 215.540 L293.288 214.099 L295.118 212.623 L296.947 211.111 L298.776 209.564 L300.606 207.982 L302.435 206.365 L304.265 204.713 L306.094 203.026 L307.924 201.305 L309.753 199.549 L311.582 197.759 L313.412 195.934 L315.241 194.075 L317.071 192.182 L318.900 190.255 L320.729 188.294 L322.559 186.299 L324.388 184.271 L326.218 182.209 L328.047 180.114 L329.876 177.986 L331.706 175.824 L333.535 173.630 L335.365 171.403 L337.194 169.143 L339.024 166.850 L340.853 164.525 L342.682 162.167 L344.512 159.778 L346.341 157.356 L348.171 154.902 L350.000 152.417" stroke="#9b461c" stroke-width="3" fill="none"/>
<path id="ca-smooth" d="M39.000 192.000 L40.829 192.010 L42.659 192.042 L44.488 192.094 L46.318 192.167 L48.147 192.260 L49.976 192.374 L51.806 192.509 L53.635 192.664 L55.465 192.840 L57.294 193.036 L59.124 193.252 L60.953 193.489 L62.782 193.745 L64.612 194.020 L66.441 194.316 L68.271 194.630 L70.100 194.964 L71.929 195.317 L73.759 195.688 L75.588 196.078 L77.418 196.486 L79.247 196.912 L81.076 197.356 L82.906 197.817 L84.735 198.295 L86.565 198.789 L88.394 199.300 L90.224 199.827 L92.053 200.370 L93.882 200.928 L95.712 201.501 L97.541 202.088 L99.371 202.690 L101.200 203.305 L103.029 203.934 L104.859 204.575 L106.688 205.228 L108.518 205.894 L110.347 206.571 L112.176 207.258 L114.006 207.956 L115.835 208.664 L117.665 209.381 L119.494 210.107 L121.324 210.842 L123.153 211.584 L124.982 212.332 L126.812 213.088 L128.641 213.849 L130.471 214.616 L132.300 215.387 L134.129 216.162 L135.959 216.941 L137.788 217.722 L139.618 218.505 L141.447 219.290 L143.276 220.075 L145.106 220.860 L146.935 221.645 L148.765 222.428 L150.594 223.208 L152.424 223.986 L154.253 224.760 L156.082 225.530 L157.912 226.294 L159.741 227.052 L161.571 227.804 L163.400 228.547 L165.229 229.283 L167.059 230.008 L168.888 230.724 L170.718 231.429 L172.547 232.122 L174.376 232.802 L176.206 233.469 L178.035 234.121 L179.865 234.758 L181.694 235.379 L183.524 235.982 L185.353 236.568 L187.182 237.134 L189.012 237.681 L190.841 238.207 L192.671 238.711 L194.500 239.192 L196.329 239.649 L198.159 240.082 L199.988 240.488 L201.818 240.869 L203.647 241.221 L205.476 241.545 L207.306 241.839 L209.135 242.103 L210.965 242.335 L212.794 242.533 L214.624 242.699 L216.453 242.829 L218.282 242.923 L220.112 242.981 L221.941 243.000 L223.771 242.980 L225.600 242.920 L227.429 242.819 L229.259 242.676 L231.088 242.489 L232.918 242.257 L234.747 241.980 L236.576 241.656 L238.406 241.285 L240.235 240.864 L242.065 240.393 L243.894 239.871 L245.724 239.297 L247.553 238.669 L249.382 237.986 L251.212 237.248 L253.041 236.453 L254.871 235.600 L256.700 234.687 L258.529 233.714 L260.359 232.680 L262.188 231.583 L264.018 230.422 L265.847 229.195 L267.676 227.903 L269.506 226.543 L271.335 225.115 L273.165 223.617 L274.994 222.048 L276.824 220.407 L278.653 218.693 L280.482 216.904 L282.312 215.040 L284.141 213.098 L285.971 211.079 L287.800 208.980 L289.629 206.801 L291.459 204.540 L293.288 202.197 L295.118 199.769 L296.947 197.257 L298.776 194.658 L300.606 191.971 L302.435 189.195 L304.265 186.330 L306.094 183.373 L307.924 180.325 L309.753 177.182 L311.582 173.945 L313.412 170.612 L315.241 167.182 L317.071 163.653 L318.900 160.025 L320.729 156.297 L322.559 152.466 L324.388 148.533 L326.218 144.495 L328.047 140.352 L329.876 136.103 L331.706 131.746 L333.535 127.280 L335.365 122.704 L337.194 118.017 L339.024 113.218 L340.853 108.305 L342.682 103.278 L344.512 98.135 L346.341 92.875 L348.171 87.497 L350.000 82.000" stroke="#09645d" stroke-width="3" fill="none" stroke-dasharray="6 3"/>
<circle cx="221.94" cy="243" r="4" fill="#1d524d"/>
<text x="39" y="266" text-anchor="middle">0</text>
<text x="221.94" y="266" text-anchor="middle">β</text>
<text x="350" y="266" text-anchor="end">1.7β</text>
<text x="43" y="285" font-size="13">Scalar angle ϑ</text>
</svg>
<div class="ca-key"><span class="ca-h">━ Literal sine difference</span><span class="ca-em">┄ Smooth square</span></div>
</div>
<div>
<label for="ca-lock">Magnitude response L <output id="ca-lval" for="ca-lock">1.0000</output></label>
<input id="ca-lock" type="range" min="0" max="1" step="0.00001" value="1">
<button id="ca-free" type="button">Relax</button>
<button id="ca-same" type="button">Set L to overlap</button>
<button id="ca-tied" type="button">Lock</button>
<p class="ca-note">This changes both curves’ overall energy equally. The normalized shapes stay fixed. “Set L to overlap” copies the current photon overlap once.</p>
<p class="ca-note">Cubic coupling relative to the Standard Model<br><strong class="ca-h" id="ca-kl">-0.064</strong> literal<br><strong class="ca-em" id="ca-ks">+0.905</strong> smooth</p>
</div>
</div>
<div class="ca-metrics" aria-live="polite">
<div>Photon overlap<b id="ca-rho">0.53742</b></div><div>mₕ² / mZ²<b id="ca-ratio">1.87676</b></div><div>mₕ at fixed mZ<b id="ca-mass">124.92 GeV</b></div>
</div>
<div class="ca-result" id="ca-verdict">Both conditions hold. The trial mass ratio squared is 1 + cos θ.</div>
<p class="ca-note">Illustrative tree model at mZ = 91.1876 GeV. The controls compare effective realizations. A detector cannot tune the measured masses by turning these knobs.</p>
<button type="button" id="ca-reset">Reset to the half-angle benchmark</button>
<script>
(()=>{
const el=k=>document.getElementById('ca-'+k), put=(k,x)=>{el(k).textContent=x}, attr=(k,a,x)=>el(k).setAttribute(a,x);
const ref=1.16179;
const point=(a,r)=>[r*Math.cos(a),-r*Math.sin(a)], coord=p=>p.map(n=>n.toFixed(3)).join(' '), path=(k,d)=>attr(k,'d',d);
function draw(){
 const H=+el('share').value,w=+el('weight').value/100,L=+el('lock').value;
 const t=Math.atan2(1,Math.sqrt(1+2*H)), c=Math.cos(t), s=Math.sin(t),rho=H/(1+H), b=Math.atan2(w*s,1-w+w*c);
 const a=point(t,132),m=point(-t,132),z=point(t+Math.PI/2,132),u=point(b,104);
 const arc=r=>'M'+coord(point(t,r))+' A'+r+' '+r+' 0 0 1 '+coord(point(-t,r));
 path('wedge',arc(132)+' L0 0 Z');path('arc',arc(59));
 path('upper','M0 0 L'+coord(a));path('lower','M0 0 L'+coord(m));path('zline','M0 0 L'+coord(z));
 path('chord','M'+coord(a)+' L'+coord(m));path('scalar','M0 0 L'+coord(u));
 path('perp','M'+coord(point(t,16))+' l'+coord(point(t+Math.PI/2,16))+' l'+coord(point(t,-16)));
 attr('mark','cx',u[0]);attr('mark','cy',u[1]);
 for(const [k,p,dx,dy] of [['tagp',a,6,-4],['tagm',m,6,12],['tagz',z,-5,-4]]){attr(k,'x',p[0]+dx);attr(k,'y',p[1]+dy)}
 const degree=t=>(t*180/Math.PI).toFixed(2)+'°', cb=Math.cos(b),sb=Math.sin(b),ratio=(1+L)*cb*cb;
 put('theta',degree(t));put('beta',degree(b));put('s2',(s*s).toFixed(5));put('rho',rho.toFixed(5));
 put('hval',H.toFixed(4));put('wval',(100*w).toFixed(0)+'%');put('lval',L.toFixed(4));
 put('kl',(-sb*sb/cb).toFixed(3));put('ks','+'+(Math.cos(2*b)/cb).toFixed(3));
 put('ratio',ratio.toFixed(5));put('mass',(91.1876*Math.sqrt(ratio)).toFixed(2)+' GeV');
 const curves=[[],[]];
 for(let i=0;i<=170;i++){
 const x=39+311*i/170, q=Math.sin(b*i/100)/sb;
 [(q-1)**2,(q*q-1)**2/4].forEach((v,k)=>curves[k].push((i?'L':'M')+coord([x,243-204*v])));
 }
 path('lit',curves[0].join(' '));path('smooth',curves[1].join(' '));
 put('verdict',w===.5&&L===1?'Both conditions hold. The trial mass ratio squared is 1 + cos θ.':'At this angle the archive target is '+(1+c).toFixed(5)+'. '+(w!==.5?'The retained direction has moved off the bisector. ':'')+(L!==1?'The inactive scalar responds only partially or relaxes fully.':''));
}
for(const k of ['share','weight','lock'])el(k).oninput=draw;
for(const [k,control,num] of [['isotropic','share',0],['guide','share',ref],['bisect','weight',50],['follow','weight',100],['free','lock',0],['tied','lock',1]]){
 el(k).onclick=()=>{el(control).value=num;draw()};
}
el('same').onclick=()=>{const h=+el('share').value;el('lock').value=(h/(1+h)).toFixed(5);draw()};
el('reset').onclick=()=>{el('share').value=ref;el('weight').value=50;el('lock').value=1;draw()};
draw();
})();
</script>
</section>
