<div class="trial811" id="return841">
<h3>Same endpoint, different return</h3>
<p>Follow the arrows from the marked point at z = 1. The line returns and its phase stays zero. Reverse the route to test what the other directions remember.</p>
<div class="controls">
<label>Width <output id="wout841" for="w841"></output><input id="w841" type="range" min="0" max="1" step=".01" value=".4"></label>
<label>Height (+ anticlockwise, − clockwise) <output id="bout841" for="b841"></output><input id="b841" type="range" min="-0.5" max="0.5" step=".01" value=".25"></label>
</div>
<svg viewBox="0 0 540 246" style="width:100%;display:block;max-width:590px;margin:auto" role="img" aria-label="Oriented loop in the complex potential plane">
<defs><marker id="arrow841" markerWidth="5" markerHeight="5" refX="4" refY="2.5" orient="auto"><path d="M0 0L5 2.5L0 5Z" fill="#06584e"/></marker></defs>
<path d="M40 123H492M102 12V232" fill="none" stroke="#91a8a4"/>
<g font-family="system-ui" fill="#25433c" font-size="15"><text x="44" y="30">Im z</text><text x="451" y="111">Re z</text><text x="62" y="146">1</text><text x="302" y="145">2</text><text x="335" y="45">Frame return</text><text x="335" y="71" id="formula841"></text><text x="335" y="171">Line phase</text><text x="335" y="195">0 radians</text></g>
<path id="rect841" fill="#98d2ba" fill-opacity=".62" stroke="#06584e" stroke-width="2.4" marker-mid="url(#arrow841)"/>
<circle cx="102" cy="123" r="5" fill="#a74f29"/></svg>
<button type="button" id="reverse841">Reverse route</button>
<button type="button" id="flat841">Collapse loop</button>
<button type="button" id="start841">Reset</button>
<div class="vals" aria-live="polite"><div>Signed area<strong id="area841"></strong></div><div>Shear h<strong id="shear841"></strong></div><div>Original cost<strong id="cost841"></strong></div><div>Balanced excess<strong id="even841"></strong></div></div>
<p>The original record cost senses the sign. The balanced excess compares both directions equally. The two costs use different records.</p>
<script>
(function(){
 const get=id=>document.getElementById(id+'841'), w=get('w'),b=get('b');
 function draw(){
 const a=+w.value,t=+b.value,h=2*a*t,X=102+200*a,Y=123-200*Math.abs(t);
 function show(k,x,n){get(k).textContent=(Math.abs(x)<1e-10?0:x).toFixed(n)}
 show('wout',a,2);show('bout',t,2);show('area',h/2,4);show('shear',h,4);
 show('cost',344+16*h+32*h*h,4);show('even',176*h*h,4);
 get('formula').textContent='I '+(h<0?'−':'+')+' '+Math.abs(h).toFixed(4)+' i E₁₃';
 get('rect').setAttribute('d',t<0?'M102 123 L102 '+Y+' L'+X+' '+Y+' L'+X+' 123 Z':'M102 123 L'+X+' 123 L'+X+' '+Y+' L102 '+Y+' Z');
 get('rect').setAttribute('marker-mid',h?'url(#arrow841)':'none')
 }
 w.oninput=b.oninput=draw;
 get('reverse').onclick=()=>{b.value=-b.value;draw()};
 get('flat').onclick=()=>{b.value=0;draw()};
 get('start').onclick=()=>{w.value=.4;b.value=.25;draw()};draw()
})();
</script></div>
