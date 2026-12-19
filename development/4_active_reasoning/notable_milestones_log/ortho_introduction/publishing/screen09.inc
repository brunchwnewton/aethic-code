<div id="lab-screen" class="trial811">
<h3>One beam, two detectors</h3>
<p>Keep direction and mean energy flux fixed. Change the polarization in the transverse screen and compare a linear analyzer with the plane-wave gravitational source.</p>
<div class="controls">
<div><label for="screen-h">Helicity mean / ℏ <output id="screen-hv" for="screen-h"></output></label><input type="range" id="screen-h" min="-100" max="100" value="0" step="1"></div>
<div><label for="screen-b">Ellipse axis <output id="screen-bv" for="screen-b"></output></label><input type="range" id="screen-b" min="0" max="180" value="30" step="1"></div>
<div><label for="screen-a">Analyzer <output id="screen-av" for="screen-a"></output></label><input type="range" id="screen-a" min="0" max="180" value="0" step="1"></div></div>
<svg viewBox="0 0 500 252" role="img" aria-label="Transverse polarization ellipse, linear analyzer, transmitted intensity and incident null stress.">
<circle cx="121" cy="118" r="96" fill="#f0f5f2" stroke="#acbeb7"/>
<path d="M25 118H217 M121 22V214" stroke="#becfc4"/>
<g id="screen-rotate">
<ellipse id="screen-pol" cx="121" cy="118" rx="70" ry="20" fill="#c1ded4" stroke="#06584e" stroke-width="3"/>
<path id="screen-line" stroke="#06584e" stroke-width="4" stroke-linecap="round"/>
<circle id="screen-point" r="4.5" cx="121" cy="118" fill="#06584e"/>
</g>
<path id="screen-axis" d="M16 118H226" stroke="#ac5229" stroke-dasharray="7 5" stroke-width="3"/>
<text x="121" y="240" text-anchor="middle" id="screen-kind">Linear</text>
<text x="263" y="54">Analyzer transmission</text><text x="263" y="151">Incident stress</text>
<g fill="#e9efe9"><rect x="263" y="67" width="206" height="15" rx="3"/><rect x="263" y="164" width="206" height="15" rx="3"/></g>
<rect id="screen-bar" x="263" y="67" width="100" height="15" rx="3" fill="#ac5229"/>
<rect x="263" y="164" width="206" height="15" rx="3" fill="#116157"/>
<text id="screen-prob" x="263" y="105">0.7500</text><text x="263" y="202">1.0000</text></svg>
<p class="tip" id="screen-reading" aria-live="polite"></p>
<button type="button" id="screen-par">Parallel</button>
<button type="button" id="screen-cross">Crossed</button>
<button type="button" id="screen-right">Helicity +1</button>
<button type="button" id="screen-left">Helicity −1</button>
<p class="tip">The dashed line marks the analyzer. The green dot is the field a quarter period after its positive major-axis maximum, using exp(−iωt). At circular polarization the axis is arbitrary. The stress bar refers to the incident beam, before the analyzer.</p>
<script>
(function(){
 const g=k=>document.getElementById('screen-'+k),r=Math.PI/180;
 function draw(){
 const h=+g('h').value/100,b=+g('b').value,a=+g('a').value;
 const M=48*(Math.sqrt(1+h)+Math.sqrt(1-h)),m=48*(Math.sqrt(1+h)-Math.sqrt(1-h));
 const p=(1+Math.sqrt(Math.max(0,1-h*h))*Math.cos(2*(b-a)*r))/2;
 g('hv').textContent=h.toFixed(2);g('bv').textContent=b+'°';g('av').textContent=a+'°';
 g('rotate').setAttribute('transform','rotate('+(-b)+' 121 118)');g('axis').setAttribute('transform','rotate('+(-a)+' 121 118)');
 g('pol').setAttribute('rx',M);g('pol').setAttribute('ry',Math.abs(m));
 g('line').setAttribute('d',h===0?'M25 118H217':'M121 118');
 g('point').setAttribute('cy',118-m);g('bar').setAttribute('width',206*p);
 g('prob').textContent=p.toFixed(4);
 g('kind').textContent=h===0?'Linear':(Math.abs(h)===1?'Circular':'Elliptical')+(h>0?' (+)':' (−)');
 g('reading').textContent='Linear transmission '+(100*p).toFixed(1)+'%. Helicity +1 weight '+(50*(1+h)).toFixed(1)+'%. The incident mean stress is unchanged.';
 }
 for(const k of ['h','a','b'])g(k).oninput=draw;
 for(const [k,h,b] of [['par',0,0],['cross',0,90],['right',100,0],['left',-100,0]])g(k).onclick=()=>{g('a').value=0;g('b').value=b;g('h').value=h;draw()};draw()
})();
</script>
</div>
