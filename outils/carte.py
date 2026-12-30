"""Langage de construction des cartes : bâtiments, ouvertures, escaliers, échelles, accessoires, puis éclairage et export."""
import numpy as np,re,json,struct,math,subprocess,os,cv2
from materiaux import M,albedo
AC=np.load('/tmp/t/accessoires.npz');ALB=albedo();ACC={}
for k in AC.files:
    n,m,a=k.split('|');ACC.setdefault(n,{}).setdefault(m,{})[a]=AC[k]
BB={n:(np.min([d['p'].min(0) for d in o.values()],0),np.max([d['p'].max(0) for d in o.values()],0)) for n,o in ACC.items()}
EMI={'lampe':(9,7,4.6),'lampeF':(6,7,8),'neonR':(6,1,.5),'neonB':(.8,3,7),'ecranA':(.5,.9,1.4)}
OUV={'d':(1.06,0,2.15,'porte'),'D':(1.9,0,2.35,'porte2'),'o':(1.3,0,2.3,None),'O':(2.4,0,2.6,None),'g':(3.6,0,3.0,None),'w':(1.25,.95,1.2,'vitre'),'W':(2.3,.9,1.4,'vitre'),'f':(2.2,.06,2.4,'vitre'),'F':(3.4,.06,2.5,'vitre'),'s':(.95,1.65,.55,'vitre'),'v':(1.05,.9,1.4,'volets'),'b':(1.0,1.0,1.15,None),'B':(1.8,1.0,1.3,None)}
BOIS='pinG pinH arbreMort troncC souche bois charretteF puits tente cactus attache abreuvoir diligence kiosque'.split()
_t=lambda R,h=4:[(-R,0,-R,R,h,R)]
COL=dict(pinG=_t(.3,5),pinH=_t(.32,5),arbreMort=_t(.26,3),cactus=_t(.24,2.8),jardiniere=[(-.8,0,-.8,.8,.62,.8),(-.12,.6,-.12,.12,3,.12)],parasol=_t(.05,2),torche=[],ferme=[],voie=[],horlogeG=[],lustre=[],grueTour=[(-1.7,0,-1.7,1.7,.6,1.7),(-.87,.6,-.87,-.5,12,-.5),(.5,.6,-.87,.87,12,-.5),(-.87,.6,.5,-.5,12,.87),(.5,.6,.5,.87,12,.87)],eolienne=[(a-.12,0,b-.12,a+.12,3,b+.12) for a in(-.95,.95) for b in(-.95,.95)],
 grille=[(-1.25,0,-.04,1.25,2.1,.04)],troncC=[(-.36,0,-2.6,.36,.7,2.6)],souche=_t(.4,.52),feuCamp=_t(.6,.3),tente=[(-1.1,0,-1.3,-.55,.75,1.3),(.55,0,-1.3,1.1,.75,1.3),(-.55,.9,-1.3,.55,1.5,1.3)],puits=[(-1.1,0,-1.1,1.1,1.0,1.1)],poteauF=[(-.25,0,-.25,.25,4.2,.25)],panierB=[(-.6,0,-2,.6,.4,-.8),(-.1,0,-1.3,.1,3,-1.1),(-.9,2.88,-.04,.9,3.95,.04)],butS=[(-1.6,0,-.05,-1.48,2.05,.05),(1.48,0,-.05,1.6,2.05,.05)],filetT=[(-4.25,0,-.03,4.25,1.02,.03)],
 gradins=[(-3,0,-.4-.8*k,3,.4+.4*k,.4-.8*k) for k in range(4)],toboggan=[(-3.6+a-.1,0,b-.1,-3.4+a+.1,4,b+.1) for a,b in((3.2,1.8),)],plongeoir=[(-.5,0,-1.1,-.3,2.4,-.9),(.3,0,-1.1,.5,2.4,-.9),(-.5,2.35,-1.2,.5,2.45,.4),(-.3,2.45,.4,.3,2.54,3.2)],portique=[(-.62,0,-.3,-.48,2.2,.3),(.48,0,-.3,.62,2.2,.3)],borne=[(-.1,0,-.1,.1,1,.1)],
 bus=[(-1.2,0,-4.45,1.2,4.25,4.5)],kiosque=[(-1.3,0,-.85,1.3,2.5,.85)],pelleteuse=[(-1.3,0,-1.9,1.3,1.8,1.7),(-1.3,1.8,-.5,-.2,2.9,1.15),(-.2,.4,3.4,.9,1.8,4.9)],diligence=[(-1,0,-1.9,1,2.4,1.9)],charretteF=[(-.95,0,-1.3,.95,1.5,1.3)],canon=[(-.5,0,-1.3,.5,1.0,1)],tuyauxC=[(-1.55,0,-1.25,1.55,1,1.25),(-1.02,1,-1.25,1.02,1.9,1.25)],
 colonne=_t(.3,3),mannequin=_t(.25,1.8),mannequinB=_t(.25,1.8),feuR=_t(.1,3),chariotB=[(-.75,0,-1.5,.75,1.85,1.5)],bateau=[],bogie=[],toitWagon=[],motrice=[(-1.45,0,-5.5,1.45,3.9,5.8)],motriceR=[(-1.45,0,-5.5,1.45,3.9,5.8)],toileA=[],portrait=[],portrait2=[],miroir=[],banniereR=[],banniereB=[],bougies=[],attentes=[],herbeT=[],herbeH=[],fougere=[],buisson=[],rocherP=[],fers=[(-.35,0,-2.7,.35,.25,2.7)],plongeoirB=[],heurtoir=[(-1.2,0,-.2,1.2,1.2,.4)],
 avion=[(-1.75,1.5,-7.1,1.75,2.86,11.3)]+[(s*1.7-.22,2.86,a,s*1.7+.22,5.2,b) for s in(-1,1) for a,b in((-7.1,-5),(-3.8,7.7),(8.9,11.3))]+[(-1.7,5.0,-7.1,1.7,5.7,11.3),(-1.9,1.6,-7.3,1.9,5.7,-7.0),(-1.9,1.6,11.1,1.9,5.6,15),(-1.6,2.2,-17,1.6,5.6,-7.3)]+[(s*4.2-2.5,2.45,-2.4,s*4.2+2.5,2.8,3.2) for s in(-1,1)]+[(s*10-3.4,2.7,-3.8,s*10+3.4,3.2,-.2) for s in(-1,1)]+[(s*5.2-.8,.75,1,s*5.2+.8,2.35,4.4) for s in(-1,1)]+[(s*2.4-.45,0,-1.3,s*2.4+.45,2.5,-.3) for s in(-1,1)]+[(-.35,0,10.6,.35,1.6,11.4)])
class Carte:
    def __init__(s,id,nom,desc,ciel,soleil,csol,zen,hor,sol,lim,expo=1,brume=None,rot=0,ambiance='vent'):
        s.id=id;s.J=dict(id=id,nom=nom,desc=desc,ciel=ciel,rot=rot,soleil=list(np.array(soleil)/np.linalg.norm(soleil)),csol=csol,expo=expo,brume=brume or ['#c8d4de',60,240],lim=lim,ambiance=ambiance,portes=[],vitres=[],echelles=[],mobiles=[],depots=[],sites=[],bases=[[],[]],pentes=[],panneaux=[],feux=[],air=None)
        s.zen,s.hor,s.sol=zen,hor,sol;s.F=[];s.S=[];s.PV=[];s.L=[];s.B=[];s.cadre='boisF';s.porteM='noyer';s.linteau=None
    # ---- briques
    def quad(s,o,du,dv,mat,uv=None):
        o,du,dv=map(lambda a:np.array(a,float),(o,du,dv));n=np.cross(du,dv);n/=np.linalg.norm(n);s.F.append((o,du,dv,n,mat,uv))
    def boite(s,x0,y0,z0,x1,y1,z1,mat,solide=True,vis=True,faces='xXyYzZ'):
        x0,x1=sorted((x0,x1));y0,y1=sorted((y0,y1));z0,z1=sorted((z0,z1));
        if min(x1-x0,y1-y0,z1-z0)<1e-4: return
        g=lambda k:(mat.get(k,mat.get('*')) if isinstance(mat,dict) else mat)
        if vis:
            w,h,d=x1-x0,y1-y0,z1-z0
            for k,o,du,dv in(('x',(x0,y0,z0),(0,0,d),(0,h,0)),('X',(x1,y0,z1),(0,0,-d),(0,h,0)),('z',(x1,y0,z0),(-w,0,0),(0,h,0)),('Z',(x0,y0,z1),(w,0,0),(0,h,0)),('Y',(x0,y1,z1),(w,0,0),(0,0,-d)),('y',(x0,y0,z0),(w,0,0),(0,0,d))):
                if k in faces and g(k): s.quad(o,du,dv,g(k))
        if solide: s.S.append([x0,y0,z0,x1,y1,z1,M[g('Y') or g('x') or 'beton']['s'][0],1 if vis else 0])
    def terrain(s,mat,ext=36,y=0,mat2=None):
        L=s.J['lim'];x0,z0,x1,z1=L[0]-1,L[1]-1,L[2]+1,L[3]+1;E=ext
        for a in((x0,z0,x1,z1),(-E,-E,E,z0),(-E,z1,E,E),(-E,z0,x0,z1),(x1,z0,E,z1)):
            if a[2]>a[0] and a[3]>a[1]: s.boite(a[0],y-1,a[1],a[2],y,a[3],mat,faces='Y')
    def pente(s,x0,z0,x1,z1,y0,y1,d,base): s.J['pentes'].append([x0,z0,x1,z1,y0,y1,d,base])
    # ---- mur avec ouvertures. cote : N S E W (vers l'extérieur) ; a,b : début et fin le long du mur ; c : position de la face extérieure
    def mur(s,cote,a,b,c,y,h,ext,inte,ouv='',ep=.25,haut=True):
        X=cote in 'NS';sg=-1 if cote in 'NW' else 1;c0,c1=sorted((c,c-sg*ep));fe,fi={'N':('z','Z'),'S':('Z','z'),'W':('x','X'),'E':('X','x')}[cote]
        mt={fe:ext,fi:inte,'*':inte if inte!='plafond' else ext}
        def bl(u0,u1,v0,v1):
            if u1-u0<.005 or v1-v0<.005: return
            s.boite(*((u0,v0,c0,u1,v1,c1) if X else (c0,v0,u0,c1,v1,u1)),mt)
        O=[]
        for k,o in re.findall(r'([a-zA-Z])(-?\d+(?:\.\d+)?)',ouv): O.append((a+float(o),*OUV[k],k))
        O.sort();u=a
        for cu,w,sill,hh,typ,k in O:
            u0,u1=cu-w/2,cu+w/2;hh=min(hh,h-sill-.05);assert u0>=u-1e-6 and u1<=b+1e-6,(s.id,cote,a,b,ouv,k);bl(u,u0,y,y+h);bl(u0,u1,y,y+sill);bl(u0,u1,y+sill+hh,y+h);u=u1;s.ouverture(X,sg,cu,c,c0,c1,y+sill,w,hh,typ,k,ext)
        bl(u,b,y,y+h)
    def pb(s,X,u0,v0,p0,u1,v1,p1,mat,solide=False): s.boite(*((u0,v0,p0,u1,v1,p1) if X else (p0,v0,u0,p1,v1,u1)),mat,solide)
    def ouverture(s,X,sg,cu,c,c0,c1,y,w,h,typ,k,ext):
        m=(c0+c1)/2;cd=s.cadre;t=.06;e=.03
        if typ in('porte','porte2'):
            s.pb(X,cu-w/2,y,c0-e,cu-w/2+t,y+h,c1+e,cd);s.pb(X,cu+w/2-t,y,c0-e,cu+w/2,y+h,c1+e,cd);s.pb(X,cu-w/2,y+h-t,c0-e,cu+w/2,y+h,c1+e,cd)
            n=2 if typ=='porte2' else 1;W=(w-2*t)/n
            for i in range(n):
                hu=cu-w/2+t if i==0 else cu+w/2-t;s.J['portes'].append(dict(x=hu if X else m,z=m if X else hu,y=y,w=round(W-.01,3),h=round(h-t-.01,3),a=(0 if X else 1),s=(1 if i==0 else -1),m=s.porteM))
        elif typ in('vitre','volets'):
            f=.05;s.pb(X,cu-w/2,y,m-.04,cu-w/2+f,y+h,m+.04,cd);s.pb(X,cu+w/2-f,y,m-.04,cu+w/2,y+h,m+.04,cd);s.pb(X,cu-w/2,y+h-f,m-.04,cu+w/2,y+h,m+.04,cd);s.pb(X,cu-w/2,y,m-.04,cu+w/2,y+f,m+.04,cd)
            n=2 if w>1.9 else 1
            for i in range(n):
                a=cu-w/2+f+(w-2*f)*i/n;b=cu-w/2+f+(w-2*f)*(i+1)/n
                if i: s.pb(X,a-.02,y,m-.03,a+.02,y+h,m+.03,cd)
                s.J['vitres'].append([(a+b)/2 if X else m,y+h/2,m if X else (a+b)/2,round(b-a,3),round(h-2*f,3),0 if X else 1])
            if y%3.2>.3 or k in 'wWvs': s.pb(X,cu-w/2-.08,y-.07,c-(.1 if sg<0 else .02),cu+w/2+.08,y,c+(.02 if sg<0 else .1),s.linteau or ext)
            if typ=='volets':
                for g in(-1,1): s.pb(X,cu+g*(w/2+.02),y,c+(-.05 if sg<0 else .01),cu+g*(w/2+.02+w*.48),y+h,c+(-.01 if sg<0 else .05),'volet')
        if s.linteau and k!='d' and y%3.2<2: s.pb(X,cu-w/2-.12,y+h,c-(.05 if sg<0 else .0),cu+w/2+.12,y+h+.18,c+(.0 if sg<0 else .05),s.linteau)
    def dalle(s,x0,z0,x1,z1,y,mat,sous=None,ep=.25,trous=(),faces='xXyYzZ'):
        R=[(x0,z0,x1,z1)]
        for a,b,c,d in trous:
            N=[]
            for p,q,r,t in R:
                A,B,C,D=max(a,p),max(b,q),min(c,r),min(d,t)
                if A>=C or B>=D: N.append((p,q,r,t));continue
                N+=[z for z in((p,q,A,t),(C,q,r,t),(A,q,C,B),(A,D,C,t)) if z[2]-z[0]>.01 and z[3]-z[1]>.01]
            R=N
        for a,b,c,d in R: s.boite(a,y-ep,b,c,y,d,{'Y':mat,'y':sous or mat,'*':sous or mat},faces=faces)
    def bat(s,x0,z0,x1,z1,et,ext,toit='gravier',parapet=.9,trous={},plinthe=None,corniche=None,ep=.25,acces=(),y=0,sousToit=None):
        """et : liste d'étages dict(h,N,S,E,W,sol,mur,plaf)"""
        n=len(et)
        for i,e in enumerate(et):
            h=e.get('h',3.2);mi=e.get('mur','enduitB');xt=e.get('ext',ext)
            s.mur('N',x0,x1,z0,y,h,xt,mi,e.get('N',''),ep);s.mur('S',x0,x1,z1,y,h,xt,mi,e.get('S',''),ep);s.mur('W',z0+ep,z1-ep,x0,y,h,xt,mi,e.get('W',''),ep);s.mur('E',z0+ep,z1-ep,x1,y,h,xt,mi,e.get('E',''),ep)
            if i==0: s.boite(x0+ep,y-.15,z0+ep,x1-ep,y+.03,z1-ep,e.get('sol','parquet'),faces='Y');s._seuils(x0,z0,x1,z1,ep,y,e)
            y+=h;last=i==n-1;sm=(et[i+1].get('sol','parquet') if not last else toit)
            if sm: s.dalle(x0+ep,z0+ep,x1-ep,z1-ep,y,sm,e.get('plaf','plafond'),trous=trous.get(i,()))
            if corniche:
                c=.1 if last else .06;H=.2 if last else .12
                s.boite(x0-c,y-H/2,z0-c,x1+c,y+H/2,z0,corniche,False);s.boite(x0-c,y-H/2,z1,x1+c,y+H/2,z1+c,corniche,False);s.boite(x0-c,y-H/2,z0,x0,y+H/2,z1,corniche,False);s.boite(x1,y-H/2,z0,x1+c,y+H/2,z1,corniche,False)
        if plinthe:
            pass
        if toit and parapet:
            P=[('N',x0,x1,z0),('S',x0,x1,z1),('W',z0+ep,z1-ep,x0),('E',z0+ep,z1-ep,x1)];cap=corniche or ext
            for c,a,b,p in P:
                cu=[(q[1]-q[2]/2,q[1]+q[2]/2) for q in acces if q[0]==c];u=a;seg=[]
                for A,B in sorted(cu): seg.append((u,a+A));u=a+B
                seg.append((u,b));X=c in 'NS';sg=-1 if c in 'NW' else 1;p0,p1=sorted((p,p-sg*ep))
                for A,B in seg:
                    if B-A>.02: s.pb(X,A,y,p0,B,y+parapet,p1,ext,True);s.pb(X,A,y+parapet,p0-.04,B,y+parapet+.06,p1+.04,cap)
        return y
    def _seuils(s,x0,z0,x1,z1,ep,y,e):
        for c,a,p in(('N',x0,z0),('S',x0,z1),('W',z0+ep,x0),('E',z0+ep,x1)):
            for k,o in re.findall(r'([a-zA-Z])(-?\d+(?:\.\d+)?)',e.get(c,'')):
                w,si,h,t=OUV[k]
                if si>.02: continue
                X=c in 'NS';sg=-1 if c in 'NW' else 1;p0,p1=sorted((p+sg*.02,p-sg*ep));cu=a+float(o);s.pb(X,cu-w/2,y-.1,p0,cu+w/2,y+.028,p1,s.linteau or 'betonSol',True)
    def cloison(s,axe,a,b,c,y,h,mat,ouv='',ep=.12,mat2=None): s.mur('S' if axe=='x' else 'E',a,b,c+ep/2,y,h,mat,mat2 or mat,ouv,ep)
    def escalier(s,x,z,d,w,y0,y1,L=None,mat='beton2',cote=None):
        """départ au centre (x,z), monte vers d (N S E W)"""
        H=y1-y0;n=max(2,round(H/.18));L=L or n*.27;dx,dz={'N':(0,-1),'S':(0,1),'E':(1,0),'W':(-1,0)}[d];st=L/n
        for i in range(n):
            a,b=i*st,(i+1)*st;yy=y0+(i+1)*H/n
            if dx: X0,X1=sorted((x+dx*a,x+dx*b));r=(X0,y0,z-w/2,X1,yy,z+w/2)
            else: Z0,Z1=sorted((z+dz*a,z+dz*b));r=(x-w/2,y0,Z0,x+w/2,yy,Z1)
            f={'N':'Z','S':'z','E':'x','W':'X'}[d]+'Y'+('xX' if dz else 'zZ')+({'N':'z','S':'Z','E':'X','W':'x'}[d] if i==n-1 else '');s.boite(*r,{'Y':mat,'*':cote or mat},False,faces=f);s.B.append(r)
        R=(min(x,x+dx*L)-(w/2 if dz else 0),min(z,z+dz*L)-(w/2 if dx else 0),max(x,x+dx*L)+(w/2 if dz else 0),max(z,z+dz*L)+(w/2 if dx else 0));s.pente(*R,y0,y1,d,y0);return R
    def rampe(s,x0,z0,x1,z1,y,mat='noir',h=1.0,verre=False):
        X=abs(x1-x0)>abs(z1-z0);L=max(abs(x1-x0),abs(z1-z0));n=max(1,round(L/1.2))
        for i in range(n+1): a=x0+(x1-x0)*i/n;b=z0+(z1-z0)*i/n;s.boite(a-.02,y,b-.02,a+.02,y+h,b+.02,mat,False)
        for yy in(.35,.68,h): s.pb(X,min(x0,x1) if X else min(z0,z1),y+yy-.02,(z0 if X else x0)-.018,max(x0,x1) if X else max(z0,z1),y+yy+.02,(z0 if X else x0)+.018,mat)
        s.pb(X,min(x0,x1) if X else min(z0,z1),y,(z0 if X else x0)-.03,max(x0,x1) if X else max(z0,z1),y+h,(z0 if X else x0)+.03,{'*':None,'Y':None},False);a=[min(x0,x1),y,min(z0,z1),max(x0,x1),y+h,max(z0,z1)]
        if X: a[2]-=.03;a[5]+=.03
        else: a[0]-=.03;a[3]+=.03
        s.S.append(a+['m',2])
    def echelle(s,x,z,d,y0,y1,mat='grisF'):
        """contre un mur ; d = direction vers laquelle on regarde en montant"""
        dx,dz={'N':(0,-1),'S':(0,1),'E':(1,0),'W':(-1,0)}[d];ox,oz=x-dx*.14,z-dz*.14;X=dz!=0;top=y1+1.0
        for g in(-.24,.24): a,b=(ox+g,oz) if X else (ox,oz+g);s.boite(a-.025,y0,b-.025,a+.025,top,b+.025,mat,False)
        for i in range(int((y1-y0)/.3)+1): y=y0+.15+i*.3;s.boite(*((ox-.24,y-.014,oz-.014,ox+.24,y+.014,oz+.014) if X else (ox-.014,y-.014,oz-.24,ox+.014,y+.014,oz+.24)),mat,False)
        s.J['echelles'].append([ox,oz,dx,dz,y0,y1])
    def toit2(s,x0,z0,x1,z1,y,h,axe,mat,pig,deb=.5,ep=.12):
        """toit à deux pentes, faîtage selon axe"""
        if axe=='x': c=(z0+z1)/2;L=x1-x0+2*deb;hw=(z1-z0)/2;k=h/hw;d=deb;[s.quad(o,du,dv,mat) for o,du,dv in(((x0-d,y-k*d,z1+d),(L,0,0),(0,h+k*d,-hw-d)),((x1+d,y-k*d,z0-d),(-L,0,0),(0,h+k*d,hw+d)))];[s.quad(o,du,dv,'planchesB') for o,du,dv in(((x0-d,y-k*d-ep,z1+d),(0,h+k*d,-hw-d),(L,0,0)),((x1+d,y-k*d-ep,z0-d),(0,h+k*d,hw+d),(-L,0,0)))]
        else: c=(x0+x1)/2;L=z1-z0+2*deb;hw=(x1-x0)/2;k=h/hw;d=deb;[s.quad(o,du,dv,mat) for o,du,dv in(((x0-d,y-k*d,z0-d),(0,0,L),(hw+d,h+k*d,0)),((x1+d,y-k*d,z1+d),(0,0,-L),(-hw-d,h+k*d,0)))];[s.quad(o,du,dv,'planchesB') for o,du,dv in(((x0-d,y-k*d-ep,z0-d),(hw+d,h+k*d,0),(0,0,L)),((x1+d,y-k*d-ep,z1+d),(-hw-d,h+k*d,0),(0,0,-L)))]
        # pignons en gradins fins, rives
        n=26
        for i in range(n):
            b=hw*(1-(i+1)/n);ya,yb=y+h*i/n,y+h*(i+1)/n;m=b
            if axe=='x':
                for xx in(x0,x1-.2): s.boite(xx,ya,c-m,xx+.2,yb,c+m,pig,False)
            else:
                for zz in(z0,z1-.2): s.boite(c-m,ya,zz,c+m,yb,zz+.2,pig,False)
        if axe=='x': s.pente(x0-d,z0-d,x1+d,c,y-k*d,y+h,'S',y-k*d);s.pente(x0-d,c,x1+d,z1+d,y-k*d,y+h,'N',y-k*d)
        else: s.pente(x0-d,z0-d,c,z1+d,y-k*d,y+h,'E',y-k*d);s.pente(c,z0-d,x1+d,z1+d,y-k*d,y+h,'W',y-k*d)
    # ---- accessoires
    def pose(s,n,x,z,y=0,r=0,solide=True,e=1,ry=None):
        a=math.radians(r);C,Sn=math.cos(a),math.sin(a);R=np.array([[C,0,Sn],[0,1,0],[-Sn,0,C]])
        s.PV.append((n,R,np.array([x,y,z],float),e))
        if solide and n in COL:
            for a0,b0,c0,a1,b1,c1 in COL[n]: Q=np.array([[u,0,w] for u in(a0,a1) for w in(c0,c1)])@R.T*e;s.S.append([x+Q[:,0].min(),y+b0*e,z+Q[:,2].min(),x+Q[:,0].max(),y+b1*e,z+Q[:,2].max(),'b' if n in BOIS else 'm',1])
        elif solide:
            lo,hi=BB[n];P=np.array([[u,0,w] for u in(lo[0],hi[0]) for w in(lo[2],hi[2])])*e;q=abs((r%90)-45);k=1 if q>40 else .82
            if n in('sapin','sapin2','palmier','arbre'): P=np.array([[-.17,0,-.17],[.17,0,.17]]);hi=[0,3]
            if n in('lampadaire','lanterne'): P=np.array([[-.1,0,-.1],[.1,0,.1]])
            P=P@R.T*k;t='m' if n[:4] in('cont','bari','four','cami','voit','gene','clim','grou','garde','dist','serv','armo') else 'b'
            if n in('fourgon','camion','voiture'):
                H=[(-2.5,2.5,1.0),(-2.5,.9 if n!='camion' else 1.2,2.2 if n!='camion' else 2.4)] if n!='voiture' else [(-2.1,2.1,.95),(-1.5,.7,1.43)]
                for z0,z1,h in H: Q=np.array([[-.92,0,z0],[.92,0,z1],[.92,0,z0],[-.92,0,z1]])@R.T*k;s.S.append([x+Q[:,0].min(),y,z+Q[:,2].min(),x+Q[:,0].max(),y+h,z+Q[:,2].max(),'m',1])
            elif n in('etalR','etalB'): Q=np.array([[-1.2,0,-.45],[1.2,0,.65],[1.2,0,-.45],[-1.2,0,.65]])@R.T;s.S.append([x+Q[:,0].min(),y,z+Q[:,2].min(),x+Q[:,0].max(),y+.95,z+Q[:,2].max(),'b',1])
            elif n=='grue':
                for u in(-3,3):
                    for w in(-2.2,2.2): Q=np.array([u,0,w])@R.T;s.S.append([x+Q[0]-.25,y,z+Q[2]-.25,x+Q[0]+.25,y+12,z+Q[2]+.25,'m',1])
            else: s.S.append([x+P[:,0].min(),y+max(0,float(lo[1]))*0,z+P[:,2].min(),x+P[:,0].max(),y+hi[1]*e,z+P[:,2].max(),t,1])
    def pan(s,x0,z0,x1,z1,y0,y1,d,mat,base=None,cote=None):
        """sol en pente visible et praticable, qui monte vers d"""
        b=y0 if base is None else base;w,L,h=x1-x0,z1-z0,y1-y0;s.pente(x0,z0,x1,z1,y0,y1,d,b);s.quad(*{'N':((x0,y0,z1),(w,0,0),(0,h,-L)),'S':((x1,y0,z0),(-w,0,0),(0,h,L)),'E':((x0,y0,z0),(0,0,L),(w,h,0)),'W':((x1,y0,z1),(0,0,-L),(-w,h,0))}[d],mat)
        if cote:
            n=max(4,round(h/.12));N=d in 'NS'
            for i in range(n):
                t0,t1=i/n,(i+1)/n;yy=y0+h*(t0+.0)
                if d in 'NW': t0,t1=1-t1,1-t0
                if N: a,q=z0+L*t0,z0+L*t1;s.boite(x0-.02,b-.02,a,x0+.06,yy+h/n,q,cote,False);s.boite(x1-.06,b-.02,a,x1+.02,yy+h/n,q,cote,False)
                else: a,q=x0+w*t0,x0+w*t1;s.boite(a,b-.02,z0-.02,q,yy+h/n,z0+.06,cote,False);s.boite(a,b-.02,z1-.06,q,yy+h/n,z1+.02,cote,False)
    def tapis(s,x0,z0,x1,z1,mat,y=.02): s.boite(x0,y-.12,z0,x1,y,z1,mat,False,faces='Y')
    def panneau(s,t,x,y,z,r,w,h,fg='#ffffff',bg='#1f4f9c',lum=0): s.J['panneaux'].append([t,x,y,z,r,w,h,fg,bg,lum])
    def feu(s,x,y,z,k=1,lum=14): s.J['feux'].append([x,y,z,k]);s.L.append((x,y+.7*k,z,*(np.array((1,.42,.12))*lum*2.2),.2*k,0,-1,0,-1)) if lum else None
    def mob(s,n,x,z,y=0,r=0): s.J['mobiles'].append([n,x,y,z,r])
    def lampe(s,x,y,z,c=(1,.82,.55),p=10,r=.06,prop=None,rot=0,dir=(0,-1,0),co=-1):
        if prop: s.pose(prop,x,z,y,rot,False)
        s.L.append((x,y,z,*(np.array(c)*p*2.2),r,*dir,co))
    def neon(s,x,y,z,rot=0,p=9): s.pose('tube',x,z,y,rot,False);s.L.append((x,y-.13,z,*(np.array((.86,.94,1))*p*2.5),.35,0,-1,0,-.15))
    def led(s,x,y,z,p=9): s.pose('dalleLED',x,z,y,0,False);s.L.append((x,y-.06,z,*(np.array((.93,.97,1))*p*2.5),.28,0,-1,0,-.05))
    def suspension(s,x,y,z,p=7,c=(1,.76,.45)): s.pose('suspension',x,z,y,0,False);s.L.append((x,y-.95,z,*(np.array(c)*p*2.5),.05,0,-1,0,-.3))
    def reverbere(s,x,z,p=26,c=(1,.74,.42),n='lanterne',r=0):
        s.pose(n,x,z,0,r)
        if n=='lanterne': s.L.append((x,3.2,z,*(np.array(c)*p*2.5),.05,0,-1,0,-2))
        else: a=math.radians(r);s.L.append((x+math.sin(a)*.78,4.0,z+math.cos(a)*.78,*(np.array(c)*p*2.5),.15,0,-1,0,-.1))
    def applique(s,x,y,z,r,p=6,c=(1,.74,.42)): s.pose('applique',x,z,y,r,False);a=math.radians(r);s.L.append((x+math.sin(a)*.24,y-.06,z+math.cos(a)*.24,*(np.array(c)*p*2.5),.04,0,-1,0,-.35))
    def depot(s,t,x,z,y=0): s.J['depots'].append([t,x,y,z])
    def base(s,e,pts,cap): s.J['bases'][e]=[[*p,cap] for p in pts]
    def site(s,n,x,z,y=0,r=2.2): s.J['sites'].append([n,x,y,z,r])
    # ---- fabrication
    def fabrique(s,lm=2048,qual=96):
        F=s.F;SO=np.array([b[:6] for b in s.S if b[7]==1]+[list(b) for b in getattr(s,'B',[])])
        # faces cachées : on teste 9 points juste devant la face
        K=[]
        for i,(o,du,dv,n,m,uv) in enumerate(F):
            P=np.array([o+du*a+dv*b+n*.012 for a in(.03,.5,.97) for b in(.03,.5,.97)]);A=((P[:,None]>=SO[None,:,:3]-1e-4)&(P[:,None]<=SO[None,:,3:6]+1e-4)).all(2)
            if not A.any(1).all(): K.append(i)
        F=[F[i] for i in K]
        # rangement dans la carte de lumière
        wh=np.array([(np.linalg.norm(f[1]),np.linalg.norm(f[2])) for f in F]);lo,hi=2,60;LI=s.J['lim'];fac=np.array([(lambda c,a:.12 if (c[0]<LI[0]-1.2 or c[0]>LI[2]+1.2 or c[2]<LI[1]-1.2 or c[2]>LI[3]+1.2 or a>9000) else .5 if c[1]>9 else 1)(f[0]+f[1]/2+f[2]/2,w[0]*w[1]) for f,w in zip(F,wh)])
        def range_(d):
            w=np.clip(np.ceil(wh[:,0]*d*fac),2,lm-4).astype(int);h=np.clip(np.ceil(wh[:,1]*d*fac),2,lm-4).astype(int);rot=h>w;W=np.where(rot,h,w);H=np.where(rot,w,h);od=np.lexsort((-W,-H));x=y=sh=0;R=np.zeros((len(F),2),int)
            for i in od:
                a,b=W[i]+2,H[i]+2
                if x+a>lm: x=0;y+=sh;sh=0
                if y+b>lm: return None
                R[i]=(x+1,y+1);x+=a;sh=max(sh,b)
            return R,W,H,rot
        for _ in range(16):
            mid=(lo+hi)/2
            if range_(mid): lo=mid
            else: hi=mid
        R,W,H,rot=range_(lo);dens=lo
        tris=[];qs=[];rd=lambda a:struct.pack('<%df'%len(a),*a);geo={}
        Tb=bytearray();Qb=bytearray();nT=0
        for i,(o,du,dv,n,m,uv) in enumerate(F):
            a,b=(dv,du) if rot[i] else (du,dv);al=ALB[m];em=(0,0,0)
            Qb+=struct.pack('<12f4i',*o,*a,*b,*n,R[i,0],R[i,1],W[i],H[i])
            for t in((o,o+du,o+du+dv),(o,o+du+dv,o+dv)): Tb+=struct.pack('<16f4i',*t[0],*t[1],*t[2],*al,*em,1.,i,0,0,0);nT+=1
            g=geo.setdefault((m,'lm'),dict(p=[],n=[],u=[],l=[],i=[]));k=len(g['p']);
            ax=int(np.argmax(np.abs(n)))
            for u,v in((0,0),(1,0),(1,1),(0,1)):
                p=o+du*u+dv*v;g['p'].append(p);g['n'].append(n);e=1/M[m]['m']
                if uv: q=(u*uv[0],v*uv[1])
                elif abs(n[1])>.9: q=(p[0]*e,-p[2]*e)
                elif abs(n[1])>.05: q=((p[0] if abs(n[0])<.1 else p[2])*e,np.linalg.norm(dv)*v*e if abs(dv[1])>.01 else np.linalg.norm(du)*u*e)
                else: q=((p[2] if ax==0 else p[0])*e*(1 if (n[0]<0 or n[2]>0) else -1),p[1]*e)
                g['u'].append(q);s_,t_=(v,u) if rot[i] else (u,v);g['l'].append(((R[i,0]+s_*W[i])/lm,(R[i,1]+t_*H[i])/lm))
            g['i']+=[k,k+1,k+2,k,k+2,k+3]
        VSb=[];nv=0
        for n,Ro,t,e in s.PV:
            for m,d in ACC[n].items():
                p=(d['p']*e)@Ro.T+t;q=d['n']@Ro.T;I=d['i'].astype(int);feu=M[m]['t'] and M[m]['t'][0]=='@';uv=d['u']*(1 if feu or not M[m]['t'] else 1/M[m]['m']);lum=m in EMI
                g=geo.setdefault((m,'vx'),dict(p=[],n=[],u=[],s=[],i=[]));k=sum(len(a) for a in g['p']);g['p'].append(p);g['n'].append(q);g['u'].append(uv);g['i'].append(I+k);g['s'].append(np.arange(nv,nv+len(p)));
                T3=p[I].reshape(-1,3,3);ct=np.repeat(T3.mean(1),3,0);dc=ct-p[I];ac=np.zeros_like(p);np.add.at(ac,I,dc);nb=np.bincount(I,minlength=len(p))[:,None]+1e-9;ac/=nb;ld=np.linalg.norm(ac,axis=1,keepdims=True)+1e-9;ps=p+ac*np.minimum(.45,.24/ld)+q*.03
                VSb.append(np.c_[ps,q].astype('f4'));al=ALB[m]*(1.6 if feu else 1)
                if lum: nv+=len(p);continue
                A=np.zeros((len(I)//3,20),'f4');T=p[I].reshape(-1,9);A[:,:9]=T;A[:,9:12]=al;A[:,15]=.55 if feu else 1.;J=A.view('i4');J[:,16]=-1;J[:,17:20]=I.reshape(-1,3)+nv;Tb+=A.tobytes();nT+=len(A);nv+=len(p)
        VS=np.concatenate(VSb) if VSb else np.zeros((0,6),'f4');L=s.J['lim'];sp=(2.,1.6,2.);gx,gz=int((L[2]-L[0])/sp[0])+1,int((L[3]-L[1])/sp[2])+1;gy=int(L[4]/sp[1])+1
        PS=np.array([[L[0]+i*sp[0],.7+j*sp[1],L[1]+k*sp[2]] for j in range(gy) for k in range(gz) for i in range(gx)],'f4')
        os.makedirs('/tmp/t/cuisson',exist_ok=True);fi=f'/tmp/t/cuisson/{s.id}'
        with open(fi+'.in','wb') as f:
            f.write(struct.pack('<8i',nT,len(F),len(VS),len(PS),len(SO),len(s.L),lm,lm)+struct.pack('<15f',*s.J['soleil'],*s.J['csol'],*s.zen,*s.hor,*s.sol));f.write(Tb);f.write(Qb);f.write(VS.tobytes());f.write(PS.tobytes());f.write(SO.astype('f4').tobytes());f.write(np.array(s.L,'f4').tobytes())
        print(s.id,'faces',len(F),'tri',nT,'sommets',len(VS),'densité %.1f/m'%dens,flush=True);subprocess.run(['/tmp/t/cuire',fi+'.in',fi+'.out',str(qual)],check=True)
        D=np.fromfile(fi+'.out','f4');n=lm*lm;E=D[:3*n].reshape(lm,lm,3);S=D[3*n:4*n].reshape(lm,lm);V=D[4*n:4*n+4*len(VS)].reshape(-1,4);P=D[4*n+4*len(VS):].reshape(-1,7);EC=8.
        out='../jeu/cartes/'+s.id;im=np.clip((np.clip(E,0,EC)/EC)**(1/2.2)*255+.5,0,255).astype('u1');cv2.imwrite(out+'_l.webp',im[:,:,::-1],[cv2.IMWRITE_WEBP_QUALITY,90]);cv2.imwrite(out+'_s.webp',np.clip(S*255,0,255).astype('u1'),[cv2.IMWRITE_WEBP_QUALITY,82])
        B=bytearray();G=[]
        def bloc(a):
            o=len(B);B.extend(a.tobytes());B.extend(b'\0'*(-len(B)%4));return o
        for (m,t),g in geo.items():
            if t=='lm': p,nr,u,i=np.array(g['p'],'f4'),np.array(g['n'],'f4'),np.array(g['u'],'f4'),np.array(g['i'],'u4');x=np.array(g['l'],'f4')
            else:
                p,nr,u,i=(np.concatenate(g[k]) for k in 'pnui');p,nr,u=p.astype('f4'),nr.astype('f4'),u.astype('f4');i=i.astype('u4');v=V[np.concatenate(g['s'])];x=np.c_[np.clip(np.sqrt(np.clip(v[:,:3],0,EC)/EC)*255,0,255),np.clip(v[:,3]*255,0,255)].astype('u1')
            nr4=np.zeros((len(p),4),'i1');nr4[:,:3]=np.clip(np.round(nr*127),-127,127);G.append([m,t,len(p),len(i),bloc(p),bloc(nr4),bloc(u),bloc(x),bloc(i)])
        pr=np.zeros((len(P),7),'u1');pr[:,:6]=np.clip(np.sqrt(np.clip(P[:,:6],0,EC)/EC)*255,0,255);pr[:,6]=np.where(P[:,6]<0,255,np.clip(P[:,6]*254,0,254));s.J['sondes']=[L[0],.7,L[1],*sp,gx,gy,gz,bloc(pr)]
        s.J['geo']=G;r=lambda a:[round(x,3) if isinstance(x,float) else x for x in a];s.J['solides']=[r(b) for b in s.S];s.J['pentes']=[r(b) for b in s.J['pentes']];s.J['lampes']=[r(l[:7]) for l in s.L]
        import gzip;open(out+'.binz','wb').write(gzip.compress(bytes(B),9,mtime=0));json.dump(s.J,open(out+'.json','w'),separators=(',',':'),default=float);print(out,len(B)//1024,'Ko brut',os.path.getsize(out+'.binz')//1024,'Ko',{k:os.path.getsize(out+k)//1024 for k in('_l.webp','_s.webp','.json')},'moy',E[S>0].mean() if (S>0).any() else 0,flush=True)
