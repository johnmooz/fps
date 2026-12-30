"""Suite de la bibliothèque : objets des cartes 6 à 15 (manoir, aéroport, pont, gare, forêt, complexe, château, centre commercial, chantier, western)."""
import math,random,numpy as np
from forme import Forme
from accessoires import objet,L,_feuille,_tronc,_roue,_fourgon,P
S,C=math.sin,math.cos
def nappe(f,mat,G,lisse=60,inv=False,ferme=False):
    """grille de points G[i][j] -> surface ; inv retourne les faces"""
    n,m=len(G),len(G[0]);V=np.array(G,float).reshape(-1,3);F=[]
    for i in range(n-1):
        for j in range(m if ferme else m-1): q=[i*m+j,(i+1)*m+j,(i+1)*m+(j+1)%m,i*m+(j+1)%m];F.append(q[::-1] if inv else q)
    f.parts.append((mat,V,F,lisse));return f
def tour(f,mat,pr,n=24,p=(0,0,0),lisse=50):
    """solide de révolution : profil [(y,R)] de bas en haut"""
    return nappe(f,mat,[[(p[0]+C(j*2*P/n)*R,p[1]+y,p[2]+S(j*2*P/n)*R) for j in range(n)] for y,R in pr],lisse,False,True)
def bosse(f,mat,p,e,seed,k=.28,n=14):
    r=np.random.RandomState(seed);w=r.randn(9,3)*2.2;ph=r.rand(9)*6.28;G=[]
    for i in range(n//2+1):
        a=-P/2+P*i/(n//2);L_=[]
        for j in range(n):
            b=j*2*P/n;d=np.array([C(a)*C(b),S(a),C(a)*S(b)]);q=1+k*np.sin(w@d+ph).sum()/4;L_.append(np.array(p)+d*q*np.array(e))
        G.append(L_)
    return nappe(f,mat,G,38,False,True)
class Peau:
    """facettes regroupées par matière avec sommets communs : surface lisse"""
    def __init__(s): s.d={}
    def face(s,m,V,inv=False):
        P_,F,K=s.d.setdefault(m,([],[],{}));q=[]
        for v in V:
            k=tuple(round(float(x),3) for x in v)
            if k not in K: K[k]=len(P_);P_.append([float(x) for x in v])
            q.append(K[k])
        q=[a for i,a in enumerate(q) if a!=q[i-1]]
        if len(q)>2: F.append(q[::-1] if inv else q)
    def verse(s,f,lisse=55): [f.parts.append((m.split('+')[0],np.array(P_),F,lisse)) for m,(P_,F,K) in s.d.items()]
# ================================================================ nature
@objet
def arbreMort():
    f=Forme();r=random.Random(12)
    def br(p,d,L_,R,k):
        q=[p[i]+d[i]*L_ for i in range(3)];f.barre('ecorce',p,q,R,8 if k<2 else 5)
        if k>=4: return
        for i in range(3 if k<2 else 2):
            a=r.uniform(0,6.28);t=r.uniform(.45,.95);e=[d[0]+C(a)*t,d[1]*.85+r.uniform(-.1,.35),d[2]+S(a)*t];n=math.sqrt(sum(x*x for x in e));br(q,[x/n for x in e],L_*r.uniform(.6,.82),R*.62,k+1)
    f.cyl('ecorce',(0,.2,0),.34,.5,n=10,R2=.24);br((0,.3,0),(.04,1,.02),2.0,.2,0);return f
def _pin(h,seed):
    f=Forme();r=random.Random(seed);_tronc(f,'ecorce',[(0,0,0),(.1,h*.35,.05),(.05,h*.7,0),(0,h,0)],.3,.07,12,4)
    for i in range(7): a=r.random()*6.28;y=h*r.uniform(.22,.42);f.barre('ecorce',(0,y,0),(C(a)*r.uniform(.5,1),y+.15,S(a)*r.uniform(.5,1)),.03,5)
    for k in range(11):
        y=h*(.42+.56*k/11);R=h*.27*(1-k/12)+.25
        for i in range(7): _feuille(f,'sapin',(0,y+R*.2,0),(i+.5*(k%2)+r.uniform(-.15,.15))*2*P/7,1.3+r.uniform(-.15,.2),R*1.15,R*.85,2,.5)
    return f
L['pinG']=_pin(11,3);L['pinH']=_pin(14,8)
def _pinL(h,seed):
    f=Forme();r=random.Random(seed);f.cyl('ecorce',(0,h*.4,0),.24,h*.8,n=5,R2=.08)
    for k in range(6):
        y=h*(.4+.56*k/6);R=h*.29*(1-k/6.6)+.3
        for i in range(5): _feuille(f,'sapin',(0,y+R*.2,0),(i+.5*(k%2)+r.uniform(-.2,.2))*2*P/5,1.3+r.uniform(-.15,.2),R*1.15,R*1.2,1,.5)
    return f
L['pinL']=_pinL(12,4);L['pinM']=_pinL(15,9)
@objet
def mortL():
    f=Forme();r=random.Random(7);f.cyl('ecorce',(0,1.6,0),.24,3.3,n=5,R2=.13)
    def br(p,d,L_,R,k):
        q=[p[i]+d[i]*L_ for i in range(3)];f.barre('ecorce',p,q,R,4)
        if k<2:
            for i in range(2): a=r.uniform(0,6.28);e=[d[0]*.6+C(a)*.7,.75,d[2]*.6+S(a)*.7];n=math.sqrt(sum(x*x for x in e));br(q,[x/n for x in e],L_*.75,R*.6,k+1)
    for i in range(4): a=i*1.6;br((0,2.2+i*.35,0),(C(a)*.7,.72,S(a)*.7),1.7,.08,0)
    return f
@objet
def arbreL():
    f=Forme();r=random.Random(5);f.cyl('ecorce',(0,1.5,0),.2,3,n=6,R2=.12)
    for i in range(80): a,b=r.random()*6.28,math.acos(r.uniform(-.75,1));R=1.95*(.7+.3*r.random());_feuille(f,'feuille',(S(b)*C(a)*R,4.2+C(b)*R*.8,S(b)*S(a)*R),a+r.uniform(-1,1),r.uniform(.5,2.2),1.7,1.7,1)
    return f
def _herbe(n,R,h,seed):
    f=Forme();r=random.Random(seed)
    for i in range(n): a=r.random()*6.28;d=R*math.sqrt(r.random());_feuille(f,'brin',(C(a)*d,-.02,S(a)*d),r.random()*6.28,.12+r.random()*.3,h*r.uniform(.6,1.1),h*1.05,2)
    return f
L['herbeT']=_herbe(9,.55,.48,2);L['herbeH']=_herbe(12,.7,.85,5)
@objet
def fougere():
    f=Forme();r=random.Random(6)
    for i in range(13): _feuille(f,'palme',(0,.02,0),i*.49+r.uniform(-.1,.1),.75+r.random()*.5,.95+r.random()*.3,.34,4)
    return f
@objet
def buisson():
    f=Forme();r=random.Random(9)
    for i in range(70): a,b=r.random()*6.28,r.uniform(0,1.45);R=.7*(.55+.45*r.random());_feuille(f,'feuille',(C(a)*S(b)*R,.1+C(b)*R*.95,S(a)*S(b)*R),a+r.uniform(-.8,.8),r.uniform(.4,1.7),.55,.55,1)
    return f
def _rocher(s,e): f=Forme();bosse(f,'roche',(0,e[1]*.42,0),e,s,.3,18);return f
L['rocherG']=_rocher(3,(1.5,1.25,1.2));L['rocherM']=_rocher(8,(.85,.7,.95));L['rocherP']=_rocher(11,(.38,.3,.42))
@objet
def souche():
    f=Forme();tour(f,'ecorce',[(0,.52),(.12,.4),(.4,.34),(.52,.35)],14);f.cyl('boisCoupe',(0,.515,0),.33,.02,n=14);[f.barre('ecorce',(C(a)*.25,.16,S(a)*.25),(C(a)*.85,-.05,S(a)*.85),.09,7) for a in(0,1.3,2.5,3.8,5)];return f
@objet
def troncC():
    f=Forme();f.cyl('ecorce',(0,.36,0),.37,5.2,'z',16,R2=.31);f.cyl('boisCoupe',(0,.36,2.605),.31,.02,'z',16);f.cyl('boisCoupe',(0,.36,-2.605),.35,.02,'z',16);[f.barre('ecorce',(0,.4,z),(x,.95,z+.2),.05,6) for x,z in((.5,-1),(-.55,.7),(.45,1.6))];return f
@objet
def bois():
    f=Forme()
    for k,n in enumerate((7,6,5,4)):
        for i in range(n): x=(i-(n-1)/2)*.29;f.cyl('ecorce',(x,.145+k*.25,0),.14,.9,'z',10);[f.cyl('boisCoupe',(x,.145+k*.25,z),.125,.01,'z',10) for z in(-.452,.452)]
    [f.boite('planches',(x,.6,0),(.07,1.2,.07),.005) for x in(-1.1,1.1)];return f
@objet
def feuCamp():
    f=Forme()
    for i in range(10): a=i*P/5;bosse(f,'roche',(C(a)*.55,.08,S(a)*.55),(.17,.13,.15),i,.3,8)
    for i in range(6): a=i*P/3;f.barre('charbon',(C(a)*.38,.04,S(a)*.38),(C(a+.4)*.04,.42,S(a+.4)*.04),.045,7)
    return f
@objet
def tente():
    f=Forme();W,H,D=2.2,1.5,2.6
    for s in(-1,1): f.boite('toile',(s*W/4,H/2,0),(.03,math.hypot(W/2,H),D),0,(0,0,s*math.atan2(W/2,H)))
    f.profil('toile',[(-W/2,0),(0,H),(W/2,0)],.03,(0,0,-D/2),0,(0,P/2,0));[f.barre('noir',(0,0,z),(0,H+.08,z),.02,6) for z in(-D/2,D/2)];f.boite('toileB',(0,.05,0),(1.5,.08,2.2),.03,seg=2);return f
@objet
def cactus():
    f=Forme();n=16;g=lambda pts,R:_tronc(f,'cactus',pts,R,R*.85,n,3)
    g([(0,0,0),(0,1.4,0),(0,2.7,0)],.24);f.sph('cactus',(0,2.7,0),.21,14);g([(.2,1.2,0),(.65,1.25,0),(.72,1.6,0),(.72,2.2,0)],.14);f.sph('cactus',(.72,2.2,0),.12,12);g([(-.2,.9,0),(-.6,.95,0),(-.66,1.2,0),(-.66,1.7,0)],.13);f.sph('cactus',(-.66,1.7,0),.115,12);return f
@objet
def citrouille():
    f=Forme();n=24;tour(f,'orangeV',[(0,.08),(.04,.2),(.15,.27),(.27,.22),(.31,.06)],n);f.cyl('ecorce',(0,.36,0),.025,.12,n=8);[f.boite('lampe',(x,.19,.252),(.055,.05,.02),0) for x in(-.09,.09)];f.boite('lampe',(0,.1,.245),(.2,.035,.02),0);return f
# ================================================================ manoir
def _tombe(k):
    f=Forme();f.boite('tombe',(0,.08,0),(.9,.16,.36),.02)
    if k==0: f.boite('tombe',(0,.55,0),(.66,.8,.15),.02);f.cyl('tombe',(0,.95,0),.33,.15,'z',24)
    elif k==1: f.boite('tombe',(0,.75,0),(.17,1.3,.15),.02);f.boite('tombe',(0,1.0,0),(.72,.17,.15),.02)
    else: f.boite('tombe',(0,.55,0),(.6,.8,.2),.03,(0,0,.12));f.boite('tombe',(0,.12,1.0),(.86,.2,1.7),.04)
    return f
for k in range(3): L['tombe%d'%k]=_tombe(k)
@objet
def grille():
    f=Forme();[f.boite('noir',(0,y,0),(2.4,.045,.045),0) for y in(.22,1.72)]
    for i in range(13): x=-1.2+i*.2;f.cyl('noir',(x,1.0,0),.013,2.0,n=6);f.cyl('noir',(x,2.06,0),.028,.14,n=6,R2=.002)
    [f.boite('noir',(x,1.1,0),(.07,2.2,.07),.006) for x in(-1.2,1.2)];return f
@objet
def bougies():
    f=Forme();f.cyl('gLaiton',(0,.01,0),.13,.02,n=20);
    for x,z,h in((0,0,.2),(.07,.05,.13),(-.07,.03,.16),(.01,-.08,.1)): f.cyl('cire',(x,.02+h/2,z),.026,h,n=12);f.cyl('lampe',(x,h+.045,z),.009,.05,n=6,R2=.002)
    return f
@objet
def lustre():
    f=Forme();f.cyl('gLaiton',(0,-.4,0),.012,.8,n=6);tour(f,'gLaiton',[(-1.15,.02),(-1.05,.11),(-.95,.05),(-.8,.09),(-.7,.02)],14)
    for i in range(8):
        a=i*P/4;p=[(C(a)*R,y,S(a)*R) for R,y in((.06,-1.0),(.3,-1.12),(.55,-1.05),(.6,-.92))];[f.barre('gLaiton',p[j],p[j+1],.012,6) for j in range(3)];f.cyl('gLaiton',(C(a)*.6,-.9,S(a)*.6),.05,.02,n=12);f.cyl('cire',(C(a)*.6,-.83,S(a)*.6),.018,.12,n=8);f.cyl('lampe',(C(a)*.6,-.74,S(a)*.6),.014,.07,n=6,R2=.002)
    return f
def _livres(f,x0,x1,y,z,r,dp=.2):
    x=x0
    while x<x1-.05:
        w=r.uniform(.022,.055);h=r.uniform(.19,.29);f.boite(r.choice(['livreR','livreV','livreB','cuir','livreR']),(x+w/2,y+h/2,z),(w,h,dp),0,(0,0,r.choice([0,0,0,0,.12])));x+=w+.004
@objet
def biblio():
    f=Forme();r=random.Random(5);[f.boite('noyer',(x,1.2,0),(.05,2.4,.36),.005) for x in(-.95,.95)];f.boite('noyer',(0,1.2,-.165),(1.9,2.4,.03),0);f.boite('noyer',(0,2.44,.02),(2.04,.1,.44),.015);f.boite('noyer',(0,.05,.01),(2,.1,.4),.01)
    for y in(.12,.5,.88,1.26,1.64,2.02): f.boite('noyer',(0,y,0),(1.86,.03,.33),0);_livres(f,-.9,.9 if r.random()<.6 else .3,y+.015,.02,r)
    return f
@objet
def horlogeC():
    f=Forme();f.boite('noyer',(0,.25,0),(.56,.5,.36),.02);f.boite('noyer',(0,1.05,0),(.42,1.15,.28),.015);f.boite('noyer',(0,1.95,0),(.56,.66,.36),.02);f.cyl('cire',(0,1.95,.185),.21,.01,'z',28);f.boite('ecran',(0,1.05,.142),(.26,.85,.005),0);f.cyl('gLaiton',(0,.8,.15),.08,.01,'z',20);f.boite('gLaiton',(0,1.1,.148),(.012,.6,.006),0);f.boite('noir',(0,2.02,.193),(.014,.15,.004),0);f.boite('noir',(.05,1.95,.193),(.11,.014,.004),0);f.profil('noyer',[(-.3,2.28),(0,2.5),(.3,2.28)],.34,(0,0,0),.01,(0,P/2,0));return f
@objet
def piano():
    f=Forme();n=26;pts=[(.75,.75),(.75,-.6)]+[(.75-1.5*t,-.6-1.05*S(t*P*.62)-.15*t) for t in[i/12 for i in range(1,12)]]+[(-.75,-.9),(-.75,.75)]
    f.profil('laque',[(b,a) for a,b in[(p[0],p[1]) for p in pts]],.3,(0,.82,0),.01,(0,0,P/2));f.boite('laque',(0,.72,.86),(1.5,.08,.24),.01);f.boite('cire',(0,.77,.88),(1.36,.02,.16),0);[f.boite('noir',(-.62+i*.052,.785,.84),(.02,.015,.09),0) for i in range(24) if i%7 not in(2,6)];[f.cyl('laque',(x,.33,z),.05,.68,n=12,R2=.07) for x,z in((-.62,.7),(.62,.7),(-.2,-1.3))];f.profil('laque',[(b,a) for a,b in pts],.025,(-.42,1.42,0),.005,(0,0,P/2-.95));f.boite('laque',(0,.5,1.45),(.7,.07,.32),.02);[f.boite('laque',(x,.23,1.45),(.05,.46,.26),0) for x in(-.3,.3)];return f
@objet
def fauteuil():
    f=Forme();f.boite('velours',(0,.32,0),(.7,.24,.7),.05,seg=3);f.boite('velours',(0,.8,-.3),(.7,.95,.17),.07,(-.12,0,0),3);[f.boite('velours',(x,.52,.02),(.14,.34,.66),.05,seg=3) for x in(-.36,.36)];[f.cyl('noyer',(x,.1,z),.03,.2,n=8,R2=.04) for x in(-.3,.3) for z in(-.28,.28)];return f
@objet
def cercueil():
    f=Forme();q=[(-1.05,-.2),(-1.05,.2),(-.4,.38),(1.05,.22),(1.05,-.22),(-.4,-.38)];f.profil('noyer',[(a,b) for a,b in q],.45,(0,.3,0),.01,(0,0,P/2));f.profil('noyer',[(a*1.03,b*1.06) for a,b in q],.08,(.12,.56,.03),.02,(0,.09,P/2));f.boite('gLaiton',(.13,.61,-.35),(.05,.012,.55),0);f.boite('gLaiton',(.13,.612,-.45),(.26,.012,.05),0);return f
def _tableau(c,d):
    f=Forme();f.boite('gLaiton',(0,0,.02),(.8,1.05,.04),.015);f.boite(c,(0,0,.043),(.66,.9,.004),0);f.sph(d,(0,.14,.046),.13,12,(1,1.25,.02));f.sph('noir',(0,-.25,.046),.27,12,(1,.95,.012));return f
L['portrait']=_tableau('livreV','cire');L['portrait2']=_tableau('livreR','gBois')
@objet
def miroir():
    f=Forme();f.boite('gLaiton',(0,0,.02),(1.0,1.7,.05),.02);f.boite('miroir',(0,0,.047),(.86,1.56,.004),0);return f
@objet
def colonne():
    f=Forme();f.boite('pierreC',(0,.12,0),(.72,.24,.72),.02);tour(f,'pierreC',[(.24,.32),(.34,.3),(.4,.25),(2.7,.21),(2.76,.27),(2.84,.29)],20);f.boite('pierreC',(0,2.93,0),(.68,.18,.68),.02);return f
@objet
def gargouille():
    f=Forme();f.boite('tombe',(0,.45,0),(.7,.9,.7),.03);bosse(f,'tombe',(0,1.25,0),(.3,.42,.34),4,.22,14);f.sph('tombe',(0,1.72,.16),.19,12,(1,1,1.2));f.barre('tombe',(-.1,1.85,.1),(-.17,2.08,.02),.035,6);f.barre('tombe',(.1,1.85,.1),(.17,2.08,.02),.035,6)
    for s in(-1,1): nappe(f,'tombe',[[(s*(.15+.14*i),1.5+.22*i-.03*i*i-j*(.35+.05*i),-.2-.05*i) for j in range(3)] for i in range(6)],70);nappe(f,'tombe',[[(s*(.15+.14*i),1.5+.22*i-.03*i*i-j*(.35+.05*i),-.21-.05*i) for j in range(3)] for i in range(6)],70,True)
    return f
@objet
def toileA():
    f=Forme();n=8
    for i in range(n+1):
        a=i/n*P/2;f.barre('cire',(0,0,0),(C(a)*.9,-S(a)*.9,0),.0025,3)
    for k in range(1,6):
        for i in range(n): a,b=i/n*P/2,(i+1)/n*P/2;R=k*.165;f.barre('cire',(C(a)*R,-S(a)*R,0),(C(b)*R,-S(b)*R,0),.002,3)
    return f
# ================================================================ aéroport
@objet
def avion():
    f=Forme();R=2.05;yc=3.62;n=32;Z=np.r_[np.linspace(-14,-7,5),np.linspace(-6,11.2,16)];nez=[(11.9,.985,0),(12.8,.93,-.04),(13.7,.8,-.14),(14.5,.58,-.3),(15.1,.3,-.42),(15.35,.04,-.48)]
    def an(k,z,r=R,dy=0,e=1): a=-k*2*P/n;return(C(a)*r*e,yc+dy+S(a)*r*e,z)
    queue=[(-20.5,.12,1.35),(-19,.34,1.12),(-17,.62,.7),(-15.2,.86,.27)];An=[(z,e,dy) for z,e,dy in queue]+[(z,1,0) for z in Z]+nez
    porte=lambda z0,z1,k:any(a-.01<=(z0+z1)/2<=b for a,b,_ in PT) and any(s==(1 if (k<n/4 or k>=3*n/4) else -1) for a,b,s in PT if a<=(z0+z1)/2<=b) and yc-.83<yc+S(-(k+.5)*2*P/n)*R<yc+1.25
    PT=[(7.7,8.9,-1),(-5,-3.8,-1),(-5,-3.8,1),(7.7,8.9,1)]
    pe=Peau()
    for i in range(len(An)-1):
        (z0,e0,d0),(z1,e1,d1)=An[i],An[i+1]
        for k in range(n):
            if e0==e1==1 and porte(z0,z1,k): continue
            s=abs(S(-(k+.5)*2*P/n));h=S(-(k+.5)*2*P/n);m='blancM' if h>-.28 else 'grisC';m='bleuA' if -.28<h<-.05 else m;m='ecran' if i==len(An)-6 and .25<h<.75 else m
            V=np.array([an(k,z0,R,d0,e0),an(k+1,z0,R,d0,e0),an(k+1,z1,R,d1,e1),an(k,z1,R,d1,e1)]);pe.face(m,V,True)
            if e0==e1==1 and -7.5<z0 and z1<11.3 and S(-(k+.5)*2*P/n)>-.45: V=np.array([an(k,z0,R-.13),an(k,z1,R-.13),an(k+1,z1,R-.13),an(k+1,z0,R-.13)]);pe.face('blanc+i',V,True)
    pe.verse(f)
    for z,b in((-7,-1),(11.2,1)): f.cyl('blanc',(0,yc,z),R-.1,.06,'z',32)
    for a,b,s in PT:
        for z in(a+.02,b-.02): f.boite('grisC',(s*(R-.13),yc+.2,z),(.3,2.1,.07),.01)
        f.boite('grisC',(s*(R-.16),yc+1.26,(a+b)/2),(.4,.08,b-a),.01)
    for z in np.arange(-5.8,11,.78):
        for s in(-1,1):
            if any(a-.4<z<b+.4 and s==q for a,b,q in PT): continue
            f.boite('ecran',(s*(R*.985),yc+.36,z),(.05,.36,.25),.02);f.boite('lampeF',(s*(R-.16),yc+.36,z),(.02,.32,.21),0)
    for s in(-1,1):
        G=lambda y:[[(s*1.6,y,4.2),(s*1.6,y,-2.2)],[(s*7,y+.25,.8),(s*7,y+.25,-2.9)],[(s*13.5,y+.62,-2.8),(s*13.5,y+.62,-4.3)]]
        nappe(f,'blancM',G(2.75),30,s<0);nappe(f,'grisC',G(2.48),30,s>0);H=G(2.75);B=G(2.48)
        for j in(0,1): nappe(f,'grisC',[[H[i][j] for i in range(3)],[B[i][j] for i in range(3)]],30,(s>0)!=(j==0))
        f.boite('bleuA',(s*13.55,3.75,-3.7),(.08,1.1,1.0),.02,(.35,0,0));tour_=[(-1.7,.42),(-1.2,.62),(.6,.78),(1.5,.8),(1.7,.72)]
        nappe(f,'blancM',[[(s*5.2+C(-j*2*P/22)*q,1.55+S(-j*2*P/22)*q,2.6+z) for j in range(22)] for z,q in tour_],60,False,True);f.cyl('noir',(s*5.2,1.55,4.2),.7,.05,'z',22);f.cyl('grisC',(s*5.2,1.55,4.28),.2,.3,'z',14,R2=.02)
        [f.boite('grisC',(s*5.2,1.55,4.25),(1.34,.05,.03),0,(0,0,i*P/8)) for i in range(8)];f.boite('blancM',(s*5.2,2.4,1.9),(.16,.6,2.2),.03)
        nappe(f,'blancM',[[(s*.7,5.3,-16.6),(s*.7,5.3,-19.4)],[(s*5,5.6,-18.8),(s*5,5.6,-20.2)]],30,s<0);nappe(f,'grisC',[[(s*.7,5.18,-16.6),(s*.7,5.18,-19.4)],[(s*5,5.5,-18.8),(s*5,5.5,-20.2)]],30,s>0)
        f.barre('grisC',(s*2.4,.5,-.8),(s*2.2,2.5,-.8),.12,10);[_roue(f,s*2.4+d,.5,-.8,.5,.3) for d in(-.24,.24)]
    f.profil('bleuA',[(-15.4,5.2),(-18.2,9.6),(-19.8,9.6),(-20,5.3)],.22,(0,0,0),.04);f.barre('grisC',(0,.4,11),(0,2,11),.1,10);[_roue(f,d,.38,11,.38,.2) for d in(-.2,.2)];return f
@objet
def siegesA():
    f=Forme()
    for i in(-1,0,1): f.boite('tissu',(i*.5,.42,0),(.46,.14,.46),.04,seg=2);f.boite('tissu',(i*.5,.85,-.22),(.46,.78,.12),.05,(-.1,0,0),2);f.boite('blancM',(i*.5,1.14,-.17),(.34,.18,.02),.01,(-.1,0,0))
    [f.boite('grisF',(x,.6,-.02),(.05,.05,.4),.01) for x in(-.75,-.25,.25,.75)];[f.boite('grisF',(x,.18,0),(.04,.36,.3),0) for x in(-.5,.5)];return f
@objet
def attente():
    f=Forme();f.boite('grisF',(0,.34,0),(2.5,.06,.08),.01);[f.barre('acier',(x,.33,0),(x,.02,z),.02,6) for x in(-1,1) for z in(-.28,.28)]
    for i in range(4): x=-.93+i*.62;f.boite('laque',(x,.42,.02),(.55,.05,.48),.02,(.05,0,0),2);f.boite('laque',(x,.7,-.24),(.55,.5,.04),.02,(-.25,0,0),2)
    return f
@objet
def enregistrement():
    f=Forme();f.boite('blancM',(0,.52,0),(1.7,1.04,.6),.02);f.boite('bleuA',(0,.52,.305),(1.6,.5,.01),0);f.boite('noir',(0,1.06,.03),(1.8,.05,.72),.01);f.boite('noir',(-.4,1.3,-.05),(.5,.32,.03),.01,(0,P,0));f.boite('ecranA',(-.4,1.3,-.07),(.46,.28,.004),0);f.boite('noir',(-.4,1.12,-.05),(.05,.12,.05),0);f.boite('acier',(1.35,.16,0),(.9,.32,.75),.02);f.boite('noir',(1.35,.33,0),(.8,.02,.7),0);return f
@objet
def tapis():
    f=Forme();n=40;a,b=3.2,1.0
    pt=lambda t,k:((C(t)*b*k+ (a if C(t)>0 else -a) if abs(C(t))>1e-9 else 0),S(t)*b*k)
    f.boite('acier',(0,.18,0),(6.4,.36,2.7),.03);f.boite('caoutchouc',(0,.38,0),(6.4,.05,2.5),.01);f.boite('acier',(0,.5,0),(5.4,.3,.8),.04);[f.cyl('acier',(x,.18,0),1.35,.36,n=32) for x in(-3.2,3.2)];[f.cyl('caoutchouc',(x,.38,0),1.25,.05,n=32) for x in(-3.2,3.2)];[f.boite('noir',(-3.1+i*.4,.407,z),(.02,.004,.75),0) for i in range(17) for z in(-.82,.82)];return f
def _valise(c):
    f=Forme();f.boite(c,(0,.36,0),(.44,.62,.24),.035,seg=3);[f.boite('noir',(x,.36,.121),(.015,.56,.006),0) for x in(-.14,-.05,.05,.14)];[f.cyl('noir',(x,.03,z),.03,.03,'x',10) for x in(-.17,.17) for z in(-.07,.07)];[f.barre('acier',(x,.66,-.08),(x,.95,-.08),.008,6) for x in(-.09,.09)];f.boite('noir',(0,.96,-.08),(.22,.03,.03),.008);return f
L['valise']=_valise('bleuA');L['valiseR']=_valise('rougeM')
@objet
def portique():
    f=Forme();[f.boite('grisC',(x,1.1,0),(.14,2.2,.6),.03,seg=2) for x in(-.55,.55)];f.boite('grisC',(0,2.27,0),(1.24,.2,.6),.03,seg=2);f.boite('neonB',(0,2.27,.302),(.3,.05,.004),0);return f
@objet
def scanner():
    f=Forme();f.boite('grisC',(0,.95,0),(1.1,1.2,1.5),.04,seg=2);f.boite('noir',(0,.85,0),(.75,.55,1.52),.01);f.boite('caoutchouc',(0,.62,0),(.7,.05,3.6),.01);f.boite('acier',(0,.4,0),(.84,.4,3.6),.02);f.boite('noir',(.5,1.75,0),(.05,.36,.5),.01);f.boite('ecranA',(.53,1.75,0),(.004,.3,.44),0);return f
@objet
def borne():
    f=Forme();f.cyl('acier',(0,.02,0),.18,.04,n=20);f.cyl('acier',(0,.5,0),.03,.95,n=10);f.cyl('noir',(0,.95,0),.045,.1,n=12);f.boite('bleuA',(.9,.9,0),(1.8,.05,.004),0);return f
@objet
def tracteurB():
    f=Forme();f.boite('jauneM',(0,.65,0),(1.3,.6,2.6),.06,seg=2);f.boite('noir',(0,1.05,-.2),(.6,.14,.5),.03);f.boite('noir',(0,1.35,-.48),(.6,.5,.1),.03);f.barre('noir',(0,.95,.55),(0,1.35,.3),.03,8);f.cyl('noir',(0,1.38,.28),.17,.03,n=20,r=(.6,0,0));[_roue(f,x,.33,z,.33,.22) for x in(-.6,.6) for z in(-.85,.85)];return f
@objet
def chariotB():
    f=Forme();f.boite('grisF',(0,.5,0),(1.5,.1,3),.02);[f.boite('grisF',(x,1.15,z),(.05,1.3,.05),0) for x in(-.7,.7) for z in(-1.45,1.45)];f.boite('toileB',(0,1.82,0),(1.55,.05,3.05),.02);r=random.Random(3);[_roue(f,x,.22,z,.22,.14) for x in(-.65,.65) for z in(-1,1)];[f.boite(r.choice(['noir','bleuA','rougeM','cuir','vertA']),(r.uniform(-.25,.25),.7+k*.3,-1.1+i*.5),(r.uniform(.6,1),.28,.42),.04,(0,r.uniform(-.2,.2),0),2) for i in range(5) for k in range(3) if r.random()<.85];return f
# ================================================================ gare
@objet
def voie():
    f=Forme();[f.boite('beton2',(0,.05,-4.75+i*.6),(2.5,.14,.24),.02) for i in range(17)]
    for s in(-1,1): f.boite('rouille',(s*.72,.14,0),(.13,.02,10),0);f.boite('rouille',(s*.72,.2,0),(.02,.12,10),0);f.boite('acier',(s*.72,.275,0),(.07,.04,10),.008)
    return f
@objet
def bogie():
    f=Forme();f.boite('noir',(0,.62,0),(2.3,.18,2.6),.03);[f.cyl('grisF',(s*.75,.72-.0,z),.42,.13,'x',26) for s in(-1,1) for z in(-.9,.9)];[f.cyl('rouille',(s*.83,.72,z),.18,.06,'x',16) for s in(-1,1) for z in(-.9,.9)];[f.cyl('noir',(0,.72,z),.07,1.6,'x',10) for z in(-.9,.9)];return f
def _toitW(m):
    f=Forme();n=10;G=lambda k:[[(1.5*C(P*j/n)*(1-k),(.42-k*.3)*S(P*j/n)**.7,z) for j in range(n+1)] for z in(-8,8)];nappe(f,m,G(0),60,True)
    for z,s in((-8,-1),(8,1)): f.profil(m,[(1.5*C(P*j/n),.42*S(P*j/n)**.7) for j in range(n+1)],.05,(0,0,z),0,(0,P/2,0))
    [f.boite('grisF',(0,.44,z),(.8,.14,1.4),.03) for z in(-4,0,4)];return f
L['toitWagon']=_toitW('acier')
def _motrice(m,b):
    f=Forme();W=2.9;pr=[(5.6,.95),(5.75,1.5),(4.9,2.35),(3.2,3.35),(1.6,3.85),(-5.5,3.95),(-5.5,.75),(5.0,.75)];n=18
    # nez arrondi : sections qui se resserrent
    H=lambda z:np.interp(z,[-5.5,1.6,3.2,4.9,5.75,6.2],[3.95,3.85,3.4,2.45,1.75,1.3]);La=lambda z:np.interp(z,[-5.5,1.5,4,5.4,6.2],[1.45,1.45,1.3,.95,.35]);G=[]
    for z in(-5.5,-3,-.5,1.6,2.4,3.2,4,4.9,5.4,5.8,6.1,6.2):
        h,w=H(z),La(z);G.append([(w*np.sign(C(P*j/n))*abs(C(P*j/n))**.55,.75+(h-.75)*S(P*j/n)**.6,z) for j in range(n+1)])
    pe=Peau()
    for i in range(len(G)-1):
        for j in range(n):
            y=(G[i][j][1]+G[i][j+1][1])/2;z=(G[i][0][2]+G[i+1][0][2])/2;k=m if y>1.55 or z>5 else b;k='ecran' if 2.3<z<4.6 and y>2.35 and 2<j<n-3 else k;V=np.array([G[i][j],G[i][j+1],G[i+1][j+1],G[i+1][j]]);pe.face(k,V)
    pe.verse(f)
    f.boite(m,(0,2.3,-5.5),(2.86,3.0,.06),.02);f.boite('noir',(0,.6,0),(2.6,.36,10.6),.03);[f.boite('lampeF',(s*.62,1.42,5.72),(.3,.12,.35),.03) for s in(-1,1)];[f.boite('ecran',(s*1.462,2.75,z),(.02,.6,1.0),.01) for s in(-1,1) for z in(-3.8,1.4)];[f.boite('noir',(s*1.46,2.3,-1.6+i*.35),(.02,1.1,.16),0) for s in(-1,1) for i in range(5)];f.barre('grisF',(0,3.95,-3),(0,4.5,-2.2),.03,6);f.barre('grisF',(0,4.5,-2.2),(0,5.1,-3),.03,6);f.boite('grisF',(0,5.12,-3),(1.7,.05,.3),.01);return f
L['motrice']=_motrice('blancM','bleuA');L['motriceR']=_motrice('grisC','rougeM')
@objet
def horlogeG():
    f=Forme();f.cyl('noir',(0,-.3,0),.02,.6,n=8);f.cyl('noir',(0,-.95,0),.42,.16,'z',32,b=.02);
    for s in(-1,1): f.cyl('lampeF',(0,-.95,s*.082),.37,.004,'z',32);[f.boite('noir',(S(i*P/6)*.32,-.95+C(i*P/6)*.32,s*.087),(.018 if i%3 else .03,.07,.004),0,(0,0,-i*P/6)) for i in range(12)];f.barre('noir',(0,-.95,s*.09),(s*.13,-.78,s*.09),.012,5);f.barre('noir',(0,-.95,s*.09),(s*-.2,-1.12,s*.09),.008,5)
    return f
@objet
def ferme():
    """arche métallique de halle, portée 20 m"""
    f=Forme();n=16;pt=lambda a,R,h:(C(a)*R,S(a)*h,0);A=[P*i/n for i in range(n+1)]
    for i in range(n): f.barre('vertF',pt(A[i],10,4.4),pt(A[i+1],10,4.4),.07,6);f.barre('vertF',pt(A[i],9.4,3.8),pt(A[i+1],9.4,3.8),.05,6);f.barre('vertF',pt(A[i],9.4,3.8),pt(A[i+1],10,4.4),.03,5);f.barre('vertF',pt(A[i],9.4,3.8),pt(A[i],10,4.4),.03,5)
    return f
@objet
def poteauF():
    f=Forme();f.boite('vertF',(0,.2,0),(.5,.4,.5),.03);tour(f,'vertF',[(.4,.19),(.5,.13),(4.0,.11),(4.1,.18),(4.2,.2)],14);[f.barre('vertF',(0,3.4,0),(x,4.2,z),.035,6) for x,z in((.8,0),(-.8,0),(0,.8),(0,-.8))];return f
@objet
def billets():
    f=Forme();f.boite('bleuA',(0,.95,0),(.75,1.9,.5),.03,seg=2);f.boite('ecranA',(0,1.3,.252),(.46,.34,.004),0);f.boite('noir',(0,.95,.252),(.46,.16,.006),0);f.boite('noir',(0,.55,.252),(.34,.12,.02),.01);f.boite('lampeF',(0,1.72,.252),(.6,.14,.004),0);return f
@objet
def heurtoir():
    f=Forme();f.boite('rougeM',(0,1.0,0),(2.4,.35,.25),.02);[f.barre('noir',(x,.95,0),(x,.1,-1.6),.07,8) for x in(-.75,.75)];[f.boite('noir',(x,.5,0),(.16,1.0,.16),.01) for x in(-.75,.75)];[f.cyl('acier',(x,1.0,.25),.18,.25,'z',16) for x in(-.75,.75)];return f
@objet
def kiosque():
    f=Forme();f.boite('vertF',(0,.5,0),(2.6,1.0,1.7),.02);f.boite('vertF',(0,1.65,-.8),(2.6,1.4,.08),0);[f.boite('vertF',(x,1.65,0),(.08,1.4,1.7),0) for x in(-1.26,1.26)];f.boite('vertF',(0,2.42,.1),(3.0,.14,2.3),.04);f.boite('gLaiton',(0,2.5,.1),(2.4,.08,1.8),.03);r=random.Random(8);[f.boite(r.choice(['rougeM','jauneM','bleuA','blancM','livreV']),(-1.1+i*.23,1.06+(j*.05),.5-j*.34),(.2,.02,.28),0,(.5,0,0)) for i in range(10) for j in range(3)];[f.boite(r.choice(['rougeM','jauneM','bleuA','blancM','orangeV']),(-1.1+i*.23,1.35+j*.3,-.74),(.19,.26,.02),0) for i in range(10) for j in range(3)];return f
# ================================================================ sport
@objet
def panierB():
    f=Forme();f.boite('noir',(0,.2,-1.4),(1.2,.4,1.2),.05,seg=2);f.boite('noir',(0,1.6,-1.2),(.2,2.6,.2),.02);f.barre('noir',(0,2.7,-1.2),(0,3.3,-.1),.07,8);f.boite('ecran2',(0,3.4,0),(1.8,1.05,.04),.01);[f.boite('blancM',(0,y,.022),(1.8,.05,.006),0) for y in(2.9,3.9)];[f.boite('blancM',(x,3.4,.022),(.05,1.05,.006),0) for x in(-.88,.88)];[f.boite('orangeV',(x,3.27,.024),(.04,.45,.006),0) for x in(-.3,.3)];[f.boite('orangeV',(0,y,.024),(.6,.04,.006),0) for y in(3.05,3.49)]
    for i in range(16):
        a,b=i*P/8,(i+1)*P/8;c=lambda t,R,y:(C(t)*R,y,.38+S(t)*R);f.barre('orangeV',c(a,.23,3.05),c(b,.23,3.05),.012,6);f.barre('blancM',c(a,.23,3.05),c(b,.18,2.8),.004,3);f.barre('blancM',c(b,.23,3.05),c(a,.18,2.8),.004,3);f.barre('blancM',c(a,.18,2.8),c(b,.13,2.6),.004,3);f.barre('blancM',c(b,.18,2.8),c(a,.13,2.6),.004,3)
    f.boite('orangeV',(0,3.05,.1),(.2,.06,.16),0);return f
@objet
def butS():
    f=Forme();[f.boite('blancM',(x,1.0,0),(.08,2.0,.08),.01) for x in(-1.54,1.54)];f.boite('blancM',(0,2.04,0),(3.16,.08,.08),.01);[f.barre('blancM',(x,2.04,0),(x,.03,-1),.02,6) for x in(-1.54,1.54)];f.barre('blancM',(-1.54,.03,-1),(1.54,.03,-1),.02,6)
    for i in range(22): x=-1.5+i*.143;f.barre('blancM',(x,2.02,0),(x,.03,-1),.004,3)
    for j in range(11): t=j/11;f.barre('blancM',(-1.54,2.04-t*2,-t),(1.54,2.04-t*2,-t),.004,3)
    return f
@objet
def filetT():
    f=Forme();[f.cyl('vertF',(x,.55,0),.05,1.1,n=10) for x in(-4.2,4.2)];f.boite('blancM',(0,1.0,0),(8.4,.07,.02),0);[f.barre('noir',(-4.2,.08+j*.11,0),(4.2,.08+j*.11,0),.004,3) for j in range(9)];[f.barre('noir',(-4.2+i*.14,.05,0),(-4.2+i*.14,1.0,0),.004,3) for i in range(61)];return f
@objet
def gradins():
    f=Forme()
    for k in range(4): f.boite('beton2',(0,.2+k*.2,-k*.8),(6,.4+k*.4,.8),.01);[f.boite('bleuA' if (i+k)%3 else 'rougeM',(-2.7+i*.6,.45+k*.4,-k*.8),(.46,.08,.42),.02) for i in range(10)];[f.boite('bleuA' if (i+k)%3 else 'rougeM',(-2.7+i*.6,.6+k*.4,-k*.8-.2),(.46,.3,.04),.02) for i in range(10)]
    return f
@objet
def casiers():
    f=Forme();f.boite('bleuA',(0,.95,0),(1.8,1.9,.5),.01)
    for i in range(4):
        x=-.675+i*.45
        for y in(.5,1.4): f.boite('bleuA',(x,y,.252),(.42,.86,.02),.006);f.boite('noir',(x+.15,y,.266),(.03,.09,.02),.003);[f.boite('noir',(x,y+.28+k*.04,.263),(.2,.012,.002),0) for k in range(4)]
    return f
@objet
def bancV():
    f=Forme();[f.boite('chene',(0,.45,-.13+i*.13),(2.2,.035,.11),.006) for i in range(3)];[f.boite('acier',(x,.22,0),(.05,.44,.34),.005) for x in(-.9,.9)];return f
@objet
def toboggan():
    """grand toboggan de piscine : tour de 4,2 m, glissière en spirale"""
    f=Forme();n=70
    pts=[]
    for i in range(n+1):
        t=i/n;a=t*2*P*1.6;R=2.6;pts.append((C(a)*R-2.6,4.25-3.75*t,S(a)*R,a))
    for m,r0,inv in(('jauneM',.62,False),('orangeV',.68,True)):
        G=[]
        for x,y,z,a in pts: G.append([(x+C(a)*S(b)*r0,y+r0-C(b)*r0,z+S(a)*S(b)*r0) for b in np.linspace(-1.75,1.75,9)])
        nappe(f,m,G,70,inv)
    [f.cyl('blancM',(pts[i][0],pts[i][1]/2,pts[i][2]),.08,pts[i][1],n=10) for i in(10,24,38,52)];return f
@objet
def plongeoir():
    f=Forme();[f.boite('blancM',(x,1.2,-1),(.1,2.4,.1),.01) for x in(-.4,.4)];f.boite('blancM',(0,2.4,-.4),(1.0,.1,1.6),.02);f.boite('bleuA',(0,2.5,1.2),(.6,.06,4),.02);[f.boite('acier',(x,2.95,-.4),(.04,.04,1.6),0) for x in(-.48,.48)];[f.boite('acier',(0,.3+i*.32,-1.05),(.8,.03,.05),0) for i in range(7)];return f
@objet
def transat():
    f=Forme();f.boite('blancM',(0,.32,.25),(.62,.05,1.2),.02);f.boite('blancM',(0,.58,-.62),(.62,.05,.75),.02,(.75,0,0));[f.boite('blancM',(x,.16,z),(.05,.32,.05),0) for x in(-.27,.27) for z in(-.3,.75)];f.boite('toileB',(0,.355,.25),(.5,.03,1.1),.01);return f
@objet
def tapisC():
    f=Forme();f.boite('noir',(0,.12,0),(.85,.2,1.9),.04,seg=2);f.boite('caoutchouc',(0,.225,.05),(.55,.02,1.6),0);[f.barre('grisF',(x,.2,-.75),(x,1.2,-.85),.03,8) for x in(-.38,.38)];f.boite('noir',(0,1.25,-.82),(.85,.3,.1),.04,(-.4,0,0),2);f.boite('ecranA',(0,1.27,-.765),(.3,.16,.004),0,(-.4,0,0));[f.boite('noir',(x,1.05,-.5),(.05,.05,.7),.01) for x in(-.38,.38)];return f
@objet
def haltere():
    f=Forme();f.boite('noir',(0,.42,.1),(.35,.1,1.3),.04,seg=2);[f.boite('grisF',(0,.2,z),(.5,.4,.06),.01) for z in(-.4,.6)];[f.boite('grisF',(x,.6,-.6),(.06,1.2,.06),.01) for x in(-.55,.55)];f.cyl('acier',(0,1.2,-.6),.015,2.1,'x',10);[f.cyl('noir',(s*x,1.2,-.6),R,.05,'x',22,b=.01) for s in(-1,1) for x,R in((.8,.22),(.87,.22),(.94,.16))];return f
def _ballon(m,n2):
    f=Forme();f.sph(m,(0,.12,0),.12,16);[f.cyl(n2,(0,.12,0),.121,.006,a,20) for a in 'xyz'];return f
L['ballonB']=_ballon('orangeV','noir');L['ballonF']=_ballon('blancM','noir')
# ================================================================ château
@objet
def torche():
    f=Forme();f.boite('noir',(0,-.1,.03),(.1,.3,.05),.01);f.barre('noir',(0,-.15,.05),(0,.05,.22),.018,6);f.barre('planches',(0,-.1,.18),(0,.3,.3),.03,8);f.cyl('noir',(0,.3,.3),.055,.1,n=10,R2=.07);return f
@objet
def canon():
    f=Forme();pr=[(-1.0,.05),(-.95,.2),(-.8,.24),(-.2,.21),(.7,.15),(.85,.18),(.95,.17)];nappe(f,'gAcier_u',[[(C(-j*2*P/20)*R,.72+S(-j*2*P/20)*R+z*.08,z) for j in range(20)] for z,R in pr],50,False,True);f.cyl('noir',(0,.8,.93),.1,.05,'z',16);[f.profil('planches',[(-1.3,.1),(-1.3,.3),(.4,.75),(.5,.35)],.1,(x,0,0),.01) for x in(-.26,.26)]
    for x in(-.42,.42): f.cyl('planches',(x,.42,.15),.42,.09,'x',24,b=.01);f.cyl('noir',(x,.42,.15),.435,.05,'x',24);f.cyl('noir',(x,.42,.15),.09,.14,'x',12)
    return f
@objet
def boulets():
    f=Forme();[f.sph('noir',((i-(n-1)/2)*.22,.11+k*.17,(j-(n-1)/2)*.22),.11,12) for k,n in enumerate((3,2,1)) for i in range(n) for j in range(n)];return f
@objet
def trone():
    f=Forme();f.boite('noyer',(0,.28,0),(.9,.56,.8),.02);f.boite('velours',(0,.6,.03),(.7,.1,.66),.04,seg=2);f.boite('noyer',(0,1.25,-.36),(.9,1.6,.12),.02);f.boite('velours',(0,1.2,-.29),(.6,1.0,.05),.03,seg=2);[f.boite('noyer',(x,.8,.02),(.12,.12,.72),.02) for x in(-.42,.42)];[f.boite('noyer',(x,1.15,-.36),(.14,1.95,.16),.02) for x in(-.44,.44)];[f.sph('gLaiton',(x,2.2,-.36),.09,12) for x in(-.44,.44)];f.profil('gLaiton',[(-.4,2.03),(0,2.45),(.4,2.03)],.08,(0,0,-.36),.01,(0,P/2,0));return f
def _banniere(m):
    f=Forme();G=[[(-.55+j*.11,-i*.28,.05+.035*S(j*1.3+i*.4)) for j in range(11)] for i in range(9)];G.append([(-.55+j*.11,-2.24-.4*(1-abs(j-5)/5),.05) for j in range(11)]);nappe(f,m,G,70);nappe(f,m,[[(x,y,z-.012) for x,y,z in l] for l in G],70,True);f.cyl('noir',(0,.03,.05),.02,1.3,'x',8);f.cyl('gLaiton',(0,-1.0,.1),.26,.01,'z',24);f.boite('noir',(0,-1.0,.107),(.06,.34,.006),0);f.boite('noir',(0,-.95,.107),(.26,.06,.006),0);return f
L['banniereR']=_banniere('toileR');L['banniereB']=_banniere('toileB')
@objet
def armure():
    f=Forme();f.boite('noyer',(0,.08,0),(.6,.16,.6),.02);[f.cyl('acier',(x,.5,0),.07,.7,n=14,R2=.1) for x in(-.13,.13)];[f.boite('acier',(x,.2,.06),(.13,.1,.3),.03,seg=2) for x in(-.13,.13)];tour(f,'acier',[(.82,.2),(.95,.17),(1.15,.24),(1.4,.25),(1.5,.14)],18);[f.sph('acier',(x,1.42,0),.12,12) for x in(-.29,.29)];[f.barre('acier',(x,1.4,0),(x*1.15,1.0,.05),.055,10) for x in(-.31,.31)];[f.barre('acier',(x*1.15,1.0,.05),(x*.5,.98,.28),.05,10) for x in(-.31,.31)];f.sph('acier',(0,1.67,0),.14,16,(1,1.2,1.1));f.boite('noir',(0,1.68,.145),(.17,.018,.03),0);f.cyl('rougeM',(0,1.9,-.03),.03,.18,n=8,R2=.01);f.boite('acier',(0,.75,.3),(.07,1.0,.015),.004);f.boite('gLaiton',(0,1.2,.3),(.3,.04,.03),.005);return f
@objet
def tonneau():
    f=Forme();tour(f,'planches',[(0,.27),(.2,.33),(.45,.36),(.7,.33),(.9,.27)],22);f.cyl('planches',(0,.88,0),.265,.02,n=22);f.cyl('planches',(0,.01,0),.265,.02,n=22);[tour(f,'noir',[(y-.025,R),(y+.025,R)],22) for y,R in((.1,.31),(.28,.352),(.62,.352),(.8,.31))];return f
@objet
def puits():
    f=Forme();n=20;tour(f,'moellon',[(0,1.05),(.85,1.05),(.9,1.1),(1.0,1.1),(1.0,.75),(.2,.75)],n);f.cyl('eau2',(0,.35,0),.76,.02,n=n);[f.boite('planches',(x,1.7,0),(.14,1.6,.14),.01) for x in(-.95,.95)];f.cyl('planches',(0,1.9,0),.09,1.8,'x',12);[f.boite('planchesB',(0,2.62,s*.42),(2.4,.05,1.15),.01,(s*.65,0,0)) for s in(-1,1)];f.barre('jute',(0,1.9,.09),(0,1.2,.09),.015,6);f.cyl('planches',(0,1.05,.09),.15,.3,n=14,R2=.18);return f
@objet
def charretteF():
    f=Forme();f.boite('planches',(0,.85,0),(1.5,.08,2.6),.01);[f.boite('planches',(x,1.1,0),(.05,.45,2.6),.01) for x in(-.74,.74)];[f.barre('planches',(x,.8,1.2),(x*.8,.35,3.1),.05,8) for x in(-.55,.55)]
    for x in(-.9,.9):
        f.parts.append(('planches',*(lambda G:(np.array(G),[[i*2,i*2+1,(i*2+3)%len(G),(i*2+2)%len(G)] for i in range(len(G)//2)]))([(x,.62+C(i*P/12)*R,S(i*P/12)*R) for i in range(24) for R in(.52,.62)]),30));f.parts.append(('planches',*(lambda G:(np.array(G),[[i*2,i*2+1,(i*2+3)%len(G),(i*2+2)%len(G)][::-1] for i in range(len(G)//2)]))([(x+.06,.62+C(i*P/12)*R,S(i*P/12)*R) for i in range(24) for R in(.52,.62)]),30));nappe(f,'noir',[[(x-.01,.62+C(i*P/12)*.625,S(i*P/12)*.625),(x+.07,.62+C(i*P/12)*.625,S(i*P/12)*.625)] for i in range(25)],60);nappe(f,'noir',[[(x-.01,.62+C(i*P/12)*.625,S(i*P/12)*.625),(x+.07,.62+C(i*P/12)*.625,S(i*P/12)*.625)] for i in range(25)],60,True);[f.barre('planches',(x+.03,.62,0),(x+.03,.62+C(i*P/5)*.55,S(i*P/5)*.55),.025,6) for i in range(10)];f.cyl('noir',(x+.03,.62,0),.09,.2,'x',12)
    bosse(f,'paille',(0,1.25,0),(.68,.42,1.15),3,.2,16);return f
@objet
def bottes():
    f=Forme();r=random.Random(2);[f.boite('paille',(x,.22+k*.44,z),(1.1,.42,.55),.05,(0,r.uniform(-.06,.06),0),2) for k,L_ in enumerate((((-.56,-.3),(.56,-.3),(-.56,.3),(.56,.3)),((0,-.28),(0,.3)))) for x,z in L_];return f
@objet
def ratelier():
    f=Forme();[f.boite('planches',(0,y,0),(1.8,.07,.12),.01) for y in(.4,1.2)];[f.boite('planches',(x,.7,-.1),(.08,1.4,.08),.01) for x in(-.85,.85)]
    for i in range(6):
        x=-.7+i*.28;f.barre('planches',(x,.05,.12),(x,1.9,0),.017,6);(f.boite('acier',(x,2.02,-.01),(.05,.28,.012),.003) if i%2 else (f.boite('acier',(x+.09,1.8,0),(.18,.26,.015),.004),f.cyl('acier',(x,2.0,0),.014,.2,n=6,R2=.001)))
    return f
# ================================================================ centre commercial
def _mannequin(m,b):
    f=Forme();f.cyl('acier',(0,.015,0),.2,.03,n=20);[f.barre('cire',(x,.05,0),(x*.95,.85,0),.06,10) for x in(-.09,.09)];tour(f,m,[(.8,.17),(.95,.16),(1.15,.13),(1.35,.18),(1.46,.12)],16);tour(f,b,[(.45,.2),(.7,.19),(.98,.165)],16);f.cyl('cire',(0,1.5,0),.045,.12,n=10);f.sph('cire',(0,1.66,0),.1,14,(1,1.25,1.1));[f.barre(m,(s*.17,1.4,0),(s*.26,1.12,.02),.05,10) for s in(-1,1)];[f.barre('cire',(s*.26,1.12,.02),(s*.24,.86,.12),.036,8) for s in(-1,1)];return f
L['mannequin']=_mannequin('rougeM','noir');L['mannequinB']=_mannequin('bleuA','grisC')
@objet
def portant():
    f=Forme();f.cyl('acier',(0,1.45,0),.015,1.5,'x',8);[f.boite('acier',(x,.75,0),(.03,1.45,.03),0) for x in(-.74,.74)];[f.boite('acier',(x,.03,0),(.04,.04,.5),0) for x in(-.74,.74)];r=random.Random(4);[f.boite(r.choice(['rougeM','bleuA','blancM','noir','orangeV','livreV','jauneM']),(-.66+i*.085,1.08+r.uniform(-.03,.03),0),(.035,.65,.42),.012,(0,r.uniform(-.08,.08),0)) for i in range(16)];return f
@objet
def rayon():
    f=Forme();f.boite('blancM',(0,.08,0),(2.2,.16,.95),.01);f.boite('blancM',(0,.95,0),(2.2,1.8,.04),0);r=random.Random(7)
    for y in(.18,.65,1.1,1.52):
        f.boite('grisC',(0,y,0),(2.2,.03,.9),0)
        for s in(-1,1):
            x=-1.05
            while x<1: w=r.uniform(.12,.3);h=r.uniform(.16,.36);f.boite(r.choice(['rougeM','jauneM','bleuA','vertA','carton','orangeV','blancM','livreV']),(x+w/2,y+.015+h/2,s*r.uniform(.24,.3)),(w-.015,h,.24),0);x+=w
    return f
@objet
def arcade():
    f=Forme();f.profil('noir',[(-.4,0),(-.4,1.85),(.3,1.85),(.32,1.62),(.12,1.5),(-.02,1.05),(.42,.9),(.4,0)],.72,(0,0,0),.01);[f.profil('bleuA' if s>0 else 'rougeM',[(-.38,.04),(-.38,1.8),(.27,1.8),(.29,1.64),(.09,1.5),(-.05,1.03),(.39,.88),(.37,.04)],.01,(s*.362,0,0),0) for s in(-1,1)];f.boite('neonB',(0,1.73,.315),(.62,.17,.01),0,(.08,0,0));f.boite('ecranA',(0,1.27,.06),(.52,.4,.01),0,(-.3,0,0));f.boite('grisF',(0,.985,.2),(.66,.02,.36),0,(.33,0,0));f.cyl('noir',(-.18,1.06,.2),.012,.12,n=8);f.sph('rougeM',(-.18,1.13,.2),.03,10);[f.cyl(c,(.06+i*.09,1.01,.2),.025,.03,n=12,r=(.33,0,0)) for i,c in enumerate(('jauneM','neonR','neonB'))];return f
@objet
def jardiniere():
    f=Forme();f.cyl('blancM',(0,.3,0),.8,.6,n=32,b=.03,R2=.9);f.cyl('ecorce',(0,.59,0),.82,.02,n=32);r=random.Random(3);_tronc(f,'ecorce',[(0,.6,0),(.05,1.6,0),(0,2.6,0)],.1,.07);[_feuille(f,'palme',(0,2.6,0),i*2*P/13*2,.4+.9*i/13,1.7,.6,5,1.15) for i in range(13)];[_feuille(f,'feuille',(C(i)*.5,.6,S(i)*.5),i*1.0,.3+r.random()*.6,.5,.2,3) for i in range(14)];return f
@objet
def caisseEnr():
    f=Forme();f.boite('grisC',(0,.45,0),(.7,.9,2.4),.02);f.boite('caoutchouc',(0,.92,.4),(.5,.03,1.4),0);f.boite('acier',(0,.92,-.75),(.6,.03,.8),0);f.boite('noir',(-.2,1.2,-.4),(.34,.28,.04),.01,(0,.6,0));f.boite('ecranA',(-.19,1.2,-.375),(.3,.24,.004),0,(0,.6,0));f.cyl('noir',(-.2,1.0,-.4),.02,.2,n=8);return f
@objet
def caddie():
    f=Forme();[f.cyl('noir',(x,.06,z),.06,.03,'x',12) for x in(-.22,.22) for z in(-.32,.32)];[f.barre('acier',(x,.12,-.35),(x,.4,.4),.012,5) for x in(-.22,.22)]
    q=lambda x,y,z:(x*(1+.12*(y>.6)),y,z)
    for s in(-1,1):
        for j in range(4): y=.42+j*.16;f.barre('acier',q(s*.24,y,-.42),q(s*.24,y,.4),.006,4)
        for i in range(8): z=-.42+i*.117;f.barre('acier',q(s*.24,.42,z),q(s*.24,.92,z),.005,4)
    for z in(-.42,.4):
        for j in range(4): f.barre('acier',q(-.24,.42+j*.16,z),q(.24,.42+j*.16,z),.006,4)
        for i in range(5): f.barre('acier',q(-.24+i*.12,.42,z),q(-.24+i*.12,.92,z),.005,4)
    [f.barre('acier',(-.24+i*.08,.42,-.42),(-.24+i*.08,.42,.4),.005,4) for i in range(7)];f.cyl('rougeM',(0,1.02,.5),.018,.56,'x',10);return f
@objet
def parasol():
    f=Forme();f.cyl('beton2',(0,.04,0),.25,.08,n=20);f.cyl('blancM',(0,1.2,0),.022,2.4,n=8);n=8
    for i in range(n):
        a,b=i*2*P/n,(i+1)*2*P/n;m='toileR' if i%2 else 'cire';G=[[(0,2.5,0),(0,2.5,0)],[(C(a)*.7,2.32,S(a)*.7),(C(b)*.7,2.32,S(b)*.7)],[(C(a)*1.35,2.0,S(a)*1.35),(C(b)*1.35,2.0,S(b)*1.35)]];nappe(f,m,G,50);nappe(f,m,[[(x,y-.01,z) for x,y,z in l] for l in G],50,True)
    return f
# ================================================================ chantier
@objet
def grueTour():
    f=Forme();H=26;c=.8;f.boite('beton',(0,.3,0),(3.4,.6,3.4),.04)
    for x in(-c,c):
        for z in(-c,c): f.boite('jauneM',(x,H/2+.6,z),(.14,H,.14),0)
    n=17;h=H/n
    for i in range(n):
        y=.6+i*h
        for k in range(4):
            a,b=[(-c,-c),(c,-c),(c,c),(-c,c)][k],[(c,-c),(c,c),(-c,c),(-c,-c)][k];f.barre('jauneM',(a[0],y,a[1]),(b[0],y,b[1]),.035,4);f.barre('jauneM',(a[0],y,a[1]) if (i+k)%2 else (b[0],y,b[1]),(b[0],y+h,b[1]) if (i+k)%2 else (a[0],y+h,a[1]),.03,4)
    y=H+.6;f.boite('jauneM',(0,y+.5,0),(2.2,1,2.2),.05);f.boite('blancM',(1.9,y+.6,1),(1.5,2,1.6),.05);f.boite('ecran',(1.9,y+.8,1.82),(1.3,1.2,.02),0);tip=(0,y+6,0);[f.barre('jauneM',(x,y+1,z),tip,.07,6) for x in(-.8,.8) for z in(-.8,.8)]
    for z0,z1 in((1,26),(-1,-9)):
        s=1 if z1>0 else -1;m=int(abs(z1-z0)/1.6);[f.boite('jauneM',(x,y+1.2+dy,(z0+z1)/2),(.12,.12,abs(z1-z0)),0) for x,dy in((-.6,0),(.6,0),(0,1.1))]
        for i in range(m):
            a,b=z0+s*i*1.6,z0+s*(i+1)*1.6
            for x in(-.6,.6): f.barre('jauneM',(x,y+1.2,a),(0,y+2.3,(a+b)/2),.03,4);f.barre('jauneM',(0,y+2.3,(a+b)/2),(x,y+1.2,b),.03,4)
            f.barre('jauneM',(-.6,y+1.2,a),(.6,y+1.2,b),.03,4)
    f.barre('noir',tip,(0,y+2.3,18),.03,5);f.barre('noir',tip,(0,y+2.3,-8),.03,5);f.boite('beton',(0,y+.4,-7.6),(1.6,1.8,2.2),.03);[f.cyl('noir',(x,y-5.6,15),.015,13,n=5) for x in(-.2,.2)];f.boite('jauneM',(0,y-12.2,15),(.6,.7,.4),.05);return f
@objet
def pelleteuse():
    f=Forme()
    for s in(-1,1): f.profil('caoutchouc',[(-1.75,.35),(-1.45,.78),(1.45,.78),(1.75,.35),(1.45,.02),(-1.45,.02)],.5,(s*1.0,0,0),.05,(0,0,0));[f.cyl('grisF',(s*1.02,.4,z),.24,.52,'x',14) for z in(-1.35,-.65,0,.65,1.35)]
    f.boite('noir',(0,.72,0),(1.6,.3,2.2),.03);f.boite('jauneM',(0,1.35,-.5),(2.5,.9,2.9),.08,seg=2);f.boite('jauneM',(-.72,2.15,.35),(1.0,1.5,1.5),.06,seg=2);f.boite('ecran',(-.72,2.3,1.11),(.86,1.0,.02),0);[f.boite('ecran',(-.72+s*.51,2.3,.4),(.02,.9,1.1),0) for s in(-1,1)];f.boite('noir',(.4,1.95,-1.3),(1.4,.4,1.0),.05);[f.boite('noir',(.4+i*.2,2.0,-.75),(.1,.2,.02),0) for i in range(3)]
    f.profil('jauneM',[(.6,1.5),(2.6,3.75),(3.2,3.8),(3.0,3.4),(1.1,1.3)],.34,(.35,0,0),.02);f.profil('jauneM',[(2.7,3.9),(3.2,3.95),(4.6,1.75),(4.35,1.6)],.28,(.35,0,0),.02);f.barre('acier',(.35,1.8,1.4),(.35,2.95,2.4),.07,10);f.barre('acier',(.35,3.95,1.9),(.35,3.98,2.8),.06,10);f.profil('rouille',[(4.3,1.75),(4.8,1.6),(4.9,.75),(4.2,.35),(3.75,.75),(4.4,.85)],1.0,(.35,0,0),.02);[f.boite('acier',(-.05+i*.2,.62,3.68),(.08,.08,.25),.01) for i in range(5)];return f
@objet
def toupie():
    f=_fourgon('orangeV','toile');f.parts=[p for p in f.parts if p[0]!='toile'];nappe(f,'blancM',[[(C(-j*2*P/24)*R,1.95+z*-.1+S(-j*2*P/24)*R,z) for j in range(24)] for z,R in((-2.6,.45),(-2.0,.8),(-1.2,1.05),(-.5,.95),(-.05,.5))],50,False,True);f.cyl('noir',(0,2.21,-2.6),.42,.05,'z',20);f.boite('orangeV',(0,1.5,-2.65),(.5,.08,.9),.02,(.7,0,0));return f
@objet
def betonniere():
    f=Forme();tour(f,'orangeV',[(.75,.2),(.85,.38),(1.15,.42),(1.4,.25)],20);f.cyl('noir',(0,1.39,0),.23,.02,n=20);[f.barre('grisF',(s*.45,1.0,0),(s*.5,.05,.35*t),.03,6) for s in(-1,1) for t in(-1,1)];f.boite('grisF',(.55,.85,0),(.3,.45,.35),.03);[f.cyl('noir',(s*.55,.18,-.35),.18,.07,'x',16) for s in(-1,1)];return f
@objet
def parpaings():
    f=Forme();[f.boite('planches',(x,.05,0),(.1,.1,1),0) for x in(-.4,0,.4)];r=random.Random(4);[f.boite('beton2',(-.4+i*.4+r.uniform(-.01,.01),.2+k*.2,-.375+j*.25),(.39,.19,.2),.01) for k in range(5) for i in range(3) for j in range(4) if k<4 or r.random()<.5];return f
@objet
def fers():
    f=Forme();r=random.Random(5);[f.cyl('rouille',(r.uniform(-.25,.25),.12+r.uniform(0,.12),r.uniform(-.2,.2)),.012,5.5,'z',5) for i in range(26)];[f.boite('planches',(0,.05,z),(.9,.1,.1),0) for z in(-1.8,0,1.8)];return f
@objet
def attentes():
    """fers en attente en haut d'un poteau"""
    f=Forme();[f.cyl('rouille',(x,.4,z),.011,.8,n=5) for x in(-.13,0,.13) for z in(-.13,0,.13) if x or z];[f.boite('rouille',(0,y,0),(.3,.012,.3),0) for y in(.25,)];return f
@objet
def cone():
    f=Forme();f.boite('orangeV',(0,.02,0),(.36,.04,.36),.01);tour(f,'orangeV',[(.04,.14),(.26,.09)],16);tour(f,'blancM',[(.26,.09),(.4,.065)],16);tour(f,'orangeV',[(.4,.065),(.68,.02)],16);return f
@objet
def benne():
    f=Forme();f.profil('jauneM',[(-1.9,1.3),(-1.3,.1),(1.3,.1),(1.9,1.3)],1.7,(0,0,0),.02);f.boite('noir',(0,1.305,0),(1.55,.02,3.5),0);bosse(f,'beton2',(0,1.15,0),(.7,.35,1.5),6,.25,14);f.boite('jauneM',(0,1.3,1.85),(1.8,.1,.1),0);f.boite('jauneM',(0,1.3,-1.85),(1.8,.1,.1),0);return f
@objet
def tuyauxC():
    f=Forme()
    for x,y in((-1.05,.5),(0,.5),(1.05,.5),(-.52,1.4),(.52,1.4)):
        for R,inv in((.5,False),(.4,True)): nappe(f,'beton',[[(x+C(-j*2*P/22)*R,y+S(-j*2*P/22)*R,z) for j in range(22)] for z in(-1.25,1.25)],50,inv,True)
        for z,s in((-1.25,False),(1.25,True)): nappe(f,'beton',[[(x+C(-j*2*P/22)*R,y+S(-j*2*P/22)*R,z) for j in range(22)] for R in(.4,.5)],50,s,True)
    return f
@objet
def brouette():
    f=Forme();f.profil('vertA',[(-.4,.65),(-.3,.32),(.25,.32),(.5,.65)],.6,(0,0,0),.02);bosse(f,'sable',(0,.62,.02),(.24,.14,.36),5,.2,10);[f.barre('noir',(x,.33,.6),(x,.6,-.95),.018,6) for x in(-.25,.25)];f.cyl('noir',(0,.18,.62),.18,.08,'x',18);[f.barre('noir',(x,.4,-.3),(x,.02,-.4),.018,6) for x in(-.25,.25)];return f
@objet
def algeco():
    f=Forme();f.boite('blancM',(0,1.35,0),(2.4,2.5,6),.03);[f.boite('bleuA',(0,y,0),(2.46,.16,6.06),.02) for y in(.1,2.6)];[f.boite('bleuA',(x,1.35,z),(.16,2.6,.16),.02) for x in(-1.17,1.17) for z in(-2.97,2.97)];[f.boite('ecran',(1.202,1.5,z),(.02,.9,1.2),0) for z in(-1.8,.2)];f.boite('grisC',(1.205,1.1,2),(.03,2.0,.9),.01);f.boite('noir',(1.23,1.1,1.65),(.03,.03,.12),0);return f
# ================================================================ western
@objet
def diligence():
    f=Forme();f.boite('rougeM',(0,1.55,0),(1.5,1.3,2.2),.12,seg=3);f.boite('noir',(0,2.25,0),(1.6,.08,2.4),.03);f.boite('noir',(0,.85,.1),(.9,.12,3.6),.02);f.boite('cuir',(0,1.55,1.5),(1.2,.14,.5),.04);f.boite('noir',(0,1.1,1.75),(1.2,.05,.5),.01);[f.boite('gLaiton',(s*.752,1.2,0),(.01,.03,2.0),0) for s in(-1,1)];[f.boite('ecran',(s*.755,1.75,z),(.01,.45,.45),0) for s in(-1,1) for z in(-.65,0,.65)];[f.boite('cuir',(x,2.42,z),(.5,.28,.6),.04) for x,z in((-.4,-.6),(.4,-.5),(-.2,.3))]
    for z,R in((-1.1,.75),(1.35,.55)):
        for s in(-1,1):
            x=s*.95
            for k,q in((x-.04,True),(x+.04,False)): nappe(f,'jauneB',[[(k,R+C(i*P/12)*r,z+S(i*P/12)*r) for r in(R-.09,R)] for i in range(25)],30,q)
            nappe(f,'noir',[[(x-.05,R+C(i*P/12)*R,z+S(i*P/12)*R),(x+.05,R+C(i*P/12)*R,z+S(i*P/12)*R)] for i in range(25)],60);[f.barre('jauneB',(x,R,z),(x,R+C(i*P/6)*R*.95,z+S(i*P/6)*R*.95),.022,5) for i in range(12)];f.cyl('noir',(x,R,z),.1,.22,'x',12)
    f.barre('planches',(0,.6,1.9),(0,.55,4.2),.05,8);return f
@objet
def abreuvoir():
    f=Forme();f.boite('planches',(0,.12,0),(2.2,.06,.7),0);[f.boite('planches',(0,.32,z),(2.2,.5,.06),.01) for z in(-.35,.35)];[f.boite('planches',(x,.32,0),(.06,.5,.7),.01) for x in(-1.08,1.08)];f.boite('eau2',(0,.46,0),(2.1,.01,.64),0);[f.boite('noir',(x,.32,0),(.04,.52,.8),0) for x in(-.6,.6)];return f
@objet
def attache():
    f=Forme();[f.cyl('planches',(x,.55,0),.06,1.1,n=10) for x in(-1.2,1.2)];f.cyl('planches',(0,.98,0),.045,2.8,'x',10);return f
@objet
def eolienne():
    f=Forme();H=8.5
    for x in(-1,1):
        for z in(-1,1): f.barre('planches',(x*1.1,0,z*1.1),(x*.2,H,z*.2),.07,6)
    for i in range(5):
        k=lambda t:1.1-.9*t;t0,t1=i/5,(i+1)/5
        for a,b in(((-1,-1),(1,-1)),((1,-1),(1,1)),((1,1),(-1,1)),((-1,1),(-1,-1))): f.barre('planches',(a[0]*k(t0),H*t0,a[1]*k(t0)),(b[0]*k(t1),H*t1,b[1]*k(t1)),.035,5);f.barre('planches',(a[0]*k(t1),H*t1,a[1]*k(t1)),(b[0]*k(t1),H*t1,b[1]*k(t1)),.035,5)
    f.cyl('rouille',(0,H+.3,.3),.12,.9,'z',10);[f.boite('tole',(C(i*P/8)*.95,H+.3+S(i*P/8)*.95,.78),(1.3,.26,.012),0,(0,0,0) if i%8==0 else (.0,0,i*P/8)) for i in range(16)];f.barre('rouille',(0,H+.3,-.1),(0,H+.3,-1.7),.03,6);f.boite('rouille',(0,H+.4,-1.9),(.02,.8,1.0),.005);return f
@objet
def pianoD():
    f=Forme();f.boite('noyer',(0,.65,-.1),(1.5,1.3,.45),.02);f.boite('noyer',(0,.72,.22),(1.5,.1,.35),.01);f.boite('cire',(0,.78,.27),(1.36,.02,.18),0);[f.boite('noir',(-.62+i*.052,.795,.23),(.02,.015,.1),0) for i in range(24) if i%7 not in(2,6)];[f.boite('noyer',(x,.35,.32),(.08,.7,.08),.01) for x in(-.68,.68)];return f
@objet
def coffre():
    f=Forme();f.boite('gAcier_u',(0,.7,0),(1.0,1.4,.8),.03);f.boite('grisF',(0,.72,.41),(.84,1.2,.03),.01);f.cyl('gLaiton',(.1,.85,.44),.08,.04,'z',20);[f.barre('acier',(-.15,.62,.45),(-.15+C(a)*.13,.62+S(a)*.13,.45),.015,6) for a in(0,2.1,4.2)];f.boite('gLaiton',(0,1.2,.428),(.5,.1,.004),0);return f
@objet
def cellule():
    f=Forme();[f.boite('noir',(0,y,0),(2.6,.07,.06),0) for y in(.05,1.3,2.55)];[f.cyl('noir',(-1.25+i*.125,1.3,0),.014,2.5,n=6) for i in range(21)];return f
def _mesa(seed):
    f=Forme();r=np.random.RandomState(seed);n=44;ph=r.rand(6)*6.28;am=r.rand(6);G=[]
    for y,R in((-.02,1.9),(.18,1.45),(.34,1.18),(.36,1.0),(.62,.95),(.64,.9),(.93,.86),(1.0,.8),(1.02,.02)):
        L_=[]
        for j in range(n): a=j*2*P/n;q=1+sum(am[k]*S(a*(k+2)+ph[k])/(k+3) for k in range(6))*.5+(.05*S(j*2.4+y*3) if .3<y<.99 else 0);L_.append((C(a)*R*q,y*(1+.05*S(a*3+ph[0])),S(a)*R*q*.8))
        G.append(L_)
    return nappe(f,'roche2',G,30,False,True)
L['mesa']=_mesa(2);L['mesa2']=_mesa(7)
# ================================================================ divers
def _bus():
    f=Forme();W=2.4;f.profil('rougeM',[(4.4,.45),(4.5,2.2),(4.35,4.2),(-4.35,4.25),(-4.45,.45)],W,b=.1,seg=2)
    for s in(-1,1):
        for y in(1.35,3.0): f.boite('ecran',(s*(W/2+.002),y+.35,-.3 if y<2 else 0),(.02,.75,7.2 if y<2 else 8.2),.01);[f.boite('rougeM',(s*(W/2+.012),y+.35,-3.6+i*1.2),(.012,.76,.09),0) for i in range(7)]
        f.boite('cire',(s*(W/2+.004),2.35,0),(.012,.1,8.4),0);[(f.cyl('noir',(s*(W/2-.1),.5,z),.6,.24,'x',26),_roue(f,s*(W/2-.08),.48,z,.48,.26)) for z in(2.9,-2.8)];f.boite('lampeF',(s*.85,.9,4.49),(.26,.2,.04),.02);f.boite('neonR',(s*.95,1.0,-4.46),(.16,.3,.04),.01)
    f.boite('ecran',(0,1.75,4.5),(2.1,.95,.05),.02,(-.03,0,0));f.boite('ecran',(0,3.45,4.42),(2.1,.8,.05),.02,(-.07,0,0));f.boite('noir',(0,2.55,4.5),(1.5,.3,.05),.01);f.boite('jauneM',(0,2.55,4.53),(1.1,.16,.004),0);f.boite('noir',(0,.45,0),(W-.1,.2,8.7),.02);return f
L['bus']=_bus()
def _epave():
    f=Forme();o=L['voiture'];g={'conteneurB':'rouille','ecran':'charbon','lampeF':'charbon','rougeM':'charbon','blancM':'rouille','grisC':'rouille'}
    for p in o.parts: f.parts.append((g.get(p[0],p[0]),*p[1:]))
    return f
L['epave']=_epave()
def _voitC(a):
    f=Forme()
    for p in L['voiture'].parts: f.parts.append((a if p[0]=='conteneurB' else p[0],*p[1:]))
    return f
L['voitureR']=_voitC('rougeM');L['voitureN']=_voitC('laque');L['taxi']=_voitC('jauneM')
@objet
def feuR():
    f=Forme();f.cyl('noir',(0,1.6,0),.06,3.2,n=12);f.boite('noir',(0,3.0,.12),(.3,.85,.2),.03);[f.cyl(c,(0,3.27-i*.27,.225),.09,.01,'z',18) for i,c in enumerate(('neonR','ecran','ecran'))];return f
@objet
def bateau():
    f=Forme();G=[]
    for z,w,h in((-3.2,.95,.9),(-2,1.15,.85),(0,1.25,.85),(1.8,1.0,.95),(2.9,.45,1.1),(3.4,.03,1.25)): G.append([(w*C(a)*(1 if S(a)>.02 else 1),h-(h+.25)*abs(S(a))**.7,z) for a in np.linspace(0,P,11)])
    nappe(f,'blancM',G,60);nappe(f,'planches',[[(x*.93,y+.05,z*.97) for x,y,z in l] for l in G],60,True);f.profil('blancM',[(1.25*C(a)*.76,.9-1.1*abs(S(a))**.7) for a in np.linspace(0,P,11)],.04,(0,0,-3.2),0,(0,P/2,0));[f.boite('planches',(0,.45,z),(1.9,.05,.3),.01) for z in(-1.8,-.2,1.3)];return f
