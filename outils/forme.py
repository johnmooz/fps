"""Petite boîte à outils de modélisation (bmesh) : chanfreins, extrusions, normales pondérées, UV en mètres."""
import bpy,bmesh,math,numpy as np
from mathutils import Matrix,Vector,Euler
class Forme:
    def __init__(s,use=False): s.use=use;s.parts=[]   # (mat, verts, faces)
    def _add(s,bm,mat,T=None,lisse=42):
        if T is not None: bm.transform(T)
        bmesh.ops.recalc_face_normals(bm,faces=bm.faces);G=[f for f in bm.faces if len(f.verts)>4];bmesh.ops.triangulate(bm,faces=G);bm.verts.ensure_lookup_table();bm.verts.index_update()
        u=[bool(f.tag) for f in bm.faces] if s.use else None;s.parts.append((mat,np.array([v.co[:] for v in bm.verts]),[[v.index for v in f.verts] for f in bm.faces],lisse,u));bm.free();return s
    @staticmethod
    def T(p=(0,0,0),r=(0,0,0)): return Matrix.Translation(p)@Euler(r,'YXZ').to_matrix().to_4x4()
    def boite(s,mat,p,d,b=.01,r=(0,0,0),seg=1):
        bm=bmesh.new();bmesh.ops.create_cube(bm,size=1);bmesh.ops.scale(bm,vec=d,verts=bm.verts)
        if b:
            R=bmesh.ops.bevel(bm,geom=bm.edges[:],offset=min(b,min(d)*.45),segments=seg,affect='EDGES',profile=.5)
            for f in bm.faces: f.tag=False
            for f in R['faces']: f.tag=f.is_valid and len(f.verts)<=4
        return s._add(bm,mat,s.T(p,r))
    def cyl(s,mat,p,R,h,axe='y',n=20,b=0,R2=None,r=(0,0,0)):
        bm=bmesh.new();bmesh.ops.create_cone(bm,cap_ends=True,segments=n,radius1=R,radius2=R if R2 is None else R2,depth=h)
        if b:
            R=bmesh.ops.bevel(bm,geom=[e for e in bm.edges if len(e.link_faces)==2 and any(len(f.verts)>4 for f in e.link_faces)],offset=b,segments=1,affect='EDGES')
            for f in bm.faces: f.tag=False
            for f in R['faces']: f.tag=f.is_valid and len(f.verts)<=4
        A={'y':Euler((-math.pi/2,0,0)),'x':Euler((0,math.pi/2,0)),'z':Euler((0,0,0))}[axe].to_matrix().to_4x4();return s._add(bm,mat,s.T(p,r)@A)
    def barre(s,mat,a,b,R,n=10):
        a,b=Vector(a),Vector(b);d=b-a;bm=bmesh.new();bmesh.ops.create_cone(bm,cap_ends=True,segments=n,radius1=R,radius2=R,depth=d.length);return s._add(bm,mat,Matrix.Translation((a+b)/2)@Vector((0,0,1)).rotation_difference(d).to_matrix().to_4x4())
    def sph(s,mat,p,R,n=16,e=(1,1,1)):
        bm=bmesh.new();bmesh.ops.create_uvsphere(bm,u_segments=n,v_segments=n*2//3,radius=R);bmesh.ops.scale(bm,vec=e,verts=bm.verts);return s._add(bm,mat,s.T(p),70)
    def profil(s,mat,pts,ep,p=(0,0,0),b=.002,r=(0,0,0),plan='zy',seg=1,trous=()):
        """extrusion d'un contour 2D (dans le plan z,y par défaut) sur l'épaisseur ep (axe x)"""
        bm=bmesh.new();V=[bm.verts.new((-ep/2,y,z) if plan=='zy' else (z,y,-ep/2)) for z,y in pts];f=bm.faces.new(V);g=bmesh.ops.extrude_face_region(bm,geom=[f]);bmesh.ops.translate(bm,verts=[v for v in g['geom'] if isinstance(v,bmesh.types.BMVert)],vec=(ep,0,0) if plan=='zy' else (0,0,ep))
        bmesh.ops.recalc_face_normals(bm,faces=bm.faces)
        if b:
            R=bmesh.ops.bevel(bm,geom=[e for e in bm.edges if e.calc_face_angle(0)>.35],offset=b,segments=seg,affect='EDGES',profile=.6,clamp_overlap=True)
            for f in bm.faces: f.tag=False
            for f in R['faces']: f.tag=f.is_valid and len(f.verts)<=4
        return s._add(bm,mat,s.T(p,r))
    def fusion(s,o,T=None):
        for m,v,f,l,*u in o.parts: s.parts.append((m,v if T is None else (np.c_[v,np.ones(len(v))]@np.array(T).T)[:,:3],f,l,*u))
        return s
    def maille(s):
        """dict mat -> (pos,nrm,uv,idx) ; normales pondérées par l'aire, UV cubiques en mètres"""
        out={}
        for mat,V,F,lisse,*us in s.parts:
            us=us[0] if us else None
            N=[];Ar=[]
            for f in F:
                p=V[f];n=np.cross(p[1]-p[0],p[2]-p[0]) if len(f)==3 else np.cross(p[2]-p[0],p[3]-p[1]);a=np.linalg.norm(n);N.append(n/(a+1e-12));Ar.append(a)
            adj=[[] for _ in V]
            for i,f in enumerate(F):
                for v in f: adj[v].append(i)
            c=math.cos(math.radians(lisse))
            for i,f in enumerate(F):
                P,Q,U,I=out.setdefault(mat+'_u' if us and us[i] and mat[0]=='g' and mat[1].isupper() and mat not in('gVerre','gLaiton','gRouge') else mat,([],[],[],[]))
                n=N[i];ax=int(np.argmax(np.abs(n)));b=len(P)
                for v in f:
                    q=sum((N[j]*Ar[j] for j in adj[v] if N[j]@n>c),np.zeros(3));q=q/(np.linalg.norm(q)+1e-12);p=V[v];P.append(p);Q.append(q);U.append({0:(p[2]*(-1 if n[0]>0 else 1),p[1]),1:(p[0],-p[2]*(1 if n[1]>0 else -1)),2:(p[0]*(1 if n[2]>0 else -1),p[1])}[ax])
                I+=[b,b+1,b+2] if len(f)==3 else [b,b+1,b+2,b,b+2,b+3]
        return {m:(np.array(a,'f4'),np.array(b,'f4'),np.array(c,'f4'),np.array(d,'u4')) for m,(a,b,c,d) in out.items()}
