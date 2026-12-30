"""Badan akhir: kepala anime + kaki rapat + lengan A-pose + bobot tulang"""
import bpy; from kepala import *
def Ry(a): c,s=np.cos(a),np.sin(a); return np.array([[c,0,s],[0,1,0],[-s,0,c]])
def Rz(a): c,s=np.cos(a),np.sin(a); return np.array([[c,-s,0],[s,c,0],[0,0,1]])
def skala_kepala(X,s=.055):
    P=np.array([0,-.02,1.49]); w=smooth(1.452,1.525,X[:,2])*np.where(X[:,2]>1.45,1,0); return P+(X-P)*(1+s*w)[:,None]
def badan_akhir(ekspresi=()):
    K=bentuk_kepala(ekspresi); B=K.B
    def geser_kaki(X):
        k=np.clip((.93-X[:,2])/.93,0,1); X[:,0]-=.060*k*X[:,0]/(np.abs(X[:,0])+.018)*smooth(.93,.80,X[:,2]); return X
    B=geser_kaki(B)
    w,r=bobot(); names=[n for n in w if w[n]]; W=np.zeros((len(B),len(names)))
    for j,n in enumerate(names):
        a=np.array(w[n]); W[a[:,0].astype(int),j]=a[:,1]
    W/=np.maximum(W.sum(1,keepdims=True),1e-9); K.W=W; K.nama=names
    K.J={g[6:]:sendi(B,K.F,K.G,g) for g in set(K.G) if g.startswith('joint-')}
    # pose lengan: bahu turun 9°, siku diluruskan
    jr=[j for j,n in enumerate(names) if n.endswith('_l') and any(n.startswith(p) for p in('upperarm','lowerarm','hand','thumb','index','middle','ring','pinky'))]
    lo=[j for j in jr if not names[j].startswith('upperarm')]
    S=K.J['l-shoulder'].copy(); E=K.J['l-elbow'].copy()
    R1=Ry(np.radians(7)); R2=Rz(np.radians(26))@Ry(np.radians(-3))
    wu=W[:,jr].sum(1)[:,None]; wl=W[:,lo].sum(1)[:,None]
    P2=E+(B-E)@R2.T; Bl=B+(P2-B)*wl                                 # siku
    P1=S+(Bl-S)@R1.T; B=Bl+(P1-Bl)*wu
    for n in K.J:
        if n.startswith('l-') and any(k in n for k in('elbow','hand','finger')):
            p=K.J[n]; 
            if 'elbow' not in n: p=E+R2@(p-E)
            K.J[n]=S+R1@(p-S)
    # cermin kiri -> kanan
    m=K.mir; kiri=np.where(B[:,0]>1e-6)[0]; B[m[kiri]]=B[kiri]*[-1,1,1]
    for n in list(K.J):
        if n.startswith('l-') and 'r-'+n[2:] in K.J: K.J['r-'+n[2:]]=K.J[n]*[-1,1,1]
    im=[names.index(n[:-2]+('_r' if n.endswith('_l') else '_l')) if n.endswith(('_l','_r')) else j for j,n in enumerate(names)]
    W[m[kiri]]=W[kiri][:,im]
    dz_=B[K.ib,2].min(); B[:,2]-=dz_; assert abs(dz_)<2e-3,dz_
    K.Bk=B.copy(); B=skala_kepala(B)
    K.B=B; K.badan_muka=[K.F[i] for i in range(len(K.F)) if K.G[i]=='body' and not any(v in K.soket for v in K.F[i])]
    o=jaring_sementara(B,K.badan_muka); K.normal=o
    return K
def jaring_sementara(V,F):
    N=np.zeros_like(V)
    for f in F:
        n=np.cross(V[f[2]]-V[f[0]],V[f[3 if len(f)>3 else 1]]-V[f[1]]); N[list(f)]+=n
    return N/np.maximum(np.linalg.norm(N,axis=1)[:,None],1e-12)
def potong(V,F,f):
    """potong jaring di f(v)=0 (simpan f<=0) dengan menggeser verteks; mengembalikan V baru dan daftar muka"""
    V=V.copy(); val=f(V); ed={}
    for q in F:
        for a,b in zip(q,list(q[1:])+[q[0]]): ed[(min(a,b),max(a,b))]=1
    geser={}
    for a,b in ed:
        fa,fb=val[a],val[b]
        if (fa<0)!=(fb<0):
            t=fa/(fa-fb); v,s=(a,t) if t<.5 else (b,1-t); p=V[a]+(V[b]-V[a])*t
            if v not in geser or s<geser[v][0]: geser[v]=(s,p)
    # ulangi hingga tak ada sisi bersilangan tanpa titik di garis
    for v,(s,p) in geser.items(): V[v]=p
    val=f(V); val[list(geser)]=0
    out=[]
    for q in F:
        s=[0 if v in geser else (1 if val[v]>0 else -1) for v in q]
        if max(s)<=0 and min(s)<0: out.append(tuple(q)); continue
        if min(s)<0 and max(s)>0:
            k=[v for v,t in zip(q,s) if t<=0]
            if len(k)>=3: out.append(tuple(k))
    return V,out
def padat(V,F):
    u=np.unique(np.concatenate([list(f) for f in F])); m={v:i for i,v in enumerate(u)}; return u,V[u],[tuple(m[v] for v in f) for f in F]
