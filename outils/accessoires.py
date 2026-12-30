"""Bibliothèque d'accessoires. python3 accessoires.py -> accessoires.npz (pour les cartes) et ../jeu/modeles/objets.bin/.json (objets mobiles)."""
import math,random,json,struct,numpy as np
from forme import Forme
P=math.pi;L={}
def objet(f): L[f.__name__]=f();return f
@objet
def chaise():
    f=Forme()
    for x in(-.19,.19):
        f.boite('table',(x,.22,.19),(.04,.44,.04),.006);f.boite('table',(x,.45,-.19),(.04,.9,.04),.006,(-.06,0,0));f.boite('table',(x,.2,0),(.022,.03,.36),.004)
    f.boite('table',(0,.45,0),(.44,.035,.43),.012,seg=2)
    for y in(.62,.74,.86): f.boite('table',(0,y,-.2-(y-.45)*.06),(.36,.06,.02),.006,(-.06,0,0))
    f.boite('table',(0,.39,.19),(.36,.05,.02),.004);return f
@objet
def tabouret():
    f=Forme();f.cyl('table',(0,.7,0),.17,.04,b=.01)
    for i in range(4):
        a=i*P/2+P/4;f.barre('noir',(math.cos(a)*.12,.69,math.sin(a)*.12),(math.cos(a)*.2,0,math.sin(a)*.2),.013)
    for i in range(12):
        a=i*P/6;b=a+P/6;f.barre('noir',(math.cos(a)*.17,.25,math.sin(a)*.17),(math.cos(b)*.17,.25,math.sin(b)*.17),.009,6)
    return f
@objet
def table():
    f=Forme()
    for i in range(5): f.boite('table',(0,.74,-.32+i*.16),(1.5,.04,.155),.006)
    f.boite('table',(0,.68,-.33),(1.32,.08,.03),.005);f.boite('table',(0,.68,.33),(1.32,.08,.03),.005)
    for x in(-.67,.67):
        f.boite('table',(x,.68,0),(.03,.08,.66),.005)
        for z in(-.33,.33): f.boite('table',(x,.36,z),(.07,.72,.07),.008)
    return f
@objet
def tableRonde():
    f=Forme();f.cyl('marbre',(0,.735,0),.38,.03,n=32,b=.006);f.cyl('noir',(0,.37,0),.03,.7,n=14);f.cyl('noir',(0,.02,0),.23,.03,n=26,b=.008);return f
@objet
def chaiseBureau():
    f=Forme()
    for i in range(5):
        a=i*2*P/5;f.barre('noir',(0,.1,0),(math.cos(a)*.29,.075,math.sin(a)*.29),.018,8);f.sph('noir',(math.cos(a)*.29,.03,math.sin(a)*.29),.03,8)
    f.cyl('acier',(0,.25,0),.025,.32,n=12);f.boite('tissu',(0,.45,.01),(.5,.09,.48),.035,seg=3);f.boite('tissu',(0,.83,-.24),(.46,.56,.07),.03,(-.12,0,0),3);f.boite('noir',(0,.55,-.25),(.07,.3,.03),.008,(-.1,0,0))
    for x in(-.29,.29): f.boite('noir',(x,.66,.0),(.055,.03,.27),.012,seg=2);f.boite('noir',(x,.54,-.02),(.03,.24,.04),.006)
    return f
def _caisse(d):
    f=Forme();a=d/2;f.boite('caisse',(0,a,0),(d-.05,d-.05,d-.05),0);e=.028;w=.085*d+.03
    for s in(-1,1):
        for x in(-1,1):
            f.boite('planches',(x*(a-w/2),a,s*(a-e/2)),(w,d,e),.005);f.boite('planches',(s*(a-e/2),a,x*(a-w/2)),(e,d,w),.005)
        for y in(w/2,d-w/2): f.boite('planches',(0,y,s*(a-e/2)),(d-2*w,w,e),.005);f.boite('planches',(s*(a-e/2),y,0),(e,w,d-2*w),.005)
        L_=math.hypot(d-2*w,d-2*w);f.boite('planches',(0,a,s*(a-e*.7)),(w*.8,L_,e*.6),.003,(0,0,P/4*s));f.boite('planches',(s*(a-e*.7),a,0),(e*.6,L_,w*.8),.003,(P/4,0,0))
    n=4
    for i in range(n): f.boite('planches',(-a+(i+.5)*d/n,d+.004,0),(d/n-.012,.022,d),.004)
    return f
@objet
def caisseP(): return _caisse(.62)
@objet
def caisseG(): return _caisse(1.25)
@objet
def carton():
    f=Forme();f.boite('carton',(0,.21,0),(.56,.42,.42),.006);f.boite('jauneM',(0,.421,0),(.56,.002,.05),0);f.boite('blancM',(.13,.28,.2105),(.16,.1,.002),0);return f
def _baril(m):
    f=Forme();f.cyl(m,(0,.44,0),.288,.88,n=28)
    for y in(.02,.3,.59,.865): f.cyl(m,(0,y,0),.301,.028,n=28,b=.009)
    f.cyl('grisF',(.13,.885,.1),.035,.02,n=12,b=.004);f.cyl('noir',(0,.881,0),.262,.004,n=28);return f
@objet
def baril(): return _baril('vertA')
@objet
def barilR(): return _baril('rougeM')
@objet
def barilJ(): return _baril('conteneurB')
@objet
def poubelle():
    f=Forme();f.boite('grisF',(0,.52,0),(.56,.88,.6),.03,seg=2);f.boite('noir',(0,1.0,.0),(.6,.07,.68),.025,seg=2);f.boite('noir',(0,.96,-.36),(.44,.03,.05),.01)
    for x in(-.25,.25): f.cyl('noir',(x,.1,-.28),.1,.05,'x',16,b=.01)
    return f
@objet
def corbeille():
    f=Forme();f.cyl('noir',(0,.17,0),.13,.34,n=20,R2=.16);return f
def _feuille(f,mat,p,az,el,L_,w,n=4,ch=1.1):
    """bande courbée texturée (uv 0..1)"""
    V=[];x=y=0;an=P/2-el*.5;F=[]
    for i in range(n+1):
        c,s=math.cos(az),math.sin(az)
        for k in(-1,1): V.append((p[0]+c*x-s*k*w/2,p[1]+y,p[2]+s*x+c*k*w/2))
        x+=math.cos(an)*L_/n;y+=math.sin(an)*L_/n;an-=ch*el/n*1.6
    for i in range(n): F.append([i*2,i*2+1,i*2+3,i*2+2])
    f.parts.append((mat+'#%d'%n,np.array(V),F,180))
@objet
def plante():
    f=Forme();f.cyl('blancM',(0,.2,0),.17,.4,n=22,R2=.22,b=.012);f.cyl('ecorce',(0,.385,0),.19,.02,n=18);r=random.Random(3)
    for i in range(16):
        a=r.random()*6.28;t=.25+r.random()*.55;_feuille(f,'feuille',(0,.4,0),a,t,.55+r.random()*.35,.17)
    return f
# ---------------------------------------------------------------- décor fixe
@objet
def palette():
    f=Forme()
    for i in range(6): f.boite('planches',(0,.13,-.48+i*.19),(1.2,.02,.14),.003)
    for x in(-.52,0,.52):
        f.boite('planches',(x,.07,0),(.1,.09,1.0),.004)
    for z in(-.46,0,.46): f.boite('planches',(0,.012,z),(1.2,.02,.1),.003)
    return f
@objet
def sacs():
    f=Forme();r=random.Random(5)
    for k in range(5):
        n=4 if k%2==0 else 3
        for z in((-.17,.17) if k<3 else (0,)):
            for i in range(n):
                x=(i-(n-1)/2)*.5;f.boite('jute',(x+r.uniform(-.02,.02),.1+k*.185,z+r.uniform(-.02,.02)),(.52,.21,.33),.085,(r.uniform(-.06,.06),r.uniform(-.09,.09),r.uniform(-.05,.05)),2)
    return f
def _conteneur(m):
    f=Forme();W,H,D=2.44,2.6,6.06
    for s in(-1,1):
        n=int(D/.28);z0=-D/2+.12;st=(D-.24)/n;pts=[]
        for i in range(n):
            z=z0+i*st;pts+=[(z,0),(z+st*.22,0),(z+st*.36,.036),(z+st*.72,.036),(z+st*.86,0)]
        pts.append((z0+n*st,0));V=[];F=[]
        for z,d in pts: V+=[(s*(W/2-.05+d*1.0),.14,z),(s*(W/2-.05+d),H-.1,z)]
        for i in range(len(pts)-1): q=[i*2,i*2+1,i*2+3,i*2+2];F.append(q[::-1] if s<0 else q)
        f.parts.append((m,np.array(V),F,20))
        f.boite(m,(s*(W/2-.04),.08,0),(.08,.16,D),.01);f.boite(m,(s*(W/2-.04),H-.05,0),(.08,.1,D),.01)
        for z in(-D/2+.05,D/2-.05): f.boite(m,(s*(W/2-.05),H/2,z),(.1,H,.1),.01);[f.boite('grisF',(s*(W/2-.08),y,z*1.002),(.17,.12,.17),.012) for y in(.06,H-.06)]
    f.boite(m,(0,H-.04,0),(W-.1,.03,D-.1),0);f.boite(m,(0,H-.05,-D/2+.04),(W-.2,.1,.08),.01);f.boite(m,(0,.08,-D/2+.04),(W-.2,.16,.08),.01);f.boite(m,(0,H/2,-D/2+.04),(W-.2,H-.2,.03),0)
    f.boite(m,(0,H-.05,D/2-.04),(W-.2,.1,.08),.01);f.boite(m,(0,.08,D/2-.04),(W-.2,.16,.08),.01)
    for s in(-1,1):
        f.boite(m,(s*.56,H/2,D/2-.03),(1.1,H-.3,.05),.012)
        for x in(.28,.82): f.cyl('grisF',(s*x,H/2,D/2+.03),.018,H-.2,n=8);f.boite('grisF',(s*x,1.15,D/2+.05),(.03,.03,.05),.004);f.boite('grisF',(s*(x-.08),1.15,D/2+.07),(.28,.035,.012),.004)
        for y in(.45,1.3,2.15): f.boite(m,(s*.56,y,D/2-.001),(1.0,.1,.03),.01)
    f.boite('blancM',(.56,1.9,D/2+.002),(.5,.28,.004),0);return f
for c in 'VRBJ': L['conteneur'+c]=_conteneur('conteneur'+c)
@objet
def bureau():
    f=Forme();f.boite('chene',(0,.735,0),(1.6,.03,.8),.005);[f.boite('noir',(x,.36,z),(.045,.72,.045),.006) for x in(-.75,.75) for z in(-.35,.35)];f.boite('noir',(0,.69,-.35),(1.46,.04,.03),.004);f.boite('blancM',(.52,.36,0),(.4,.66,.6),.008)
    for y in(.16,.36,.56): f.boite('grisF',(.52,y+.05,.305),(.16,.012,.02),.003);f.boite('noir',(.52,y+.1,.301),(.38,.004,.002),0)
    f.boite('noir',(-.1,1.1,-.16),(.62,.37,.025),.006);f.boite('ecranA',(-.1,1.105,-.1465),(.6,.34,.002),0);f.boite('noir',(-.1,.86,-.18),(.05,.2,.03),.005);f.boite('noir',(-.1,.757,-.17),(.24,.012,.17),.004)
    f.boite('noir',(-.1,.762,.12),(.44,.018,.14),.005);f.boite('noir',(.2,.762,.13),(.06,.025,.1),.012);f.boite('blancM',(-.55,.755,.05),(.21,.008,.297),0,(0,.3,0));f.cyl('rougeM',(-.62,.795,-.22),.04,.09,n=16,b=.004);return f
@objet
def armoire():
    f=Forme();f.boite('grisC',(0,.95,0),(.9,1.9,.42),.01);f.boite('noir',(0,.95,.2105),(.006,1.82,.002),0);[f.boite('noir',(x,.98,.22),(.012,.16,.02),.003) for x in(-.05,.05)];return f
@objet
def etagere():
    f=Forme();r=random.Random(9)
    for x in(-.95,.95):
        for z in(-.28,.28): f.boite('grisF',(x,1.05,z),(.05,2.1,.05),.004)
    for y in(.15,.78,1.41,2.04):
        f.boite('tole',(0,y,0),(1.9,.035,.6),.004)
        x=-.8
        while x<.7 and y<2:
            w=r.uniform(.25,.5);h=r.uniform(.2,.42);f.boite(r.choice(['carton','carton','carton','vertA','grisF']),(x+w/2,y+.02+h/2,r.uniform(-.05,.05)),(w,h,.42),.006,(0,r.uniform(-.08,.08),0));x+=w+r.uniform(.03,.2)
    return f
@objet
def serveur():
    f=Forme();f.boite('noir',(0,1.03,0),(.62,2.06,.9),.01);r=random.Random(2)
    for i in range(20):
        y=.14+i*.093;f.boite('grisF' if i%4 else 'noir',(0,y,.452),(.54,.082,.012),.003);[f.boite(r.choice(['neonB','neonB','neonR','lampeF']),(-.22+k*.03,y,.46),(.012,.01,.004),0) for k in range(r.randint(1,5))]
        f.boite('noir',(.12,y,.459),(.24,.05,.002),0)
    return f
@objet
def canape():
    f=Forme();f.boite('tissu',(0,.24,0),(2,.26,.86),.05,seg=2)
    for x in(-.47,.47): f.boite('tissu',(x,.44,.06),(.92,.18,.7),.06,seg=3);f.boite('tissu',(x,.7,-.32),(.92,.5,.2),.07,(-.16,0,0),3)
    for x in(-1.0,1.0): f.boite('tissu',(x,.4,0),(.2,.58,.86),.06,seg=3)
    [f.boite('noir',(x,.05,z),(.05,.1,.05),0) for x in(-.9,.9) for z in(-.35,.35)];return f
@objet
def lit():
    f=Forme();f.boite('planches',(0,.25,0),(1,.12,2),.01);[f.boite('planches',(x,.3,z),(.07,.6,.07),.008) for x in(-.48,.48) for z in(-1,1)];f.boite('planches',(0,.65,-1),(1,.4,.04),.01);f.boite('blancM',(0,.4,0),(.92,.18,1.92),.06,seg=3);f.boite('toileB',(0,.44,.3),(.98,.16,1.35),.06,seg=3);f.boite('blancM',(0,.53,-.7),(.6,.13,.36),.06,seg=3);return f
@objet
def comptoir():
    f=Forme();f.boite('boisF',(0,.52,0),(2.4,1.04,.55),.01);f.boite('marbre',(0,1.07,.03),(2.5,.05,.68),.012);[f.boite('noyer',(-.9+i*.6,.55,.28),(.5,.75,.02),.012) for i in range(4)];f.cyl('acier',(0,.18,.36),.022,2.3,'x',12);return f
@objet
def distributeur():
    f=Forme();f.boite('rougeM',(0,.95,0),(.95,1.9,.8),.03,seg=2);f.boite('ecran',(-.12,1.1,.401),(.6,1.2,.01),.004);r=random.Random(4)
    for y in range(5):
        for x in range(6): f.cyl(r.choice(['jauneM','rougeM','conteneurB','blancM','vertA']),(-.37+x*.1,.66+y*.23,.415),.033,.12,n=10)
    f.boite('lampeF',(-.12,1.73,.405),(.6,.03,.01),0);f.boite('noir',(.33,1.2,.405),(.14,.4,.01),.004);f.boite('noir',(-.12,.3,.405),(.6,.2,.01),.006);return f
@objet
def barriere():
    f=Forme();f.profil('beton2',[(-.3,0),(.3,0),(.3,.08),(.13,.32),(.09,.9),(-.09,.9),(-.13,.32),(-.3,.08)],2.4,b=.012);return f
@objet
def garde():
    f=Forme();[f.cyl('grisF',(x,.55,0),.024,1.1,n=10) for x in(-1,0,1)];[f.cyl('jauneM',(0,y,0),.022,2.0,'x',10) for y in(.55,1.08)];return f
@objet
def lampadaire():
    f=Forme();f.cyl('noir',(0,.2,0),.14,.4,n=16,R2=.1,b=.01);f.cyl('noir',(0,2.1,0),.06,3.8,n=14,R2=.045);f.barre('noir',(0,3.95,0),(0,4.15,.5),.028);f.boite('noir',(0,4.13,.75),(.26,.07,.6),.02,seg=2);f.boite('lampe',(0,4.09,.78),(.18,.01,.42),0);return f
@objet
def lanterne():
    f=Forme();f.cyl('noir',(0,.15,0),.15,.3,n=16,R2=.09,b=.02);f.cyl('noir',(0,1.6,0),.05,2.9,n=12,R2=.035);[f.cyl('noir',(0,y,0),.075,.05,n=14,b=.015) for y in(.42,2.2,3.0)]
    f.cyl('lampe',(0,3.28,0),.09,.36,n=6,R2=.13);[f.barre('noir',(math.cos(a)*.1,3.08,math.sin(a)*.1),(math.cos(a)*.15,3.5,math.sin(a)*.15),.009,5) for a in[i*P/3 for i in range(6)]];f.cyl('noir',(0,3.6,0),.2,.2,n=6,R2=.03);f.sph('noir',(0,3.73,0),.035,8);return f
@objet
def applique():
    f=Forme();f.boite('noir',(0,0,.03),(.12,.2,.06),.01);f.barre('noir',(0,.05,.05),(0,.09,.2),.014,8);f.cyl('noir',(0,.07,.22),.12,.1,n=16,R2=.04);f.cyl('lampe',(0,.015,.22),.1,.015,n=16);return f
@objet
def tube():
    f=Forme();f.boite('blancM',(0,-.025,0),(1.3,.05,.16),.01);f.cyl('lampeF',(0,-.065,.035),.016,1.2,'x',8);f.cyl('lampeF',(0,-.065,-.035),.016,1.2,'x',8);return f
@objet
def dalleLED():
    f=Forme();f.boite('blancM',(0,-.012,0),(.64,.024,.64),.004);f.boite('lampeF',(0,-.026,0),(.58,.004,.58),0);return f
@objet
def suspension():
    f=Forme();f.cyl('noir',(0,-.35,0),.006,.7,n=6);f.cyl('noir',(0,-.78,0),.2,.18,n=22,R2=.05);f.sph('lampe',(0,-.84,0),.055,12);return f
@objet
def clim():
    f=Forme();f.boite('blancM',(0,.42,0),(1.1,.78,.5),.015);f.cyl('noir',(-.2,.43,.251),.31,.01,'z',28);[f.cyl('blancM',(-.2,.43,.262),R,.008,'z',28,) for R in(.06,)]
    for i in range(9): f.boite('grisC',(-.2,.13+i*.075,.27),(.6 if 0<i<8 else .3,.008,.008),0)
    for i in range(8): f.boite('grisC',(.36,.2+i*.06,.253),(.24,.02,.01),.002)
    f.boite('grisF',(-.4,.02,0),(.06,.05,.5),0);f.boite('grisF',(.4,.02,0),(.06,.05,.5),0);return f
@objet
def groupeClim():
    f=Forme();f.boite('acier',(0,.85,0),(2.4,1.5,1.6),.02);f.boite('grisF',(0,.06,0),(2.5,.12,1.7),.01)
    for x in(-.6,.6): f.cyl('noir',(x,1.63,0),.46,.08,n=30,b=.01);[f.boite('grisF',(x,1.68,0),(.9,.012,.03),0,(0,i*P/4,0)) for i in range(4)]
    for i in range(14): f.boite('grisF',(0,.25+i*.09,.805),(2.2,.03,.02),.003)
    return f
@objet
def citerne():
    f=Forme();f.cyl('rondins',(0,2.2,0),.95,1.9,n=28);[f.cyl('rouille',(0,y,0),.97,.05,n=28) for y in(1.4,1.9,2.5,3.0)];f.cyl('rouille',(0,3.4,0),1.05,.55,n=28,R2=.05);[f.boite('planches',(x,.62,z),(.12,1.25,.12),.01) for x in(-.65,.65) for z in(-.65,.65)];f.boite('planches',(0,1.2,0),(1.7,.08,1.7),.01);f.barre('planches',(-.65,.1,.65),(.65,1.1,.65),.04);f.barre('planches',(-.65,.1,-.65),(.65,1.1,-.65),.04);return f
@objet
def antenne():
    f=Forme();H=9
    for a in range(3):
        x,z=math.cos(a*2*P/3)*.35,math.sin(a*2*P/3)*.35;f.barre('grisC',(x,0,z),(x*.35,H,z*.35),.028)
        for i in range(12):
            k,k2=1-.65*i/12,1-.65*(i+1)/12;b=(a+1)*2*P/3;X,Z=math.cos(b)*.35,math.sin(b)*.35;f.barre('rougeM' if (i//2)%2 else 'grisC',(x*k,H*i/12,z*k),(X*k2,H*(i+1)/12,Z*k2),.012,6);f.barre('grisC',(x*k,H*i/12,z*k),(X*k,H*i/12,Z*k),.012,6)
    f.cyl('blancM',(0,H*.75,.35),.45,.12,'z',26,R2=.38);f.cyl('rougeM',(0,H+.15,0),.05,.3,n=10);f.sph('neonR',(0,H+.35,0),.07,10);return f
@objet
def generateur():
    f=Forme();f.boite('vertA',(0,.68,0),(2.2,1.1,1),.04,seg=2);f.boite('noir',(0,.08,0),(2.3,.14,1.1),.01);[f.boite('noir',(-.55+i*.09,.75,.505),(.04,.6,.012),.004) for i in range(8)];f.boite('grisF',(.7,.8,.51),(.5,.4,.02),.006);f.sph('neonR',(.6,.88,.52),.02,8);f.cyl('grisF',(-.7,1.45,-.2),.05,.5,n=12);return f
def _roue(f,x,y,z,R=.36,w=.24):
    f.cyl('noir',(x,y,z),R,w,'x',26,b=.045);f.cyl('grisC',(x,y,z),R*.58,w+.02,'x',20,b=.02);f.cyl('grisF',(x,y,z),R*.2,w+.05,'x',12,b=.01)
def _fourgon(c,bache=None):
    f=Forme();W=1.86
    if bache:
        f.profil(c,[(2.55,.55),(2.62,.95),(2.5,1.18),(1.55,1.28),(1.05,2.02),(.1,2.06),(.05,.55)],W,b=.06,seg=2);f.boite(c,(0,.8,-1.25),(W+.1,.5,2.6),.03);f.boite('noir',(0,.5,-.1),(1.2,.18,5),.02)
        f.profil(bache,[(-2.55,1.02),(-2.55,2.2),(-2.35,2.42),(-.2,2.42),(-.02,2.2),(-.02,1.02)],W+.04,b=.05,seg=2);cab=(1.3,.1)
    else:
        f.profil(c,[(2.45,.42),(2.52,.85),(2.35,1.12),(1.6,1.3),(.95,2.05),(.6,2.18),(-2.4,2.22),(-2.5,2.0),(-2.55,.42)],W,b=.07,seg=2);f.boite('noir',(0,.4,0),(W-.1,.2,4.9),.03)
        [f.boite('noir',(s*W/2,1.3,-.35),(.012,1.5,.012),0) for s in(-1,1)];f.boite('noir',(0,1.35,-2.535),(.012,1.5,.02),0)
    for s in(-1,1):
        f.profil('ecran',[(.45,1.32),(.45,1.88),(.95,1.88),(1.42,1.32)],.02,(s*(W/2+.002),0,0),0)
        for z in(1.65,-1.55): f.cyl('noir',(s*(W/2-.1),.38,z),.46,.22,'x',26);_roue(f,s*(W/2-.08),.36,z)
        f.boite('noir',(s*(W/2+.12),1.42,1.15),(.1,.26,.12),.03,seg=2);f.boite('lampeF',(s*.68,.86,2.515 if not bache else 2.585),(.3,.16,.05),.02);f.boite('rougeM',(s*.8,.95,-2.555),(.12,.3,.03),.01);f.boite('noir',(s*(W/2+.01),1.12,.4),(.02,.03,.16),.005)
    n=(.72,1.1);L_=1.02;a=math.atan2(.75,.65);f.boite('ecran',(0,1.68,1.31),(W-.24,L_*.86,.02),.004,(-(P/2-a),0,0));f.boite('noir',(0,.52,2.5),(W-.04,.24,.18),.04,seg=2);f.boite('noir',(0,.52,-2.56),(W-.04,.2,.12),.04,seg=2);f.boite('noir',(0,.84,2.54),(.86,.18,.03),.01);f.boite('blancM',(0,.52,2.6),(.5,.11,.01),0);return f
L['fourgon']=_fourgon('blancM');L['camion']=_fourgon('vertA','toile')
@objet
def voiture():
    f=Forme();W=1.72;f.profil('conteneurB',[(2.05,.32),(2.14,.6),(2.0,.82),(1.0,.95),(-1.5,.98),(-2.05,.92),(-2.1,.4)],W,b=.09,seg=3);f.profil('ecran',[(1.0,.92),(.3,1.4),(-1.0,1.42),(-1.72,.95)],W-.2,b=.05,seg=2);f.profil('conteneurB',[(.32,1.385),(.2,1.44),(-.95,1.46),(-1.1,1.4)],W-.24,b=.03,seg=2)
    for s in(-1,1):
        for z in(1.3,-1.3): f.cyl('noir',(s*(W/2-.1),.36,z),.41,.23,'x',26);_roue(f,s*(W/2-.09),.32,z,.32,.21)
        f.barre('conteneurB',(s*(W/2-.12),.94,.95),(s*(W/2-.13),1.41,.28),.03,8);f.barre('conteneurB',(s*(W/2-.1),.95,-.35),(s*(W/2-.13),1.43,-.35),.035,8);f.barre('conteneurB',(s*(W/2-.12),.95,-1.7),(s*(W/2-.13),1.42,-1.0),.04,8)
        f.boite('lampeF',(s*.62,.66,2.08),(.34,.13,.07),.03,seg=2);f.boite('rougeM',(s*.68,.76,-2.07),(.28,.13,.05),.02);f.boite('noir',(s*(W/2+.07),1.0,.72),(.16,.12,.09),.03,seg=2)
    f.boite('noir',(0,.36,2.1),(W-.2,.14,.08),.03,seg=2);f.boite('noir',(0,.36,-2.1),(W-.2,.14,.08),.03,seg=2);f.boite('blancM',(0,.46,2.15),(.5,.11,.01),0);return f
def _vasque(f,mat,pr,n=8,k=4):
    V=[];F=[];m=n*k;c=[(math.cos(i*2*P/n),math.sin(i*2*P/n)) for i in range(n+1)]
    for y,R in pr:
        for i in range(n):
            for j in range(k): t=j/k;V.append(((c[i][0]*(1-t)+c[i+1][0]*t)*R,y,(c[i][1]*(1-t)+c[i+1][1]*t)*R))
    for j in range(len(pr)-1):
        for i in range(m): F.append([j*m+i,(j+1)*m+i,(j+1)*m+(i+1)%m,j*m+(i+1)%m])
    f.parts.append((mat,np.array(V),F,30))
def _tronc(f,mat,pts,R0,R1,n=12,k=3):
    V=[];F=[];N=(len(pts)-1)*k
    for q in range(N+1):
        a=min(q//k,len(pts)-2);t=q/k-a;p=[pts[a][d]*(1-t)+pts[a+1][d]*t for d in range(3)];R=(R0+(R1-R0)*q/N)*(1.0 if q%2 else 1.1)
        V+=[(p[0]+math.cos(i*2*P/n)*R,p[1],p[2]+math.sin(i*2*P/n)*R) for i in range(n)]
    for j in range(N):
        for i in range(n): F.append([j*n+i,(j+1)*n+i,(j+1)*n+(i+1)%n,j*n+(i+1)%n])
    f.parts.append((mat,np.array(V),F,60))
@objet
def fontaine():
    f=Forme();n=8
    f.cyl('gres',(0,.06,0),2.1,.12,n=8,b=.02);_vasque(f,'gres',[(.06,1.99),(.3,1.97),(.58,1.96),(.6,2.03),(.67,2.03),(.7,2.0),(.7,1.6),(.67,1.57),(.3,1.6),(.1,1.6)]);f.cyl('mosaique',(0,.45,0),1.56,.03,n=8);f.cyl('gres',(0,.9,0),.22,1.4,n=12,R2=.16);f.cyl('gres',(0,1.6,0),.25,.2,n=20,R2=.7,b=.02);f.cyl('mosaique',(0,1.7,0),.6,.02,n=20);f.cyl('gres',(0,1.95,0),.1,.5,n=12);f.sph('gres',(0,2.25,0),.13,12);return f
def _etal(t,seed):
    f=Forme();r=random.Random(seed)
    for x in(-1.2,1.2):
        for z in(-.6,.6): f.boite('planches',(x,1.1,z),(.07,2.2 if z<0 else 2.0,.07),.006)
    f.boite('planches',(0,.8,.1),(2.4,.05,1.1),.006);f.boite('planches',(0,.55,.63),(2.4,.45,.03),.004)
    for i in range(8):
        w=2.7/8;V=[];F=[];x0=-1.35+i*w
        for j in range(7):
            z=-.85+j*.29;y=2.32-j*.07-.05*math.sin(j/6*P)
            for x in(x0,x0+w): V.append((x,y,z))
        for y,z in[(1.72,.9)]:
            for x in(x0,x0+w): V.append((x,y,z))
        for j in range(7): F.append([j*2,j*2+1,j*2+3,j*2+2])
        f.parts.append((t if i%2 else 'jute',np.array(V),F,60));f.parts.append((t if i%2 else 'jute',np.array(V)-[0,.008,0],[q[::-1] for q in F],60))
    for i in range(5):
        x=-.95+i*.48;f.boite('planches',(x,.88,.12),(.42,.14,.6),.006);c=r.choice(['jauneM','rougeM','toileR','vertA','terre'])
        for k in range(14): f.sph(c,(x+r.uniform(-.15,.15),.95+r.uniform(0,.05),.12+r.uniform(-.24,.24)),r.uniform(.04,.055),7)
    return f
L['etalR']=_etal('toileR',1);L['etalB']=_etal('toileB',2)
@objet
def jarre():
    f=Forme();pr=[(0,.13),(.1,.2),(.3,.27),(.5,.26),(.66,.17),(.74,.12),(.8,.15),(.82,.15),(.78,.11),(.6,.11)];n=20;V=[];F=[]
    for y,R in pr: V+=[(math.cos(i*2*P/n)*R,y,math.sin(i*2*P/n)*R) for i in range(n)]
    for j in range(len(pr)-1):
        for i in range(n): F.append([j*n+i,(j+1)*n+i,(j+1)*n+(i+1)%n,j*n+(i+1)%n])
    f.parts.append(('terre',np.array(V),F,60));return f
@objet
def banc():
    f=Forme();[f.boite('planches',(0,.45,-.15+i*.12),(1.7,.035,.1),.008) for i in range(4)];[f.boite('planches',(0,.62+i*.14,-.25-i*.03),(1.7,.1,.03),.008,(-.2,0,0)) for i in range(3)]
    for x in(-.7,.7): f.boite('noir',(x,.42,0),(.05,.05,.42),.01);[f.boite('noir',(x,.2,q),(.05,.4,.05),.01) for q in(-.17,.17)];f.boite('noir',(x,.65,-.25),(.05,.5,.05),.01,(-.2,0,0))
    return f
@objet
def bac():
    f=Forme();f.boite('beton2',(0,.28,0),(1.6,.56,.6),.02);f.boite('ecorce',(0,.55,0),(1.46,.03,.46),0);r=random.Random(8)
    for i in range(34): _feuille(f,'feuille',(r.uniform(-.65,.65),.55,r.uniform(-.18,.18)),r.random()*6.28,.2+r.random()*.6,.35+r.random()*.3,.14,3)
    return f
def _arbre(tr,seed):
    f=Forme();r=random.Random(seed)
    if tr=='sapin':
        H=7+seed;f.cyl('ecorce',(0,H*.45,0),.17,H*.9,n=10,R2=.03)
        for k in range(15):
            y=H*(.13+.84*k/15);R=(H*.31)*(1-k/15.6)+.18;n=9 if k<9 else 7
            for i in range(n): _feuille(f,'sapin',(0,y+R*.22,0),(i+.5*(k%2)+r.uniform(-.12,.12))*2*P/n,1.38+r.uniform(-.12,.15),R*1.12,R*.78,2,.5)
    elif tr=='palmier':
        H=5.2;x=0;pts=[]
        for i in range(9): pts.append((.5*(i/8)**2,H*i/8,0))
        _tronc(f,'ecorce',pts,.18,.11)
        for i in range(17): _feuille(f,'palme',pts[-1],i*2*P/17*2.0+r.uniform(-.1,.1),.45+.95*(i/17),2.5,.85,6,1.15)
    else:
        f.cyl('ecorce',(0,1.5,0),.2,3,n=12,R2=.12)
        for i in range(6): a=i*1.05;f.barre('ecorce',(0,2.4+i*.1,0),(math.cos(a)*1.1,3.7+r.random()*.7,math.sin(a)*1.1),.05,7)
        for i in range(230):
            a,b=r.random()*6.28,math.acos(r.uniform(-.75,1));R=1.95*(.62+.38*r.random());p=(math.sin(b)*math.cos(a)*R,4.2+math.cos(b)*R*.8,math.sin(b)*math.sin(a)*R);_feuille(f,'feuille',p,a+r.uniform(-1,1),r.uniform(.5,2.2),1.0,1.05,1)
    return f
L['sapin']=_arbre('sapin',0);L['sapin2']=_arbre('sapin',2);L['palmier']=_arbre('palmier',4);L['arbre']=_arbre('arbre',5)
@objet
def munitions():
    f=Forme();f.boite('vertA',(0,.17,0),(.72,.32,.4),.012);f.boite('vertA',(0,.345,0),(.74,.04,.42),.01);[f.boite('noir',(x,.29,.205),(.06,.1,.02),.004) for x in(-.22,.22)];f.boite('jauneM',(0,.2,.2015),(.34,.05,.002),0);[f.boite('noir',(s*.37,.22,0),(.02,.03,.16),.006) for s in(-1,1)];return f
@objet
def soins():
    f=Forme();f.boite('blancM',(0,.15,0),(.42,.28,.2),.02,seg=2);f.boite('rougeM',(0,.15,.1015),(.16,.05,.003),0);f.boite('rougeM',(0,.15,.1015),(.05,.16,.003),0);f.boite('noir',(0,.31,0),(.14,.03,.03),.01);return f
@objet
def bombe():
    f=Forme();f.boite('vertA',(0,.09,0),(.5,.16,.34),.015,seg=2);[f.cyl('rougeM',(-.14+i*.07,.2,-.05),.032,.26,'z',12,b=.004) for i in range(5)];f.boite('noir',(.0,.21,.12),(.24,.05,.1),.008);f.boite('neonR',(-.03,.236,.12),(.12,.003,.05),0);[f.cyl('grisC',(.07+(i%2)*.025,.238,.1+(i//2)*.025),.007,.008,n=8) for i in range(4)];f.barre('rougeM',(-.1,.24,.08),(-.14,.23,-.02),.004,6);f.barre('jauneM',(.1,.24,.08),(.1,.23,-.02),.004,6);return f
@objet
def grue():
    f=Forme();H=13
    for x in(-3,3):
        for z in(-2.2,2.2): f.boite('jauneM',(x,H/2,z),(.4,H,.4),.02)
        f.boite('jauneM',(x,2.6,0),(.3,.5,4.4),.02);f.barre('jauneM',(x,3,-2.2),(x,H-1,2.2),.09);f.barre('jauneM',(x,3,2.2),(x,H-1,-2.2),.09)
    [f.boite('jauneM',(0,H,z),(7,.7,.4),.02) for z in(-2.2,2.2)];[f.boite('jauneM',(x,H+.6,0),(.35,.6,20),.02) for x in(-1,1)];[f.boite('jauneM',(0,H+.6,-9+i*2),(2,.18,.18),.01) for i in range(10)];f.boite('blancM',(1.9,H-.7,5),(1.6,1.8,2),.05);f.boite('ecran',(1.9,H-.6,6.02),(1.4,1.2,.03),0);f.boite('grisF',(0,H+.3,7),(1.6,.5,1.2),.03);[f.cyl('noir',(x,H-2.5,7),.02,5,n=6) for x in(-.4,.4)];f.boite('jauneM',(0,H-5.1,7),(2.2,.25,.5),.02);return f
def uvs(f):
    """sépare les feuillages : uv 0..1 le long de la feuille"""
    o={};s=[p for p in f.parts if '#' not in p[0]];g=Forme();g.parts=s;o=g.maille() if s else {}
    F=[p for p in f.parts if '#' in p[0]]
    for m in {p[0].split('#')[0] for p in F}:
        P_,N,U,I=[],[],[],[]
        for q,V,Fa,*_ in F:
            if q.split('#')[0]!=m: continue
            n=int(q.split('#')[1]);b=len(P_);d=V[2]-V[0];w=V[1]-V[0];nn=np.cross(w,d);nn/=np.linalg.norm(nn)+1e-9;nn=nn if nn[1]>0 else -nn;nn=nn*.5+np.array([0,.6,0]);nn/=np.linalg.norm(nn)
            for i in range(n+1):
                for k in(0,1): P_.append(V[i*2+k]);N.append(nn);U.append((k,i/n))
            for i in range(n): a=b+i*2;I+=[a,a+1,a+3,a,a+3,a+2]
        o[m]=(np.array(P_,'f4'),np.array(N,'f4'),np.array(U,'f4'),np.array(I,'u4'))
    return o
MOBILES='chaise tabouret table tableRonde chaiseBureau caisseP carton baril barilR barilJ poubelle corbeille plante valise valiseR ballonB ballonF tonneau citrouille cone munitions soins bombe'.split()
def ecrire(noms,L2,base):
    B=b'';J={}
    for n in noms:
        J[n]={}
        for m,(p,q,u,i) in L2[n].items():
            J[n][m]=[len(B),len(p),len(i)];B+=p.tobytes()+np.clip(np.round(q*127),-127,127).astype('i1').tobytes();B+=b'\0'*(-len(B)%4);B+=u.tobytes()+i.astype('u2').tobytes();B+=b'\0'*(-len(B)%4)
    open(base+'.bin','wb').write(B);json.dump(J,open(base+'.json','w'),separators=(',',':'));print(base,len(B)//1024,'Ko')
if __name__=='__main__':
    import accessoires as A,accessoires2;L=A.L
    L2={n:uvs(f) for n,f in L.items()};D={}
    for n,o in L2.items():
        for m,t in o.items():
            for k,a in zip('pnui',t): D[f'{n}|{m}|{k}']=a
    np.savez_compressed('/tmp/t/accessoires.npz',**D);print({n:sum(len(t[3])//3 for t in o.values()) for n,o in L2.items()});ecrire(MOBILES,L2,'../jeu/modeles/objets');ecrire(list(L2),L2,'/tmp/t/tous')
