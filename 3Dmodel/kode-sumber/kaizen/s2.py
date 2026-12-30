import bpy; from badan import *; from alat import *; import time, pickle
from scipy.sparse.csgraph import connected_components
K=badan_akhir(); B=K.B; t0=time.time()
bersih(); studio()
bd=jaring('badan',B,K.badan_muka,mat=bahan('kulit',(.62,.36,.25),.5)); mm=bd.modifiers.new('s','SUBSURF'); mm.levels=mm.render_levels=1; tabrak(bd,.003)
def besar(V,F):
    I=np.array([(a,b) for q in F for a,b in zip(q,q[1:]+q[:1])]); k,l=connected_components(coo_matrix((np.ones(len(I)),(I[:,0],I[:,1])),(len(V),)*2),False); c=np.bincount(l,minlength=k); b=np.argmax(c); return [q for q in F if l[q[0]]==b]
def dua_tingkat(o,seam):
    """tingkat 1 (untuk game) + UV, lalu tingkat 2 (halus); kembalikan muka tingkat 1 dan uv-nya"""
    m=o.modifiers.new('a','SUBSURF'); m.levels=m.render_levels=1; terapkan(o,'a'); buka_uv(o,seam); lo=o.copy(); lo.data=o.data.copy(); lo.name=o.name+'_ringan'; bpy.context.scene.collection.objects.link(lo); lo.hide_render=True; lo.hide_viewport=True
    m=o.modifiers.new('a','SUBSURF'); m.levels=m.render_levels=1; terapkan(o,'a'); return lo
def haluskan(o,bobot,n=4,k=.5):
    V=titik(o); E=np.zeros(len(o.data.edges)*2,np.int32); o.data.edges.foreach_get('vertices',E); E=E.reshape(-1,2); m=coo_matrix((np.ones(len(E)*2),(np.r_[E[:,0],E[:,1]],np.r_[E[:,1],E[:,0]])),(len(V),)*2).tocsr(); d=np.asarray(m.sum(1)).ravel()
    w=(bobot(V)*k)[:,None]
    for _ in range(n): V=V+w*((m@V)/d[:,None]-V)
    o.data.vertices.foreach_set('co',V.astype(np.float32).ravel()); o.data.update()
def salin_ringan(o,lo): P=titik(o)[:len(lo.data.vertices)].astype(np.float32); lo.data.vertices.foreach_set('co',P.ravel()); lo.data.update()
# ---------- CELANA ----------
Vc,Fc=potong(B,K.badan_muka,lambda V:V[:,2]-1.045); Fc=[q for q in Fc if all(abs(Vc[v][0])<.30 and Vc[v][2]<1.06 for v in q)]; Vc,Fc=potong(Vc,Fc,lambda V:.215-V[:,2]); Fc=besar(Vc,Fc); u,V0,F0=padat(Vc,Fc)
N=jaring_sementara(V0,F0); z=V0[:,2]; g=np.interp(z,[.21,.235,.29,.36,.46,.56,.70,.85,.95,1.045],[.007,.014,.030,.036,.033,.030,.030,.020,.012,.006]); V1=V0+N*g[:,None]
s=np.sign(V0[:,0]); lw=(z<.84)&(np.abs(V0[:,0])>.004); V1[lw,0]=np.where(s[lw]*V1[lw,0]<.007,s[lw]*.007,V1[lw,0])
cel=jaring('celana',V1,F0,mat=bahan('kain_celana',(.030,.031,.037),.8)); grup(cel,K.W[u],K.nama)
kaki_ax=lambda z: np.interp(z,[0,.93],[K.J['l-ankle'][0],K.J['l-upper-leg'][0]])
def seam_cel(a,b,V):
    p=(V[a]+V[b])/2; 
    if abs(V[a][0])<2e-3 and abs(V[b][0])<2e-3: return True                 # tengah depan-belakang
    if abs(V[a][2]-V[b][2])<abs(V[a][1]-V[b][1])*.8: return False
    c=np.array([np.sign(p[0])*kaki_ax(p[2]),K.J['l-knee'][1]+.02]); d=p[:2]-c; 
    return False
# jahitan dalam & luar: pilih rantai vertikal lewat simpul tepi
def rantai_vertikal(o,arahx):
    pass
lo_c=None
m=cel.modifiers.new('a','SUBSURF'); m.levels=m.render_levels=1; terapkan(cel,'a')
from simpai import Topo
def jalur(o,mulai,arah,henti,V):
    T=Topo(muka(o)); p=[mulai]
    nx=min(T.nb[mulai],key=lambda n:-(V[n]-V[mulai])@arah/np.linalg.norm(V[n]-V[mulai])); p.append(nx)
    for _ in range(400):
        c=T.lanjut(p[-2],p[-1])
        if c is None:
            c=min((n for n in T.nb[p[-1]] if n!=p[-2]),key=lambda n:-(V[n]-V[p[-1]])@arah/np.linalg.norm(V[n]-V[p[-1]]))
            if (V[c]-V[p[-1]])@arah<=0: break
        p.append(c)
        if henti(V[c]): break
    return p
Vx=titik(cel); S=set()
for sg in (1,-1):
    bw=np.where((Vx[:,2]<.217)&(Vx[:,0]*sg>0))[0]; 
    for tujuan in (-1,1):   # dalam, luar
        c=Vx[bw].mean(0); i=bw[np.argmax(sg*tujuan*(Vx[bw,0]-c[0])-2*np.abs(Vx[bw,1]-c[1]))]; p=jalur(cel,i,np.array([0,0,1.]),lambda q:q[2]>1.044 or abs(q[0])<1e-3,Vx); S|={frozenset(e) for e in zip(p,p[1:])}
buka=lambda a,b,V: frozenset((a,b)) in S or (abs(V[a][0])<1e-3 and abs(V[b][0])<1e-3)
buka_uv(cel,buka); lo=cel.copy(); lo.data=cel.data.copy(); lo.name='celana_ringan'; bpy.context.scene.collection.objects.link(lo); lo.hide_render=lo.hide_viewport=True
m=cel.modifiers.new('a','SUBSURF'); m.levels=m.render_levels=1; terapkan(cel,'a')
z=titik(cel)[:,2]; pin=np.maximum(np.interp(z,[.95,1.02],[0,1]),np.interp(z,[.225,.25],[1,0])); simulasi(cel,pin,45,-.09); haluskan(cel,lambda V:np.interp(V[:,2],[.21,.23,.32,.40],[0,1,1,.35]),14); salin_ringan(cel,lo); print('celana',len(cel.data.polygons),time.time()-t0)
# ---------- TUNIK ATAS ----------
zl=lambda V: V[:,2]-(1.436+.44*np.clip(V[:,1]+.02,-.1,.1))
Vt,Ft=potong(B,K.badan_muka,lambda V:.985-V[:,2]); Ft=[q for q in Ft if all(abs(Vt[v][0])<.30 for v in q)]
Vt,Ft=potong(Vt,Ft,lambda V:np.abs(V[:,0])+.16*(V[:,2]-1.40)-.182); Vt,Ft=potong(Vt,Ft,zl); Ft=[q for q in Ft if np.mean([Vt[v][2] for v in q])<1.47]; Ft=besar(Vt,Ft); ut,V0,F0=padat(Vt,Ft)
N=jaring_sementara(V0,F0); z=V0[:,2]; g=np.interp(z,[.98,1.06,1.12,1.18,1.30,1.42],[.006,.007,.016,.013,.008,.006]); V1=V0+N*g[:,None]
tun=jaring('tunik',V1,F0,mat=bahan('kain_tunik',(.0055,.060,.068),.7)); grup(tun,K.W[ut],K.nama)
def seam_tun(a,b,V):
    p,q=V[a],V[b]; return False
m=tun.modifiers.new('a','SUBSURF'); m.levels=m.render_levels=1; terapkan(tun,'a'); Vx=titik(tun); S=set()
from scipy.sparse.csgraph import dijkstra
def jalur_dekat(o,V,mulai,akhir,biaya):
    E=np.array([tuple(e.vertices) for e in o.data.edges]); L_=np.linalg.norm(V[E[:,0]]-V[E[:,1]],axis=1)*(1+biaya((V[E[:,0]]+V[E[:,1]])/2)); m=coo_matrix((np.r_[L_,L_],(np.r_[E[:,0],E[:,1]],np.r_[E[:,1],E[:,0]])),(len(V),)*2).tocsr()
    d,p=dijkstra(m,indices=mulai,return_predecessors=True); k=akhir[np.argmin(d[akhir])]; r=[k]
    while r[-1]!=mulai: r.append(p[r[-1]])
    return r
from collections import Counter
cc=Counter(frozenset(e) for f in muka(tun) for e in zip(f,f[1:]+f[:1])); bt_=np.array(sorted({v for e,c in cc.items() if c==1 for v in e}))
for sg in (1,-1):       # jahitan sisi (ketiak ke pinggang) dan bahu (lengan ke leher): dua panel depan-belakang
    q=Vx[bt_]; lg=bt_[(q[:,0]*sg>.13)&(q[:,2]>1.2)]; hem=bt_[(q[:,2]<1.0)&(q[:,0]*sg>.02)]; lh=bt_[(np.abs(q[:,0])<.125)&(q[:,2]>1.38)&(q[:,0]*sg>.03)]
    ket=lg[np.argmin(Vx[lg,2])]; bah=lg[np.argmax(Vx[lg,2])]; y0=Vx[ket,1]; y1=Vx[bah,1]
    for p in (jalur_dekat(tun,Vx,ket,hem,lambda m:60*np.abs(m[:,1]-y0)+20*np.maximum(.10-np.abs(m[:,0]),0)),jalur_dekat(tun,Vx,bah,lh,lambda m:80*np.abs(m[:,1]-y1))): S|={frozenset(e) for e in zip(p,p[1:])}
buka_uv(tun,buka if 0 else (lambda a,b,V: frozenset((a,b)) in S)); lt=tun.copy(); lt.data=tun.data.copy(); lt.name='tunik_ringan'; bpy.context.scene.collection.objects.link(lt); lt.hide_render=lt.hide_viewport=True
m=tun.modifiers.new('a','SUBSURF'); m.levels=m.render_levels=1; terapkan(tun,'a'); V=titik(tun); z=V[:,2]
dl=np.abs(V[:,0])+.16*(z-1.40)-.182; dn=z-(1.436+.44*np.clip(V[:,1]+.02,-.1,.1)); pin=np.max([np.interp(z,[1.045,1.085],[1,0]),np.interp(dl,[-.03,-.008],[0,1])*(z>1.28),np.interp(dn,[-.03,-.008],[0,1])],0)
simulasi(tun,pin,40,-.055,kaku=16,lentur=.25,jarak=.003); haluskan(tun,lambda V:np.interp(np.abs(np.abs(V[:,0])+.16*(V[:,2]-1.40)-.182),[0,.01],[0,.5]),3); salin_ringan(tun,lt); print('tunik',len(tun.data.polygons),time.time()-t0)
tabrak(cel,.003)
# ---------- EKOR TUNIK (panel) ----------
from mathutils.bvhtree import BVHTree
bvc=pohon(titik(cel),muka(cel)); 
def jari(th,z): 
    d=np.array([np.sin(th),-np.cos(th),0]); c=np.array([0,-.010,z]); h=bvc.ray_cast(Vector(c+d*.6),Vector(-d)); return .6-h[3] if h[0] else .15
from scipy.ndimage import gaussian_filter1d, gaussian_filter
bvt=pohon(titik(tun),muka(tun)); bva=[bvc,bvt]
def jari2(th,z):
    d=np.array([np.sin(th),-np.cos(th),0]); c=np.array([0,-.010,z]); r=[]
    for b_ in bva:
        h=b_.ray_cast(Vector(c+d*.5),Vector(-d)); 
        if h[0] and h[3]<.5: r.append(.5-h[3])
    return max(r) if r else .1
def panel(nm,a0,a1,nx,ny,dz,langkah,extra,am,fr,fs,z0=1.092):
    """panel kain tergantung: mengikuti pinggul, lipatan membesar ke bawah, ujung bertangga"""
    NX,NY=nx*2,ny*2; A=np.radians(np.linspace(a0,a1,NX+1)); S=np.arange(NY+1)*dz/2; R=np.zeros((NY+1,NX+1))
    for j,s in enumerate(S):
        if s<=.32: R[j]=[jari2(a,z0-s) for a in A]
        else: R[j]=R[j-1]
    R=np.maximum.accumulate(R,0); R=np.maximum(R,gaussian_filter(R,(3,2.5),mode='nearest')); R=gaussian_filter(R,(3,2.5),mode='nearest')
    P=np.zeros((NY+1,NX+1,3)); w=np.linspace(0,1,NX+1); tp=np.minimum(w,1-w)
    for j,s in enumerate(S):
        g=smooth(.05,.40,s); p1=A*fr+fs+.5*np.sin(s*7+fs); p2=A*fr*1.9-fs*1.7+1.1*s*4
        lip=am*(g*((np.cos(p1)*.5+.5)**1.6*1.5-.55)+.35*g*np.cos(p2))+.0016*smooth(.03,.09,s)*np.cos(A*46+fs+np.sin(A*9))*smooth(.25,.08,s)
        r=R[j]+.0065+extra+max(s-.06,0)*.075+am*.55*g+lip+.010*g*smooth(.10,0,tp)*np.sin(s*13+fs)
        P[j]=np.stack([np.sin(A)*r,-.010-np.cos(A)*r,np.full(NX+1,z0-s)+.004*g*np.cos(p1)],1)
    lebar=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P[NY//3],axis=0),axis=1))]
    for k in (2,1):
        gx,gy=NX//k,NY//k; Q=P[::k,::k].reshape(-1,3); ss=np.repeat(S[::k],gx+1); uv=np.array([(lebar[i*k],-S[j*k]) for j in range(gy+1) for i in range(gx+1)])
        F=[(j*(gx+1)+i,(j+1)*(gx+1)+i,(j+1)*(gx+1)+i+1,j*(gx+1)+i+1) for i in range(gx) for j in range(langkah(i*k//2)*(2//k))]
        u_,V,F=padat(Q,F); uv=uv[u_]; ss=ss[u_]; o=jaring(nm+('_ringan' if k==2 else ''),V,F,[uv[v] for f in F for v in f],mat=tun.data.materials[0]); at=o.data.attributes.new('jatuh','FLOAT','POINT'); at.data.foreach_set('value',ss.astype(np.float32)); o.hide_render=o.hide_viewport=(k==2)
dz=.0185
for q in [('ekor_kanan',-108,-24,16,18,dz,lambda i: 13+(0 if i<5 else 2 if i<10 else 4),.000,.016,8,0),
     ('ekor_kiri',-15,108,24,30,dz,lambda i: 19+(9 if i<6 else 6 if i<12 else 3 if i<18 else 0),.010,.019,7,.9),
     ('ekor_belakang',94,268,34,27,dz,lambda i: 17+(8 if i<8 else 5 if i<17 else 3 if i<26 else 0),.003,.018,8,2.2)]: panel(*q)
for o in list(bpy.data.objects):
    for m in list(o.modifiers):
        if m.type=='COLLISION': o.modifiers.remove(m)
bpy.ops.wm.save_as_mainfile(filepath='/home/claude/kaizen/tahap2.blend'); pickle.dump({k:getattr(K,k) for k in('B','W','nama','J','badan_muka','normal','rim','mir','soket')},open('K.pkl','wb'))
if __name__=='__main__':
    for k,a in enumerate((0,40,90,180)): kamera(a,(0,0,.86),6.4,90,.1); foto(f'cek/f{k}.png',420,760,12)
