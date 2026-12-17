<div id="flavor768" class="f768">
<div class="over">Experiment 2 · Two internal comparisons</div>
<h4>Which part of the spectrum moves?</h4>
<p>Start with the measured mass ratios. Move the shared bias to test the scaling rule in §6. Changing just one seed breaks the shared scaling.</p>
<div class="btn"><button type="button" id="fs-fit">Mass reconstruction</button><button type="button" id="fs-swap">Exchange seeds</button><button type="button" id="fs-same">Identical</button><button type="button" id="fs-orth">Orthogonal</button><button type="button" id="fs-tet">Tetrahedral</button></div>
<div class="sl">
<label>First seed p <output id="fs-pv" for="fs-p"></output><input id="fs-p" type="range" min="0.001" max="0.999" step="any" value="0.803300971787962"></label>
<label>Second seed q <output id="fs-qv" for="fs-q"></output><input id="fs-q" type="range" min="0.001" max="0.999" step="any" value="0.983256403669877"></label>
<label>Shared bias s <output id="fs-sv" for="fs-s"></output><input id="fs-s" type="range" min="-2" max="2" step="0.01" value="0"></label>
</div>
<p id="fs-scaled"></p>
<div class="wrow"><span>Like</span><div class="track"><span id="fs-d" class="bar"></span></div><output id="fs-dv"></output></div>
<div class="wrow"><span>Forward</span><div class="track"><span id="fs-f" class="bar" style="background:#b35c28"></span></div><output id="fs-fv"></output></div>
<div class="wrow"><span>Reverse</span><div class="track"><span id="fs-g" class="bar" style="background:#525689"></span></div><output id="fs-gv"></output></div>
<p class="caption">Bars show the three normalized square-root masses. The labels τ, e and μ refer to this ordering at the reconstruction point. The physical scale cancels in the ratios.</p>
<div class="figures">
<div>Koide ratio<output id="fs-koide"></output></div>
<div>Link overlap squared<output id="fs-r"></output></div>
<div>Loop phase, radians<output id="fs-phi"></output></div>
<div>Forward / reverse mass<output id="fs-ratio"></output></div>
<div>Like / geometric mean<output id="fs-rel"></output></div>
<div>Per-link angle, radians<output id="fs-delta"></output></div>
</div>
<div class="say" id="fs-note" aria-live="polite"></div>
<p class="caption">The shared bias is s = −log ε. The orthogonal preset uses q = 1 − p and the opposite relative spinor phase at s = 0. The tetrahedral preset uses p = q = 1/3. The phase of the loop is reported modulo 2π.</p>
<script>
(()=>{
const el=id=>document.getElementById('fs-'+id);
const write=(id,x)=>el(id).textContent=x;
const show=x=>(x>=1e5||x<1e-4)?x.toExponential(4):Number(x.toPrecision(7)).toString();
function draw(){
 const a=+el('p').value,b=+el('q').value,s=+el('s').value,eps=Math.exp(-s);
 const adj=x=>x/(x+(1-x)*eps*eps),p=adj(a),q=adj(b);
 const d=p*q+(1-p)*(1-q),f=p*(1-q),g=q*(1-p);
 const re=d-(f+g)/2,im=(g-f)*Math.sqrt(3)/2,r=re*re+im*im,angle=Math.atan2(im,re);
 const loop=Math.atan2(Math.sin(3*angle),Math.cos(3*angle));
 write('pv',a.toFixed(6));write('qv',b.toFixed(6));write('sv',s.toFixed(2));
 write('scaled','After rescaling by ε = '+eps.toFixed(4)+', the two weights are '+p.toFixed(6)+' and '+q.toFixed(6)+'.');
 for(const [k,v] of Object.entries({d,f,g})){el(k).style.width=(100*v)+'%';write(k+'v',(100*v).toFixed(4)+'%')}
 write('koide',(d*d+f*f+g*g).toFixed(8));write('r',r.toFixed(8));write('delta',angle.toFixed(7));write('phi',loop.toFixed(7));
 write('ratio',show((f/g)**2));write('rel',show(d*d/(f*g)));
 let msg=Math.abs(p-q)<1e-10?'The two circular modes coincide. The two spinor phases cancel.':Math.abs(p+q-1)<1e-10?'The like-to-geometric-mean ratio is exactly 4. The observed value in this ordering is about 242.':Math.abs(r-.5)<.00001?'The adjacent overlap squared is close to one half. This is the condition for the Koide ratio.':'The two circular modes are split. A common bias can change the like contribution while leaving the forward-to-reverse mass ratio fixed.';
 write('note',msg);
}
function set(a,b,s=0){el('p').value=a;el('q').value=b;el('s').value=s;draw()}
el('fit').onclick=()=>set(.803300971787962,.983256403669877);
el('swap').onclick=()=>set(+el('q').value,+el('p').value,+el('s').value);
el('same').onclick=()=>set(.8,.8);
el('orth').onclick=()=>set(.20,.80);
el('tet').onclick=()=>set(1/3,1/3);
for(const k of ['p','q','s'])el(k).addEventListener('input',draw);
draw();
})();
</script>
</div>
