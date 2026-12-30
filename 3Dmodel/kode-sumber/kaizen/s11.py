"""berkas .blend rapi: versi halus + rig + klip + tekstur tertanam"""
import bpy, os; from alat import *; from PIL import Image
TK='/home/claude/kaizen/tekstur/'; TB='/home/claude/kaizen/tekstur_blend/'; os.makedirs(TB,exist_ok=True)
for f in os.listdir(TK):
    if f.endswith('.png'): i=Image.open(TK+f).convert('RGB'); (i if max(i.size)<=2304 else i.resize((1536,2048),Image.LANCZOS)).save(TB+f[:-4]+'.jpg',quality=93,subsampling=0)
bpy.ops.wm.open_mainfile(filepath='/home/claude/kaizen/tahap8.blend'); O=bpy.data.objects
for o in [o for o in O if o.name.endswith('_ringan')]: bpy.data.objects.remove(o)
for m in bpy.data.materials:
    if not m.node_tree: continue
    for x in m.node_tree.nodes:
        if x.type=='TEX_IMAGE' and x.image:
            n=os.path.basename(x.image.filepath)[:-4]; cs=x.image.colorspace_settings.name; i=bpy.data.images.load(TB+n+'.jpg',check_existing=True); i.name=n; i.colorspace_settings.name=cs; i.pack(); x.image=i
BR={'K_kepala':'kulit_wajah','K_tubuh':'kulit_tubuh','K_tunik':'kain_tunik','K_ekor':'kain_ekor_tunik','K_celana':'kain_celana','K_sabuk':'kain_sabuk','K_zirah':'zirah_hitam','K_rambut':'rambut_hitam','K_gigi':'gigi','K_lidah':'lidah','hitam_bulu':'alis_bulu_mata'}
for a,b in BR.items():
    if a in bpy.data.materials: bpy.data.materials[a].name=b
bpy.data.orphans_purge(do_local_ids=True,do_linked_ids=True,do_recursive=True)
KO={'Tubuh':('kepala','badan','lengan','tangan','tungkai','mata','alis','bulu','gigi','lidah','rongga'),'Rambut':('rambut','cincin'),'Pakaian':('tunik','ekor_ki','ekor_ka','ekor_be','celana','kerah'),'Aksesori':('sabuk','simpul','ekor_sabuk','gelang','sepatu','sol','hias','lis')}; sc=bpy.context.scene.collection; C={k:bpy.data.collections.new(k) for k in(*KO,'Studio')}; [sc.children.link(c) for c in C.values()]
for o in list(sc.objects):
    if o.type=='ARMATURE': continue
    k=next((k for k,p in KO.items() if o.type=='MESH' and o.name.startswith(p)),'Studio'); k='Aksesori' if o.name.startswith('ekor_sabuk') else k; sc.objects.unlink(o); C[k].objects.link(o)
s=bpy.context.scene; kamera(35,(0,-.02,.915),5.12,85,.16); s.render.resolution_x,s.render.resolution_y=1200,1600; s.cycles.samples=72; s.render.engine='CYCLES'; s.render.filepath='//kaizen_render.png'
bpy.ops.wm.save_as_mainfile(filepath='/home/claude/kaizen/hasil/kaizen.blend',compress=True); print('blend',os.path.getsize('/home/claude/kaizen/hasil/kaizen.blend')/1e6,{k:len(c.objects) for k,c in C.items()},[a.name for a in bpy.data.actions])
