"""Build the offline collection preview after make_p1.py. Python 3."""
from pathlib import Path
import re
B=Path(__file__).resolve().parents[1]
codes={'Shared-Plane':'plane','Common-Reality':'reality','Ernst-Bridge':'field','Projective-Sources':'masses'}
data={k:(B/(k+'.html')).read_text() for k in codes}
css=data['Shared-Plane'].partition('<style>')[2].partition('</style>')[0]
css+="""
.lead811>p:first-child{font:600 13px system-ui;text-transform:uppercase;letter-spacing:.13em;color:#94542f;margin:0 0 1em}
.lead811 h1+p{font:normal 1.22em/1.45 Georgia,serif;color:#143f40}
.lead811 .guide{padding:.25em 1.35em;border:1px solid #9caf9e;border-radius:10px;background:#f3f6ee}
.lead811 .guide a{font:600 .87em system-ui}
.lead811 .guide p{line-height:1.48}
.lead811 .guide p+p{padding-top:.9em;border-top:1px solid #cedad5}
.level1{margin-top:3em;border-top:2px solid #12615c;padding-top:2.25em}
.level1 h1{font-size:clamp(34px,4vw,49px)}
nav{max-height:90vh;overflow-y:auto}
nav b:not(:first-of-type){margin-top:1.45em}
nav a{padding:.49em 0}footer{margin-top:3em}
@media(max-width:820px){nav{display:none}.lead811 .guide{padding:.25em .88em}.lead811 h1{font-size:40px}.lead811 h1+p{font-size:1.1em}}
"""
def chapter(name,src):
    code=codes[name]
    d=src.split('<article>')[1].split('<footer>')[0]
    d=re.sub(r'<section id="([^"]+)" class="level1">','<section id="'+code+'" class="level1">',d,count=1)
    d=re.sub(r'<section id="([^"]+)" class="level([23])">',lambda m:'<section id="'+code+'-'+m[1]+'" class="level'+m[2]+'">',d)
    def link(m):
        href,body=m[1],m[2]
        if href.startswith('https://'):return m[0]
        f,_,i=href.partition('#')
        k=f.split('.')[0] if f else name
        if k not in codes:
            if href=='Entry-811.md':return '<a href="#top">Overview</a>'
            if href.startswith('checks/'):return '<a href="#evidence">'+body+'</a>'
            return body
        target=codes[k]+('-'+i if i else '') if not i.endswith('-lab') else i
        return '<a href="#'+target+'">'+body+'</a>'
    d=re.sub(r'<a href="([^"]+)">(.*?)</a>',link,d,flags=re.S)
    return d
main=''.join(chapter(k,v) for k,v in data.items())
lead="""<section class="lead811">
<p>Projective Gravity &nbsp; · &nbsp; Research notebook 811</p>
<h1>Several spotlights and one ordinary space</h1>
<p>How can different bodies agree on what counts as real, keep distinct complex displacements and still contribute to one gravitational field?</p>
<div class="guide">
<p><a href="#reality-real-lab">What makes the real slice common?</a><br>Fit the same background to two incompatible records. Flatten their visible tilts, then check what that operation leaves behind.</p>
<p><a href="#masses-mass">Where does M / ℓ go in the radial entry?</a><br>Each pole has its own strength. A single field determines the local response to all of them. Try the <a href="#source-lab">two-body experiment</a> at 45°.</p>
<p><a href="#plane">Read the derivations in order</a><br>Start with a pair of cubic products, build an ordinary reading, then ask which gravitational equations survive the selection.</p>
</div>
<p><strong>Scope.</strong> This is an exploratory model. The algebraic results specify their hypotheses. The curved many-body trial needs an added medium, and the clock in its trial action fails a kinetic sign test. The step from a collective choice of frame to a law predicting the masses remains open.</p>
</section>""".replace('#reality-real-lab','#real-lab')
nav="""<nav aria-label="Chapter and experiment links"><b>Derivations</b><a href="#plane"><small>01</small>Collective plane</a><a href="#reality"><small>02</small>Common real slice</a><a href="#field"><small>03</small>Stationary field</a><a href="#masses"><small>04</small>Several masses</a><b>Experiments</b><a href="#pair-lab">Third family</a><a href="#real-lab">Flattening</a><a href="#source-lab">Two sources</a><b>Key steps</b><a href="#reality-fit">Fit the conjugation</a><a href="#field-trace">Trace the plane</a><a href="#masses-flux">Measure a mass</a><a href="#masses-action">Check stability</a><a href="#evidence">Verification</a></nav>"""
end="""<footer id="evidence"><h2>Verification and scope</h2>
<p>The accompanying ZIP contains the complete P1 walkthrough, source chapters, earlier cross-references, calculation scripts and research log. The companion chapters cited in plain text here are linked in that edition.</p>
<p>The new scripts verify the exact orbit and transversality calculations, test the real-form fit and compute the static four-dimensional Einstein and Maxwell expressions at arbitrary values of the field and its first two derivatives. The embedded v46.2 calculation r498 reproduced all 27 recorded checks. The later r499–r501 numerical scripts were absent. The two-product construction here uses a distinct cost.</p>
<a href="#top">Return to the start</a></footer>"""
out='<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Several spotlights and one ordinary space</title><style>'+css+'</style></head><body id="top"><header><div class="band"><span>Projective Gravity &nbsp; / &nbsp; P1</span><a href="#real-lab">Real slice</a><a href="#field">Stationary field</a><a href="#masses">Mass in z</a></div></header><main>'+nav+'<article>'+lead+main+end+'</article></main></body></html>'
ids=re.findall(r' id="([^"]+)"',out)
assert len(ids)==len(set(ids))
for a in re.findall(r'href="([^"]+)"',out):
    assert a.startswith('https://') or (a.startswith('#') and a[1:] in ids),a
(B/'Several-Spotlights.html').write_text(out)
print(len(ids),'anchors,',out.count('<math '),'expressions')

