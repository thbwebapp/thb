"""morph berkedip/bicara ke klip GLB + data .json"""
import json,struct,numpy as np,sys
src,out=sys.argv[1:3]; b=open(src,'rb').read(); n=struct.unpack_from('<I',b,12)[0]; G=json.loads(b[20:20+n]); B=bytearray(b[28+n:]); 
while len(B)%4: B.append(0)
def acc(a,tipe):
    a=np.asarray(a,np.float32); o=len(B); B.extend(a.tobytes()); G['bufferViews'].append({'buffer':0,'byteOffset':o,'byteLength':a.nbytes}); d={'bufferView':len(G['bufferViews'])-1,'componentType':5126,'count':int(a.size),'type':tipe}
    if tipe=='SCALAR' and a.size and a.min()>=0 and (np.diff(a)>0).all(): d['min']=[float(a.min())]; d['max']=[float(a.max())]
    G['accessors'].append(d); return len(G['accessors'])-1
def kedip(t0): return [(t0,0),(t0+.07,1),(t0+.11,1),(t0+.22,0)]
def dua(ks): return {'kedip_kiri':ks,'kedip_kanan':ks}
bic=[]; seq=['A','C','D','B','E','A','C','F','D','H','B','A','A','E','C','D','G','C','B','A']; t=.30
M={k:[] for k in 'ABCDEFGH'}
for i,k in enumerate(seq): M[k]+= [(t-.09,0),(t,.85),(t+.09,0)]; t+=.13
def rapi(k):          # gabung kunci segitiga yang tumpang tindih -> cuplik tiap 1/30 s
    T=np.arange(0,3.2001,1/30); v=np.zeros_like(T)
    for i in range(0,len(k),3): v=np.maximum(v,np.interp(T,[q[0] for q in k[i:i+3]],[q[1] for q in k[i:i+3]]))
    return list(zip(T,v))
KL={'Diam':dua(kedip(1.1)+kedip(3.0)),'Duduk':dua(kedip(.8)+kedip(2.9)),'Bicara':{**dua(kedip(.7)+kedip(2.3)),**{f'mulut_{k}':rapi(v) for k,v in M.items() if v},'alis_naik':[(0,0),(.9,.6),(1.4,.1),(1.9,.7),(2.6,0),(3.2,0)]},
 'Lambai':{**dua(kedip(1.9)),'senyum':[(0,0),(.4,.9),(2.2,.9),(2.6,0)],'alis_naik':[(0,0),(.4,.5),(2.2,.5),(2.6,0)]},'Hormat':{**dua([(0,0),(1.0,0),(1.2,1),(1.5,1),(1.75,0),(2.6,0)])},
 'Kuda_kuda':{'alis_marah':[(0,.7),(1.6,.7)]},'Pukul':{'alis_marah':[(0,.7),(.25,1),(.68,1),(1.25,.7)],'mulut_B':[(0,0),(.55,0),(.68,.8),(.85,.3),(1.1,0),(1.25,0)]},'Tendang':{'alis_marah':[(0,.7),(.5,1),(1.6,.7)],'mulut_C':[(0,0),(.40,0),(.51,.9),(.72,.2),(1,0),(1.6,0)]},'Lari':{'alis_marah':[(0,.3),(.7,.3)]}}
simp={G['nodes'][i]['name']:i for i in range(len(G['nodes'])) if 'name' in G['nodes'][i] and 'mesh' in G['nodes'][i]}
for an in G['animations']:
    L=max(G['accessors'][s['input']]['max'][0] for s in an['samplers']); kv=KL.get(an['name'],{})
    for nm,i in simp.items():
        ms=G['meshes'][G['nodes'][i]['mesh']]; tn=(ms.get('extras') or {}).get('targetNames') 
        if not tn: continue
        ad={k:v for k,v in kv.items() if k in tn}
        T=sorted({0.,round(float(L),4)}|{round(min(max(q[0],0),L),4) for v in ad.values() for q in v}); W=np.zeros((len(T),len(tn)))
        for k,v in ad.items():
            v=sorted(v); 
            if v[0][0]>0: v=[(0,v[0][1] if v[0][0]<1e-6 else 0)]+v
            W[:,tn.index(k)]=np.interp(T,[q[0] for q in v],[q[1] for q in v])
        an['samplers'].append({'input':acc(T,'SCALAR'),'output':acc(W.ravel(),'SCALAR'),'interpolation':'LINEAR'}); an['channels'].append({'sampler':len(an['samplers'])-1,'target':{'node':i,'path':'weights'}})
urut=['Diam','Jalan','Lari','Lompat','Lambai','Duduk','Bicara','Kuda_kuda','Pukul','Tendang','Hormat']; G['animations'].sort(key=lambda a:urut.index(a['name'])); G['buffers'][0]['byteLength']=len(B)
G['asset'].update(generator='Kaizen v1.1 (Blender 5.3)',copyright='Rancangan orisinal Kaizen; anatomi dasar CC0 (MakeHuman)')
ak=[i for i,n_ in enumerate(G['nodes']) if any('mesh' in G['nodes'][c] for c in n_.get('children',[]))]
for i in ak:
    ms_=[c for c in G['nodes'][i]['children'] if 'mesh' in G['nodes'][c]]; G['nodes'][i]['children']=[c for c in G['nodes'][i]['children'] if c not in ms_]; G['scenes'][0]['nodes']+=ms_
j=json.dumps(G,separators=(',',':'),ensure_ascii=False).encode(); j+=b' '*(-len(j)%4); open(out,'wb').write(struct.pack('<4sII',b'glTF',2,28+len(j)+len(B))+struct.pack('<I4s',len(j),b'JSON')+j+struct.pack('<I4s',len(B),b'BIN\0')+bytes(B))
sk=G['skins'][0]; info=dict(nama=out.split('/')[-1].replace('.glb',''),versi='1.1',jenis='karakter',tinggi_m=1.75,segitiga=sum(G['accessors'][p['indices']]['count']//3 for m in G['meshes'] for p in m['primitives']),jaring=[m['name'] for m in G['meshes']],tulang=[G['nodes'][i]['name'] for i in sk['joints']],klip={a['name']:round(max(G['accessors'][s['input']]['max'][0] for s in a['samplers']),2) for a in G['animations']},kecepatan={'Jalan':1.25,'Lari':3.7},morph=(next(m for m in G['meshes'] if m['name']=='kepala')['extras']['targetNames']))
json.dump(info,open(out.replace('.glb','.json'),'w'),ensure_ascii=False,indent=1); print(info['segitiga'],'segitiga',len(info['tulang']),'tulang',info['klip'],len(info['morph']),'morph',round((28+len(j)+len(B))/1e6,2),'MB'); print(info['jaring'])
