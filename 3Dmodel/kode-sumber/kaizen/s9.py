"""panggang lipatan kain ke normal map + ekspor GLB game"""
import bpy, sys, time, os, json, struct; from alat import *; from PIL import Image; from scipy.ndimage import gaussian_filter
VERSI='1.1'; RINGAN='--ringan' in sys.argv; T0=time.time(); TK='/home/claude/kaizen/tekstur/'; TG='/home/claude/kaizen/tekstur_game/'; os.makedirs(TG,exist_ok=True)

if RINGAN: TG='/home/claude/kaizen/tekstur_ringan/'; os.makedirs(TG,exist_ok=True)
bpy.ops.wm.open_mainfile(filepath='/home/claude/kaizen/tahap8.blend'); O=bpy.data.objects; ar=O['Kerangka_Kaizen']; s=bpy.context.scene; s.render.engine='CYCLES'
UK_={'kepala':(1152,1536),'tubuh':(1024,1024),'tunik':(1536,1536),'ekor':(1536,1536),'celana':(1024,1024),'sabuk':(1024,1024),'zirah':(1536,1536),'rambut':(1024,1024)}
UK={k:((640,854) if k=='kepala' else (a*2//5,b*2//5)) for k,(a,b) in UK_.items()} if RINGAN else UK_
if '--tanpa-panggang' not in sys.argv:
    for n in('tunik','celana'):
        hi,lo=O[n],O[n+'_ringan']; hi.hide_render=hi.hide_viewport=lo.hide_render=lo.hide_viewport=False; W=UK[n][0]; im=bpy.data.images.new('nb',W,W,float_buffer=False); im.colorspace_settings.name='Non-Color'; im.generated_color=(.5,.5,1,1)
        m=hi.data.materials[0]; m2=m.copy(); lo.data.materials.clear(); lo.data.materials.append(m2); nd=m2.node_tree.nodes.new('ShaderNodeTexImage'); nd.image=im
        for x in m2.node_tree.nodes: x.select=False
        nd.select=True; m2.node_tree.nodes.active=nd
        for q in bpy.context.selected_objects: q.select_set(False)
        hi.select_set(True); lo.select_set(True); bpy.context.view_layer.objects.active=lo; s.cycles.samples=4; b=s.render.bake; b.use_selected_to_active=True; b.cage_extrusion=.010; b.max_ray_distance=.022; b.margin=8; b.use_clear=True
        bpy.ops.object.bake(type='NORMAL',use_selected_to_active=True,cage_extrusion=.010,max_ray_distance=.022,margin=8,use_clear=True)
        a=np.zeros(len(im.pixels),np.float32); im.pixels.foreach_get(a); Image.fromarray((np.clip(a.reshape(W,W,4)[::-1,:,:3],0,1)*255+.5).astype(np.uint8)).save(TG+n+'_normal.png'); lo.data.materials.clear(); lo.data.materials.append(m); bpy.data.materials.remove(m2); print('panggang',n,round(time.time()-T0,1))
for n,(w,h) in UK.items():
    for k in('warna','orm','normal','pijar'):
        f=TK+f'{n}_{k}.png'
        if RINGAN and k=='normal' and n in('tunik','celana'): f='/home/claude/kaizen/tekstur_game/'+n+'_normal.png'
        elif not os.path.exists(f) or (k=='normal' and n in('tunik','celana')): continue
        i=Image.open(f).convert('RGB').resize((w,h),Image.LANCZOS)
        if k=='normal': a=np.asarray(i,np.float32)/127.5-1; a/=np.linalg.norm(a,axis=-1,keepdims=True); i=Image.fromarray(((a*.5+.5)*255+.5).astype(np.uint8))
        if n=='rambut' and k=='warna':          # serat rambut tetap terbaca di layar tanpa jejak sinar
            a=np.asarray(i,np.float32)/255; g=a.mean(-1); M_=np.asarray(Image.open(TK+'rambut_orm.png').resize((w,h)),np.float32)[...,0]/255; r_=g/np.maximum(gaussian_filter(g,24),1e-3); i=Image.fromarray((np.clip(np.stack([.92*np.ones_like(g),.97*np.ones_like(g),1.12*np.ones_like(g)],-1)*(.135*np.clip(r_,.4,2.2)**1.35*(.55+.45*M_))[...,None],0,1)*255).astype(np.uint8))
        i.save(TG+f'{n}_{k}.png')
Image.open(TK+'mata.png').resize((256,256) if RINGAN else (512,512),Image.LANCZOS).save(TG+'mata.png')
for o in list(O):
    if o.type in('LIGHT','CAMERA','EMPTY') or o.name=='latar': bpy.data.objects.remove(o)
for o in [o for o in O if o.name.endswith('_ringan')]: bpy.data.objects.remove(O[o.name[:-7]])
bpy.data.orphans_purge(do_local_ids=True,do_linked_ids=True,do_recursive=True)
for o in [o for o in O if o.name.endswith('_ringan')]:
    n=o.name[:-7]; o.name=n; o.data.name=n; o.hide_render=o.hide_viewport=False
for o in O:
    if o.type!='MESH': continue
    for m in list(o.modifiers):
        if m.type!='ARMATURE': o.modifiers.remove(m)
    for a in [a.name for a in o.data.attributes if a.name in('asal','jatuh')]: o.data.attributes.remove(o.data.attributes[a])
    o.data.name=o.name
if RINGAN:
    for q in('badan','tungkai_kiri','tungkai_kanan'): bpy.data.objects.remove(O[q])            # tertutup pakaian
    for o in O:
        if o.type!='MESH' or o.data.shape_keys or o.name.startswith('mata'): continue
        r=next((v for k,v in(('rambut',.42),('tunik',.38),('celana',.38),('sepatu',.40),('gelang',.40),('sol',.55),('hias',.60),('lis',.45),('lengan',.50),('tangan',.50),('ekor',.60),('sabuk',.40),('simpul',.45),('kerah',.45),('cincin',.40)) if o.name.startswith(k)),1)
        if r<1: aktif(o); m=o.modifiers.new('d','DECIMATE'); m.ratio=r; m.use_collapse_triangulate=True; bpy.ops.object.modifier_move_to_index(modifier='d',index=0); bpy.ops.object.modifier_apply(modifier='d')
grp=bpy.data.node_groups.new('glTF Material Output','ShaderNodeTree'); grp.interface.new_socket('Occlusion',in_out='INPUT',socket_type='NodeSocketFloat'); grp.nodes.new('NodeGroupInput')
for m in bpy.data.materials:
    if m.name.startswith('K_') and m.node_tree and 'orm' in m.node_tree.nodes:
        n=m.name[2:]; t=m.node_tree; [setattr(t.nodes[k],'image',bpy.data.images.load(TG+f'{n}_{k}.png')) for k in('warna','orm','normal')]
        for x in t.nodes:
            if x.type=='TEX_IMAGE' and x.image and x.image.name.startswith('zirah_pijar'): x.image=bpy.data.images.load(TG+'zirah_pijar.png'); x.image.colorspace_settings.name='sRGB'
        t.nodes['orm'].image.colorspace_settings.name=t.nodes['normal'].image.colorspace_settings.name='Non-Color'
        g=t.nodes.new('ShaderNodeGroup'); g.node_tree=grp; sp=next(x for x in t.nodes if x.type=='SEPARATE_COLOR'); t.links.new(sp.outputs[0],g.inputs[0]); b=t.nodes['Principled BSDF']; b.inputs['Subsurface Weight'].default_value=0
    m.use_backface_culling=m.name not in('K_ekor','K_sabuk','K_rambut','K_celana','K_tunik') and m.name.split('.')[0]!='emas' and m.name!='K_rongga'
    if m.name=='mata': m.node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=.14; next(x for x in m.node_tree.nodes if x.type=='TEX_IMAGE').image=bpy.data.images.load(TG+'mata.png')
BR={'K_kepala':'kulit_wajah','K_tubuh':'kulit_tubuh','K_tunik':'kain_tunik','K_ekor':'kain_ekor_tunik','K_celana':'kain_celana','K_sabuk':'kain_sabuk','K_zirah':'zirah_hitam','K_rambut':'rambut','K_gigi':'gigi','K_lidah':'lidah','hitam_bulu':'alis_bulu_mata','mata':'mata'}
em=[m for m in bpy.data.materials if m.name.split('.')[0]=='emas']; em[0].name='emas'
for o in O:
    if o.type=='MESH':
        for q in o.material_slots:
            if q.material in em[1:]: q.material=em[0]
for m in em[1:]: bpy.data.materials.remove(m)
for a,b in BR.items(): bpy.data.materials[a].name=b
ar.name='Kaizen'; ar.data.name='Kaizen'; aktif(ar)
for a in bpy.data.actions: a.name=a.name
tri=0
for o in O:
    if o.type=='MESH': o.data.calc_loop_triangles(); tri+=len(o.data.loop_triangles); print(f'{o.name:18s}{len(o.data.loop_triangles):7d}',end=' ')
print('\nsegitiga',tri)
f='/home/claude/kaizen/hasil/kaizen_%s.glb'%('ringan_mentah' if RINGAN else 'mentah'); os.makedirs('hasil',exist_ok=True)
bpy.ops.export_scene.gltf(filepath=f,export_format='GLB',export_image_format='JPEG',export_image_quality=80 if RINGAN else 88,export_animations=True,export_animation_mode='ACTIONS',export_force_sampling=True,export_frame_step=1,export_optimize_animation_size=True,export_morph=True,export_morph_normal=not RINGAN,export_skins=True,export_yup=True,export_tangents=False,export_apply=False,export_def_bones=False,export_extras=False,export_influence_nb=4,export_reset_pose_bones=True,export_morph_animation=False)
print('ukuran',os.path.getsize(f)/1e6,round(time.time()-T0,1))
