"""rig, bobot, morph wajah"""
import bpy, pickle, time; from badan import *; from alat import *; from rambut import *; from mathutils import Matrix
T0=time.time(); K=badan_akhir(); bpy.ops.wm.open_mainfile(filepath='/home/claude/kaizen/tahap6.blend'); O=bpy.data.objects; J=K.J
SISI={'l':'kiri','r':'kanan'}
def nama(n):
    if n[-2:] in('_l','_r'):
        d,s=n[:-2],SISI[n[-1]]; p={'clavicle':'bahu','upperarm':'lengan_atas','lowerarm':'lengan_bawah','hand':'tangan','thigh':'paha','calf':'betis','foot':'kaki','ball':'ujung_kaki'}
        if d in p: return p[d]+'_'+s
        a,k=d.split('_0'); return {'thumb':'jempol','index':'telunjuk','middle':'jari_tengah','ring':'jari_manis','pinky':'kelingking'}[a]+'_'+k+'_'+s
    return {'Root':'akar','pelvis':'pinggul','spine_01':'perut','spine_02':'badan','spine_03':'dada','neck_01':'leher','head':'kepala'}[n]
NB=[nama(n) for n in K.nama]; W=K.W
# ---------------- kerangka ----------------
T={'akar':(None,(0,0,0),(0,0,.15)),'pinggul':('akar',J['pelvis'],J['spine-4']),'perut':('pinggul',J['spine-4'],J['spine-3']),'badan':('perut',J['spine-3'],J['spine-2']),'dada':('badan',J['spine-2'],(0,-.005,1.42)),'leher':('dada',J['neck'],J['head']),'kepala':('leher',J['head'],(0,-.045,1.80))}
sk1=lambda p: skala_kepala(np.array([p]))[0]
for s,n in SISI.items():
    sg=1 if s=='l' else -1; j=lambda q: J[f'{s}-{q}']
    T[f'bahu_{n}']=('dada',j('clavicle'),j('shoulder')); T[f'lengan_atas_{n}']=(f'bahu_{n}',j('shoulder'),j('elbow')); T[f'lengan_bawah_{n}']=(f'lengan_atas_{n}',j('elbow'),j('hand')); T[f'tangan_{n}']=(f'lengan_bawah_{n}',j('hand'),(j('hand')+j('finger-3-1'))/2)
    for k,f in enumerate(('jempol','telunjuk','jari_tengah','jari_manis','kelingking'),1):
        for q in(1,2,3): T[f'{f}_{q}_{n}']=(f'tangan_{n}' if q==1 else f'{f}_{q-1}_{n}',j(f'finger-{k}-{q}'),j(f'finger-{k}-{q+1}'))
    T[f'paha_{n}']=('pinggul',j('upper-leg'),j('knee')); T[f'betis_{n}']=(f'paha_{n}',j('knee'),j('ankle')); T[f'kaki_{n}']=(f'betis_{n}',j('ankle'),j('foot-1')); T[f'ujung_kaki_{n}']=(f'kaki_{n}',j('foot-1'),j('foot-1')+np.array([0,-.07,0]))
    T[f'mata_{n}']=('kepala',sk1(PM*[sg,1,1]),sk1(PM*[sg,1,1]+np.array([0,-.03,0])))
    T[f'kain_depan_{n}']=(f'paha_{n}',np.array([sg*.095,-.115,.98]),np.array([sg*.10,-.16,.66])); T[f'kain_belakang_{n}']=(f'paha_{n}',np.array([sg*.085,.105,.98]),np.array([sg*.09,.15,.68]))
ak=np.radians(-40); T['sabuk_ekor_1']=('pinggul',np.array([-.115,-.145,1.02]),np.array([-.12,-.165,.88])); T['sabuk_ekor_2']=('sabuk_ekor_1',T['sabuk_ekor_1'][2],np.array([-.12,-.175,.74])); T['sabuk_ekor_3']=('sabuk_ekor_2',T['sabuk_ekor_2'][2],np.array([-.12,-.18,.58]))
kp=skala_kepala(K_k:=pickle.load(open('rambut.pkl','rb'))['kepang'])
T['rambut_depan']=('kepala',np.array([.0,-.115,1.735]),np.array([.03,-.165,1.66])); T['rambut_atas_1']=('kepala',np.array([.02,-.04,1.78]),np.array([.075,-.045,1.785])); T['rambut_atas_2']=('rambut_atas_1',T['rambut_atas_1'][2],np.array([.115,-.05,1.735])); T['rambut_belakang']=('kepala',np.array([.01,.055,1.66]),np.array([.04,.115,1.53])); T['kepang_1']=('kepala',kp[0],kp[2]); T['kepang_2']=('kepang_1',kp[2],kp[4])
ad=bpy.data.armatures.new('Kerangka_Kaizen'); ar=bpy.data.objects.new('Kerangka_Kaizen',ad); bpy.context.scene.collection.objects.link(ar); aktif(ar); bpy.ops.object.mode_set(mode='EDIT')
for n,(p,h,t) in T.items(): e=ad.edit_bones.new(n); e.head=Vector(h); e.tail=Vector(t); e.roll=0; e.parent=ad.edit_bones[p] if p else None
for n in('kiri','kanan'):
    for q in('lengan_atas_','lengan_bawah_','tangan_'): ad.edit_bones[q+n].align_roll(Vector((0,-1,0)))
bpy.ops.object.mode_set(mode='OBJECT'); ar.show_in_front=True; ad.display_type='STICK'
# ---------------- bobot ----------------
IX={n:i for i,n in enumerate(T)}; nT=len(T)
Wb=np.zeros((len(W),nT)); 
for j_,n in enumerate(NB): Wb[:,IX[n]]=W[:,j_]
def pasang(o,Q):
    o.vertex_groups.clear(); Q=Q.copy(); k=np.argsort(-Q,1)[:,4:]; np.put_along_axis(Q,k,0,1); Q[Q<.004]=0; Q/=np.maximum(Q.sum(1,keepdims=True),1e-9); assert (Q.sum(1)>.99).all(),o.name; grup(o,Q,list(T))
    for m in [m for m in o.modifiers if m.type=='ARMATURE']: o.modifiers.remove(m)
    m=o.modifiers.new('Kerangka','ARMATURE'); m.object=ar; aktif(o)
    while o.modifiers[0].name!=m.name: bpy.ops.object.modifier_move_up(modifier=m.name)
    o.parent=ar
def satu(n,k): Q=np.zeros((k,nT)); Q[:,IX[n]]=1; return Q
def dekat(V,Vs,Ws,k=6): d,i=cKDTree(Vs).query(V,k=k); w=1/(d+1e-4)**2; w/=w.sum(1,keepdims=True); return (Ws[i]*w[...,None]).sum(1)
def grup_np(o):
    Q=np.zeros((len(o.data.vertices),nT)); g=[IX[nama(v.name)] if v.name not in IX else IX[v.name] for v in o.vertex_groups]
    for v in o.data.vertices:
        for e in v.groups: Q[v.index,g[e.group]]+=e.weight
    return Q
for n in('kepala','badan','lengan_kiri','lengan_kanan','tangan_kiri','tangan_kanan','tungkai_kiri','tungkai_kanan'):
    o=O[n]; i=np.zeros(len(o.data.vertices),np.int32); o.data.attributes['asal'].data.foreach_get('value',i); pasang(o,Wb[i])
for q_ in('kerah','lis_leher','lis_lengan_kiri','lis_lengan_kanan','cincin_rambut','hias_emas','alis_kiri','alis_kanan','bulu_mata_kiri','bulu_mata_kanan'):
    aktif(O[q_]); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.normals_make_consistent(inside=False); bpy.ops.object.mode_set(mode='OBJECT')
for q_ in('mata_kiri','mata_kanan'):
    me_=O[q_].data
    if np.mean([p.normal.y for p in me_.polygons])>0: me_.flip_normals()
semua=[o.name for o in O if o.type=='MESH' and o.name!='latar']
def haluskan_bobot(o,Q,n=3):
    E=np.zeros(len(o.data.edges)*2,np.int32); o.data.edges.foreach_get('vertices',E); E=E.reshape(-1,2); m=coo_matrix((np.ones(len(E)*2),(np.r_[E[:,0],E[:,1]],np.r_[E[:,1],E[:,0]])),(len(Q),)*2).tocsr(); d=np.maximum(np.asarray(m.sum(1)),1)
    for _ in range(n): Q=.5*Q+.5*(m@Q)/d
    return Q
WT={}
for n in('celana','tunik'):
    for q in(n+'_ringan',n):
        o=O[q]; Q=grup_np(o); Q=haluskan_bobot(o,Q,3 if 'ringan' in q else 8); WT[q]=(titik(o),Q); pasang(o,Q)
Vt,Wt=WT['tunik']; Vc_,Wc_=WT['celana']
kain=[IX['kain_depan_kiri'],IX['kain_depan_kanan'],IX['kain_belakang_kiri'],IX['kain_belakang_kanan']]
for n in('ekor_kiri','ekor_kanan','ekor_belakang'):
    for q in(n,n+'_ringan'):
        o=O[q]; V=titik(o); s=np.zeros(len(V),np.float32); o.data.attributes['jatuh'].data.foreach_get('value',s); ac=smooth(.03,.08,s)[:,None]; a=dekat(V,Vt,Wt)*(1-ac)+dekat(V,Vc_,Wc_,10)*ac; a=haluskan_bobot(o,a,2 if 'ringan' in q else 5); w=smooth(.12,.36,s)[:,None]; kr=smooth(-.055,.055,V[:,0]); bl=smooth(-.06,.07,V[:,1]+.01)
        if n=='ekor_kiri': kr=smooth(-.13,-.02,V[:,0]); bl=smooth(.035,.12,V[:,1])
        if n=='ekor_kanan': kr=smooth(-.06,.06,V[:,0])*0; bl=smooth(.035,.12,V[:,1])
        if n=='ekor_belakang': bl=np.maximum(smooth(.0,.06,V[:,1]),.55)
        Q=np.zeros_like(a); Q[:,kain[0]]=kr*(1-bl); Q[:,kain[1]]=(1-kr)*(1-bl); Q[:,kain[2]]=kr*bl; Q[:,kain[3]]=(1-kr)*bl; pasang(o,a*(1-w)+Q*w)
for n in('kerah','lis_leher','lis_lengan_kiri','lis_lengan_kanan','hias_emas','sabuk','simpul'): o=O[n]; V=titik(o); Q=dekat(V,Vt,Wt,8); pasang(o,haluskan_bobot(o,Q,2) if n!='hias_emas' else Q)
for n in('ekor_sabuk_a','ekor_sabuk_b'):
    for q in(n,n+'_ringan'):
        o=O[q]; V=titik(o); s=np.zeros(len(V),np.float32); o.data.attributes['jatuh'].data.foreach_get('value',s); a=dekat(V,Vt,Wt); Q=np.zeros_like(a); b1=smooth(0,.06,s); b2=smooth(.08,.18,s); b3=smooth(.20,.32,s)
        Q=a*(1-b1)[:,None]; Q[:,IX['sabuk_ekor_1']]+=b1*(1-b2); Q[:,IX['sabuk_ekor_2']]+=b1*b2*(1-b3); Q[:,IX['sabuk_ekor_3']]+=b1*b2*b3; pasang(o,Q)
ib=np.unique(np.concatenate([list(f) for f in K.badan_muka]))
for n in('kiri','kanan'):
    o=O['gelang_'+n]; pasang(o,satu('lengan_bawah_'+n,len(o.data.vertices)))
    sg=1 if n=='kiri' else -1; kk=ib[(B_:=K.B)[ib,2]<.36]; kk=kk[K.B[kk,0]*sg>0]
    for q in('sepatu_','sol_'):
        o=O[q+n]; V=titik(o); a=np.zeros((len(V),nT)); z,y=V[:,2],V[:,1]; bt_=smooth(.085,.135,z)*(1 if q=='sepatu_' else 0); uj=smooth(-.105,-.165,y)*(1-bt_); a[:,IX['betis_'+n]]=bt_; a[:,IX['ujung_kaki_'+n]]=uj; a[:,IX['kaki_'+n]]=1-bt_-uj; pasang(o,a)
    pasang(O['mata_'+n],satu('mata_'+n,len(O['mata_'+n].data.vertices)))
    for q in('bulu_mata_','alis_'): pasang(O[q+n],satu('kepala',len(O[q+n].data.vertices)))
o=O['rambut']; V=titik(o); ih=np.array(pickle.load(open('rambut.pkl','rb'))['id_helai']); th_=np.array(pickle.load(open('rambut.pkl','rb'))['t_helai']); Q=satu('kepala',len(V)); nh=ih.max()+1
for h in range(nh):
    i=np.where(ih==h)[0]; t=th_[i]; r=V[i[t<=0]].mean(0)-sk1(PUSAT); az=np.degrees(np.arctan2(r[0],-r[1])); el=np.degrees(np.arcsin(r[2]/np.linalg.norm(r))); 
    if h==nh-2: b1=smooth(.15,.45,t); b2=smooth(.45,.70,t); Q[i,IX['kepala']]=1-b1; Q[i,IX['kepang_1']]=b1*(1-b2); Q[i,IX['kepang_2']]=b1*b2; continue
    if h==nh-1: continue
    w=smooth(.45,1,t)*.70
    if el>57 or (el>40 and abs(az)>62): b2=smooth(.55,1,t); Q[i,IX['kepala']]=1-w; Q[i,IX['rambut_atas_1']]=w*(1-b2); Q[i,IX['rambut_atas_2']]=w*b2
    else: q='rambut_depan' if abs(az)<62 else 'rambut_belakang'; Q[i,IX['kepala']]=1-w; Q[i,IX[q]]=w
pasang(o,Q); o=O['cincin_rambut']; pasang(o,satu('kepang_2',len(o.data.vertices)))
# ---------------- gigi & lidah ----------------
def dari_grup(nm,gr,mat):
    fs=[i for i in range(len(K.F)) if K.G[i] in gr]; u,V,F=padat(K.B,[K.F[i] for i in fs]); o=jaring(nm,V,F,[tuple(K.VT[t]) for i in fs for t in K.FT[i]],mat=mat); o.data.attributes.new('asal','INT','POINT').data.foreach_set('value',u.astype(np.int32)); pasang(o,satu('kepala',len(V))); return o
dari_grup('gigi',('helper-upper-teeth','helper-lower-teeth'),bahan('K_gigi',(.80,.77,.71),.25)); dari_grup('lidah',('helper-tongue',),bahan('K_lidah',(.42,.12,.12),.4))
for q_,w_ in(('gigi',(.62,.58,.52)),('lidah',(.17,.040,.042))):
    o=O[q_]; V=titik(o); y0=V[:,1].min(); g_=(1-.95*smooth(.002,.014,V[:,1]-y0))*(1-.9*smooth(.010,.022,np.abs(V[:,0]))) if q_=='gigi' else 1-.8*smooth(.0,.03,V[:,1]-y0); ca=o.data.color_attributes.new('Warna','FLOAT_COLOR','POINT'); ca.data.foreach_set('color',np.c_[g_[:,None]*np.array(w_),np.ones(len(V))].astype(np.float32).ravel()); m_=o.data.materials[0]; n_=m_.node_tree.nodes.new('ShaderNodeVertexColor'); n_.layer_name='Warna'; b_=m_.node_tree.nodes['Principled BSDF']; m_.node_tree.links.new(n_.outputs[0],b_.inputs['Base Color']); b_.inputs['Roughness'].default_value=.35 if q_=='gigi' else .75; b_.inputs['Specular IOR Level'].default_value=.25
# ---------------- morph ----------------
def kunci_bentuk(o,nm,V):
    if not o.data.shape_keys: o.shape_key_add(name='Dasar',from_mix=False)
    k=o.shape_key_add(name=nm,from_mix=False); k.data.foreach_set('co',np.asarray(V,np.float32).ravel()); k.value=0
def asal(o): i=np.zeros(len(o.data.vertices),np.int32); o.data.attributes['asal'].data.foreach_get('value',i); return i
X1='expression/units/caucasian/'; kep=O['kepala']; ia=asal(kep); dasar_=titik(kep); org=[O['kepala'],O['gigi'],O['lidah']]
EKS={'mulut_A':[('mouth-compression',.35)],'mulut_B':[('mouth-part-later',.55),('mouth-open',.10)],'mulut_C':[('mouth-open',.26)],'mulut_D':[('mouth-open',.62)],'mulut_E':[('mouth-open',.34),('mouth-pursing',.45)],'mulut_F':[('mouth-pursing',.80),('mouth-protusion',.30),('mouth-open',.10)],'mulut_G':[('mouth-compression',.20),('mouth-elevation',.30),('mouth-open',.07)],'mulut_H':[('mouth-open',.36),('mouth-retraction',.20)],
 'senyum':[('mouth-corner-puller',.75)],'tawa':[('mouth-corner-puller',.80),('mouth-open',.45)],'cemberut':[('mouth-depression',.70)]}
muka_only=smooth(1.605,1.590,K.Bk[:,2])         # morph mulut tidak mengubah mata
for nm,e in EKS.items():
    K2=badan_akhir([(X1+p,w) for p,w in e]); dV=(K2.B-K.B)*muka_only[:,None]
    for o in org: kunci_bentuk(o,nm,titik(o)+dV[asal(o)])
print('mulut',time.time()-T0)
QA,QB=lengkung(ATAS,200),lengkung(BAWAH,200)
def kedip(P,k=1.0,senyum=0):
    P=P.copy(); sg=np.sign(P[:,0]); x=np.abs(P[:,0]); z=P[:,2]; y=P[:,1]; dl=(x>ATAS[0,0]-.0005)&(x<ATAS[-1,0]+.007)&(y<-.085); xq=np.clip(x,ATAS[0,0],ATAS[-1,0]); zu=np.interp(xq,QA[:,0],QA[:,1]); zl=np.interp(xq,QB[:,0],QB[:,1]); zc=zl+(zu-zl)*(.10 if not senyum else .30); f=np.where(z>=(zu+zl)/2,smooth(.0165,.0,z-zu),0); fb=np.where(z<(zu+zl)/2,smooth(.012,0,zl-z),0)
    dz=np.where(dl,(zc-zu)*f+(zc-zl)*fb,0)*k; z2=z+dz; dy=di_bola(np.stack([x,z2],1))-di_bola(np.stack([x,z],1)); P[:,1]+=np.where(dl,dy*np.maximum(f,fb)*k,0); P[:,1]-=np.where(dl,.0007*np.sin(np.pi*np.clip(f,0,1))*k,0); P[:,2]=z2; return P
bk0=K.Bk[ia]; keS=lambda P: skala_kepala(P)
for n,sg in(('kanan',-1),('kiri',1)):
    d=kedip(bk0); m=bk0[:,0]*sg>0; Q=np.where(m[:,None],d,bk0); kunci_bentuk(kep,'kedip_'+n,keS(Q)); o=O['bulu_mata_'+n]; V=bulu_mata(K,sg)[0]; kunci_bentuk(o,'kedip_'+n,keS(kedip(V)))
Q=kedip(bk0,.55,1); kunci_bentuk(kep,'mata_senyum',keS(Q)); 
for n,sg in(('kanan',-1),('kiri',1)): kunci_bentuk(O['bulu_mata_'+n],'mata_senyum',keS(kedip(bulu_mata(K,sg)[0],.55,1)))
def alis_gerak(P,fn): x=np.abs(P[:,0]); g=np.exp(-((P[:,2]-1.620)/.013)**2)*smooth(.075,.055,x)*(P[:,1]<-.07); Q=P.copy(); Q[:,2]+=fn(x)*g; return Q
class KK: pass
kk_=KK(); kk_.__dict__.update(K.__dict__); bk_=pohon(K.Bk,K.badan_muka)
for nm,fn in(('alis_naik',lambda x: .0055+0*x),('alis_marah',lambda x: np.interp(x,[0,.012,.035,.06],[-.0058,-.0058,-.0008,.0050])),('alis_sedih',lambda x: np.interp(x,[0,.012,.035,.06],[.0092,.0085,.0015,-.0055]))):
    kunci_bentuk(kep,nm,keS(alis_gerak(bk0,fn)))
    for n,sg in(('kanan',-1),('kiri',1)): V=alis(K,bk_,sg,sg>0)[0]; Q=V.copy(); Q[:,2]+=fn(np.abs(V[:,0])); kunci_bentuk(O['alis_'+n],nm,keS(Q))
bpy.ops.wm.save_as_mainfile(filepath='/home/claude/kaizen/tahap7.blend'); pickle.dump({n:(p,np.array(h,float),np.array(t,float)) for n,(p,h,t) in T.items()},open('tulang.pkl','wb')); print('rig',len(T),'tulang',time.time()-T0)
