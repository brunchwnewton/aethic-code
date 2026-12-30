"""Build a portable reading guide with Python 3.9+ and no packages or internet."""
from pathlib import Path
from urllib.parse import quote,urlsplit
from datetime import date
from html import escape as h
import csv, re
from collections import Counter
D=Path(__file__).resolve().parent
def read(name):return (D/name).read_text(encoding='utf-8-sig')
def records(name):
    return [tuple(part.strip() for part in line.split('|')) for line in read(name).splitlines() if line.strip() and not line.startswith('#')]
with (D/'catalogue.csv').open(encoding='utf-8-sig',newline='') as f:
    data=list(csv.DictReader(f))
db={r['id']:r for r in data}
assert len(data)==len(db)==len(set(r['url'] for r in data)), 'Duplicate ID or URL'
for r in data:
    address=urlsplit(r['url'])
    if (address.scheme,address.netloc)!=('https','www.pajiba.com') or address.query or address.fragment:
        raise ValueError(f'Use a plain HTTPS Pajiba address for {r["id"]}')
    assert r['title'] and r['author'] and r['topic'] and r['role'] in ('work','companion')
    assert str(date.fromisoformat(r['date']).year)==r['year'],r['id']
works=sorted((r for r in data if r['role']=='work'),key=lambda r:r['date'],reverse=True)
def group(key):
    return sorted([r for r in data if r['collection']==key],key=lambda r:int(r['position']))
def dated(r):
    dt=date.fromisoformat(r['date'])
    return f'{dt:%b} {dt.day}, {dt.year}'
def ref(i):return db['LC%03d'%int(i)]
def link(r,phrase=''):return r['url']+('#:~:text='+quote(phrase,safe='').replace('-','%2D') if phrase else '')
def a(r,phrase=''):
    return '<a target="_blank" rel="noopener noreferrer" href="'+h(link(r,phrase))+'" title="'+h(r['title'])+'">'
def loc(q,slug,title):
    return f'<div class="loc">Find &nbsp;<em>“{h(q)}”</em> <a class="here" href="#{slug}" aria-label="Link to this entry, {h(title)}">Permalink</a></div>' 
arrow='<svg class="arr" aria-hidden="true"><use href="#out"/></svg>'
def arrowed(t):
    # the arrow stays on the line of the last word
    head,_,last=t.rpartition(' ')
    return (h(head)+' ' if head else '')+'<span class="nw">'+h(last)+' '+arrow+'</span>'
road=''.join(f'<li>{a(r)}<span class="num">0{i}</span><strong>{h(r["display_title"])}</strong><span class="author">{h(r["author"])}</span>{arrow}</a></li>' for i,r in enumerate(group('road'),1))
groups=''
picked=0
for g in ('comedy','prose','screen'):
    groups+='<div class="row">'
    for r in group(g):
        picked+=1
        groups+=f'<article class="piece"><div class="form">{h(r["form"])} &nbsp; / &nbsp; {r["year"]}</div><h3>{a(r)}{arrowed(r["display_title"])}</a></h3><p>{h(r["note"])}</p></article>'
    groups+='</div>'
moments=records('reading.txt'); scenes=records('thrones.txt')
slugs=[t[0] for t in scenes+moments]
if len(slugs)!=len(set(slugs)) or not all(re.fullmatch(r'[a-z][a-z0-9-]+',slug) for slug in slugs):
    raise ValueError('Each passage needs its own stable, lowercase link name.')
def entry(slug,i,label,title,q,body):
    r=ref(i)
    return f'<article class="pass" id="{slug}"><div class="form">{h(label)}</div><h3>{a(r,q)}{arrowed(title)}</a></h3><p>{h(body)}</p>{loc(q,slug,title)}</article>'
passes=''.join(entry(*t) for t in scenes)
ranks=''
for n,(slug,i,label,title,q,body) in enumerate(moments,1):
    if n==6:ranks+=f'<details id="more"><summary><span class="disclose">Read Nos. 6–{len(moments)} &nbsp; ↓</span><span class="collapse">Hide Nos. 6–{len(moments)} &nbsp; ↑</span></summary>'
    ranks+=f'<article class="rank" id="{slug}"><span class="num">{n:02d}</span><div><h3>{a(ref(i),q)}{arrowed(title)}</a></h3>{loc(q,slug,title)}</div><span class="source">{h(label)}</span><details><summary aria-label="Why it works, {h(title)}">Why it works</summary><p>{h(body)}</p></details></article>\n'
if len(moments)>5:ranks+='</details>'
def options(items):
    return ''.join('<option>'+h(x)+'</option>' for x in items)
rows=''
for r in works:
    keys=' '.join(r[k] for k in ['author','topic','date','alternate_title','display_title','form'])
    keys+=' '+' '.join(' '.join(t[2:5]) for t in scenes+moments if ref(t[1])==r)
    credit='<small>'+h(r['author'])+'</small>' if r['author']!='Lord Castleton' else ''
    rows+=f'<li data-search="{h(keys)}" data-year="{r["year"]}" data-topic="{h(r["topic"])}">{a(r)}<time datetime="{r["date"]}">{dated(r)}</time> <strong>{h(r["title"])}{credit}</strong> <small>{h(r["topic"])}</small>{arrow}</a></li>\n'
years=sorted({r['year'] for r in works},reverse=True)
page=read('page.html')
values=dict(COUNT=len(works),N=len(moments),YEARS=years[-1]+'–'+years[0],ART=read('buick.svg'),ROAD=road,PICKS=picked,GROUPS=groups,FUSES=h(ref(141)['url']),ARROW=arrow,SCENES=passes,RANKS=ranks,TOPICS=options(sorted({r['topic'] for r in works})),OPTIONS=options(years),ROWS=rows)
for k,v in values.items():page=page.replace('@@'+k+'@@',str(v))
assert '@@' not in page
out=D.parent/'public'/'index.html'
out.parent.mkdir(exist_ok=True)
if any(p.name not in ('index.html','share.jpg') for p in out.parent.iterdir()):
    raise ValueError('Keep public/ for index.html and share.jpg alone. Move other items outside public/ before building.')
out.write_text(page,encoding='utf-8')
print('Built',out.name, len(works),'index entries',len(moments),'moments',Counter(r['topic'] for r in works))
if (D/'editors-note.md').exists():
    md=read('editors-note.md')
    for heading,bits in [(f'{len(scenes)} scenes inside the Thrones recaps',scenes),(f'The {len(moments)} funniest moments · First ranking',moments)]:
        md+='\n\n## '+heading+'\n'
        for n,(slug,i,label,title,q,body) in enumerate(bits,1):
            r=ref(i)
            md+=f'\n### {n}. {title}\n\n[{label} ↗]({link(r,q)}) · {dated(r)} · {r["id"]} · Find **{q}**\n\n{body}\n\n*Source* — [{r["title"]}]({r["url"]})\n'
    (D/'Castleton-reading-notes.md').write_text(md,encoding='utf-8')
# A neutral reading order with no critical commentary, for a second opinion.
import random
ballot=list(moments)
random.Random(2120).shuffle(ballot)
sheet=f"""# Which bits made you laugh?

Here are {len(moments)} scenes from Lord Castleton at Pajiba in mixed order. Try them before reading the ranked guide. Some contain strong language and TV spoilers. Each link points near a scene. Use the Find phrase if the link opens at the top and read a little on either side. Several articles rely on images.

{"Choose a group of five, or read all five groups." if len(ballot)==25 else "Choose a group, or read them all."} Read a group in full before choosing its funniest moment. Mark *skip* if you couldn't read something or it needs more context, and say why. Send back the group letter and item number, the first words of the bit that made you laugh, and any favorite scene missing here. Tomorrow, which bit do you still want to tell someone?

"""
for j,(slug,i,label,title,q,body) in enumerate(ballot):
    if j%5==0:
        sheet+='## Group '+chr(65+j//5)+'\n\n'
    r=ref(i)
    sheet+=f'{j%5+1}. [{r["title"]}]({link(r,q)}) · Find **{q}**\n'
    if j%5==4 or j==len(ballot)-1:
        sheet+='\nMy pick …  ·  The precise moment …  ·  Skipped …\n\n'
sheet+="## Write-in\n\nLink to another article …  ·  Find …  ·  What made you laugh …\n"
(D/'readers-ballot.md').write_text(sheet,encoding='utf-8')
