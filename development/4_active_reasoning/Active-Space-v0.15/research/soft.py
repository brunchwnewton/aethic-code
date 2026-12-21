"""Apply a scatter-aware plateau constraint to inner training data only. Catalogue labels left out by galaxy."""
from roots import *
from concurrent.futures import ProcessPoolExecutor
import os
tf=pd.read_csv('TF.csv').set_index('name')
D=pd.read_csv('roots.csv').query("tag=='twofixedTan'").set_index('name')
def one(g):
    n=g['n'];r=g['r'];v=g['v'];e=g['e'];M=g['M'].sum();N=len(v);t=2*N//3
    x=tf.drop(index=n,errors='ignore').offset
    at,sd=a0*10**x.mean(),x.std()
    peers=tf.loc[x.index]
    flat=10**np.log10(peers.V).mean()
    cube=10**((np.log10(peers.V**3/peers.M).mean()+np.log10(M))/3)
    cube35=10**((np.log10(peers.V**3.5/peers.M).mean()+np.log10(M))/3.5)
    fold=tf.loc[[j for i,j in enumerate(tf.index) if i%5!=([u for u in cat.index].index(n)%5 if n not in tf.index else list(tf.index).index(n)%5)]]
    L,a,b,w=D.loc[n,['L_train','k1_train','k2_train','weight_train','ratio_train'][:4]]
    def evaluate(p):
        l,y,z,w=p;L=exp(l);c=w*C[1](y)+(1-w)*C[1](z)
        u=U[0][1].ev(np.array([y,z])[:,None],log(r/L))
        return sqrt(pos((w*u[0]+(1-w)*u[1])*G*M/L)),c*c*G*M/L**2
    lo=max(r[-1]/150,.25*g['h'][1]);hi=min(500*g['h'][1],4500*r[0])
    bounds=([log(lo),log(.45),log(.45),0],[log(hi),log(60),log(60),1])
    out=[];pred=pd.DataFrame({'name':n,'R':r[t:]})
    for tag,acc,power in [('repeat',at,0),('soft',at,1),('softH',hscale(70)/(2*pi),1),('tight',at,4),('slope35',cube35**4/(G*M),1),('fold',a0*10**fold.offset.mean(),sd/fold.offset.std()),('slope45',(10**((np.log10(peers.V**4.5/peers.M).mean()+np.log10(M))/4.5))**4/(G*M),1),('slope3',cube**4/(G*M),1),('constant',flat**4/(G*M),1),('softlow',at/3,1),('softhigh',3*at,1)]:
        def fun(p):
            s,a1=evaluate(p)
            return np.r_[((s-v)/e)[:t],power*np.log10(a1/acc)/sd]
        start=[log(L),log(a),log(b),w]
        opts=[least_squares(fun,np.clip(s,*bounds),bounds=bounds,max_nfev=120,ftol=1e-9) for s in [start,[log(L),log(1),log(9),.7]]]
        opt=min(opts,key=lambda x:x.cost)
        s,A=evaluate(opt.x);pred[tag]=s[t:]
        out.append([n,tag,N,N-t,chi(g,s,slice(t,None)),sum((s[t:]-v[t:])**2),acc,sd,np.log10(A/acc),*opt.x])
    return out,pred
if __name__=='__main__':
    with ProcessPoolExecutor(max_workers=int(os.getenv('WORKERS','2'))) as ex:results=list(ex.map(one,[g for g in galaxies() if len(g['v'])>=9]))
    df=pd.DataFrame([j for t,_ in results for j in t],columns='name tag N nt test testsse a sd res lnL lnk1 lnk2 weight'.split())
    df.to_csv('soft.csv',index=False);pd.concat([p for _,p in results]).to_csv('soft_predictions.csv',index=False)
    dd=df.assign(trms=sqrt(df.testsse/df.nt)).groupby('tag').agg({'test':'sum','testsse':'sum','trms':'median'})
    print(dd.assign(outer=sqrt(dd.testsse/df.nt.sum()*df.tag.nunique())))
    for alt in ['slope35','fold','slope45','softH','slope3','constant','softlow','softhigh']:bootstrap(df,'testsse','soft',alt)
    for key in ['soft','softH','tight','slope3','constant','softlow','softhigh']:
        for t in ['test','testsse']:bootstrap(df,t,key,'repeat')
