"""Offline JS calculation test for the three rendered experiments.
Requires Python with lxml and Node.js. Checks the scripts against independent
identities in a minimal DOM stub. This is not a browser layout test.
"""
from pathlib import Path
from lxml import html
import json, subprocess
B=Path(__file__).resolve().parents[1]
ed=html.fromstring((B/'Several-Spotlights.html').read_text())
combined=ed.xpath('//script/text()')
for stem,script in zip(['Shared-Plane','Common-Reality','Projective-Sources'],combined,strict=True):
    assert html.fromstring((B/(stem+'.html')).read_text()).xpath('//script/text()')==[script]
values={k.get('id'):{'value':k.get('value',''),'attrs':{}} for k in ed.xpath('//*[@id]')}
mock="""const items=%s;
for(let k in items)items[k].setAttribute=function(p,v){this.attrs[p]=v};
const document={getElementById:k=>items[k]}, ok=require('node:assert');
const el=k=>items[k], val=k=>+el(k).textContent;
function eq(a,b,tol=0.0000051){ok(Math.abs(a-b)<tol,[a,b])}
"""%json.dumps(values)
tests="""
console.log(JSON.stringify(Object.fromEntries(Object.entries(items).filter(([k])=>k.match(/^[mpr]8-/)))));
let pair=0,real=0,sources=0;
for(let i=0;i<=80;i++)for(let j=0;j<=100;j++){
    let w=i/20,e=j/1000;
    el('p8-w').value=w;el('p8-e').value=e;el('p8-e').oninput();
    let a=e*w/(1+w);
    eq(val('p8-a'),a);eq(val('p8-b'),2.48659032686*a,0.0000051);eq(val('p8-c'),(a*a+w*(a-e)**2)/2,5.01e-7); pair++;
}
el('p8-reset').onclick();eq(val('p8-a'),.03);
for(let a of [-1,-.3,0,.35,1])for(let b of [-1,-.45,0,.7,1])
for(let p of [.01,.28,.5,.63,.99])for(let s of [0,.2,.8,.99,1]){
    for(let [k,v] of Object.entries({a,b,p,s}))el('r8-'+k).value=v;
    el('r8-s').oninput();
    let t=.5*Math.atanh((p*Math.sinh(2*a)+(1-p)*Math.sinh(2*b))/(p*Math.cosh(2*a)+(1-p)*Math.cosh(2*b)));
    eq(val('r8-t'),t);eq(val('r8-cost'),(Math.sqrt(1+4*p*(1-p)*Math.sinh(a-b)**2)-1)/2);
    eq(val('r8-after'),.5*(p*Math.cosh(2*(1-s)*(a-t))+(1-p)*Math.cosh(2*(1-s)*(b-t))-1));
    eq(val('r8-force'),0);real++;
}
el('r8-reset').onclick();el('r8-flat').onclick();eq(val('r8-after'),0);ok(val('r8-cost')>0);
for(let i=1;i<=20;i++)for(let j=0;j<=20;j++)for(let t=1;t<=90;t++){
    let a=i/200,b=j/200;
    el('m8-a').value=a;el('m8-b').value=b;el('m8-t').value=t;el('m8-t').oninput();
    let u=Math.PI*t/180,v=Math.acos(Math.cos(u)/2), K=x=>Math.cos(2*x)/Math.sin(x);
    let H=1+a*K(u)+b*K(v), s2=Math.sin(u)**2;
    eq(val('m8-v'),a*Math.sin(u)*Math.cos(2*u),5.01e-7);eq(val('m8-u'),s2*(H-1),5.01e-7);
    eq(val('m8-h'),H,5.01e-7);eq(val('m8-s'),s2*(H**2-1)/(2*H**2),5.01e-7);
    ok(el('m8-dot').attrs.cy>=18 && el('m8-dot').attrs.cy<=234);sources++;
}
el('m8-reset').onclick();ok(val('m8-s')<0);eq(val('m8-v'),0);
el('m8-alone').onclick();el('m8-quarter').onclick();eq(val('m8-s'),0);eq(val('m8-h'),1);
console.log('DOM calculation checks passed. Pair '+pair+', real slice '+real+', masses '+sources+', total '+(pair+real+sources)+'.');
"""
def check():
    return subprocess.check_output(['node'],input='\n'.join([mock,*combined,tests]),text=True).strip().splitlines()
if __name__=='__main__':print(check()[-1])

