"""bahan PBR + AO panggang"""
import bpy, sys, time, cv2; from alat import *; from PIL import Image; from scipy.ndimage import gaussian_filter
T0=time.time(); bpy.ops.wm.open_mainfile(filepath='/home/claude/kaizen/tahap5.blend'); O=bpy.data.objects; TK='/home/claude/kaizen/tekstur/'
BAGIAN={'kepala':['kepala'],'tubuh':['badan','lengan_kiri','lengan_kanan','tangan_kiri','tangan_kanan','tungkai_kiri','tungkai_kanan'],'tunik':['tunik'],'ekor':['ekor_kiri','ekor_kanan','ekor_belakang','kerah'],'celana':['celana'],'sabuk':['sabuk','simpul','ekor_sabuk_a','ekor_sabuk_b'],
 'zirah':['sepatu_kiri','sepatu_kanan','gelang_kiri','gelang_kanan','sol_kiri','sol_kanan'],'rambut':['rambut']}
def gbr(n,warna): i=bpy.data.images.load(TK+n+'.png',check_existing=True); i.colorspace_settings.name='sRGB' if warna else 'Non-Color'; return i
def pbr(n,sss=0,pijar=0,normal=1.0):
    m=bpy.data.materials.new('K_'+n); m.use_nodes=True; t=m.node_tree; N=t.nodes; L=t.links; b=N['Principled BSDF']
    c=N.new('ShaderNodeTexImage'); c.image=gbr(n+'_warna',1); c.name='warna'; ao=N.new('ShaderNodeTexImage'); ao.image=gbr(n+'_orm',0); ao.name='orm'; s=N.new('ShaderNodeSeparateColor'); L.new(ao.outputs[0],s.inputs[0])
    L.new(c.outputs[0],b.inputs['Base Color']); L.new(s.outputs[1],b.inputs['Roughness']); L.new(s.outputs[2],b.inputs['Metallic'])
    nm=N.new('ShaderNodeTexImage'); nm.image=gbr(n+'_normal',0); nm.name='normal'; k=N.new('ShaderNodeNormalMap'); k.inputs['Strength'].default_value=normal; L.new(nm.outputs[0],k.inputs['Color']); L.new(k.outputs[0],b.inputs['Normal'])
    if sss: b.inputs['Subsurface Weight'].default_value=sss; b.inputs['Subsurface Radius'].default_value=(1,.32,.16); b.inputs['Subsurface Scale'].default_value=.010
    if pijar: e=N.new('ShaderNodeTexImage'); e.image=gbr(n+'_pijar',1); L.new(e.outputs[0],b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value=pijar
    return m
if __name__=='__main__':
    MT={n:pbr(n,.22 if n in('kepala','tubuh') else 0,2.2 if n=='zirah' else 0) for n in BAGIAN}
    for n,l in BAGIAN.items():
        for o in l:
            for q in (o,o+'_ringan'):
                if q in O: warnai(O[q],MT[n]); [setattr(p,'material_index',0) for p in O[q].data.polygons]
    for n in BAGIAN['kepala']+BAGIAN['tubuh']: m=O[n].modifiers.new('halus','SUBSURF'); m.levels=1; m.render_levels=2 if n=='kepala' or 'tangan' in n else 1
    for n in('ekor_kiri','ekor_kanan','ekor_belakang','ekor_sabuk_a','ekor_sabuk_b'): m=O[n].modifiers.new('tebal','SOLIDIFY'); m.thickness=.0024; m.offset=-1
    # AO
    s=bpy.context.scene; s.render.engine='CYCLES'; s.cycles.samples=24; s.world.light_settings.distance=.12; s.render.bake.margin=0; s.render.bake.use_clear=False
    for n,l in BAGIAN.items():
        W=1024; im=bpy.data.images.new('ao_'+n,W,W if n!='kepala' else 1365,float_buffer=False); im.generated_color=(1,1,1,1); nd=MT[n].node_tree.nodes.new('ShaderNodeTexImage'); nd.image=im; MT[n].node_tree.nodes.active=nd; nd.select=True
        for o in l:
            if n=='zirah' and o.endswith('kanan'): continue
            sm=[(m,m.show_render) for m in O[o].modifiers]; [setattr(m,'show_render',False) for m,_ in sm]; aktif(O[o]); bpy.ops.object.bake(type='AO',use_clear=False,margin=0); [setattr(m,'show_render',v) for m,v in sm]
        a=np.zeros(len(im.pixels),np.float32); im.pixels.foreach_get(a); a=a.reshape(im.size[1],W,4)[::-1,:,0]; M=np.load(TK+n+'_mask.npy'); H_,W_=M.shape
        a=np.asarray(Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8)).resize((W_,H_),Image.BILINEAR),np.float32)/255; m=M.astype(np.float32); g=gaussian_filter(a*m,2.5)/np.maximum(gaussian_filter(m,2.5),1e-3); g=np.where(M,g,1); g=cv2.morphologyEx(g.astype(np.float32),cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(15,15))) if n in('tunik','kepala','celana') else g; np.save(TK+n+'_ao.npy',g.astype(np.float16))
        orm=np.asarray(Image.open(TK+n+'_orm.png')).copy(); orm[...,0]=(g*255).astype(np.uint8); Image.fromarray(orm).save(TK+n+'_orm.png')
        w=np.asarray(Image.open(TK+n+'_warna.png'),np.float32); k=.35 if n in('kepala','tubuh') else .55; f=1-k*(1-np.clip(g*1.05,0,1)); w=w*np.stack([f**.8,f,f],-1) if n in('kepala','tubuh') else w*f[...,None]; Image.fromarray(np.clip(w,0,255).astype(np.uint8)).save(TK+n+'_warna.png')
        MT[n].node_tree.nodes.remove(nd); bpy.data.images.remove(im); print('ao',n,round(time.time()-T0,1))
    for n,f in(('tunik',(.60,.70,.70)),('ekor',(.60,.70,.70)),('sabuk',(.78,.62,.66))):          # hijau tua & marun
        p=TK+n+'_warna.png'; w=np.asarray(Image.open(p),np.float32); m=np.asarray(Image.open(TK+n+'_orm.png'),np.float32)[...,2:]/255; Image.fromarray(np.clip(w*(m+(1-m)*np.array(f)),0,255).astype(np.uint8)).save(p)
    p=TK+'kepala_warna.png'; w=np.asarray(Image.open(p)).copy(); H,W=w.shape[:2]; r=w[:int(.355*H),int(.70*W):].astype(np.float32); m=((r[...,0]-r[...,1])>45)&(r[...,1]<100); w[:int(.355*H),int(.70*W):]=np.where(m[...,None],r*.32,r).astype(np.uint8); Image.fromarray(w).save(p)
    for i in bpy.data.images:
        if i.filepath: i.reload()
    bpy.ops.wm.save_as_mainfile(filepath='/home/claude/kaizen/tahap6.blend')
