<div class="profile" id="motion">
<style>
#motion button{background:#fffdf7;color:#104d49;border:1px solid #88a59e;padding:7px 10px;border-radius:5px;cursor:pointer;margin:3px;font:inherit}#motion button:hover{background:#daeae5}
#motion .pair{display:grid;grid-template-columns:1fr 1fr;gap:0 20px}#motion .tile{padding:9px 0;border-top:1px solid #b6ccc5}#motion strong{display:block;font:600 1.18em system-ui;color:#104d49}#motion output{float:right;color:#90421b}#motion svg{font:15px system-ui}#motion .hint{font-size:.9em;color:#445b59}#motion #say{padding:10px;background:white;border-left:4px solid #a94e22}
</style>
<b>Paired metric &nbsp; / &nbsp; weight λ = 1</b>
<svg viewBox="0 0 600 305" role="img" aria-label="Shared coefficient and signed complementary coefficient against radial angle"></svg>
<label for="ang">Radial angle σ <output id="angO"></output></label><input id="ang" type="range" min="0" max="180" step=".001" value="45">
<div><button data-a="24.09484">Peak</button><button data-a="45">45°</button><button data-a="71.56505">J = 0</button><button data-a="90">90°</button><button data-a="135">135°</button></div>
<br>
<label for="src">Source α <output id="srcO"></output></label><input id="src" type="range" min="1" max="89" step=".000001" value="15">
<button data-b="15">15°</button><button data-b="54.735610317">Rest orbit</button><button data-b="72.367805159">Flat D at 45°</button>
<br><br>
<div class="pair"><div><label for="spin">sinh η <output id="spinO"></output></label><input id="spin" type="range" min=".1" max="1" step=".01" value=".4"></div>
<div><label for="ratio">sinh y / sinh η <output id="ratioO"></output></label><input id="ratio" type="range" min=".1" max=".95" step=".01" value=".5"></div></div>
<div id="values" class="pair"></div><p id="say" aria-live="polite"></p>
<div class="hint">The spin slider holds the polar ratio fixed. The last two readings use the second launch in §4. The scan stays in U &gt; 0. Translation norms need not describe physical clocks. Endpoint readings are coordinate limits.</div>
<hr>
<b>Conditional spherical comparison</b>
<p class="hint">Separate neutral limit, with a different source family. Solid teal gives exact circular speed squared. Dashed copper gives its first-order value. The dot tracks the exact dip.</p>
<svg viewBox="0 0 600 180" role="img" aria-label="Circular speeds from thirty to ninety degrees"></svg>
<label for="mass">Mass m <output id="massO"></output></label><input id="mass" type="range" min=".001" max=".08" step=".001" value=".02">
<div id="dip"></div>
<script>
(()=>{
const root=document.getElementById('motion'),el=id=>root.querySelector('#'+id),rad=Math.PI/180,{sin,cos,sqrt}=Math;
const fmt=(x,n=5)=>Math.abs(x)<.5*10**(-n)?'0':x.toFixed(n), ink='#105e58',red='#a04620';
const line=(x,y,X,Y,c='#c8d4cb',extra='')=>'<line x1="'+x+'" y1="'+y+'" x2="'+X+'" y2="'+Y+'" stroke="'+c+'" '+extra+'/>',txt=(x,y,t,c=ink)=>'<text x="'+x+'" y="'+y+'" fill="'+c+'" text-anchor="middle">'+t+'</text>';
function path(fn,col,dash=''){let points=[];for(let i=0;i<=540;i++)points.push((50+i*520/540)+','+fn(i/540));return '<polyline stroke="'+col+'" stroke-width="2.8" fill="none" points="'+points.join(' ')+'" stroke-dasharray="'+dash+'"/>'}
function render(){
let [z,b,a,r,m]=['ang','src','spin','ratio','mass'].map((k,i)=>{let v=+el(k).value;el(k+'O').textContent=v.toFixed([2,3,2,2,3][i])+(i<2?'°':'');return v});
let u=z*rad,B=b*rad,j=a*a,h=r*r*j,S=sin(u)**2+h,t=sin(B)**2,T=t+j,U=j-h,k=sin(2*B),c=cos(2*B);
const P=x=>sin(x)*cos(2*x),D=x=>.5-cos(2*x)*(.5*c+k*sin(x));
let d=D(u),N=d+h,V=d+j,Ds=sin(2*u)*(c+2*k*sin(u))-k*cos(u)*cos(2*u),Da=cos(2*u)*(k-2*c*sin(u)),J=k*sin(u)*(9-10*sin(u)**2),mix=2*(j*(1+j)/T-h*(1+h)/S)/U;
let html='',px=50+520*z/180;
for(let i=0;i<2;i++){
let y=78+i*145,fn=i?P:D,scale=i?49:44,offset=i?0:.5,col=i?red:ink;
html+=txt(310,y-61,(i?'Complementary coefficient   ':'Shared D   ')+fmt(fn(u)),col);
for(let n of [-1,0,1])html+=line(50,y-n*scale,570,y-n*scale)+txt(24,y-n*scale+5,n+offset);
for(let q of [0,45,90,135,180]){let x=50+520*q/180;html+=line(x,y-scale,x,y+scale);if(i)html+=txt(x,297,q+'°')}
html+=path(v=>y-scale*(fn(v*Math.PI)-offset),col)+line(px,y-55,px,y+55,'#24294b')+'<circle cx="'+px+'" cy="'+(y-scale*(fn(u)-offset))+'" r="5" fill="'+col+'"/>';
}
root.querySelector('svg').innerHTML=html;
let vals=[['Ordinary N / S',N/S],['Complementary V / T',V/T],['Slope ∂σD',Ds],['Slope ∂αD',Da],['Round ρ²',U*(sin(u)**2+j)/(j*(1+j))],['Other ρ̃²',-U*(t+h)/(h*(1+h))],['Mixed scalar term',mix],['Full scalar ℛ₈',(6*N-J)/S+6*V/T+mix],['Initial ṗα',-Da/(2*S)],['Initial ṗη',-a*sqrt(1+j)/S]];
el('values').innerHTML=vals.map(([l,v])=>'<div class="tile">'+l+'<strong>'+fmt(v)+'</strong></div>').join('');
let acc=V*(N*sin(2*u)-S*Ds)/(2*N*S*S);
el('say').textContent=N<=0?'No timelike stationary clock here.': 'Stationary rate '+fmt(sqrt(N/S))+'. On release, initial radial acceleration '+fmt(acc)+'. '+(Math.abs(z-45)<.0001||Math.abs(z-135)<.0001?Math.abs(acc)<1e-7?'The stationary orbit is geodesic.':'The clock matches the background. Its radial acceleration survives.':'This is one coordinate component of the launch.');
let x0=4*m+sqrt(16*m*m+.5),q=Math.asin(Math.min(1,x0))/rad;
let vel=(z,w)=>{let x=sin(z*rad);return m*(1/x+2*x)/(w?1:1-2*m/x+4*m*x)};
let lo=2.5*m,hi=3.65*m,Y=v=>145-120*(v-lo)/(hi-lo),g='';
for(let i=0;i<3;i++){let v=lo+i*(hi-lo)/2;g+=line(50,Y(v),570,Y(v))+txt(24,Y(v)+5,v.toFixed(3))}
for(let n=30;n<=90;n+=15){let x=50+520*(n-30)/60;g+=line(x,25,x,145)+txt(x,169,n+'°')}
g+=path(v=>Y(vel(30+v*60,true)),red,'7 4')+path(v=>Y(vel(30+v*60)),ink)+'<circle fill="'+ink+'" cx="'+(50+520*(q-30)/60)+'" cy="'+Y(vel(q))+'" r="5"/>';
root.querySelectorAll('svg')[1].innerHTML=g;
el('dip').textContent=(q>=90?'Minimum at the continuation endpoint':'Exact minimum')+' at '+q.toFixed(2)+'° with v² = '+vel(q).toFixed(6)+'. Weak-field minimum at 45°.';
}
root.querySelectorAll('input').forEach(e=>e.oninput=render);
root.querySelectorAll('button').forEach(e=>e.onclick=()=>{el(e.dataset.a?'ang':'src').value=e.dataset.a||e.dataset.b;render()});render()
})();
</script>
</div>
