"""Les quinze cartes (les dix dernières sont dans cartes2.py). python3 cartes.py [id…] [-q échantillons] [-l taille]"""
import sys,random,math,numpy as np
import carte as K
from carte import Carte,ACC
def trou(x,z,d,w,H=3.2):
    L=max(2,round(H/.18))*.27;dx,dz={'N':(0,-1),'S':(0,1),'E':(1,0),'W':(-1,0)}[d]
    return(min(x,x+dx*L)-(w/2 if dz else 0),min(z,z+dz*L)-(w/2 if dx else 0),max(x,x+dx*L)+(w/2 if dz else 0),max(z,z+dz*L)+(w/2 if dx else 0))
def esc(c,x,z,d,y0,y1,w=1.3,mat='beton2',cote=None,ramp='noir'):
    a,b,p,q=c.escalier(x,z,d,w,y0,y1,None,mat,cote)
    e=.04
    if d in 'NS':
        c.rampe(a-e,b,a-e,q,y1,ramp);c.rampe(p+e,b,p+e,q,y1,ramp);s=q if d=='N' else b;c.rampe(a-e,s,p+e,s,y1,ramp)
    else:
        c.rampe(a,b-e,p,b-e,y1,ramp);c.rampe(a,q+e,p,q+e,y1,ramp);s=a if d=='E' else p;c.rampe(s,b-e,s,q+e,y1,ramp)
def facades(c,mats,seed,hmin=5,hmax=9,vol=True,cor=None,toit=None):
    """rangée de façades fermées tout autour, avec fenêtres et volets"""
    r=random.Random(seed);X0,Z0,X1,Z1=c.J['lim'][:4]
    for cote in 'NSWE':
        a,b=(X0,X1) if cote in 'NS' else (Z0,Z1);u=a-(5 if cote in 'NS' else 0);fin=b+(5 if cote in 'NS' else 0)
        while u<fin-.5:
            w=min(r.uniform(6,10),fin-u);w=fin-u if fin-u-w<4 else w;h=r.uniform(hmin,hmax);m=r.choice(mats);p=r.uniform(0,.35)
            pos={'N':(u,Z0-5,u+w,Z0-p),'S':(u,Z1+p,u+w,Z1+5),'W':(X0-5,u,X0-p,u+w),'E':(X1+p,u,X1+5,u+w)}[cote]
            c.boite(pos[0],0,pos[1],pos[2],h,pos[3],m,faces={'N':'ZxXY','S':'zxXY','W':'XzZY','E':'xzZY'}[cote]);f={'N':pos[3],'S':pos[1],'W':pos[2],'E':pos[0]}[cote];s=1 if cote in 'NW' else -1;X=cote in 'NS'
            if cor: c.pb(X,u,h-.12,f-.02*s,u+w,h+.1,f+.16*s,cor)
            c.pb(X,u,0,f,u+w,.5,f+.05*s,cor or m)
            for et in range(int((h-.6)//2.9)):
                y=et*2.9;n=max(1,int(w/2.8))
                for i in range(n):
                    x=u+w*(i+.5)/n;porte=et==0 and r.random()<.35
                    ww,y0,hh=(.98,0,2.15) if porte else (1.0,y+1.0,1.35);c.pb(X,x-ww/2-.08,y0,f,x+ww/2+.08,y0+hh+.09,f+.07*s,c.cadre);c.pb(X,x-ww/2,y0,f+.03*s,x+ww/2,y0+hh,f+.082*s,c.porteM if porte else 'ecran')
                    if not porte:
                        c.pb(X,x-.03,y0,f,x+.03,y0+hh,f+.095*s,c.cadre);c.pb(X,x-ww/2,y0+hh*.6,f,x+ww/2,y0+hh*.6+.04,f+.095*s,c.cadre);c.pb(X,x-ww/2-.12,y0-.08,f,x+ww/2+.12,y0,f+.16*s,cor or m)
                        if vol: [c.pb(X,x+g*(ww/2+.1),y0,f,x+g*(ww/2+.58),y0+hh,f+.05*s,'volet') for g in(-1,1)]
            u+=w
def medina():
    c=Carte('medina','Médina','Souk, terrasses et ruelles sous le soleil',None or 'desert',(-.55,.72,.38),(5.4,4.5,3.4),(.60,.82,1.18),(1.5,1.42,1.28),(.8,.66,.5),[-30,-32,30,32,12],1.0,['#e6d8bd',70,330],0,'vent')
    c.cadre='boisF';c.linteau='planches';c.porteM='boisF'
    c.terrain('sable',40);facades(c,['torchis','torchis2','chaux','gres'],11,5,9.5,False,'gres')
    # placette et rues dallées
    for a in((-28,-6,-10,8),(-10,-13,28,-8.6),(-10,8.6,28,13)): c.boite(a[0],-.1,a[1],a[2],.025,a[3],'dalleS',False,faces='YxXzZ')
    # souk central
    t0=trou(6.2,5.3,'N',1.3);t1=trou(-6.2,-5.2,'S',1.3)
    c.bat(-8,-7,8,7,[dict(N='O3 b6 d8.6 O13',S='O3 D8 O13',W='b2.5 O7 b11',E='O4 b7 b11',sol='dalleS',mur='chaux',plaf='planches'),dict(N='b2 v5 B8 v11 b14',S='v3 B8 v13',W='b3 d7.5 b11',E='b2.5 d6.3 b11.5',sol='terre',mur='torchis2',plaf='planches')],'torchis','terre',.9,{0:[t0],1:[t1]},corniche='gres',acces=[('W',2.2,1)])
    esc(c,6.2,5.3,'N',0,3.2,mat='gres',cote='torchis',ramp='boisF');esc(c,-6.2,-5.2,'S',3.2,6.4,mat='gres',cote='torchis',ramp='boisF')
    for x in(-3.6,3.6):
        for z in(-3,3): c.boite(x-.28,0,z-.28,x+.28,2.95,z+.28,'gres');c.boite(x-.38,0,z-.38,x+.38,.35,z+.38,'gres',False);c.boite(x-.38,2.7,z-.38,x+.38,2.95,z+.38,'gres',False)
    c.cloison('x',-8+.25,1.5,.0,3.2,3.2,'torchis2','o6',mat2='chaux')
    c.pose('etalR',-.2,-2.6,0,0);c.pose('etalB',-.6,3.2,0,180);c.pose('jarre',-7.1,-5.8);c.pose('jarre',-6.5,-6.2,0,40,True,.8);c.pose('jarre',7.1,-6.1);[c.mob('caisseP',x,z,y,r) for x,z,y,r in((-5.4,5.9,0,12),(-4.7,6.1,0,-20),(5.6,-5.7,0,5),(0,-5.4,3.2,30),(1,-5.7,3.2,0))]
    c.mob('table',-4,-3.5,3.2,8);[c.mob('chaise',x,z,3.2,r) for x,z,r in((-4,-2.6,180),(-4.5,-4.5,0),(-3.4,-4.5,20))];c.mob('table',3.6,.5,3.2,90);[c.mob('chaise',x,z,3.2,r) for x,z,r in((2.6,.5,90),(4.6,.2,-90))];c.pose('lit',-1,5,3.2,90)
    for p in((-2,2.92,0),(5.4,2.92,-4),(-5.8,2.92,4.4)): c.suspension(*p,9)
    c.suspension(-3,6.12,-3,8);c.suspension(4,6.12,3,8)
    c.pose('citerne',4.4,-3.6,6.4);c.pose('sacs',-1,-6.1,6.4);c.pose('sacs',2,6.1,6.4,180);c.mob('caisseP',-5,5,6.4,12)
    # passerelle vers le caravansérail
    c.boite(8,2.95,-1,16,3.2,1,{'Y':'planches','*':'planches'});c.rampe(8,-.97,16,-.97,3.2,'boisF');c.rampe(8,.97,16,.97,3.2,'boisF');[c.boite(12-.15,0,z-.15,12+.15,2.95,z+.15,'planches') for z in(-.8,.8)]
    # caravansérail, objectif A dans la cour
    ex='gres';c.mur('N',16,28,-8,0,3.2,ex,'chaux','O3 b7.5');c.mur('S',16,28,8,0,3.2,ex,'chaux','b3 O8.5');c.mur('W',-7.75,7.75,16,0,3.2,ex,'chaux','d1.6 O10.2');c.mur('E',-7.75,7.75,28,0,3.2,ex,'chaux','')
    for z0,z1 in((-7.75,-4.6),(4.6,7.75)):
        c.dalle(16.25,z0,27.75,z1,3.2,'terre','planches');zi=z1 if z0<0 else z0
        for x in(17,20.3,23.7,27 if z0<0 else 25.9): c.boite(x-.2,0,zi-.2,x+.2,2.95,zi+.2,'gres');c.boite(x-.28,2.65,zi-.28,x+.28,2.95,zi+.28,'gres',False)
        c.rampe(18.8,zi,27.75,zi,3.2,'boisF')
    c.dalle(16.25,-4.6,18.8,4.6,3.2,'terre','planches');[c.boite(18.6-.2,0,z-.2,18.6+.2,2.95,z+.2,'gres') for z in(-1.6,1.6)];c.rampe(18.8,-4.6,18.8,4.6,3.2,'boisF')
    c.escalier(26.95,4.5,'N',1.4,0,3.2,None,'gres','torchis');c.rampe(26.2,-.36,26.2,-4.6,3.2,'boisF');c.dalle(26.2,-4.6,27.75,-.36,3.2,'terre','planches')
    for cote,a,b,p in(('N',16,28,-8),('S',16,28,8),('E',-7.75,7.75,28)): X=cote in 'NS';sg=-1 if cote=='N' else 1;c.pb(X,a,3.2,p-sg*.25,b,4.1,p,ex,True)
    c.pb(False,-7.75,3.2,16,-1,4.1,16.25,ex,True);c.pb(False,1,3.2,16,7.75,4.1,16.25,ex,True)
    c.boite(18.9,-.1,-4.5,26,.03,4.5,'mosaique',False,faces='Y');c.site('A',22,0);c.pose('caisseG',24.6,-2.2,0,8);c.pose('caisseG',20.2,2.6,0,-6);c.mob('caisseP',24.4,-3.3,0,30);c.pose('palmier',26,-3.6,0,40);c.pose('jarre',17,-7);c.mob('baril',20.5,-6.6);c.mob('carton',23,6.6);c.pose('sacs',21.4,-5,3.2);c.pose('sacs',23,5,3.2,180)
    [c.applique(16.4,2.35,z,90,6) for z in(-6,6)];c.suspension(22,2.95,-6.2,7);c.suspension(22,2.95,6.2,7)
    # maisons
    t=trou(-15,-15.4,'N',1.3);c.bat(-26,-24,-14,-14,[dict(N='v3 b8',S='v3 D7.5',W='v5',E='d8.9 b2.5',sol='terre',mur='chaux',plaf='planches'),dict(N='v3 v8',S='B4 v9',W='b5',E='b3 v6.2',sol='terre',mur='torchis2',plaf='planches')],'chaux','terre',.9,{0:[t]},corniche='gres',acces=[('E',3.9,.9)])
    esc(c,-15,-15.4,'N',0,3.2,mat='gres',cote='chaux',ramp='boisF');c.echelle(-13.98,-19.85,'W',0,6.4);c.cloison('z',-23.75,-14.25,-20.5,0,2.95,'chaux','o6.5');c.mob('table',-23,-18,0,90);[c.mob('chaise',-22.1,-18.3,0,-90),c.mob('chaise',-23.9,-17.6,0,90),c.mob('tabouret',-18.4,-22.6)];c.pose('lit',-25,-22,3.2,0);c.pose('etagere',-19.5,-23.4);c.mob('carton',-17.5,-23.2,3.2,10);c.pose('jarre',-25.2,-15);c.suspension(-23,2.95,-19,8);c.suspension(-18,2.95,-19,8);c.suspension(-21,6.15,-19,9);c.pose('sacs',-18,-14.9,6.4,180)
    c.bat(13,-25,25,-15,[dict(N='v3 v8',S='b2.5 D6 b9.5',W='o5',E='v5',sol='dalleS',mur='chaux',plaf='planches')],'torchis2','terre',.9,corniche='gres',acces=[('S',10.9,.9)]);c.echelle(23.9,-14.98,'N',0,3.2);c.pose('comptoir',17,-22.5,0,0);c.pose('etagere',17,-24.4);c.mob('table',21.5,-18.5,0,20);c.mob('chaise',21.5,-17.4,0,190);c.mob('chaise',22.4,-19.4,0,-20);c.mob('caisseP',14,-16);c.suspension(17,2.95,-20,9);c.suspension(22,2.95,-20,8);c.pose('sacs',16,-15.9,3.2,180);c.mob('caisseP',21,-22,3.2)
    c.bat(-25,14,-13,24,[dict(N='D6 b2.5 b9.5',S='v3 v9',W='v5',E='o3 b7',sol='terre',mur='torchis2',plaf='planches')],'gres','terre',.9,corniche='torchis',acces=[('N',11.1,.9)]);c.echelle(-13.9,13.98,'S',0,3.2);c.cloison('x',-24.75,-13.25,19.5,0,2.95,'chaux','o3 o9');c.pose('etalR',-22,16,0,90);c.mob('table',-20,21.8,0,0);c.mob('chaise',-20,22.8,0,180);c.mob('chaise',-19,21,0,-30);c.pose('lit',-24,22);c.mob('baril',-14.2,22.8);c.suspension(-19,2.95,17,9);c.suspension(-19,2.95,21.6,9);c.pose('sacs',-19,14.9,3.2)
    t=trou(13.1,22,'N',1.3);c.bat(12,13,26,23,[dict(N='b3.5 D6 b11.5',S='v4 v10',W='d3 b5.5',E='v5',sol='terre',mur='chaux',plaf='planches'),dict(N='v3.5 B7 v11',S='v4 v10',W='b2.5',E='b5',sol='terre',mur='chaux',plaf='planches')],'torchis','terre',.9,{0:[t]},corniche='gres',acces=[('E',5,.9)])
    esc(c,13.1,22,'N',0,3.2,mat='gres',cote='chaux',ramp='boisF');c.echelle(26.02,18,'W',0,6.4);c.cloison('z',13.25,22.75,20,0,2.95,'chaux','o3');c.mob('table',17,17,0,45);c.mob('chaise',17.9,17.7,0,-120);c.mob('chaise',16,16.2,0,40);c.pose('etagere',23,22.4,0,180);c.mob('table',19,20.5,3.2);c.mob('chaise',19,19.5,3.2);c.mob('chaise',20,21.3,3.2,170);c.pose('canape',24.6,18,3.2,-90);[c.suspension(x,2.95,18,9) for x in(16.5,23)];c.suspension(19,6.15,18,10)
    # place de la fontaine, objectif B
    c.pose('fontaine',-20,1,0,22);c.site('B',-15.8,3.4);c.pose('etalB',-25,-3.5,0,90);c.pose('etalR',-25,6,0,90);c.pose('etalR',-14,-6.6,0,0);c.pose('palmier',-27.5,1);c.pose('palmier',-12,9.5,0,120);c.pose('caisseG',-14.2,5.6,0,12);c.pose('caisseG',-23,9.6,0,-8);c.mob('caisseP',-15.3,6.2,0,40);c.pose('banc',-20,-3.6,0,0);c.mob('baril',-22.4,9.2);c.mob('barilJ',-12.6,3)
    c.pose('voiture',9.4,-20.5,0,8);c.pose('camion',7.5,20,0,-14);c.pose('fourgon',-7,-20,0,100);[c.pose('caisseG',x,z,0,r) for x,z,r in((1,-15,10),(2.1,-15.6,-4),(-3,15.6,20),(10.5,10.4,0),(28.6,-11,0),(-28,12,0))];c.pose('caisseG',1.5,-15.3,1.25,20);c.pose('sacs',-1,-20.5);c.pose('sacs',3.2,19,0,180);c.pose('palmier',5,-27,0,70);c.pose('palmier',-10,26,0,200);c.pose('palmier',28,28);c.mob('poubelle',9.2,-6.2,0,90);c.mob('carton',9.3,5.4);c.mob('baril',14.8,10.2);c.mob('barilR',15.5,10.6)
    # toiles tendues
    for x,z,w,d,m in((-11,-4,5.6,3,'toileR'),(-11,1.6,5.6,3,'jute'),(11.6,-11,3,4,'toileB'),(2,-10.4,4.5,3,'toileR'),(-3,10.6,5,3,'toileB')):
        c.quad((x-w/2,2.95,z+d/2),(w,.15,0),(0,.12,-d),m);c.quad((x-w/2,2.94,z-d/2),(w,.15,0),(0,-.12+.0,d),m);[c.boite(x+a*w/2-.03,0,z+b*d/2-.03,x+a*w/2+.03,3,z+b*d/2+.03,'planches',False) for a in(-1,1) for b in(-1,1)]
    c.base(0,[(x,0,z) for x,z in((-3,-28),(0,-28.5),(3,-28),(-6,-28),(8,-28.5),(-9,-27),(0,-25.5),(11,-28))],0);c.base(1,[(x,0,z) for x,z in((-3,28),(0,28.5),(3,28),(-6,28.5),(6,28),(9,27),(0,25.5),(12,28))],180)
    [c.depot('munitions',*p) for p in((-7.2,-1,0),(27.2,-6.8,0),(-24.4,-14.9,0),(24.8,22,0),(6.8,-6,3.2),(-1,-29.8,0),(1,30,0))];[c.depot('soins',*p) for p in((7,2,0),(-24.2,23.2,0),(14,-24,0),(-15,-20.8,3.2),(27,6.5,3.2))];return c
def port():
    c=Carte('port','Port-Acier','Quais, hangars et conteneurs au couchant','mer',(.62,.36,-.70),(5.4,3.3,1.9),(.50,.58,.80),(1.35,1.08,.9),(.3,.3,.32),[-32,-32,32,32,14],1.12,['#b7a59a',70,420],0,'mer')
    c.cadre='acier';c.porteM='conteneurB';c.linteau=None
    c.boite(-33,-1,-33,33,0,33,'asphalte',faces='Y');c.boite(-60,-2.5,-60,-33,0,60,'asphalte',faces='Y');c.boite(-33,-2.5,-60,33,0,-33,'asphalte',faces='YX');c.boite(-33,-2.5,33,33,0,60,'asphalte',faces='YX');c.boite(32.9,-2.5,-33,33,0,33,'beton2',faces='X');c.boite(33,-9,-160,400,-2.2,160,'eau',False,faces='Y');c.boite(32.2,0,-60,33,.25,60,'beton2',False);c.boite(-32,-.1,-6.5,32,.012,-6.35,'jauneM',False,faces='Y');c.boite(28.6,-.1,-32,28.75,.012,32,'jauneM',False,faces='Y')
    for z in range(-28,32,8): c.pose('garde',32.0,z,0,90);c.pose('garde',32,z+4,0,90)
    # clôtures et hangars d'arrière-plan
    for a in((-60,-60,-34,60,8,'tole'),(-34,-52,32,-34,9,'toleB'),(-34,34,32,52,7,'tole')): c.boite(a[0],0,a[1],a[2],a[4],a[3],a[5]);
    for x in range(-28,30,9):
        for z,s in((-34,1),(34,-1)): c.boite(x,0,z-.05,x+4.5,4.4,z+.05,'conteneurJ' if s>0 else 'conteneurB',False);c.boite(x-.15,0,z-.09,x,4.6,z+.09,'acier',False);c.boite(x+4.5,0,z-.09,x+4.65,4.6,z+.09,'acier',False);c.applique(x+2.2,5.2,z+.06*s,0 if s>0 else 180,12,(1,.8,.5))
    # hangar, objectif A
    H=7.2;c.mur('N',-28,-8,-10,0,H,'tole','tole','g5 d10 g15.5');c.mur('S',-28,-8,10,0,H,'tole','tole','g10 d15.5');c.mur('E',-9.75,9.75,-8,0,H,'toleB','tole','o3 g9.5 d15');c.mur('W',-9.75,9.75,-28,0,H,'tole','tole','')
    c.boite(-27.75,-.1,-9.75,-8.25,.03,9.75,'hangarSol',False,faces='Y');c.dalle(-28,-10,-8,10,H+.2,'gravier','tole',.2,[(-20,-3,-16,3)]);[c.boite(x-.12,H-.35,-9.75,x+.12,H,9.75,'acier',False) for x in range(-25,-8,4)];[c.boite(x-.14,0,z-.14,x+.14,H,z+.14,'acier') for x in(-22,-14) for z in(-5,5)]
    for a,b,p,q in((-28,-10,-8,-9.75),(-28,9.75,-8,10),(-28,-9.75,-27.75,9.75)): c.boite(a,H+.2,b,p,H+1,q,'toleB')
    c.boite(-8.25,H+.2,-9.75,-8,H+1,5.6,'toleB');c.boite(-8.25,H+.2,6.6,-8,H+1,9.75,'toleB');c.echelle(-7.98,6.1,'W',0,H+.2)
    x0,y1=-20,H+.2;[c.boite(*b,'acier') for b in((-20.1,y1,-3.1,-20,y1+.3,3.1),(-16,y1,-3.1,-15.9,y1+.3,3.1),(-20,y1,-3.1,-16,y1+.3,-3),(-20,y1,3,-16,y1+.3,3.1))]
    for i in range(3): c.J['vitres'].append([-18,y1+.15,-2+i*2,3.9,1.9,2]);c.boite(-20,y1+.1,-3.05+i*2,-16,y1+.2,-2.95+i*2,'acier',False)
    # passerelle intérieure
    c.dalle(-27.75,-9.75,-25.2,9.75,3.4,'larmee','acier',.12);c.dalle(-25.2,7.3,-12,9.75,3.4,'larmee','acier',.12);c.rampe(-25.2,-9.75,-25.2,7.3,3.4,'jauneM');c.rampe(-25.2,7.3,-12,7.3,3.4,'jauneM');c.rampe(-12,8.8,-12,9.75,3.4,'jauneM')
    a=c.escalier(-24.45,-9.2,'S',1.3,0,3.4,None,'larmee','acier');c.dalle(-25.2,a[3],-23.75,a[3]+1.4,3.4,'larmee','acier',.12);c.rampe(-23.75,a[3],-23.75,a[3]+1.4,3.4,'jauneM');c.rampe(-25.2,a[3]+1.4,-23.75,a[3]+1.4,3.4,'jauneM')
    # ouvre la rambarde à l'arrivée de l'escalier
    c.S=[s for s in c.S if not(s[7]==2 and abs(s[0]+25.23)<.02 and s[4]==4.4 and s[5]-s[2]>15)];c.S+=[[-25.23,3.4,-9.75,-25.17,4.4,a[3],'m',2],[-25.23,3.4,a[3]+1.4,-25.17,4.4,7.3,'m',2]]
    c.site('A',-17.5,-1);c.pose('conteneurB',-12,-4.5,0,0);c.pose('caisseG',-19.6,1.8,0,10);c.pose('caisseG',-20.8,2.2,0,0);c.pose('caisseG',-20.2,2,1.25,30);c.pose('palette',-15.5,4);c.mob('caisseP',-15.5,4,.15,8);c.mob('caisseP',-15.2,3.2,.15,-20);c.pose('etagere',-20,-9.2);c.pose('etagere',-15.5,-9.2);c.mob('baril',-22.8,5);c.mob('barilR',-22.2,5.5);c.mob('barilJ',-23,6);c.pose('generateur',-10,3,0,90);c.mob('carton',-26.5,-2,3.4,20);c.mob('carton',-26.8,1,3.4,-10)
    for x in(-24,-18,-12):
        for z in(-6,6): c.neon(x,H-.35,z,90,22)
    # bureaux
    t=trou(11.2,4.9,'N',1.3);t2=None
    c.bat(10,-6,26,6,[dict(N='F4 d8 F12.5',S='F5 D9.5 W13',W='d4.2',E='W4 d9',sol='dalleG',mur='blanc'),dict(N='F4 F8 F12',S='F4.5 F8.5 F12.5',W='F5',E='d3 W8',sol='moquette',mur='blanc')],'brique','gravier',.9,{0:[t]},corniche='acier',acces=[('E',9.5,.9)]);esc(c,11.2,4.9,'N',0,3.2,mat='betonSol',cote='blanc',ramp='acier')
    c.cloison('z',-5.75,5.75,18.5,0,2.95,'blanc','o6 f9.8',mat2='bleuN');c.cloison('z',-5.75,5.75,18.5,3.2,2.95,'blanc','f3 d6.6 f9.6');c.pose('bureau',21.5,-4,0,0);c.mob('chaiseBureau',21.5,-3,0,190);c.pose('bureau',24,-4,0,0);c.mob('chaiseBureau',24.2,-3,0,170);c.pose('armoire',25.4,5.1,0,180);c.pose('distributeur',14.6,-5.2);c.pose('canape',15.5,4.9,0,180);c.mob('plante',17.6,5);c.mob('tableRonde',15.5,2.4);c.mob('chaise',14.6,2.4,0,90);c.mob('chaise',16.4,2.4,0,-90)
    [c.pose('bureau',x,-4.6,3.2,180) for x in(20.4,23)];[c.mob('chaiseBureau',x,-3.5,3.2,r) for x,r in((20.4,10),(23.1,-20))];c.mob('table',14.6,-2.6,3.2,90);[c.mob('chaise',x,z,3.2,r) for x,z,r in((13.7,-3,90),(13.7,-2,90),(15.5,-3,-90),(15.5,-2.1,-90))];c.pose('serveur',25.2,4,3.2,-90);c.pose('serveur',25.2,4.8,3.2,-90);c.mob('corbeille',19,-5.3,3.2);c.pose('etagere',21,5.4,3.2,180)
    [c.led(x,2.95,z,8) for x in(13.5,16.5,21,24) for z in(-3,2.6)];[c.led(x,6.15,z,8) for x in(13.5,16.5,21,24) for z in(-3,2.6)]
    None
    c.dalle(26,-4.3,27.6,-1.6,3.2,'larmee','acier',.12);c.escalier(26.8,3.26,'N',1.3,0,3.2,None,'larmee','acier');c.rampe(27.6,-4.3,27.6,-1.6,3.2,'jauneM');c.rampe(26,-4.3,27.6,-4.3,3.2,'jauneM');c.echelle(26.02,3.95,'W',0,6.4)
    c.pose('groupeClim',15,-2,6.4);c.pose('clim',22,-4.8,6.4);c.pose('clim',23.6,-4.8,6.4);c.pose('antenne',12,-4.5,6.4,0,True,.6);c.pose('sacs',18,5.1,6.4,180);c.pose('sacs',18,-5.1,6.4)
    # parc à conteneurs, objectif B
    c.site('B',18,17.5)
    for n,x,z,r,y in(('conteneurR',10.5,14,0,0),('conteneurV',10.5,14,0,2.6),('conteneurB',10.5,21,0,0),('conteneurJ',17,24.6,90,0),('conteneurV',24.4,24.6,90,0),('conteneurB',24.4,24.6,90,2.6),('conteneurR',26.2,14,0,0),('conteneurV',20.6,11.4,90,0),('conteneurB',-2,17,90,0),('conteneurR',-9.4,18.2,90,0),('conteneurV',-9.4,18.2,90,2.6),('conteneurJ',-20,19,0,0),('conteneurB',-23,19,0,0),('conteneurR',-21.6,19,0,2.6),('conteneurV',2,-16,0,0),('conteneurR',5,-16.6,0,0),('conteneurB',3.4,-16.2,0,2.6),('conteneurJ',-12,-19,90,0),('conteneurV',-21,-19.6,90,0),('conteneurB',-21,-19.6,90,2.6),('conteneurR',2,2,0,0)): c.pose(n,x,z,y,r)
    c.echelle(2,5.06,'N',0,2.6);c.echelle(17.55,11.4,'E',0,2.6);c.echelle(-23,22.06,'N',0,2.6);c.echelle(5,-13.54,'N',0,2.6);c.echelle(17,23.36,'S',0,2.6)
    c.pose('grue',21,-21,0,90);c.pose('conteneurB',21,-21.5,0,0);c.pose('camion',12.5,-12,0,96);c.pose('fourgon',-4.6,9.6,0,8);c.pose('voiture',28.6,-14.5,0,4);[c.pose('barriere',x,z,0,r) for x,z,r in((-3,-9,0),(6.6,-8.6,6),(3,10.6,0),(-14,14.4,0),(14,-24,20),(-4,-23,0),(7,25.5,0),(-15,25,10))];[c.pose('caisseG',x,z,0,r) for x,z,r in((15.6,20.2,14),(20.8,15,-8),(-3,-15,0),(28.8,6.8,0),(-29.8,-14,0),(-29.6,15,5))]
    [c.mob(n,x,z) for n,x,z in(('baril',16,14.4),('barilR',16.7,14.8),('barilJ',22.6,19.8),('caisseP',19.8,20.6),('caisseP',14.2,17),('poubelle',9.2,3.4),('baril',-6.6,-6),('barilR',-6.9,-6.8),('caisseP',5,9.4),('carton',6,9.6),('barilJ',-26,-13))];c.pose('sacs',0,-27);c.pose('sacs',0,27.4,0,180)
    [c.reverbere(x,z,34,(1,.78,.5),'lampadaire',r) for x,z,r in((-5,-12,90),(7.5,8.6,-90),(8,-26,0),(-6,26,180),(29,20,-90),(-30.6,0,90),(28.6,-9,-90))]
    c.base(0,[(x,0,z) for x,z in((-3,-30),(0,-30),(3,-30),(-6,-30),(6,-30),(9,-30),(-9,-29.6),(12,-30))],0);c.base(1,[(x,0,z) for x,z in((-3,30),(0,30),(3,30),(-6,30),(6,30),(9,30),(-9,29.6),(12,30))],180)
    [c.depot('munitions',*p) for p in((-26.8,8.6,0),(25.2,1.4,0),(-9,-8.8,0),(28.6,17.5,0),(-1,-31,0),(1,31,0),(12,-1.4,3.2),(-24,9,3.4))];[c.depot('soins',*p) for p in((11,-5,0),(-9,8.8,0),(29.6,-24,0),(-30,20,0),(25,-1,3.2))];return c
def montagnes():
    if 'montagnes' in ACC: return
    n,m=440,60;r=random.Random(4);ph=[r.random()*6.28 for _ in range(12)];rs=np.random.RandomState(3);G=[rs.rand(48,64) for _ in range(3)]
    def br(u,v):
        s=0;a=.5
        for g in G:
            x,y=(u%1)*g.shape[1],v%g.shape[0];i,j=int(x),int(y);fx,fy=x-i,y-j;fx=fx*fx*(3-2*fx);fy=fy*fy*(3-2*fy);q=lambda c,d:g[d%g.shape[0],c%g.shape[1]];k=(q(i,j)*(1-fx)+q(i+1,j)*fx)*(1-fy)+(q(i,j+1)*(1-fx)+q(i+1,j+1)*fx)*fy;s+=a*(1-abs(2*k-1));a*=.5;u*=2;v*=2
        return s
    P=np.zeros((n+1,m+1,3))
    for i in range(n+1):
        a=i/n*2*math.pi;h=sum(math.sin(a*f+ph[j])*w for j,(f,w) in enumerate(((2,.5),(3,.4),(5,.4),(9,.22),(13,.12))))
        for j in range(m+1): e=j/m;R=64+e*190;H=e**1.15*(66+24*h)*(.45+1.0*br(i/n,j*.32));P[i,j]=(math.cos(a)*R,H-1.3,math.sin(a)*R)
    V=P.reshape(-1,3);idx=lambda i,j:i*(m+1)+j;F=np.array([t for i in range(n) for j in range(m) for t in((idx(i,j),idx(i,j+1),idx(i+1,j+1)),(idx(i,j),idx(i+1,j+1),idx(i+1,j)))])
    N=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]);N[N[:,1]<0]*=-1;VN=np.zeros_like(V);[np.add.at(VN,F[:,k],N) for k in range(3)];VN/=np.linalg.norm(VN,axis=1,keepdims=True);VN[idx(n,0):]=VN[:m+1];VN[:m+1]=VN[idx(n,0):];fn=N/np.linalg.norm(N,axis=1,keepdims=True)
    ACC['montagnes']={}
    for mat,q in(('roche',fn[:,1]<.62),('neige',fn[:,1]>=.62)):
        f=F[q];u,inv=np.unique(f,return_inverse=True);p=V[u].astype('f4');ACC['montagnes'][mat]=dict(p=p,n=VN[u].astype('f4'),u=np.c_[p[:,0]+p[:,1]*.3,p[:,2]+p[:,1]].astype('f4')*.3,i=inv.reshape(-1).astype('u4'))
def fort():
    montagnes();c=Carte('fort','Fort-Givre','Chalet, bunker et poste radio dans la neige','neige',(.5,.42,.62),(4.2,3.6,2.9),(.56,.68,.92),(1.1,1.12,1.18),(.75,.8,.9),[-31,-32,31,32,14],.92,['#d6e0ec',45,250],0,'blizzard')
    c.cadre='planchesB';c.porteM='rondins';c.linteau='planchesB';c.terrain('neige',66);c.pose('montagnes',0,0,0,0,False)
    for a in((-3,-32,3,-9),(-3,9,3,32),(-15,-3,-11,3),(11,-3,15,3)): c.boite(a[0],-.1,a[1],a[2],.02,a[3],'neige2',False,faces='Y')
    # chalet
    t=trou(8.9,6.7,'N',1.4);R='rondins'
    c.bat(-10,-8,10,8,[dict(N='v3 W7 D11.5 v16',S='v3 D8 W13 v17',W='W4 d10.6 v13.4',E='v3 d8 W12',sol='parquet',mur=R,plaf='planchesB'),dict(N='W4 d10 W16',S='W4 W10 W16',W='W4 W11',E='W5 W11',sol='parquet',mur=R,plaf='planchesB')],R,None,0,{0:[t]});esc(c,8.9,6.7,'N',0,3.2,1.4,'parquet',R,'planchesB');c.toit2(-10,-8,10,8,6.4,3.6,'x','neige',R,1.0)
    c.S.append([-10,6.35,-8,10,6.45,8,'b',0]);c.quad((-9.75,6.38,-7.75),(19.5,0,0),(0,0,15.5),'planchesB')
    for y in(0,3.2):
        for x,z in((-10,-8),(10,-8),(-10,8),(10,8)): c.boite(x-.18,y,z-.18,x+.18,y+3.2,z+.18,'planchesB',False)
    c.boite(-10.05,0,-8.05,10.05,.55,-8,'moellon',False);c.boite(-10.05,0,8,10.05,.55,8.05,'moellon',False);c.boite(-10.05,0,-8,-10,.55,8,'moellon',False);c.boite(10,0,-8,10.05,.55,8,'moellon',False)
    # balcon nord
    c.dalle(-6,-10.4,6,-8,3.2,'planchesB','planchesB',.18);c.rampe(-6,-10.35,6,-10.35,3.2,'planchesB');c.rampe(-5.97,-10.35,-5.97,-8,3.2,'planchesB');c.rampe(5.97,-10.35,5.97,-9.6,3.2,'planchesB');[c.boite(x-.1,0,-10.3,x+.1,3.02,-10.1,'planchesB') for x in(-5.8,0,5.8)];c.echelle(6.02,-9.0,'W',0,3.2)
    # cheminée et salon
    c.boite(-10.6,0,-1.2,-9.2,10.2,1.2,'moellon');c.boite(-9.2,.0,-.55,-9.15,.9,.55,'noir',False);c.lampe(-8.8,.45,0,(1,.42,.12),7,.15);c.boite(-9.4,1.25,-1.5,-8.95,1.38,1.5,'planchesB');c.cloison('z',-7.75,7.75,2.6,0,2.95,R,'o4 O11',.16);c.cloison('x',2.7,9.75,0,3.2,2.95,R,'d3',.16);c.cloison('z',-7.75,7.75,-2,3.2,2.95,R,'d3.5 o11',.16)
    c.pose('canape',-5.4,-1.6,0,0);c.pose('canape',-4.2,2.9,0,200);c.mob('tableRonde',-6,.6);c.mob('tabouret',-7.4,1.6);c.pose('comptoir',5.6,-5.4,0,0);[c.mob('tabouret',x,-4.2) for x in(4.7,5.6,6.5)];c.mob('table',-6,5.6,0,0);[c.mob('chaise',x,z,0,r) for x,z,r in((-6.4,4.7,0),(-5.6,4.7,10),(-6.4,6.5,180),(-5.4,6.5,170))];c.pose('etagere',5.5,-7.3);c.mob('caisseP',3.4,2,0,14);c.mob('baril',3.6,7)
    for x in(-8.6,-6.2,-4): c.pose('lit',x,-6.4,3.2);c.pose('lit',x,6.4,3.2,180)
    c.mob('table',5.5,-5,3.2,90);c.mob('chaise',4.5,-5,3.2,90);c.mob('chaise',6.5,-4.6,3.2,-90);c.pose('armoire',1,7.4,3.2,180);c.pose('armoire',2,7.4,3.2,180);c.mob('carton',-.5,7.2,3.2);c.mob('carton',.2,-1,3.2,30)
    [c.suspension(x,2.95,z,10) for x,z in((-6,-4.5),(-6,4.5),(-.4,0),(6.2,-3.6),(5.6,3.6))];[c.suspension(x,6.3,z,10) for x,z in((-6,-3.6),(-6,4),(.8,0),(6,-4),(4.6,4))]
    # bunker, objectif A
    c.cadre='acier';c.porteM='vertA';c.linteau='betonSol';t=trou(-27.1,4.9,'N',1.3)
    c.bat(-29,-6,-16,6,[dict(N='B4 d8.5',S='B4 D8.5',W='',E='B3 O6.5 B10',sol='betonSol',mur='beton',plaf='beton2'),],'beton','neige2',.7,{0:[t]},acces=[('E',2,.9)],ep=.4);esc(c,-27.1,4.9,'N',0,3.2,1.3,'betonSol','beton','grisF');c.echelle(-15.98,-4,'W',0,3.2);c.site('A',-21,-.6);c.pose('caisseG',-24.4,-4.2,0,6);c.pose('caisseG',-18.2,3.8,0,-10);c.pose('etagere',-23,-5.2);c.mob('baril',-17.2,-4.8);c.mob('barilR',-18,-5);c.mob('caisseP',-19.4,4.3,0,20);c.mob('table',-23.5,4.6);c.mob('tabouret',-22.6,3.8);c.pose('sacs',-19,-5,3.2);c.pose('sacs',-19,5,3.2,180);c.pose('antenne',-24,-2,3.2,0,True,.8);[c.neon(x,2.95,z,0,10) for x in(-24,-19) for z in(-2.5,2.5)]
    # garage et poste radio, objectif B
    c.porteM='toleB';H=4.6;c.mur('N',16,29,-7,0,H,'tole','tole','g4 d9.5');c.mur('S',16,29,7,0,H,'tole','tole','d3 g8.5');c.mur('W',-6.75,6.75,16,0,H,'tole','tole','W3 g8');c.mur('E',-6.75,6.75,29,0,H,'tole','tole','d4');c.boite(16.25,-.1,-6.75,28.75,.03,6.75,'betonSol',False,faces='Y');c.dalle(16,-7,29,7,H+.2,'neige2','tole',.2);c.site('B',22,.4);[c.boite(x-.1,H-.3,-6.75,x+.1,H,6.75,'acier',False) for x in(19,22.5,26)];c.echelle(27.6,7.02,'N',0,H+.2)
    for a in((16,-7.0,29,-6.8),(16,6.8,26.9,7),(16,-6.8,16.2,6.8),(28.8,-6.8,29,6.8)): c.boite(a[0],H+.2,a[1],a[2],H+.9,a[3],'toleB')
    c.pose('camion',25.8,-1.6,0,6);c.pose('caisseG',19.4,-3.6,0,0);c.pose('caisseG',18.8,3.6,0,12);c.pose('etagere',21,6.2,0,180);c.pose('generateur',27.6,4.9,0,90);[c.mob(n,x,z) for n,x,z in(('barilJ',17,-5.8),('baril',17.7,-6),('caisseP',20.6,-3.4),('carton',21.4,5.2),('barilR',24,5.8))];[c.neon(x,H-.3,z,90,16) for x in(19.6,25) for z in(-3,3)];c.pose('sacs',22,-6.2,H+.2);c.pose('sacs',20,6.2,H+.2,180)
    # mirador
    for x,z in((-2+8,19),(-8,-19)):
        [c.boite(x+a-.12,0,z+b-.12,x+a+.12,6.6,z+b+.12,'planchesB') for a in(-1.4,1.4) for b in(-1.4,1.4)];c.dalle(x-1.6,z-1.6,x+1.6,z+1.6,4.2,'planchesB','planchesB',.16);sg=1 if z>0 else -1
        for a in((x-1.6,z-1.6,x+1.6,z-1.5),(x-1.6,z+1.5,x+1.6,z+1.6),(x-1.6,z-1.5,x-1.5,z+1.5)): c.boite(a[0],4.2,a[1],a[2],5.15,a[3],'planchesB')
        c.boite(x+1.5,4.2,z-1.5,x+1.6,5.15,z-.45,'planchesB');c.boite(x+1.5,4.2,z+.45,x+1.6,5.15,z+1.5,'planchesB');c.echelle(x+1.62,z,'W',0,4.2);c.toit2(x-1.7,z-1.7,x+1.7,z+1.7,6.6,1,'x','neige','planchesB',.4)
    # murets, bois, véhicules
    for a in((-14,-13,-6,-12.5),(6,12.5,14,13),(-14,13,-7,13.5),(8,-13.5,14,-13),(-1.4,-15,3.6,-14.5),(-4,15,1.4,15.5)): c.boite(a[0],0,a[1],a[2],1.0,a[3],'moellon');c.boite(a[0]-.05,1.0,a[1]-.05,a[2]+.05,1.09,a[3]+.05,'neige2',False)
    r=random.Random(6);n=0
    while n<74:
        a=r.random()*6.28;R=r.uniform(30,56);x,z=math.cos(a)*R,math.sin(a)*R
        if max(abs(x),abs(z))<31.5: continue
        c.pose(r.choice(['sapin','sapin2']),x,z,0,r.random()*360,False,r.uniform(.8,1.4));n+=1
    [c.pose(n,x,z,0,r) for n,x,z,r in(('sapin',-26,-22,0),('sapin2',-22,-26,50),('sapin',26,22,10),('sapin2',22,27,80),('sapin',-26,20,120),('sapin2',27,-20,200),('sapin',18,-22,0),('sapin',-18,21,40),('sapin',-12,24,0),('sapin2',13,-26,33))];c.pose('fourgon',12.6,-17.5,0,60);c.pose('voiture',-13.4,17.6,0,-30);c.pose('voiture',13,9.8,0,96);[c.pose('caisseG',x,z,0,r) for x,z,r in((-12.6,-7.4,9),(13,-7,0),(1.4,-20.5,20),(-1.8,20.6,0),(-20,-12,0),(20,12.4,14))];c.pose('sacs',-3,-24);c.pose('sacs',3,24,0,180);[c.mob(n,x,z) for n,x,z in(('caisseP',-12,-9),('baril',12.2,-8.4),('barilR',-11.4,9),('caisseP',11.4,6),('barilJ',2.6,-20.8))]
    c.rampe(-31,-32,31,-32,0,'grisF',1.6);c.rampe(-31,32,31,32,0,'grisF',1.6);c.rampe(-31,-32,-31,32,0,'grisF',1.6);c.rampe(31,-32,31,32,0,'grisF',1.6)
    [c.reverbere(x,z,30,(1,.72,.4),'lampadaire',r) for x,z,r in((-12.5,-10.5,90),(12.8,11.6,-90),(4,-27,0),(-4,27,180),(-30,10,90),(30,-10,-90))];[c.applique(x,2.6,z,r,8) for x,z,r in((0,-8.02,180),(-3.4,8.02,0))]
    c.base(0,[(x,0,z) for x,z in((-3,-30),(0,-30),(3,-30),(-6,-29.6),(6,-29.6),(9,-29),(-9,-29),(0,-27.6))],0);c.base(1,[(x,0,z) for x,z in((-3,30),(0,30),(3,30),(-6,29.6),(6,29.6),(9,29),(-9,29),(0,27.6))],180)
    [c.depot('munitions',*p) for p in((-28,-5,0),(28,-5.8,0),(9,-7,0),(-9,7,3.2),(0,-31,0),(0,31,0),(6.2,18.2,4.2))];[c.depot('soins',*p) for p in((-9,-7,0),(17,5.8,0),(-17,5,0),(9,-7,3.2),(-9,-20,4.2))];return c
def bourg():
    c=Carte('bourg','Vieux-Bourg','Place pavée, beffroi, café et hôtel au petit matin','matin',(.66,.50,.56),(5.6,4.2,2.8),(.52,.70,1.02),(1.4,1.25,1.08),(.4,.4,.32),[-30,-32,30,32,16],1.05,['#d8d4c8',60,300],0,'ville')
    c.cadre='boisF';c.porteM='volet';c.linteau='gres';c.terrain('paves',40);facades(c,['briqueR','enduitB','enduitJ','enduitR','enduitV','briqueR'],23,6.2,11.5,True,'gres')
    for a in((-27,-9.6,-10.4,7.6),(8.4,-15.6,25.6,1.6),(-25.6,12.4,-10.4,25.6),(6.4,8.4,23.6,23.6)): c.boite(a[0],-.1,a[1],a[2],.12,a[3],'trottoir',faces='YxXzZ')
    # beffroi central
    E=[dict(N='O4',S='O4',W='d4',E='d1.25',sol='damier',mur='briqueR',plaf='planches')]+[dict(N='v4',S='v4',W='v4',E='v4',sol='planches',mur='briqueR',plaf='planches') for _ in range(2)]+[dict(N='B4',S='B4',W='B4',E='B4',sol='planches',mur='briqueR',plaf='planches')]
    T={0:[trou(2.9,3.1,'N',1.2)],1:[trou(-2.9,-3.1,'S',1.2)],2:[trou(2.9,3.1,'N',1.2)]};c.bat(-4,-4,4,4,E,'briqueR','ardoise',0,T,corniche='gres')
    for i in range(3): (esc(c,2.9,3.1,'N',i*3.2,i*3.2+3.2,1.2,'planches','planches','boisF') if i%2==0 else esc(c,-2.9,-3.1,'S',i*3.2,i*3.2+3.2,1.2,'planches','planches','boisF'))
    for x in(-4,4):
        for z in(-4,4): c.boite(x-.3,0,z-.3,x+.3,13,z+.3,'gres',False)
    c.toit2(-4,-4,4,4,12.8,4.2,'x','ardoise','briqueR',.5)
    for s in(-1,1): c.boite(-.95,8.5,s*4.0,.95,8.5,s*4.1,'blancM',False);
    c.suspension(0,2.95,0,10);c.suspension(0,9.35,0,8);c.suspension(0,12.5,0,8)
    # café
    t=trou(-25.1,5,'N',1.3);c.bat(-26,-8.6,-11.4,6.6,[dict(N='W3.5 d7.5 W11.5',S='W3 D8 W12',W='',E='F3 D6.8 F11',sol='damier',mur='enduitJ',plaf='planches'),dict(N='v3 v7.5 v12',S='v3 v7.5 v12',W='',E='v3 d7 v11',sol='chevron',mur='enduitV')],'enduitB',None,0,{0:[t]},corniche='gres',y=.0);esc(c,-25.1,5,'N',0,3.2,1.3,'chevron','boisF','boisF');c.toit2(-26,-8.6,-11.4,6.6,6.4,3.4,'x','tuiles','enduitB',.5);c.quad((-25.75,6.38,-8.35),(14.1,0,0),(0,0,14.7),'plafond')
    c.dalle(-11.4,-3.4,-10,.2,3.2,'planches','planches',.16);c.rampe(-10.02,-3.4,-10.02,.2,3.2,'noir');c.rampe(-11.4,-3.38,-10,-3.38,3.2,'noir');c.rampe(-11.4,.18,-10,.18,3.2,'noir')
    c.pose('comptoir',-20.5,-5.6,0,0);c.pose('etagere',-20.5,-8,0,0);[c.mob('tabouret',x,-4.3) for x in(-21.4,-20.5,-19.6)];n=[(-21.6,.6),(-17.6,1.2),(-14.2,3.8),(-14.2,-5.4),(-19.4,4)]
    for x,z in n: c.mob('tableRonde',x,z);c.mob('chaise',x-.8,z,0,90);c.mob('chaise',x+.8,z+.1,0,-90)
    for x,z in((-8.6,-6),(-8.4,-1.6),(-8.8,3.6)): c.mob('tableRonde',x,z);c.mob('chaise',x,z-.8,0,0);c.mob('chaise',x+.1,z+.8,0,180)
    c.cloison('x',-25.75,-11.65,-2.35,3.2,2.95,'enduitV','o4 d10');c.pose('lit',-13,-7.2,3.2);c.pose('armoire',-16,-8,3.2);c.mob('table',-20,3.4,3.2);c.mob('chaise',-20,2.4,3.2);c.mob('chaise',-19.4,4.4,3.2,190);c.pose('canape',-14,5.8,3.2,180);[c.suspension(x,2.95,z,9) for x in(-22,-15) for z in(-4,3)];[c.suspension(x,6.3,z,9) for x,z in((-20,-5),(-14.5,-5),(-20,3),(-14.5,3))]
    # hôtel, objectif A au rez-de-chaussée
    c.porteM='noyer';T={0:[trou(23.2,-1.2,'N',1.3)],1:[trou(21.75,-6.06,'S',1.3)]};f=dict(N='v3 v7.5 v12',S='v3 v7.5 v11',W='v3 v7 v11',E='v4 v10',mur='enduitB')
    c.bat(9.6,-14.4,24.4,.4,[dict(N='W3.5 D7.4 W11.5',S='F3 D7.2 W11',W='F3.4 D7.4 F11.4',E='d4',sol='marbre',mur='enduitJ'),dict(f,sol='moquette2'),dict(f,sol='moquette2',mur='enduitV')],'enduitR','gravier',.9,T,corniche='gres',acces=[('E',12.4,.9)]);esc(c,23.2,-1.2,'N',0,3.2,1.3,'marbre','enduitB','noir');esc(c,21.75,-6.06,'S',3.2,6.4,1.3,'marbre','enduitB','noir');c.echelle(24.42,-2,'W',0,9.6);c.site('A',15.2,-7)
    [c.boite(x-.22,0,z-.22,x+.22,2.95,z+.22,'marbre') for x in(13.2,19.2) for z in(-10.6,-3.4)];c.pose('comptoir',20.6,-12.6,0,0);c.pose('canape',11,-1.0,0,180);c.pose('canape',15.5,-10.2,0,0);c.mob('plante',10.4,-13.6);c.mob('plante',19.2,-.4);c.mob('table',15.6,-3.6,0,0);c.mob('chaise',15.2,-4.6);c.mob('chaise',16,-2.6,0,180);c.pose('distributeur',24,-8.4,0,-90)
    for y in(3.2,6.4):
        c.cloison('x',9.85,21.6,-7,y,2.95,'enduitB','d3 d9');c.cloison('z',-14.15,-7.06,15.7,y,2.95,'enduitB','');c.cloison('z',-6.94,.15,15.7,y,2.95,'enduitB','o3.4');c.pose('lit',11.4,-13,y);c.pose('lit',17.6,-13,y);c.pose('armoire',14.6,-13.8,y);c.pose('lit',11.2,-1,y,180);c.pose('armoire',21,-13.8,y);c.mob('table',19,-8.6,y);c.mob('chaise',19,-9.6,y);c.mob('chaise',12.4,-5.2,y,40);c.pose('canape',18.2,-.6,y,180);[c.led(x,y+2.95,z,8) for x,z in((12.6,-10.6),(18.6,-10.6),(12.6,-3.4),(18.8,-3.4))]
    [c.suspension(x,2.95,z,10,(1,.85,.62)) for x in(11.6,16.2,21.4) for z in(-11,-6.6,-2.2)];c.pose('groupeClim',14,-10.5,9.6);c.pose('clim',19,-13.4,9.6);c.pose('sacs',12,-.6,9.6,180);c.pose('sacs',10.6,-7,9.6,90)
    # boulangerie et maison sud, objectif B sur la place du marché
    c.porteM='volet';c.bat(-24.6,13.4,-11.4,24.6,[dict(N='W3 D7 W10.6',S='v3 d8',W='v5',E='o4 v8.2',sol='terre',mur='enduitB',plaf='planches')],'enduitV','terre',.9,corniche='gres',acces=[('E',10.2,.9)]);c.echelle(-11.38,23.85,'W',0,3.2);c.cloison('x',-24.35,-11.65,19,0,2.95,'enduitB','o4 o10');c.pose('comptoir',-18,16.2,0,180);c.pose('etagere',-21.8,18.4,0,180);c.mob('caisseP',-13,17.8);c.mob('table',-20,22);c.mob('carton',-14,23.6);c.mob('carton',-13.4,23.4,0,30);c.pose('etagere',-22,24,0,180);[c.suspension(x,2.95,z,9) for x in(-21,-14.6) for z in(16,21.8)];c.pose('sacs',-18,14.3,3.2);c.mob('tableRonde',-20,18,3.2);c.mob('chaise',-20.8,18,3.2,90);c.mob('chaise',-19.2,18,3.2,-90)
    t=trou(8.5,21.4,'N',1.3);c.bat(7.6,9.6,22.4,22.4,[dict(N='v2.9 D5.4 v11.6',S='v3 d8.7 v12',W='v3 d5.5',E='O4 v9',sol='parquet',mur='enduitR',plaf='planches'),dict(N='v3 v7 v11.6',S='v3 v7.5 v12',W='v3',E='d4 v9',sol='parquet',mur='enduitJ')],'briqueR',None,0,{0:[t]},corniche='gres');esc(c,8.5,21.4,'N',0,3.2,1.3,'parquet','boisF','boisF');c.toit2(7.6,9.6,22.4,22.4,6.4,3.6,'x','tuiles','briqueR',.5);c.quad((7.85,6.38,9.85),(14.3,0,0),(0,0,12.3),'plafond');c.cloison('z',9.85,22.15,15,0,2.95,'enduitR','o4 o9');c.cloison('z',9.85,22.15,15,3.2,2.95,'enduitJ','d6');c.mob('table',11.8,14,0,90);[c.mob('chaise',x,z,0,r) for x,z,r in((10.9,13.6,90),(12.7,13.7,-90),(12.7,14.4,-90))];c.pose('canape',19,21.4,0,180);c.pose('armoire',21.8,16.6,0,-90);c.pose('lit',18,20.8,3.2,180);c.pose('armoire',20.5,21.8,3.2,180);c.mob('table',18.4,12,3.2);c.mob('chaise',18.4,13,3.2,180);c.pose('lit',12,20.8,3.2,180);[c.suspension(x,2.95,z,9) for x in(11.6,18.6) for z in(13.4,19)];[c.suspension(x,6.3,z,9) for x in(11.6,18.6) for z in(13.4,19)]
    c.dalle(22.4,11.6,24,15.6,3.2,'planches','planches',.16);c.rampe(24,11.6,24,15.6,3.2,'noir');c.rampe(22.4,11.62,24,11.62,3.2,'noir');c.echelle(23.2,15.62,'N',0,3.2)
    c.site('B',-4.5,15.6);c.pose('etalR',-7.4,12.2,0,0);c.pose('etalB',1.2,12.4,0,0);c.pose('etalB',-8,19.4,0,90);c.pose('etalR',2.6,18.6,0,-90);c.pose('caisseG',-2,18.8,0,10);c.mob('caisseP',-3,19,0,30);c.mob('caisseP',-6,13.6,0,0)
    c.pose('fontaine',-2,-17.5,0,10);[c.pose('banc',x,z,0,r) for x,z,r in((-6,-17.5,90),(2.2,-17.5,-90),(-2,-13,180),(28.2,5,-90))];[c.pose('arbre',x,z,0,r,True,1.0) for x,z,r in((-8,-22,0),(5,-22,100),(-27.6,-18,30),(27,14,0),(-28,9.8,70),(4.6,27,20))];[c.pose('bac',x,z,0,r) for x,z,r in((-10,-10.6,0),(7.4,-4,90),(5.6,5.6,45),(-6.6,8.6,0))]
    c.pose('voiture',-14,-13.4,0,84);c.pose('fourgon',28,-19,0,2);c.pose('voiture',27.4,24,0,10);c.pose('camion',-14.4,-20,0,20);c.pose('voiture',6.4,6.6,0,-70);[c.pose('sacs',x,z,0,r) for x,z,r in((-2,-24.5,0),(2,24.4,180),(26.8,6.2,0))];[c.pose('caisseG',x,z,0,r) for x,z,r in((26.6,3,0),(-10,28,8),(12,-20,30),(5.4,-9,0))];[c.mob(n,x,z,0 if abs(x)<8 else .12) for n,x,z in(('poubelle',-7.6,7),('poubelle',9,3),('baril',12.8,-19),('corbeille',-3.4,-13),('barilJ',25,5.6))]
    [c.reverbere(x,z,16) for x,z in((-6.4,-7),(6.6,-1.6),(-6.6,9.8),(4.4,9.6),(6,-17),(-9.4,-15.4),(-28.4,-11),(26.6,-24),(-3,27),(26.4,9))]
    c.base(0,[(x,0,z) for x,z in((-3,-30),(0,-30),(3,-30),(-6,-30),(6,-30),(9,-30),(-9,-30),(0,-27.8))],0);c.base(1,[(x,0,z) for x,z in((-3,30),(0,30),(3,30),(-6,30),(6,30),(9,30),(-12,30),(0,27.8))],180)
    [c.depot('munitions',*p) for p in((-3,-2.8,0),(23.4,-13.4,0),(-24.8,-7.8,0),(21.4,10.6,0),(0,-31,0),(0,31,0),(3,2.6,9.6))];[c.depot('soins',*p) for p in((-12.4,5.6,0),(10.4,-12.6,3.2),(8.6,10.6,3.2),(-23.6,23.6,0),(-3,2.8,6.4))];return c
def ville_nuit():
    if 'ville' in ACC: return
    r=random.Random(9);P,N,U,I=[],[],[],[]
    for k in range(150):
        a=r.random()*6.28;R=r.uniform(75,230);x,z=math.cos(a)*R,math.sin(a)*R;w,d=r.uniform(10,24),r.uniform(10,24);h=r.uniform(-60,34) if r.random()<.8 else r.uniform(20,70);y0=-110;o0=r.randint(0,15)/16
        for n,o,du,dv in(((0,0,1),(x-w/2,y0,z+d/2),(w,0,0),(0,h-y0,0)),((0,0,-1),(x+w/2,y0,z-d/2),(-w,0,0),(0,h-y0,0)),((1,0,0),(x+w/2,y0,z+d/2),(0,0,-d),(0,h-y0,0)),((-1,0,0),(x-w/2,y0,z-d/2),(0,0,d),(0,h-y0,0))):
            b=len(P);o,du,dv=map(np.array,(o,du,dv));L=np.abs(du).sum()
            for u,v in((0,0),(1,0),(1,1),(0,1)): P.append(o+du*u+dv*v);N.append(n);U.append((o0+u*round(L/1.7)/16,v*round((h-y0)/3.3)/32))
            I+=[b,b+1,b+2,b,b+2,b+3]
    ACC['ville']={'ville':dict(p=np.array(P,'f4'),n=np.array(N,'f4'),u=np.array(U,'f4'),i=np.array(I,'u4'))}
def tour():
    ville_nuit();c=Carte('tour','Tour Zénith','Bureaux vitrés et toit-terrasse, de nuit','nuit',(-.35,.75,-.55),(.8,1.0,1.5),(.11,.15,.28),(.24,.26,.38),(.07,.07,.1),[-29,-29,29,29,13],1.15,['#0d1424',60,420],0,'nuit')
    c.cadre='noir';c.porteM='grisC';c.pose('ville',0,0,0,0,False);c.boite(-29,-1,-29,29,0,29,'gravier',faces='Y')
    for a in((-29.4,-29.4,29.4,-29),(-29.4,29,29.4,29.4),(-29.4,-29,-29,29),(29,-29,29.4,29)): c.boite(a[0],-6,a[1],a[2],1.1,a[3],'betonSol');c.boite(a[0]-.05,1.1,a[1]-.05,a[2]+.05,1.18,a[3]+.05,'acier',False)
    X0,Z0,X1,Z1=-20,-16,20,16;F4=' '.join(f'F{x}' for x in(3,7,11,15));t=[trou(-18.9,-5,'S',1.5,3.8),(-7,-6,7,6)];g=lambda l:' '.join(l)
    c.bat(X0,Z0,X1,Z1,[dict(h=3.8,N=g(['F3','F7','F11','F15','D20','F25','F29','F33','F37']),S=g(['F3','F7','F11','F15','D20','F25','F29','F33','F37']),W=g(['F4','F8.5','D18.5 F23','F28']),E=g(['F4','F8.5','D16 F23','F28']),sol='dalleG',mur='blanc'),dict(h=3.4,N=g(['F3','F7','F11','F15','F20','F25','F29','F33','F37']),S=g(['F3','F7','F11','F15','F20','F25','F29','F33','F37']),W=g(['F4','F8.5','F15.6 F23','F28']),E=g(['F4','F8.5','F15.6 F23','F28']),sol='moquette',mur='blanc')],'betonSol','gravier',.9,{0:t},corniche='acier',acces=[('W',10,.9),('E',22,.9)])
    esc(c,-18.9,-5,'S',0,3.8,1.5,'marbre','grisC','acier')
    for a in((-7.05,-6,-7.05,6),(7.05,-6,7.05,6),(-7,-6.05,7,-6.05),(-7,6.05,7,6.05)): c.rampe(*a,3.8,'acier')
    None
    # grand escalier du hall
    c.S=[s for s in c.S if not(s[7]==2 and s[1]==3.8 and abs(s[2]+6.08)<.01)];c.S+=[[-7,3.8,-6.08,-1.1,4.8,-6.02,'m',2],[1.1,3.8,-6.08,7,4.8,-6.02,'m',2]];L=21*.27;c.escalier(0,-6+L,'N',2.2,0,3.8,None,'marbre','noyer')
    [c.boite(x-.3,0,z-.3,x+.3,7.0,z+.3,'marbre') for x in(-7.6,7.6) for z in(-6.6,6.6)];c.boite(-6.6,-.1,-5.8,6.6,.035,6,'marbre',False,faces='Y');c.site('A',0,3.4);c.pose('comptoir',0,-9.5,0,0);c.boite(-4,0,-12,4,3.55,-11.8,'noyer');c.boite(-1.6,1.9,-11.8,1.6,2.3,-11.74,'lampeF',False);c.pose('canape',-4.8,2.5,0,90);c.pose('canape',4.8,2.5,0,-90);c.mob('tableRonde',-3.6,2.4);c.mob('tableRonde',3.6,2.6);[c.mob('plante',x,z) for x,z in((-6.2,-5),(6.2,-5),(-6.2,5.4),(6.2,5.4),(-3.6,-12.6))]
    # salles du rez-de-chaussée
    c.cadre='acier';c.cloison('z',-15.75,-7,-9,0,3.55,'blanc','F3 d6.6');c.cloison('x',-19.75,-9,-7,0,3.55,'blanc','d3 F7');c.mob('table',-14.4,-11.5,0,0);c.mob('table',-12.9,-11.5,0,0);[c.mob('chaiseBureau',x,z,0,r) for x,z,r in((-15,-12.6,0),(-13.6,-12.6,10),(-12.2,-12.6,-8),(-15,-10.4,180),(-13.6,-10.4,170),(-12.2,-10.4,190))];c.boite(-9.13,1,-14,-9.08,2.4,-14.0,'ecran',False)
    c.cloison('z',7,15.75,9,0,3.55,'grisC','d3 ');c.cloison('x',9,19.75,7,0,3.55,'grisC','d7');[c.pose('serveur',x,z,0,r) for x,z,r in((12,9.6,0),(12.7,9.6,0),(13.4,9.6,0),(14.1,9.6,0),(12,12.6,0),(12.7,12.6,0),(13.4,12.6,0),(14.1,12.6,0),(17.6,9.6,0),(18.3,9.6,0),(17.6,12.6,0),(18.3,12.6,0))];c.site('B',15.8,14)
    c.cloison('z',7,15.75,-9,0,3.55,'orange','O4');c.cloison('x',-19.75,-9,7,0,3.55,'orange','O7',mat2='blanc');c.pose('distributeur',-19.2,14,0,90);c.pose('comptoir',-14.5,14.6,0,180);[(c.mob('tableRonde',x,z),c.mob('chaise',x-.8,z,0,90),c.mob('chaise',x+.8,z,0,-90)) for x,z in((-16.5,10.6),(-12.6,10))]
    for x in(11.4,14.6,17.8):
        for z in(-12.6,-9.6): c.pose('bureau',x,z,0,0 if z<-11 else 180);c.mob('chaiseBureau',x,z+(.95 if z<-11 else -.95),0,180 if z<-11 else 0)
    c.boite(9.6,0,-11.15,19.4,1.35,-11.05,'moquette');c.pose('armoire',19.4,-6,0,-90);c.pose('armoire',19.4,-5,0,-90);c.mob('corbeille',10,-8.4);c.mob('carton',19.2,-14.8);c.pose('canape',16,3,0,180);c.pose('canape',-14,3.4,0,0);c.mob('tableRonde',-14,5);c.mob('plante',19,5.4);c.mob('plante',-19,-6)
    [c.led(x,3.55,z,11) for x in(-16.5,-12,12,16.5) for z in(-12,-3,3.6,11)];[c.led(x,3.55,z,11) for x in(-3.5,3.5) for z in(-13.4,-8.6,10,13.6)]
    # étage
    y=3.8;c.cloison('x',-19.75,-8,8,y,3.15,'blanc','F4 d8');c.cloison('z',-15.75,-8,-10,y,3.15,'bleuN','d2.6');c.cloison('x',-19.75,-10,-8,y,3.15,'bleuN','F3 d7');c.cloison('z',-15.75,-7.4,10,y,3.15,'blanc','F3 d6.2');c.cloison('z',7.4,15.75,10,y,3.15,'blanc','F3 d6.2');c.cloison('x',10,19.75,-7.4,y,3.15,'blanc','F5');c.cloison('x',10,19.75,7.4,y,3.15,'blanc','F5')
    c.mob('table',14,-11.6,y);c.mob('table',15.5,-11.6,y);[c.mob('chaiseBureau',x,z,y,r) for x,z,r in((13.6,-12.7,0),(15.2,-12.7,0),(13.6,-10.5,180),(15.2,-10.5,170),(16.8,-11.6,-90))];c.pose('bureau',15,13,y,180);c.mob('chaiseBureau',15,14,y,0);c.pose('canape',12,8.4,y,0);c.pose('bureau',-15,-12,y,0);c.mob('chaiseBureau',-15,-11,y,180);c.pose('etagere',-15,-15.2,y);c.mob('plante',-19,-15,y);c.mob('plante',19,15,y)
    for x in(-17.4,-14.2,-11): c.pose('bureau',x,12,y,0);c.mob('chaiseBureau',x,12.95,y,180)
    [c.pose('bureau',x,z,y,90 if x<0 else -90) for x in(-10.5,12) for z in(-2,1.2)];[c.mob('chaiseBureau',x+(1 if x<0 else -1),z,y,-90 if x<0 else 90) for x in(-10.5,12) for z in(-2,1.2)];c.pose('armoire',-3,-15.4,y);c.pose('armoire',-2,-15.4,y);c.pose('distributeur',2,-15.2,y);c.pose('canape',0,14.6,y,180);c.mob('tableRonde',0,13)
    [c.led(x,6.95,z,10) for x in(-16,-12.6,12.6,16.4) for z in(-12,-3,3,11.4)];[c.led(x,6.95,z,11) for x in(-4,0,4) for z in(-12,-3,3,12)]
    # toit
    c.echelle(-20.02,-6,'E',0,7.2);c.echelle(20.02,6,'W',0,7.2);c.pose('groupeClim',-8,-8,7.2);c.pose('groupeClim',8,8,7.2,90);c.pose('groupeClim',10,-10,7.2);c.pose('citerne',-13,9,7.2);c.pose('antenne',0,0,7.2);c.boite(-5,7.2,8,-2,8.4,11,'betonSol');c.boite(4,7.2,-6,8,8.3,-4,'betonSol');[c.pose('sacs',x,z,7.2,r) for x,z,r in((0,-15,0),(0,15,180),(-19,3,90),(19,-3,-90))];[c.pose('clim',x,z,7.2,0) for x,z in((3,-12),(4.6,-12),(-14,0))];c.mob('caisseP',-4,-12,7.2,20)
    # terrasse
    for x,z,r in((-9,-21,0),(9,-21,0),(-9,21,180),(9,21,180),(-25,-10,90),(-25,8,90),(25,-8,-90),(25,10,-90)): c.pose('groupeClim' if abs(x)<10 else 'bac',x,z,0,r)
    [c.pose('caisseG',x,z,0,r) for x,z,r in((-3,-19.6,10),(4,19.4,-6),(24.4,0,0),(-24.6,-1,20),(17,-21.5,0),(-17,21.5,0))];[c.pose('sacs',x,z,0,r) for x,z,r in((0,-23.6,0),(0,23.6,180),(24,-18,30),(-24,18,210))];[c.pose('banc',x,z,0,r) for x,z,r in((-26.6,0,90),(26.6,2,-90))];[c.mob(n,x,z) for n,x,z in(('barilR',18.4,-20.6),('baril',-18.4,20.8),('poubelle',22,17.4),('poubelle',-22,-17.4),('caisseP',5.4,19.8))]
    [c.reverbere(x,z,20,(1,.8,.55),'lampadaire',r) for x,z,r in((-13,-18.6,180),(13,-18.6,180),(-13,18.6,0),(13,18.6,0),(-22.4,-13,-90),(-22.4,13,-90),(22.4,-13,90),(22.4,13,90))];[c.neon(x,1.0,z,0,0) for x,z in()]
    [c.lampe(x,z and .5,z,(.25,.6,1),6,.1) for x,z in((-28,-28),(28,-28),(-28,28),(28,28))];[c.pose('neon',0,0) for _ in()];c.lampe(0,8.2,3,(1,.7,.4),18,.1);c.lampe(-14,8.6,-4,(1,.75,.45),14,.1);c.lampe(14,8.6,4,(1,.75,.45),14,.1)
    c.base(0,[(x,0,z) for x,z in((-3,-27),(0,-27),(3,-27),(-6,-27),(6,-27),(9,-27),(-9,-27),(12,-27))],0);c.base(1,[(x,0,z) for x,z in((-3,27),(0,27),(3,27),(-6,27),(6,27),(9,27),(-9,27),(12,27))],180)
    [c.depot('munitions',*p) for p in((-10.4,-8,0),(10.4,14.8,0),(-19,8.4,0),(0,-28,0),(0,28,0),(8.4,-14.8,y),(-8.6,14.8,y),(5,0,7.2))];[c.depot('soins',*p) for p in((-19,-14.8,0),(19,1,0),(-19,1,y),(19,1,y),(-26,24,0))];return c
from cartes2 import TOUT2
from cartes3 import TOUT3
TOUT=dict(medina=medina,port=port,fort=fort,bourg=bourg,tour=tour,**TOUT2,**TOUT3)
if __name__=='__main__':
    a=sys.argv[1:];q=int(a[a.index('-q')+1]) if '-q' in a else 96;l=int(a[a.index('-l')+1]) if '-l' in a else 2048;ids=[x for x in a if x in TOUT] or list(TOUT)
    for i in ids: TOUT[i]().fabrique(l,q)
