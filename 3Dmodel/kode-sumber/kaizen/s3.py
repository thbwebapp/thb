import bpy; from badan import *; from alat import *; import pickle, time
from rambut import *; import iris
from scipy.ndimage import gaussian_filter1d
D_=pickle.load(open('K.pkl','rb')); K=badan_akhir(); B=K.B
bpy.ops.wm.open_mainfile(filepath='/home/claude/kaizen/tahap2.blend'); O=bpy.data.objects
Hx=lambda n: (titik(O[n]),muka(O[n]))
Vt,Ft=Hx('tunik'); bt=pohon(Vt,Ft); bk=pohon(B,K.badan_muka)
emas=bahan('emas',(.80,.52,.17),.28,1); hitam=bahan('zirah',(.018,.019,.022),.38,.2); marun=bahan('marun',(.095,.006,.014),.72); teal=O['tunik'].data.materials[0]
def kisi(V,nu,nv,tutup_u=True,uv=None,balik=False):
    """V bentuk (nv,nu,3): baris x kolom; kembalikan V,F,uvloop"""
    F=[];U=[]; P=V.reshape(-1,3); nk=nu if tutup_u else nu-1
    for j in range(nv-1):
        for i in range(nk):
            a,b=j*nu+i,j*nu+(i+1)%nu; f=(a,b,b+nu,a+nu); c=[(i/nk,j/(nv-1)),((i+1)/nk,j/(nv-1)),((i+1)/nk,(j+1)/(nv-1)),(i/nk,(j+1)/(nv-1))]
            if uv is not None: c=[uv(x,y) for x,y in c]
            if balik: f=f[::-1]; c=c[::-1]
            F.append(f); U+=c
    return P,F,U
def tepi_loop(V,F):
    from collections import Counter
    C=Counter(frozenset(e) for f in F for e in zip(f,f[1:]+f[:1])); nb={}
    for e,c in C.items():
        if c==1: a,b=tuple(e); nb.setdefault(a,[]).append(b); nb.setdefault(b,[]).append(a)
    L=[];seen=set()
    for s in nb:
        if s in seen: continue
        p=[s]; seen.add(s)
        while True:
            n=[x for x in nb[p[-1]] if x not in seen]
            if not n: break
            p.append(n[0]); seen.add(n[0])
        L.append(p)
    return L
def ulang(P,n,tutup=True):
    Q=np.r_[P,P[:1]] if tutup else P; d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(Q,axis=0),axis=1))]; s=np.linspace(0,d[-1],n+1)[:-1] if tutup else np.linspace(0,d[-1],n); return np.stack([np.interp(s,d,Q[:,k]) for k in range(3)],1)
def pipa(P,r,m=8,tutup=True,pipih=1,luar=None):
    n=len(P); T=(np.roll(P,-1,0)-np.roll(P,1,0)) if tutup else np.gradient(P,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; V=np.zeros((n,m,3))
    for i in range(n):
        N=luar[i]-T[i]*(luar[i]@T[i]); N/=np.linalg.norm(N); S=np.cross(T[i],N)
        for j in range(m): a=2*np.pi*j/m; V[i,j]=P[i]+N*np.cos(a)*r*pipih+S*np.sin(a)*r
    F=[(i*m+j,i*m+(j+1)%m,((i+1)%n)*m+(j+1)%m,((i+1)%n)*m+j) for i in range(n if tutup else n-1) for j in range(m)]
    U=[]
    for i in range(n if tutup else n-1):
        for j in range(m): U+=[(j/m,i/n),((j+1)/m,i/n),((j+1)/m,(i+1)/n),(j/m,(i+1)/n)]
    return V.reshape(-1,3),F,U
loops=tepi_loop(Vt,Ft); LL={}
for p in loops:
    c=Vt[p].mean(0)
    if len(p)<40: continue
    LL['leher' if c[2]>1.39 and abs(c[0])<.03 else 'pinggang' if c[2]<1.1 else 'lengan_kiri' if c[0]>0 else 'lengan_kanan']=p
print({k:(len(v),Vt[v].mean(0).round(3).tolist()) for k,v in LL.items()})
Nt=jaring_sementara(Vt,Ft)
# ---- lis lubang lengan ----
for n in ('lengan_kiri','lengan_kanan'):
    p=LL[n]; P=ulang(Vt[p],56); P=np.stack([gaussian_filter1d(P[:,k],1.5,mode='wrap') for k in range(3)],1); c=P.mean(0); s=1 if c[0]>0 else -1; lu=np.array([Nt[p[np.argmin(np.linalg.norm(Vt[p]-q,axis=1))]] for q in P])+np.array([s*.5,0,0])
    jaring('lis_'+n,*pipa(P+lu*.001,.0052,8,True,.9,lu),mat=emas)
# ---- kerah ----
p=LL['leher']; P=Vt[p]; th=np.arctan2(P[:,0],-(P[:,1]+.02)); o_=np.argsort(th); th,P=th[o_],P[o_]
nk=76; a0,a1=np.radians(-8),np.radians(346); A=np.linspace(a0,a1,nk); Aw=(A+np.pi)%(2*np.pi)-np.pi
P0=np.stack([np.interp(Aw,th,P[:,k],period=2*np.pi) for k in range(3)],1); P0=np.stack([gaussian_filter1d(P0[:,k],1.2,mode='nearest') for k in range(3)],1); sa_=np.sin(Aw)**2; rd=np.stack([np.sin(Aw),-np.cos(Aw),0*Aw],1)
deg=np.degrees(A); h=np.interp(deg,[-8,4,20,60,120,180,250,320,340,346],[.040,.058,.060,.052,.052,.054,.048,.040,.034,.022]); buk=np.interp(deg,[-8,6,30,330,346],[1,.5,0,0,1])
prof=[(-.20,np.array(.0080)+.0125*sa_),(-.12,np.array(.0060)+.0045*sa_),(-.02,.0036),(.08,.0046),(.30,.0040),(.55,.0028),(.80,.0022),(.90,.0036),(.955,.0040),(1.0,.0022),(1.0,-.0010),(.95,-.0022),(.80,-.0020),(.5,-.0014),(.15,-.0010)]
R=[]
for t,off in prof:
    q=P0+rd*(off+.003-.010*t+.014*t*buk)[:,None] if np.ndim(off) else P0+rd*(off+.003-.010*t+.016*t*buk)[:,None]; q=q+np.array([0,0,1.])*(h*t-(.0060*sa_ if t<-.15 else .0018*sa_ if t<-.1 else 0))[:,None]; q[:,1]+=-.004*t; R.append(q)
R=np.array(R); V,F,U=kisi(R,nk,len(prof),False); m=len(prof)
F.append(tuple(j*nk for j in range(m))); F.append(tuple(j*nk+nk-1 for j in range(m))[::-1]); U+=[(0,j/m) for j in range(m)]+[(1,j/m) for j in range(m)][::-1]
kr=jaring('kerah',V,F,U,mat=teal); kr.data.materials.append(emas)
for q in kr.data.polygons:
    j=q.index//(nk-1); q.material_index=1 if q.index<(nk-1)*(m-1) and 6<=j<=10 else 0
Pc=[]
for q,e,sa1 in zip(P0,rd,sa_):
    c=bt.find_nearest(Vector(q+e*(.0122+.0125*sa1)+np.array([0,0,-.008-.006*sa1]))); Pc.append(np.array(c[0])+np.array(c[1])*(.0022 if np.array(c[1])@(e+np.array([0,0,1.]))>0 else -.0022))
Pc=np.array(Pc); Pc=np.stack([gaussian_filter1d(Pc[:,k],2.0,mode='nearest') for k in range(3)],1); jaring('lis_leher',*pipa(Pc[1:-1],.0044,8,False,.85,rd[1:-1]+np.array([0,0,.6])),mat=emas)
# ---- lis undakan emas di dada, lambang ----
def garis(poli,w,tinggi,bvh,depan=True,rapat=.008,tutup=False,naik=0):
    """pita emas menonjol mengikuti garis patah (x,z) yang diproyeksikan ke permukaan"""
    P=np.array(poli,float); n=len(P); d=np.diff(np.r_[P,P[:1]] if tutup else P,axis=0); d/=np.linalg.norm(d,axis=1)[:,None]; nr=np.stack([-d[:,1],d[:,0]],1); M=[]
    for i in range(n):
        if tutup: a,b=nr[i-1],nr[i]
        else: a,b=nr[max(i-1,0)],nr[min(i,len(nr)-1)]
        mm=a+b; mm/=max(mm@a,1e-6) if abs(mm@a)>1e-6 else 1; M.append(mm)
    M=np.array(M); C=[];S=[]
    ns=n if tutup else n-1
    for i in range(ns):
        k=max(1,int(np.linalg.norm(P[(i+1)%n]-P[i])/rapat))
        for t in range(k): f=t/k; C.append(P[i]*(1-f)+P[(i+1)%n]*f); S.append(M[i]*(1-f)+M[(i+1)%n]*f)
    if not tutup: C.append(P[-1]); S.append(M[-1])
    C=np.array(C);S=np.array(S); arh=Vector((0,1,0)) if depan else Vector((0,-1,0)); y0=-1 if depan else 1; V=[]
    for c,s in zip(C,S):
        for u,hh in ((-w,-.0014),(-w*.78,tinggi),(w*.78,tinggi),(w,-.0014)):
            q=c+s*u; h_=bvh.ray_cast(Vector((q[0],y0,q[1])),arh); L_=np.array(h_[0]); no=np.array(h_[1]); no=no if no@np.array(arh)<0 else -no; V.append(L_+no*(hh+naik))
    k=len(C); F=[]
    for i in range(k if tutup else k-1):
        for j in range(4): a,b=i*4+j,i*4+(j+1)%4; c,d_=((i+1)%k)*4+(j+1)%4,((i+1)%k)*4+j; F.append((a,b,c,d_) if depan else (a,b,c,d_)[::-1])
    if not tutup: F.append((0,3,2,1)); F.append(tuple((k-1)*4+j for j in range(4)))
    return np.array(V),F
def gabung(nm,bag,mat):
    V=[];F=[];k=0
    for v,f in bag: V.append(v); F+=[tuple(i+k for i in q) for q in f]; k+=len(v)
    o=jaring(nm,np.concatenate(V),F,mat=mat); aktif(o); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.normals_make_consistent(inside=False); bpy.ops.object.mode_set(mode='OBJECT'); return o
x,z=-.004,1.412; tg=[(x+.006,z-.004)]; tg.append((x,z-.030)); X=x;Z=z-.030
for i in range(5): X-=.0255; tg.append((X,Z)); Z-=.052; tg.append((X,Z))
tg.append((X-.012,Z)); tg.append((X-.012,1.10)); K.tangga=np.array(tg)
bag=[garis(tg,.0068,.0032,bt)]
def lambang(cx,cz,s,bvh,depan):
    k=1 if depan else -1; W=lambda L:[(cx+a*s*k,cz+b*s) for a,b in L]
    bel=garis(W([(0,1.25),(1.25,0),(0,-1.25),(-1.25,0)]),s*.075,.0024,bvh,depan,.006,True)
    tangga=garis(W([(-.62,-.42),(-.20,-.42),(-.20,-.04),(.20,-.04),(.20,.34),(.62,.34)]),s*.115,.0028,bvh,depan,.006)
    ttk=garis(W([(-.02,.66),(.18,.66)]),s*.085,.0026,bvh,depan,.006); return [bel,tangga,ttk]
bag+=lambang(.086,1.312,.031,bt,True); bag+=lambang(0,1.30,.062,bt,False)
gabung('hias_emas',bag,emas)
# ---- sabuk ----
S=[Hx(n) for n in ('celana','ekor_kanan','ekor_kiri','ekor_belakang','tunik')]; bs=[pohon(*q) for q in S]; na=96; A=np.linspace(0,2*np.pi,na,endpoint=False); cp=np.array([0,-.018])
def jar(b,a,z,mx=.6):
    d=np.array([np.sin(a),-np.cos(a),0]); h=b.ray_cast(Vector((cp[0]+d[0]*mx,cp[1]+d[1]*mx,z)),Vector(-d)); return mx-h[3] if h[0] and h[3]<mx else 0
zs=np.linspace(1.012,1.132,7); Rz_=np.array([[max(max(jar(b,a+da,z) for da in (-.02,0,.02)) for b in bs) for a in A] for z in zs]); Rz_=np.array([gaussian_filter1d(np.maximum(r,gaussian_filter1d(r,3,mode='wrap')),3,mode='wrap') for r in Rz_])
tt=np.linspace(0,1,23); W=[]
for t in tt:
    z=1.020+.108*t; r=np.array([np.interp(z,zs,Rz_[:,i]) for i in range(na)]); miring=.012*np.sin(A+.6)
    lap=t*3+.18*np.sin(A*1+.5); fr=lap-np.floor(lap); ulir=.0060*(1-fr)**.5*np.clip(fr*14,0,1)+.0020*np.sin(2*np.pi*(t*7+.30*np.sin(2*A+1)+.2*np.sin(5*A)))
    off=.0095+ulir; ujung=np.clip(np.minimum(t,1-t)/.05,0,1)**.5; rr=r+off*ujung-.004*(1-ujung); W.append(np.stack([cp[0]+np.sin(A)*rr,cp[1]-np.cos(A)*rr,z+miring],1))
sb=jaring('sabuk',*kisi(np.array(W),na,len(tt),True),mat=marun); bsb=pohon(titik(sb),muka(sb))
# simpul
ak=np.radians(-40); zk=1.073; dk=np.array([np.sin(ak),-np.cos(ak),0]); rk=.6-bsb.ray_cast(Vector((cp[0]+dk[0]*.6,cp[1]+dk[1]*.6,zk)),Vector(-dk))[3]; Pk=np.array([cp[0],cp[1],zk])+dk*rk; sk=np.array([np.cos(ak),np.sin(ak),0]); up=np.array([0,0,1.])
nu,nv=28,20; W=[]
for j in range(nv):                                                        # lilitan tegak menyilang
    b=2*np.pi*j/nv; e=np.array([np.cos(b)*.068,np.sin(b)*.030]); ti=np.array([-np.sin(b)*.068,np.cos(b)*.030]); 
    c=Pk+up*e[0]*1.0+dk*(e[1]+.004)+sk*.012*np.sin(b*1)*0+sk*e[0]*.22; T=up*ti[0]+dk*ti[1]+sk*ti[0]*.22; T/=np.linalg.norm(T); N=np.cross(sk,T); N/=np.linalg.norm(N); 
    if N@(c-Pk)<0: N=-N
    lb=.030+.007*np.cos(b)**2; row=[]
    for i in range(nu):
        a=2*np.pi*i/nu; xx,yy=np.cos(a),np.sin(a); gel_=.10*np.sin(4*np.pi*xx+.8*np.sin(b)) if yy>0 else 0; row.append(c+sk*lb*np.sign(xx)*abs(xx)**.75+N*.0105*(np.sign(yy)*abs(yy)**.8+gel_))
    W.append(row)
W=np.array(W); V=W.reshape(-1,3); F=[(j*nu+i,j*nu+(i+1)%nu,((j+1)%nv)*nu+(i+1)%nu,((j+1)%nv)*nu+i) for j in range(nv) for i in range(nu)]; U=[c for j in range(nv) for i in range(nu) for c in ((i/nu,j/nv),((i+1)/nu,j/nv),((i+1)/nu,(j+1)/nv),(i/nu,(j+1)/nv))]
gsm=jaring('simpul',V,F,U,mat=marun); aktif(gsm); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.normals_make_consistent(inside=False); bpy.ops.object.mode_set(mode='OBJECT')
# ekor sabuk (kain simulasi)
bz=[pohon(*Hx(n)) for n in ('celana','ekor_kanan','ekor_kiri','sabuk')]
def luar_(sx,z):          # jarak permukaan terluar dari Pk searah dk pada geser samping sx
    c=Pk+sk*sx; r=[]
    for b_ in bz:
        h=b_.ray_cast(Vector((c[0]+dk[0]*.5,c[1]+dk[1]*.5,z)),Vector(-dk)); 
        if h[0] and h[3]<.75: r.append(.5-h[3])
    return max(r) if r else -.05
def ekor_sabuk(nm,geser,miring,pj,lb0,lb1,undak,dep,fase):
    nx,ny=10,int(pj/.016); nx2,ny2=nx*2,ny*2; s2=np.linspace(0,pj,ny2+1)
    pus=lambda s: geser+miring*s+.010*np.sin(s*9+fase)*smooth(.05,.25,s)
    dasar=np.array([max(luar_(pus(s)+q,Pk[2]-.045-s) for q in (-.025,0,.025)) for s in s2]); dasar=np.maximum(dasar,gaussian_filter1d(dasar,3,mode='nearest')); dasar=gaussian_filter1d(dasar,5,mode='nearest')
    V=[];sj=[]
    for j,s in enumerate(s2):
        w=np.interp(s,[0,.04,.14,pj],[lb0,lb0*1.08,lb1,lb1*1.10])
        for i in range(nx2+1):
            u=i/nx2-.5; am=np.interp(s,[0,.03,.14,pj],[.0065,.0060,.0042,.0030]); f=am*(np.cos(u*2*np.pi*2.0+fase+s*3)+.45*np.cos(u*2*np.pi*3.4-fase*2-s*7))+.004*np.sin(s*22+fase+u*2)*smooth(.05,.2,s)
            V.append(Pk+sk*(pus(s)+u*w)+up*(-.045-s)+dk*(dasar[j]+dep+.0075+f+.012*smooth(.1,pj,s)-abs(u)*.006)); sj.append(s)
    V=np.array(V); sj=np.array(sj); hasil=[]
    for tingkat,(gx,gy) in enumerate(((nx2,ny2),(nx,ny))):
        st=1 if tingkat==0 else 2; q=np.arange((ny2+1)*(nx2+1)).reshape(ny2+1,nx2+1)[::st,::st]; idx=q.ravel(); Vv=V[idx]; ss=sj[idx]
        F=[(j*(gx+1)+i,(j+1)*(gx+1)+i,(j+1)*(gx+1)+i+1,j*(gx+1)+i+1) for i in range(gx) for j in range(gy-undak(i*st//2)*(2//st))]
        uv=np.array([((i/gx-.5)*lb1,-j/gy*pj) for j in range(gy+1) for i in range(gx+1)]); u_,Vv,F=padat(Vv,F); uv=uv[u_]; ss=ss[u_]
        o=jaring(nm+('_ringan' if tingkat else ''),Vv,F,[uv[v] for f in F for v in f],mat=marun); at=o.data.attributes.new('jatuh','FLOAT','POINT'); at.data.foreach_set('value',ss.astype(np.float32)); o.hide_render=o.hide_viewport=bool(tingkat); hasil.append(o)
    return hasil[0]
e2=ekor_sabuk('ekor_sabuk_b',-.020,-.13,.30,.040,.062,lambda i:0 if i<5 else 2,.005,.4)
e1=ekor_sabuk('ekor_sabuk_a',.012,.03,.44,.044,.070,lambda i:4 if i<3 else 2 if i<7 else 0,.014,1.9)
for o in list(O):
    for m in list(o.modifiers):
        if m.type=='COLLISION': o.modifiers.remove(m)
bpy.ops.wm.save_as_mainfile(filepath='/home/claude/kaizen/tahap3a.blend')
kamera(0)
for k,(a,c,j) in enumerate(((0,(0,0,1.12),3.4),(-35,(0,0,1.12),3.4),(180,(0,0,1.12),3.4))): kamera(a,c,j,90,.1); foto(f'cek/f{k}.png',620,760,16)
