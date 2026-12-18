<style>
.c785{background:#fffefa;border:1px solid #b1c8bc;border-radius:9px;color:#123d3c;padding:clamp(13px,3vw,27px);margin:1.6rem 0;font:16px/1.46 system-ui,sans-serif;break-inside:avoid}
.c785 .ey{font-size:11px;font-weight:750;color:#9e481d;letter-spacing:.14em}
.c785 .head{font:normal 27px/1.17 Georgia,serif;margin:.45rem 0 1rem}
.c785 label{display:block;font-weight:600;font-size:14px}.c785 output{float:right;color:#994415}
.c785 input{width:100%;accent-color:#0c645e;margin:.65em 0}
.c785 .l{display:flex;flex-wrap:wrap;gap:12px 20px;align-items:center}.c785 .l>div{flex:1 1 230px;min-width:0}
.c785 .buttons{display:flex;flex-wrap:wrap;gap:6px;margin:.7rem 0}
.c785 button{color:#0b504a;background:#edf6f0;font:600 14px/1.35 system-ui;border-radius:6px;border:1px solid #b8d1c1;cursor:pointer;padding:8px 13px}
.c785 button:hover,.c785 button:focus-visible{background:#164f4b;color:white}
.c785 svg{display:block;margin:auto;width:100%;height:auto}
.c785 small{display:block;font-size:13px;color:#536a65;margin:.4em 0}
.c785 .numbers{display:grid;grid-template-columns:repeat(auto-fit,minmax(125px,1fr));border-block:1px solid #cedad5;margin:.7em 0;padding:.65em 0;gap:10px;font-variant-numeric:tabular-nums}
.c785 .numbers strong{font:normal 23px/1.24 Georgia,serif}
.c785 .note{padding:12px 14px;background:#ebf4ee;border-left:3px solid #318070;margin-top:12px}
.c785 .am{display:flex;justify-content:space-between;font-size:15px;font-variant-numeric:tabular-nums}
.c785 .track{border-radius:6px;height:9px;background:#e4efeb;margin:.36rem 0 1rem}
.c785 .track i{height:100%;display:block;border-radius:6px;background:#126960}
.c785 .track .lit{background:#b35625}
@media print{.c785 button,.c785 input{display:none}}
</style>
<section class="c785" id="pair-lab" aria-label="Metric reference experiment">
<div class="ey">01 &nbsp; / &nbsp; ONE TANGENT, TWO METRICS</div>
<div class="head">Compare the same clock direction</div>
<div class="l"><div><label for="cu-s">Radial angle σ <output for="cu-s" id="cu-sv">30°</output></label><input id="cu-s" type="range" min="10" max="170" step="1" value="30"></div>
<div><label for="cu-l">Weight λ <output for="cu-l" id="cu-lv">1.00</output></label><input id="cu-l" type="range" min="-.5" max="1.5" step=".01" value="1"></div></div>
<div class="buttons"><button id="cu-home">Example</button><button id="cu-turn">45°</button><button id="cu-belt">Equator</button><button id="cu-mid">Midpoint</button><button id="cu-flip">Exchange signs</button></div>
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 540 163" role="img" aria-label="Radial coefficients for the two reference metrics and the selected combination" font-family="DejaVu Sans,sans-serif" fill="#163f3c" font-size="15">
<rect x="94" y="8" width="416" height="119" rx="4" fill="#f1f6f1"/>
<path d="M94 127H510 M302 10V127" stroke="#b3c8ba" stroke-dasharray="4 3"/>
<path d="M250 9V128" stroke="#6b8885"/>
<text x="10" y="35">D(G+)</text><text x="10" y="74">D(G−)</text><text x="10" y="113">D(Gλ)</text>
<g stroke-width="9" stroke-linecap="round"><path id="cu-p" d="M302 30H276" stroke="#12655c"/><path id="cu-n" d="M302 69H328" stroke="#ba652f"/><path id="cu-w" d="M302 108H276" stroke="#234f74"/></g>
<g text-anchor="middle"><text x="94" y="149">−1.5</text><text x="250" y="149">0</text><text x="302" y="149">½</text><text x="510" y="149">2.5</text></g></svg>
<small>Segments start at the shared coefficient D = ½. The solid vertical line marks zero. All other source values are fixed as in the clock example.</small>
<div class="numbers"><div><small>G+ clock norm</small><strong id="cu-vp">−1.000</strong></div><div><small>G− clock norm</small><strong id="cu-vn">−3.000</strong></div><div><small>Gλ clock norm</small><strong id="cu-vw">−1.000</strong></div></div>
<div class="note" id="cu-msg" aria-live="polite">The selected tangent is timelike. Its clock rate is 1.000.</div>
<div id="cu-keep" class="note">A single input channel suffices.</div>
<small>The norm shown is the signed squared interval on ∂τ. If it becomes positive, that stationary coordinate direction cannot serve as a clock.</small>
<script>
(()=>{
 const el=id=>document.getElementById('cu-'+id);
 function update(){
  const s=+el('s').value,l=+el('l').value,r=Math.PI*s/180,ss=Math.sin(r)**2,c=Math.sin(r)*Math.cos(2*r);
  el('sv').textContent=s+'°'; el('lv').textContent=l.toFixed(2);
  const norm=z=>-(.5-z*c)/ss;
  for(const [id,y,z] of [['p',30,1],['n',69,-1],['w',108,2*l-1]]){
    const val=norm(z);
    el(id).setAttribute('d','M302 '+y+'H'+(302-104*z*c).toFixed(4));
    el('v'+id).textContent=(Math.abs(val)<1e-10?0:val).toFixed(3)
  }
  const t=norm(2*l-1),v=2*l-1;
  el('keep').textContent=Math.abs(v)>=1?'In the sign comparison below, incoming shares of '+(50*(1+1/v)).toFixed(2)+'% and '+(50*(1-1/v)).toFixed(2)+'% give a zero-probe success rate of '+(100/(v*v)).toFixed(2)+'%.':'These weights are a convex average. The reciprocal sign model described below applies outside this interval and at its ends.';
  el('msg').textContent=(Math.abs(c)<1e-10?'The complete metric values agree here. ':'')+(Math.abs(t)<1e-10?'The selected direction is null.':t<0?'The selected direction is timelike. Its clock rate is '+Math.sqrt(-t).toFixed(3)+'.':'The selected direction is spacelike. No stationary clock follows it.')
 }
 el('s').oninput=el('l').oninput=update;
 el('home').onclick=()=>{el('s').value=30;el('l').value=1;update()};
 el('turn').onclick=()=>{el('s').value=45;update()};
 el('belt').onclick=()=>{el('s').value=90;update()};
 el('mid').onclick=()=>{el('l').value=.5;update()};
 el('flip').onclick=()=>{el('l').value=(1-el('l').value).toFixed(2);update()};update()
})();
</script>
</section>
<!--CUT785-->
<section class="c785" id="triangle-lab" aria-label="Mass direction experiment">
<div class="ey">02 &nbsp; / &nbsp; A CIRCLE AND A TRIANGLE</div>
<div class="head">Rotate the direction at fixed metric length</div>
<div class="buttons"><button id="tr-equal">Equal light pair</button><button id="tr-template">2/9 radians</button><button id="tr-more">20 comparisons</button><button id="tr-zero">Zero electron</button></div>
<label for="tr-a">Angle δ <output id="tr-ang" for="tr-a">12.73240°</output></label>
<input type="range" min="0" max="15" step="any" value="12.732395447351628" id="tr-a">
<div class="l">
<div><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 294 246" role="img" aria-label="The three projections of a unit direction in an equilateral frame" font-family="DejaVu Sans,sans-serif" fill="#124744" font-size="16" style="max-width:330px">
<circle cx="144" cy="123" r="98" fill="#f2f7f1" stroke="#78968c"/>
<path d="M242 123L95 38.13V207.87Z" fill="#dcece3" stroke="#6f968a"/>
<path d="M46 123H242 M95 38.13L193 207.87 M95 207.87L193 38.13" stroke="#88a498" stroke-dasharray="4 3" fill="none"/>
<path d="M144 123L238.66 97.64A98 98 0 0 1 242 123Z" fill="#eecfae" stroke="#c78955"/>
<g font-weight="bold" text-anchor="middle"><text x="264" y="128">τ</text><text x="84" y="25">μ</text><text x="84" y="233" fill="#a44b20">e</text></g>
<path id="tr-axis" d="M144 123L239.590 101.401" stroke="#9c461d" stroke-width="3"/>
<circle cx="144" cy="123" r="3.5" fill="#133d3c"/><circle id="tr-dot" cx="239.590" cy="101.401" r="5.5" fill="#9c461d"/>
</svg></div>
<div>
<small>Leading amplitudes x, before squaring</small>
<div class="am"><span>τ</span><strong id="tr-x0">2.379438</strong></div><div class="track"><i id="tr-b0" style="width:98.55%"></i></div>
<div class="am"><span>e</span><strong id="tr-x1">0.040350</strong></div><div class="track"><i id="tr-b1" class="lit" style="width:1.67%"></i></div>
<div class="am"><span>μ</span><strong id="tr-x2">0.580212</strong></div><div class="track"><i id="tr-b2" style="width:24.03%"></i></div>
<small>Each amplitude equals one plus √2 times the projection onto its labelled direction.</small>
</div></div>
<div class="numbers"><div><small>Metric Q</small><strong>1.500000</strong></div><div><small>Cubic D₃</small><strong id="tr-c">0.555706</strong></div><div><small>Koide ratio</small><strong>2/3</strong></div></div>
<div id="tr-msg" class="note" aria-live="polite">The lightest share is about 271 parts per million of the leading mass sum.</div>
<small>The copper sector is the interval of positive amplitudes including its boundary. The angle compares internal directions. It is independent of the radial coordinate in the first experiment.</small>
<script>
(()=>{
 const e=id=>document.getElementById('tr-'+id),pi=Math.PI;
 function draw(){
   const ang=+e('a').value,t=ang*pi/180,x=[0,1,2].map(j=>Math.max(0,1+Math.SQRT2*Math.cos(t+2*pi*j/3)));
   e('ang').textContent=ang.toFixed(5)+'°';
   x.forEach((v,i)=>{e('x'+i).textContent=v.toFixed(6);e('b'+i).style.width=100*v/(1+Math.SQRT2)+'%'});
   e('c').textContent=(Math.cos(3*t)/Math.SQRT2).toFixed(6);
   const X=144+98*Math.cos(t),Y=123-98*Math.sin(t);
   e('axis').setAttribute('d','M144 123L'+X+' '+Y);e('dot').setAttribute('cx',X);e('dot').setAttribute('cy',Y);
   e('msg').textContent='δ = '+t.toFixed(8)+' rad. The lightest share is '+(x[1]**2*1e6/6).toFixed(4)+' parts per million. The leading electron / muon mass ratio is '+(x[1]**2/x[2]**2).toFixed(8)+'.';
 }
 e('a').oninput=draw;
 for(const [key,t] of [['equal',0],['template',2/9],['more',40/9-4*pi/3],['zero',pi/12]])e(key).onclick=()=>{e('a').value=t*180/pi;draw()};
 draw()
})();
</script>
</section>


<!--CUT787-->
<section class="c785" id="spire-lab" aria-label="Information along one spire">
<div class="ey">03 &nbsp; / &nbsp; ENTRY 787</div>
<div class="head">How far can a direction be carried?</div>
<div class="buttons"><button id="bl-b">Blizzard</button><button id="bl-m">Partial agreement</button><button id="bl-f">Reliable spire</button></div>
<div class="l"><div><label for="bl-depth">Links <output id="bl-lab" for="bl-depth">4</output></label><input type="range" min="1" max="12" step="1" value="4" id="bl-depth"></div>
<div><label for="bl-r">Retention r <output id="bl-val" for="bl-r">0.076923</output></label><input type="range" min="0" max="1" step="any" value="0.07692307692307693" id="bl-r"></div></div>
<small>Twelve possible orientations. The blizzard preset uses the derived 1/13. The other settings change the copying law directly.</small>
<div class="numbers"><div><small>Correct guess</small><strong id="bl-p">8.3365%</strong></div><div><small>Information, nats</small><strong id="bl-i">6.74e-9</strong></div><div><small>Local phase, radians</small><strong>2/9</strong></div></div>
<div class="am"><span>Shared ordinary record</span><strong>100%</strong></div><div class="track"><i style="width:100%"></i></div>
<div class="am"><span>Orientation remembered</span><strong id="bl-cor">0.0035%</strong></div><div class="track"><i id="bl-bar" class="lit" style="width:.0035%"></i></div>
<div class="am"><span>Local relative lock</span><strong>100%</strong></div><div class="track"><i style="width:100%"></i></div>
<div id="bl-status" class="note" aria-live="polite">The orientation is almost unrecognizable from the endpoint. The local mass spectrum stays fixed.</div>
<small>Only the central bar depends on the path. The other two represent the selected condition and the assumed local lock. Guessing without information succeeds 8.3333% of the time.</small>
<script>
(()=>{
 const b=id=>document.getElementById('bl-'+id);
 function draw(){
  const L=+b('depth').value,r=+b('r').value,c=r**L,p=(1+11*c)/12;
  const v=c===1?Math.log(12):c<1e-6?5.5*c*c-110/6*c**3:p*Math.log1p(11*c)+(1-p)*Math.log1p(-c);
  b('lab').textContent=L;b('val').textContent=r.toFixed(6);
  b('p').textContent=(100*p).toFixed(4)+'%';b('i').textContent=v===0?'0':v<.0001?v.toExponential(3):v.toFixed(6);
  b('cor').textContent=(100*c).toFixed(4)+'%';b('bar').style.width=100*c+'%';
  b('status').textContent=(c===1?'All incoming labels are recoverable.':c<.01?'The orientation is almost unrecognizable from the endpoint.':'Some memory of the starting label remains.')+' The local mass spectrum stays fixed.'
 }
 b('depth').oninput=b('r').oninput=draw;
 for(const [key,x] of [['b',1/13],['m',.8],['f',1]]) b(key).onclick=()=>{b('r').value=x;draw()};
 draw()
})();
</script>
</section>

