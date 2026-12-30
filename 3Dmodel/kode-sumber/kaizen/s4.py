import re
src=open('s3.py').read(); src=src[:src.index("loops=tepi_loop(Vt,Ft)")].replace('tahap2.blend','tahap3a.blend'); exec(src)
pijar=bahan('pijar',(.05,.6,.62),.4,0,pijar=(.10,.95,.90),kuat=3.0)
kot=lambda x,a,b,r=.004: smooth(a-r,a+r,x)*(1-smooth(b-r,b+r,x))
# ---------- PELINDUNG PERGELANGAN ----------
lgn=[f for f in K.badan_muka if all(B[v,0]>.22 for v in f)]; bl=pohon(B,lgn)
E_,H_=K.J['l-elbow'],K.J['l-hand']; ax=H_-E_; pj=np.linalg.norm(ax); ax/=pj
luar=np.array([.35,.75,.55]); luar-=ax*(luar@ax); luar/=np.linalg.norm(luar); sam=np.cross(ax,luar)
def isi_pusat(t): 
    c=E_+ax*pj*t; pts=[]
    for a in np.linspace(0,2*np.pi,24,endpoint=False):
        d=luar*np.cos(a)+sam*np.sin(a); h=bl.ray_cast(Vector(c),Vector(d)); 
        if h[0]: pts.append(np.array(h[0]))
    return np.mean(pts,0) if pts else c
deg=np.unique(np.r_[np.arange(-180,180,7.5),[s*q for s in(1,-1) for q in(39.4,41,57.4,59,75.4,77)],[-3,3,-14,14]]); deg=deg[np.r_[True,np.diff(deg)>1.2]]; na=len(deg); A=np.radians(deg)
tpen=[.50,.555,.56,.572,.577,.70,.705,.717,.722,.83,.835,.847,.852,.925,.93,.985]
ts=np.unique(np.round(np.r_[np.linspace(.50,.985,34),np.array(tpen)],4)); R=[]
for t in ts:
    c=isi_pusat(t); r=[]
    for a in A:
        d=luar*np.cos(a)+sam*np.sin(a); h=bl.ray_cast(Vector(c),Vector(d)); r.append(h[3] if h[0] else .03)
    R.append((c,gaussian_filter1d(np.array(r),3.0,mode='wrap')))
def tinggi_gelang(t,g):
    """t sepanjang lengan, g derajat (0 = sisi luar)"""
    ag=np.abs(g); h=np.full(np.broadcast(t,g).shape,.0040)
    man=np.maximum(kot(t,.503,.556,.002),kot(t,.93,.982,.002)); h=h+man*.0045
    e=.0015
    p1=kot(t,.577,.700,e)*(1-smooth(75.6,76.8,ag)); p2=kot(t,.722,.830,e)*(1-smooth(57.6,58.8,ag)); p3=kot(t,.852,.925,e)*(1-smooth(39.6,40.8,ag))
    pl=np.maximum(np.maximum(p1,p2),p3); punggung=.0030*np.exp(-(g/14.)**2)*pl
    ikat=.0018*(kot(t,.62,.66,.002)+kot(t,.76,.80,.002))*smooth(80,86,ag)
    return h+pl*.0075+punggung+ikat,pl,man
W=[]
for t,(c,r) in zip(ts,R): h,_,_=tinggi_gelang(np.full(na,t),deg); d=luar[None]*np.cos(A)[:,None]+sam[None]*np.sin(A)[:,None]; W.append(c+d*(r+h)[:,None])
W=np.array(W); tut0=W[0]+(R[0][0]-W[0])*.16; tut1=W[-1]+(R[-1][0]-W[-1])*.16
W=np.concatenate([tut0[None],W,tut1[None]]); vv=np.r_[ts[0]-.02,ts,ts[-1]+.02]; vn=(vv-vv[0])/(vv[-1]-vv[0])
V,F,U=kisi(W,na,len(vv),True); U=[(x,float(np.interp(y*(len(vv)-1),range(len(vv)),vn))) for x,y in U]
for s,n in ((1,'kiri'),(-1,'kanan')):
    o=jaring('gelang_'+n,V*[s,1,1],F if s<0 else [f[::-1] for f in F],(U if s<0 else [U[i*4+j] for i in range(len(F)) for j in (3,2,1,0)]),mat=hitam); aktif(o); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.normals_make_consistent(inside=False); bpy.ops.object.mode_set(mode='OBJECT')
np.save('gelang_t.npy',vv)
# ---------- SEPATU ----------
kk=[f for f in K.badan_muka if all(B[v,2]<.40 and B[v,0]>.0 for v in f)]; bk_=pohon(B,kk); vf=np.unique(np.concatenate([list(f) for f in kk])); Pk_=B[vf]; tel=Pk_[Pk_[:,2]<.06]
print('kaki y',tel[:,1].min(),tel[:,1].max(),'x',tel[:,0].min(),tel[:,0].max())
ys=np.linspace(tel[:,1].min(),tel[:,1].max(),30); xa=[];xb=[];zt=[]
for y in ys: q=Pk_[(np.abs(Pk_[:,1]-y)<.008)&(Pk_[:,2]<.075)]; xa.append(q[:,0].min()); xb.append(q[:,0].max())
xa,xb=gaussian_filter1d(xa,1.5),gaussian_filter1d(xb,1.5); xc=(xa+xb)/2; hw=(xb-xa)/2; yt,yh=ys[0],ys[-1]; print('lebar',hw.max(),'pusat',xc[0],xc[-1])
pc=lambda P: (lambda A_: CubicSpline(np.r_[0,np.cumsum(np.linalg.norm(np.diff(A_,axis=0),axis=1))]/np.sum(np.linalg.norm(np.diff(A_,axis=0),axis=1)),A_))(np.array(P,float))
ank=K.J['l-ankle']
# profil samping (y,z) per cincin: titik depan-atas T dan titik belakang-bawah Q
prof=[ # s, T(y,z), Q(y,z), setengah lebar
 (0.00,(-.058,.262),(.056,.262),.058),(.10,(-.056,.225),(.054,.222),.0545),(.22,(-.052,.185),(.049,.178),.049),(.34,(-.054,.150),(.045,.132),.0455),(.44,(-.064,.123),(.049,.092),.0455),(.52,(-.080,.104),(.058,.052),.047),(.59,(-.100,.091),(.056,.020),.048),(.66,(-.124,.079),(.012,.013),.049),(.74,(-.150,.069),(-.055,.012),.0505),(.82,(-.178,.060),(-.115,.012),.0525),(.89,(-.203,.050),(-.165,.013),.0520),(.95,(-.226,.041),(-.205,.016),.0455),(1.0,(-.243,.030),(-.237,.021),.026)]
sP=np.array([p[0] for p in prof]); T_=CubicSpline(sP,[p[1] for p in prof]); Q_=CubicSpline(sP,[p[2] for p in prof]); Wd=PchipInterpolator(sP,[p[3] for p in prof])
dy=yt+.230-.0; oy=yt-(-.232)   # selaraskan ujung jari dengan kaki
def xc_(y): return np.interp(y-oy*0,ys,xc)
dgx=np.unique(np.r_[np.arange(0,360,7.5),[q for p in (26.3,28,39.3,41,45.5,47.2,51.9,53.6,32.7,34.4) for q in (p,360-p)]]); dgx=dgx[np.r_[True,np.diff(dgx)>1.4]]; nb=len(dgx); sb_=np.unique(np.round(np.r_[np.linspace(0,1,48),[q+d for q in (.018,.058,.09,.19,.21,.30,.32,.395,.415,.485,.55,.68,.70,.81,.915) for d in (-.0022,.0022)]],4))
def cincin(s,off):
    T,Q=np.array(T_(s)),np.array(Q_(s)); T=T+[oy*smooth(.5,.9,s),0]; Q=Q+[oy*smooth(.55,.9,s),0]; c=(T+Q)/2; mj=(T-Q)/2; L=np.linalg.norm(mj); e=mj/L; P=[]
    pe=np.interp(s,[0,.45,.7,.9,1],[1,1,.80,.82,.95])
    for i in range(nb):
        a=np.radians(dgx[i]); ca,sa=np.cos(a),np.sin(a); y,z=c+e*(L+off[i])*np.sign(ca)*abs(ca)**(.95); w=(float(Wd(s))+off[i])*np.sign(sa)*abs(sa)**pe
        lb=1+.10*(-ca)*smooth(.55,.75,s)         # lebih lebar di bawah
        xm=np.interp(s,[0,.35,.55],[K.J['l-ankle'][0]-.003,K.J['l-ankle'][0],xc_(.03)]) if s<.55 else xc_(y)
        P.append((xm+w*lb,y,max(z,.010)))
    return np.array(P)
dg=dgx; dgs=(dg+180)%360-180          # 0 depan/atas, ±180 belakang/bawah; + = sisi luar (x+)
def tinggi_sepatu(s,g):
    ag=np.abs(g); h=np.zeros(np.broadcast(s,g).shape)
    bibir=kot(s,.018,.058,.002)*.0045
    tulang=kot(s,.09,.40,.004)*(1-smooth(30,36,ag))*.0050                       # pelat tulang kering
    tangga_=np.maximum(kot(s,.09,.19,.002)*(1-smooth(51.8,53.6,ag)),kot(s,.21,.30,.002)*(1-smooth(39.2,41,ag))); tangga_=np.maximum(tangga_,kot(s,.32,.395,.002)*(1-smooth(26.2,28,ag)))
    tali=kot(s,.415,.485,.002)*.0050*(1-smooth(140,150,ag))
    tumit=kot(s,.40,.62,.006)*smooth(128,134,ag)*.0045
    ujung=smooth(.912,.918,s)*(1-smooth(100,112,ag))*.0035
    pung=np.maximum(kot(s,.55,.68,.002)*(1-smooth(45.4,47.2,ag)),kot(s,.70,.81,.002)*(1-smooth(32.6,34.4,ag)))*.0040
    belah=-.0085*np.exp(-((g+22)/9.)**2)*smooth(.84,.93,s)
    return h+bibir+tangga_*.0060+tali+tumit+ujung+pung+belah,tangga_,tali,tumit,ujung,pung,bibir
W=np.array([cincin(s,tinggi_sepatu(np.full(nb,s),dgs)[0]) for s in sb_]); d0=W[0]+(W[0].mean(0)-W[0])*.12+[0,0,-.004]; W=np.concatenate([d0[None],W]); sv=np.r_[-.012,sb_]
V,F,U=kisi(W,nb,len(sv),True); vn=(sv-sv[0])/(1-sv[0]); U=[(x,1-float(np.interp(y*(len(sv)-1),range(len(sv)),vn))) for x,y in U]; k=(len(sv)-1)*nb; F.append(tuple(range(k,k+nb))); U+=[(i/nb,0) for i in range(nb)]
def cermin_buat(nm,V,F,U,mat):
    for s,n in ((1,'kiri'),(-1,'kanan')):
        U2=[];k=0; F2=[]
        for f in F:
            u=U[k:k+len(f)]; k+=len(f); F2.append(f if s>0 else f[::-1]); U2+=u if s>0 else u[::-1]
        o=jaring(f'{nm}_{n}',V*[s,1,1],F2,U2,mat=mat); aktif(o); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.normals_make_consistent(inside=False); bpy.ops.object.mode_set(mode='OBJECT')
cermin_buat('sepatu',V,F,U,hitam)
# sol
nl=72; Yh,Yt=.066,yt-.016; half=[]
def garis_sol(y): 
    c=xc_(np.clip(y,yt,.045)); u=(y-Yt)/(Yh-Yt); w=float(PchipInterpolator([0,.04,.12,.30,.48,.62,.80,.93,1],[0,.030,.0475,.0575,.0535,.0455,.0455,.034,0])(u)); return c,w
yy=Yt+(Yh-Yt)*(1-np.cos(np.linspace(0,np.pi,nl//2+1)))/2; kiri_=[(garis_sol(y)[0]-garis_sol(y)[1],y) for y in yy]; kan_=[(garis_sol(y)[0]+garis_sol(y)[1],y) for y in yy]; ring=np.array(kan_+kiri_[1:-1][::-1]); ring=np.stack([gaussian_filter1d(ring[:,k],1.0,mode='wrap') for k in range(2)],1)
nr=len(ring); c=np.array([xc_(-.07),-.075]); tn=np.roll(ring,-1,0)-np.roll(ring,1,0); nrm=np.stack([tn[:,1],-tn[:,0]],1); nrm/=np.linalg.norm(nrm,axis=1)[:,None]
u=(ring[:,1]-Yt)/(Yh-Yt); tb=np.interp(u,[0,.25,.55,.8,1],[.022,.022,.028,.036,.038]); angkat=.016*smooth(.22,0,u)+.003*smooth(.9,1,u); lekuk=.004*np.exp(-((u-.52)/.13)**2)
prs=[(0,-.0045),(.0,.0005),(.06,.0030),(.30,.0042),(.335,.0008),(.40,.0002),(.47,.0008),(.505,.0048),(.80,.0040),(.93,.0022),(1.0,-.0012),(1.0,-.008)]
W=np.array([np.stack([ring[:,0]+nrm[:,0]*o_,ring[:,1]+nrm[:,1]*o_,angkat+lekuk*(1-t)*1.0+tb*t],1) for t,o_ in prs]); V,F,U=kisi(W,nr,len(prs),True); U=[(x,y*.28) for x,y in U]
half_=nr//2; bw=[]
for i in range(half_): 
    a,b=i,i+1; c_,d_=(nr-i)%nr,(nr-i-1)%nr
    q=tuple(dict.fromkeys((a,c_,d_,b))); 
    if len(q)>=3: bw.append(q)
for q in bw: F.append(q); U+=[(.5+(V[v][0]-c[0])*2.2,.66+(V[v][1]-c[1])*2.2) for v in q]
cermin_buat('sol',V,F,U,hitam); 
for n in ('kiri','kanan'):
    o=O['sol_'+n]; o.data.materials.append(pijar); 
    for p in o.data.polygons:
        j=p.index//nr
        if 4<=j<=5 and p.index<nr*(len(prs)-1): p.material_index=1
# ---------- KEPALA, MATA, RAMBUT ----------
iris.buat_iris('tekstur/mata.png')
mt=bahan('mata',(1,1,1),.12); tx=mt.node_tree.nodes.new('ShaderNodeTexImage'); tx.image=bpy.data.images.load('/home/claude/kaizen/tekstur/mata.png'); mt.node_tree.links.new(tx.outputs[0],mt.node_tree.nodes['Principled BSDF'].inputs['Base Color'])
for s,n in ((1,'kiri'),(-1,'kanan')): V,F,uv=bola_mata(s); jaring('mata_'+n,skala_kepala(V),F,uv,mat=mt)
hit=bahan('hitam_bulu',(.010,.010,.013),.5); K.B=K.Bk; bk=pohon(K.Bk,K.badan_muka); Sk=lambda q:(skala_kepala(q[0]),q[1])
for s,n in ((1,'kiri'),(-1,'kanan')): jaring('bulu_mata_'+n,*Sk(bulu_mata(K,s)),mat=hit); jaring('alis_'+n,*Sk(alis(K,bk,s,s>0)),mat=hit)
K.badan_muka_=K.badan_muka; V,F,UV=buat_rambut(K,bk); r=jaring('rambut',skala_kepala(V),F,UV,mat=bahan('rambut',(.016,.016,.021),.36)); jaring('cincin_rambut',*Sk(cincin_kepang(K)),mat=emas)
pickle.dump(dict(id_helai=K.id_helai,t_helai=K.t_helai,kepang=K.kepang,tangga=None),open('rambut.pkl','wb'))
O['badan'].data.materials.clear(); O['badan'].data.materials.append(bahan('kulit',(.60,.335,.225),.48,sss=.3))
for n in ('gelang_kiri','gelang_kanan','sepatu_kiri','sepatu_kanan','sol_kiri','sol_kanan','hias_emas','cincin_rambut'): tajam(O[n],32)
tajam(O['rambut'],50)
b_=O['badan'].data; import bmesh; bm=bmesh.new(); bm.from_mesh(b_); bmesh.ops.delete(bm,geom=[f for f in bm.faces if f.calc_center_median().z<.085],context='FACES'); bm.to_mesh(b_); bm.free()
bpy.ops.wm.save_as_mainfile(filepath='/home/claude/kaizen/tahap4.blend')
for k,(a,c,j,w,l) in enumerate(((15,(0,0,.90),6.2,480,90),(0,(0,0,1.60),1.5,560,100),(32,(0,0,1.60),1.5,560,100),(40,(.13,-.08,.13),1.3,560,90),(65,(.50,-.06,1.06),1.1,480,90))): kamera(a,c,j,l,.35 if k==3 else .1); foto(f'cek/f{k}.png',w,760,16)
