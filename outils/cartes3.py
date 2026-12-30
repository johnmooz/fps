"""Cartes 16 à 20 : petites arènes pour le 1 contre 1. Elles sont identiques vues des deux camps (demi-tour)."""
import random,math
from carte import Carte
from cartes2 import trou,esc,bases,deps,seme,lointain
DEUX=(1,-1);OPP=dict(N='S',S='N',E='W',W='E')
D=lambda s,d:d if s>0 else OPP[d]
def bo(c,s,x0,y0,z0,x1,y1,z1,*a,**k): c.boite(min(s*x0,s*x1),y0,min(s*z0,s*z1),max(s*x0,s*x1),y1,max(s*z0,s*z1),*a,**k)
def da(c,s,x0,z0,x1,z1,*a,**k): c.dalle(min(s*x0,s*x1),min(s*z0,s*z1),max(s*x0,s*x1),max(s*z0,s*z1),*a,**k)
def ra(c,s,x0,z0,x1,z1,*a): c.rampe(min(s*x0,s*x1),min(s*z0,s*z1),max(s*x0,s*x1),max(s*z0,s*z1),*a)
def po(c,s,n,x,z,y=0,r=0,*a): c.pose(n,s*x,s*z,y,r+(0 if s>0 else 180),*a)
def mo(c,s,n,x,z,y=0,r=0): c.mob(n,s*x,s*z,y,r+(0 if s>0 else 180))
def ouv(s,a,b,o):
    """retourne les ouvertures d'un mur pour l'autre moitié de la carte"""
    return o if s>0 else ' '.join(m[0]+'%g'%round(b-a-float(m[1:]),3) for m in reversed(o.split()))
def mz(c,s,x,a,b,y,h,mat,o='',ep=.25,m2=None):
    """cloison le long de z ; mu : le long de x"""
    p,q=sorted((s*a,s*b));c.cloison('z',p,q,s*x,y,h,mat,ouv(s,p,q,o) if s>0 else ouv(-1,p,q,o),ep,m2)
def mx(c,s,z,a,b,y,h,mat,o='',ep=.25,m2=None):
    p,q=sorted((s*a,s*b));c.cloison('x',p,q,s*z,y,h,mat,ouv(s,p,q,o),ep,m2)
def enceinte(c,X,Z,h,ext,inte,chap=None,e=.4):
    c.mur('N',-X-e,X+e,-Z-e,0,h,ext,inte,'',e);c.mur('S',-X-e,X+e,Z+e,0,h,ext,inte,'',e);c.mur('W',-Z,Z,-X-e,0,h,ext,inte,'',e);c.mur('E',-Z,Z,X+e,0,h,ext,inte,'',e)
    if chap: [c.boite(*q,chap) for q in((-X-e-.08,h,-Z-e-.08,X+e+.08,h+.14,-Z+.08),(-X-e-.08,h,Z-.08,X+e+.08,h+.14,Z+e+.08),(-X-e-.08,h,-Z+.08,-X+.08,h+.14,Z-.08),(X-.08,h,-Z+.08,X+e+.08,h+.14,Z-.08))]
def tige(c,p,q,z,e,m):
    """barre oblique dans un plan vertical, de p à q"""
    (x0,y0),(x1,y1)=p,q;dx,dy=x1-x0,y1-y0;L=math.hypot(dx,dy);nx,ny=-dy/L*e,dx/L*e
    c.quad((x0-nx,y0-ny,z+e),(dx,dy,0),(2*nx,2*ny,0),m);c.quad((x1-nx,y1-ny,z-e),(-dx,-dy,0),(2*nx,2*ny,0),m);c.quad((x0+nx,y0+ny,z+e),(dx,dy,0),(0,0,-2*e),m);c.quad((x0-nx,y0-ny,z-e),(dx,dy,0),(0,0,2*e),m)
def dep1(z): return [(x,0,z) for x in(-3,3,0,-1.5,1.5,-4.5,4.5,6)]
def bases1(c,z): c.base(0,[(x,0,-z) for x,_,_ in dep1(z)],0);c.base(1,[(-x,0,z) for x,_,_ in dep1(z)],180)

def arene():
    X,Z=13,17
    c=Carte('arene','Arène Volt','Gradins et passerelles sous les néons','nuit',(-.35,.75,-.55),(.7,.9,1.4),(.10,.13,.26),(.22,.24,.38),(.07,.07,.1),[-X,-Z,X,Z,12],1.3,['#0d1424',60,420],0,'nuit')
    c.cadre='noir';c.porteM='grisC';c.linteau=None;c.boite(-60,-1,-60,60,0,60,'asphalte2',faces='Y');c.tapis(-X,-Z,X,Z,'dalleG',.008);c.tapis(-12.4,-12,12.4,12,'resineB',.016);c.tapis(-8,-6.9,8,6.9,'resineV',.02)
    enceinte(c,X,Z,5.2,'betonB','betonB','noir');[c.tapis(*q,'blancM',.026) for q in((-8,-7,8,-6.9),(-8,6.9,8,7),(-8.1,-7,-8,7),(8,-7,8.1,7))];c.tapis(-8,-.05,8,.05,'jauneM',.027)
    # bloc central et passerelle
    c.boite(-1.9,0,-1.1,1.9,2.1,1.1,{'*':'conteneurB','Y':'larmee'});c.dalle(-8.6,-.95,8.6,.95,2.8,'larmee','noir',.16);[c.rampe(-8.6,z,8.6,z,2.8,'orange') for z in(-.93,.93)]
    for s in DEUX:
        # estrade latérale, escalier et échelle
        da(c,s,-13,-4.2,-8.6,4.2,2.8,'larmee','noir',.18);c.escalier(s*-10.8,s*(4.2+3.96+.36),D(s,'N'),1.7,0,2.8,4.32,'larmee','noir')
        ra(c,s,-8.62,-4.2,-8.62,-.95,2.8,'orange');ra(c,s,-8.62,.95,-8.62,4.2,2.8,'orange');ra(c,s,-13,-4.18,-10.7,-4.18,2.8,'orange');ra(c,s,-9.7,-4.18,-8.6,-4.18,2.8,'orange');ra(c,s,-9.95,4.18,-8.6,4.18,2.8,'orange');ra(c,s,-13,4.18,-11.65,4.18,2.8,'orange');c.echelle(s*-10.2,s*-4.22,D(s,'S'),0,2.8)
        [bo(c,s,x-.13,0,z-.13,x+.13,2.62,z+.13,'orange') for x in(-8.8,) for z in(-4,-1.2,1.2,4)];bo(c,s,-12.98,0,-1.3,-10.6,2.62,-1.05,'betonB');bo(c,s,-11.2,2.8,-2.6,-9.6,3.9,-2.2,'conteneurJ')
        # murs bas et caisses du terrain
        bo(c,s,-6.6,0,-5.4,-3.6,1.15,-5.0,'conteneurR');bo(c,s,-6.6,0,-5.4,-6.2,1.15,-3.2,'conteneurR');bo(c,s,1.6,0,-7.6,4.6,2.3,-7.2,'conteneurB');bo(c,s,4.6,0,-9.4,5.0,2.3,-7.2,'conteneurB');po(c,s,'caisseG',-2.2,-9.2,0,8);po(c,s,'caisseG',6.8,-3.6,0,-6);po(c,s,'caisseG',6.4,-10.6,0,0);po(c,s,'caisseG',6.4,-10.6,1.29,14);mo(c,s,'barilJ',8.2,-5.2);mo(c,s,'baril',-8.4,-9.6);mo(c,s,'caisseP',-1.2,-3.4,0,20)
        # sas de départ
        mx(c,s,-12.6,-13,13,0,3.1,'betonB','O4 O22',.3);bo(c,s,-1.6,0,-13.6,1.6,1.1,-13.3,'conteneurJ');da(c,s,-13,-17,13,-15.6,3.1,'noir','noir',.14);po(c,s,'casiers',-11.6,-16.6);po(c,s,'banc',11.4,-16.4);c.panneau('VOLT',s*0,2.5,s*-12.28,0 if s>0 else 180,5,.9,'#ffd23c','#101318',1.6)
        # gradins de décor derrière le mur et mâts d'éclairage
        [c.boite(-X+1,3+i*.9,min(s*(Z+1+i*1.1),s*(Z+2.1+i*1.1)),X-1,5.6+i*.9,max(s*(Z+1+i*1.1),s*(Z+2.1+i*1.1)),'bleuN' if i%2 else 'grisF',False) for i in range(5)]
        for z in(-9,0,9): bo(c,s,-13.5,5.2,z-.12,-13.2,8.6,z+.12,'noir',False);bo(c,s,-13.4,8.2,z-1.1,-12.9,8.9,z+1.1,'lampeF',False);c.L.append((s*-12.4,8.3,s*z,150,165,190,.5,s*.62,-.78,0,.15))
        [bo(c,s,-13,4.5,z0,-12.94,4.66,z0+7,m,False) for z0,m in((-16,'neonB'),(-3.5,'neonR'),(9,'neonB'))]
        c.neon(s*-10.8,2.5,s*-2.6,90,10);c.neon(s*-10.8,2.5,s*2,90,10);[c.neon(s*x,2.9,s*-16.2,0,10) for x in(-6,0,6)]
    c.site('A',-10.8,1.2,0,1.9);c.site('B',10.8,-1.2,0,1.9);c.panneau('SITE A',-12.96,2.0,1.2,90,2.4,.8,'#ffffff','#b03a1e',.8);c.panneau('SITE B',12.96,2.0,-1.2,-90,2.4,.8,'#ffffff','#1f4f9c',.8)
    bases1(c,15.6);deps(c,[(-11.8,2.6,2.8),(11.8,-2.6,2.8)],[(-11.6,10.6,0),(11.6,-10.6,0)]);return c

def patio():
    X,Z=13,16
    c=Carte('patio','Patio Azur','Cloître blanc, bassin et galerie','desert',(.45,.78,-.42),(5.8,5.0,3.9),(.5,.72,1.1),(1.4,1.36,1.28),(.5,.46,.38),[-X,-Z,X,Z,12],.98,['#dfe3e0',80,360],0,'vent')
    c.cadre='bleuA';c.porteM='volet';c.linteau='gres';E=60
    for a in((-E,-E,E,-3.2),(-E,3.2,E,E),(-E,-3.2,-3.2,3.2),(3.2,-3.2,E,3.2)): c.boite(a[0],-1.4,a[1],a[2],0,a[3],{'Y':'pierreC','*':'mosaique'},faces='YxXzZ')
    c.boite(-3.2,-1.4,-3.2,3.2,-.55,3.2,'mosaique',faces='Y');c.boite(-3.2,-.8,-3.2,3.2,-.2,3.2,'eau',False,faces='Y');[c.boite(*q,'marbre') for q in((-3.5,0,-3.5,-.8,.42,-3.2),(.8,0,-3.5,3.5,.42,-3.2),(-3.5,0,3.2,-.8,.42,3.5),(.8,0,3.2,3.5,.42,3.5),(-3.5,0,-3.2,-3.2,.42,3.2),(3.2,0,-3.2,3.5,.42,3.2))]
    [c.escalier(0,s*-1.75,D(s,'N'),1.6,-.55,0,1.45,'marbre','marbre') for s in DEUX];c.pose('fontaine',0,0,-.55,0)
    enceinte(c,X,Z,6.8,'chaux','chaux','tuiles');h=3.3
    for s in DEUX:
        # galerie ouest : pièce voûtée au rez-de-chaussée, promenade au-dessus
        mz(c,s,-8.8,-8.4,8.4,0,h-.2,'chaux','O2.2 F5.2 O8.4 O14.4',.35);mx(c,s,-8.4,-13,-8.65,0,h-.2,'chaux','o2.1',.3);mx(c,s,8.4,-13,-8.65,0,h-.2,'chaux','o2.4',.3)
        t=trou(-12.1,3.4,'N',1.3,h);q=t if s>0 else (-t[2],-t[3],-t[0],-t[1]);da(c,s,-13,-8.4,-8.6,8.4,h,'mosaique','planches',.2,[q]);esc(c,s*-12.1,s*3.4,D(s,'N'),0,h,1.3,'gres','chaux','noir')
        ra(c,s,-8.63,-8.4,-8.63,8.4,h,'bleuA');ra(c,s,-13,-8.38,-11.3,-8.38,h,'bleuA');ra(c,s,-10.3,-8.38,-8.6,-8.38,h,'bleuA');ra(c,s,-13,8.38,-8.6,8.38,h,'bleuA');c.echelle(s*-10.8,s*-8.72,D(s,'S'),0,h)
        [bo(c,s,-8.98,h,z-.17,-8.64,h+2.5,z+.17,'marbre') for z in(-8.2,-4.1,0,4.1,8.2)];da(c,s,-13,-8.7,-8.3,8.7,h+2.72,'tuiles','planches',.22);mx(c,s,-.4,-11.3,-8.98,h,1.1,'chaux','',.25)
        c.tapis(min(s*-12.9,s*-8.9),min(s*-8.1,s*8.1),max(s*-12.9,s*-8.9),max(s*-8.1,s*8.1),'damier',.025);po(c,s,'canape',-12.4,-3.4,0,90);mo(c,s,'table',-11,-6.4,0,0);mo(c,s,'chaise',-11,-5.5,0,180);po(c,s,'biblio',-12.7,6.6,0,90);mo(c,s,'jarre',-9.6,5.2);mo(c,s,'jarre',-9.4,-7.6);po(c,s,'canape',-12.4,6,h,90);mo(c,s,'tableRonde',-11,5.6,h);[c.applique(s*-12.98,2.3,s*z,90 if s>0 else -90,7) for z in(-6,1,6.8)];[c.lampe(s*-10.8,h+2.2,s*z,(1,.8,.5),6) for z in(-5,5)]
        # cour : murets fleuris, colonnes, jarres
        [bo(c,s,*q,'chaux') for q in((-6.6,0,-7.2,-3.8,1.05,-6.7),(3.6,0,-8.4,4.1,1.05,-5.4),(5.6,0,-2.2,6.1,2.3,.9))];[po(c,s,'fougere',x,z,.6,r,False,.62) for x,z,r in((-5.8,-6.95,0),(-4.6,-6.95,80),(3.85,-7.6,30),(3.85,-6.3,120))];po(c,s,'colonne',-5.2,-3.6);po(c,s,'colonne',0,-7.6);mo(c,s,'jarre',6.6,-4.2);mo(c,s,'jarre',-1.2,-9.4);mo(c,s,'tableRonde',1.6,-10.2);mo(c,s,'chaise',2.4,-10.2,0,-90);po(c,s,'palmier',-7.4,-10.4,0,40,True,.8);po(c,s,'bac',7.4,-9.6,0,0)
        # porche de départ
        mx(c,s,-12,-13,13,0,3.1,'chaux','O5 O13 O21',.35);da(c,s,-13,-16,13,-11.9,3.3,'tuiles','planches',.2);po(c,s,'banc',-7.6,-15.5);po(c,s,'banc',8.6,-15.5);[c.applique(s*x,2.3,s*-15.98,0 if s>0 else 180,8) for x in(-9,-3,3,9)]
    r=random.Random(5)
    for k in range(26):
        a=k/26*6.283;R=r.uniform(23,40);x,z=math.cos(a)*R,math.sin(a)*R
        if abs(x)<19 and abs(z)<22: continue
        w=r.uniform(3.5,6);c.boite(x-w,0,z-w,x+w,r.uniform(4,9.5),z+w,r.choice(['chaux','enduitJ','chaux','enduitB']))
    lointain(c,['palmier'],16,18,34,3,(1.1,1.6));c.site('A',-10.4,-1.2,0,1.8);c.site('B',10.4,1.2,0,1.8);bases1(c,14.3);deps(c,[(-10,-6,h),(10,6,h)],[(-6,7.4,0),(6,-7.4,0)]);return c

def soute():
    X,Z=12,16
    c=Carte('soute','Soute 7','Couloirs et sas d’un cargo spatial','nuit',(-.35,.75,-.55),(.3,.4,.6),(.05,.06,.12),(.08,.09,.14),(.05,.05,.07),[-X,-Z,X,Z,7],1.2,['#05070c',50,300],0,'nuit')
    c.cadre='orange';c.porteM='acier';c.linteau='larmee';c.boite(-X-1,-1,-Z-1,X+1,0,Z+1,'hangarSol',faces='Y');[c.tapis(*q,'larmee',.014) for q in((-4.4,-10,-3,10),(3,-10,4.4,10),(-3,-3,3,3))];enceinte(c,X,Z,6.6,'grisF','blancM');h=3.4
    c.dalle(-X,-10,X,10,6.6,'grisF','grisF',.2)
    # réacteur central et fosse lumineuse
    c.boite(-1.5,0,-1.5,1.5,1.1,1.5,'grisC');c.boite(-.95,1.1,-.95,.95,5.3,.95,'ecranA');[c.boite(-1.15,y,-1.15,1.15,y+.22,1.15,'acier',False) for y in(1.1,2.4,3.7,5)];c.boite(-1.5,5.3,-1.5,1.5,6.4,1.5,'grisC');[c.L.append((x,2.6,z,26,60,86,.3,0,0,0,-2)) for x,z in((-1.9,-1.9),(1.9,1.9),(1.9,-1.9),(-1.9,1.9))]
    for s in DEUX:
        da(c,s,-12,-16,12,-9.9,h,'grisF','blanc',.2)
        # cloison entre la nef et le couloir latéral, sur toute la hauteur en bas, garde-corps en haut
        mz(c,s,-4.6,-10,10,0,h-.2,'blancM','D3 F6.9 O10 D17',.2);mz(c,s,-4.6,-10,-3.6,h-.2,3.2,'blancM','',.2);mz(c,s,-4.6,3.6,10,h-.2,3.2,'blancM','',.2)
        t=trou(-11.2,9.2,'N',1.3,h);q=t if s>0 else (-t[2],-t[3],-t[0],-t[1]);da(c,s,-12,-10,-4.5,10,h,'hangarSol','blanc',.2,[q]);esc(c,s*-11.2,s*9.2,D(s,'N'),0,h,1.3,'larmee','grisC','orange')
        mx(c,s,-3.6,-12,-4.5,h,3.0,'blancM','D2.4',.2);mx(c,s,3.6,-12,-4.5,h,3.0,'blancM','D5.2',.2);mx(c,s,-3.2,-12,-4.7,0,h-.2,'blancM','D2.6',.2);mx(c,s,3.0,-12,-4.7,0,h-.2,'blancM','D5.4',.2)
        # balcon sur la nef
        da(c,s,-4.5,-3.4,-3.0,3.4,h,'larmee','grisC',.16);ra(c,s,-3.02,-3.4,-3.02,3.4,h,'orange');ra(c,s,-4.4,-3.38,-3.0,-3.38,h,'orange');ra(c,s,-4.4,3.38,-3.0,3.38,h,'orange');c.echelle(s*-3.8,s*-3.42,D(s,'S'),0,h)
        # chargement
        po(c,s,'caisseG',-2.4,-6.8,0,0);po(c,s,'caisseG',-1.1,-6.9,0,4);po(c,s,'caisseG',-2.3,-6.8,1.29,10);po(c,s,'caisseG',2.6,-3.6,0,0);bo(c,s,1.4,0,-8.6,3.4,1.15,-8.1,'conteneurJ');[po(c,s,'serveur',-11.6,z,0,90) for z in(-2.2,-1.5,-.8,.6)];po(c,s,'bureau',-9.4,2.2,0,180);mo(c,s,'chaiseBureau',-9.4,1.3);mo(c,s,'caisseP',-6,-1.6,0,15);po(c,s,'casiers',-9.6,-9.7);po(c,s,'caisseG',-10.8,-6.4,0,5);mo(c,s,'barilJ',-5.6,8.8);mo(c,s,'baril',-6.3,9.1);po(c,s,'etagere',-9.3,3.6,0,0);po(c,s,'generateur',-8.4,-7.2,h,0);mo(c,s,'caisseP',-6,-5,h);po(c,s,'caisseG',-7.4,7.8,h,10);po(c,s,'bureau',-11.4,-1.2,h,90);po(c,s,'serveur',-11.6,1.6,h,90)
        # sas de départ
        mx(c,s,-10,-12,12,0,h-.2,'blancM','O5 O12 O19',.25);po(c,s,'casiers',-9.8,-15.7);po(c,s,'casiers',9.4,-15.7);po(c,s,'banc',0,-15.5);mo(c,s,'caisseP',10.8,-12.2,0,8)
        [c.neon(s*x,h-.24,s*-13,0,14) for x in(-8,0,8)];[c.led(s*x,h-.24,s*z,12) for x,z in((-8.4,-6.6),(-8.4,0),(-7.6,6.2))];[c.led(s*-8.2,6.36,s*z,12) for z in(-6.6,0,6.6)];[c.neon(s*2.6,6.34,s*z,90,20) for z in(-7,-3)]
        [bo(c,s,a,y,b,a+.05,y+.08,b+l,m,False) for a,y,b,l,m in((-4.48,2.9,-9.6,5.6,'neonB'),(-4.48,2.9,3.8,5.6,'neonR'),(11.95,2.2,-9.6,6,'neonB'))];c.panneau('SOUTE 7',s*0,4.9,s*-9.72,0 if s>0 else 180,5,.9,'#8fd8ff','#0c1420',1.4)
        mx(c,s,-9.9,-12,12,h,3.0,'blancM','',.2);[bo(c,s,x-.1,6.2,-9.8,x+.1,6.4,0,'grisC',False) for x in(-3,0,3)]
    c.site('A',-7.4,-.6,0,1.9);c.site('B',7.4,.6,0,1.9);c.panneau('SITE A',-11.96,2.4,-6.4+4.6+3.6,90,2.2,.7,'#ffffff','#b03a1e',.8);c.panneau('SITE B',11.96,2.4,-1.8,-90,2.2,.7,'#ffffff','#1f4f9c',.8)
    bases1(c,13.6);deps(c,[(-6,2.2,h),(6,-2.2,h)],[(-9.4,.2,0),(9.4,-.2,0)]);return c

def ruelle():
    X,Z=14.5,17
    c=Carte('ruelle','Ruelle Lanterne','Deux échoppes face à face, la nuit','nuit',(.4,.75,.5),(.9,1.05,1.5),(.11,.14,.27),(.26,.24,.34),(.09,.08,.09),[-X,-Z,X,Z,13],1.2,['#141826',50,300],0,'nuit')
    c.cadre='noyer';c.porteM='volet';c.linteau=None;c.boite(-60,-1,-60,60,0,60,'pavesM',faces='Y');enceinte(c,X,Z,3.6,'parpaing','chaux','ardoise');c.tapis(-1.6,-Z,1.6,Z,'dalleS',.02)
    P='planches'
    for s in DEUX:
        t=trou(-11.7,6.0,'N',1.2);q=t if s>0 else (-t[2],-t[3],-t[0],-t[1])
        x0,x1=sorted((s*-12.6,s*-4.6));z0,z1=-7.5,7.5;W,Ee=('W','E') if s>0 else ('E','W');o=lambda a,b,v:ouv(s,a,b,v)
        rz={W:o(-7.25,7.25,'W2.6 d7.6 W11.4'),Ee:o(-7.25,7.25,'O3 W7 D11.4'),('N' if s>0 else 'S'):o(-12.6,-4.6,'d5.6') if s>0 else ' '.join('d%g'%v for v in(8-5.6,)),('S' if s>0 else 'N'):'W4.6' if s>0 else 'W3.4'}
        et={W:o(-7.25,7.25,'v3 v11.4'),Ee:o(-7.25,7.25,'v2.6 o7.25 v11.8'),('N' if s>0 else 'S'):'v4',('S' if s>0 else 'N'):'o5.4' if s>0 else 'o2.6'}
        c.bat(x0,z0,x1,z1,[dict(rz,sol=P,mur='boisCoupe' if 0 else 'enduitJ',plaf='planchesB'),dict(et,sol='tissu' if 0 else 'chevron',mur='enduitB',plaf='planchesB')],'bardeauR' if s>0 else 'noyer',None,0,{0:[q]});esc(c,s*-11.7,s*6.0,D(s,'N'),0,3.2,1.2,P,'noyer','noyer')
        c.toit2(x0,z0,x1,z1,6.4,2.6,'z','ardoise','chaux',1.0);c.quad((x0+.25,6.38,z0+.25),(x1-x0-.5,0,0),(0,0,z1-z0-.5),'planchesB')
        [bo(c,s,x-.09,0,z-.09,x+.09,6.3,z+.09,'noyer',False) for x in(-4.62,-12.58) for z in(-7.5,-2.4,2.4,7.5)]
        # balcon arrière et échelle au bout de la maison
        da(c,s,-9.4,7.5,-5,9,3.2,P,P,.14);ra(c,s,-9.4,8.98,-5,8.98,3.2,'rougeM');ra(c,s,-5.02,7.5,-5.02,9,3.2,'rougeM');ra(c,s,-9.38,7.5,-9.38,7.8,3.2,'rougeM');c.echelle(s*-9.42,s*8.35,D(s,'E'),0,3.2);[bo(c,s,x-.07,0,8.85,x+.07,3.06,8.99,'rougeM') for x in(-9.3,-5.1)]
        # auvents, comptoirs, mobilier
        da(c,s,-4.6,-7.3,-3.3,-1.2,2.75,'bardeauR','planchesB',.1);po(c,s,'comptoir',-6.8,-4.6,0,90);po(c,s,'etagere',-9.4,-7.0);mo(c,s,'tabouret',-5.8,-5.4);mo(c,s,'tabouret',-5.8,-3.9);po(c,s,'etagere',-7.4,2,0,90);mo(c,s,'tableRonde',-6.2,1.4);mo(c,s,'chaise',-6.2,2.2,0,180);mo(c,s,'caisseP',-9.6,6.6,0,8);mo(c,s,'tonneau',-10.2,-6.4)
        mx(c,s,-2.2,-12.35,-4.85,3.2,2.95,'enduitB','d5.6',.12);po(c,s,'lit',-6,-6.1,3.2);po(c,s,'armoire',-9,-7.1,3.2);mo(c,s,'table',-9.6,-3,3.2);po(c,s,'canape',-8.6,3.6,3.2,90);po(c,s,'biblio',-9.4,-1.85,3.2,0)
        [c.suspension(s*x,y,s*z,10,(1,.62,.34)) for x,y,z in((-8.6,2.98,-4.6),(-8.2,2.98,1.2),(-7.4,2.98,5.4),(-8.4,6.2,-5),(-8.4,6.2,2.4))]
        # ruelle : étals, lanternes, abris
        po(c,s,'etalR',-1.9,-9.4,0,180);po(c,s,'etalB',2.4,-6.6,0,-90);po(c,s,'caisseG',-2.4,-4.3,0,10);bo(c,s,1.2,0,-3.2,3.2,1.1,-2.8,'moellon');mo(c,s,'jarre',3.6,-9.2);mo(c,s,'caisseP',-3.3,-6.2,0,12);mo(c,s,'barilR',3.8,-11);po(c,s,'bac',-7.4,-10.6,0,90);po(c,s,'sacs',7.6,-10.4,0,0);po(c,s,'caisseG',10.8,-10.2,0,14);po(c,s,'bois',-12.9,-9.2,0,0)
        [c.reverbere(s*x,s*z,20,(1,.42,.22)) for x,z in((-4,-11.2),(4,-1.2),(-13.6,-12))]
        # portique de départ
        mx(c,s,-12.4,-14.5,14.5,0,2.9,'chaux','O5 O14.5 O24',.35);da(c,s,-14.5,-12.7,14.5,-11.9,3.1,'ardoise','ardoise',.18);[bo(c,s,x-.22,0,-11.9,x+.22,4.3,-11.5,'rougeM') for x in(-2,2)];bo(c,s,-3.2,4.3,-11.95,3.2,4.7,-11.45,'rougeM',False);bo(c,s,-2.6,3.6,-11.85,2.6,3.85,-11.55,'rougeM',False);[c.applique(s*x,2.2,s*-16.98,0 if s>0 else 180,8,(1,.6,.34)) for x in(-9,0,9)];po(c,s,'banc',-9,-16.4);po(c,s,'arbre',11.6,-15,0,30,True,.8)
        c.panneau('NOUILLES' if s>0 else 'MAISON DE THÉ',s*-4.56,3.5,s*-4.3,90 if s>0 else -90,4.2,.75,'#ffe6a0','#8a1c14',1.2)
    c.dalle(-4.62,-1.0,4.62,1.0,3.2,P,P,.16);[c.rampe(-4.6,z,4.6,z,3.2,'rougeM') for z in(-.98,.98)]
    r=random.Random(11)
    for s in DEUX:
        for i in range(6): x=-30+i*11;c.boite(x,0,min(s*20,s*29),x+9.5,r.uniform(4,8),max(s*20,s*29),r.choice(['noyer','bardeauR','chaux']));[c.pb(True,x+1+k*2.4,1.6,s*20-s*.04,x+2.2+k*2.4,3.0,s*20,'ecran') for k in range(3)]
        for i in range(4): z=-22+i*11;c.boite(min(s*18,s*27),0,z,max(s*18,s*27),r.uniform(5,9),z+9.5,r.choice(['noyer','bardeauR','enduitJ']))
    c.site('A',-7.4,-2.4,0,1.9);c.site('B',7.4,2.4,0,1.9);bases1(c,14.6);deps(c,[(-10.6,.4,3.2),(10.6,-.4,3.2)],[(-13.6,3,0),(13.6,-3,0)]);return c

def serre():
    X,Z=13,17
    c=Carte('serre','Serre Perdue','Verrière et bassins dans la jungle','matin',(.5,.74,-.44),(5.4,4.6,3.2),(.42,.6,.62),(1.15,1.24,1.02),(.2,.26,.12),[-X,-Z,X,Z,12],1.05,['#c6d6c4',45,220],0,'vent')
    c.cadre='blancM';c.porteM='vertF';c.linteau=None;c.boite(-70,-1,-70,70,0,70,'solForet',faces='Y');c.tapis(-X,-Z,X,Z,'gazon',.012);c.tapis(-1.5,-Z,1.5,Z,'dalleS',.022);c.tapis(-X,-6.9,X,-5.5,'dalleS',.02);c.tapis(-X,5.5,X,6.9,'dalleS',.02)
    enceinte(c,X,Z,1.5,'briqueR','briqueR','gres')
    # charpente de fer
    n=12;R,hh=X+.2,4.6;pt=lambda i:(-R*math.cos(math.pi*i/n),5.2+hh*math.sin(math.pi*i/n))
    for z in range(-17,18,4) if 0 else [-17,-12.75,-8.5,-4.25,0,4.25,8.5,12.75,17]:
        [c.boite(x-.09,1.6,z-.09,x+.09,5.25,z+.09,'blancM') for x in(-R,R)]
        for i in range(n):
            tige(c,pt(i),pt(i+1),z,.06,'blancM')
    [c.boite(x-.05,y-.05,-Z,x+.05,y+.05,Z,'blancM',False) for x,y in(pt(i) for i in range(n+1))];[c.boite(x-.04,y-.04,-Z,x+.04,y+.04,Z,'blancM',False) for x in(-R,R) for y in(2.8,4)]
    c.S.append([-X-.5,1.5,-Z-.5,-X,9,Z+.5,'m',2]);c.S.append([X,1.5,-Z-.5,X+.5,9,Z+.5,'m',2]);c.S.append([-X,1.5,-Z-.5,X,9,-Z,'m',2]);c.S.append([-X,1.5,Z,X,9,Z+.5,'m',2])
    # orangerie centrale
    c.bat(-4.2,-3.2,4.2,3.2,[dict(N='O2.2 o6.4',S='o2.0 O6.2',W='o.9',E='o4.98',sol='damier',mur='briqueR',plaf='planches')],'briqueR','terre',None,corniche='gres')
    for s in DEUX:
        c.escalier(s*4.9,s*(-3.2+4.86),D(s,'N'),1.3,0,3.2,None,'gres','briqueR');da(c,s,4.2,-5.1,5.55,-3.2,3.2,'larmee','vertF',.16);da(c,s,2.8,-5.1,4.2,-3.2,3.2,'larmee','vertF',.16);ra(c,s,5.53,-5.1,5.53,-3.2,3.2,'vertF');ra(c,s,2.8,-5.08,5.55,-5.08,3.2,'vertF');ra(c,s,2.82,-5.1,2.82,-3.2,3.2,'vertF');ra(c,s,-4.2,-3.18,-.35,-3.18,3.2,'vertF');ra(c,s,.75,-3.18,2.8,-3.18,3.2,'vertF');ra(c,s,4.18,-3.2,4.18,3.2,3.2,'vertF');[bo(c,s,x-.07,0,-5.1,x+.07,3.04,-4.96,'vertF') for x in(2.9,5.45)]
        c.echelle(s*.2,s*-3.22,D(s,'S'),0,3.2);bo(c,s,-1.9,3.2,-1.6,.4,4.2,-1.2,'gres');po(c,s,'fougere',-.8,-1.4,3.8,20,False,.6);po(c,s,'table',-1.9,.5,0,0);mo(c,s,'jarre',-3.5,-.6);mo(c,s,'brouette' if 0 else 'caisseP',1.2,-2.4);c.suspension(s*-2,2.98,0,9)
        # bassins et bacs de plantation
        for q,m in(((-11.4,-4.2,-7.2,-1.2),'eau2'),((7.4,-11,11.4,-7.6),'terre'),((-8.4,-10.6,-4.4,-8.6),'terre')):
            a,b,p,w=q;bo(c,s,a,0,b,p,.72,b+.25,'gres');bo(c,s,a,0,w-.25,p,.72,w,'gres');bo(c,s,a,0,b+.25,a+.25,.72,w-.25,'gres');bo(c,s,p-.25,0,b+.25,p,.72,w-.25,'gres');bo(c,s,a+.25,0,b+.25,p-.25,.55,w-.25,m,faces='Y')
        [po(c,s,n,x,z,.5,r,False,e) for n,x,z,r,e in(('fougere',8.4,-10,0,1),('buisson',9.6,-9,60,.9),('fougere',10.5,-8.4,130,1),('herbeH',8.3,-8.4,20,1),('buisson',-7.2,-9.6,0,.8),('fougere',-5.4,-9.6,70,.9),('herbeH',-10.8,-3.6,0,.8),('herbeH',-7.8,-1.8,70,.8))];po(c,s,'palmier',9.4,-9.4,.4,20,True,1.0);po(c,s,'palmier',-6.2,-9.6,.4,100,True,.9)
        [po(c,s,n,x,z,0,r,False,e) for n,x,z,r,e in(('herbeT',-12.4,-7.6,0,1),('fougere',12.2,-6.2,40,.9),('fougere',-12.2,1.2,80,1),('herbeT',6.4,-7.6,10,1),('herbeT',12.3,2.4,0,1.1),('fougere',-3.4,-7.8,10,.7))]
        po(c,s,'caisseG',7.4,-4.8,0,8);po(c,s,'bois',11.8,-2.4,0,90);bo(c,s,-2.6,0,-9.6,-.6 if 0 else -1.8,1.15,-7.4,'moellon');bo(c,s,2,0,-8.8,4.6,1.15,-8.3,'moellon');po(c,s,'rocherM',8.8,.2,0,20);mo(c,s,'tonneau',11.8,-5);mo(c,s,'jarre',-9.4,-7.2);po(c,s,'etagere',-12.4,-9.4,0,90)
        # abri de rempotage au départ
        mx(c,s,-13,-13,13,0,2.8,'briqueR','O4.4 O13 O21.6',.3);po(c,s,'etagere',-8.6,-16.6);po(c,s,'etagere',8.6,-16.6);po(c,s,'banc',0,-16.5);mo(c,s,'caisseP',5.6,-13.8);po(c,s,'fougere',-10.8,-13,2.6,0,False,.7);po(c,s,'fougere',8,-13,2.6,50,False,.7)
    c.pose('statue',0,0) if 0 else None
    lointain(c,['arbreL','palmier','arbreL','arbre'],46,17,42,8,(1.1,1.7));lointain(c,['fougere','buisson','herbeH'],70,16,30,12,(1,1.6))
    c.site('A',-10.4,2.4,0,1.8);c.site('B',10.4,-2.4,0,1.8);bases1(c,15.2);deps(c,[(-2.6,1.2,3.2),(2.6,-1.2,3.2)],[(-12,11.8,0),(12,-11.8,0)]);return c
TOUT3=dict(arene=arene,patio=patio,soute=soute,ruelle=ruelle,serre=serre)
