"""Check the offline experiment. Needs lxml and Node.js."""
from pathlib import Path
import subprocess,json
from lxml import html
page=html.fromstring((Path(__file__).resolve().parents[1]/'Cubic-Transport.html').read_bytes())
area=page.get_element_by_id('return841')
data={e.get('id'):dict(value=e.get('value')) for e in area.xpath('.//*[@id]')}
js='const items='+json.dumps(data)+''';
for(let k in items)items[k].setAttribute=function(k,v){this[k]=v};
const document={getElementById:k=>items[k]},g=k=>items[k+'841'],test=require("node:assert");
'''+area.xpath('.//script/text()')[0]+'''
for(let i=0;i<=100;++i)for(let j=-50;j<=50;++j){
 g("w").value=i/100;g("b").value=j/100;g("b").oninput();
 const h=i*j/5000;
 function check(k,v){test(Math.abs(+g(k).textContent-v)<.000050001)}
 check('shear',h);check('area',h/2);check('cost',344+16*h+32*h*h);check('even',176*h*h);
 g('reverse').onclick();check('shear',-h);check('even',176*h*h);check('cost',344-16*h+32*h*h);
 g('flat').onclick();check('cost',344);check('even',0);check('shear',0);
 g('start').onclick();check('cost',348.48);check('even',7.04)
}
console.log('10,201 control pairs and all buttons passed.')
'''
subprocess.run(['node','-e',js],check=True)
