import bpy
from tubuh import *; from simpai import Topo
from scipy.sparse import coo_matrix, diags; from scipy.sparse.linalg import spsolve, splu
from scipy.interpolate import PchipInterpolator, CubicSpline
from scipy.spatial import cKDTree
RM=.0262; PM=np.array([.0300,-.1215,1.6015])          # bola mata: jari-jari, pusat (kiri, +x)
IRIS=np.array([.0332,1.6008])                          # pusat iris tampak depan (x,z)
ATAS=np.array([(15.4,1595.4),(18.4,1600.2),(24.0,1604.6),(31.5,1607.9),(39.5,1608.9),(46.4,1606.9),(51.0,1602.4)])/1000
BAWAH=np.array([(15.4,1595.4),(19.5,1592.7),(26,1591.7),(34,1591.9),(41.5,1593.9),(47.0,1597.4),(51.0,1602.4)])/1000
def lengkung(P,n):
    d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; d/=d[-1]; c=CubicSpline(d,P); t=np.linspace(0,1,400); Q=c(t); e=np.r_[0,np.cumsum(np.linalg.norm(np.diff(Q,axis=0),axis=1))]; e/=e[-1]
    s=np.linspace(0,1,n); return np.stack([np.interp(s,e,Q[:,k]) for k in range(2)],1)
def di_bola(xz,extra=0):
    x,z=xz[...,0]-PM[0],xz[...,1]-PM[2]; R=RM+extra; return PM[1]-np.sqrt(np.maximum(R*R-x*x-z*z,1e-9))
def cermin_indeks(V):
    t=cKDTree(V); d,i=t.query(V*[-1,1,1]); return i,d
class Kepala: pass
def bentuk_kepala(ekspresi=()):
    K=Kepala(); B,VT,F,FT,G,ib=bangun_tubuh(ekspresi)
    V0=ke_blender(muat()[0]); mir,dm=cermin_indeks(V0)
    body=[F[i] for i in range(len(F)) if G[i]=='body']; T=Topo(body)
    c=np.array([.0304,-.126,1.6088])
    loops={}
    def ambil(v,mulai=None):
        for n in T.nb[v]:
            p,t=T.simpul(v,n)
            if t and len(p)==28: return p
    # ===== warp umum kepala =====
    X=B.copy(); hw=smooth(1.455,1.52,X[:,2]) ; hw=np.where(np.abs(X[:,0])<.13,hw,0)
    P=np.array([0,-.02,1.49]); s=1+.065*hw[:,None]; X=P+(X-P)*s
    B=X
    # rahang & dagu lancip
    z=B[:,2]; y=B[:,1]; kep=(z>1.40)&(np.abs(B[:,0])<.13)
    kd=PchipInterpolator([1.30,1.478,1.492,1.505,1.520,1.538,1.560,1.585,1.9],[1,1,.92,.88,.92,.975,1.0,1,1])(z)
    B[:,0]*=1+(kd-1)*smooth(-.035,-.085,y)*kep
    g=lambda cx,cy,cz,sx,sy,sz: np.exp(-(((np.abs(B[:,0])-cx)/sx)**2+((B[:,1]-cy)/sy)**2+((B[:,2]-cz)/sz)**2))
    B[:,2]+=.0050*g(0,-.16,1.548,.055,.07,.015)*kep                       # mulut naik
    B[:,1]+=.0045*g(0,-.165,1.552,.024,.04,.018)*kep                      # moncong diratakan
    B[:,1]-=.0055*g(0,-.155,1.508,.020,.04,.016)*kep                      # dagu maju
    B[:,1]+=.0030*g(0,-.18,1.575,.014,.03,.012)*kep                       # ujung hidung lebih pendek
    n=smooth(1.41,1.45,z)*smooth(1.53,1.49,z)*(np.abs(B[:,0])<.1); lk=smooth(-.12,-.09,y); B[:,0]*=1-.11*n*lk
    # ===== mata =====
    rim=ambil(13379); dl=ambil(11717); 
    inner=[ambil(v) for v in (11719,11721)]; outer=[ambil(v) for v in (11695,11743,11694,11696)]
    # urutkan mulai sudut dalam, arah ke atas
    def rapi(p):
        q=B[p]; i=int(np.argmin(q[:,0])); p=p[i:]+p[:i]; 
        if B[p[7]][2]<B[p[21]][2]: p=[p[0]]+p[1:][::-1]
        return p
    rim=rapi(rim); 
    def selaras(p):        # sejajarkan indeks dengan rim lewat kedekatan
        p=rapi(p); best=min(((np.linalg.norm(B[p[k:]+p[:k]]-B[rim],axis=1).sum(),k) for k in range(28))); return p[best[1]:]+p[:best[1]]
    dl=selaras(dl); inner=[selaras(p) for p in inner]; outer=[selaras(p) for p in outer]
    io=int(np.argmax(B[rim][:,0])); 
    kurva=np.r_[lengkung(ATAS,io+1),lengkung(BAWAH,28-io+1)[1:-1][::-1]]          # 28 titik (x,z)
    ct=np.array([.0335,1.6012]); ar=kurva-ct; ar/=np.linalg.norm(ar,axis=1)[:,None]
    tujuan={}
    def pasang(p,off,ext):
        q=kurva+ar*off; 
        for v,(a,b),yy in zip(p,q,di_bola(q,ext)): tujuan[v]=np.array([a,yy,b])
    pasang(dl,-.0002,.0002); pasang(rim,.0006,.0016); pasang(inner[0],.0016,-.0006); 
    pasang(outer[0],.0022,.0021)
    # selesaikan perpindahan halus (bi-Laplacian) di daerah muka
    U=np.unique(np.concatenate(body)); 
    dibuang=set(); # bagian dalam soket: semua verteks di sisi dalam inner[0]
    st=[v for v in inner[1]]; blok=set(inner[0]); dibuang=set(st)
    while st:
        v=st.pop()
        for n_ in T.nb[v]:
            if n_ not in blok and n_ not in dibuang: dibuang.add(n_); st.append(n_)
    assert len(dibuang)<400,len(dibuang)
    K.soket=dibuang|{int(mir[v]) for v in dibuang}
    fr=[v for v in U if v not in dibuang and B[v,0]>.001 and B[v,1]<-.05 and 1.555<B[v,2]<1.67]
    dd=np.array([np.linalg.norm((B[v][[0,2]]-ct)/[.040,.040]) for v in fr]); bebas=[v for v,d in zip(fr,dd) if d<1 and v not in tujuan]
    semua=bebas+list(tujuan); 
    pagar=set()
    for v in bebas: pagar|={n_ for n_ in T.nb[v] if n_ not in dibuang}
    p2=set(pagar)
    for v in pagar: p2|={n_ for n_ in T.nb[v] if n_ not in dibuang}
    semua=list(dict.fromkeys(bebas+list(tujuan)+list(p2))); idx={v:i for i,v in enumerate(semua)}; N=len(semua)
    I=[];J=[];W=[]
    for v in semua:
        ns=[n_ for n_ in T.nb[v] if n_ in idx]
        for n_ in ns: I.append(idx[v]);J.append(idx[n_]);W.append(-1/len(ns))
        I.append(idx[v]);J.append(idx[v]);W.append(1)
    L=coo_matrix((W,(I,J)),(N,N)).tocsr(); Q=(L.T@L+1e-5*L.T@L).tocsr()+.00002*diags(np.ones(N))
    nb_=len(bebas); d=np.zeros((N,3))
    for v,t in tujuan.items(): d[idx[v]]=t-B[v]
    A=Q[:nb_][:,:nb_].tocsc(); r=-(Q[:nb_][:,nb_:]@d[nb_:]); lu=splu(A); d[:nb_]=np.stack([lu.solve(r[:,k]) for k in range(3)],1)
    for v in semua:
        B[v]+=d[idx[v]]; m=int(mir[v]); B[m]=B[v]*[-1,1,1]
    # simetri
    K.B=B; K.rim=rim; K.kurva=kurva; K.F=F;K.FT=FT;K.G=G;K.VT=VT;K.ib=ib;K.mir=mir;K.T=T;K.outer=outer;K.dl=dl
    return K
def bola_mata(sisi=1,n=28,m=14):
    """kubah depan bola mata; UV proyeksi datar terpusat iris"""
    V=[];uv=[];F=[]
    for j in range(m+1):
        th=np.radians(78)*j/m
        for i in range(n):
            a=2*np.pi*i/n; p=np.array([np.sin(th)*np.cos(a),-np.cos(th),np.sin(th)*np.sin(a)])*RM+PM; V.append(p)
    V=np.array(V); 
    for j in range(m):
        for i in range(n):
            a,b=j*n+i,j*n+(i+1)%n; F.append((a,b,b+n,a+n) if j else (a,b,b+n,a+n))
    uvp=np.stack([.5+(V[:,0]-IRIS[0])/.060,.5+(V[:,2]-IRIS[1])/.060],1)
    if sisi<0: V=V*[-1,1,1]; uvp=uvp.copy(); F=[f[::-1] for f in F]
    luv=[uvp[k] for f in F for k in f]; return V,F,luv

from mathutils.bvhtree import BVHTree; from mathutils import Vector
def pohon(V,F): return BVHTree.FromPolygons([tuple(map(float,v)) for v in V],[tuple(map(int,f)) for f in F])
def kulit_y(bvh,x,z):
    h=bvh.ray_cast(Vector((x,-.5,z)),Vector((0,1,0))); return h[0].y if h[0] else None
def pita(P,lebar_atas,lebar_bawah,tebal,N=None):
    """sapuan penampang 6 titik; P (n,3) tengah, N arah 'atas' (n,3), depan=-Y"""
    n=len(P); V=[];F=[]; dep=np.array([0,-1,0.])
    for i in range(n):
        a,b,t=lebar_atas[i],lebar_bawah[i],tebal[i]; U=N[i]
        for (h,f) in ((-b,-.8),(-b*.55,.75),(0,1.),(a*.55,.75),(a,-.8),(0,-1.0)): V.append(P[i]+U*h+dep*f*t)
    m=6
    for i in range(n-1):
        for j in range(m): F.append((i*m+j,i*m+(j+1)%m,(i+1)*m+(j+1)%m,(i+1)*m+j))
    F.append(tuple(range(m))[::-1]); F.append(tuple((n-1)*m+j for j in range(m))); return np.array(V),F
def bulu_mata(K,sisi=1,n=36):
    out=[]
    A=lengkung(ATAS,n); t=np.linspace(0,1,n); d=np.gradient(A,axis=0); d/=np.linalg.norm(d,axis=1)[:,None]; nr=np.stack([-d[:,1],d[:,0]],1)
    # sayap di sudut luar
    ek=6; e=A[-1]+np.array([[.0008*k,.00016*k+.00002*k*k] for k in range(1,ek+1)]); A2=np.r_[A,e]; nr2=np.r_[nr,np.repeat([[ -.35,.94]],ek,0)]; tt=np.linspace(0,1,n+ek)
    w=np.interp(tt,[0,.08,.35,.65,.82,1],[.0004,.0012,.0020,.0025,.0025,.0001]); wb=np.interp(tt,[0,.1,.8,1],[.0002,.0007,.0008,.0001]); tb=np.interp(tt,[0,.2,.8,1],[.0004,.0011,.0014,.0002])
    q=A2+nr2*.0006; y=di_bola(q,.0024); y[n:]=y[n-1]+np.arange(1,ek+1)*.0007
    P=np.stack([q[:,0],y,q[:,1]],1); N=np.stack([nr2[:,0],np.zeros(len(P))+.12,nr2[:,1]],1); out.append(pita(P,w,wb,tb,N))
    Bw=lengkung(BAWAH,n)[12:-1]; m=len(Bw); d=np.gradient(Bw,axis=0); d/=np.linalg.norm(d,axis=1)[:,None]; nr=np.stack([-d[:,1],d[:,0]],1); tt=np.linspace(0,1,m); w=np.interp(tt,[0,.6,1],[.0001,.0004,.0005])
    P=np.stack([Bw[:,0],di_bola(Bw,.0018),Bw[:,1]],1)-np.stack([nr[:,0],0*nr[:,0],nr[:,1]],1)*.0006; out.append(pita(P,w,w,w*.6,np.stack([nr[:,0],0*nr[:,0],nr[:,1]],1)))
    V=[];F=[];k=0
    for v,f in out: V.append(v);F+= [tuple(i+k for i in g) for g in f]; k+=len(v)
    V=np.concatenate(V)
    if sisi<0: V=V*[-1,1,1]; F=[f[::-1] for f in F]
    return V,F
def alis(K,bvh,sisi=1,takik=False,n=34):
    C=np.array([(10.0,1613.8),(20,1617.2),(33,1621.8),(43.5,1624.4),(52,1622.4),(61,1616.0)])/1000; A=lengkung(C,n); t=np.linspace(0,1,n)
    d=np.gradient(A,axis=0); d/=np.linalg.norm(d,axis=1)[:,None]; nr=np.stack([-d[:,1],d[:,0]],1)
    a=np.interp(t,[0,.05,.3,.62,.85,1],[.0024,.0048,.0047,.0038,.0022,.0001]); b=np.interp(t,[0,.05,.3,.62,.85,1],[.0022,.0044,.0040,.0026,.0015,.0001])
    pot=[(0,n)]
    if takik: i=int(n*.60); pot=[(0,i),(i+2,n)]
    V=[];F=[];k=0
    for i0,i1 in pot:
        P=[]; 
        for q in A[i0:i1]: P.append((q[0],kulit_y(bvh,q[0],q[1])-.0002,q[1]))
        aa,bb=a[i0:i1].copy(),b[i0:i1].copy(); tb=np.full(i1-i0,.0013); tb[-1]*=.3; tb[0]*=.5
        N=[]
        for (x,y,z),m in zip(P,nr[i0:i1]):
            y2=kulit_y(bvh,x+m[0]*.003,z+m[1]*.003); y1=kulit_y(bvh,x-m[0]*.003,z-m[1]*.003); N.append((m[0],(y2-y1)/.006,m[1]))
        v,f=pita(np.array(P),aa,bb,tb,np.array(N)); V.append(v); F+=[tuple(i+k for i in g) for g in f]; k+=len(v)
    V=np.concatenate(V)
    if sisi<0: V=V*[-1,1,1]; F=[f[::-1] for f in F]
    return V,F
