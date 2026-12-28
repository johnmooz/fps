"""Les soldats : corps et vêtements MakeHuman (CC0) + équipement moulé sur le corps. python3 soldat.py -> ../jeu/modeles/soldat.*"""
import json,gzip,math,numpy as np,cv2
from forme import Forme
MH='/home/claude/makehumancommunity/mpfb2/src/mpfb/data/';CL='/tmp/t/src/mhd/package/public/data/'
P=math.pi;V=[];VT=[];FA={};g=None
for l in open(MH+'3dobjs/base.obj'):
    a=l.split()
    if not a: continue
    if a[0]=='v': V.append([float(x) for x in a[1:4]])
    elif a[0]=='vt': VT.append([float(x) for x in a[1:3]])
    elif a[0]=='g': g=a[1]
    elif a[0]=='f': FA.setdefault(g,[]).append([[int(y)-1 for y in x.split('/')[:2]] for x in a[1:]])
V=np.array(V);VT=np.array(VT)
def cible(n,k):
    for l in gzip.open(MH+'targets/macrodetails/'+n+'.target.gz','rt'):
        a=l.split()
        if len(a)==4 and a[0][0]!='#': V[int(a[0])]+=k*np.array([float(x) for x in a[1:]])
cible('caucasian-male-young',1);cible('universal-male-young-averagemuscle-averageweight',.45);cible('universal-male-young-maxmuscle-averageweight',.55)
sol=V[:13380,1].min();S=lambda p:np.c_[-p[:,0],p[:,1]-sol,-p[:,2]]*.1
B=S(V);H=B[:13380,1].max();ech=1.80/H;B*=ech;print('taille',H)
rig=json.load(open(MH+'rigs/standard/rig.mixamo.json'))['bones'];W_=json.load(open(MH+'rigs/standard/weights.mixamo.json'))['weights'];sh=lambda n:n.replace('mixamorig:','')

def pt(b):
    if b['strategy']=='MEAN': return B[b['vertex_indices']].mean(0)
    if b['strategy']=='VERTEX': return B[b['vertex_index']]
    if b['strategy']=='CUBE': return B[sorted({v for q in FA[b['cube_name']] for v,_ in q})].mean(0)
    if b['strategy']=='XYZ': return np.array([B[b['vertex_indices'][k]][k] for k in range(3)])
    raise KeyError(b['strategy'])
OS=[sh(n) for n in rig];J={sh(n):pt(b['head']) for n,b in rig.items()};QU={sh(n):pt(b['tail']) for n,b in rig.items()};PA={sh(n):sh(b['parent']) for n,b in rig.items()}
W=np.zeros((len(B),len(OS)))
for n,l in W_.items():
    for i,w in l: W[int(i),OS.index(sh(n))]=w
W/=W.sum(1,keepdims=True)+1e-9;ix={n:i for i,n in enumerate(OS)}
# --- doigts repliés sur la poignée
def rot(a,t): a=a/np.linalg.norm(a);K=np.array([[0,-a[2],a[1]],[a[2],0,-a[0]],[-a[1],a[0],0]]);return np.eye(3)+math.sin(t)*K+(1-math.cos(t))*K@K
MAIN={}
for c in('Left','Right'):
    h=c+'Hand';j=lambda d,k:J[f'{h}{d}{k}'];dm=j('Middle',2)-J[h];dm/=np.linalg.norm(dm);tr=j('Index',1)-j('Pinky',1);pn=np.cross(dm,tr);pn/=np.linalg.norm(pn);int_=np.array([-np.sign(J[h][0]),-.6,0]);pn*=np.sign(pn@int_);MAIN[c]=dict(d=dm,p=pn)
    M={h:(np.eye(3),np.zeros(3))};ang=dict(Index=(14,28,18) if c=='Right' else (52,62,36),Middle=(58,68,40),Ring=(60,70,42),Pinky=(62,70,42),Thumb=(16,26,24))
    out=B.copy();Tm={}
    for d,A in ang.items():
        R=np.eye(3);t=np.zeros(3)
        for k in(1,2,3):
            b=f'{h}{d}{k}';o=J[b];f=(QU[b]-o);f/=np.linalg.norm(f);ax=np.cross(f,pn) if d!='Thumb' else np.cross(f,(pn+dm*.4));r=rot(ax,math.radians(A[k-1]));R2=R@r;t=R@(o-r@o)+t;R=R2;Tm[b]=(R,t)
    q=np.zeros_like(B);w=0
    fi=[b for b in Tm];wf=W[:,[ix[b] for b in fi]];tot=wf.sum(1);m=tot>1e-4
    for k,b in enumerate(fi): R,t=Tm[b];q[m]+=wf[m,k:k+1]*(B[m]@R.T+t)
    q[m]+=(1-tot[m,None])*B[m];B[m]=q[m];W[:,ix[h]]+=tot;W[:,[ix[b] for b in fi]]=0
GO=[n for n in OS if not any(x in n for x in('Thumb','Index','Middle','Ring','Pinky'))];order=[];
def add(n):
    if n in order: return
    if PA[n]: add(PA[n])
    order.append(n)
for n in GO: add(n)
Wg=np.stack([W[:,ix[n]] for n in order],1);oi={n:i for i,n in enumerate(order)}
# --- assemblage
class Mesh:
    def __init__(s): s.p=[];s.u=[];s.w=[];s.f=[];s.n=0
    def add(s,p,u,w,f): s.p.append(p);s.u.append(u);s.w.append(w);s.f.append(np.array(f)+s.n);s.n+=len(p)
def cell(x,y,w,h): return np.array([x,y,w,h])/2048
C=dict(tenue=cell(0,0,1024,1024),peau=cell(1024,0,1024,1024),botte=cell(0,1024,512,512),gilet=cell(512,1024,512,512),casque=cell(1024,1024,512,512),noir=cell(1536,1024,256,256),verre=cell(1792,1024,256,256),sangle=cell(1536,1280,256,256),rouge=cell(1792,1280,256,256),oeil=cell(0,1536,256,256),gris=cell(256,1536,256,256))
def uc(u,c): c=C[c];return np.c_[c[0]+np.clip(u[:,0],.004,.996)*c[2],c[1]+(1-np.clip(u[:,1],.004,.996))*c[3]]
def mhmesh(faces,cel,filt=None):
    key={};p=[];u=[];w=[];f=[]
    for q in faces:
        if filt and not filt([a[0] for a in q]): continue
        r=[]
        for v,t in q:
            k=(v,t)
            if k not in key: key[k]=len(p);p.append(B[v]);u.append(VT[t]);w.append(Wg[v])
            r.append(key[k])
        f+=[[r[0],r[1],r[2]],[r[0],r[2],r[3]]] if len(r)==4 else [r]
    return np.array(p),uc(np.array(u),cel),np.array(w),f
def vetement(n):
    d=json.load(open(f'{CL}proxies/clothes/{n}/{n}.json'));R=np.array(d['ref_vIdxs']).reshape(-1,3).astype(int);w=np.array(d['weights'],float).reshape(-1,3);o=np.array(d['offsets'],float).reshape(-1,3);raw=lambda:V[R]
    p=(V[R]*w[:,:,None]).sum(1)+o;p=S(p)*ech;wg=(Wg[R]*w[:,:,None]).sum(1);wg=np.clip(wg,0,None);wg/=wg.sum(1,keepdims=True);uv=np.array(d['uvs'][0]).reshape(-1,2);F=d['faces'];i=0;key={};P2=[];U=[];Wt=[];f=[]
    while i<len(F):
        t=F[i];i+=1;n_=4 if t&1 else 3;v=F[i:i+n_];i+=n_
        if t&2: i+=1
        if t&4: i+=1
        a=None
        if t&8: a=F[i:i+n_];i+=n_
        if t&16: i+=1
        if t&32: i+=n_
        if t&64: i+=1
        if t&128: i+=n_
        r=[]
        for x,y in zip(v,a):
            k=(x,y)
            if k not in key: key[k]=len(P2);P2.append(p[x]);U.append(uv[y]);Wt.append(wg[x])
            r.append(key[k])
        f+=[[r[0],r[1],r[2]],[r[0],r[2],r[3]]] if n_==4 else [r]
    return np.array(P2),np.array(U),np.array(Wt),f
def rigide(f,os_,ce):
    """pièces Forme -> cellules ; ce : dict mat->cellule"""
    r=[]
    for m,(p,n,u,i) in f.maille().items():
        w=np.zeros((len(p),len(order)));w[:,oi[os_]]=1;lo,hi=u.min(0),u.max(0);k=max(hi-lo);r.append((p,uc((u-lo)/(k+1e-9),ce.get(m,m)),w,i.reshape(-1,3)))
    return r
body=FA['body'];dom=np.argmax(Wg,1);tete=B[:13380][(dom[:13380]==oi['Head'])];hc=np.array([0,(tete[:,1].max()+J['Head'][1])/2+.012,(tete[:,2].max()+tete[:,2].min())/2]);yeux=B[[f[0][0] for f in FA['helper-l-eye']]].mean(0);yeuxR=B[[f[0][0] for f in FA['helper-r-eye']]].mean(0);print('yeux',yeux,'centre',hc)
def rayon_t(d):
    v=tete-hc;L=v@d;q=np.linalg.norm(v-np.outer(L,d),axis=1);k=(q<.035)&(L>0);return L[k].max() if k.any() else .1
def coque(haut,marge,mt,n=40,m=14,ep=.011):
    """coque autour du crâne ; haut(phi)=angle limite"""
    P1=[];U=[]
    for j in range(m+1):
        for i in range(n+1):
            ph=i/n*2*P;th=haut(ph)*j/m;d=np.array([math.sin(th)*math.sin(ph),math.cos(th),-math.sin(th)*math.cos(ph)]);P1.append(d);U.append((.5+.48*th/2.1*math.sin(ph),.5+.48*th/2.1*math.cos(ph)))
    D=np.array(P1);R=np.array([rayon_t(d) for d in D]).reshape(m+1,n+1)
    for _ in range(6): R[:,1:-1]=(R[:,:-2]+R[:,2:]+2*R[:,1:-1])/4;R[:,0]=R[:,-1]=(R[:,1]+R[:,-2])/2;R[1:-1]=(R[:-2]+R[2:]+2*R[1:-1])/4;R[0]=R[0].mean()
    e=hc+D*(R.reshape(-1,1)+marge+ep);inn=hc+D*(R.reshape(-1,1)+marge);f=[];w=n+1
    for j in range(m):
        for i in range(n): a=j*w+i;f+=[[a,a+1,a+w+1],[a,a+w+1,a+w]]
    k=len(e);p=np.r_[e,inn[-w:],e[-w:]];U=np.array(U);u=np.r_[U,U[-w:],U[-w:]]
    for i in range(n): f+=[[k+w+i,k+w+i+1,k+i+1],[k+w+i,k+i+1,k+i]]
    wt=np.zeros((len(p),len(order)));wt[:,oi['Head']]=1;return p,uc(u,mt),wt,f,R
def bande(y0,y1,marge,os_,ce,ny=2,n=36,ep=.02):
    """ceinture moulée autour du corps"""
    b=B[:13380];tor=np.isin(dom[:13380],[oi[x] for x in('Hips','Spine','Spine1','Spine2','LeftUpLeg','RightUpLeg')]);c=np.array([0,0,b[tor&(abs(b[:,1]-(y0+y1)/2)<.05)][:,2].mean()]);p=[];u=[];f=[]
    for j in range(ny+1):
        y=y0+(y1-y0)*j/ny;q=b[tor&(abs(b[:,1]-y)<.025)]-c;R=[]
        for i in range(n+1): a=i/n*2*P;d=np.array([math.sin(a),0,-math.cos(a)]);L=q@d;s=np.linalg.norm(np.c_[q[:,0]-L*d[0],q[:,2]-L*d[2]],axis=1);k=(s<.04)&(L>0);R.append(L[k].max() if k.any() else .14)
        R=np.array(R)
        for _ in range(3): R=(np.roll(R[:-1],1)+np.roll(R[:-1],-1)+2*R[:-1])/4;R=np.r_[R,R[0]]
        for i in range(n+1): a=i/n*2*P;d=np.array([math.sin(a),0,-math.cos(a)]);p.append(c+d*(R[i]+marge)+[0,y,0]);u.append((i/n*4%1 if i<n else 1,j/ny))
    w=n+1
    for j in range(ny):
        for i in range(n): a=j*w+i;f+=[[a,a+w,a+w+1],[a,a+w+1,a+1]]
    p=np.array(p);k=len(p);inn=p.copy();cc=p.mean(0);inn[:,[0,2]]=cc[[0,2]]+(p[:,[0,2]]-cc[[0,2]])*.86;pp=np.r_[p,inn]
    for i in range(n): f+=[[ny*w+i,k+ny*w+i,k+ny*w+i+1],[ny*w+i,k+ny*w+i+1,ny*w+i+1],[i,i+1,k+i+1],[i,k+i+1,k+i]]
    wt=np.zeros((len(pp),len(order)));wt[:,oi[os_]]=1;return pp,uc(np.r_[u,u],ce),wt,f
def surface(a,y,marge=.03):
    b=B[:13380];tor=np.isin(dom[:13380],[oi[x] for x in('Hips','Spine','Spine1','Spine2')]);q=b[tor&(abs(b[:,1]-y)<.03)];d=np.array([math.sin(a),0,-math.cos(a)]);c=np.array([0,0,q[:,2].mean()]);r=(q-c)@d;s=abs((q-c)@np.array([math.cos(a),0,math.sin(a)]));k=(s<.05)&(r>0);return c*[1,0,1]+d*(r[k].max()+marge)+[0,y,0]
def soldat(eq):
    M=Mesh();hd=lambda v:all(Wg[x,oi['Head']]+Wg[x,oi['Neck']]>.5 or(Wg[x,oi['LeftHand']]+Wg[x,oi['RightHand']]>.35) for x in v);M.add(*mhmesh(body,'peau',hd))
    for c in 'lr':
        fs=FA[f'helper-{c}-eye'];p,u,w,f=mhmesh(fs,'oeil');ce=p.mean(0);r=np.abs(p-ce).max();q=(p-ce)/r;u=uc(np.c_[.5+q[:,0]*.49,.5+q[:,1]*.49],'oeil');w=np.zeros_like(w);w[:,oi['Head']]=1;M.add(p,u,w,f)
    p,u,w,f=vetement('male_casualsuit05');M.add(p,uc(u,'tenue'),w,f);M.tenue=(p,u,f);p,u,w,f=vetement('shoes01');M.add(p,uc(u,'botte'),w,f)
    # gilet pare-balles moulé sur le torse
    y0,y1=J['Spine'][1]+.02,J['Neck'][1]-.015;tw=Wg[:,[oi['Spine'],oi['Spine1'],oi['Spine2'],oi['Neck'],oi['LeftShoulder'],oi['RightShoulder'],oi['Hips']]].sum(1);bras=Wg[:,[oi['LeftArm'],oi['RightArm']]].sum(1)
    ok=lambda v:all(tw[x]>.55 and bras[x]<.42 and y0<B[x,1]<y1 and abs(B[x,0])<(.168 if B[x,1]>J['LeftArm'][1]-.10 else .30) and not(B[x,1]>J['Neck'][1]-.075 and abs(B[x,0])<.062) for x in v)
    p,u,w,f=mhmesh(body,'gilet',ok);f=np.array(f);
    ky={tuple(np.round(q,6)):i for i,q in enumerate(p)};re=np.array([ky[tuple(np.round(q,6))] for q in p]);uq,inv=np.unique(re,return_inverse=True);p=p[uq];w=w[uq];f=inv[f];nb=[set() for _ in p]
    for a,b,c in f: nb[a]|={b,c};nb[b]|={a,c};nb[c]|={a,b}
    ed={}
    for t in f:
        for a,b in((t[0],t[1]),(t[1],t[2]),(t[2],t[0])): ed[(a,b)]=1
    bord=[(a,b) for a,b in ed if(b,a) not in ed]
    fn=np.cross(p[f[:,1]]-p[f[:,0]],p[f[:,2]]-p[f[:,0]]);vn=np.zeros_like(p);[np.add.at(vn,f[:,k],fn) for k in range(3)];vn/=np.linalg.norm(vn,axis=1,keepdims=True)+1e-9
    q=p+vn*.040
    for _ in range(10): q=np.array([q[i]*.5+np.mean([q[j] for j in nb[i]],0)*.5 for i in range(len(q))])
    q+=vn*.006;an=np.arctan2(q[:,0],-q[:,2]);uu=np.c_[(an/(2*P)+.5)*2%1.0001,(q[:,1]-y0)/(y1-y0)];uu[:,0]=np.where(np.abs(an)<P/2,(q[:,0]+.22)/.44,(.22-q[:,0])/.44);k=len(q);bv=sorted({a for e in bord for a in e});bi={a:i for i,a in enumerate(bv)};inn=p[bv]+vn[bv]*.006;pp=np.r_[q,q[bv],inn];ff=list(map(list,f))
    for a,b in bord: ff+=[[k+bi[b],k+bi[a],k+len(bv)+bi[a]],[k+bi[b],k+len(bv)+bi[a],k+len(bv)+bi[b]]]
    M.add(pp,uc(np.r_[uu,uu[bv],uu[bv]],'gilet'),np.r_[w,w[bv],w[bv]],ff)
    E={'a':'gilet','b':'noir','c':'sangle','r':'rouge','h':'casque','v':'verre','g':'gris'}
    def pr(os_,fn):
        f=Forme();fn(f)
        for x in rigide(f,os_,E): M.add(*x)
    ys=J['Spine1'][1]
    def poches(f):
        for a in(-.42,0,.42): q=surface(a,ys-.0,.062);f.boite('a',q,(.076,.15,.036),.008,(0,-a,0),2);f.boite('a',q+[math.sin(a)*.008,.066,-math.cos(a)*.008],(.08,.034,.042),.008,(0,-a,0),2);f.boite('b',q+[math.sin(a)*.024,.04,-math.cos(a)*.024],(.022,.05,.006),.002,(0,-a,0))
        q=surface(-1.25,ys,.055);f.boite('a',q,(.09,.13,.05),.012,(0,1.25,0),2);q=surface(1.25,ys,.055);f.boite('a',q,(.09,.13,.05),.012,(0,-1.25,0),2)
    pr('Spine1',poches)
    def dos(f):
        q=surface(P,J['Spine2'][1]-.05,.085);f.boite('a',q,(.27,.33,.10),.03,(.05,0,0),3);f.boite('a',q+[0,-.06,.06],(.20,.17,.05),.02,(.05,0,0),2);[f.boite('b',q+[x,.0,.055],(.022,.33,.012),.003,(.05,0,0)) for x in(-.10,.10)];q=surface(-.62,J['Spine2'][1]+.03,.05);f.boite('b',q,(.05,.10,.032),.006,(0,.62,0));f.cyl('b',q+[.012,.13,0],.004,.17,n=6);q=surface(.5,J['Spine2'][1]+.05,.05);f.boite('r' if eq else 'g',q,(.075,.04,.006),.002,(0,-.5,0))
    pr('Spine2',dos);yh=J['Hips'][1]+.055;M.add(*bande(yh-.026,yh+.026,.036,'Hips','sangle'))
    def cein(f):
        f.boite('g',surface(0,yh,.042),(.06,.046,.014),.004)
        for a in(.75,-.75,1.35,2.2,-2.2): q=surface(a,yh-.035,.055);f.boite('a',q,(.085,.11,.05),.012,(0,-a,0),2);f.boite('a',q+[0,.045,0],(.09,.03,.056),.010,(0,-a,0),2)
    pr('Hips',cein)
    k=J['RightUpLeg']+(J['RightLeg']-J['RightUpLeg'])*.30;sx=np.sign(k[0])
    pr('RightUpLeg',lambda f:(f.boite('b',k+[sx*.105,0,0],(.04,.20,.085),.012,seg=2),f.boite('b',k+[sx*.125,.10,-.005],(.028,.09,.04),.008,(.25,0,0),2)))
    for c in('Left','Right'):
        g_=J[c+'Leg'];pr(c+'Leg',lambda f:(f.sph('b',g_+[0,.0,-.062],.062,16,(1,1.25,.62)),f.boite('b',g_+[0,.012,-.098],(.05,.07,.016),.007,seg=2)))
        a=J[c+'Arm'];b=J[c+'ForeArm'];m=a+(b-a)*.30;pr(c+'Arm',lambda f:f.boite('r' if eq else 'g',m+np.array([np.sign(a[0])*.058,.02,0]),(.012,.075,.075),.004,(0,0,np.sign(a[0])*.75)))
    if eq==0:
        p,u,w,f,R=coque(lambda ph:1.24+.42*(1-math.cos(ph))/2+.34*math.sin(ph)**2,.012,'casque',48,16);M.add(p,u,w,f);top=hc+[0,.10,0]
        def acc(f):
            r=rayon_t(np.array([0,.35,-.94]));fr=hc+np.array([0,.35,-.94])*(r+.03);f.boite('b',fr,(.042,.05,.018),.005,(-.36,0,0));
            for s in(-1,1): d=np.array([s*.95,.12,.0]);r=rayon_t(d/np.linalg.norm(d));f.boite('b',hc+d*(r+.030),(.012,.03,.12),.004,(0,0,-s*.12));f.cyl('b',hc+[s*(r+.024),-.035,.012],.036,.03,'x',18,b=.006);f.barre('c',hc+[s*(r+.012),-.06,-.01],hc+[s*.052,-.135,-.052],.0055,6)
            f.barre('c',hc+[-.052,-.135,-.052],hc+[.052,-.135,-.052],.0075,8)
            # lunettes relevées
            n=16;pts=[]
            for i in range(n+1): a=-1.05+2.1*i/n;d=np.array([math.sin(a),.62,-math.cos(a)]);d/=np.linalg.norm(d);pts.append(hc+d*(rayon_t(d)+.040))
            for a,b in zip(pts,pts[1:]): f.barre('c',a,b,.014,8)
            for s in(-1,1): d=np.array([s*.30,.62,-.92]);d/=np.linalg.norm(d);c=hc+d*(rayon_t(d)+.048);f.boite('b',c,(.082,.058,.030),.014,(-.60,-s*.30,0),3);f.boite('v',c+d*.012,(.068,.045,.016),.010,(-.60,-s*.30,0),2)
        pr('Head',acc)
    else:
        def acc(f):
            m=(yeux+yeuxR)/2;ym=m[1]
            f.boite('b',[0,ym+.002,m[2]-.014],(.158,.066,.040),.018,seg=3);f.boite('v',[0,ym+.003,m[2]-.030],(.138,.050,.018),.010,seg=3);n=22;pts=[]
            for i in range(n+1): a=.95+(2*P-1.9)*i/n;d=np.array([math.sin(a),(ym-hc[1])/.095,-math.cos(a)]);d/=np.linalg.norm(d);pts.append(hc+d*(rayon_t(d)+.006))
            for a,b in zip(pts,pts[1:]): f.barre('c',a,b,.011,8)
            for s in(-1,1): d=np.array([s,-.10,.12]);d/=np.linalg.norm(d);r=rayon_t(d);f.cyl('b',hc+d*(r+.016),.038,.034,'x',20,b=.008)
            pts=[]
            for i in range(13): a=-1.45+2.9*i/12;d=np.array([math.sin(a),math.cos(a),.10]);d/=np.linalg.norm(d);pts.append(hc+d*(rayon_t(d)+.012))
            for a,b in zip(pts,pts[1:]): f.barre('b',a,b,.007,6)
            f.barre('b',hc+[-.085,-.04,-.02],hc+[-.045,-.10,-.095],.0035,6);f.sph('b',hc+[-.043,-.102,-.098],.010,8)
        pr('Head',acc);M.add(*bande_cou(J,B,dom))
    p=np.concatenate(M.p);u=np.concatenate(M.u);w=np.concatenate(M.w);f=np.concatenate(M.f);M.pos=p
    return M,p,u,w,f
def bande_cou(J,B,dom):
    """foulard autour du cou"""
    n,m=30,8;c=J['Neck']*.5+J['Head']*.5;c[1]=J['Neck'][1]+.03;p=[];u=[];f=[];r=np.random.RandomState(2)
    for i in range(n+1):
        a=i/n*2*P
        for j in range(m+1): b=j/m*2*P;R=.083+.010*math.sin(a*3+1)+.006*math.sin(a*7);t=.030+.006*math.sin(a*5+b*2);p.append(c+[math.sin(a)*(R+t*math.cos(b)),t*1.35*math.sin(b)+.012*math.sin(a*2)-.02*(math.cos(a)>.3)*math.cos(a),-math.cos(a)*(R*1.06+t*math.cos(b))]);u.append((i/n*3%1,j/m))
    w=m+1
    for i in range(n):
        for j in range(m): a=i*w+j;f+=[[a,a+w,a+w+1],[a,a+w+1,a+1]]
    p=np.array(p);wt=np.zeros((len(p),len(order)));wt[:,oi['Neck']]=.6;wt[:,oi['Spine2']]=.4;return p,uc(np.array(u),'rouge'),wt,f
# --- camouflage calculé dans l'espace du corps
def bruit3(p,s,seed):
    r=np.random.RandomState(seed).rand(32,32,32);q=p*s+seed*3.7;i=np.floor(q).astype(int);f=q-i;f=f*f*(3-2*f);o=0
    for a in(0,1):
        for b in(0,1):
            for c in(0,1): o=o+r[(i[:,0]+a)&31,(i[:,1]+b)&31,(i[:,2]+c)&31]*np.where(a,f[:,0],1-f[:,0])*np.where(b,f[:,1],1-f[:,1])*np.where(c,f[:,2],1-f[:,2])
    return o
def camo(p,pal):
    c=np.tile(np.array(pal[0],float),(len(p),1));q=p.copy();q[:,1]*=1.7
    for k,(s,t) in enumerate(((9,.50),(12,.57),(17,.64)),1):
        n=bruit3(q,s,k)*.68+bruit3(q,s*2.6,k+5)*.24+bruit3(q,s*6,k+9)*.08;c[n>t]=pal[k]
    return c
def raster(p,uv,f,N):
    im=np.full((N,N,3),np.nan,'f4');q=np.c_[uv[:,0]*N,(1-uv[:,1])*N]
    for t in f:
        a,b,c=q[t];x0,y0=np.floor(np.minimum(np.minimum(a,b),c)-1).astype(int);x1,y1=np.ceil(np.maximum(np.maximum(a,b),c)+1).astype(int);x0,y0=max(x0,0),max(y0,0);x1,y1=min(x1,N),min(y1,N)
        if x1<=x0 or y1<=y0: continue
        X,Y=np.meshgrid(np.arange(x0,x1)+.5,np.arange(y0,y1)+.5);d=(b[0]-a[0])*(c[1]-a[1])-(c[0]-a[0])*(b[1]-a[1])
        if abs(d)<1e-9: continue
        w1=((X-a[0])*(c[1]-a[1])-(c[0]-a[0])*(Y-a[1]))/d;w2=((b[0]-a[0])*(Y-a[1])-(X-a[0])*(b[1]-a[1]))/d;w0=1-w1-w2;k=(w0>-.12)&(w1>-.12)&(w2>-.12);v=w0[...,None]*p[t[0]]+w1[...,None]*p[t[1]]+w2[...,None]*p[t[2]];im[y0:y1,x0:x1][k]=v[k]
    return im
def toile(N,seed,amp=10,pas=3):
    r=np.random.RandomState(seed);y,x=np.mgrid[:N,:N];t=(((x//pas+y//pas)%2)*amp-amp/2).astype('f4');return t+cv2.GaussianBlur(r.randn(N,N).astype('f4'),(0,0),1)*amp*.6+cv2.resize(r.randn(24,24).astype('f4'),(N,N),interpolation=cv2.INTER_CUBIC)*amp*.5
PAL=[[(86,84,58),(58,66,42),(112,98,68),(36,38,28)],[(44,45,49),(30,31,34),(62,62,66),(18,18,20)]]
GI=[(84,80,56),(30,31,33)];BO=[(92,70,46),(26,24,23)]
def atlas(eq,M):
    A=np.zeros((2048,2048,3),'f4');N=np.zeros((2048,2048,3),'f4');N[...,0:2]=128;N[...,2]=205;d=CL+'proxies/clothes/'
    def pose(c,im,n=None,r=None):
        x,y,w,h=(C[c]*2048).astype(int);A[y:y+h,x:x+w]=im if np.ndim(im)==3 else np.array(im)
        if n is not None: N[y:y+h,x:x+w,:2]=n
        if r is not None: N[y:y+h,x:x+w,2]=r
    rd=lambda f,n:cv2.resize(cv2.imread(f)[:,:,::-1].astype('f4'),(n,n),interpolation=cv2.INTER_CUBIC)
    p,u,f=M.tenue;po=raster(p,u,f,1024);ok=~np.isnan(po[...,0]);T=np.zeros((1024,1024,3),'f4');T[ok]=camo(po[ok].astype(float),PAL[eq]);src=rd(d+'male_casualsuit05/textures/male_casualsuit05_diffuse.png',1024).mean(2);ao=rd(d+'male_casualsuit05/textures/male_casualsuit05_ao.png',1024).mean(2)/255
    hp=src-cv2.GaussianBlur(src,(0,0),14);y=np.mgrid[:1024,:1024][0];hp*=np.where(y>570,.55,1.5);k=(1+np.clip(hp,-45,45)/95)*(.35+.65*ao)
    sale=np.zeros((1024,1024),'f4');sale[ok]=bruit3(po[ok].astype(float),7,21)*.6+bruit3(po[ok].astype(float),22,23)*.4;bas=np.zeros((1024,1024),'f4');bas[ok]=np.clip((.42-po[ok][:,1])/.42,0,1);T=T*k[...,None]*(1.06-.28*sale[...,None]);T=T*(1-.45*bas[...,None])+np.array([104,88,64])*.45*bas[...,None];T+=toile(1024,3,7,2)[...,None]
    m=ok.astype('u1');T8=cv2.inpaint(np.clip(T,0,255).astype('u1'),(cv2.dilate(m,np.ones((9,9)))-m).astype('u1'),3,cv2.INPAINT_TELEA);nn=rd(d+'male_casualsuit05/textures/male_casualsuit05_normal.png',1024)
    pose('tenue',T8.astype('f4'),nn[...,:2],222)
    s=rd(CL+'skins/young_caucasian_male/textures/young_lightskinned_male_diffuse.png',1024);s=np.clip(s*(.92 if eq==0 else .92),0,255);ps=np.full((1024,1024,3),np.nan,'f4');bp,bu,_,bf=mhmesh(body,'peau');vt=np.c_[(bu[:,0]-C['peau'][0])/C['peau'][2],1-(bu[:,1]-C['peau'][1])/C['peau'][3]];ps=raster(bp,vt,bf,1024);o2=~np.isnan(ps[...,0]);X=np.where(o2[...,None],ps,0);g=(np.abs(X[...,0])>abs(J['LeftForeArm'][0]))|((X[...,1]<1.2)&(np.abs(X[...,0])>.25))
    gant=np.array((52,46,36) if eq==0 else (24,24,26),'f4')+toile(1024,8,9,3)[...,None];fl=lambda k:cv2.GaussianBlur((k&o2).astype('f4'),(0,0),1.2)[...,None];s=s*(1-fl(g))+gant*fl(g)
    if eq==1: ym=(yeux[1]);cag=(X[...,1]>1.2)&~((np.abs(X[...,1]-ym)<.022)&(np.abs(X[...,0])<.062)&(X[...,2]<hc[2]-.03));s=s*(1-fl(cag))+(np.array([25,25,27])+toile(1024,9,8,3)[...,None])*fl(cag)
    else: bar=(X[...,1]<yeux[1]-.052)&(X[...,1]>1.5)&(X[...,2]<hc[2]-.02);s*=1-fl(bar)*.22;fa=(X[...,1]>1.45)&(np.abs(X[...,0])<.09);s=s*(1-.12*fl(fa))
    pose('peau',np.clip(s,0,255),None,np.where(g&o2,215,150))
    b=rd(d+'shoes01/textures/shoes01_diffuse.png',512).mean(2,keepdims=True);pose('botte',b/b.mean()*np.array(BO[eq])*1.0,rd(d+'shoes01/textures/shoes01_normal.png',512)[...,:2],165)
    # gilet à sangles
    h=np.zeros((512,512),'f4');G=np.ones((512,512,3),'f4')*np.array(GI[eq])
    for y in range(30,512,46): h[y:y+20]=1;G[y:y+20]*=1.13;G[y-2:y]*=.6;G[y+20:y+23]*=.55;[h.__setitem__((slice(y,y+20),slice(x,x+3)),.2) or G.__setitem__((slice(y,y+20),slice(x,x+3)),G[y:y+20,x:x+3]*.7) for x in range(14,512,38)]
    G+=toile(512,4,9,2)[...,None];hb=(cv2.GaussianBlur(h,(0,0),1.3)+toile(512,4,.06,2)).astype('f4');gx=cv2.Sobel(hb,cv2.CV_32F,1,0,ksize=3);gy=cv2.Sobel(hb,cv2.CV_32F,0,1,ksize=3);pose('gilet',np.clip(G,0,255),np.clip(np.stack([128-gx*46,128+gy*46],2),20,236),225)
    y,x=np.mgrid[:512,:512]/512.;q=np.c_[(x.ravel()-.5)*.5,(y.ravel()-.5)*.3+1.7,np.zeros(512*512)];K=camo(q,PAL[eq]).reshape(512,512,3).astype('f4');cv2.circle(K,(256,256),70,[float(c*.8) for c in PAL[eq][0]],2);K+=toile(512,6,8,2)[...,None];pose('casque',np.clip(K,0,255),None,215)
    pose('noir',np.array([26,27,29])+toile(256,7,5,2)[...,None],None,140);yy=np.mgrid[:256,:256][0]/256;pose('verre',np.stack([18+34*(1-yy),24+40*(1-yy),30+46*(1-yy)],2) if eq==0 else np.stack([60*(1-yy)+14,24*(1-yy)+8,10+0*yy],2),None,18)
    pose('sangle',np.array(GI[eq])*.62+toile(256,12,12,4)[...,None],None,225);pose('rouge',(np.array([134,28,24]) if eq else np.array([70,78,60]))+toile(256,13,16,5)[...,None],None,230);pose('gris',np.array([88,96,104] if eq==0 else [80,82,86])+toile(256,14,6,3)[...,None],None,120)
    e=np.full((256,256,3),205,'f4');cv2.circle(e,(128,128),46,(70,58,44),-1);cv2.circle(e,(128,128),46,(30,24,20),4);cv2.circle(e,(128,128),20,(8,8,8),-1);cv2.circle(e,(112,112),7,(255,255,255),-1);pose('oeil',e,None,40)
    cv2.imwrite(f'../jeu/modeles/soldat{eq}_c.webp',np.clip(A,0,255).astype('u1')[:,:,::-1],[cv2.IMWRITE_WEBP_QUALITY,86])
    if eq==0: cv2.imwrite('../jeu/modeles/soldat_n.webp',np.clip(N,0,255).astype('u1')[:,:,::-1],[cv2.IMWRITE_WEBP_QUALITY,86])
Bi=bytearray();out=dict(os=[[n,oi.get(PA[n],-1),*[round(float(x),5) for x in J[n]]] for n in order],main={c:{k:[round(float(x),4) for x in v] for k,v in d.items()} for c,d in MAIN.items()},eq=[])
def bloc(a):
    o=len(Bi);Bi.extend(a.tobytes());Bi.extend(b'\0'*(-len(Bi)%4));return o
for eq in(0,1):
    M,p,u,w,f=soldat(eq);atlas(eq,M);f=f.astype(int)
    fn=np.cross(p[f[:,1]]-p[f[:,0]],p[f[:,2]]-p[f[:,0]]);ky={};re=np.array([ky.setdefault((tuple(np.round(q,5)),int(b.argmax())),i) for i,(q,b) in enumerate(zip(p,w))]);vn=np.zeros_like(p);[np.add.at(vn,re[f[:,k]],fn) for k in range(3)];vn=vn[re];
    # angles vifs : on sépare les pièces rigides
    fu=fn/(np.linalg.norm(fn,axis=1,keepdims=True)+1e-12);P2,U2,W2,N2,F2=[],[],[],[],[];cache={}
    vn/=np.linalg.norm(vn,axis=1,keepdims=True)+1e-9;adj=[[] for _ in p]
    for i,t in enumerate(f):
        for v in t: adj[re[v]].append(i)
    ar=np.linalg.norm(fn,axis=1)
    for i,t in enumerate(f):
        if ar[i]<1e-12: continue
        r=[]
        for v in t:
            l=adj[re[v]];n=vn[v]
            if (fu[l]@fu[i]).min()<.45: n=(fu[l]*ar[l][:,None]*(fu[l]@fu[i]>.6)[:,None]).sum(0);n/=np.linalg.norm(n)+1e-9
            k=(v,tuple(np.round(n,2)))
            if k not in cache: cache[k]=len(P2);P2.append(p[v]);U2.append(u[v]);W2.append(w[v]);N2.append(n)
            r.append(cache[k])
        F2.append(r)
    p,u,w,n,f=np.array(P2,'f4'),np.array(U2,'f4'),np.array(W2),np.array(N2),np.array(F2);top=np.argsort(-w,1)[:,:4];tw=np.take_along_axis(w,top,1);tw/=tw.sum(1,keepdims=True);tw=np.round(tw*255).astype(int);tw[:,0]+=255-tw.sum(1)
    br=w[:,[oi[x] for x in('LeftArm','RightArm','LeftForeArm','RightForeArm','LeftHand','RightHand')]].sum(1)>.5;hand=w[:,[oi['LeftArm'],oi['RightArm']]].sum(1)<.95;arm=br[f].all(1);fo=np.r_[f[arm],f[~arm]]
    def ecrit(p,n,u,top,tw,fo,na): return [len(p),int(fo.size),int(na),bloc(p.astype('f4')),bloc(np.c_[np.round(n*127),0*n[:,:1]].astype('i1')),bloc(u.astype('f4')),bloc(top.astype('u1')),bloc(tw.astype('u1')),bloc(fo.astype('u2').ravel())]
    L=[ecrit(p,n,u,top,tw,fo,arm.sum()*3)]
    # version allégée : décimation Blender, poids et textures conservés
    for ratio in(.30,.12):
        import bpy
        me=bpy.data.meshes.new('m');ky={};re=np.array([ky.setdefault(tuple(np.round(q,5)),len(ky)) for q in p]);pv=np.zeros((len(ky),3));pv[re]=p;vw=np.zeros((len(ky),len(order)));vw[re]=w
        ft=[tuple(int(re[v]) for v in t) for t in fo];keep=[i for i,t in enumerate(ft) if len(set(t))==3];seen=set();k2=[]
        for i in keep:
            z=tuple(sorted(ft[i]))
            if z not in seen: seen.add(z);k2.append(i)
        me.from_pydata([tuple(map(float,q)) for q in pv],[],[ft[i] for i in k2]);uvl=me.uv_layers.new(name='u');uvl.data.foreach_set('uv',np.array([u[v] for i in k2 for v in fo[i]],'f4').ravel());ob=bpy.data.objects.new('o',me);bpy.context.scene.collection.objects.link(ob)
        md=ob.modifiers.new('d','DECIMATE');md.ratio=ratio;md.use_collapse_triangulate=True;dg=bpy.context.evaluated_depsgraph_get();ev=ob.evaluated_get(dg).to_mesh();ev.calc_loop_triangles();q=np.zeros(len(ev.vertices)*3,'f4');ev.vertices.foreach_get('co',q);q=q.reshape(-1,3);uu=np.zeros(len(ev.loops)*2,'f4');ev.uv_layers[0].data.foreach_get('uv',uu);uu=uu.reshape(-1,2);cn=np.zeros(len(ev.loops)*3,'f4');[ev.polygons[i].__setattr__('use_smooth',True) for i in range(len(ev.polygons))]
        T=np.array([[(ev.loops[l].vertex_index,l) for l in t.loops] for t in ev.loop_triangles]);vi=T[...,0];li=T[...,1];fn=np.cross(q[vi[:,1]]-q[vi[:,0]],q[vi[:,2]]-q[vi[:,0]]);vn=np.zeros_like(q);[np.add.at(vn,vi[:,k],fn) for k in range(3)];vn/=np.linalg.norm(vn,axis=1,keepdims=True)+1e-9
        from mathutils.kdtree import KDTree
        kd=KDTree(len(pv));[kd.insert(x,i) for i,x in enumerate(pv)];kd.balance();ww=np.array([vw[kd.find(x)[1]] for x in q]);c={};P3,N3,U3,W3,F3=[],[],[],[],[]
        for t in T:
            r=[]
            for v,l in t:
                z=(v,tuple(np.round(uu[l],4)))
                if z not in c: c[z]=len(P3);P3.append(q[v]);N3.append(vn[v]);U3.append(uu[l]);W3.append(ww[v])
                r.append(c[z])
            F3.append(r)
        W3=np.array(W3);tp=np.argsort(-W3,1)[:,:4];t3=np.take_along_axis(W3,tp,1);t3/=t3.sum(1,keepdims=True);t3=np.round(t3*255).astype(int);t3[:,0]+=255-t3.sum(1);F3=np.array(F3);b3=W3[:,[oi[x] for x in('LeftArm','RightArm','LeftForeArm','RightForeArm','LeftHand','RightHand')]].sum(1)>.5;a3=b3[F3].all(1);F3=np.r_[F3[a3],F3[~a3]];L.append(ecrit(np.array(P3),np.array(N3),np.array(U3),tp,t3,F3,a3.sum()*3));bpy.data.objects.remove(ob);print('  allégé',len(P3),len(F3))
    out['eq'].append(L);print('équipe',eq,len(p),'sommets',len(f),'triangles')
open('../jeu/modeles/soldat.bin','wb').write(Bi);json.dump(out,open('../jeu/modeles/soldat.json','w'),separators=(',',':'));print(len(Bi)//1024,'Ko')
