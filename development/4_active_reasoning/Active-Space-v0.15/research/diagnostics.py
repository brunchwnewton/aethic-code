"""Joint tests. No interpolation in acceleration. Shape limits, optical data and the independent mass label."""
from roots import *
def tfpair(g,idx,atf):
    # Two positive exponentials, catalogue mass. Force the plateau using a scale learned on OTHER galaxies.
    # ell=Ceff sqrt(G M/a_tf). No use of Vflat of the object being predicted.
    m=g['M'].sum();L0=sqrt(G*m/atf);r=g['r'];v=g['v'];e=g['e']
    def get(p):
        a,b,w=p
        l=L0*(C[1](a)*w+C[1](b)*(1-w))
        z=w[...,None]*U[0][1].ev(a[...,None],log(r)-log(l)[...,None])+(1-w[...,None])*U[0][1].ev(b[...,None],log(r)-log(l)[...,None])
        return sqrt(pos(G*m/l[...,None]*z)),l
    k=log(np.geomspace(.45,60,12))
    i,j=np.triu_indices(len(k),0)
    pars=np.array(np.broadcast_arrays(k[i,None],k[j,None],np.arange(.1,1,.2)))
    z=get(pars)[0]; x,y=np.unravel_index(chi(g,z,idx).argmin(),z.shape[:2])
    bound=([k[0],k[0],0],[k[-1],k[-1],1])
    best=None
    for p0 in [pars[:,x,y],[k[1],k[8],.75]]:
        fit=least_squares(lambda p:((get(p)[0]-v)/e)[idx],p0,bounds=bound,max_nfev=200)
        if best is None or fit.cost<best.cost:best=fit
    a,b,w=best.x;v0,l=get(best.x)
    assert min(r)/l>S['X'][0] and max(r)/l<S['X'][-1]
    return v0,l,exp(a),exp(b),w,1.
def run():
    tf=pd.read_csv('TF.csv').set_index('name')
    roots=pd.read_csv('roots.csv');sel=roots.query("tag=='twofixedTan'").set_index('name')
    rows=[];F=[];Z=[]
    for g in galaxies():
        n=g['n'];N=len(g['v']);r=g['r'];t=2*N//3
        a=a0*10**tf.drop(index=n,errors='ignore').offset.mean()
        u=pd.DataFrame({'name':n,'R':r})
        s=sel.loc[n];L=s.ell;A=s.k1;B=s.k2;W=s.weight
        q=W*C[1](log(A))+(1-W)*C[1](log(B));m=g['M'].sum()
        z=log(r/L)
        nv=sqrt(pos(G*m/L*(W*U[1][1].ev(log(A),z)+(1-W)*U[1][1].ev(log(B),z))))
        u['matchedNewton']=nv
        # Stability sign for weak-field circular orbits at measured radii, using circumferential radius
        def stab(t):
            w=(W*U[0][1].ev(log(A),t)+(1-W)*U[0][1].ev(log(B),t))
            return w/(1+exp(-2*t))
        sl=(stab(z+1e-4)-stab(z-1e-4))/2e-4
        u['dL2']=sl
        Z.append([n,q,L,m,s.vinf,a,chi(g,nv),min(sl),sum(sl<0),g['keep'],cat.loc[n].method])
        for tag,task in [('narrow',lambda idx:pairsearch(g,idx,1,'twofixed',1.)),('projected',lambda idx:tfpair(g,idx,a)),('Hlabel',lambda idx:tfpair(g,idx,hscale(70)/(2*pi)))]:
            v,L1,A1,B1,W1,_=task(slice(None));u[tag]=v
            if N>=9:
                v0=task(slice(t))[0];u['cv_'+tag]=np.where(np.arange(N)>=t,v0,np.nan)
                test=chi(g,v0,slice(t,None));te=np.sum((g['v'][t:]-v0[t:])**2)
            else:test=te=np.nan
            rows.append([n,tag,N,chi(g,v),np.sum((v-g['v'])**2),L1,A1,B1,W1,N-t if N>=9 else 0,test,te])
        F.append(u)
    pd.concat(F).to_csv('checks_predictions.csv',index=False)
    df=pd.DataFrame(rows,columns='name tag N chi sse ell k1 k2 weight nt test testsse'.split())
    df.to_csv('sensitivity.csv',index=False)
    r=pd.DataFrame(Z,columns='name C ell M vinf aTF NewtonMatched minSlope neg keep method'.split()).set_index('name')
    r.to_csv('plateau.csv')
    print('matched Newtonian chi',r.NewtonMatched.sum())
    print('negative stability derivative',r.neg.sum(),'galaxies',sum(r.neg>0))
    print('C percentiles',np.percentile(r.C,[0,16,50,84,100]))
    for v in [tf.index,tf.index[r.loc[tf.index].method!=1]]:
        q=np.log10(r.loc[v].vinf/tf.loc[v].V);ref=np.log10(r.loc[v].vinf**4/(G*tf.loc[v].M*a0))
        print(len(q),'inferred plateau/flat log median mean sd',q.median(),q.mean(),q.std(),'plateau offset',ref.mean(),ref.std())
    df=pd.concat([df,roots,pd.read_csv('fits.csv')],ignore_index=True)
    s=df.assign(rms=np.sqrt(df.sse/df.N),trms=np.sqrt(df.testsse/df.nt.replace(0,np.nan)))
    s=s[s.tag.isin('twofixedTan freeTan massTan massSin twofixedSin twoTan twoimagefixedTan ISO NFW Newton narrow projected Hlabel U0'.split())]
    for y in [s,s[s.name.map(r.keep)],s[s.name.map(r.method)!=1],s[~s.name.isin(pilot)]]:
        us=y.groupby('tag').agg({'N':'sum','chi':'sum','sse':'sum','nt':'sum','test':'sum','testsse':'sum','rms':'median','trms':'median'})
        us['all']=sqrt(us.sse/us.N);us['outer']=sqrt(us.testsse/us.nt)
        print(us.drop(columns=['sse','testsse']).round(2).to_string())
    for alt in ['narrow','massTan','twofixedSin','freeTan','projected','Hlabel','U0','NFW','ISO']:
        bootstrap(df,'test','twofixedTan',alt);bootstrap(df,'testsse','twofixedTan',alt)
    for alt in ['twofixedTan','projected','Hlabel']:
        s=df[df.tag==alt];print(alt,'largest three outer chi shares',s.nlargest(3,'test').test.sum()/s.test.sum())
if __name__=='__main__':run()
