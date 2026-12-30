"""Textures calculées (sans photo) : ballast, sol de forêt, papier peint, paille. python3 textures.py -> ../jeu/tex"""
import numpy as np,cv2
N=1024;D='../jeu/tex/';R=np.random.RandomState(5);Y,X=np.mgrid[0:N,0:N].astype('f4')
def bruit(f,s=0,o=4):
    r=np.random.RandomState(s);t=np.zeros((N,N),'f4');a=1.;q=0
    for _ in range(o): g=r.rand(f,f).astype('f4');g=np.pad(g,2,'wrap');k=N//f;b=cv2.resize(g,None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC)[2*k:2*k+N,2*k:2*k+N];t+=a*b;q+=a;a*=.5;f*=2
    return t/q
def ecrit(n,c,h,ru,force):
    gx=(np.roll(h,-1,1)-np.roll(h,1,1))*force;gy=(np.roll(h,-1,0)-np.roll(h,1,0))*force;l=np.sqrt(gx*gx+gy*gy+1);nm=np.stack([-gx/l*.5+.5,gy/l*.5+.5,np.clip(ru,0,1)],2)
    f=lambda a:cv2.resize((np.clip(a,0,1)*255).astype('u1'),(512,512),interpolation=cv2.INTER_AREA)
    cv2.imwrite(D+n+'_c.webp',f(c)[:,:,::-1],[cv2.IMWRITE_WEBP_QUALITY,88]);cv2.imwrite(D+n+'_n.webp',f(nm)[:,:,::-1],[cv2.IMWRITE_WEBP_QUALITY,88])
def cailloux(k,seed):
    r=np.random.RandomState(seed);P=(np.stack(np.meshgrid(np.arange(k),np.arange(k)),2).reshape(-1,2)+r.rand(k*k,2)*.9)*N/k;d1=np.full((N,N),1e9,'f4');d2=d1.copy();I=np.zeros((N,N),int)
    for i,(px,py) in enumerate(P):
        dx=np.abs(X-px);dx=np.minimum(dx,N-dx);dy=np.abs(Y-py);dy=np.minimum(dy,N-dy);d=np.sqrt(dx*dx+dy*dy);m=d<d1;d2=np.where(m,d1,np.minimum(d2,d));I[m]=i;d1=np.where(m,d,d1)
    return np.clip((d2-d1)/(N/k)*1.5,0,1),I,r
def ballast():
    e,I,r=cailloux(20,3);h=np.sqrt(e)*(.6+.4*r.rand(400)[I])+bruit(64,2)*.18;t=.30+.26*r.rand(400)[I];b=r.rand(400)[I];c=np.stack([t*(1+.10*b),t*(1+.02*b),t*(1-.06*b)],2)*(.35+.65*np.clip(e*3,0,1))[...,None]*(.75+.5*bruit(64,8))[...,None];ecrit('ballast',c,h,.85+.1*bruit(32,1),22)
def foret():
    h=bruit(8,4,6)*.6;c=np.stack([.20+.12*bruit(16,1),.15+.09*bruit(16,1),.09+.05*bruit(16,1)],2);v=np.clip(bruit(5,9,4)*2.6-1.05,0,1)[...,None];c=c*(1-v*.6)+np.array([.13,.20,.06])*v*.6*(.6+.8*bruit(64,3))[...,None];r=np.random.RandomState(7);c=c.astype('f4');h=h.astype('f4')
    for i in range(2600):
        x,y=r.randint(0,N,2);a=r.rand()*360;f=r.rand();L_=(int(r.uniform(12,24)),int(r.uniform(5,9))) if f<.45 else (int(r.uniform(14,34)),1);t=r.uniform(.6,1.25);co=[(.36,.21,.09),(.28,.17,.08),(.42,.30,.13),(.22,.22,.09)][r.randint(4)] if f<.45 else (.30,.21,.12);co=tuple(float(q*t) for q in co);z=float(.55+i/2600*.35)
        for ox in(-N,0,N):
            for oy in(-N,0,N):
                if -40<x+ox<N+40 and -40<y+oy<N+40: cv2.ellipse(c,(x+ox,y+oy),L_,a,0,360,co,-1,cv2.LINE_AA);cv2.ellipse(h,(x+ox,y+oy),L_,a,0,360,z,-1,cv2.LINE_AA)
    c*=(.72+.5*bruit(128,5))[...,None];ecrit('sol_foret',c,h+bruit(128,6)*.08,.9+.08*bruit(32,2),9)
def papier():
    u=(X/N*2)%1;v=(Y/N*2)%1;g=np.zeros((N,N),'f4')
    for ox,oy in((.5,.5),(0,0),(1,0),(0,1),(1,1)):
        x=(u-ox)*2;y=(v-oy)*2;r=np.hypot(x,y*.72)+1e-6;t=np.arctan2(x,-y);m=np.abs(np.cos(t*3))**.7*.34+.13;f=(r<m).astype('f4')-(r<m*.62)*.75+(r<m*.36)*.8;co=((np.abs(r-.52)<.018)&(np.abs(np.sin(t*2+.4))>.35));g=np.maximum(g,np.maximum(f,co*.8))
    g=cv2.GaussianBlur(g,(0,0),1.4);s=(np.sin(X/N*2*np.pi*64)*.5+.5)*.03;t=.74+.16*g+s+(bruit(6,3)-.5)*.18;c=np.stack([t,t*.985,t*.95],2);ecrit('papier_damas',c,g*.12+s*.4,.82-.22*g,5)
def paille():
    r=np.random.RandomState(4);c=np.full((N,N,3),(.36,.26,.10),'f4');h=np.zeros((N,N),'f4')
    for i in range(5200):
        x,y=r.randint(0,N,2);a=r.normal(0,.35);l=r.uniform(40,120);t=r.uniform(.6,1.15)*(.5+.5*i/5200);co=tuple(float(q*t) for q in(.86,.66,.30));p,q=np.array([x,y]),np.array([np.cos(a)*l,np.sin(a)*l])
        for ox in(-N,0,N):
            for oy in(-N,0,N):
                A=p+[ox,oy];B=A+q
                if max(A[0],B[0])>0 and min(A[0],B[0])<N and max(A[1],B[1])>0 and min(A[1],B[1])<N: cv2.line(c,tuple(int(z) for z in A),tuple(int(z) for z in B),co,3,cv2.LINE_AA);cv2.line(h,tuple(int(z) for z in A),tuple(int(z) for z in B),float(.3+.7*i/5200),3,cv2.LINE_AA)
    ecrit('paille',c,h,np.full((N,N),.9),4)
def detail():
    """grain fin partagé par toutes les matières : R relief x, G relief y, B taches larges, (A inutilisé)"""
    h=bruit(64,11,3)*.7+bruit(256,12,2)*.6;gx=(np.roll(h,-1,1)-np.roll(h,1,1))*2.2;gy=(np.roll(h,-1,0)-np.roll(h,1,0))*2.2;c=np.stack([gx*.5+.5,gy*.5+.5,(bruit(4,13,6)-.5)*1.7+.5],2);im=cv2.resize((np.clip(c,0,1)*255).astype('u1'),(512,512),interpolation=cv2.INTER_AREA);cv2.imwrite(D+'detail.webp',im[:,:,::-1],[cv2.IMWRITE_WEBP_QUALITY,90])
if __name__=='__main__': ballast();foret();papier();paille();detail()
