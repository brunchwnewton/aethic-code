from math import *
def profile(deg):
    a=radians(deg)
    x=sin(a)
    old=-sin(2*a)
    even=-2*x*cos(2*a)
    t=(x-.30)/.35
    if t<=0: step=0
    elif t>=1: step=1
    else: step=exp(-1/t)/(exp(-1/t)+exp(-1/(1-t)))
    return (old,even,-abs(old)*(1-step)+even*step)
def chart():
    xx=lambda a:54+3.5*a
    yy=lambda b:218-90*b
    svg='<svg viewBox="0 0 720 361" role="img" aria-label="Mass profile divided by m, plotted from north to south. The original changes sign while both new profiles agree at reflected angles." xmlns="http://www.w3.org/2000/svg">'
    for v in [2,1,0,-1]:
        y=yy(v)
        svg+=f'<path d="M54 {y}h630" stroke="#bdcbc8" stroke-width="{1 if v else 2}"/><text x="38" y="{y+5}" text-anchor="end">{v}</text>'
    for a in [0,45,90,135,180]:
        svg+=f'<text x="{xx(a)}" y="345" text-anchor="middle">{a}°</text>'
    svg+='<path d="M369 37V323" stroke="#89a6a3" stroke-dasharray="2 4"/><text x="54" y="20">w / m</text>'
    for i,color,width,dash in [(0,'#a94e22',3,'8 6'),(1,'#137a73',6,''),(2,'#21244a',2.7,'4 4')]:
        path='M'+' '.join(f'{xx(a/4):g},{yy(profile(a/4)[i]):.2f}' for a in range(721))
        svg+=f'<path d="{path}" stroke="{color}" stroke-width="{width}" stroke-dasharray="{dash or "none"}" fill="none"/>'
    svg+='<path id="pair-mark" d="M211.5 38V320 M526.5 38V320" stroke="#54626e" stroke-width="1.5" stroke-dasharray="3 3"/></svg>'
    head='''<figure class="profile"><figcaption><b>One pair, two mass readings</b><br>Move the angle to compare partners. The vertical scale shows the mass term in Δ divided by m. The smooth example uses x₀ = 0.30 and x₁ = 0.65.</figcaption>'''
    body='''<label for="ang">North angle <output id="val">45°</output></label>
    <input type="range" min="0" max="90" value="45" step="1" id="ang" aria-label="Northern radial angle in degrees">
    <table><thead><tr><th>Profile</th><th id="north">45°</th><th id="south">135°</th></tr></thead>
    <tbody><tr><td><span class="sw a"></span>Earlier</td><td id="n0">−1.000</td><td id="s0">1.000</td></tr>
    <tr><td><span class="sw b"></span>Analytic</td><td id="n1">0.000</td><td id="s1">0.000</td></tr>
    <tr><td><span class="sw c"></span>Two caps</td><td id="n2">0.000</td><td id="s2">0.000</td></tr></tbody></table>
    <small>Both new curves agree around the equator. Near 15° the two-cap profile tracks the earlier northern solution exactly and repeats it at 165°.</small>
    <script>
    const control=document.getElementById("ang");
    function profiles(a){
      const r=a*Math.PI/180,x=Math.sin(r),t=(x-0.30)/0.35;
      const h=t<=0?0:t>=1?1:Math.exp(-1/t)/(Math.exp(-1/t)+Math.exp(-1/(1-t)));
      const earlier=-Math.sin(2*r),even=-2*x*Math.cos(2*r);
      return [earlier,even,-Math.abs(earlier)*(1-h)+even*h];
    }
    function showPair(){
      const a=+control.value, b=180-a;
      const set=(id,x)=>document.getElementById(id).textContent=x;
      set('north',a+'°');set('south',b+'°');set('val',a+'°');
      document.getElementById("pair-mark").setAttribute("d","M"+(54+3.5*a)+" 38V320 M"+(54+3.5*b)+" 38V320");
      for(const [k,p] of [['n',a],['s',b]]) profiles(p).forEach((x,i)=>set(k+i,(Math.abs(x)<0.0005?0:x).toFixed(3).replace('-','−')));
    }
    control.addEventListener("input",showPair);showPair();
    </script></figure>'''
    return head+svg+body
