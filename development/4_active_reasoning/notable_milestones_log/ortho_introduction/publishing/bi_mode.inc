<div class="profile bi" id="bi-mode">
<p class="bi-kicker">02 &nbsp; / &nbsp; Neutral spectrum</p>
<b>Which couplings can carry a long-range signal?</b>
<div class="bi-buttons" role="group" aria-label="Active selector constraints">
<button type="button" id="bi-m1" aria-pressed="true">Ordinary</button>
<button type="button" id="bi-m2" aria-pressed="false">Ortho</button>
<button type="button" id="bi-m3" aria-pressed="false">Both</button>
<button type="button" id="bi-m0" aria-pressed="false">Neither</button>
</div>
<div aria-live="polite">
<div class="bi-trio">
<div><small>Massless modes</small><output id="bi-null">1</output></div>
<div class="mid"><small>Neutrino charge</small><output id="bi-nu">0</output></div>
<div><small>Electron charge</small><output id="bi-e">−1</output></div>
</div>
<p class="bi-response" id="bi-msg">The electron couples to the single photon. The neutrino has zero electric charge.</p>
<p class="bi-caption">Neutral squared masses in units of κ²</p>
<strong class="nums" id="bi-spec">0 · 0.27595 · 112.52173</strong>
</div>
<small>Each active selector has magnitude 20κ. Values use the field guide’s orthogonal example and fixed state labels. A dash means there is no unique photon charge. These selections are independent of the radial sliders above.</small>
<script>
(()=>{
const el=id=>document.getElementById('bi-'+id);
const rows=[
[2,'—','—','Two independent massless directions remain. Neither is singled out as the photon.','0 · 0 · 0.39513'],
[1,'0','−1','The electron couples to the single photon. The neutrino has zero electric charge.','0 · 0.27595 · 112.52173'],
[1,'−1','0','The same spectrum returns with the lepton couplings exchanged.','0 · 0.27595 · 112.52173'],
[0,'—','—','Both independent constraints act in the same vacuum. They lift the last massless direction.','0.21208 · 78.58279 · 146.40535']];
function choose(j){
rows.forEach((r,i)=>el('m'+i).setAttribute('aria-pressed',String(i===j)));
['null','nu','e','msg','spec'].forEach((k,i)=>el(k).textContent=String(rows[j][i]))
}
rows.forEach((r,i)=>el('m'+i).onclick=()=>choose(i));choose(1)
})();
</script>
</div>
