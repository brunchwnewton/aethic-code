<section class="hoplab" id="hop-lab" aria-labelledby="hopTitle">
<style>
.hoplab{background:#f0f4f0;border:1px solid #c0d4cc;border-radius:14px;margin:1.7em 0;padding:clamp(13px,3vw,24px);font:15px/1.45 system-ui;color:#193c3d}
.hoplab h3{font:600 1.45rem Georgia,serif;margin:0}
.hoplab p{margin:10px 0}
.hoplab .pair{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;margin:14px 0}
.hoplab figure{background:#fffefa;border-radius:8px;margin:0;padding:10px}
.hoplab svg{width:100%;max-height:240px;display:block}
.hoplab figcaption{text-align:center;font-size:13px;font-weight:650}
.hoplab input{width:100%;display:block;accent-color:#0e6862;margin:8px 0 14px}
.hoplab label{font-weight:600;display:block;margin-top:14px}
.hoplab label output{float:right;color:#943e18}
.hoplab button{font:550 14px system-ui;color:#10504d;background:#fffffc;padding:7px 10px;margin:4px 4px 0 0;border:1px solid #9ab8ae;border-radius:6px;cursor:pointer}
.hoplab button[aria-pressed=true]{background:#0b514e;color:white;border-color:#0b514e}
.hoplab .stats{display:flex;gap:12px 24px;flex-wrap:wrap;border-block:1px solid #bad3c9;padding:12px 0;margin:10px 0 14px}
.hoplab .stats output{display:block;font:650 20px system-ui;color:#164f4e;font-variant-numeric:tabular-nums}
.hoplab .stats small{font-size:13px}
.hoplab .note{font-size:13px;color:#3b5e5c}
@media(max-width:510px){.hoplab .pair{gap:4px}.hoplab figure{padding:7px 2px}.hoplab .stats{gap:10px 16px}.hoplab .stats output{font-size:16px}}
@media print{.hoplab button,.hoplab input{display:none}.hoplab{break-inside:avoid}}
</style>
<h3 id="hopTitle">Return to the same background</h3>
<p>Both triangles begin and end at the center. Compare carrying the same association around the loop with switching at the point on the right.</p>
<div>
<button type="button" id="hopSame">Stay on one graph</button>
<button type="button" id="hopSwitch">Switch graphs</button>
</div>
<div class="pair">
<figure><svg viewBox="0 0 232 230" role="img" aria-label="Left and right hyperbolic paths shown in a single Klein disk">
<circle cx="116" cy="115" r="96" fill="#f9fbf9" stroke="#a2bab1"/>
<path d="M20 115h192 M116 19v192" stroke="#d5ded9"/>
<path id="hopPath1" fill="#007062" fill-opacity=".11" stroke="#00685e" stroke-width="3" stroke-linejoin="round"/>
<path id="hopPath2" fill="#ca5c20" fill-opacity=".09" stroke="#b84b15" stroke-width="2.5" stroke-dasharray="5 4" stroke-linejoin="round"/>
<circle cx="116" cy="115" r="4.5" fill="#123a3c"/>
<circle cy="115" id="hopPoint" r="4" fill="#123a3c"/>
<g font-size="13" fill="#345b52"><text x="78" y="110">start</text><text id="hopGraph" x="116" text-anchor="middle" y="226"></text></g>
</svg><figcaption>Paths in the two factors</figcaption></figure>
<figure><svg viewBox="0 0 232 230" role="img" aria-label="Original reference direction, transported comparison and retained direction">
<circle cx="116" cy="115" r="96" fill="#f9fbf9" stroke="#a2bab1"/>
<path d="M20 115h192 M116 19v192" stroke="#d5ded9"/>
<path d="M116 115H201" stroke="#78877f" stroke-width="2.7" stroke-dasharray="4 3"/>
<g id="hopBack" stroke="#b84b15" fill="#b84b15"><path d="M116 115H201" stroke-width="3"/><path d="M201 115l-10 -5v10Z"/></g>
<g id="hopKept" stroke="#00685e" fill="#00685e"><path d="M116 115H179" stroke-width="4"/><circle cx="179" cy="115" r="4"/></g>
<circle cx="116" cy="115" r="4" fill="#123a3c"/>
<g font-size="13" text-anchor="middle"><text x="116" y="226" fill="#3b5e5c">Start along +x</text></g>
</svg><figcaption>Transported and retained</figcaption></figure>
</div>
<p class="note">The left disk overlays the two factors in Klein coordinates. Straight segments represent geodesics. The right disk shows the angle magnitude for an axis transverse to the loop normal. The orange arrow is the return, the green line is what the local records keep.</p>
<label for="hopLeg">Leg length <output id="hopLength"></output></label>
<input type="range" id="hopLeg" min="0" max="300" value="200" step="1">
<div><button id="hop60" type="button">60° trial</button><button id="hop120" type="button">120° trial</button></div>
<label for="hopMemory">Weight on the carried record <output id="hopWeight"></output></label>
<input type="range" id="hopMemory" min="0" max="100" step="1" value="100">
<div><button id="hopLocal" type="button">Local only</button><button id="hopBoth" type="button">Equal weights</button><button id="hopCarry" type="button">Carry fully</button></div>
<div class="stats" aria-live="polite">
<div><small>One frame</small><output id="hopTurn"></output></div>
<div><small>Relative return</small><output id="hopDelta"></output></div>
<div><small>Kept rotation</small><output id="hopEffective"></output></div>
<div><small>Section change</small><output id="hopSection"></output></div>
</div>
<p id="hopNote"></p>
<p class="note">The two angles in the last columns differ because an unoriented axis identifies opposite directions. The weight is a trial parameter in the conditioning rule of §5.</p>
<noscript>This example needs JavaScript. For a 120° relative return, equal local and carried weights select a 60° rotation.</noscript>
<script>
(()=>{
const el=k=>document.getElementById('hop'+k),txt=(k,v)=>{el(k).textContent=v},attr=(k,t,v)=>el(k).setAttribute(t,v);
let switched=true,exact=Math.acosh(2+Math.sqrt(3));
const deg=x=>x*180/Math.PI,show=x=>deg(x).toFixed(2)+'°';
function paint(){
 const l=exact??Number(el('Leg').value)/100,w=Number(el('Memory').value)/100;
 const r=96*Math.tanh(l),omega=2*Math.atan(Math.tanh(l/2)**2),delta=switched?2*omega:0;
 const keep=Math.atan2(w*Math.sin(delta),1-w+w*Math.cos(delta));
 attr('Path1','d','M116 115h'+r+'L116 '+(115-r)+'Z');
 attr('Path2','d','M116 115h'+r+'L116 '+(115+(switched?r:-r))+'Z');
 attr('Point','cx',116+r);
 attr('Back','transform','rotate('+deg(delta)+' 116 115)');
 attr('Kept','transform','rotate('+deg(keep)+' 116 115)');
 attr('Same','aria-pressed',String(!switched));attr('Switch','aria-pressed',String(switched));
 txt('Graph',l===0?'At the origin':switched?'Opposite senses':'Coincident paths');
 txt('Length',l.toFixed(4));txt('Weight',(100*w).toFixed(0)+'%');
 txt('Turn',show(omega));txt('Delta',show(delta));txt('Effective',show(keep));txt('Section',show(Math.min(keep,Math.PI-keep)));
 txt('Note',l===0?'With no excursion, neither frame turns.':!switched?'Both frames rotate together. Their relative comparison returns unchanged.':w===0?'The loop leaves a measurable comparison if it is recorded. The selected local rule is reset.':w===1?'The closing keeps the transported comparison. The effect on the complementary section depends on which axis it acts on.':'Both references constrain the new comparison. Equal weights bisect the relative angle.');
}
el('Same').onclick=()=>{switched=false;paint()};el('Switch').onclick=()=>{switched=true;paint()};
el('Leg').oninput=()=>{exact=null;paint()};el('Memory').oninput=paint;
function trial(c){exact=Math.acosh(c);el('Leg').value=Math.round(exact*100);switched=true;paint()}
el('60').onclick=()=>trial(Math.sqrt(3));el('120').onclick=()=>trial(2+Math.sqrt(3));
for(const [name,val] of [['Local',0],['Both',50],['Carry',100]])el(name).onclick=()=>{el('Memory').value=val;paint()};
el('Leg').value=Math.round(exact*100);paint();
})();
</script>
</section>
