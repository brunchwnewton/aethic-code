<div class="trial811" id="pair-lab">
<h3>When a third family disagrees</h3>
<p>The first family prefers zero displacement. The third prefers ε. Adjust its influence and watch where the common reading settles. The second family remains exactly satisfied in this example.</p>
<div class="controls">
<label>Third weight <output id="p8-wv" for="p8-w"></output><input id="p8-w" type="range" min="0" max="4" step=".05" value="1"></label>
<label>Displacement ε <output id="p8-ev" for="p8-e"></output><input id="p8-e" type="range" min="0" max=".1" step=".001" value=".06"></label></div>
<svg viewBox="0 0 560 138" role="img" aria-label="Position of the compromise along the displaced normal, from zero to 0.10">
<path d="M45 68H515" stroke="#acbfb8" stroke-width="2"/>
<path d="M45 48V88" stroke="#0a6862" stroke-width="3"/><text x="26" y="112">0</text><text x="495" y="112">.10</text>
<path id="p8-tick" stroke="#af5226" stroke-width="3"/><circle id="p8-dot" cy="68" r="8" fill="#0a6862" stroke="#fff" stroke-width="2"/>
<text id="p8-tag" y="32" text-anchor="middle">Fit</text><text id="p8-target" y="130" text-anchor="middle">Third</text></svg>
<div class="vals" aria-live="polite"><div>First normal shift<strong id="p8-a"></strong></div><div>Full shift norm<strong id="p8-b"></strong></div><div>Surviving cost<strong id="p8-c"></strong></div></div>
<p class="tip">The shift norm uses the local pair calibration. It can exceed the normal shift when the families meet at a small angle.</p>
<button type="button" id="p8-reset">Reset pair</button></div>
<script>
(()=>{const g=s=>document.getElementById('p8-'+s),set=(s,v)=>g(s).textContent=v;
function draw(){const w=+g('w').value,e=+g('e').value,a=e*w/(1+w),X=45+4700*e,Y=45+4700*a;
set('wv',w.toFixed(2));set('ev',e.toFixed(3));set('a',a.toFixed(5));set('b',(2.48659*a).toFixed(5));set('c',(.5*e*a).toFixed(6));
g('tick').setAttribute('d','M'+X+' 48V88');g('dot').setAttribute('cx',Y);g('tag').setAttribute('x',Y);g('target').setAttribute('x',X)}
g('w').oninput=g('e').oninput=draw;g('reset').onclick=()=>{g('w').value=1;g('e').value=.06;draw()};draw()})();
</script>
<!--CUT-->
<div class="trial811" id="real-lab">
<h3>Fit one convention of reality</h3>
<p>Move the two preferred tilts apart. The dashed marks are the records, the green mark is the common fit. Then remove some of the visible offsets without refitting the background.</p>
<div class="controls">
<label>First tilt a <output id="r8-av" for="r8-a"></output><input id="r8-a" type="range" min="-1" max="1" step=".01" value="0.75"></label>
<label>Second tilt b <output id="r8-bv" for="r8-b"></output><input id="r8-b" type="range" min="-1" max="1" step=".01" value="-.45"></label>
<label>First weight p <output id="r8-pv" for="r8-p"></output><input id="r8-p" type="range" min=".01" max=".99" step=".01" value=".60"></label>
<label>Flattening s <output id="r8-sv" for="r8-s"></output><input id="r8-s" type="range" min="0" max="1" step=".01" value=".35"></label>
</div>
<svg viewBox="0 0 560 222" role="img" aria-label="Preferred and rendered tilts, with fitted common background">
<g stroke="#cdd7cd"><path d="M70 50V175M186 50V175M302 50V175M418 50V175M534 50V175"/><path d="M70 85H534M70 148H534"/></g><text x="14" y="91">A</text><text x="14" y="154">B</text>
<text x="70" y="204" text-anchor="middle">−1</text><text x="302" y="204" text-anchor="middle">0</text><text x="534" y="204" text-anchor="middle">1</text>
<path id="r8-fit" stroke="#0a6862" stroke-width="3"/><text id="r8-mark" y="31" text-anchor="middle">Fit</text>
<path id="r8-tick" stroke="#af5226" stroke-width="3" stroke-dasharray="5 3"/>
<path id="r8-left" stroke="#dba17b" stroke-width="5" stroke-linecap="round"/><circle id="r8-i" cy="85" r="7" fill="#aa5129" stroke="white" stroke-width="2"/><circle id="r8-j" cy="148" r="7" fill="#aa5129" stroke="white" stroke-width="2"/></svg>
<div class="vals" aria-live="polite"><div>Common tilt<strong id="r8-t"></strong></div><div>Original cost<strong id="r8-cost"></strong></div><div>Visible cost<strong id="r8-after"></strong></div><div>Signed force sum<strong id="r8-force"></strong></div></div>
<p class="tip" id="r8-note"></p>
<button type="button" id="r8-flat">Flatten both</button> <button type="button" id="r8-reset">Reset fit</button>
</div>
<script>
(()=>{const g=s=>document.getElementById('r8-'+s),set=(s,v)=>g(s).textContent=v,x=t=>302+232*t,at=(n,k,v)=>g(n).setAttribute(k,v);
function draw(){const [a,b,p,s]=['a','b','p','s'].map(k=>{const v=+g(k).value;set(k+'v',v.toFixed(2));return v}),sum=f=>p*f(a)+(1-p)*f(b),t=.25*Math.log(sum(z=>Math.exp(2*z))/sum(z=>Math.exp(-2*z))),cost=k=>sum(z=>Math.sinh(k*(z-t))**2);
at('fit','d','M'+x(t)+' 45V175');at('mark','x',x(t));at('tick','d','M'+x(a)+' 66v38 M'+x(b)+' 129v38');
const i=x(a+s*(t-a)),j=x(b+s*(t-b));at('left','d','M'+x(t)+' 85H'+i+'M'+x(t)+' 148H'+j);at('i','cx',i);at('j','cx',j);
set('t',t.toFixed(5));set('cost',cost(1).toFixed(5));set('after',cost(1-s).toFixed(5));set('force',Math.abs(sum(z=>Math.sinh(2*(z-t)))).toFixed(6));
set('note',a===b?'Both records already agree on reality. The physical positions remain different.':s===1?'The visible offsets vanish. The original disagreement still lives in the stored records.':'The opposing forces cancel at the original fit. The remaining orange lengths show the rendered offsets.')}
for(const s of ['a','b','p','s'])g(s).oninput=draw;g('flat').onclick=()=>{g('s').value=1;draw()};g('reset').onclick=()=>{for(const [k,v] of Object.entries({a:.75,b:-.45,p:.60,s:.35}))g(k).value=v;draw()};draw()})();
</script>
<!--CUT-->
<div class="trial811" id="source-lab">
<h3>Read the mass term between two bodies</h3>
<p>Walk on a great circle through body 1. Body 2 is 60° from the first, in a perpendicular direction. Its distance obeys cos χ₂ = cos χ₁ cos 60°. The chart shows the radial coefficient S₁, measured in the first frame.</p>
<div class="controls"><label>First mass M₁ / ℓ <output id="m8-av" for="m8-a"></output><input id="m8-a" type="range" min=".005" max=".10" step=".005" value=".05"></label>
<label>Second mass M₂ / ℓ <output id="m8-bv" for="m8-b"></output><input id="m8-b" type="range" min="0" max=".10" step=".005" value=".035"></label>
<label>Position χ₁ <output id="m8-tv" for="m8-t"></output><input id="m8-t" type="range" min="1" max="90" step="1" value="45"></label></div>
<svg viewBox="0 0 570 285" role="img" aria-label="Exact coefficient compared with the linear response of both bodies and the first body's linear term">
<path stroke="#d9dfd8" d="M68 20H548 M68 72H548 M68 124H548 M68 176H548 M68 228H548 M68 20V234 M228 20V234 M388 20V234 M548 20V234"/>
<path stroke="#9eafa6" d="M68 72H548"/>
<g text-anchor="end"><text x="58" y="26">.10</text><text x="58" y="78">0</text><text x="58" y="130">−.10</text><text x="58" y="182">−.20</text><text x="58" y="234">−.30</text></g>
<g text-anchor="middle"><text x="68" y="265">0°</text><text x="228" y="265">30°</text><text x="388" y="265">60°</text><text x="544" y="265">90°</text></g>
<g fill="none" stroke-width="3"><path id="m8-line3" stroke="#6e669f" stroke-dasharray="3 4"/><path id="m8-line2" stroke="#af5226" stroke-dasharray="8 5"/><path id="m8-line" stroke="#0a6862"/></g>
<path id="m8-marker" stroke="#375350" stroke-width="1.2"/><circle id="m8-dot" r="5.5" fill="#0a6862" stroke="white" stroke-width="2"/></svg>
<p class="tip"><span class="key"></span>Exact &nbsp; <span class="key two"></span>Both, first order &nbsp; <span class="key three"></span>Body 1, first order</p>
<div class="vals" aria-live="polite"><div>Shared H<strong id="m8-h"></strong></div><div>Exact S₁<strong id="m8-s"></strong></div><div>First order, both<strong id="m8-u"></strong></div><div>First order, body 1<strong id="m8-v"></strong></div></div>
<p class="tip" id="m8-msg"></p><button type="button" id="m8-alone">Remove body 2</button> <button type="button" id="m8-quarter">Go to 45°</button> <button type="button" id="m8-reset">Reset sources</button>
</div>
<script>
(()=>{const g=s=>document.getElementById('m8-'+s),set=(s,v)=>g(s).textContent=v,X=a=>68+480*a/90,Y=t=>72-520*t,at=(n,k,v)=>g(n).setAttribute(k,v);
function draw(){const a=+g('a').value,b=+g('b').value,t=+g('t').value;set('av',a.toFixed(3));set('bv',b.toFixed(3));set('tv',t+'°');
function vals(d){let x=Math.sin(d*Math.PI/180),z=Math.sqrt(.75+x*x*.25),v=a*x*(1-2*x*x),u=v+b*x*x*(1/z-2*z),h=1+u/(x*x);return [x*x*.5*(1-1/(h*h)),u,v,h]}
let lines=['M68 72','M68 72','M68 72'];for(let j=1;j<=360;j++){let vv=vals(j/4);for(let k=0;k<3;k++)lines[k]+='L'+X(j/4).toFixed(2)+' '+Y(vv[k]).toFixed(2)}
;['line','line2','line3'].forEach((id,j)=>at(id,'d',lines[j]));const valsT=vals(t);['s','u','v','h'].forEach((k,j)=>set(k,(Math.abs(valsT[j])<5e-7?0:valsT[j]).toFixed(6)));
at('marker','d','M'+X(t)+' 18V234');at('dot','cx',X(t));at('dot','cy',Y(valsT[0]));set('msg',t===45?(b===0?'At 45° the isolated profile vanishes exactly.':'At 45° the first pole contributes zero locally. The second still changes H and the radial reading.'):Math.abs(valsT[3]-1)>=1?'Here the expansion about unit H does not converge. Use the exact reading.':'The full field changes both the radial coefficient and the physical angular rods.')}
for(const k of ['a','b','t'])g(k).oninput=draw;g('alone').onclick=()=>{g('b').value=0;draw()};g('quarter').onclick=()=>{g('t').value=45;draw()};g('reset').onclick=()=>{g('a').value=.05;g('b').value=.035;g('t').value=45;draw()};draw()})();
</script>
