"""UV atlas + bagian badan terpisah + tekstur PBR"""
import bpy, pickle, sys, time, cv2; from badan import *; from alat import *; from rambut import *; from PIL import Image
from scipy.ndimage import gaussian_filter, gaussian_filter1d, distance_transform_edt as jarak
DATA=D; T0=time.time(); K=badan_akhir(); bpy.ops.wm.open_mainfile(filepath='/home/claude/kaizen/tahap4.blend'); O=bpy.data.objects; TK='/home/claude/kaizen/tekstur/'
def uv_ambil(o): a=np.zeros(len(o.data.loops)*2,np.float32); o.data.uv_layers[0].data.foreach_get('uv',a); return a.reshape(-1,2).astype(float)
def uv_pasang(o,u): o.data.uv_layers[0].data.foreach_set('uv',np.asarray(u,np.float32).ravel()); o.data.update()
def tempat(o,x0,y0,x1,y1,rasio=False,src=None):
    u=uv_ambil(o); a,b=(u.min(0),u.max(0)) if src is None else src; s=np.array([x1-x0,y1-y0])/(b-a)
    if rasio: s[:]=s.min()
    uv_pasang(o,(u-a)*s+[x0,y0]); return a,b
# ---------------- bagian badan terpisah ----------------
B,Bk=K.B,K.Bk; VT=K.VT; muka_ft={}
fi=[i for i in range(len(K.F)) if K.G[i]=='body' and not any(v in K.soket for v in K.F[i])]
E_,H_=K.J['l-elbow'],K.J['l-hand']; ax=(H_-E_)/np.linalg.norm(H_-E_); pj=np.linalg.norm(H_-E_)
def bagian(f):
    c=B[K.F[f]].mean(0); a=abs(c[0]); m=np.array([a,c[1],c[2]])
    if c[2]-.44*np.clip(c[1]+.02,-.1,.1)>1.452 and a<.13: return 'kepala'
    if a+.16*(c[2]-1.40)>.163 and c[2]>.80: return ('tangan' if (m-E_)@ax/pj>.86 else 'lengan')+('_kiri' if c[0]>0 else '_kanan')
    if c[2]<.90: return None if c[2]<.10 else ('tungkai_kiri' if c[0]>0 else 'tungkai_kanan')
    return 'badan'
bg={}
for f in fi:
    n=bagian(f)
    if n: bg.setdefault(n,[]).append(f)
bpy.data.objects.remove(O['badan']); print({k:len(v) for k,v in bg.items()})
def uvk(p):          # UV kepala: petak 3:4 tersendiri
    x,y=p
    if x<.17 and .5<y<.68: x,y=1.012+(x-.01)*.85,.25+(y-.54)
    elif x>.70 and y<.142: x,y=1.012+(x-.755)*.75,.62+(y-.01)*.75
    elif x<.55: x,y=1.008+(x-.27)*.60,.42+(y-.87)*.60
    return (x-.637)/.51,(y-.165)/.68
N0=K.normal; O_badan={}
for n,fs in bg.items():
    P=B.copy()
    if n in('badan','tungkai_kiri','tungkai_kanan'): P=P-N0*(.005*smooth(1.42,1.36,P[:,2]))[:,None]
    if n=='badan': w_=smooth(-.06,-.02,P[:,1]); w_=np.maximum(w_,smooth(.05,.09,np.abs(P[:,0])))*smooth(1.33,1.37,P[:,2]); P=P-N0*(.0065*w_)[:,None]
    if 'tungkai' in n:          # kaki di dalam celana dirampingkan supaya tidak menembus saat menekuk
        sg_=1 if 'kiri' in n else -1; zz=P[:,2]; cxy=np.stack([np.interp(zz,[K.J['l-ankle'][2],K.J['l-knee'][2],K.J['l-upper-leg'][2]],[K.J[q_][k_] for q_ in('l-ankle','l-knee','l-upper-leg')])*(sg_ if k_==0 else 1) for k_ in(0,1)],1); P[:,:2]=cxy+(P[:,:2]-cxy)*(1-.38*smooth(.90,.72,zz))[:,None]
    u_,V,F=padat(P,[K.F[f] for f in fs]); uv=[(uvk(VT[t]) if n=='kepala' else tuple(VT[t])) for f in fs for t in K.FT[f]]
    o=jaring(n,V,F,uv); O_badan[n]=o; o.data.attributes.new('asal','INT','POINT').data.foreach_set('value',u_.astype(np.int32)); grup(o,K.W[u_],K.nama)
    o.data.normals_split_custom_set_from_vertices([tuple(N0[v]) for v in u_]) if 0 else None
# ---------------- susun atlas ----------------
def pasangan(n): return [O[n]]+([O[n+'_ringan']] if n+'_ringan' in O else [])
def susun(daftar,skala):
    for n,(x,y) in daftar.items():
        ob=pasangan(n); u=uv_ambil(ob[0]); a=u.min(0)
        for o in ob: uv_pasang(o,(uv_ambil(o)-a)*skala+[x,y])
u=uv_ambil(O['kerah']); uv_pasang(O['kerah'],u*[.52,.115])
ln={n:np.ptp(uv_ambil(O[n]),axis=0) for n in('ekor_belakang','ekor_kiri','ekor_kanan','kerah','ekor_sabuk_a','ekor_sabuk_b')}; print({k:v.round(3).tolist() for k,v in ln.items()})
SE=1/1.10; g=.012
susun({'ekor_belakang':(g,1-g-ln['ekor_belakang'][1]*SE),'ekor_kiri':(2*g+ln['ekor_belakang'][0]*SE,1-g-ln['ekor_kiri'][1]*SE),'ekor_kanan':(g,g),'kerah':(3*g+ln['ekor_kanan'][0]*SE,.10)},SE)
print('atlas ekor maks',max(uv_ambil(O[n]).max() for n in('ekor_belakang','ekor_kiri','ekor_kanan','kerah')))
SS=1/.98; uv_pasang(O['sabuk'],uv_ambil(O['sabuk'])*[.94,.135]); uv_pasang(O['simpul'],uv_ambil(O['simpul'])*[.09,.30]); susun({'sabuk':(g,.84),'simpul':(.30,.10),'ekor_sabuk_a':(g,.36),'ekor_sabuk_b':(.16,.36)},SS)
for s in('kiri','kanan'):
    tempat(O['sepatu_'+s],.01,.01,.62,.99); tempat(O['gelang_'+s],.64,.79,.99,.99); tempat(O['sol_'+s],.64,.01,.99,.76,src=(np.zeros(2),np.ones(2)))
for n in('hias_emas','lis_lengan_kiri','lis_lengan_kanan','lis_leher','cincin_rambut','bulu_mata_kiri','bulu_mata_kanan','alis_kiri','alis_kanan'):
    o=O[n]
    if not o.data.uv_layers: o.data.uv_layers.new(name='UVMap')
    aktif(o); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.smart_project(angle_limit=1.15,island_margin=.01); bpy.ops.object.mode_set(mode='OBJECT')
# ---------------- pelukis ----------------
def raster(ob,W,H,extra=None):
    """posisi & normal per teksel; extra = {nama: (n_vert,k)} per objek"""
    P=np.zeros((H,W,3),np.float32); M=np.zeros((H,W),np.uint8); ID=np.full((H,W),-1,np.int16); X=None; Nn=np.zeros((H,W,3),np.float32)
    for k,o in enumerate(ob):
        me=o.data; me.calc_loop_triangles(); t=np.zeros(len(me.loop_triangles)*3,np.int32); me.loop_triangles.foreach_get('loops',t); lv=np.zeros(len(me.loops),np.int32); me.loops.foreach_get('vertex_index',lv); V=titik(o); uv=uv_ambil(o)*[W,H]; nv=np.zeros(len(V)*3,np.float32); me.vertices.foreach_get('normal',nv); nv=nv.reshape(-1,3)
        ex=extra(o) if extra else None
        if ex is not None and X is None: X=np.zeros((H,W,ex.shape[1]),np.float32)
        for tr in t.reshape(-1,3):
            q=uv[tr]; a=np.floor(q.min(0)-1).astype(int); b=np.ceil(q.max(0)+1).astype(int); a=np.maximum(a,0); b=np.minimum(b,[W-1,H-1])
            if (b<a).any(): continue
            xs,ys=np.meshgrid(np.arange(a[0],b[0]+1)+.5,np.arange(a[1],b[1]+1)+.5); d=(q[1,0]-q[0,0])*(q[2,1]-q[0,1])-(q[2,0]-q[0,0])*(q[1,1]-q[0,1])
            if abs(d)<1e-9: continue
            w1=((xs-q[0,0])*(q[2,1]-q[0,1])-(q[2,0]-q[0,0])*(ys-q[0,1]))/d; w2=((q[1,0]-q[0,0])*(ys-q[0,1])-(xs-q[0,0])*(q[1,1]-q[0,1]))/d; w0=1-w1-w2; e=-.02
            ok=(w0>=e)&(w1>=e)&(w2>=e)
            if not ok.any(): continue
            yy=(H-1-(ys-.5)).astype(int)[ok]; xx=(xs-.5).astype(int)[ok]; w=np.stack([w0[ok],w1[ok],w2[ok]],1); vi=lv[tr]; P[yy,xx]=w@V[vi]; Nn[yy,xx]=w@nv[vi]; M[yy,xx]=1; ID[yy,xx]=k
            if ex is not None: X[yy,xx]=w@ex[vi]
    return P,Nn,M.astype(bool),ID,X
def derau(W,H,s,seed): r=np.random.default_rng(seed).normal(size=(H,W)).astype(np.float32); r=gaussian_filter(r,s,mode='wrap'); return r/r.std()
def normal_dari(h,mpx,kuat=1):
    gy,gx=np.gradient(h); n=np.stack([-gx/mpx*kuat,gy/mpx*kuat,np.ones_like(h)],-1); n/=np.linalg.norm(n,axis=-1,keepdims=True); return n*.5+.5
def isi_tepi(C,M,n=10):
    """lebarkan warna ke luar pulau UV"""
    idx=jarak(~M,return_distances=False,return_indices=True); return C[idx[0],idx[1]]
def simpan(n,C,M=None,data=False):
    if M is not None: C=isi_tepi(C,M)
    Image.fromarray((np.clip(C,0,1)*255+.5).astype(np.uint8)).save(TK+n+'.png')
rgb=lambda h: np.array([int(h[i:i+2],16) for i in(1,3,5)],np.float32)/255
mixc=lambda C,c,a: C*(1-a[...,None])+np.asarray(c,np.float32)*a[...,None]
EMAS=rgb('#d9a441')
def hasil(n,C,R,Mt,H,mpx,M,kuat=1,emis=None):
    simpan(n+'_warna',C,M); simpan(n+'_orm',np.stack([np.ones_like(R),R,Mt],-1),M); simpan(n+'_normal',normal_dari(H,mpx,kuat)); 
    if emis is not None: simpan(n+'_pijar',emis,M)
    np.save(TK+n+'_mask.npy',M); print(n,round(time.time()-T0,1))
def tenun(W,H): y,x=np.mgrid[0:H,0:W]; return ((x//2+y//2)%2).astype(np.float32)-.5
def undak(u,v,a,n=4): c=np.floor(v/a)-np.floor(u/a); return np.mod(c,n)
# ---- tunik ----
N=2048; lo=O['tunik_ringan']; P,Nn,M,ID,_=raster([lo],N,N); mpx=np.sqrt(sum(p.area for p in lo.data.polygons)/max(M.sum(),1)); x,y,z=P[...,0],P[...,1],P[...,2]; print('tunik mm/px',mpx*1000)
xx_,zz_=-.004,1.412; tg=[(xx_+.006,zz_+.004),(xx_,zz_-.030)]; X_,Z_=xx_,zz_-.030
for i in range(5): X_-=.0255; tg.append((X_,Z_)); Z_-=.052; tg.append((X_,Z_))
tg+=[(X_-.012,Z_),(X_-.012,1.05)]; tg=np.array(tg)
def jarak_garis(px,pz,poli):
    d=np.full(px.shape,9.,np.float32)
    for a,b in zip(poli[:-1],poli[1:]): ab=b-a; t=np.clip(((px-a[0])*ab[0]+(pz-a[1])*ab[1])/max(ab@ab,1e-12),0,1); d=np.minimum(d,np.hypot(px-a[0]-t*ab[0],pz-a[1]-t*ab[1]))
    return d
dep=(Nn[...,1]<.25)&(y<.02); xt=np.interp(-z,-tg[:,1],tg[:,0]); atas=np.where(dep,x>xt,True); dT=jarak_garis(x,z,tg); dT=np.where(dep,dT,9)
pu=np.arctan2(x,-(y+.01))*.15; nz=derau(N,N,40,1); nf=derau(N,N,1.1,2); C=np.zeros((N,N,3),np.float32)+rgb('#0f4a50'); C*=(1+.05*nz)[...,None]; C*=(1+.025*nf)[...,None]
pol=undak(pu,z,.0085,6); br=(pol==0)|((pol==2)&(np.mod(np.floor(pu/.0085),2)==0)); br=gaussian_filter(br.astype(np.float32),.7)*(atas&M); C=mixc(C,rgb('#1a6a6e'),br*.42); R=.80-.20*br+.03*nz; Mt=np.zeros((N,N),np.float32); Hh=.000028*nf+.00004*tenun(N,N)+.00009*br
# bayangan lapis penutup + benang emas sejajar undakan
byg=smooth(.022,.004,dT)*(~atas); C*=(1-.55*byg)[...,None]; Hh=Hh-.0012*byg
tg2=tg[2:-1]+[.0165,.0165]; d2=jarak_garis(x,z,tg2); l2=np.zeros_like(d2); C=mixc(C,EMAS,l2); R=R*(1-l2)+.32*l2; Mt=np.maximum(Mt,l2); Hh+=.0004*l2
ts=jarak(M)*mpx; jh=smooth(.0052,.0042,ts)*smooth(.0030,.0036,ts)*0; ln_=smooth(.0016,.0006,ts); C*=(1-.35*ln_)[...,None]; Hh-=.0004*ln_
hasil('tunik',C,R,Mt,Hh,mpx,M)
# ---- ekor tunik + kerah ----
ob=[O[n+'_ringan'] for n in('ekor_belakang','ekor_kiri','ekor_kanan')]+[O['kerah']]; P,Nn,M,ID,_=raster(ob,N,N); mpx=1.10/N; yy,xx=np.mgrid[0:N,0:N].astype(np.float32); U_,V_=xx*mpx,(N-1-yy)*mpx
nz=derau(N,N,40,3); nf=derau(N,N,1.1,4); C=np.zeros((N,N,3),np.float32)+rgb('#0f4a50'); C*=(1+.05*nz)[...,None]*(1+.025*nf)[...,None]; D=np.zeros((N,N),np.float32)
for k in range(3): m=ID==k; D+=jarak(m)*mpx*m
z=P[...,2]; pol=undak(U_,V_,.0085,6); br=((pol==0)|((pol==2)&(np.mod(np.floor(U_/.0085),2)==0))).astype(np.float32); br=gaussian_filter(br,.7)*smooth(.95,.72,z)*(ID<3)*smooth(.022,.024,D); C=mixc(C,rgb('#1a6a6e'),br*.45); C=C*(1-.10*smooth(.9,.6,z)*(ID<3))[...,None]
gd=(smooth(.0050,.0056,D)*smooth(.0145,.0139,D)+smooth(.0185,.0190,D)*smooth(.0208,.0203,D))*(ID<3); m=ID==3; vk=np.where(m,(uv:=0) or 0,0)
ku=uv_ambil(O['kerah']); kv=((N-1-yy+.5)/N-ku[:,1].min())/np.ptp(ku[:,1]); kj=kv*15; gk=m*(smooth(5.6,5.8,kj)*smooth(11.2,11.0,kj)+smooth(2.6,2.7,kj)*smooth(3.15,3.05,kj)); gd=np.clip(np.where(m,gk,gd),0,1).astype(np.float32)
ben=.5+.5*np.sin((U_+V_)*2*np.pi/.0011); C=mixc(C,EMAS*(.90+.10*ben[...,None]),gd); R=(.80-.20*br+.03*nz)*(1-gd)+(.34+.06*ben)*gd; Mt=gd*.95; Hh=(.000028*nf+.00004*tenun(N,N))*(1-.9*gd)+.00009*br+.0006*gaussian_filter(gd,1.0)+.00003*ben*gd; hasil('ekor',C,R,Mt,Hh,mpx,M)
# ---- celana ----
lo=O['celana_ringan']; P,Nn,M,ID,_=raster([lo],N,N); mpx=np.sqrt(sum(p.area for p in lo.data.polygons)/max(M.sum(),1)); x,y,z=P[...,0],P[...,1],P[...,2]; print('celana mm/px',mpx*1000); nz=derau(N,N,50,5); nf=derau(N,N,1.2,6); yy,xx=np.mgrid[0:N,0:N]; kep=((xx+yy)%6<3).astype(np.float32)-.5
C=np.zeros((N,N,3),np.float32)+rgb('#34363c'); C*=(1+.05*nz+.03*nf+.025*kep)[...,None]; R=.84+.03*nz; Mt=np.zeros((N,N),np.float32); Hh=.000028*nf+.00006*kep
cx=np.interp(z,[0,.93],[K.J['l-ankle'][0],K.J['l-upper-leg'][0]]); sd=np.degrees(np.arctan2((np.abs(x)-cx),-(y+.015))); lut=smooth(.385,.392,z+.0004*np.abs(sd)*0)*smooth(.600,.593,z)*smooth(62,60,np.abs(sd)); rs=np.abs(np.mod(z,.0165)/.0165-.5)*2; C*=(1-.12*lut)[...,None]; Hh+=lut*(.0010*np.sqrt(np.clip(1-(1-rs)**2,0,1))+.0006); C*=(1-.35*lut*smooth(.12,.0,rs))[...,None]
gar=np.abs(np.abs(sd)-61)*np.pi/180*.075; pg=smooth(.0018,.0010,gar)*smooth(.392,.396,z)*smooth(.596,.592,z)+smooth(.0018,.0010,np.minimum(np.abs(z-.3885),np.abs(z-.5965)))*smooth(62,61,np.abs(sd)); C=mixc(C,rgb('#12575c'),np.clip(pg,0,1)*.9)
ts=jarak(M)*mpx; ln_=smooth(.0014,.0005,ts); C*=(1-.4*ln_)[...,None]; jt=smooth(.0050,.0046,ts)*smooth(.0036,.0040,ts)*((np.mod((xx+yy)*mpx,.004)<.0026)); C=mixc(C,rgb('#565a63'),jt*.7); Hh+=.0003*jt-.0005*ln_; hasil('celana',C,R,Mt,Hh,mpx,M)
# ---- sabuk ----
ob=[O['sabuk'],O['simpul'],O['ekor_sabuk_a_ringan'],O['ekor_sabuk_b_ringan']]; P,Nn,M,ID,_=raster(ob,N,N); mpx=.98/N; nz=derau(N,N,30,7); nf=derau(N,N,1.0,8); r=np.random.default_rng(9).normal(size=(N,N)).astype(np.float32); sl=gaussian_filter(r,(1.0,22)); sl/=sl.std(); sl2=gaussian_filter(r,(22,1.0)); sl2/=sl2.std(); s_=np.where(ID>=1,sl2,sl)
C=np.zeros((N,N,3),np.float32)+rgb('#6a1a26'); C*=(1+.05*nz+.05*s_+.02*nf)[...,None]; R=.80+.03*s_; Hh=.00009*s_+.00005*tenun(N,N); gd=np.zeros((N,N),np.float32); yy=np.arange(N)[:,None]
for k in(2,3):
    m=ID==k; bw=np.where(m.any(0),N-1-np.argmax(m[::-1],axis=0),0)[None]; d=(bw-yy)*mpx; gd=np.maximum(gd,m*(smooth(.0120,.0124,d)*smooth(.0230,.0226,d)+smooth(.0275,.0278,d)*smooth(.0305,.0302,d)+smooth(.0350,.0353,d)*smooth(.0370,.0367,d)))
    d2=jarak(m)*mpx; C*=(1-.25*smooth(.003,.0015,d2)*m)[...,None]
C=mixc(C,EMAS,gd); R=R*(1-gd)+.36*gd; Hh+=.0005*gd; hasil('sabuk',C,R,gd*.95,Hh,mpx,M)
# ---- zirah: gelang, sepatu, sol ----
src=open('s4.py').read(); kot=lambda x,a,b,r=.004: smooth(a-r,a+r,x)*(1-smooth(b-r,b+r,x))
exec(src[src.index('def tinggi_gelang'):src.index('W=[]\nfor t,(c,r)')]); exec(src[src.index('def tinggi_sepatu'):src.index('W=np.array([cincin')])
ob=[O['sepatu_kiri'],O['gelang_kiri'],O['sol_kiri']]; P,Nn,M,ID,_=raster(ob,N,N); mpx=.52/N; yy,xx=np.mgrid[0:N,0:N].astype(np.float32); U_,V_=(xx+.5)/N,(N-yy-.5)/N; nz=derau(N,N,50,10); nf=derau(N,N,1.2,11)
C=np.zeros((N,N,3),np.float32)+rgb('#1c1d21'); R=np.full((N,N),.56,np.float32)+.04*nz; Mt=np.zeros((N,N),np.float32); Hh=np.zeros((N,N),np.float32); Em=np.zeros((N,N,3),np.float32)
kb=((np.floor(xx/7)+np.floor(yy/7))%2); C*=(1+.10*(kb-.5))[...,None]; Hh+=.00006*(kb-.5)+.00003*nf
def pelat(m,kuat=1):
    global C,R,Mt,Hh
    b=(m>.5); d=jarak(b)*mpx; C=mixc(C,rgb('#26282e'),b.astype(np.float32)); R=np.where(b,.34+.03*nz,R); Hh=np.where(b,.00002*nf,Hh); g_=smooth(.0010,.0013,d)*smooth(.0034,.0031,d)*b; C=mixc(C,EMAS,g_*kuat); Mt=np.maximum(Mt*(~b),g_*kuat); R=R*(1-g_)+.28*g_
CYAN=rgb('#4df2e4')
# sepatu
m0=ID==0; dgx=np.array([]); us=(U_-.01)/.61; vs=(V_-.01)/.98
i0=src.index('dgx=np.unique'); exec(src[i0:src.index('nb=len(dgx);',i0)]); g_deg=np.interp(us*len(dgx),np.arange(len(dgx)+1),np.r_[dgx,360]); g_deg=(g_deg+180)%360-180; sp=(1-vs)*(1.012)-.012
h,tangga_,tali,tumit,ujung,pung,bibir=tinggi_sepatu(sp,g_deg); 
for q,k in((tangga_/1,1),(pung/.004,1),(tumit/.0045,1),(ujung/.0035,1)): pelat((q>.5)&m0,k)
tl=(tali>.0025)&m0; d=jarak(tl)*mpx; C=np.where(tl[...,None],rgb('#141519'),C); gl=smooth(.0016,.0019,d)*smooth(.0036,.0033,d)*tl; C=mixc(C,EMAS,gl); Mt=np.where(tl,gl,Mt); R=np.where(tl,.5-.2*gl,R)
sl_=m0*smooth(2.4,1.8,np.abs(g_deg))*(kot(sp,.11,.17,.001)+kot(sp,.225,.285,.001)+kot(sp,.334,.381,.001)); Em=mixc(Em,CYAN,sl_); C=mixc(C,CYAN*.6,sl_)
# gelang
m1=ID==1; vv=np.load('gelang_t.npy'); vn=(vv-vv[0])/(vv[-1]-vv[0]); vt=(V_-.79)/.20; tpar=vv[0]+vt*(vv[-1]-vv[0]); i0=src.index('deg=np.unique'); exec(src[i0:src.index('na=len(deg)',i0)]); ug=np.interp((U_-.64)/.35*len(deg),np.arange(len(deg)+1),np.r_[deg,180]); h,pl,man=tinggi_gelang(tpar,ug)
pelat((pl>.5)&m1); mb=(man>.5)&m1; d=jarak(mb)*mpx; gm=mb*smooth(.0014,.0017,d)*smooth(.0032,.0029,d); C=mixc(C,EMAS,gm); Mt=np.maximum(Mt,gm); R=R*(1-gm)+.28*gm
s1=m1*smooth(4.2,3.4,np.abs(ug))*(kot(tpar,.600,.676,.002)+kot(tpar,.742,.810,.002)+kot(tpar,.870,.907,.002)); Em=mixc(Em,CYAN,s1); C=mixc(C,CYAN*.6,s1)
# sol
m2=ID==2; vs2=(V_-.01)/.75/.28*11; sis=m2&(vs2<11.01); ga=sis*smooth(3.95,4.05,vs2)*smooth(6.05,5.95,vs2); Em=mixc(Em,CYAN,ga.astype(np.float32)); C=mixc(C,CYAN*.6,ga.astype(np.float32)); bws=m2&(vs2>11.2); C=np.where(bws[...,None],rgb('#141518'),C); kis=((np.mod(xx,34)<5)|(np.mod(yy,34)<5)); Hh=np.where(bws,-.0008*kis,Hh); R=np.where(m2&~sis,.85,R)
hasil('zirah',C,R,Mt,Hh,mpx,M,1,Em); simpan('zirah_pijar',Em)
# ---- rambut ----
NW,NHh=2048,2048; lo=O['rambut']; ih=np.array(pickle.load(open('rambut.pkl','rb'))['id_helai']); P,Nn,M,ID,X=raster([lo],NW,NHh,lambda o: ih[:,None].astype(float)); r=np.random.default_rng(12).normal(size=(NHh,NW)).astype(np.float32); hl=gaussian_filter(r,(60,.9),mode='wrap'); hl/=hl.std(); hk=gaussian_filter(r,(90,4),mode='wrap'); hk/=hk.std()
yy,xx=np.mgrid[0:NHh,0:NW].astype(np.float32); V_=(NHh-yy-.5)/NHh; brs=int(np.ceil((ih.max()+1)/KOL)); fr=np.where(V_<.80,1-np.mod(V_/(.80/brs),1),0)          # 0 akar -> 1 ujung
C=np.zeros((NHh,NW,3),np.float32)+rgb('#1a1b21'); C=mixc(C,rgb('#1f4249'),smooth(.45,1,fr)*.42); C*=(1+.20*hl+.16*hk)[...,None]; R=np.clip(.50+.05*hl+.04*hk,.34,.7); hasil('rambut',C,R,np.zeros_like(R),.00017*hl+.00020*hk,.00050,M)
# ---- kulit ----
KULIT=rgb('#d9a283')
topeng={n:np.asarray(Image.open(DATA+f'textures/mpfb_{n}.jpg').convert('L').resize((2048,2048),Image.LANCZOS),np.float32)/255 for n in('lips','fingernails','ears')}; print({k:(v.mean().round(3),v.max()) for k,v in topeng.items()})
def ambil_topeng(m,uv): return cv2.remap(m,(uv[...,0]*2048-.5).astype(np.float32),((1-uv[...,1])*2048-.5).astype(np.float32),cv2.INTER_LINEAR)
def lukis_kulit(n,ob,W,H,mpx):
    def ex(o): i=np.zeros(len(o.data.vertices),np.int32); o.data.attributes['asal'].data.foreach_get('value',i); return Bk[i]
    P,Nn,M,ID,X=raster(ob,W,H,ex); x,y,z=X[...,0],X[...,1],X[...,2]; ax_=np.abs(x); g=lambda cx,cy,cz,s: np.exp(-(((ax_-cx)**2+(y-cy)**2+(z-cz)**2)/s**2))
    nz=derau(W,H,60,20); nf=derau(W,H,1.3,21); nm=derau(W,H,9,22); C=np.zeros((H,W,3),np.float32)+KULIT; C*=(1+.018*nz)[...,None]; C=mixc(C,rgb('#c97f66'),np.clip(.05+.035*nm+.03*nz,0,.2)); mer=rgb('#cf6f5c')
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32); U=(xx+.5)/W; V=(H-yy-.5)/H; R=.50+.03*nf+.03*nm; Hh=.000014*nf+.00001*nm
    if n=='kepala':
        mh=np.stack([U*.51+.637,V*.68+.165],-1); bib=ambil_topeng(topeng['lips'],mh)*(mh[...,0]<1.0)
        C=mixc(C,mer,np.clip(.24*g(.050,-.115,1.572,.022)+.22*g(0,-.166,1.571,.013)+.45*ambil_topeng(topeng['ears'],mh)*(mh[...,0]<1),0,.5)); C=mixc(C,rgb('#c26a5c'),np.clip(bib,0,1)*.26); R=R-.05*bib
        cel=smooth(.6,.95,bib)*0
        for kv,of,tb,wr,al,rg in((ATAS,.0046,.00046,'#8a4d3a',.70,(.10,.96)),(BAWAH,-.0030,.0005,'#b46a55',.30,(.45,.95))):
            A=lengkung(kv,60); d=np.gradient(A,axis=0); d/=np.linalg.norm(d,axis=1)[:,None]; Q=A+np.stack([-d[:,1],d[:,0]],1)*of*np.linspace(.75,1,60)[:,None]; Q=Q[int(rg[0]*60):int(rg[1]*60)]; dl=jarak_garis(ax_,z,Q); C=mixc(C,rgb(wr),smooth(tb*2.0,tb*.4,np.where(y<-.09,dl,9))*al)
        A=lengkung(ATAS,60); dk_=jarak_garis(ax_,z,A); C=mixc(C,rgb('#a8604c'),np.where((y<-.09),smooth(.0055,.0008,dk_),0)*.42)
        mt=np.where(y<-.09,smooth(.0010,.0002,jarak_garis(ax_,z,np.r_[lengkung(ATAS,40),lengkung(BAWAH,40)[::-1]])),0); C=mixc(C,rgb('#5b2f28'),mt*.35)
        q=X-PUSAT; az=np.degrees(np.arctan2(q[...,0],-q[...,1])); el=np.degrees(np.arcsin(q[...,2]/np.maximum(np.linalg.norm(q,axis=-1),1e-6))); bt=np.interp(np.abs(az),[0,25,45,58,70,82,95,110,135,180],[36,35,29,17,2,-8,-6,-22,-34,-38]); kr=smooth(-2,7,el-bt)*(z>1.50); C=mixc(C,rgb('#1b1c22'),kr*.94); R=R*(1-kr)+.6*kr
        mi=(mh[...,0]>1.0)&(mh[...,1]>.60); C=mixc(C,rgb('#7a2f2f'),mi.astype(np.float32)*.8)
        R=R-.05*g(0,-.15,1.60,.03)
    else:
        mh=np.stack([U,V],-1); ku=ambil_topeng(topeng['fingernails'],mh)*(mh[...,1]<.22); C=mixc(C,rgb('#eec3b0'),ku*.75); C=mixc(C,rgb('#c9776a'),ku*.0); R=R-.18*ku; Hh+=.0002*gaussian_filter(ku,1.0)
        Jn=[K.J[f'l-finger-{f}-{k}'] for f in range(1,6) for k in(1,2,3)]+[K.J['l-elbow']]; bl=0
        for j_,s in zip(Jn,[.011]*15+[.035]): bl=bl+g(j_[0],j_[1],j_[2],s)
        C=mixc(C,mer,np.clip(bl,0,1)*.20)
    hasil(n,C,np.clip(R,.2,.9),np.zeros_like(R),Hh,mpx,M)
lukis_kulit('kepala',[O['kepala']],2304,3072,.00022); lukis_kulit('tubuh',[O_badan[k] for k in O_badan if k!='kepala'],2048,2048,.0006)
bpy.ops.wm.save_as_mainfile(filepath='/home/claude/kaizen/tahap5.blend')
