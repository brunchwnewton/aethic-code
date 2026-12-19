"""Headless formula and DOM tests for the offline controls. Requires lxml and Node.js.
Optional --snapshots writes SVG values in the current directory for inspection.
"""
from pathlib import Path
from lxml import html,etree
import subprocess,json,sys
base=Path(__file__).resolve().parents[1]
doc=html.fromstring((base/'Common-Geometry-09.html').read_text())
els=doc.xpath('//*[@id]')
data={e.get('id'):dict(value=e.get('value'),atts={}) for e in els}
assert len(els)==len(data)
for href in doc.xpath('//a/@href'):
 assert href.startswith('https://') or href[1:] in data,href
assert not doc.xpath('//@src')
for link in doc.xpath('//label/@for|//output/@for'):assert link in data,link
scripts=doc.xpath('//script/text()')
assert len(scripts)==3
js="""const T="""+json.dumps(data)+""";
for(const el of Object.values(T))el.setAttribute=function(k,x){this.atts[k]=String(x)};
const document={getElementById:id=>T[id]},check=require('node:assert');
"""+'\n'.join(scripts)+"""
const set=(id,v)=>{T[id].value=v;T[id].oninput()},ok=(id,v,t=.0000501)=>check(Math.abs(parseFloat(T[id].textContent)-v)<t,[id,v,T[id].textContent]);
const click=k=>T[k].onclick();
const initial=JSON.parse(JSON.stringify(T));
for(let i=-100;i<=100;i++){
 let s=i/100;set('fiber-in',i);set('tri-in',i);
 ok('fiber-length',Math.sqrt((1+s)*(1-s)));ok('fiber-phase',1-s);
 ok('fiber-prob',(1+Math.cos(Math.PI*(1-s)))/2);ok('fiber-vis',Math.abs(s));ok('fiber-disc',Math.sqrt(1-s*s));ok('fiber-random',1-Math.abs(s));
 let A=(1+s)/2,B=1-A,r=Math.hypot(A-B/2,B*Math.sqrt(3)/2),U=(3+6*r)/9,val=Math.max(A,B);
 ok('tri-u',U,5.01e-6);ok('tri-i',val,5.01e-6);ok('tri-loss',U-val,5.01e-6);click('tri-flip');ok('tri-h',-s);
 for(let d=-180;d<=180;d++){
  T['screen-h'].value=i;T['screen-a'].value=Math.max(0,-d);set('screen-b',Math.max(0,d));
  const x=d*Math.PI/180;
  let real=(Math.sqrt(A)+Math.sqrt(B))*Math.cos(x)/Math.sqrt(2),imag=(Math.sqrt(A)-Math.sqrt(B))*Math.sin(x)/Math.sqrt(2);
  ok('screen-prob',real**2+imag**2);
  check(Math.abs(+T['screen-bar'].atts.width/206-(real**2+imag**2))<1.e-10);
 }
}
for(const k of ['screen-a','screen-b','screen-h'])check(typeof T[k].oninput==='function');
for(let [k,v] of [['par',1],['cross',0],['left',.5],['right',.5]]){click('screen-'+k);ok('screen-prob',v)}
for(let [k,v] of [['low',-1],['high',1],['mid',0]]){click('fiber-'+k);ok('fiber-val',v)}
click('tri-eq');ok('tri-loss',1/6);click('tri-mid');ok('tri-i',.75);
console.log(JSON.stringify(initial));
"""
x=json.loads(subprocess.run(['node','-e',js],check=True,capture_output=True,text=True).stdout)
print('201 fiber and 201 triangle values, 72561 helicity/relative-angle cases and 10 buttons passed.')
if '--snapshots' in sys.argv:
 for i,v in enumerate(doc.xpath('//svg')):
  for e in v.xpath('.//*[@id]'):
   node=x[e.get('id')]
   for k,val in node['atts'].items():e.set(k,val)
   if 'textContent' in node:e.text=node['textContent']
  v.set('viewBox',v.attrib.pop('viewbox'))
  v.set('xmlns','http://www.w3.org/2000/svg')
  for t in v.xpath('.//text'):
   t.set('style','font: 16px sans-serif;fill:#365356')
  Path('display%d.svg'%i).write_bytes(etree.tostring(v,encoding='utf-8'))

