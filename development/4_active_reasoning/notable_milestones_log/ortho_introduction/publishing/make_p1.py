from pathlib import Path
import subprocess,re
from p1_chart import chart
from metric_copy import copy_panel
base=Path(__file__).resolve().parents[1]
css=(base/'publishing'/'p1_style.css').read_text()+(base/'publishing'/'811.css').read_text()
catalog={
'Walkthrough':('Walkthrough','The doubled leaf','point base law sphere ortho clock spin twins exchange joint guide','Coordinates|Gravity base|Law I|Complex sphere|Ortho section|Time|Zero spin|Antipodal pairs|One action|Several bodies|Further reading'),
'Foundations-P1':('Foundations','Foundations of the projective branch','change spaces law obstacle static rotation test outlook','What changed|Spaces|Law I(a–c)|The obstruction|Static solution|Rotating solution|Mass sum rule|Open tests'),
'Doubled-Leaf-Metric':('8D metric','The eight-dimensional metric in P1','coordinates line comparison leaf geometry curvature references quarter einstein','Two readings|Full metric|Radial coefficient|Selected spacetime|Coupling|Scalar curvature|Signed references|Quarter turn|Einstein equations'),
'Mass-Descent':('Derivation','The mass term on a projective leaf','rigid rotating moments profiles action checks','Rigid closure|Rotating family|Source moments|Two completions|Matter variation|Verification'),
'Leaf-Dynamics':('Motion','Motion on the doubled leaf','scan complex landmarks paired observer scope','Angle explorer|Complex background|Quarter turn|Eight-dimensional paths|Orbits|Antipodes and scope'),
'Exchange-and-Charge':('Charge','Charge, flux and the choice of a rendering','swap magnetic current line matter neutral','Row exchange|Monopoles|Full current|Transverse flux|Weak currents|Neutrality'),
'Bi-Electromagnetism':('Bi-EM','One connection, two electromagnetic readings','original scalar transport photon detector dynamics proof outlook','The old proposal|Common scalar|One connection|Photon count|Detector test|Field equations|Vacuum obstruction|What to test'),
'Bi-EM-Action':('Action','An action for the paired electromagnetic field','result action loops variation product controls scope','Result|Action|Neutral loops|Row equations|Common scalar|Controls|Scope'),
'Celestial-767':('Celestial','Celestial lanes from the full space','lanes lines optics hold dilation records residue recovery','Null cone|Gnomonic lines|Ray bundles|Ordinary paths|Interactive test|Conditioning|Neutrality and residue|Three references'),
'Flavor-768':('Flavor','Flavor directions and three ways to pair a record','sign recouple triality operators comparison scale tests layers','Antipodes|The swaps|Triality|Three invariants|Bloch comparisons|Localization|Mass tests|Three layers'),
'Spotlight-Holonomy':('Spotlight','The eight-dimensional spotlight and the changing swap','scope pair calibration loop reach sources','One paired geometry|Two real forms|The local swap|Interactive loop|Reach and retention|Archive and checks'),
'Modes-and-Centrades':('Modes','How a common background can emerge from complex centrades','opening spotlight switch fit explore clock read p1','Complex opening|Anchor graph|Switching|Selection|Interactive test|The clock|Reconstruction|Relation to P1'),
'Many-Centrades':('Many bodies','Law I when several centrades share a background','conjunction boundary law shell response einstein recovery','Joint constraints|Boundary sky|Law I|Rotating shell|Two sources|Initial data|Recovery tests'),
'Records-and-Masses':('Masses','From common records to corrected lepton masses','frame weights phase square test mix','Frame fit|Associations|Cyclic phase|Leading square|Mass check|Admixtures'),
'Paired-Electroweak':('Weak sector','The Higgs, the photon and the status of the Z','enduring current gravity electroweak photon higgs lepton tests','What has lasted|Neutral current|Z and gravity|Gauge action|One photon|Higgs response|Lepton masses|Outlook'),
'Connection-and-Angle':('Weak angle','What selects the connection and the weak angle?','forms product field unique angle higgs hops status','Two null forms|Numerators|Complex field|Uniqueness|Angle explorer|Higgs and Z|Changing localization|Verdict'),
'Line-Records':('Line records','Can a change of localization select the weak angle?','starting phase planes overlap hops matter nonlinear exchange finite verdict','Original action|Phase rule|Six planes|One overlap|Hop experiment|Lepton states|Photon and Z|Scalar exchange|Partial agreement|Results'),
'Scale-Test':('Scale test','Do the weak angle and the Higgs relation work at one scale?','sines graded running fits next','Two sines|Exterior trace|Same scale|Agreement curve|Next tests'),
'Spindles-782':('Spindles','Three flavor spindles and a weighted metric','weights scale matrix equilibrium directions return reach threshold leptons','Metric weight|Newton coupling|Record matrix|Conditioning|Two triples|Spindle explorer|Reach|Extremality|Leptons'),
'Cubic-785-787':('Cubic','One frame, a metric and a cubic','orders frame transport spectrum field coherence selection matching spires results','Orders|The two metrics|Transport|Mass directions|Screen field|Two angles|Selection|Corrections|Spires|Verdict'),
'Inside-the-Cubic':('Inside L','What the cubic remembers','start recovery capacity sphere charts turn antipodes ratio mass spindle plane loop signed four weight','Inside L|Recover the metric|Twenty orientations|Singular sphere|Two sections|Quarter-turn|Antipodes|Weak ratio|Mass test|Spindle frame|Generated plane|Three null lines|Two combinations|Four or five|Dual modes'),
'Matter-and-Gravity':('Matter and gravity','Matter in L, gravity on the quotient','maps plane base matter variation pair rank relax sign joint law results','Two maps|Four directions|Gravity base|Matter action|Einstein equation|One pair|Ten differences|Adjustment|Signed mass|Joint weight|Law I|Scope'),
'Selecting-Pi':('Localization','What selects the ordinary four directions?','start shear plane action old joint quotient scrub residue higgs neutral translation','The problem|Two freedoms|Four readings|Material response|First trial|Joint selection|Gravity test|Three views|Pure and mixed|Higgs term|Neutral current|Translation tests'),
'Shared-Plane':('Collective plane','How two cubics can select one ordinary plane','opening algebra orbit pair selection third hops status','Collective input|One cubic|Allowed planes|An exact pair|The joint cost|A third family|Hopscotch|What emerges'),
'Common-Reality':('Real slice','How a common real slice can emerge','plane fit flatten experiment joint patch','Two real forms|Closed solution|Flattening|Tilt experiment|Joint selection|Ordinary space'),
'Ernst-Bridge':('Stationary field','From the selected plane to stationary gravity','trace vertical descent ernst null variation weights','The plane trace|Old fibers|Moving quotient|Ernst equations|Moving planes|Variation|Weight tests'),
'Projective-Sources':('Several masses','One metric for several projective sources','mass variation round action poles flux speed status','Mass in the matrix|The source of stress|Round geometry|Trial action|Several poles|Flux and area|Orbital test|Limits'),
'Cubic-Transport':('Transport','What returns after a change of spotlight?','lift trace connection area kn feedback','One phase|Signed trace|Connection|Loop experiment|Kerr–Newman|Collective action'),
'Lane-Descent':('Lanes','What survives the antipode?','law block spin sky disk audit','Law I|Block and plane|Spinors|Phase bundle|Disk coherence|Checks'),
'Spin-Paths':('Quantum spin','From the two lanes to a quantum spin','quotients doublet paths berry dynamics','Law I(a)|Two states|Path sum|Berry phase|Dynamics'),
'Common-Geometry':('Joint geometry', 'One leaf, two notions of location', 'distance recover state fiber cubic', 'Two distances|Several references|One joint state|Vanishing circle|Cubic response'),
'Aethic-Spin':('Aethic records', 'From Aethic records to a common Bloch sphere', 'records kernel restrict anchors signcheck', 'Record claims|Two-tag geometry|Projectors|Reconstruction|Phase test'),
'Spin-at-a-Node':('Spin and light', 'What spin means at a node', 'node outcome gravity light screen', 'Position and spin|Determinate outcomes|Gravitational response|Photon polarization|Screen return'),
'Spin-Selection':('Spin modes', 'Can localization choose a spin doublet?', 'energy held moving spread bias', 'Energy|Held setting|Moving setting|Projected moments|Bias response'),
'Collective-Interference':('Interference', 'What three centrades can remember', 'phases real fit three positive', 'Coherent output|Real basis|Covariance|Three-path test|Calibration'),
'Projective-Gravity-Observations':('Log','Research observations','obs1 obs2 obs3 obs4 obs5 obs6 obs7 obs8 obs9 obs10 obs11 obs12 obs13 obs14 obs15 obs16 obs17 obs18 obs19 obs20 obs21 obs22 obs23 obs24 obs25 obs26 obs27 obs28 obs29 obs30 obs31 obs32 obs33 obs34 obs35 obs36 obs37 obs38 obs39 obs40 obs41 obs42 obs43 obs44 obs45 obs46 obs47 obs48 obs49 obs50 obs51 obs52 obs53 obs54 obs55 obs56 obs57 obs58 obs59 obs60 obs61 obs62 obs63 obs64 obs65 obs66 obs67 obs68 obs69 obs70 obs71 obs72 obs73 obs74 obs75 obs76 obs77 obs78 obs79 obs80 obs81 obs82 obs83 obs84 obs85 obs86 obs87 obs88 obs89 obs90 obs91 obs92 obs93 obs94 obs95 obs96 obs97 obs98 obs99 obs100 obs101 obs102 obs103 obs104 obs105 obs106 obs107 obs108 obs109 obs110 obs111 obs112 obs113 obs114 obs115 obs116 obs117 obs118 obs119 obs120 obs121 obs122 obs123 obs124 obs125 obs126 obs127 obs128 obs129 obs130 obs131 obs132 obs133 obs134 obs135 obs136 obs137 obs138 obs139 obs140 obs141 obs142 obs143 obs144 obs145 obs146 obs147','Polar ratio|Conditional base|Real sections|Antipodal test|Row exchange|Law I adopted|Static pressure|Mass sum rule|Two completions|Doubled metric|Signed references|Quarter turn|Intrinsic gravity|Motion|Two quotients|Line identity|Transverse flux|Neutrality|Bi-EM|Vacuum lift|Paired action|Neutral vector|Lane map|Screen optics|Held source|Residue|Three pairings|Triality|Loop phase|Common bias|Complex modes|Switching|Clock residue|Joint constraints|Many sources|Mixed term|Record weights|Leading square|The spotlight|Ortho section|Changing swap|Reach and retention|Z current|Range and gravity|Photon rank|Higgs response|Lepton couplings|Numerators|Complex field|Clock offsets|Common response|Local angles|Shared magnitude|Phase ratio|Plane rank|One overlap|Higher moments|Lepton trace|Agreement|Scale test|Orientation cost|Induced Z|New weight|Reflection|Newton scale|Two channels|Return|Reach|Threshold|Matrix frame|Signed roots|Cubic test|Screen spectrum|Screen field|Phase rule|Phase choice|Scale mismatch|Spires|Record test|Interference|Joint selection|Recovery|Capacity|Null lines|Charts|Clock change|Projective triad|Weak trace|Phase test|Square map|Triangle|Signed spectrum|Four lines|Canonical cubic|Contrast line|Reflection test|Law I|Projector|Lift|Paired response|Rank 30|Matter test|Signed mass|Joint fit|Frame freedom|Relative response|Joint selection|Gravity test|Scrubbing|Variance|Weak comparison|Translation|Collective plane|Residual cost|Reality fit|Flattening|Transport|Plane trace|Vertical obstruction|Field variation|Weight test|Projective ends|Mass in z|Clock test|Antipode|Half current|Shear|Plane obstruction|Collective fit|Block test|Spin lifts|Lane phase|Joint frames|Spin doublet|Endpoint sign|Common geometry|Joint orbit|Two tags|Records|Orientation test|Spin stress|Photon phase|Screen return|Mode test|Cubic variance|Coherent cost|Positive norm')}
for stem,(label,title,ids,names) in catalog.items():
 ids=ids.split()
 s=(base/(stem+'.md')).read_text()
 it=iter(ids)
 s=re.sub(r'^## .*$',lambda m:m[0]+' {#'+next(it)+'}',s,flags=re.M)
 assert next(it,None)==None
 for other in catalog:s=s.replace(']('+other+'.md)',']('+other+'.html)')
 res=subprocess.run(['pandoc','-f','markdown','-t','html5','--mathml','--wrap=none','--section-divs'],input=s,text=True,capture_output=True,check=True)
 assert not res.stderr,res.stderr
 body=re.sub(r'<colgroup>.*?</colgroup>','',res.stdout,flags=re.S)
 body=re.sub(r'<p>(<math display="block".*?</math>)</p>',r'<div class="eq">\1</div>',body,flags=re.S)
 body=re.sub('<h1>.*?</h1>',f'<h1>{title}</h1>',body,count=1)
 if stem=='Common-Geometry':
  assert body.count('<!--GEOMETRY09-->')==1
  body=body.replace('<!--GEOMETRY09-->',(base/'publishing'/'geometry09.inc').read_text())
 if stem=='Spin-at-a-Node':
  assert body.count('<!--SCREEN09-->')==1
  body=body.replace('<!--SCREEN09-->',(base/'publishing'/'screen09.inc').read_text())
 if stem=='Collective-Interference':
  assert body.count('<!--TRIANGLE09-->')==1
  body=body.replace('<!--TRIANGLE09-->',(base/'publishing'/'triangle09.inc').read_text())
 if stem=='Cubic-Transport':
  assert body.count('<!--LOOP841-->')==1
  body=body.replace('<!--LOOP841-->',(base/'publishing'/'loop841.inc').read_text())
 if stem in ('Shared-Plane','Common-Reality','Projective-Sources'):
  labs=(base/'publishing'/'811.inc').read_text().split('<!--CUT-->')
  n=('Shared-Plane','Common-Reality','Projective-Sources').index(stem)
  marker=('<!--PAIR811-->','<!--REAL811-->','<!--SOURCE811-->')[n]
  assert len(labs)==3 and body.count(marker)==1
  body=body.replace(marker,labs[n])
 if stem=='Selecting-Pi':
  labs=(base/'publishing'/'pi797.inc').read_text().split('<!--CUT-->')
  for key,lab in zip(('<!--PI_LAB-->','<!--FOCUS_LAB-->','<!--WEAK_LAB-->','<!--WEIGHT_LAB-->'),labs,strict=True):
   assert body.count(key)==1
   body=body.replace(key,lab)
 if stem=='Matter-and-Gravity':
  labs=(base/'publishing'/'record-action.inc').read_text().replace('__TABLE__',(base/'publishing'/'responses.json').read_text().strip()).split('<!--CUT-->')
  for key,lab in zip(('<!--RECORD_LAB-->','<!--JOINT_LAB-->'),labs,strict=True):
   assert body.count(key)==1
   body=body.replace(key,lab)
 if stem=='Inside-the-Cubic':
  labs=(base/'publishing'/'recovery.inc').read_text().split('<!--CUT-->')
  for key,lab in zip(('<!--MATRIX_LAB-->','<!--CHART_BRIDGE-->','<!--SPIN_FRAME-->','<!--LOOP_LAB-->'),labs,strict=True):
   assert body.count(key)==1
   body=body.replace(key,lab)
 if stem=='Cubic-785-787':
  lab=(base/'publishing'/'cubic785.inc').read_text()
  for token,part in zip(['PAIR_785','TRIANGLE_785','SPIRE_787'],re.split('<!--CUT78[57]-->',lab),strict=True):
   mark='<!--'+token+'-->'
   assert body.count(mark)==1
   body=body.replace(mark,part)
 if stem=='Spindles-782':
  assert body.count('<!--SPINDLE_DEMO-->')==body.count('<!--WEIGHT_LAB-->')==1
  demo=(base/'publishing'/'spindles.inc').read_text()
  sheet=re.search('<style>.*?</style>',demo,re.S)[0]
  body=body.replace('<!--SPINDLE_DEMO-->',demo.replace(sheet,'')).replace('<!--WEIGHT_LAB-->',sheet+(base/'publishing'/'weight782.inc').read_text())
 if stem=='Line-Records':
  assert body.count('<!--HOPS_DEMO-->')==1
  body=body.replace('<!--HOPS_DEMO-->',(base/'publishing'/'line_hops.inc').read_text())
  assert body.count('<!--PHOTON_PLOT-->')==1
  body=body.replace('<!--PHOTON_PLOT-->',(base/'publishing'/'photon_plot.inc').read_text())
 if stem=='Scale-Test':
  assert body.count('<!--SCALE_PLOT-->')==1
  body=body.replace('<!--SCALE_PLOT-->',(base/'publishing'/'scale_plot.inc').read_text())
 if stem=='Connection-and-Angle':
  assert body.count('<!--ANGLE_DEMO-->')==1
  body=body.replace('<!--ANGLE_DEMO-->',(base/'publishing'/'connection_angle.inc').read_text())
 if stem=='Paired-Electroweak':
  assert body.count('<!--WEAK_DEMO-->')==1
  body=body.replace('<!--WEAK_DEMO-->',(base/'publishing'/'paired_weak.inc').read_text())
 if stem=='Spotlight-Holonomy':
  assert body.count('<!--SPOTLIGHT_DEMO-->')==1
  body=body.replace('<!--SPOTLIGHT_DEMO-->',(base/'publishing'/'spotlight.inc').read_text())
 if stem=='Modes-and-Centrades':
  assert body.count('<!--MODES_DEMO-->')==1
  body=body.replace('<!--MODES_DEMO-->',(base/'publishing'/'modes.inc').read_text())
 if stem=='Flavor-768':
  for mark,source in [('PAIRING','flavor_pairs'),('FLAVOR','flavor_seed')]:
   marker='<!--'+mark+'_DEMO-->'
   assert body.count(marker)==1
   body=body.replace(marker,(base/'publishing'/(source+'.inc')).read_text())
 if stem=='Celestial-767':
  assert body.count('<!--CELESTIAL_DEMO-->')==1
  body=body.replace('<!--CELESTIAL_DEMO-->',(base/'publishing'/'celestial.inc').read_text())
 if stem=='Bi-Electromagnetism':
  for panel in ('pair','mode'):
   marker='<!--'+panel.upper()+'_DEMO-->'
   assert body.count(marker)==1
   body=body.replace(marker,(base/'publishing'/('bi_'+panel+'.inc')).read_text())
 if stem=='Leaf-Dynamics':
  assert '<!--EXPLORER-->' in body
  body=body.replace('<!--EXPLORER-->',(base/'publishing'/'motion.inc').read_text())
 if stem=='Doubled-Leaf-Metric':
  marker='<section id="comparison"'
  assert marker in body
  body=body.replace(marker,copy_panel(s)+marker)
 if stem=='Foundations-P1':
  assert '<p>The partner map uses' in body
  body=body.replace('<p>The partner map uses',chart()+'<p>The partner map uses')
 nav=''.join(f'<a href="#{i}"><small>{n:02}</small>{t}</a>' for n,(i,t) in enumerate(zip(ids,names.split('|'),strict=True),1))
 head=''.join('<a '+('aria-current="page" ' if other==stem else '')+'href="'+other+'.html">'+info[0]+'</a>' for other,info in catalog.items())
 doc=f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title} · Projective Gravity P1</title><style>{css}</style></head><body id="top"><header><div class="band"><span>Projective Gravity &nbsp; / &nbsp; P1.0</span>{head}</div></header><main><nav aria-label="Contents"><b>In this document</b>{nav}</nav><article>{body}<footer><a href="#top">Back to top</a> &nbsp; · &nbsp; <a href="{stem}.md">Markdown source</a></footer></article></main></body></html>'''
 (base/(stem+'.html')).write_text(doc)
 print(stem,body.count('<math '),body.count('class="eq"'),body.count('display="block"'))
