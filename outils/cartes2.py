"""Cartes 6 à 15. Appelées par cartes.py."""
import random,math
from carte import Carte
def _c(): import cartes as K;return K
trou=lambda *a:_c().trou(*a)
esc=lambda *a,**k:_c().esc(*a,**k)
def bases(c,L0,L1): c.base(0,[(x,y,z) for x,y,z in L0],0);c.base(1,[(x,y,z) for x,y,z in L1],180)
RG=lambda z:[(x,0,z) for x in(-3,0,3,-6,6,9,-9,12)]
def deps(c,M,S): [c.depot('munitions',*p) for p in M];[c.depot('soins',*p) for p in S]
def seme(c,noms,n,zone,seed,evite=(),e=(.8,1.3),solide=False,dist=0):
    """pose des objets au hasard dans une zone, hors des rectangles evite"""
    r=random.Random(seed);k=0;P=[];g=0
    while k<n and g<n*60:
        g+=1;x,z=r.uniform(zone[0],zone[2]),r.uniform(zone[1],zone[3])
        if any(a<=x<=q and b<=z<=w for a,b,q,w in evite) or dist and any(math.hypot(x-p,z-q)<dist for p,q in P): continue
        P.append((x,z));c.pose(r.choice(noms),x,z,0,r.random()*360,solide,r.uniform(*e));k+=1
def lointain(c,noms,n,R0,R1,seed,e=(.9,1.5)):
    r=random.Random(seed);k=0;L=c.J['lim']
    while k<n:
        a,R=r.random()*6.283,r.uniform(R0,R1);x,z=math.cos(a)*R,math.sin(a)*R
        if L[0]-1.5<x<L[2]+1.5 and L[1]-1.5<z<L[3]+1.5: continue
        c.pose(r.choice(noms),x,z,0,r.random()*360,False,r.uniform(*e));k+=1
def tour_guet(c,x,z,m='planchesB',toit='bardeau',h=4.2):
    [c.boite(x+a-.12,0,z+b-.12,x+a+.12,h+2.4,z+b+.12,m) for a in(-1.4,1.4) for b in(-1.4,1.4)];c.dalle(x-1.6,z-1.6,x+1.6,z+1.6,h,m,m,.16)
    for a in((x-1.6,z-1.6,x+1.6,z-1.5),(x-1.6,z+1.5,x+1.6,z+1.6),(x-1.6,z-1.5,x-1.5,z+1.5),(x+1.5,z-1.5,x+1.6,z-.45),(x+1.5,z+.45,x+1.6,z+1.5)): c.boite(a[0],h,a[1],a[2],h+.95,a[3],m)
    c.echelle(x+1.62,z,'W',0,h);c.toit2(x-1.7,z-1.7,x+1.7,z+1.7,h+2.4,1,'x',toit,m,.4)
def plaf(c,x0,z0,x1,z1,y,m='plafond'): c.quad((x0,y,z0),(x1-x0,0,0),(0,0,z1-z0),m)
# =============================================================================== 6. MANOIR
def manoir():
    c=Carte('manoir','Manoir des Ombres','Maison hantée, cimetière et crypte sous la lune','nuit',(.5,.62,-.42),(.62,.86,1.35),(.07,.10,.19),(.13,.17,.27),(.04,.05,.06),[-30,-32,30,32,15],1.2,['#141c2a',18,120],0,'nuit')
    c.cadre='boisF';c.porteM='noyer';c.linteau='tombe';c.terrain('mousse',60);c.J['air']='brume'
    for a in((-1.7,-32,1.7,-10.6),(-1.7,10,1.7,32),(-22,-1.2,-12.2,1.2),(12.2,-1.2,19,1.2)): c.tapis(*a,'chemin',.015)
    H=3.6;X0,Z0,X1,Z1=-11,-8.5,11,8.5;T={0:[trou(0,6.4,'N',2.4,H)],1:[trou(2.9,-5.6,'S',1.2,H)]}
    A=dict(h=H,N='W2.8 v7 D11 v15 W19.2',S='W2.8 v7 D11 v15 W19.2',W='W3.5 d6.4 W13',E='W3.5 d6.4 W13',sol='damier',mur='papierR',plaf='planches');B=dict(h=H,N='v2.6 v5.6 F11 v16.4 v19.4',S='v2.6 v5.6 F11 v16.4 v19.4',W='v3 d6.9 v13',E='v3 v6.4 v13',sol='chevron',mur='papierV',plaf='planches');D=dict(h=2.8,N='s4 s8 v11 s14 s18',S='s4 s8 v11 s14 s18',W='v4 v12',E='v4 v12',sol='planches',mur='bardeau',plaf='planches')
    c.bat(X0,Z0,X1,Z1,[A,B,D],'pierreG',None,0,T,corniche='tombe');c.toit2(X0,Z0,X1,Z1,2*H+2.8,4.6,'x','ardoise','pierreG',.7);plaf(c,X0+.25,Z0+.25,X1-.25,Z1-.25,2*H+2.78,'planchesB')
    esc(c,0,6.4,'N',0,H,2.4,'marbre','noyer','boisF');esc(c,2.9,-5.6,'S',H,2*H,1.2,'planches','noyer','boisF')
    for x in(X0,X1):
        for z in(Z0,Z1): c.boite(x-.45,0,z-.45,x+.45,10.6,z+.45,'tombe');c.boite(x-.6,10.6,z-.6,x+.6,10.85,z+.6,'tombe',False)
    # rez-de-chaussée : hall, salon, bibliothèque, salle à manger
    c.cloison('z',Z0+.25,Z1-.25,-4,0,H-.25,'papierR','o3.4 o13');c.cloison('z',Z0+.25,Z1-.25,4,0,H-.25,'papierR','o3.4 o13',mat2='papierB')
    c.cloison('x',4.06,X1-.25,0,0,H-.25,'papierB','o5.4');c.porteM='papierR';c.cloison('x',X0+.25,-4.06,0,0,H-.25,'papierR','d1.4');c.porteM='noyer'
    c.tapis(-1.3,-8.2,1.3,-.2,'velours',.036);c.pose('lustre',0,-3.6,H-.25);c.L.append((0,2.35,-3.6,34,24,12,.35,0,-1,0,-1))
    c.site('A',0,-4.2);[c.pose('colonne',x,z,0) for x in(-3,3) for z in(-6.6,-1.2)];c.pose('armure',-3.3,2.6,0,90);c.pose('armure',3.3,2.6,0,-90);c.pose('horlogeC',3.6,7.3,0,-90);[c.pose('portrait'+k,x,z,1.9,r) for k,x,z,r in(('',-3.93,.4,90),('2',3.93,.4,-90),('2',-3.93,-2.6,90),('',3.93,-2.6,-90))]
    c.pose('piano',-7.4,-4.4,0,200);c.pose('fauteuil',-8.2,-1.6,0,120);c.pose('fauteuil',-9.4,-6.6,0,60);c.boite(-10.75,0,-4.0+8.6-.0,-10.2,2.2,6.2,'tombe') if 0 else None
    c.boite(-9.0,0,7.6,-6.2,3.35,8.25,'moellon');c.boite(-8.4,.0,7.55,-6.8,1.0,7.62,'noir',False);c.feu(-7.6,.12,7.45,.6,8);c.boite(-9.2,1.3,7.4,-6,1.42,7.65,'noyer',False);c.pose('miroir',-7.6,7.58,2.35,180);c.pose('canape',-7.6,4.6,0,0);c.mob('tableRonde',-7.6,5.9);c.pose('fauteuil',-9.8,3,0,70);c.pose('bougies',-6.4,7.5,1.42)
    [c.pose('biblio',x,z,0,r) for x,z,r in((5.4,-8,0),(7.4,-8,0),(9.4,-8,0),(10.5,-4.4,-90))];c.pose('bureau',7.4,-3.4,0,180);c.mob('chaiseBureau',7.4,-4.5,0,0);c.mob('table',7.2,4.6,0,90);c.mob('table',7.2,3.1,0,90);[c.mob('chaise',x,z,0,r) for x,z,r in((6.2,5,90),(6.2,4,90),(6.2,2.8,90),(8.2,5,-90),(8.2,3.8,-90),(8.3,2.7,-80),(7.2,6.4,180))];c.pose('bougies',7.2,3.9,.76);c.pose('armoire',10.4,6.8,0,-90)
    [c.applique(x,2.2,z,r,4.5,(1,.62,.3)) for x,z,r in((-4.1,-6,-90),(4.1,-6.4,90),(-4.1,5.4,-90),(4.1,6.6,90),(-3.9,5.4,90),(3.9,5.2,-90))]
    [c.suspension(x,H-.25,z,5.5,(1,.62,.3)) for x,z in((-7.4,-4.6),(-7.4,4),(7.4,-4.4),(7.2,3.8))]
    # étage : chambres
    y=H;c.cloison('z',Z0+.25,Z1-.25,-4.2,y,H-.25,'papierV','d3.4 d12.6');c.cloison('z',Z0+.25,Z1-.25,4.2,y,H-.25,'papierV','d3.4 d12.6',mat2='papierB');c.cloison('x',X0+.25,-4.26,0,y,H-.25,'papierV','o3');c.cloison('x',4.26,X1-.25,0,y,H-.25,'papierB','o3')
    [c.pose('lit',x,z,y,r) for x,z,r in((-9,-7.2,0),(-9,7.2,180),(9,-7.2,0),(9,7.2,180))];c.pose('armoire',-5,-8,y);c.pose('biblio',-10.5,3,y,90);c.pose('armoire',10.4,-2.4,y,-90);c.pose('miroir',10.72,3.4,y+1.5,-90);c.mob('table',6.2,2,y);c.mob('chaise',6.2,3,y,180);c.mob('chaise',-6,-2,y,40);c.mob('tabouret',7,-4,y);c.pose('fauteuil',-5.4,6.8,y,150);[c.pose('portrait'+k,x,z,y+1.8,r) for k,x,z,r in(('',-4.13,-1,90),('2',4.13,-1,-90))];c.pose('toileA',-10.7,.2+0,y+3.3,0);[c.pose('bougies',x,z,y+q) for x,z,q in((6.2,2,.76),(-10,-4.4,0),(9.8,4.6,0))]
    [c.L.append((x,y+.55+q,z,8,5,2,.05,0,-1,0,-1)) for x,z,q in((6.2,2,.76),(-10,-4.4,0),(9.8,4.6,0))];c.suspension(-7.4,y+H-.25,4.6,6,(1,.62,.3));c.suspension(7.4,y+H-.25,-4.6,6,(1,.62,.3));c.suspension(0,y+H-.25,-6.6,5,(1,.62,.3));c.suspension(-1.6,y+H-.25,3.6,6,(1,.62,.3))
    # grenier
    y=2*H;[c.pose(n,x,z,y,r) for n,x,z,r in(('cercueil',-7,-3,20),('cercueil',-6.6,3.4,-30),('biblio',8.4,-7.8,0),('caisseG',7.6,5.6,10),('armoire',-9.6,7.6,180),('fauteuil',9.6,0,-90),('horlogeC',-.8,7.9,180))];[c.mob(n,x,z,y) for n,x,z in(('caisseP',4.8,6.6),('carton',-3,-7),('carton',-2.4,-6.6),('tonneau',9.4,7.2),('chaise',0,0))];c.suspension(-6,y+2.75,0,5,(1,.62,.3));c.suspension(6.4,y+2.75,1.6,5,(1,.62,.3));c.pose('toileA',-10.7,-8.2,y+2.7)
    # escalier de fer extérieur, porche
    c.escalier(-12.4,6.2,'N',1.2,0,H,None,'larmee','noir');c.dalle(-13.1,-2.2,-11,.8,H,'larmee','noir',.12);c.rampe(-13.1,-2.2,-13.1,.8,H,'noir');c.rampe(-13.1,-2.2,-11,-2.2,H,'noir');c.rampe(-11.75,.8,-11,.8,H,'noir')
    for s in(-1,1): c.dalle(-3.4,s*11.1 if s<0 else 8.5,3.4,-8.5 if s<0 else 11.1,3.35,'ardoise','planches',.2);[c.pose('colonne',x,s*10.7,0) for x in(-3,3)];c.tapis(-3.6,-11.2 if s<0 else 8.5,3.6,-8.5 if s<0 else 11.2,'dalleS',.05);c.pose('gargouille',-3.9,s*12.2,0,0 if s>0 else 180);c.pose('gargouille',3.9,s*12.2,0,0 if s>0 else 180);c.applique(-1.5,2.4,s*8.52,0 if s>0 else 180,7,(1,.6,.28));c.applique(1.5,2.4,s*8.52,0 if s>0 else 180,7,(1,.6,.28))
    # cimetière et crypte (objectif B)
    c.cadre='tombe';c.porteM='rouille';c.bat(-28,-6,-20,6,[dict(h=3.4,N='s4',S='s4',E='D5.75',W='',sol='dalleS',mur='pierreG',plaf='pierreG')],'pierreG','ardoise',.6,corniche='tombe',acces=[('E',2.2,.9)]);c.echelle(-19.98,-3.8,'W',0,3.4);c.site('B',-24,0);c.pose('cercueil',-26.4,-3.6,0,0);c.pose('cercueil',-26.4,3.6,0,0);c.pose('trone',-27.2,0,0,90);[c.pose('bougies',x,z) for x,z in((-27,-1.6),(-27,1.6),(-21,-5),(-21,5))];[c.L.append((x,.6,z,11,7,2.6,.06,0,-1,0,-1)) for x,z in((-27,-1.6),(-27,1.6),(-21,-5),(-21,5))];c.pose('caisseG',-22,-4.6,0,8)
    r=random.Random(3)
    for i in range(6):
        for j in range(4):
            for s in(-1,1):
                if r.random()<.72: c.pose('tombe%d'%r.randint(0,2),-27+i*2.6+r.uniform(-.2,.2),s*(9.2+j*3.6)+r.uniform(-.2,.2),0,r.uniform(-8,8)+(0 if s<0 else 180))
    # serre
    c.cadre='vertF';c.porteM='vertF';c.linteau=None;c.mur('N',19,28,-7,0,3.2,'vertF','vertF','F2.4 F6.6');c.mur('S',19,28,7,0,3.2,'vertF','vertF','F2.4 F6.6');c.mur('W',-6.75,6.75,19,0,3.2,'vertF','vertF','F2.2 D6.75 F11.3');c.mur('E',-6.75,6.75,28,0,3.2,'vertF','vertF','F2.2 F6.75 F11.3');c.tapis(19.2,-6.8,27.8,6.8,'dalleS',.03)
    for i in range(3):
        for j in range(4): c.J['vitres'].append([20.6+i*2.95,3.26,-5.15+j*3.43,2.8,3.3,2])
    [c.boite(19,3.2,z-.05,28,3.32,z+.05,'vertF') for z in(-6.9,-3.43,0,3.43,6.9)];[c.boite(x-.05,3.2,-7,x+.05,3.32,7,'vertF',False) for x in(19.1,22.07,25.02,27.9)];[c.pose('bac',x,z,0,r) for x,z,r in((21,-5.6,0),(24,-5.6,0),(27.2,-2.4,90),(27.2,2.4,90),(21,5.6,0),(24,5.6,0))];c.pose('fontaine',23.6,0,0,0,True,.62);c.pose('palmier',26.4,-5.4,0,0,True,.55);c.pose('fougere',22,3.4);c.pose('fougere',25.4,3.8);c.suspension(23.6,3.2,-3.6,6,(.6,1,.7));c.suspension(23.6,3.2,3.6,6,(.6,1,.7))
    # parc
    for z in(-31.2,31.2): [c.pose('grille',x,z) for x in(-26.2,-23.8,-21.4,-19,-16.6,-14.2,14.2,16.6,19,21.4,23.8,26.2)]
    for x in(-29.2,29.2): [c.pose('grille',x,-28.8+i*2.4,0,90) for i in range(25)]
    [c.pose('arbreMort',x,z,0,r,True,e) for x,z,r,e in((-14,-17,0,1.1),(16,-15,70,1.2),(24,-22,130,1),(-15.6,19,200,1.15),(14,17.6,20,1),(24.6,21,250,1.25),(8,-25,40,.9),(-8,26,300,.95),(20,11,90,1))];lointain(c,['mortL','pinL'],80,33,58,5,(1,1.6))
    seme(c,['herbeT','herbeH','herbeT','buisson'],150,(-29,-31,29,31),8,((-14,-13,13,13),(-29,-7,-19,7),(18,-8,29,8),(-2.4,-32,2.4,32)))
    [c.mob('citrouille',x,z,0,r) for x,z,r in((-2.2,-11.8,180),(2.3,-11.6,170),(-2.4,11.8,0),(2.2,12,10),(-19,-7,60),(17.6,-2.2,90))];[c.L.append((x,.35,z,5,2.4,.6,.1,0,-1,0,-1)) for x,z in((-2.2,-12.1),(2.3,-11.9),(-2.4,12.1),(2.2,12.3))]
    c.pose('puits',9,-17,0,20);c.pose('charretteF',-9,17,0,60);[c.pose('banc',x,z,0,r) for x,z,r in((-6,-15,0),(6,15,180))];[c.boite(*b,'pierreG') for b in((-9,0,-15.2,-4.6,1.05,-14.7),(5,0,-20.6,9.6,1.05,-20.1),(4.6,0,14.8,9,1.05,15.3),(-9.6,0,20.2,-5,1.05,20.7),(14.4,0,-9.6,14.9,1.1,-5),(14.4,0,5,14.9,1.1,9.6),(-17.6,0,5.4,-17.1,1.1,8),(-17.6,0,-8,-17.1,1.1,-5.4))];[c.pose('rocherM',x,z,0,r) for x,z,r in((15,-24,0),(12,25,90),(-12,-25,40))];c.pose('caisseG',20.6,-12,0,10);c.pose('caisseG',21,13,0,-8)
    [c.reverbere(x,z,13,(1,.66,.34)) for x,z in((-3.2,-19),(3.2,-26),(3.2,19),(-3.2,26),(15.6,-2.6),(-15.6,2.6),(20,-19),(-20,20))];[c.mob(n,x,z) for n,x,z in(('tonneau',10.6,-15.6),('tonneau',-10.6,15.4),('caisseP',12.6,3),('caisseP',-12.6,-3.4))]
    bases(c,[(x,0,-29.4) for x in(-3,0,3,-6,6,9,-9)]+[(0,0,-26.5)],[(x,0,29.4) for x in(-3,0,3,-6,6,9,-9)]+[(0,0,26.5)]);deps(c,[(-10,-7.6,0),(10,7.6,0),(-21,3.6,0),(27,5.6,0),(0,-30.6,0),(0,30.6,0),(9.8,-6,7.2)],[(-5,7.4,0),(4.8,-7,3.6),(20,-6,0),(-10,1.2,7.2),(-27.4,-5,0)]);return c
# =============================================================================== 7. AÉROPORT
def aeroport():
    c=Carte('aeroport','Aéroport Delta','Terminal, avion ouvert et piste en plein jour','matin',(-.42,.78,-.46),(5.6,5.0,4.2),(.52,.74,1.1),(1.4,1.42,1.42),(.5,.5,.5),[-32,-32,32,32,14],1.0,['#cfdbe4',70,360],0,'ville')
    c.cadre='acier';c.porteM='grisC';c.linteau=None;c.terrain('goudron',90)
    # marquages au sol, avion
    [c.tapis(*a,m,.012) for a,m in(((-32,-11.35,32,-11.1),'jauneM'),((-32,2.6,32,2.75),'blancM'),((-.6,-29,-.35,-24.6),'jauneM'))];[c.tapis(-30+i*4,-31.6,-28+i*4,-31.2,'blancM',.012) for i in range(15)]
    AX,AZ=2,-11.2;c.pose('avion',AX,AZ,0,90);F=2.86
    c.tapis(AX-6.8,AZ-1.72,AX+11.2,AZ+1.72,'moquette',F+.012)
    for i in range(12):
        x=AX-2.9+i*.86
        if i in(11,): continue
        for s in(-1,1): c.pose('siegesA',x,AZ+s*.98,F,90,True,.82)
    [c.L.append((x,4.85,AZ,26,28,30,.3,0,-1,0,-1)) for x in(-3,1,5,9,12)];[c.tapis(*a,'grisC',F+.014) for a in((AX+7.7,AZ-2.05,AX+8.9,AZ+2.05),(AX-5,AZ-2.05,AX-3.8,AZ+2.05))]
    for x,s in((AX+8.3,-1),(AX-4.4,-1),(AX-4.4,1)):
        z=AZ+s*1.95;c.dalle(x-.75,min(z,z+s*1.3),x+.75,max(z,z+s*1.3),F,'larmee','grisC',.12);c.escalier(x,z+s*(1.3+16*.27),'N' if s>0 else 'S',1.3,0,F,16*.27,'larmee','blancM')
        for g in(-1,1):
            c.rampe(x+g*.73,min(z,z+s*1.3),x+g*.73,max(z,z+s*1.3),F,'jauneM')
            for i in range(9): t=i/8;zz=z+s*(1.3+16*.27*t);c.boite(x+g*.7-.02,F*(1-t),zz-.02,x+g*.7+.02,F*(1-t)+1,zz+.02,'jauneM',False)
        c.boite(x-.8,.12,min(z+s*.2,z+s*4),x+.8,.5,max(z+s*.2,z+s*4),'blancM',False)
    # terminal
    Z0,Z1,X0,X1=6,24,-26,26;H=3.6;L=lambda *v:' '.join('F%g'%x for x in v)
    c.boite(X0,H-.0,Z0-.35,X1,H+.25,Z0,'acier',False);t0=trou(-6,20.4,'N',2.4,H);t1=trou(8,9.8,'S',2.4,H);atr=(-3.4,10.4,5.6,19.6)
    N0=L(3,7)+' g13.6 '+L(17.4,21.4)+' D26 '+L(30.6,34.6)+' g39.6 '+L(45,49);S0=L(3,7,11)+' D16 '+L(21,25.9,30.8)+' D36 '+L(41,45,49);N1=L(3,7,11,15,19,23,27)+' O36.3 '+L(41,45,49);S1=L(3,7,11,15,19,23,27,31,35,39,43,47)
    c.bat(X0,Z0,X1,Z1,[dict(h=H,N=N0,S=S0,W='F3 D8.6 F14',E='F3 D8.6 F14',sol='dalleG',mur='blanc'),dict(h=H,N=N1,S=S1,W='F3 F8.6 F14',E='F3 d8.6 F14',sol='moquette2',mur='blanc')],'blanc','gravier',1.0,{0:[t0,t1,atr]},corniche='acier',acces=[('E',9.6,.9)])
    for tr,(x,z,d) in((t0,(-6,20.4,'N')),(t1,(8,9.8,'S'))):
        esc(c,x,z,d,0,H,2.4,'caoutchouc','acier','acier');s=-1 if d=='N' else 1
        for g in(-1.12,-.1,.92):
            for i in range(20): zz=z+s*i*.27;y=(i+1)*.18;c.boite(x+g,y,min(zz,zz+s*.27),x+g+.2,y+.85,max(zz,zz+s*.27),'acier' if g==-.1 else 'grisC',False)
    for a in((atr[0]-.04,atr[1],atr[0]-.04,atr[3]),(atr[2]+.04,atr[1],atr[2]+.04,atr[3]),(atr[0],atr[1]-.04,atr[2],atr[1]-.04),(atr[0],atr[3]+.04,atr[2],atr[3]+.04)): c.rampe(*a,H,'acier')
    [c.boite(x-.3,0,z-.3,x+.3,2*H-.2,z+.3,'blancM') for x in(-16,-9.4,12,19) for z in(10.4,19.6)]
    c.panneau('DÉPARTS',-6,3.0,5.94,180,5,.7);c.panneau('DELTA AÉROPORT',0,6.2,24.06,0,13,1.3,'#ffffff','#1f4f9c');c.panneau('TERMINAL 1',14,6.2,5.94,180,7,1,'#ffffff','#1f4f9c');c.panneau('PARIS 10:25   LILLE 10:40   ROME 11:05\nMADRID 11:15   OSLO 11:30   LONDRES 11:50',1.1,2.9,20.2,180,7,1.3,'#ffd23c','#0c0e12',1);c.panneau('BAGAGES',18,3.05,12.4,180,3.4,.55,'#1a1a1a','#ffc62e',1);c.panneau('PORTE A1',10.3,6.35,7,0,3.2,.55,'#1a1a1a','#ffc62e',1);c.panneau('ENREGISTREMENT',-17,3.05,17.6,180,6,.6,'#1a1a1a','#ffc62e',1)
    # enregistrement, sûreté, bagages (objectif A)
    [c.pose('enregistrement',-23+i*3.1,18.6,0,180) for i in range(5)];c.boite(-25,0,20.6,-9.6,2.6,20.8,'bleuA');[c.pose('borne',-22+i*2,15.6,0,0) for i in range(6)];[c.mob(n,x,z,0,r) for n,x,z,r in(('valise',-20.2,16.6,10),('valiseR',-16.8,16.8,70),('valise',-13.6,16.4,20),('valiseR',-2,8,0),('valise',11,16,30))];c.pose('portique',-15,9,0,90);c.pose('portique',-15,11.4,0,90);c.pose('scanner',-15,13.6,0,90);c.boite(-15.4,0,6.25,-14.6,2.4,8.2,'grisC')
    c.cloison('x',10.5,25.75,12.4,0,H-.25,'blanc','O4 O11.6');c.site('A',18,18);c.pose('tapis',18.4,18.2,0,0);[c.pose('valise' if i%2 else 'valiseR',x,z,.42,r) for i,(x,z,r) in enumerate(((15.4,17.4,90),(17.4,19,85),(19.6,17.4,95),(21.2,18.9,80)))];c.pose('caisseG',23.8,22,0,6);c.pose('chariotB',12.6,22,0,90);c.mob('valise',21,15,0,40);c.mob('valiseR',14.4,14.6,0,10);c.mob('carton',24.6,14);[c.pose('attente',x,22.9,0,180) for x in(-20,-16.6,1.4)];c.pose('distributeur',-25.2,12,0,90);c.pose('distributeur',5.8,23.2,0,180);c.pose('kiosque',1,8.4,0,180);[c.pose('jardiniere',x,z,0,0,True,.8) for x,z in((-9.4,8),(1.2,14.8),(12,8.4))];c.pose('comptoir',22,8.6,0,-90);[c.mob('tabouret',20.6,z) for z in(7.8,8.8,9.8)];c.pose('etagere',25.3,8.6,0,-90)
    # salle d'embarquement
    y=H;[c.pose('attente',x,z,y,r) for x,z,r in((-22,8,0),(-22,10.4,180),(-18.6,8,0),(-18.6,10.4,180),(14,9,0),(14,11.4,180),(20,9,0),(20,11.4,180),(-14,21.6,180),(14,21.6,180))];c.pose('enregistrement',5.4,8.6,y,0);c.pose('kiosque',-12,13.4,y,90);c.pose('comptoir',20,17.4,y,0);[c.mob('tabouret',x,18.8,y) for x in(19,20,21)];c.pose('etagere',20,14.8,y);[(c.mob('tableRonde',x,z,y),c.mob('chaise',x-.8,z,y,90),c.mob('chaise',x+.8,z,y,-90)) for x,z in((16.4,18.6),(23.6,19.6))];[c.mob(n,x,z,y,r) for n,x,z,r in(('valise',-20.3,9.2,0),('valiseR',15.6,10,30),('plante',-25.2,22.8,0),('plante',25.2,7.2,0),('plante',-7.8,7,0))];c.pose('distributeur',-25.2,17,y,90)
    [c.led(x,H-.25,z,19) for x in(-22,-13.5,-1.5,4,14,22) for z in(8.6,21.6)];[c.led(x,H-.25,15,19) for x in(-21,-13,14,22)];[c.led(x,2*H-.25,z,19) for x in(-22,-14,-6,1,8,14,22) for z in(8.8,15,21.4)]
    # passerelle d'embarquement
    zb=AZ+2.0;x0,x1=AX+8.3-1.2,AX+8.3+1.2;c.pan(x0,zb,x1,Z0,F,H,'S','moquette',2.4,'grisC');c.quad((x0,F-.1,zb),(x1-x0,0,0),(0,H-F,Z0-zb),'grisC')
    n=5;dz=(Z0-zb)/n
    for i in range(n):
        a,b=zb+i*dz,zb+(i+1)*dz
        for s,xx in((-1,x0),(1,x1)): p0,p1=sorted((xx,xx+s*.12));c.boite(p0,F-.1,a,p1,F+1.0+i*.14,b,'grisC');c.boite(p0,F+2.25,a,p1,F+3.0,b,'grisC');c.boite(p0,F+1.0,a,p1,F+2.3,a+.14,'grisC');c.J['vitres'].append([(p0+p1)/2,F+1.68,(a+b)/2+.06,b-a-.16,1.2,1])
    c.boite(x0-.12,F+2.9,zb-.1,x1+.12,F+3.05,Z0,'grisC');[c.boite(x-.2,0,z-.2,x+.2,2.9,z+.2,'grisF') for x in(x0+.3,x1-.3) for z in(-2.6,2.4)];[c.led((x0+x1)/2,F+2.88,z,7) for z in(-6,-1,4)]
    c.dalle(26,14,27.4,16.6,H,'larmee','grisC',.12);c.rampe(27.37,14,27.37,15.6,H,'acier');c.rampe(26,14.03,27.4,14.03,H,'acier');c.rampe(26,16.57,27.4,16.57,H,'acier');c.echelle(27.42,16.1,'W',0,H);c.echelle(26.02,15.85,'W',H,2*H)
    # tarmac, objectif B, tour de contrôle
    c.site('B',-21,-6);c.pose('tracteurB',-24.6,-9,0,30);[c.pose('chariotB',-26.6,z,0,4) for z in(-4.6,-1)];c.pose('conteneurB',-20,-20,0,90);c.pose('conteneurV',-28.6,-20,0,0);c.pose('caisseG',-18,-3,0,12);c.pose('caisseG',-23.2,-1.8,0,-6);[c.mob(n,x,z) for n,x,z in(('barilJ',-17,-8.6),('valise',-22.6,-7.6),('caisseP',-19.6,-9.4),('cone',-12,-20),('cone',12,-21),('cone',20,-2),('cone',-10,-1))]
    c.pose('camion',21,-4,0,-80);c.pose('fourgon',-14.5,1.2,0,85);c.pose('voitureR',24,2.6,0,80);c.pose('conteneurR',12,-24,0,90);c.pose('barriere',-6,-23,0,0);c.pose('barriere',4,-26,0,10);c.pose('barriere',-14,-26,0,-6);c.pose('generateur',18,-19,0,0);c.pose('caisseG',22.4,-9.4,0,0);c.pose('caisseG',5,-20.4,0,14);c.pose('citerne',28.8,-8,0)
    c.cadre='acier';t=trou(27.9,-19.6,'N',1.2);c.bat(24,-26.5,31,-19,[dict(N='W3.5',S='d3 v5.4',W='d3.6',E='W3.6',sol='betonSol',mur='blanc'),dict(N='F3.5',S='F3.5',W='F3.6',E='F3.6',sol='moquette',mur='grisC')],'betonB','gravier',.9,{0:[t]},corniche='acier',acces=[('W',4.8,.9)]);esc(c,27.9,-19.6,'N',0,3.2,1.2,'betonSol','blanc','acier');c.echelle(23.98,-22,'E',0,6.4);c.pose('antenne',28,-23,6.4,0,True,.5);c.pose('bureau',26,-25.4,3.2,0);c.mob('chaiseBureau',26,-24.4,3.2,180);c.led(27,2.95,-22.6,9);c.led(26,6.15,-23,9)
    # parvis
    [c.tapis(-32,z,32,z+.14,'blancM',.012) for z in(26.4,29)];[c.pose(n,x,27.8,0,90) for n,x in(('taxi',-20),('taxi',-13),('voitureN',14),('fourgon',22))];[c.pose('jardiniere',x,25.3,0,0,True,.8) for x in(-22,-5,7,19)];c.pose('barriere',-6,27.2,0,8);c.pose('barriere',7,28,0,-8);[c.reverbere(x,z,0,(1,.9,.7),'lampadaire',r) for x,z,r in((-26,25,0),(0,25,0),(26,25,0))];c.boite(-60,0,40,60,7,60,'betonB');c.boite(-70,0,-70,-45,9,-20,'tole');c.boite(40,0,-60,66,8,-30,'tole');[c.pose('sapin',x,36+abs(x)%5,0,x) for x in range(-44,45,8)]
    bases(c,RG(-30),RG(30.4));deps(c,[(-24.6,7,0),(24.6,20,0),(0,-31,0),(0,31.2,0),(25,-25.6,0),(AX-6.2,AZ,F),(-25,7,H),(-17,-18,0)],[(9.8,23,0),(-25,22.8,0),(24.8,23,H),(26.6,-20.2,3.2),(-29,-10,0)]);return c
# =============================================================================== 8. PONT
def pont():
    c=Carte('pont','Pont de Minuit','Deux quais, un pont bloqué et une péniche, la nuit','nuit',(.4,.7,.5),(.45,.6,1.0),(.09,.12,.22),(.2,.2,.3),(.05,.05,.07),[-30,-32,30,32,15],1.2,['#121a29',30,190],0,'mer')
    c.cadre='noir';c.porteM='boisF';c.linteau='gres';c.J['air']='pluie'
    E=70
    for z0,z1 in((-E,-9),(9,E)): c.boite(-E,-2.5,z0,E,0,z1,'asphalte2',faces='YzZ')
    c.boite(-E,-2,-9,E,-.9,9,'boue',faces='Y');c.boite(-E,-1.2,-9,E,-.62,9,'eau2',False,faces='Y')
    for s in(-1,1):
        a,b=sorted((s*9,s*13));c.tapis(-30,a,30,b,'pavesM',.03);z=s*9.0
        # parapet du quai, ouvert aux escaliers et passerelles
        for x0,x1 in((-30,-22.8),(-19.2,-14.6),(-11.4,-1.6),(1.6,5.8),(14.2,22.4),(25.6,30)): p,q=sorted((z,z+s*.35));c.boite(x0,0,p,x1,.85,q,'gres');c.boite(x0-.05,.85,p-.05,x1+.05,.95,q+.05,'gres',False)
        for x in(0,24): c.escalier(x,z-s*1.35,'N' if s<0 else 'S',3 if x else 2.8,-.9,0,1.35,'gres','gres')
    # pont des voitures
    x0,x1=6,14;D=3.4;c.dalle(x0,-10,x1,10,D,'goudron','beton',.5);c.pan(x0,-22,x1,-10,0,D,'S','goudron',0,'pierreG');c.pan(x0,10,x1,22,0,D,'N','goudron',0,'pierreG');[c.tapis(9.93,z,10.07,z+1.4,'blancM',D+.012) for z in range(-9,9,3)]
    for xx in(x0,x1):
        s=-1 if xx==x0 else 1;p,q=sorted((xx,xx-s*.3));c.boite(p,D,-10,q,D+1.0,10,'gres');[c.boite(p-.1,D,z-.35,q+.1,D+1.3,z+.35,'gres') for z in(-10,-5,0,5,10)]
        for i in range(8):
            for g in(-1,1): t=i/8;zz=g*(22-12*t);w=g*(22-12*(i+1)/8);a,b=sorted((zz,w));c.boite(p,D*t,a,q,D*(i+1)/8+.95,b,'gres')
    for z in(-3.2,3.2): c.boite(x0+.4,-.9,z-.8,x1-.4,2.9,z+.8,'pierreG')
    [c.boite(x0-.25,D-.5,z-1.4,x0,D-.1,z+1.4,'gres',False) for z in(-7,0,7)]
    [c.reverbere(x,z,1) if 0 else (c.pose('lanterne',x,z,D),c.L.append((x,D+3.2,z,52,38,20,.05,0,-1,0,-2))) for x,z in((6.7,-8),(13.3,0),(6.7,8))]
    c.pose('bus',12.2,-3.5,D,0);c.pose('epave',7.6,3.8,D,0);c.feu(7.6,D+.95,5,.9,16);c.pose('voitureN',12.4,6.6,D,0);c.pose('taxi',7.5,-6.6,D,0);c.pose('epave',12,15.6,1.75,0) if 0 else None;c.pose('caisseG',10.2,1.6,D,12);[c.mob('cone',x,z,D) for x,z in((10.4,8.4),(7.6,-9.4),(12.8,2.2))];c.site('A',9.2,-1.4,D)
    # passerelle piétonne
    a,b=-14.2,-11.8;c.dalle(a,-10,b,10,3.2,'planches','acier',.16);[c.rampe(x,-10,x,10,3.2,'vertF') for x in(a,b)];[c.boite(x-.1,-.9,z-.1,x+.1,3.05,z+.1,'vertF') for x in(a+.15,b-.15) for z in(-9.8,-3.4,3.4,9.8)]
    for s in(-1,1):
        z0,z1=sorted((s*10,s*11.7));c.dalle(a,z0,b,z1,3.2,'planches','acier',.16);c.escalier(a-18*.27,s*10.85,'E',1.6,0,3.2,None,'planches','vertF');c.rampe(b,z0,b,z1,3.2,'vertF');c.rampe(a,s*11.68,b,s*11.68,3.2,'vertF');c.pose('lanterne',b,s*4.5,3.2,0,False,.7);c.L.append((b,5.5,s*4.5,34,24,12,.05,0,-1,0,-2));c.boite(b-.25,0,s*11.5-.1,b-.05,3.05,s*11.5+.1,'vertF')
    # péniche, objectif B
    c.boite(-26,-.9,-5.2,-16,0,5.2,{'Y':'planchesB','*':'rouille'});[c.boite(*q,'rouille') for q in((-26,0,-5.2,-25.8,.5,5.2),(-16.2,0,-5.2,-16,.5,5.2))];c.site('B',-19,0);c.cadre='blancM';c.mur('N',-25.6,-21.4,-3.4,0,2.5,'blancM','boisF','w2.1',.12);c.mur('S',-25.6,-21.4,3.4,0,2.5,'blancM','boisF','w2.1',.12);c.mur('E',-3.28,3.28,-21.4,0,2.5,'blancM','boisF','w1.4 o3.28 w5.2',.12);c.mur('W',-3.28,3.28,-25.6,0,2.5,'blancM','boisF','w1.6 w4.9',.12);c.dalle(-25.7,-3.5,-21.3,3.5,2.62,'bleuA','planches',.12);c.echelle(-21.38,2.9,'W',0,2.62);c.suspension(-23.4,2.5,0,6);c.pose('lit',-25,2.2,0,0,True,.8);c.mob('table',-23.4,-2.2);c.mob('chaise',-22.6,-1.4,0,200)
    for s in(-1,1): c.dalle(-22.4,min(s*5.1,s*9.2),-19.6,max(s*5.1,s*9.2),.06,'planches','planches',.1);c.rampe(-22.4,min(s*5.2,s*9),-22.4,max(s*5.2,s*9),.06,'noir');c.rampe(-19.6,min(s*5.2,s*9),-19.6,max(s*5.2,s*9),.06,'noir')
    c.pose('caisseG',-17.4,2.8,0,10);c.pose('caisseG',-18.4,-3.4,0,-8);[c.mob(n,x,z) for n,x,z in(('tonneau',-17,-1.8),('tonneau',-20.4,3.8),('caisseP',-17,1.2))];c.pose('bateau',0,-3.4,-.85,70);c.pose('bateau',19,4.2,-.85,-60);c.L.append((-18.6,2.6,0,20,14,8,.06,0,-1,0,-1));c.boite(-18.64,0,-.04,-18.56,2.7,.04,'noir')
    [c.pose('rocherM',x,z,-.9,r) for x,z,r in((3.6,5.4,0),(16.6,-5,90),(-6,6.8,200),(27.6,-2,30),(20.4,-7,10),(-8,-6,60))]
    # immeubles : trois étages et toit de chaque côté
    for s in(-1,1):
        z0,z1=(-27.5,-14.5) if s<0 else (14.5,27.5);ex='briqueR' if s<0 else 'enduitB';fr,ba=('S','N') if s<0 else ('N','S');vz=lambda v:v if s<0 else -v
        c.cadre='blancM';T={0:[trou(-3.6,vz(-18.4),'N' if s<0 else 'S',1.3)],1:[trou(-17.6,vz(-23.6),'S' if s<0 else 'N',1.3)]}
        fc=lambda k:{fr:k[0],ba:k[1]};fl=dict(W='v3 v6.5 v10',E='v2.2 v5 d10.7' if s<0 else 'd1.8 v7.5 v10.3');f3=dict(W='v3 v6.5 v10',E='v3 v6.4 v10')
        c.bat(-19,z0,-2,z1,[dict(sol='damier',mur='enduitJ',**fc(('W2.6 d6 W10 d13.4','v3 d7.1 v13')),W='W3 d7 v10.4',E='W3 W6.6 d10.7' if s<0 else 'd1.8 W5.9 W9.5'),dict(sol='chevron',mur='enduitV',**fc(('v3 v6.4 v9.8 v13.4','v3 v8 v13')),**fl),dict(sol='moquette2',mur='enduitB',**fc(('v3 F7.5 v13.4','v3 v8 v13')),**f3)],ex,'gravier',.9,T,corniche='gres',acces=[('E',8.8,.9)])
        esc(c,-3.6,vz(-18.4),'N' if s<0 else 'S',0,3.2,1.3,'planches','boisF','noir');esc(c,-17.6,vz(-23.6),'S' if s<0 else 'N',3.2,6.4,1.3,'planches','boisF','noir')
        c.echelle(-1.98,vz(-18.45) if s<0 else 14.75+8.8,'W',0,9.6) if s>0 else c.echelle(-1.98,z0+.25+8.8,'W',0,9.6)
        c.dalle(-2,min(vz(-17.8),vz(-15.4)),-.6,max(vz(-17.8),vz(-15.4)),3.2,'larmee','noir',.12);[c.rampe(*q,3.2,'noir') for q in((-.6,vz(-17.8),-.6,vz(-15.4)),(-2,vz(-17.8),-.6,vz(-17.8)))]
        for y in(0,3.2,6.4):
            c.cloison('z',z0+.25,z1-.25,-10.4,y,2.95,'enduitV' if y else 'enduitJ','o4 o9');[c.suspension(x,y+2.95,vz(z),8) for x in(-15,-6.4) for z in(-17.6,-24)]
        c.pose('comptoir',-14.6,vz(-24.2),0,0 if s<0 else 180);c.pose('etagere',-14.6,vz(-26.8),0,0 if s<0 else 180);[(c.mob('tableRonde',x,vz(z)),c.mob('chaise',x-.8,vz(z),0,90),c.mob('chaise',x+.8,vz(z),0,-90)) for x,z in((-16.6,-17),(-12.6,-19))];c.pose('canape',-6.4,vz(-26.6),3.2,0 if s<0 else 180);c.pose('lit',-13,vz(-26),3.2,0 if s<0 else 180);c.pose('armoire',-9,vz(-26.8),3.2,0 if s<0 else 180);c.mob('table',-6.8,vz(-20.6),3.2,90);c.mob('chaise',-5.8,vz(-20.6),3.2,-90);c.pose('canape',-13.6,vz(-16.4),6.4,180 if s<0 else 0);c.mob('table',-6.6,vz(-24),6.4);c.mob('chaise',-6.6,vz(-23),6.4,180);c.pose('sacs',-11,vz(-15),9.6,180 if s<0 else 0);c.pose('clim',-6,vz(-24),9.6);c.pose('citerne',-16,vz(-24),9.6);c.mob('caisseP',-8.4,vz(-16.6),6.4)
        c.cadre='noir';c.porteM='rougeM' if s<0 else 'bleuA';za,zb=sorted((vz(-24.6),vz(-15)))
        c.bat(18,za,28,zb,[dict({fr:'F2.6 D6.4',ba:'d3 v7'},W='d5 v7.6',E='v3',sol='carrelage',mur='carrelage')],'briqueR' if s>0 else 'enduitR','gravier',.9,corniche='gres',acces=[('W',2.2,.9)]);c.echelle(17.98,za+2.45,'E',0,3.2);c.pose('comptoir',23,vz(-21),0,0 if s<0 else 180);c.pose('etagere',25.6,vz(-24.2),0,0 if s<0 else 180);c.pose('distributeur',27.3,vz(-17),0,-90);c.mob('tabouret',22.4,vz(-19.6));c.mob('caisseP',19.2,vz(-23.6));c.neon(23,2.95,vz(-18.4),0,10);c.neon(23,2.95,vz(-22.4),0,8);c.pose('sacs',23,vz(-15.8),3.2,180 if s<0 else 0)
        c.panneau('HÔTEL DU QUAI' if s<0 else 'LE PASSEUR',-10.5,2.95,vz(-14.4),0 if s<0 else 180,6,.6,'#ffe6b0','#3a1512' if s<0 else '#12303a',1);c.panneau('BAR' if s<0 else 'GARAGE',23,3.0,vz(-14.9),0 if s<0 else 180,2.6,.6,'#ff5a3c' if s<0 else '#4fb7ff','#0c0e12',2.5);c.L.append((23,2.7,vz(-14.2),*((16,4,2) if s<0 else (3,9,16)),.3,0,-1,0,-1))
        [c.reverbere(x,vz(z),24,(1,.68,.34)) for x,z in((-22,-12.4),(1.8,-12.6),(16,-13),(27.5,-12.2),(4.4,-24),(-24.6,-22),(15.6,-28))]
        [c.pose(n,x,vz(z),0,r) for n,x,z,r in(('voitureR',-24.4,-18,4),('fourgon',2.4,-19,0),('banc',-7,-11.6,0 if s<0 else 180),('banc',19,-11.6,0 if s<0 else 180),('feuR',15.2,-14.6,0),('caisseG',4,-13.4,10),('caisseG',16,-20.6,0),('voitureN',-24,-28.6,90),('caisseG',2,-26.4,14),('barriere',10,-24.4,0))];[c.mob(n,x,vz(z)) for n,x,z in(('poubelle',-20,-14),('poubelle',16.6,-17),('barilR',4.6,-22),('tonneau',29,-13),('caisseP',-1,-29))]
    # la ville autour
    r=random.Random(5)
    for s in(-1,1):
        x=-60
        while x<60: w=r.uniform(7,12);h=r.uniform(9,18);z=s*33;p,q=sorted((z,z+s*8));c.boite(x,0,p,x+w,h,q,r.choice(['briqueR','enduitB','enduitR','pierreG']));[c.pb(True,x+1+i*2.2,1.2+k*3,z-s*.04,x+2.1+i*2.2,2.9+k*3,z,'lampe' if r.random()<.0 else 'ecran') for i in range(int(w/2.3)) for k in range(int(h/3.1))];x+=w
    for x0 in(-31,31):
        for s in(-1,1): p,q=sorted((x0,x0+math.copysign(9,x0)));c.boite(p,0,min(s*13,s*33),q,r.uniform(8,13),max(s*13,s*33),r.choice(['briqueR','enduitB']))
        p,q=sorted((x0,x0+math.copysign(6,x0)));c.boite(p,2.2,-13,q,5,13,'gres');c.boite(p,-1,-13,q,-.0,13,'gres') if 0 else None
    c.tapis(-30,-.0-.12,-29.9,0,'noir') if 0 else None
    bases(c,RG(-30.4),RG(30.4));deps(c,[(-4,-26.4,0),(-4,26.4,0),(0,-31.2,0),(0,31.2,0),(-24.6,-2.4,0),(26,-20,0),(26,20,0),(13,9,D)],[(-17.6,-15.6,3.2),(-17.6,15.6,3.2),(-13,0,3.2),(24,0,-.9),(6.9,-9,D)]);return c
# =============================================================================== 9. GARE
def wagon(c,x0,z,L,y,ext,inte,sol,bouts='WE',dec=0):
    """voiture de voyageurs dans laquelle on circule ; axe x, largeur 3 m"""
    z0,z1=z-1.5,z+1.5;H=2.5;o='D1.5 W4.6 W7 D%g W%g W%g D%g'%(L/2,L/2+2.6 if L>13 else L/2+2.5,L-4.6 if L-4.6-L/2-2.6>2.35 else L/2+5,L-1.5)
    o='D%g '%(1.5+dec)+' '.join('W%g'%(3.8+dec+i*2.45) for i in range(int((L-7.6)/2.45)+1))+' D%g'%(L-1.5)
    lt,pm,cd=c.linteau,c.porteM,c.cadre;c.linteau=None;c.porteM=ext;c.cadre='noir'
    c.mur('N',x0,x0+L,z0,y,H,ext,inte,o,.1);c.mur('S',x0,x0+L,z1,y,H,ext,inte,o,.1);c.mur('W',z0+.1,z1-.1,x0,y,H,ext,inte,'d1.4' if 'W' in bouts else '',.1);c.mur('E',z0+.1,z1-.1,x0+L,y,H,ext,inte,'d1.4' if 'E' in bouts else '',.1)
    c.linteau,c.porteM,c.cadre=lt,pm,cd;c.boite(x0,y-.32,z0,x0+L,y+.03,z1,{'Y':sol,'*':'noir'});c.boite(x0,y+H,z0,x0+L,y+H+.08,z1,{'y':'blanc','*':ext});c.pose('toitWagon',x0+L/2,z,y+H+.06,90,False,1) if abs(L-16)<.1 else None
    [c.pose('bogie',x,z,y-1.17,90,False,1) for x in(x0+2.6,x0+L-2.6)]
    n=int((L-7)/1.75)
    for i in range(n): x=x0+3.9+i*1.75;[c.pose('siegesA',x,z+s*.93,y,90 if i%2 else -90,True,.62) for s in(-1,1)]
    [c.L.append((x0+L*(i+.5)/4,y+H-.12,z,15,17,18,.3,0,-1,0,-.3)) for i in range(4)];c.boite(x0+1,y+H-.03,z-.12,x0+L-1,y+H-.005,z+.12,'lampeF',False)
def gare():
    c=Carte('gare','Gare Centrale','Grande halle, trains à quai et passerelle','matin',(-.52,.66,.54),(5.6,4.6,3.4),(.48,.66,.98),(1.36,1.28,1.16),(.42,.42,.4),[-30,-32,30,32,15],1.05,['#cfd4d8',70,300],0,'ville')
    c.cadre='vertF';c.porteM='noyer';c.linteau='gres';Y=-.9
    # quais et fosses des voies
    for z0,z1,m in((-60,-32.9,'pavesM'),(-32.9,-28,'pavesM'),(-28,-9,'dalleG'),(-5,5,'trottoir'),(9,28,'dalleG'),(28,60,'pavesM')): c.boite(-70,-2,z0,70,0,z1,{'Y':m,'*':'beton'},faces='YzZ')
    for z in(-7,7):
        c.boite(-70,-2,z-2,70,Y,z+2,'ballast',faces='Y');[c.pose('voie',x,z,Y,90) for x in range(-55,60,10)]
        for q,s in((z-2,1),(z+2,-1)): p=sorted((q,q-s*.42));c.tapis(-30,p[0],30,p[1],'blancM',.012);p=sorted((q-s*.7,q-s*.95));c.tapis(-30,p[0],30,p[1],'jauneM',.014)
        for x in(-28.6,28.6): c.escalier(x,z,'N',1.6,Y,0,None) if 0 else None
        for x in(-24.6,25.4):
            for s in(-1,1): c.escalier(x,z+s*.65,'N' if s<0 else 'S',1.4,Y,0,1.35,'betonSol','beton')
    # trains
    wagon(c,-21,-7,16,0,'blancM','grisC','moquette','E');wagon(c,-4.4,-7,16,0,'blancM','grisC','moquette','W');c.pose('motrice',17.6,-7,-.85,90)
    wagon(c,-9,7,16,0,'orange','blanc','moquette2','E');wagon(c,7.6,7,16,0,'orange','blanc','moquette2','W',.95);c.pose('motriceR',-15,7,-.85,-90)
    [c.boite(x0,.1,z+s*1.505-.004,x0+16,.75,z+s*1.505+.004,m,False,faces='zZ') if 0 else None for x0,z,m in() for s in(-1,1)]
    # bâtiments voyageurs nord et sud
    H=5.6
    for s in(-1,1):
        z0,z1=(-28,-16) if s<0 else (16,28);fr,qu=('N','S') if s<0 else ('S','N');mi='enduitJ' if s<0 else 'enduitB';V=lambda v:v if s<0 else -v
        o=dict({fr:'F3 O8.4 F14 O20 O26 F32 O37.6 F43',qu:'O4 F9.4 O15 O23 O31 F36.6 O42'})
        c.mur(fr,-23,23,z0 if s<0 else z1,0,H,'gres',mi,o[fr],.4);c.mur(qu,-23,23,z1 if s<0 else z0,0,H,'gres',mi,o[qu],.4);c.mur('W',z0+.4,z1-.4,-23,0,H,'gres',mi,'O5.6',.4);c.mur('E',z0+.4,z1-.4,23,0,H,'gres',mi,'O5.6',.4)
        c.dalle(-23,z0,23,z1,H+.3,'gravier','plafond',.3);c.tapis(-22.7,z0+.3,22.7,z1-.3,'damier',.028)
        for a in((-23.2,z0-.2,23.2,z0+.1),(-23.2,z1-.1,23.2,z1+.2),(-23.2,z0,-22.9,z1),(22.9,z0,23.2,z1)): c.boite(a[0],H+.3,a[1],a[2],H+1.2,a[3],'gres')
        c.boite(-23.3,H-.05,z0-.3,23.3,H+.32,z1+.3,'gres',False)
        zf=z0 if s<0 else z1;[c.boite(x-.35,0,min(zf,zf+s*.35),x+.35,H,max(zf,zf+s*.35),'gres') for x in(-23,-17.5,-11.6,-6,6.2,11.8,17.4,23)]
        c.boite(-4,H,min(zf,zf-s*1.4),4,H+3.4,max(zf,zf-s*1.4),'gres');c.boite(-4.3,H+3.4,min(zf+s*.2,zf-s*1.6),4.3,H+3.8,max(zf+s*.2,zf-s*1.6),'ardoise');c.pose('horlogeG',0,zf+s*.08,H+3.6,0,False,1.9);c.panneau('GARE CENTRALE',0,H-.62+.0,zf+s*.4,180 if s<0 else 0,8,.8,'#f4e6c0','#24382f')
        for x in(-15,-5,5,15): c.pose('lustre',x,V(-22),H,0,False,1.3);c.L.append((x,H-1.4,V(-22),62,46,26,.6,0,-1,0,-1))
    c.panneau('10:05 LILLE EUROPE  V1\n10:12 PARIS NORD  V2\n10:20 BRUXELLES  V1\n10:31 CALAIS  V2',0,3.6,-16.3,180,5.6,1.7,'#ffd23c','#0c0e12',1);c.panneau('ARRIVÉES\n10:02 RENNES   10:09 LYON\n10:26 NANTES   10:33 METZ',0,3.6,16.3,0,5.6,1.5,'#ffd23c','#0c0e12',1)
    # hall nord : billets, kiosque ; hall sud : café, consigne
    [c.pose('billets',x,-16.9,0,180) for x in(-11,-10,-.0-3.9+.0,)];c.pose('comptoir',-17,-24.6,0,90);c.pose('comptoir',17,-24.4,0,-90);c.pose('kiosque',-5,-23,0,20);[c.pose('attente',x,-20,0,r) for x,r in((8,0),(12,0),(-13,0))];[c.pose('attente',x,-21.2,0,180) for x in(8,12)];c.pose('jardiniere',3,-24.4,0,0,True,.85);c.pose('casiers',20,-27.2);c.pose('casiers',18,-27.2);c.pose('distributeur',22,-19,0,-90)
    c.pose('comptoir',14,24.6,0,180);c.pose('etagere',11.4,27.2,0,180);[c.mob('tabouret',x,23.2) for x in(13,14,15)];[(c.mob('tableRonde',x,z),c.mob('chaise',x-.8,z,0,90),c.mob('chaise',x+.8,z,0,-90)) for x,z in((9,20),(13,19.6),(17.6,21),(8.4,24))];[c.pose('casiers',x,27.2,0,180) for x in(-19,-17,-12.2)];c.pose('attente',-13,20.4,0,0);c.pose('attente',-17,20.4,0,0);c.pose('kiosque',1.6,23,0,200);c.pose('caisseG',-20.6,23.6,0,5);c.pose('jardiniere',-6,23.4,0,0,True,.85)
    # quais : objectifs
    c.site('A',12,0);c.site('B',-15,-12);c.pose('kiosque',4,0,0,0);c.pose('kiosque',-8,0,0,180);c.pose('caisseG',15.4,-2,0,8);c.pose('caisseG',9.6,2.4,0,-6);c.pose('caisseG',-15.6,-14.4,0,4);c.pose('chariotB',-11.4,-10.8,0,90);c.pose('chariotB',18.8,12.4,0,90);c.pose('tracteurB',14.6,12.6,0,90);[c.pose('banc',x,z,0,r) for x,z,r in((-3,-1,180),(-3,1,0),(18.6,0,90),(-14,.8,0),(4,-11.6,0),(8,11.8,180),(-4,12.2,180))];[c.pose('billets',x,z,0,r) for x,z,r in((0,-2.2,180),(0,2.2,0))]
    [c.mob(n,x,z,0,r) for n,x,z,r in(('valise',13.6,1.4,10),('valiseR',-13.2,-13.4,40),('valise',-2.4,2.6,0),('valiseR',7,-13,70),('caisseP',10.8,-2.6,0),('poubelle',6.6,3.4,0),('poubelle',-6.4,-3.4,0),('poubelle',20,-11,90),('valise',-20,12,0),('tonneau',20.8,14.4,0),('caisseP',-16.6,-10,20),('plante',-21,-16.9,0))]
    # halle : poteaux, arches et verrière
    for x in range(-27,28,9):
        [c.pose('poteauF',x,z,0) for z in(-4.4,4.4) if not -22<x<-16];c.pose('ferme',x,0,5.0,90,False,1.52)
        [c.boite(x-.12,0,z-.12,x+.12,5.2,z+.12,'vertF') for z in(-15.2,15.2) if x]
    n=16;R,hh=15.2,6.7;pt=lambda i:(R*math.cos(math.pi*i/n),5.1+hh*math.sin(math.pi*i/n))
    for i in range(n):
        (a,ya),(b,yb)=pt(i),pt(i+1);vit=i in(5,6,7,8,9,10)
        if not vit: c.quad((-30,ya,a),(60,0,0),(0,yb-ya,b-a),'toleB');c.quad((-30,yb-.04,b),(60,0,0),(0,ya-yb,a-b),'planchesB')
        else: [c.quad((x,ya,a),(.16,0,0),(0,yb-ya,b-a),'vertF') for x in range(-30,31,3)];[c.quad((x,yb,b),(.16,0,0),(0,ya-yb,a-b),'vertF') for x in range(-30,31,3)]
    [c.boite(-30,y-.06,z-.06,30,y+.06,z+.06,'vertF',False) for z,y in(pt(i) for i in range(1,n))]
    [c.pose('horlogeG',x,z,4.9,r,False,1.2) for x,z,r in((9,0,90),(-9,0,90),(0,-12.4,0),(0,12.4,0))];[c.panneau('VOIE %d'%v,x,3.6,z,r,1.8,.5,'#ffffff','#1f4f9c') for v,z in((1,-4.2),(2,4.2)) for x in(-4.6,13) for r in(0,180)]
    # passerelle au-dessus des voies
    c.dalle(-20.4,-9.6,-17.6,9.6,4.3,'larmee','vertF',.18);[c.rampe(x,-9.6,x,9.6,4.3,'vertF') for x in(-20.4,-17.6)];[c.boite(x-.12,0,z-.12,x+.12,4.12,z+.12,'vertF') for x in(-20.2,-17.8) for z in(-9.35,-4,4,9.35)]
    for s in(-1,1): c.escalier(-19,s*(9.6+24*.2),'N' if s>0 else 'S',2.2,0,4.3,24*.2,'larmee','vertF')
    # parvis
    for s in(-1,1): [c.pose(n,x,s*z,0,r) for n,x,z,r in(('taxi',-14,30.4,90),('voitureN',-25.6,24,0),('fourgon',26,22,4),('banc',26.6,14,90),('caisseG',-26.4,18,6),('barriere',16.4,29.6,0),('caisseG',25.4,28.4,0))];[c.reverbere(x,s*29.2,0) for x in(-20,-8,8,20)]
    r=random.Random(8)
    for s in(-1,1):
        x=-50
        while x<50: w=r.uniform(7,11);p,q=sorted((s*36,s*44));h=r.uniform(8,14);c.boite(x,0,p,x+w,h,q,r.choice(['briqueR','enduitB','enduitJ','enduitR']));[c.pb(True,x+1+i*2.2,1.2+k*3,s*36-s*.04,x+2.1+i*2.2,2.9+k*3,s*36,'ecran') for i in range(int(w/2.3)) for k in range(int(h/3.1))];x+=w
        for z0,z1 in((-32,-15.4),(15.4,32)): p,q=sorted((s*30.2,s*36));c.boite(p,0,z0,q,8,z1,'briqueR')
        p,q=sorted((s*30.05,s*30.3));[c.boite(p,-.9,z0,q,2.6,z1,'briqueR') for z0,z1 in((-15.4,-9),(-5,5),(9,15.4))]
    bases(c,RG(-30.6),RG(30.6));deps(c,[(-21.8,-27,0),(21.8,27,0),(0,-31.4,0),(0,31.4,0),(22,0,0),(-12.6,-7,0),(2,7,0)],[(21.6,-17,0),(-21.6,17,0),(10,-7,0),(-19,0,4.3),(-26,0,0)]);return c
# =============================================================================== 10. FORÊT
def foret():
    c=Carte('foret','Forêt Noire','Chalet perdu, campement et ruisseau dans la brume','matin',(.62,.42,-.50),(4.6,3.5,2.2),(.30,.42,.56),(.86,.86,.78),(.12,.14,.07),[-30,-32,30,32,14],1.12,['#9aa79f',14,105],0,'vent')
    c.cadre='planchesB';c.porteM='planches';c.linteau=None;c.J['air']='pollen'
    E=62
    for a in((-E,-E,8,E),(12,-E,E,E)): c.boite(a[0],-1.5,a[1],a[2],0,a[3],{'Y':'solForet','*':'boue'},faces='YxX')
    c.boite(8,-1.5,-E,12,-.62,E,'boue',faces='Y');c.boite(8,-.8,-E,12,-.42,E,'eau2',False,faces='Y')
    for z in(-24,-13.5,13.5,24):
        for s in(-1,1): c.escalier(10+s*.7,z,'E' if s>0 else 'W',2.4,-.62,0,1.3,'roche','roche')
    for a in((-1.6,-32,1.4,-13),(-1.4,13,1.6,32),(-12,-1.3,8,1.3),(12,-1.3,20,1.3)): c.tapis(*a,'chemin',.012)
    # pont de bois
    for z in(0,): c.dalle(7.4,-1.7,12.6,1.7,.12,'planches','planches',.14);[c.rampe(7.4,q,12.6,q,.12,'planchesB') for q in(-1.65,1.65)]
    c.pose('troncC',10,-7.6,.02,90);c.pose('troncC',10,18.6,.02,84);c.pose('troncC',10,-19,.02,97)
    # grande cabane (objectif A)
    X0,Z0,X1,Z1=-22,-7,-9,6;t=trou(-20.9,4.7,'N',1.2);R='rondins'
    c.bat(X0,Z0,X1,Z1,[dict(N='W3 d8 v11',S='v2.9 d4.9 W10.6',W='v4.4 v9',E='W2.8 D6.2 W10',sol='planches',mur=R,plaf='planchesB'),dict(h=2.7,N='v3 v10',S='v3 v10',W='v6',E='v2.8 d6.2 v10',sol='planches',mur=R,plaf='planchesB')],R,None,0,{0:[t]});esc(c,-20.9,4.7,'N',0,3.2,1.2,'planches',R,'planchesB');c.toit2(X0,Z0,X1,Z1,5.9,3.4,'z','bardeau',R,.9);plaf(c,X0+.25,Z0+.25,X1-.25,Z1-.25,5.88,'planchesB')
    for y in(0,3.2):
        for x in(X0,X1):
            for z in(Z0,Z1): c.boite(x-.18,y,z-.18,x+.18,y+2.9,z+.18,'planchesB',False)
    c.dalle(X1,-3.6,X1+2,2.8,3.2,'planches','planches',.16);[c.rampe(*q,3.2,'planchesB') for q in((X1+2,-3.6,X1+2,2.8),(X1,-3.6,X1+2,-3.6),(X1,2.8,X1+2,2.8))];[c.boite(X1+1.8,0,z-.1,X1+2,3.05,z+.1,'planchesB') for z in(-3.5,2.7)];c.site('A',-14.6,-1);c.boite(-15.6,0,5.2,-13,8.6,6.3,'moellon');c.boite(-15,0,5.14,-13.6,.95,5.22,'noir',False);c.feu(-14.3,.1,5.0,.55,9)
    c.pose('canape',-14.3,2.6,0,0);c.mob('table',-17.4,-4.4);[c.mob('chaise',x,z,0,r) for x,z,r in((-17.8,-5.4,0),(-17,-3.4,180),(-16.2,-4.5,-90))];c.pose('etagere',-20.6,-6.4);c.pose('comptoir',-12,-5.6,0,0);c.mob('tonneau',-10.2,4.8);c.mob('caisseP',-19.6,-1,0,12);c.pose('lit',-20.6,-5.6,3.2);c.pose('lit',-17.6,-5.6,3.2);c.pose('armoire',-14,5.4,3.2,180);c.mob('table',-12,-4.6,3.2);c.mob('chaise',-12,-3.6,3.2,170);c.mob('carton',-17.6,4.8,3.2);[c.suspension(x,y,z,7,(1,.66,.34)) for x,y,z in((-18.6,2.95,-3.4),(-12.4,2.95,-3),(-17,2.95,2.4),(-16,5.85,-3),(-13.4,5.85,2.6))]
    # campement (objectif B)
    c.site('B',21,3);c.pose('feuCamp',21,3);c.feu(21,.2,3,.8,22);[c.pose('tente',x,z,0,r) for x,z,r in((25.6,-.6,60),(25.4,6.8,120),(18.6,8.4,180))];[c.pose('troncC',x,z,0,r,True,.55) for x,z,r in((18.7,2.6,0),(21,.6,90))];c.pose('caisseG',16.4,5.6,0,8);c.pose('caisseG',17.2,-1.6,0,-14);[c.mob(n,x,z) for n,x,z in(('tonneau',23.4,4.6),('caisseP',19.2,5.2),('caisseP',23,.4),('tabouret',22.6,2.4))];c.pose('bois',27.6,3,0,90);c.reverbere(16,2.6,12,(1,.62,.3))
    # petites cabanes et tours de guet
    for x,z,s in((20,-18,-1),(20,20,1),(-19,-20,-1),(-18,19,1)):
        a,b=('S','N') if s<0 else ('N','S');c.bat(x-3,z-2.6,x+3,z+2.6,[dict({a:'d1.6 w4',b:'o3 '},h=2.7,W='w2.3',E='w2.3',sol='planches',mur='bardeau',plaf='planchesB')],'bardeau',None,0);c.toit2(x-3,z-2.6,x+3,z+2.6,2.7,1.5,'x','bardeau','bardeau',.5);plaf(c,x-2.75,z-2.35,x+2.75,z+2.35,2.68,'planchesB');c.pose('lit',x+2.1,z-1.2,0,0,True,.9);c.mob('table',x-1.8,z+(1.2 if s<0 else -1.2));c.mob('tabouret',x-.6,z);c.suspension(x,2.66,z,5,(1,.62,.3))
    tour_guet(c,4.6,-20,'planchesB');tour_guet(c,-5,20.6,'planchesB')
    # butte rocheuse centrale
    c.boite(-2.6,0,-4.2+.0,3.6,1.5,-2.4+.0,'roche') if 0 else None
    a=(-5,-10.4,4.4,-4.2);c.boite(-2.6,0,-9,2,1.5,-5.6,'mousse');c.pan(-2.6,-12.4,2,-9,0,1.5,'S','mousse',0,'roche');c.pan(-2.6,-5.6,2,-2.2,0,1.5,'N','mousse',0,'roche');[c.pose('rocherG',x,z,0,r,True,e) for x,z,r,e in((-4,-7.4,20,1.1),(3.4,-7,200,1.15),(-1,4.6,60,1.2),(3.6,8,10,1),(-5.4,9.4,120,1.1),(-9,-13,0,1),(15,-11.6,44,1.1),(15.6,14,90,1),(-26,-1,10,1.25),(26.6,-10,60,1.1),(-12,13.4,200,1.05))];c.pose('rocherM',-1.6,-8.2,1.5);c.pose('souche',1,-6.4,1.5)
    [c.pose(n,x,z,0,r) for n,x,z,r in(('troncC',-7,-18.4,70),('troncC',14.6,-24,20),('troncC',-10,24,110),('troncC',3.4,15.6,40),('souche',-14,-14,0),('souche',14,8.6,0),('souche',5,-13.6,0),('souche',-23,12,0),('bois',-7.4,-8.4,90),('bois',-24.4,3.4,90),('charretteF',-6.8,6,40),('puits',-6,-3.6+.0,10),('caisseG',-23.6,-13,5),('caisseG',24,13,0),('caisseG',-1,24.6,15),('caisseG',1,-24.4,-10))]
    [c.mob(n,x,z) for n,x,z in(('caisseP',-8,-4.8),('tonneau',-8.2,4.4),('tonneau',14,-2.6),('caisseP',13.4,2.6),('baril',-24,-8),('tonneau',17,-14.6))]
    # arbres et végétation
    no=[(-24,-9,-6,8.4),(7.2,-32,12.8,32),(15,-2.6,29,10),(16,-22,24,-14.6),(16,16.4,24,24),(-23,-24,-15,-16.6),(-22,15.6,-14,22.6),(2,-23,7.4,-17),(-7.6,17.6,-2,23.4),(-2.8,-32,2.8,-12),(-2.8,12,2.8,32),(-6,-13.6,5,-1.2),(-8,-1.6,20,1.6),(-12,-32,12,-28),(-12,28,12,32),(-10,2,-3,10)]
    seme(c,['pinG','pinH','pinG'],44,(-29,-31,29,31),21,no,(.85,1.15),True,2.7);no2=[(-23,-8,-8,7),(7.6,-32,12.4,32),(-1.9,-32,1.9,-12.6),(-1.9,12.6,1.9,32),(16.8,-21,23.2,-15.2),(16.8,17.2,23.2,22.8),(-22.2,-22.8,-15.8,-17.2),(-21.2,16.2,-14.8,21.8),(-12,-1.6,20,1.6),(-2.9,-12.5,2.3,-2),(19,1,23,5)]
    seme(c,['fougere','herbeH','herbeT','buisson','fougere','herbeH','rocherP'],420,(-29.6,-31.6,29.6,31.6),4,no2,(.7,1.35));lointain(c,['pinL','pinM','pinM','pinL'],230,30,62,9,(1,1.5));lointain(c,['fougere','herbeH','buisson'],160,30,40,19)
    # enclos de bois
    r=random.Random(3)
    for z in(-31.7,31.7): [c.boite(x,0,z-.05,x+.27,1.7+r.uniform(-.12,.2),z+.05,'planchesB',False) for x in[-30+i*.6 for i in range(100)]];[c.boite(-30,y,z+.05,30,y+.12,z+.1,'planchesB',False) for y in(.5,1.25)]
    for x in(-29.8,29.8): [c.boite(x-.05,0,z,x+.05,1.7+r.uniform(-.12,.2),z+.27,'planchesB',False) for z in[-31.6+i*.6 for i in range(105)]]
    bases(c,[(x,0,-30) for x in(-3,0,3,-6,5,-9,-4.5,1.5)],[(x,0,30) for x in(-3,0,3,-6,5,-9,-4.5,1.5)]);deps(c,[(-10,-6.2,0),(26.6,2.6,0),(0,-31,0),(0,31,0),(22,-19.6,0),(-20,21,0),(4.6,-20,4.2)],[(-21,-6,3.2),(18,21,0),(-21,-21.4,0),(-5,20.6,4.2),(24,8.6,0)]);return c
# =============================================================================== 11. COMPLEXE SPORTIF
def complexe():
    c=Carte('complexe','Complexe Olympe','Gymnase, piscine et terrains de sport','desert',(.42,.76,-.5),(5.4,4.9,4.2),(.5,.74,1.12),(1.35,1.4,1.42),(.42,.46,.36),[-31,-32,31,32,14],1.0,['#cfdde6',80,360],0,'vent')
    c.cadre='acier';c.porteM='bleuA';c.linteau=None;E=60
    for a in((-E,-E,E,-9.6),(-E,9.6,E,E),(-E,-9.6,6,9.6),(26,-9.6,E,9.6)): c.boite(a[0],-2,a[1],a[2],0,a[3],{'Y':'gazon','*':'bassin'},faces='YxXzZ')
    H=6.4;Z0,Z1=-12.4,12.4;F=lambda *v:' '.join('F%g'%x for x in v)
    # gymnase (objectif A)
    c.mur('N',-29,-3,Z0,0,H,'betonB','blanc','D5 D20.8');c.mur('S',-29,-3,Z1,0,H,'betonB','blanc','D5 D20.8');c.mur('W',Z0+.25,Z1-.25,-29,0,H,'betonB','blanc','D12.15');c.tapis(-28.8,Z0+.2,-3,Z1-.2,'parquetS',.03);c.dalle(-29,Z0,-3,Z1,H+.25,'tole','blanc',.25)
    for z,q in((Z0,'N'),(Z1,'S')): s=-1 if q=='N' else 1;[c.pb(True,-27+i*4.2,4.4,z-s*.25-.01*0,-24+i*4.2,5.8,z-s*.28,'lampeF',False) for i in range(6)]
    [c.boite(x-.14,H-.7,Z0+.25,x+.14,H,Z1-.25,'bleuA',False) for x in(-25,-20.5,-16,-11.5,-7)];y=.036
    for a in((-25.6,-7.5,-6.4,-7.42),(-25.6,7.42,-6.4,7.5),(-25.6,-7.5,-25.52,7.5),(-6.48,-7.5,-6.4,7.5),(-16.04,-7.5,-15.96,7.5),(-25.6,-2.45,-20,-2.37),(-25.6,2.37,-20,2.45),(-20.08,-2.45,-20,2.45),(-12,-2.45,-6.4,-2.37),(-12,2.37,-6.4,2.45),(-12,-2.45,-11.92,2.45)): c.tapis(*a,'blancM',y)
    [c.tapis(*a,'resineB',.033) for a in((-25.5,-2.4,-20.1,2.4),(-11.9,-2.4,-6.5,2.4))];c.pose('panierB',-25.4,0,0,90);c.pose('panierB',-6.6,0,0,-90);c.pose('butS',-26.2,0,0,90) if 0 else None;[c.pose('gradins',x,z,0,r) for x,z,r in((-19.4,-9.2,0),(-12.6,-9.2,0),(-19.4,9.2,180),(-12.6,9.2,180))];c.site('A',-16,0);c.pose('caisseG',-18.6,2.6,0,8);c.pose('caisseG',-13.4,-3,0,0);[c.boite(*b,'velours') for b in((-23,0,-6.4,-21,.4,-3.8),(-10.6,0,3.8,-8.6,.4,6.4),(-23,.4,-6.2,-21.4,.75,-4))];[c.mob('ballonB',x,z) for x,z in((-21,1.4),(-10,-1),(-16.8,-5))];c.mob('caisseP',-27.6,-9.6);c.mob('caisseP',-4.2,9.6)
    c.panneau('CORBEAUX  42 : 38  SENTINELLES',-16,5.1,Z0+.3,0,7,1,'#ff5a3c','#0c0e12',1.6);[c.neon(x,H-.05,z,90,26) for x in(-24,-16,-8) for z in(-6,0,6)]
    # couloir central et accueil
    c.cloison('z',Z0+.25,Z1-.25,-3,0,H,'orange','O4 O12.1 O20.2',.25,'blanc');c.cloison('z',Z0+.25,Z1-.25,4,0,H,'blanc','F3.4 D7.4 F12.1 D16.8 F20.8',.25,'carrelage')
    c.mur('N',-3,4,Z0,0,H,'betonB','blanc','O3.5');c.mur('S',-3,4,Z1,0,H,'betonB','blanc','O3.5');c.tapis(-2.9,Z0,3.9,Z1,'dalleG',.03);t=trou(3.1,1.9,'N',1.3);c.dalle(-2.9,Z0+.25,3.9,Z1-.25,3.2,'moquette','plafond',.25,[(2.4,-3.0,3.8,1.95)]);esc(c,3.1,1.9,'N',0,3.2,1.3,'dalleG','blanc','acier');c.dalle(-3.1,Z0,4.1,Z1,H+.25,'gravier','plafond',.25);c.pose('comptoir',-1.4,-7,0,90);c.pose('distributeur',-2.4,11.4,0,90);c.pose('distributeur',-2.4,10.2,0,90);c.pose('attente',.4,10,0,180) if 0 else None;c.mob('plante',3.4,-11.4);c.mob('plante',-2.4,-11.4)
    y=3.2;[c.pose('tapisC',-1.8,z,y,-90) for z in(-10,-8.4,-6.8)];c.pose('haltere',1.6,-10,y,90);c.pose('haltere',-1.4,8.6,y,90);c.pose('haltere',-1.4,5.8,y,90);c.pose('casiers',2,12,y,180);c.mob('tabouret',2,6,y);[c.led(x,yy,z,10) for yy in(2.95,6.35) for x in(.4,) for z in(-9,-3.4,3,9)]
    # grandes baies de la salle de sport à l'étage
    # piscine (objectif B)
    c.mur('N',4,29,Z0,0,H,'betonB','carrelage','D4 F9 F13 F17 D20');c.mur('S',4,29,Z1,0,H,'betonB','carrelage','D4 F9 F13 F17 D21.6');c.mur('E',Z0+.25,Z1-.25,29,0,H,'betonB','carrelage','F2.4 F6.2 D12.15 F18 F21.8');c.dalle(4,Z0,29,Z1,H+.25,'tole','blanc',.25)
    for a in((4.1,Z0+.2,28.8,-8),(4.1,8,28.8,Z1-.2),(4.1,-8,8,8),(24.6,-8,28.8,8)): c.boite(a[0],-.95,a[1],a[2],.03,a[3],{'Y':'plage','*':'bassin'},faces='YxXzZ')
    c.boite(6,-1.5,-9.6,26,-.9,9.6,'bassin',faces='Y');c.boite(8,-1,-8,24.6,-.28,8,'piscine',False,faces='Y');[c.tapis(9,z-.12,23.6,z+.12,'bleuA',-.89) for z in(-5,-2,1,4)]
    for x,z,d in((8.0,-6,'W'),(8.0,6,'W'),(24.6,-6,'E'),(24.6,6,'E')): c.escalier(x+(1.35 if d=='W' else -1.35),z,d,3,-.9,.03,1.35,'bassin','bassin')
    c.escalier(16.3,-6.65,'N',4,-.9,.03,1.35,'bassin','bassin');c.escalier(16.3,6.65,'S',4,-.9,.03,1.35,'bassin','bassin')
    # tour du toboggan
    c.dalle(25.4,-11.8,28.4,-9.4,4.1,'larmee','bleuA',.14);[c.boite(x-.1,0,z-.1,x+.1,3.96,z+.1,'blancM') for x in(25.5,28.3) for z in(-11.7,-9.5)];c.echelle(25.38,-10.9,'E',0,4.1);[c.rampe(*q,4.1,'blancM') for q in((25.4,-11.8,28.4,-11.8),(28.4,-11.8,28.4,-9.4),(26.4,-9.4,28.4,-9.4))];c.pose('toboggan',23.2,-7.6,-.1,0,True,.98);c.pose('plongeoir',26.2,8.6,.03,-90) if 0 else c.pose('plongeoir',7,0,.03,90);c.site('B',26.8,0)
    [c.pose('transat',x,z,.03,r) for x,z,r in((10,10.4,180),(12,10.4,180),(14,10.4,180),(18,10.4,180),(12,-10.4,0),(14,-10.4,0))];c.pose('caisseG',27.6,3.4,.03,0);c.pose('caisseG',25.8,-3.6,.03,10);c.pose('gradins',19.6,11.0,.03,180) if 0 else None;c.pose('jardiniere',27.6,11,.03,0,True,.9);c.pose('jardiniere',5.4,-11,.03,0,True,.9);c.mob('ballonF',15,-9);[c.neon(x,H-.05,z,90,26) for x in(8,14.4,20.6,26.6) for z in(-6.6,6.6)];[c.boite(x-.14,H-.7,Z0+.25,x+.14,H,Z1-.25,'blancM',False) for x in(8.4,13,17.6,22.2)];[c.boite(x-.25,0,z-.25,x+.25,H,z+.25,'blancM') for x in(8.4-1.6,26) for z in(-8.8,8.8) if x<20]
    c.panneau('PISCINE',4.3,3.4,0,90,4.4,.8,'#ffffff','#1f7fb0');c.panneau('GYMNASE',-2.72,3.0-.35,0,90,3.4,.5,'#ffffff','#d9793a');[c.panneau('COMPLEXE OLYMPE',.5,5.0,s*12.46,0 if s>0 else 180,6.6,.9,'#ffffff','#1f4f9c') for s in(-1,1)]
    # vestiaires au nord et au sud
    for s in(-1,1):
        V=lambda v:v if s<0 else -v;z0,z1=sorted((V(-20),V(-14.4)));fr,ba=('N','S') if s<0 else ('S','N');c.bat(-6,z0,8,z1,[dict({fr:'d3 s7 d11',ba:'d3 s7 d11'},W='s2.6',E='s2.6',sol='carrelage',mur='carrelage')],'orange' if s<0 else 'bleuN','gravier',.8,corniche='acier',acces=[('E',4.2,.9)]);c.echelle(8.02,z0+4.45,'W',0,3.2);c.cloison('z',z0+.25,z1-.25,1,0,2.95,'carrelage','o2.55');[c.pose('casiers',x,V(-19.5),0,0 if s<0 else 180) for x in(-.4,3.2)];[c.pose('bancV',x,V(-17.2),0,0) for x in(-3.6,4.4)];[c.led(x,2.95,V(-17.2),9) for x in(-3,4.6)];[c.boite(x,0,min(V(-14.8),V(-16)),x+.08,2,max(V(-14.8),V(-16)),'blancM') for x in(-5,5.4,6.6)];c.panneau('VESTIAIRES',1,2.75,V(-20.06),180 if s<0 else 0,3.4,.42,'#ffffff','#22344f');c.pose('sacs',1,V(-19.4),3.2,0 if s<0 else 180);c.mob('ballonF',-2,V(-16))
    # terrains extérieurs : tennis au nord-est, basket nord-ouest, foot au sud, piste
    for x0,x1,z0,z1,m,m2 in((11,28,-27.5,-16,'resineV','resineB'),(-28,-9,-27.5,-16,'resineR','resineB'),(11,28,16,27.5,'gazon','gazon'),(-28,-9,16,27.5,'resineV','resineR')):
        c.tapis(x0,z0,x1,z1,m,.02);mx,mz=(x0+x1)/2,(z0+z1)/2
        for a in((x0+1.4,z0+1.4,x1-1.4,z0+1.48),(x0+1.4,z1-1.48,x1-1.4,z1-1.4),(x0+1.4,z0+1.4,x0+1.48,z1-1.4),(x1-1.48,z0+1.4,x1-1.4,z1-1.4),(mx-.04,z0+1.4,mx+.04,z1-1.4)): c.tapis(*a,'blancM',.026)
    c.pose('filetT',19.5,-21.75,0,90);c.pose('filetT',-18.5,21.75,0,90);c.pose('panierB',-26.6,-21.75,0,90);c.pose('panierB',-10.4,-21.75,0,-90);c.pose('butS',12.2,21.75,0,-90);c.pose('butS',26.8,21.75,0,90);[c.mob('ballonF',x,z) for x,z in((18,22),(22,20))];c.mob('ballonB',-18,-20)
    for x0,x1 in((10.4,28.6),(-28.6,-8.4)):
        for s in(-1,1): [c.rampe(x,s*28,x+3,s*28,0,'vertF',2.4) for x in[x0+i*3 for i in range(6)] if i_ok(x,x0)]
    [c.pose(n,x,z,0,r) for n,x,z,r in(('gradins',19,-14.6,0) if 0 else ('banc',19.5,-15,180),('banc',-18.5,-15,180),('banc',19.5,15,0),('banc',-18.5,15,0),('caisseG',9.4,-23,8),('caisseG',-7.2,-24.6,0),('caisseG',9.4,23.6,0),('caisseG',-7.4,24.4,14),('fourgon',3,-23.4,90),('voitureR',-2.6,24.4,90),('barriere',4.6,27.4,0),('barriere',-4,-27,8))];[c.pose('arbre',x,z,0,r) for x,z,r in((-30,-14,0),(30,-14,90),(-30,14,40),(30,14.4,200),(9.6,-30,20),(-9.6,30,60))];lointain(c,['arbreL','arbreL','pinL'],60,38,56,6,(1,1.6))
    seme(c,['herbeT'],110,(-30.6,-31.6,30.6,31.6),7,((-29.6,-13,29.6,13),(-7,-21,9,21),(10,-28.4,29,-15),(-29,-28.4,-8,-15),(10,15,29,28.4),(-29,15,-8,28.4)),(.5,.8));[c.reverbere(x,z,0,(1,.9,.7),'lampadaire',r) for x,z,r in((-8,-29,0),(8,-29,0),(-8,29,180),(8,29,180))]
    bases(c,[(x,0,-30.6) for x in(-3,0,3,-6,6,-1.5,1.5,4.5)],[(x,0,30.6) for x in(-3,0,3,-6,6,-1.5,1.5,4.5)]);deps(c,[(-28,-11,0),(28,11.4,0),(0,-31.4,0),(0,31.4,0),(-5,-15.2,0),(-5,15.2,0),(3.2,11,3.2),(27.4,-10.6,4.1)],[(-28,11,0),(7,-15,0),(7,15,0),(5.2,11.2,0),(-2.4,-11.6,3.2)]);return c
i_ok=lambda x,x0:round((x-x0)/3)!=2
# =============================================================================== 12. CHÂTEAU
def chateau():
    c=Carte('chateau','Château-Fort','Remparts, donjon, douves et pont-levis','matin',(-.6,.52,.5),(5.6,4.0,2.5),(.46,.62,.92),(1.36,1.16,.95),(.4,.38,.28),[-31,-32,31,32,17],1.08,['#d2ccc0',70,330],0,'vent')
    c.cadre='boisF';c.porteM='planches';c.linteau='gres';P='pierreM';E=66;Y=-.9;W=23;Q=19;M0,M1=21.4,25.6
    # cour, douves, berges
    for a in((-E,-E,E,-M1),(-E,M1,E,E),(-E,-M1,-M1-2,M1),(M1+2,-M1,E,M1),(-W-.6,-M0,W+.6,M0)): c.boite(a[0],-2,a[1],a[2],0,a[3],{'Y':'gazon' if a[2]-a[0]!=2*W+1.2 else 'boue','*':P},faces='YxXzZ')
    c.boite(-29,-2.2,-27,29,Y,27,'boue',faces='Y');c.boite(-28,-1.4,-26,28,-.6,26,'eau2',False,faces='Y')
    for s in(-1,1):
        for x in(-14,14): c.escalier(x,s*(M1-1.35),'N' if s<0 else 'S',3,Y,0,1.35,P,P);c.escalier(x+4,s*(M0+1.35),'S' if s<0 else 'N',3,Y,0,1.35,P,P)
        a,b=sorted((s*(M0-.4),s*(M1+.4)));c.dalle(-2.2,a,2.2,b,.06,'planches','planches',.24);[c.boite(x-.04,.9,min(s*21,s*25.4),x+.04,.98,max(s*21,s*25.4),'noir',False) for x in()];[c.rampe(x,s*M0,x,s*M1,.06,'planchesB') for x in(-2.15,2.15)]
        for x in(-2.1,2.1):
            for i in range(14): t=i/13;c.boite(x-.03,.3+t*4.2,s*(M1-.2-t*(M1-Q-1.9))-.09,x+.03,.4+t*4.2,s*(M1-.2-t*(M1-Q-1.9))+.09,'noir',False)
    # courtines avec chemin de ronde
    H=4.4;ep=2.4
    def merlons(x0,z0,x1,z1,y):
        X=abs(x1-x0)>abs(z1-z0);L=abs(x1-x0) if X else abs(z1-z0);n=max(1,round(L/1.5));d=L/n
        c.boite(x0,y,z0,x1,y+.55,z1,P)
        for i in range(n):
            a=(min(x0,x1) if X else min(z0,z1))+i*d;(c.boite(a+.18,y+.55,z0,a+d-.32,y+1.35,z1,P) if X else c.boite(x0,y+.55,a+.18,x1,y+1.35,a+d-.32,P))
    for s in(-1,1):
        zo=s*Q;zi=s*(Q-ep)
        for x0,x1 in((-W,-3.4),(3.4,W)): a,b=sorted((zo,zi));c.boite(x0,0,a,x1,H,b,{'Y':'dalleS','*':P});p,q=sorted((zo,zo-s*.45));merlons(x0,p,x1,q,H)
        a,b=sorted((zo+s*.6,zi-s*.6))
        # châtelet d'entrée
        for x0,x1 in((-5,-1.7),(1.7,5)): c.boite(x0,0,a,x1,H+.0,b,{'Y':'dalleS','*':P})
        c.boite(-1.7,3.2,a,1.7,H,b,{'Y':'dalleS','*':P});c.boite(-5,H,a,5,H+.02,b,'dalleS')
        p,q=sorted((zo+s*.6,zo+s*.15));merlons(-5,p,5,q,H);[c.boite(x,2.3,zo+s*.3-.04,x+.09,3.25,zo+s*.3+.04,'noir',False) for x in[-1.6+i*.3 for i in range(11)]];[c.applique(x,2.6,zi-s*.62,0 if s<0 else 180,1) if 0 else None for x in()]
        for x in(-2.6,2.6): c.pose('torche',x,zi-s*.62,2.0,0 if s<0 else 180,False);c.feu(x,2.36,zi-s*.92,.3,7);c.pose('banniereR' if s<0 else 'banniereB',x*1.45,zi-s*.63,4.1,0 if s<0 else 180)
        for x in(-W,W): pass
    for s in(-1,1):
        xo=s*W;xi=s*(W-ep);a,b=sorted((xo,xi));c.boite(a,0,-Q+ep,b,H,Q-ep,{'Y':'dalleS','*':P});p,q=sorted((xo,xo-s*.45));merlons(p,-Q+ep,q,Q-ep,H);[c.boite(*( (xi-s*.02 if s>0 else xi,H,z0,xi+.02 if s>0 else xi+.02,H+.02,z1)),P,False) for z0,z1 in()]
    # escaliers de la cour vers les remparts
    c.escalier(-W+ep+.8,9,'N',1.5,0,H,None,P,P);c.escalier(W-ep-.8,-9,'S',1.5,0,H,None,P,P);c.escalier(-10.9,-Q+ep+.8,'W',1.5,0,H,None,P,P);c.escalier(10.9,Q-ep-.8,'E',1.5,0,H,None,P,P)
    for a in((-19,-16.6,-17.38,-15.05),(17.38,15.05,19,16.6),(-20.6,1.2,-19.05,2.52),(19.05,-2.52,20.6,-1.2)): c.dalle(*a,H,'dalleS',P)
    # tours d'angle
    for sx in(-1,1):
        for sz in(-1,1):
            x0,x1=sorted((sx*(W+1.2),sx*(W-4)));z0,z1=sorted((sz*(Q+1.2),sz*(Q-4)));ix,iz=('E' if sx<0 else 'W'),('S' if sz<0 else 'N');o={'N':'s2.6','S':'s2.6','E':'s2.35','W':'s2.35'};e0=dict(o,h=H,sol='dalleS',mur=P,plaf='planches');e1=dict(o,h=3.0,sol='planches',mur=P,plaf='planches');e1[iz]='o%g'%(2.7 if sx<0 else 2.5);e1[ix]='o%g'%(2.4 if sz<0 else 2.2)
            c.bat(x0,z0,x1,z1,[e0,e1],P,'dalleS',0,{},ep=.3)
            for q in((x0,z0,x1,z0+.35),(x0,z1-.35,x1,z1),(x0,z0+.35,x0+.35,z1-.35),(x1-.35,z0+.35,x1,z1-.35)): merlons(*q,H+3)
            cx,cz=(x0+x1)/2,(z0+z1)/2;c.L.append((cx,H+2.4,cz,22,14,6,.1,0,-1,0,-1));c.pose('bougies',cx+sx*1.6,cz+sz*1.4,H,0,False);c.L.append((cx,2.8,cz,14,9,4,.1,0,-1,0,-1));c.mob('tonneau',cx+sx*1.3,cz-sz*.2) if sx*sz>0 else c.pose('ratelier',cx+sx*1.9,cz,0,-90*sx)
            c.pose('banniereB' if sz>0 else 'banniereR',x1+.02 if sx<0 else x0-.02,cz-sz*.2,H+2.7,90 if sx<0 else -90)
    # donjon (objectif A)
    X0,Z0,X1,Z1=-7.5,-6.5,7.5,6.5;h=4.0;T={0:[trou(6.4,5.2,'N',1.4,h)],1:[trou(-6.4,-5.2,'S',1.4,h)]};L='s2.8 s7.5 s12.2'
    c.bat(X0,Z0,X1,Z1,[dict(h=h,N='D7.5',S='D7.5',W='d6.1',E='',sol='dalleS',mur=P,plaf='planches'),dict(h=h,N='v3 v7.5 v12',S='v3 v7.5 v12',W='v3 v9',E='v3 v9',sol='planches',mur=P,plaf='planches')],P,'dalleS',0,T,ep=.45);esc(c,6.4,5.2,'N',0,h,1.4,P,P,'boisF');esc(c,-6.4,-5.2,'S',h,2*h,1.4,'planches','planches','boisF')
    for q in((X0-.2,Z0-.2,X1+.2,Z0+.3),(X0-.2,Z1-.3,X1+.2,Z1+.2),(X0-.2,Z0+.3,X0+.3,Z1-.3),(X1-.3,Z0+.3,X1+.2,Z1-.3)): merlons(*q,2*h)
    for x in(X0,X1):
        for z in(Z0,Z1): c.boite(x-.7,0,z-.7,x+.7,2*h+1.9,z+.7,P)
    c.site('A',0,0);c.pose('trone',-6.1,3.6,0,90);c.tapis(-6.8,2.4,-3,4.8,'velours',.04);c.tapis(-1.2,-6,1.2,6,'velours',.036);c.mob('table',2.6,-2.6,0,0);c.mob('table',2.6,2.4,0,0);[c.mob('chaise',x,z,0,r) for x,z,r in((2.2,-3.6,0),(3,-3.6,0),(2.2,-1.6,180),(2.2,1.4,0),(3,3.4,180))];[c.pose('armure',x,z,0,r) for x,z,r in((-6.4,-4.8,90),(-2.6,5.4,180),(2.6,-5.6,0))];c.pose('lustre',0,0,3.72,0,False,1.4);c.L.append((0,2.2,0,48,34,17,.4,0,-1,0,-1));c.pose('canon',-3.6,-3.4,0,30) if 0 else c.pose('caisseG',-3.4,-3,0,12)
    [(c.pose('torche',x,z,1.9,r,False),c.feu(x+dx*.3,2.26,z+dz*.3,.3,8)) for x,z,r,dx,dz in((-7.03,0,90,1,0),(7.03,-3.4,-90,-1,0),(-3,-6.03,0,0,1),(3,6.03,180,0,-1))];c.pose('banniereR',-4.4,6.02,3.6,180);c.pose('banniereB',4.4,-6.02,3.6,0)
    y=h;c.cloison('x',-1.6,5.3,.6,y,h-.25,P,'d2.6');c.pose('lit',4.8,-4.6,y,0,True,1.15);c.pose('coffre',1,-5.4,y);c.pose('biblio',6.7,-3.8,y,-90);c.mob('table',-3.4,3.6,y);c.mob('chaise',-3.4,4.6,y,180);c.pose('ratelier',0,5.7,y,180);c.mob('tonneau',6.2,4.6,y);c.pose('fauteuil',1.4,-2,y,60);[c.suspension(x,y+h-.25,z,8,(1,.66,.34)) for x,z in((3.4,-2.6),(-3.6,2),(3.6,3.6))];c.pose('canon',3.4,-4,2*h,180);c.pose('canon',3,4,2*h,0);c.pose('boulets',1.6,-4.4,2*h);c.pose('caisseG',4.6,0,2*h,8)
    # écurie, forge (objectif B)
    c.site('B',-15,-4) if 0 else c.site('B',14.6,3)
    c.mur('S',-20.4,-11,-4.6-3.6+0,0,3,'bardeau','bardeau','O2.4 O7') if 0 else None
    for x0,x1,z0,z1,s in((-20.5,-12.5,-13.4,-7.6,1),(12.5,20.5,7.8,13.6,-1)):
        c.bat(x0,z0,x1,z1,[dict({'S' if s>0 else 'N':'O2.2 O5.8'},h=2.9,**({'E':'o2.6'} if s>0 else {'W':'o2.6'}),**{('N' if s>0 else 'S'):'w4'},sol='boue',mur='bardeau',plaf='planchesB')],'bardeau',None,0);c.toit2(x0,z0,x1,z1,2.9,2.0,'x','paille','bardeau',.6);plaf(c,x0+.25,z0+.25,x1-.25,z1-.25,2.88,'planchesB');c.suspension((x0+x1)/2,2.86,(z0+z1)/2,7,(1,.62,.3))
    c.pose('bottes',-18.8,-11.6);c.pose('bottes',-14,-12.4,0,90);c.mob('caisseP',-15.4,-9);c.pose('ratelier',18.8,12.8,0,180);c.boite(13.4,0,11.6,15,.9,13,'moellon');c.feu(14.2,.95,12.3,.6,10);c.mob('tonneau',19.4,9);c.mob('table',17,10.4)
    c.pose('puits',-11.6,4.4,0,30);c.pose('charretteF',13.4,-4.6,0,30);c.pose('charretteF',-13.6,10.6,0,200);[c.pose('bottes',x,z,0,r) for x,z,r in((17.6,-1.6,10),(-17,0,90),(9.8,-13,0),(-9.8,13,0))];[c.pose('caisseG',x,z,0,r) for x,z,r in((12.4,4.6,8),(16.8,5.2,0),(-3.2,-13.4,0),(3.4,13.4,9),(-17.4,6.4,0),(18.4,-12.6,0))];[c.pose('etal'+k,x,z,0,r) for k,x,z,r in(('R',-10.6,-3.4,90),('B',10.6,.2+-9,0))];[c.mob(n,x,z) for n,x,z in(('tonneau',11.6,1.4),('tonneau',12.2,.6),('caisseP',15.8,-7.4),('tonneau',-12,-5),('caisseP',-15,2.4),('tonneau',4.6,-14.6),('tonneau',-4.8,14.8))];c.pose('canon',-9,-17.6,H,180);c.pose('canon',9,17.6,H,0);c.pose('canon',-9,17.6,H,0);c.pose('canon',9,-17.6,H,180);c.pose('boulets',-7,-17.2,H);c.pose('boulets',7,17.2,H)
    # abords
    for s in(-1,1): [c.pose(n,x,s*z,0,r) for n,x,z,r in(('charretteF',15,28.2,70),('rocherG',-12,28,30),('rocherG',18,29,100),('bottes',-18,28.4,0),('caisseG',4.4,27,0),('caisseG',-5,26.8,8))];[c.mob('tonneau',x,s*27.4) for x in(6,-3.6)]
    [c.pose('arbre',x,z,0,r) for x,z,r in((-28,-29,0),(28,-28,80),(-28,29,30),(28,30,170),(12,-30.6,60),(-13,30.4,200))];lointain(c,['arbreL','arbreL','pinL'],90,40,62,16,(1.1,1.8));seme(c,['herbeT','herbeH'],150,(-30.6,-31.6,30.6,31.6),11,((-27.8,-26,27.8,26),(-3,-32,3,32)),(.6,1.1))
    bases(c,[(x,0,-30) for x in(-3,0,3,-6,6,9,-9,-1.5)],[(x,0,30) for x in(-3,0,3,-6,6,9,-9,-1.5)]);deps(c,[(-6.4,-3,0),(-20,-8.6,0),(20,8.8,0),(0,-31.2,0),(0,31.2,0),(-5.6,5.4,4),(5.6,-5.4,8),(-21.6,-4,H)],[(6.4,-5.6,0),(-6.6,2,8),(21.6,4,H),(-22,-18,H),(22,18,H)]);return c
# =============================================================================== 13. CENTRE COMMERCIAL
def centre():
    c=Carte('centre','Galerie Soleil','Centre commercial sur deux niveaux, ascenseurs et boutiques','matin',(.36,.86,.36),(5.4,4.8,4.0),(.5,.7,1.05),(1.35,1.32,1.3),(.45,.45,.45),[-31,-32,31,32,13],1.02,['#cdd6dc',80,360],0,'ville')
    c.cadre='noir';c.porteM='acier';c.linteau=None;c.terrain('goudron',70);H=4.0;X0,Z0,X1,Z1=-27,-22,27,22
    F=lambda *v:' '.join('F%g'%x for x in v);t=[(-7,-12,7,12)]
    c.bat(X0,Z0,X1,Z1,[dict(h=H,N=F(3,7,11,15)+' O22 D27 O32 '+F(39,43,47,51),S=F(3,7,11,15)+' O22 D27 O32 '+F(39,43,47,51),W='D8 F14 O22 F30 D36',E='D8 F14 O22 F30 D36',sol='dalleG',mur='blanc'),dict(h=H,N=F(3,7,11,15,19,23,27,31,35,39,43,47,51),S=F(3,7,11,15,19,23,27,31,35,39,43,47,51),W='F8 F14 d21.7 F30 F36',E='F8 F14 d21.7 F30 F36',sol='marbre',mur='blanc')],'betonB',None,0,{0:t})
    c.dalle(X0,Z0,X1,Z1,2*H+.25,'gravier','plafond',.25,[(-6.2,-11.2,6.2,11.2)]);[c.boite(*b,'betonB') for b in((X0,2*H+.25,Z0,X1,2*H+1.1,Z0+.25),(X0,2*H+.25,Z1-.25,X1,2*H+1.1,Z1),(X0,2*H+.25,Z0+.25,X0+.25,2*H+1.1,Z1-.25),(X1-.25,2*H+.25,Z0+.25,X1,2*H+1.1,Z1-.25))]
    y=2*H+.3;[c.boite(x-.07,y-.1,-11.2,x+.07,y+.14,11.2,'blancM') for x in(-6.2,-3.1,0,3.1,6.2)];[c.boite(-6.2,y-.1,z-.07,6.2,y+.14,z+.07,'blancM') for z in(-11.2,-7.47,-3.73,0,3.73,7.47,11.2)];[c.J['vitres'].append([-4.65+i*3.1,y+.05,-9.33+j*3.73,2.95,3.6,2]) for i in range(4) for j in range(6)]
    # balustrades, escalators
    for a in((-7.04,-12,-7.04,12),(7.04,-12,7.04,12),(-7,-12.04,-3.0,-12.04),(-.6,-12.04,7,-12.04),(-7,12.04,.6,12.04),(3.0,12.04,7,12.04)): c.rampe(*a,H,'acier')
    n=22;st=.3
    for x,z,d,s in((-1.8,-12+n*st,'N',-1),(1.8,12-n*st,'S',1)):
        c.escalier(x,z,d,2.3,0,H,n*st,'caoutchouc','acier')
        for g in(-1.15,-.1,.95):
            for i in range(n): zz=z+s*i*st;yy=(i+1)*H/n;c.boite(x+g,yy,min(zz,zz+s*st),x+g+.2,yy+.9,max(zz,zz+s*st),'noir' if g!=-.1 else 'acier',False)
    # ascenseur vitré (escalier de service derrière)
    for x,z,d in((-24.8,19.6-1.0,'N'),(24.8,-18.6,'S')): pass
    tt=[trou(-25.6,-1.4,'N',1.4,H),trou(25.6,1.4,'S',1.4,H)]
    c.F=c.F;[c.boite(x-.35,0,z-.35,x+.35,2*H,z+.35,'marbre') for x in(-8.4,8.4) for z in(-12.6,-4.2,4.2,12.6)]
    c.site('A',0,0);c.pose('fontaine',0,0,0,22,True,.8);[c.pose('jardiniere',x,z) for x,z in((-4.8,-5),(4.8,5),(-4.8,5.4),(4.8,-5.4))];[c.pose('banc',x,z,0,r) for x,z,r in((-3.4,0,90),(3.4,0,-90))];c.pose('caisseG',4.6,-1.6,0,10) if 0 else None;c.pose('kiosque',-4.6,9.6,0,0);c.pose('kiosque',4.6,-9.6,0,180)
    # boutiques : façades vitrées de part et d'autre
    L=2;hh=H-.25
    B=[('MODE',-22,-12,'#ffffff','#b3322a'),('SUPERMARCHÉ',-12,-2,'#ffffff','#25803f'),('JEUX',2,12,'#ffe14a','#3a1a6a'),('SPORT 623',12,22,'#ffffff','#1f4f9c')]
    for s in(-1,1):
        xf=s*13
        for lv in(0,1):
            y=lv*H;zs=((-21.75,-11),(-11,-1.8),(1.8,11),(11,21.75))
            nm=[[('MODE','#ffffff','#b3322a'),('SUPERMARCHÉ','#ffffff','#25803f'),('SUPERMARCHÉ','#ffffff','#25803f'),('LIBRAIRIE','#24170c','#e8c26a')],[('SPORT 623','#ffffff','#1f4f9c'),('CAFÉ SOLEIL','#3a1d08','#ffb733'),('BIJOUX','#e8d28a','#17181c'),('ANIMAUX','#ffffff','#2f7f6c')],[('SALLE DE JEUX','#ffe14a','#3a1a6a'),('PIZZERIA','#ffffff','#a3261e'),('BURGER 623','#ffd23c','#7a1d12'),('MUSIQUE','#ffffff','#22344f')],[('CINÉMA','#ffd23c','#0c0e12'),('MODE','#ffffff','#b3322a'),('FITNESS','#ffffff','#d9793a'),('ÉLECTRO','#4fb7ff','#101828')]][lv*2+(0 if s<0 else 1)]
            for k,(z0,z1) in enumerate(zs):
                w=z1-z0;o='F2.4 O%g F%g'%(w/2,w-2.4) if w>10 else 'F2.0 O%g F%g'%(w/2+.0,w-2.0) if w>9.3 else 'f1.4 O%g f%g'%(w/2,w-1.4)
                c.cloison('z',z0,z1,xf,y,hh,'blanc',o,.2);t_,fg,bg=nm[k];c.panneau(t_,xf-s*.13,y+3.2,(z0+z1)/2,-90*s,min(5.4,.5*len(t_)+1),.62,fg,bg,1.3);c.L.append((xf-s*.6,y+3.0,(z0+z1)/2,9,9,8,.4,0,-1,0,-.5))
                if k in(0,2): c.cloison('x',*(sorted((xf+s*.1,s*26.75))),z1,y,hh,'blanc','' if k==0 and lv==0 and s<0 else 'o6',.2)
            [c.cloison('x',*(sorted((xf+s*.1,s*(26.75)))),z,y,hh,'blanc','',.2) for z in(-1.8,1.8)]
    # couloirs est-ouest vers l'extérieur ; escaliers dans les couloirs
    for s in(-1,1): pass
    # contenu
    def shop(k,xa,za,y,s):
        x=lambda v:s*v
        if k=='mode': [c.pose('portant',x(xa+i*2.6),za-2.6+j*2.6,y,90) for i in range(4) for j in(0,2)];[c.pose('mannequin' if i%2 else 'mannequinB',x(14.2),za+(-3.8+i*2.4 if i<2 else 1.6+(i-2)*2.2),y,-90*s) for i in range(4)];c.pose('comptoir',x(24.6),za,y,-90*s)
        if k=='super': [c.pose('rayon',x(xa+i*2.7),za+j,y,90) for i in range(4) for j in(-1.7,1.7)];c.pose('caisseEnr',x(14.7),za-3,y,0);c.mob('caisseP',x(25.8),za+3.4,y)
        if k=='jeux': [c.pose('arcade',x(16+i*1.2),za-4.4,y,0) for i in range(7)];[c.pose('arcade',x(16+i*1.2),za+4.4,y,180) for i in range(7) if i!=4];c.pose('comptoir',x(25.4),za,y,-90*s);c.mob('table',x(19),za,y);c.L.append((x(20),y+3,za,20,6,26,.4,0,-1,0,-1))
        if k=='sport': [c.pose('portant',x(17+i*2.8),za-3,y,0) for i in range(3)];c.pose('tapisC',x(16),za+2.8,y,0);c.pose('haltere',x(23.4),za+2.6,y,0);[c.mob('ballonF' if i%2 else 'ballonB',x(22+i*.5),za+1.6,y) for i in range(4)];[c.pose('casiers',x(26.3),za+j,y,-90*s) for j in(-3.4,-1.5)]
        if k=='cafe': c.pose('comptoir',x(24.4),za,y,-90*s);c.pose('etagere',x(26.3),za,y,-90*s);[(c.mob('tableRonde',x(xx),za+zz,y),c.mob('chaise',x(xx),za+zz+.8,y,180),c.mob('chaise',x(xx),za+zz-.8,y,0)) for xx in(16,19.4) for zz in(-2.4,2.4)]
        if k=='livre': [c.pose('biblio',x(17+i*2.2),za+(4.8 if za>0 else -4.9),y,180 if za>0 else 0) for i in range(4)];[c.pose('biblio',x(18+i*3),za-.4,y,90) for i in range(3)];c.pose('comptoir',x(16.2),za+(-4 if za>0 else 3.6),y,0);c.pose('fauteuil',x(24.6),za-3.6,y,30)
        if k=='expo': [c.pose('comptoir',x(17+i*3.6),za,y,90) for i in range(3)];[c.pose('mannequinB',x(16),za+j,y,-90*s) for j in(-3,3)];c.pose('coffre',x(26),za+3,y,-90*s)
        [c.led(x(xx),y+hh,za+zz,11) for xx in(17,23) for zz in(-2.6,2.6)]
    shop('mode',17,-16.4,0,-1);shop('super',17.4,-6.4,0,-1);shop('super',17.4,6.4,0,-1);shop('livre',17,16.4,0,-1);shop('sport',17,-16.4,0,1);shop('cafe',17,-6.4,0,1);shop('expo',17,6.4,0,1);shop('mode',17,16.4,0,1)
    shop('jeux',17,-16.4,H,-1);shop('cafe',17,-6.4,H,-1);shop('cafe',17,6.4,H,-1);shop('expo',17,16.4,H,-1);shop('livre',17,-16.4,H,1);shop('mode',17,-6.4,H,1);shop('sport',17,6.4,H,1);shop('super',17.4,16.4,H,1);c.site('B',19.8,-16.4,0) if 0 else c.site('B',-19.8,2.0+4.4,0)
    [c.led(x,H-.25,z,12) for x in(-10.4,10.4) for z in(-18,-9,0,9,18)];[c.led(x,H-.25,z,12) for x in(-3,3) for z in(-17,17)];[c.led(x,2*H-.0,z,12) for x in(-10.4,10.4) for z in(-18,-9,0,9,18)];[c.led(x,2*H,z,12) for x in(-3,3) for z in(-17,17)];[c.led(x,yy,0,8) for x in(-20,20) for yy in(H-.25,2*H)]
    [(c.mob('tableRonde',x,z,H),c.mob('chaise',x-.8,z,H,90),c.mob('chaise',x+.8,z,H,-90)) for x,z in((-3.6,-15.4),(3.8,-16.6),(-4,16.4),(4,15.2))];[c.pose('parasol',x,z,H) for x,z in((-3.6,-15.4),(4,15.2))];[c.mob('plante',x,z,yy) for x,z,yy in((-12,-21,0),(12,21,0),(12,-21,H),(-12,21,H))];c.pose('distributeur',9.6,20.8,0,180);c.pose('distributeur',-9.6,-20.8,0,0);[c.pose('caddie',x,z,0,r) for x,z,r in((-11.6,-3.6,10),(-11.4,4.6,80),(-15,25.4,0),(12,-26,40))];c.pose('caisseG',-10.4,-14.6,0,10);c.pose('caisseG',10.4,14.4,0,0);c.pose('caisseG',10.6,-13,H,0);c.pose('caisseG',-10.6,13,H,8)
    # escaliers de secours extérieurs + accès au toit
    for s in(-1,1):
        x=s*27.75;zz=0;c.dalle(min(s*27,s*28.6),-1.2,max(s*27,s*28.6),1.4,H,'larmee','noir',.12);c.rampe(s*28.6,-1.2,s*28.6,1.4,H,'jauneM')
        if s<0: c.escalier(-27.8,1.4+n*.27,'N',1.4,0,H,n*.27,'larmee','noir');c.rampe(-28.6,-1.2,-27,-1.2,H,'jauneM')
        else: c.escalier(27.8,-1.2-n*.27,'S',1.4,0,H,n*.27,'larmee','noir');c.rampe(27,1.4,28.6,1.4,H,'jauneM')
        c.echelle(s*27.02,-s*.9 if 0 else (-.8 if s<0 else 1.0),'E' if s<0 else 'W',H,2*H+.25)
    c.S=[q for q in c.S if not(q[7]==1 and abs(q[1]-(2*H+.25))<.02 and abs(q[4]-(2*H+1.1))<.02 and False)]
    c.pose('groupeClim',-16,-12,2*H+.25);c.pose('groupeClim',16,12,2*H+.25,90);c.pose('groupeClim',-15,9,2*H+.25);c.pose('sacs',0,-15,2*H+.25);c.pose('sacs',0,15,2*H+.25,180)
    # parkings
    for s in(-1,1):
        [c.tapis(-26+i*3,min(s*26.6,s*31.6),-25.88+i*3,max(s*26.6,s*31.6),'blancM',.012) for i in range(18) if not 5<i<12]
        [c.pose(n,x,s*29,0,r) for n,x,r in(('voitureR',-21.5,0),('voiture',-15.5,180),('voitureN',15.5,0),('fourgon',21.5,180))];[c.pose('jardiniere',x,s*24,0) for x in(-12,12)];c.pose('barriere',-5,s*25.4,0,0);c.pose('barriere',5,s*25.4,0,0);c.panneau('GALERIE SOLEIL',0,6.0,s*22.08,0 if s>0 else 180,12,1.4,'#ffd23c','#7a1d12',1);c.dalle(-9,min(s*22,s*24.6),9,max(s*22,s*24.6),4.1,'acier','blancM',.2);[c.boite(x-.12,0,s*24.4-.12,x+.12,3.9,s*24.4+.12,'acier') for x in(-8.6,8.6)];c.pose('caisseG',9.6,s*27.4,0,8);c.pose('caisseG',-9.6,s*27.6,0,0);[c.reverbere(x,s*31,0,(1,.9,.7),'lampadaire',0 if s<0 else 180) for x in(-24,-10,10,24)]
        [c.pose('voiture' if z>0 else 'taxi',s*29.4,z,0,0) for z in(-14,12)] if 0 else None
    r=random.Random(2);[c.boite(x,0,s*42,x+r.uniform(9,14),r.uniform(6,14),s*54,r.choice(['betonB','briqueR','blanc'])) for s in(-1,1) for x in range(-60,60,15)];lointain(c,['arbreL'],40,40,56,3,(1,1.5))
    bases(c,RG(-30.6),RG(30.6));deps(c,[(-25.6,-21,0),(25.6,21,0),(0,-31.4,0),(0,31.4,0),(12,0,H),(-12,0,0),(0,-20.8,H)],[(12,0,0),(-12,-20,H),(25.8,-3,H),(-25.6,10,0),(0,20.6,H)]);return c
# =============================================================================== 14. CHANTIER
def chantier():
    c=Carte('chantier','Chantier Colosse','Immeuble inachevé, grue et tranchées','matin',(.55,.62,-.56),(5.6,4.4,3.1),(.5,.7,1.02),(1.38,1.3,1.16),(.5,.44,.34),[-30,-32,30,32,18],1.02,['#d8d2c4',60,320],0,'vent')
    c.cadre='rouille';c.porteM='caisse';c.linteau=None;E=64;c.J['air']='poussiere'
    # sol avec fosse (à l'est)
    px0,pz0,px1,pz1=14,-9,27,9
    for a in((-E,-E,px0,E),(px1,-E,E,E),(px0,-E,px1,pz0),(px0,pz1,px1,E)): c.boite(a[0],-2,a[1],a[2],0,a[3],{'Y':'terreO','*':'boue'},faces='YxXzZ')
    c.boite(px0,-2,pz0,px1,-.95,pz1,'boue',faces='Y');c.pan(17,pz0,21,pz0+4,-.95,0,'N','terreO',-.95,'boue');c.pan(20,pz1-4,24,pz1,-.95,0,'S','terreO',-.95,'boue');c.pan(px0,-1.6,px0+3.4,1.6,-.95,0,'W','terreO',-.95,'boue')
    # immeuble en construction : dalles, poteaux, murs partiels
    X0,Z0,X1,Z1=-19,-11,5,11;h=3.4;t0=trou(-17.6,4,'N',1.5,h);t1=trou(-15.6,-3.2,'S',1.5,h);t2=trou(-17.6,4,'N',1.5,h);gaine=(-1.5,-2.5,1.5,1)
    for i,(tr,ext) in enumerate((((t0,gaine),(X0,Z0,X1,Z1)),((t1,gaine),(X0,Z0,X1,Z1)),((t2,gaine),(X0,Z0,-3,Z1)))):
        y=(i+1)*h;c.dalle(*ext,y,'betonSol','beton',.28,tr)
    c.tapis(X0,Z0,X1,Z1,'betonSol',.03)
    for i in range(4):
        for x in(-18.6,-12.6,-6.6,-.6 if 0 else -.2,4.6):
            for z in(-10.6,-3.6 if 0 else -4.4,4.4,10.6):
                y=i*h
                if i==3:
                    if x<-4: c.pose('attentes',x,z,y)
                    continue
                if i==2 and x>-4: c.pose('attentes',x,z,y);continue
                c.boite(x-.24,y,z-.24,x+.24,y+h-.28,z+.24,'beton2')
    esc(c,-17.6,4,'N',0,h,1.5,'betonSol','beton','jauneM');esc(c,-15.6,-3.2,'S',h,2*h,1.5,'betonSol','beton','jauneM');esc(c,-17.6,4,'N',2*h,3*h,1.5,'betonSol','beton','jauneM')
    k=h-.28;c.mur('W',-10.4,10.4,X0,0,k,'parpaing','parpaing','O5 b10.4 O16',.2);c.mur('N',-12.4,-6.8,Z0,0,k,'parpaing','parpaing','o2.8',.2);c.mur('S',-6.4,-.4,Z1,0,k,'parpaing','parpaing','b1.6 o4.2',.2);c.mur('E',-4.2,4.2,X1,0,k,'parpaing','parpaing','O4.2',.2);c.cloison('x',-12.4,-.4,2,0,k,'parpaing','o3 b7 o10',.2);c.cloison('z',-10.4,-4.6,-6.6,0,k,'brique','o3',.2)
    y=h;c.mur('W',-10.4,10.4,X0,y,k,'brique','parpaing','b4 b10.4 b16.8',.2);c.mur('N',-6.4,4.4,Z0,y,k,'brique','parpaing','B3 B7.6',.2);c.mur('S',-18.4,-6.8,Z1,y,k,'brique','parpaing','B3.4 B8',.2);c.cloison('x',-12.4,-6.8,-4.4,y,k,'parpaing','o2.8',.2);c.cloison('z',4.6,10.4,-6.6,y,k,'parpaing','o3',.2);c.mur('E',4.6,10.4,X1,y,1.2,'brique','parpaing','',.2);c.mur('N',-18.4,-12.8,Z0,2*h,1.1,'parpaing','parpaing','',.2);c.mur('S',-18.4,-6.8,Z1,2*h,k,'parpaing','parpaing','B3 B8.4',.2);c.cloison('x',-12.4,-6.8,-1,2*h,1.2,'parpaing','',.2)
    for a in((X0,Z0,X1,Z0),(X0,Z1,X1,Z1),(X1,Z0,X1,Z1)): c.rampe(*a,h,'jauneM') if a[0]==a[2] else None
    [c.rampe(*a,2*h,'jauneM') for a in((-12.4,Z0+.05,X1,Z0+.05),(X1-.05,Z0,X1-.05,Z1),(-6.4,Z1-.05,X1,Z1-.05),(X0+.05,Z0+.4,X0+.05,Z1-.4))];[c.rampe(*a,3*h,'jauneM') for a in((X0+.05,Z0,X0+.05,Z1),(X0,Z0+.05,-3,Z0+.05),(X0,Z1-.05,-3,Z1-.05),(-3.05,Z0,-3.05,-1.4),(-3.05,.2,-3.05,Z1))]
    for yy in(h,2*h): [c.rampe(*a,yy,'jauneM') for a in((-1.55,-2.5,-1.55,1),(1.55,-2.5,1.55,1),(-1.5,-2.55,1.5,-2.55),(-1.5,1.05,1.5,1.05))]
    c.boite(-1.5,-.12,-2.5,1.5,.04,1,'betonSol',False,faces='Y');c.pose('sacs',0,-.6,0,0)
    # échafaudage au nord et à l'est
    for i in range(3):
        y=(i+1)*h-.0;c.dalle(-11,-13.2,4.4,-11.55,y,'planches','planches',.08);c.rampe(-11,-13.2,4.4,-13.2,y,'acier')
    for x in(-11,-7.2,-3.3,.6,4.4):
        for z in(-13.15,-11.6): c.boite(x-.03,0,z-.03,x+.03,3*h+1,z+.03,'acier')
    c.echelle(4.45+.0,-12.4,'W',0,h);c.echelle(-11.05,-12.4,'E',0,2*h);c.echelle(4.45,-12.4,'W',2*h,3*h) if 0 else None;[c.dalle(-8.6,-11.6,-7.2,-10.9,y,'planches','planches',.06) for y in(h,2*h,3*h)]
    c.site('A',-9.6,6.4);c.pose('parpaings',-11,8.6,0,10);c.pose('parpaings',-3.4,5.4,0,0);c.pose('betonniere',-4.2,8.8,0,30);c.pose('palette',-14,-7);c.mob('caisseP',-14,-7,.15);c.pose('brouette',-9,-2.6,0,60);c.pose('fers',2.4,6.6,0,0);c.pose('caisseG',2.4,-7.6,0,8);[c.pose(n,x,z,yy,r) for n,x,z,yy,r in(('parpaings',-10,-8,h,0),('parpaings',2.4,7.6,h,20),('caisseG',-10.4,7.4,h,10),('brouette',2.6,-5.6,h,100),('parpaings',-6,8,2*h,90),('caisseG',2,-7.4,2*h,0),('fers',-9.4,4,2*h,90),('palette',2,4,2*h,0),('caisseG',-6,-7,3*h,0),('betonniere',-9,6.4,3*h,0),('parpaings',-13,-7.4,3*h,0))];[c.mob(n,x,z,yy) for n,x,z,yy in(('baril',-16.6,8.6,0),('barilJ',3.6,2.6,0),('caisseP',-4,-6.4,h),('baril',3.6,-9.4,h),('carton',-16.8,-8.6,h),('caisseP',-12,8.6,2*h),('barilR',2,4,2*h),('caisseP',-4.6,2.4,3*h))]
    [c.lampe(x,2.7,z,(1,.86,.6),9,.08,None) for x,z in((-9.6,6.4),(-3.4,-7.6),(-14.8,0),(1.6,5.4))];[c.lampe(x,h+2.7,z,(1,.86,.6),7,.08) for x,z in((-9.6,-7.6),(-12,1.4),(-3,-6),(2.6,3),(-9.6,8),(-3,7.4))];[c.lampe(x,2*h+2.7,z,(1,.86,.6),7,.08) for x,z in((-9.6,-7.6),(-9.6,5.4))]
    # grue à tour, échelle jusqu'à la nacelle
    gx,gz=9.4,-3;c.pose('grueTour',gx,gz,0,140);c.echelle(gx-1.9,gz,'E',0,11.6);c.dalle(gx-1.9,gz-1.9,gx-.95,gz+1.9,11.6,'larmee','jauneM',.1);c.dalle(gx-.95,gz-1.9,gx+1.9,gz-.95,11.6,'larmee','jauneM',.1);c.dalle(gx+.95,gz-.95,gx+1.9,gz+1.9,11.6,'larmee','jauneM',.1);[c.rampe(*a,11.6,'jauneM') for a in((gx-1.9,gz-1.9,gx+1.9,gz-1.9),(gx+1.9,gz-1.9,gx+1.9,gz+1.9),(gx-1.9,gz-1.9,gx-1.9,gz-.5),(gx-1.9,gz+.5,gx-1.9,gz+1.9))]
    # fosse, objectif B
    c.site('B',21,0,-.95);c.pose('pelleteuse',24,-3.4,-.95,200);c.pose('tuyauxC',17.8,4.6,-.95,90) if 0 else c.pose('tuyauxC',24.6,4,-.95,0);c.pose('caisseG',18.8,2.8,-.95,10);c.pose('caisseG',22.6,3.2,-.95,-8);c.pose('fers',19,-3.6,-.95,60);c.mob('baril',25.8,-7,-.95);[c.mob('cone',x,z) for x,z in((13.4,-8.4),(13.4,8.4),(16,-10),(25,10),(27.6,0))];[c.pose('garde',x,z,0,r) for x,z,r in((14.2-.6,-6,90),(13.6,5,90),(15,-9.4,0),(24,-9.4,0),(17,9.4,0),(27.5,-5,90),(27.5,5,90))]
    # baraques, engins, stocks
    [c.pose('algeco',x,z,yy,r) for x,z,yy,r in((-25.8,-14,0,0),(-25.8,14,0,180),(24.6,-18.6,0,-90),(24.6,18.6,0,90),(-25.8,14,2.72,180))];c.echelle(-25.8,10.94,'S',0,2.72) if 0 else c.echelle(-25.8,-10.94,'N',0,2.7);c.echelle(24.6 if 0 else 21.54,18.6,'E',0,2.7);[c.pose(n,x,z,0,r) for n,x,z,r in(('toupie',11.6,-15.6,80),('camion',11,15.4,-84),('benne',-14.6,-17.6,90),('benne',-13.4,18,90),('tuyauxC',3.4,-20.4,0),('tuyauxC',4,20.4,0),('conteneurB',-26.4,0,0),('conteneurR',16.8,24.6,90),('conteneurV',17,-24.6,90),('generateur',-21.4,-20.6,0),('parpaings',-6,-17.6,0),('parpaings',-7.6,-17.4,10),('parpaings',-6,17.4,0),('fers',-21.6,6,0),('caisseG',-3,24.6,8),('caisseG',2,-26,0),('caisseG',-22,20.6,0),('barriere',-9,-24.6,0),('barriere',9.6,25,8),('fourgon',28,-26,0),('voitureR',28,26,0),('brouette',9,8.8,40),('betonniere',8.6,-10.6,0))]
    # tas de terre praticables
    for x,z in((-17,-24.6),(-15.4,25)): c.boite(x-1,0,z-1.4,x+1,1.5,z+1.4,'terreO');c.pan(x-4,z-1.4,x-1,z+1.4,0,1.5,'E','terreO',0,'terreO');c.pan(x+1,z-1.4,x+4,z+1.4,0,1.5,'W','terreO',0,'terreO');[c.pose('rocherM',x+a,z+b,0,a*50,True,1.0) for a,b in((-1.6,2),(1.8,-2),(1.4,2.1),(-1.4,-2.1))]
    [c.mob(n,x,z) for n,x,z in(('baril',-22,-15.6),('barilJ',-21.4,-15),('barilR',7.6,17.4),('caisseP',-20.6,16.4),('caisseP',14.4,-20),('cone',7,-13),('cone',7.6,13),('poubelle',-22.4,11))];[c.pose('rocherP',x,z,0,x*30) for x,z in((8,-22),(-9,21),(27,14),(11,3),(-23,-7))]
    # palissade
    for a in((-30,-32.2,30,-32),(-30,32,30,32.2),(-30.2,-32,-30,32),(30,-32,30.2,32)): c.boite(a[0],0,a[1],a[2],2.4,a[3],'tole')
    c.panneau('CHANTIER INTERDIT AU PUBLIC',0,1.7,-31.94,0,7,.8,'#1a1a1a','#ffc62e');c.panneau('COLOSSE BTP',0,1.7,31.94,180,5,.8,'#1a1a1a','#ffc62e');c.panneau('PORT DU CASQUE OBLIGATOIRE',-18.4+.0,2.2,Z0-.04,180,.1,.05) if 0 else None
    r=random.Random(12);[c.boite(x,0,s*42,x+r.uniform(8,13),r.uniform(9,24),s*56,r.choice(['betonB','briqueR','enduitB'])) for s in(-1,1) for x in range(-60,60,14)];[c.boite(s*42,0,z,s*54,r.uniform(9,22),z+11,r.choice(['betonB','briqueR','enduitB'])) for s in(-1,1) for z in range(-40,40,14)]
    bases(c,RG(-30),RG(30));deps(c,[(-18,-9.6,0),(4,9.6,h),(0,-31,0),(0,31,0),(26,7.6,-.95),(-25.6,-9.4,0),(gx+1.4,gz+1.4,11.6)],[(-10,-9.8,0),(-18,9.6,2*h),(-4.4,-10,3*h),(21,-14.6,0),(21,14.6,0)]);return c
# =============================================================================== 15. WESTERN
def western():
    c=Carte('western','Dusty Creek','Ville de l’Ouest, saloon et banque au couchant','mer',(.66,.40,.48),(6.0,3.5,1.7),(.46,.52,.74),(1.5,1.12,.82),(.55,.36,.22),[-31,-32,31,32,14],1.08,['#d9a877',45,300],0,'vent')
    c.cadre='planchesB';c.porteM='bardeauB';c.linteau=None;c.terrain('terreO',80);c.J['air']='poussiere'
    def boutique(x0,z0,x1,z1,s,ext,nom,etages,fx=3.4,coul=('#f4e6c0','#4a2a16'),bal=False,trous={},sol='planches',mi='bardeau',ouvre='D',arr='d2.6',cote=('',''),toit=True):
        """maison de bois à fausse façade ; s=1 : façade au sud"""
        fr,ba=('S','N') if s>0 else ('N','S');w=x1-x0;m=w/2;et=[]
        for i in range(etages):
            f=('%s%g '%(ouvre,m)+' '.join('W%g'%v for v in(m-3.2,m+3.2) if 1.3<v<w-1.3)) if i==0 else ('d%g '%m if bal else 'v%g '%m)+' '.join('v%g'%v for v in(m-3.2,m+3.2) if 1.2<v<w-1.2);et.append({fr:f,ba:arr if i==0 else 'v%g v%g'%(w*.28,w*.72),'W':cote[0],'E':cote[1],'sol':sol,'mur':mi,'plaf':'planchesB'})
        H=3.2*etages;c.bat(x0,z0,x1,z1,et,ext,'bardeau' if toit else None,0,trous);zf=z1 if s>0 else z0;a,b=sorted((zf,zf-s*.2));c.boite(x0,H,a,x1,H+1.9,b,ext);c.boite(x0-.12,H+1.8,a-.1,x1+.12,H+1.98,b+.1,'planchesB',False);[c.boite(*q,ext) for q in((x0,H,min(z0,z1)+(.2 if s<0 else 0),x0+.2,H+.8,max(z0,z1)-(.2 if s>0 else 0)),(x1-.2,H,min(z0,z1)+(.2 if s<0 else 0),x1,H+.8,max(z0,z1)-(.2 if s>0 else 0)))]
        c.panneau(nom,(x0+x1)/2,H+.95,zf+s*.03,0 if s>0 else 180,min(w-1,.62*len(nom)+1),1.0,*coul)
        # galerie couverte
        a,b=sorted((zf,zf+s*2.4));c.boite(x0,-.1,a,x1,.16,b,'planches');c.dalle(x0,a,x1,b,3.2,'planches' if bal else 'bardeau','planchesB',.14);n=max(2,round(w/3.4));[c.boite(x0+.12+(w-.24)*i/n-.08,.16,zf+s*2.25-.08,x0+.12+(w-.24)*i/n+.08,3.06,zf+s*2.25+.08,'planchesB') for i in range(n+1)]
        if bal: c.rampe(x0,zf+s*2.36,x1,zf+s*2.36,3.2,'planchesB');[c.rampe(x,a,x,b,3.2,'planchesB') for x in(x0+.03,x1-.03)]
        else: [c.boite(x0+(w)*i/n+.2,2.75,zf+s*2.25-.04,x0+w*(i+1)/n-.2,2.87,zf+s*2.25+.04,'planchesB',False) for i in range(n)]
    # rangée nord (façade au sud) et rangée sud (façade au nord) ; grand-rue d'ouest en est
    T=[trou(-8.0,-11.2,'N',1.2)];boutique(-9,-20,5,-8.4,1,'bardeauR','SALOON',2,coul=('#ffe6a0','#6a1a12'),bal=True,trous={0:T},mi='papierR',ouvre='O',arr='d2.4 w6 d11.4',cote=('w5','w5'));esc(c,-8.0,-11.2,'N',0,3.2,1.2,'planches','noyer','planchesB');c.site('A',-1,-13)
    c.pose('comptoir',2.2,-17.4,0,0);c.pose('comptoir',-.4,-17.4,0,0);c.pose('etagere',1,-19.4);[c.mob('tabouret',x,-16) for x in(-1.2,-.2,1.4,2.4,3.2)];c.pose('pianoD',4.4,-10,0,-90);[(c.mob('tableRonde',x,z),c.mob('chaise',x-.8,z,0,90),c.mob('chaise',x+.8,z,0,-90),c.mob('chaise',x,z+.8,0,180)) for x,z in((-4,-10.6),(1.6,-11.4),(-4.6,-14.6))];c.mob('tonneau',4.2,-19);c.mob('tonneau',-8,-19);c.pose('portrait2',-3,-19.7,1.9);c.pose('miroir',1,-19.72,2.3) if 0 else None;c.pose('lustre',-1.4,-13,2.95,0,False,.8);c.L.append((-1.4,1.9,-13,32,21,10,.3,0,-1,0,-1))
    y=3.2;c.cloison('x',-6.0,4.75,-14.4,y,2.95,'papierV','d1.4 d7.4');c.cloison('z',-19.75,-14.46,-1,y,2.95,'papierV','');c.pose('lit',-3.8,-18.6,y);c.pose('lit',2.6,-18.6,y);c.pose('armoire',4.4,-16,y,-90);c.mob('table',1,-11.4,y);c.mob('chaise',1,-10.4,y,180);c.pose('canape',-1.6,-13.6,y,0);[c.suspension(x,yy,z,7,(1,.64,.32)) for x,yy,z in((-6,2.95,-15),(3,2.95,-15.4),(-3.8,6.15,-17),(2,6.15,-17),(-1,6.15,-11.4))]
    boutique(9,-19,19,-8.4,1,'pierreM','BANQUE',1,coul=('#e8d28a','#17301f'),mi='enduitB',sol='damier',arr='d5');c.cloison('x',9.25,18.75,-13.4,0,2.95,'noyer','o2 b5.2 b7.6');c.site('B',14.4,-16.2);c.pose('coffre',17.8,-18.2,0,0);c.pose('coffre',16.4,-18.2,0,0);c.pose('bureau',11,-10.6,0,90);c.mob('chaise',12,-10.6,0,-90);c.pose('caisseG',11,-17.6,0,6);c.suspension(14,2.95,-11,8,(1,.7,.4));c.suspension(14,2.95,-16.2,8,(1,.7,.4));c.echelle(19.02,-15,'W',0,3.2)
    boutique(-26,-18.4,-14,-8.4,1,'bardeauV','MAGASIN',1,arr='o3 w8.4');c.pose('comptoir',-23.6,-13.4,0,90);[c.pose('etagere',x,-17.8,0,0) for x in(-24.4,-20.4)];c.pose('etagere',-14.7,-13,0,-90);[c.mob(n,x,z) for n,x,z in(('tonneau',-16,-16.8),('tonneau',-16.8,-17.4),('caisseP',-18,-12),('caisseP',-20,-9.6),('carton',-15,-10))];c.suspension(-20,2.95,-13.4,9,(1,.7,.4));c.echelle(-13.98,-13,'W',0,3.2);c.pose('sacs',-20,-9.6,3.2,180)
    # rangée sud
    boutique(-26,8.4,-14,18.4,-1,'bardeau','SHÉRIF',1,coul=('#1a1208','#d9b45a'),arr='d9');c.pose('cellule',-22.9+.0,14.2,0,0);c.pose('cellule',-20.3,14.2,0,0) if 0 else None;c.boite(-18.9,0,14.1,-18.7,2.7,18.15,'planches');c.boite(-25.75,0,14.1,-24.2,2.7,14.25,'planches');c.boite(-21.6,2.6,14.1,-18.7,2.7,14.3,'noir') if 0 else None;c.pose('lit',-25,16.8,0,0,True,.85);c.pose('bureau',-17,11,0,90);c.mob('chaise',-16,11,0,-90);c.pose('ratelier',-14.6,13.6,0,-90);c.mob('tabouret',-21,11);c.suspension(-20,2.95,11.4,8,(1,.7,.4));c.suspension(-22,2.95,16.4,5,(1,.7,.4));c.echelle(-13.98,13,'W',0,3.2);c.pose('sacs',-20,9.6,3.2,0)
    T=[trou(6.9,17.4,'N',1.2)];boutique(-6,8.4,8,19.4,-1,'bardeauB','HÔTEL',2,coul=('#ffffff','#22344f'),bal=True,trous={0:T},mi='papierB',arr='d2.6 w6 ',cote=('w5','w4'));esc(c,6.9,17.4,'N',0,3.2,1.2,'planches','noyer','planchesB');c.pose('comptoir',-3,15.6,0,180);c.pose('etagere',-1.1,18.8,0,180);c.pose('canape',2.4,18.6,0,180);c.pose('fauteuil',-4.8,10,0,60);c.mob('tableRonde',-3.4,10.6);c.pose('horlogeC',5,18.9,0,180) if 0 else None;c.mob('plante',4.6,9.4);c.cloison('x',-5.75,5.6,13.6,3.2,2.95,'papierB','d3 d8.6');c.cloison('z',13.66,19.15,0,3.2,2.95,'papierB','');[c.pose('lit',x,18,3.2,180) for x in(-4,2.4)];c.mob('table',-2,10.4,3.2);c.mob('chaise',-2,11.4,3.2,180);c.pose('armoire',-5.4,15,3.2,90);[c.suspension(x,yy,z,7,(1,.68,.36)) for x,yy,z in((-3,2.95,12),(3,2.95,14.6),(-3,6.15,16.4),(3,6.15,16.4),(0,6.15,11))]
    # écurie
    c.mur('N',13,25,9,0,4.7,'bardeauR','bardeau','g6');c.mur('S',13,25,20,0,4.7,'bardeauR','bardeau','g6');c.mur('W',9.25,19.75,13,0,4.7,'bardeauR','bardeau','w3 d7.5');c.mur('E',9.25,19.75,25,0,4.7,'bardeauR','bardeau','w3 w7.5');c.toit2(13,9,25,20,4.7,3,'z','bardeau','bardeauR',.6);c.tapis(13.2,9.2,24.8,19.8,'paille',.025);t=(13.25,12.6,16.6,19.75);c.dalle(*t,2.6,'planches','planchesB',.14) if 0 else None;c.dalle(20.6,9.25,24.75,19.75,2.4,'planches','planchesB',.14,[]);[c.boite(20.6-.08,0,z-.08,20.6+.08,2.3,z+.08,'planchesB') for z in(9.6,13,16.4,19.4)];c.echelle(20.58,14.6,'E',0,2.4);c.rampe(20.62,15.2,20.62,19.75,2.4,'planchesB');c.rampe(20.62,9.25,20.62,14,2.4,'planchesB');[c.pose('bottes',x,z,yy,r) for x,z,yy,r in((14.6,18.4,0,0),(23.2,18.4,2.4,0),(23.4,11,0,90),(22.6,11,2.4,0))];[c.boite(x,0,z,x+3.6,1.3,z+.1,'planchesB') for x,z in((13.3,15.6),(21,13.4),(21,16.6))];c.suspension(18,4.2,14.4,10,(1,.66,.34));c.mob('caisseP',15,10.4);c.panneau('ÉCURIE',19,3.5,8.94,180,4,.75,'#f4e6c0','#4a2a16')
    # grand-rue
    c.tapis(-31,-5.9,31,5.9,'boue',.012);c.pose('diligence',8.6,-.6,0,80);c.pose('charretteF',-12.4,1.6,0,100);c.pose('charretteF',22,-2,0,70);[c.pose('abreuvoir',x,z,0,0) for x,z in((-20,-5.2),(11,5.0),(-9.6,5.2))];[c.pose('attache',x,z,0,0) for x,z in((-3.4,-5.2),(14,-5.2),(1.6,5.2),(-20,5.2))];c.pose('caisseG',0,1.4,0,20);c.pose('caisseG',-1.2,2,0,-5);c.pose('caisseG',16.4,1.6,0,0);c.pose('caisseG',-24,-.6,0,8);c.pose('puits',-6,-1.6+.0,0,0) if 0 else None;[c.pose('bottes',x,z,0,r) for x,z,r in((3.6,-2.6,20),(-17,2.6,90),(26,3,0))];[c.mob(n,x,z) for n,x,z in(('tonneau',5.8,-5),('tonneau',-10.4,-5.4),('tonneau',8.8,5.6),('caisseP',-12.6,6),('tonneau',20.4,5.4),('caisseP',2,-.4),('baril',27,-3))]
    # arrière-cours, moulin, château d'eau, église
    tour_guet(c,-27.4,-25.4,'planchesB');c.pose('eolienne',24.6,-14.6+.0,0,30);c.pose('citerne',-10.6,-24.6,0,0,True,1.5);c.pose('citerne',12.4,25.4,0,0,True,1.5);tour_guet(c,26.8,26,'planchesB')
    c.cadre='bardeauB';c.bat(-23,22.4,-13,30,[dict(h=4,E='D3.55',W='v3.55',N='v3 v7',S='v3 v7',sol='planches',mur='bardeauB',plaf='planchesB')],'bardeauB',None,0);c.toit2(-23,22.4,-13,30,4,2.8,'x','ardoise','bardeauB',.5);c.boite(-14.6,4.6,25.2,-12.6,8.4,27.2,'bardeauB');c.boite(-14.2,8.4,25.6,-13,9.6,26.8,'bardeauB',False);c.boite(-13.66,9.6,26.14,-13.54,11,26.26,'blancM',False);c.boite(-13.95,10.4,26.14,-13.25,10.5,26.26,'blancM',False);[c.pose('banc',x,z,0,90) for x in(-20.6,-18.8,-17) for z in(24.4,28)];c.pose('colonne',-22,26.2,0,0,True,.36);c.suspension(-18,3.95,26.2,8,(1,.7,.4))
    [c.pose(n,x,z,0,r) for n,x,z,r in(('charretteF',-3,-24.4,40),('charretteF',3.4,24.6,200),('bottes',9,-23.6,0),('bottes',-6.6,23.4,60),('caisseG',4.4,-26.4,0),('caisseG',-4.4,27,10),('caisseG',18,-22.4,5),('caisseG',10,22.6,-6),('bois',-18,-22,0),('bois',22,22.8,0),('rocherG',27.4,-22,30),('rocherG',-28,18,100),('rocherM',14.6,-26.4,0),('rocherM',-11.6,24,0),('puits',9.6,-28 if 0 else -26.6,20) if 0 else ('tombe1',-26,27,20),('tombe0',-26,24.6,10),('tombe1',-26.4,29.6,-10),('abreuvoir',17,-28,90))]
    [c.mob(n,x,z) for n,x,z in(('tonneau',6.6,-21.2),('tonneau',-10.4,-19),('caisseP',20.4,-12),('tonneau',9.6,18),('caisseP',-11,16.6),('tonneau',-12,9.4),('caisseP',26.6,16))]
    for z in(-31.4,31.4): [c.pose('attache',x,z,0,0) for x in range(-29,31,3) if abs(x)>12]
    seme(c,['cactus'],9,(-30,-31,30,31),5,((-27,-21,27,21),(-10,-32,10,32),(-24,21,-12,31)),(.7,1.15),True,4);lointain(c,['cactus'],46,36,66,3,(.9,1.7));lointain(c,['rocherG'],26,40,72,7,(1.5,5.5));seme(c,['herbeT'],70,(-30.6,-31.6,30.6,31.6),9,((-27,-20.6,26,20.6),),(.5,.9))
    r=random.Random(4)
    for i in range(13): a=i*math.pi/6.5+r.uniform(-.12,.12);R=r.uniform(105,150);c.pose(r.choice(['mesa','mesa2']),math.cos(a)*R,math.sin(a)*R,0,r.random()*360,False,r.uniform(15,30))
    [c.reverbere(x,z,14,(1,.66,.32)) for x,z in((-11.4,-6.4),(7,-6.4),(-11,6.6),(10.4,6.8),(27,-7),(-28.4,6))]
    bases(c,[(x,0,-30) for x in(-3,0,3,-6,6,9,-9,-1.5)],[(x,0,30) for x in(-3,0,3,-6,6,9,-9,-1.5)]);deps(c,[(-8,-9.4,0),(18,-9.4,0),(-15,17.4,0),(0,-31,0),(0,31,0),(24,18.8,0),(-15,-17.4,0),(-27.4,-25.4,4.2)],[(4.2,-12,3.2),(-5,18.6,0),(23.6,14.6,2.4),(-25,-9.6,0),(-22,29,0)]);return c
TOUT2=dict(manoir=manoir,aeroport=aeroport,pont=pont,gare=gare,foret=foret,complexe=complexe,chateau=chateau,centre=centre,chantier=chantier,western=western)
