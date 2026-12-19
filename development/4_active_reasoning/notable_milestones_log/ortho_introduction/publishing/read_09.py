"""Combine the five v0.9 chapters as a single offline reading edition."""
from pathlib import Path
import re
root=Path(__file__).resolve().parent.parent
chapters=['Common-Geometry','Aethic-Spin','Spin-at-a-Node','Spin-Selection','Collective-Interference']
names=['One geometry','Aethic records','Spin and light','Spin modes','Joint interference']
pages=[(root/(f+'.html')).read_text() for f in chapters]
ids=[p.split('<article><section id="')[1].split('"')[0] for p in pages]
start=pages[0].split('<header>')[0].replace('What spin means at a node','Spin at a node').replace('One leaf, two notions of location · Projective Gravity P1','Spin, records and a common geometry · v0.9')
start=start.replace('</style>',"""
blockquote{margin:1rem 0 1.6rem;padding:.85em 1.12em;border-left:4px solid #bd6535;background:#f7eddf;color:#253e3c;font-size:1.15em;line-height:1.5}blockquote p{margin:0}
main{padding-top:2.2em}
nav a{line-height:1.35;padding:.6em 0;align-items:baseline}
nav b{margin:1.5em 0 .5em}
nav b:first-child{margin:0 0 .5em}
.level1+.level1{border-top:4px double #80a29b;margin-top:3.5em;padding-top:2.5em}
.level1{scroll-margin-top:1.5em}
h1+ p em {letter-spacing:.06em;text-transform:uppercase;font-size:12px}
.trial811 button{margin:3px;min-height:36px}
.trial811 input{min-height:22px}
article math[display="inline"]{max-width:100%;overflow-x:auto}
@media(max-width:850px){nav .labnav{display:none}header .band a{font-size:13px}}
@media print{.trial811 button,.trial811 input{display:none} .level1+.level1{break-before:page} .trial811{break-inside:avoid}}
</style>""")
out=start+'''<header><div class="band"><span>Projective Gravity &nbsp; / &nbsp; v0.9</span>
<a href="#node">What is spin?</a><a href="#gravity">What gravity sees</a><a href="#light">Photon polarization</a><a href="#the-two-tag-experiment-supplies-an-actual-setting-for-the-metric">Two tags</a></div></header>
<main><nav aria-label="Chapters"><b>Chapters</b>'''
for i,(a,n) in enumerate(zip(ids,names,strict=True),21):
 out+=f'<a href="#{a}"><small>{i}</small>{n}</a>'
out+='''<b>Experiments</b><a href="#lab-fiber">Shrinking circle</a><a href="#lab-screen">Beam and analyzer</a><a href="#lab-triangle">Three paths</a>
<b>Derivations</b><a class="labnav" href="#anchors">Reconstruct a sphere</a><a class="labnav" href="#moving">Moving modes</a><a class="labnav" href="#fit">Triangle areas</a></nav><article>'''
for i,p in enumerate(pages,21):
 t=p.split('<article>')[1].split('<footer>')[0]
 t=re.sub(r'<h1>(.*?)</h1>',lambda m:f'<h1>{m[1]}</h1>',t)
 t=re.sub(r'(<h1>.*?</h1>\s*<p><em>).*?(</em>)',lambda m:m[1]+'Chapter '+str(i)+' &nbsp; / &nbsp; 19 December 2026'+m[2],t)
 for f,anchor in zip(chapters,ids,strict=True):
  t=t.replace('href="'+f+'.html#','href="#').replace('href="'+f+'.html"','href="#'+anchor+'"')
 t=re.sub(r'<a href="(?!#|https://)[^"]+">(.*?)</a>',r'\1',t)
 out+=t
out+='<footer><a href="#top">Back to top</a> · Companion to the cumulative foundation. The archive includes source chapters, formulas and verification programs.</footer></article></main></body></html>'
anchors=re.findall(r' id="([^"]*)"',out)
assert len(set(anchors))==len(anchors)
for target in re.findall(r'href="([^"]+)"',out):assert target.startswith("https://") or target[1:] in anchors,target
assert out.count('<script>')==3
(root/'Common-Geometry-09.html').write_text(out)
print('Combined reading edition with',len(anchors),'unique anchors.')

