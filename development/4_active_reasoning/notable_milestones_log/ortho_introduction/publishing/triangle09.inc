<div id="lab-triangle" class="trial811">
<h3>Can three paths agree at once?</h3>
<p>Three equal records sit 120° apart on one latitude. Slide their common height from south to north. The dashed line is the bound from aligning each pair in isolation. The solid line uses one consistent setting per path.</p>
<label for="tri-in">Bloch height <output id="tri-h" for="tri-in"></output></label>
<input id="tri-in" type="range" min="-100" max="100" step="1" value="0">
<svg viewBox="0 0 460 236" role="img" aria-label="Joint optimum and pairwise ceiling with gap largest at the equator">
<path d="M60 28H432M60 104H432M60 180H432" fill="none" stroke="#bbc9c2"/>
<path id="tri-gap" fill="#f4e4ce"/>
<path id="tri-upper" stroke="#a44c28" stroke-dasharray="7 4" stroke-width="3" fill="none"/>
<path d="M60 28L246 180L432 28" stroke="#116157" stroke-width="3" fill="none"/>
<path id="tri-needle" stroke="#45396e" stroke-width="3.5" fill="none"/>
<g fill="#45396e"><circle id="tri-top" r="4.5"/><circle id="tri-bottom" r="4.5"/></g>
<g text-anchor="end"><text x="48" y="33">1</text><text x="48" y="109">0.75</text><text x="48" y="185">0.5</text></g>
<g text-anchor="middle"><text x="74" y="216">South</text><text x="246" y="216">Equator</text><text x="422" y="216">North</text></g></svg>
<div class="vals"><div>Pairwise bound<strong id="tri-u"></strong></div><div>Best output<strong id="tri-i"></strong></div><div>Extra loss<strong id="tri-loss"></strong></div></div>
<p class="tip" id="tri-branch" aria-live="polite"></p>
<button type="button" id="tri-eq">Equator</button>
<button type="button" id="tri-mid">Half height</button>
<button type="button" id="tri-flip">Reflect</button>
<script>
(function(){
 const g=k=>document.getElementById('tri-'+k),b=g('in'),U=s=>(1+Math.sqrt(1+3*s*s))/3,y=v=>28+304*(1-v);
 let d='';for(let i=-100;i<=100;i++)d+=(i===-100?'M':'L')+(246+1.86*i)+' '+y(U(i/100));
 g('upper').setAttribute('d',d);g('gap').setAttribute('d',d+'L246 180Z');
 function run(){const s=+b.value/100,u=U(s),a=(1+Math.abs(s))/2,x=246+186*s;
 g('h').textContent=s.toFixed(2);g('u').textContent=u.toFixed(5);g('i').textContent=a.toFixed(5);g('loss').textContent=(u-a).toFixed(5);
 g('needle').setAttribute('d','M'+x+' '+y(u)+'V'+y(a));
 for(const [k,v] of [['top',u],['bottom',a]]){g(k).setAttribute('cx',x);g(k).setAttribute('cy',y(v))}
 g('branch').textContent=s===0?'Both settings tie. The closing phase is π, and simultaneous alignment loses 1/6.':s>0?'The north pole wins. Keep the input phases equal.':'The south pole wins. Remove one phase winding across the three records.';
 }
 b.oninput=run;g('eq').onclick=()=>{b.value=0;run()};g('mid').onclick=()=>{b.value=50;run()};g('flip').onclick=()=>{b.value=-b.value;run()};run()
})();
</script>
</div>
