<div class="profile bi" id="bi-pair">
<style>
.bi{border-radius:.6em;background:#fffefb;box-shadow:0 5px 14px #19353109}
.bi .bi-kicker{font:600 11px/1.5 system-ui;letter-spacing:.13em;text-transform:uppercase;color:#90502e;margin:0 0 .3rem}
.bi b{display:block;line-height:1.18;margin-bottom:1rem}
.bi button{border:1px solid #a3bab2;background:#fffefb;color:#104d49;font:600 .9em system-ui;border-radius:5px;padding:.58em .9em;cursor:pointer}
.bi button:hover{background:#edf3ef}
.bi button[aria-pressed="true"]{background:#104d49;color:white;border-color:#104d49}
.bi .bi-buttons{display:flex;gap:.5em;flex-wrap:wrap;margin:1em 0}
.bi output,.bi .nums{font-variant-numeric:tabular-nums}
.bi .bi-trio{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:.5em}
.bi .bi-trio>div{padding:.75em;background:#eef4f0;border-radius:.25em;min-width:0}
.bi .bi-trio>div.mid{background:#f7efe6;color:#834122}
.bi .bi-trio small{margin:0;font-weight:600}
.bi .bi-trio output{display:block;font:normal clamp(20px,3vw,31px)/1.5 Georgia,serif;font-variant-numeric:tabular-nums}
.bi .bi-fill{background:#174e4e25;height:.42em;border-radius:4px;overflow:hidden}
.bi .bi-fill i{display:block;height:100%;background:#1e7873}
.bi .mid .bi-fill i{background:#aa5428}
.bi .bi-v{float:right;color:#94431c;font-weight:600}
.bi .bi-caption{margin:1em 0 .25em}.bi .bi-response{border-left:3px solid #9dbdb4;padding-left:1em}
@media(max-width:520px){.bi .bi-trio{grid-template-columns:1fr}.bi .bi-trio small{display:inline}.bi .bi-trio output{float:right;line-height:1.15}.bi .bi-fill{margin-top:.55em;clear:both}.bi .bi-trio>div{padding:.65em .75em}}
@media print{.bi .bi-buttons{display:none}}
</style>
<p class="bi-kicker">01 &nbsp; / &nbsp; Geometry</p>
<b>Swap the two radial scales</b>
<label for="bi-x">First angle σ <output id="bi-s" class="bi-v">45°</output></label>
<input type="range" min="0" max="90" step="1" value="45" id="bi-x">
<label for="bi-p">Second angle α <output id="bi-t" class="bi-v">30°</output></label>
<input type="range" min="0" max="90" step="1" value="30" id="bi-p">
<div class="bi-trio" aria-live="polite">
<div><small>First amplitude · q₁</small><output id="bi-q1">0.5000</output><div class="bi-fill"><i id="bi-fill1" style="width:50%"></i></div></div>
<div class="mid"><small>Common scalar · Ψ</small><output id="bi-psi">0.3536</output><div class="bi-fill"><i id="bi-fill2" style="width:35.36%"></i></div></div>
<div><small>Second amplitude · q₂</small><output id="bi-q2">0.7071</output><div class="bi-fill"><i id="bi-fill3" style="width:70.71%"></i></div></div>
</div>
<div class="bi-buttons"><button type="button" id="bi-swap">Swap angles ⇄</button><button type="button" id="bi-both45">Both at 45°</button><button type="button" id="bi-reset">Reset</button></div>
<small>Changing σ alone leaves the first flux amplitude fixed. Exchanging the radial arguments swaps the amplitudes and preserves their product. This panel shows the radial dependence only. The full exchange also carries the polar coordinates, clocks and selection.</small>
<script>
(()=>{
const el=id=>document.getElementById('bi-'+id), x=el('x'), p=el('p');
function show(){
const r=Math.sin(Number(x.value)*Math.PI/180), b=Math.sin(Number(p.value)*Math.PI/180);
el('s').textContent=x.value+'°';el('t').textContent=p.value+'°';
[b,b*r,r].forEach((z,i)=>{el(['q1','psi','q2'][i]).textContent=z.toFixed(4);el('fill'+(i+1)).style.width=100*z+'%'})
}
function setPair(a,b){x.value=String(a);p.value=String(b);show()}
x.oninput=p.oninput=show;
el('swap').onclick=()=>setPair(p.value,x.value);
el('both45').onclick=()=>setPair(45,45);
el('reset').onclick=()=>setPair(45,30);show()
})();
</script>
</div>
