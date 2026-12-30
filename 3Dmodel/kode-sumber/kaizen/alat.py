import bpy, numpy as np, math
from mathutils import Vector, Matrix
def bersih():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    import addon_utils; addon_utils.enable('cycles',default_set=True)
def jaring(nama,V,F,uv=None,halus=True,mat=None):
    m=bpy.data.meshes.new(nama); m.from_pydata([tuple(map(float,v)) for v in V],[],[tuple(map(int,f)) for f in F]); m.update()
    if uv is not None:
        l=m.uv_layers.new(name='UVMap'); l.data.foreach_set('uv',np.asarray(uv,np.float32).ravel())
    o=bpy.data.objects.new(nama,m); bpy.context.scene.collection.objects.link(o)
    if halus: m.shade_smooth()
    if mat: m.materials.append(mat)
    return o
def bahan(nama,warna,kasar=.6,logam=0,sss=0,pijar=None,kuat=0,mantel=0):
    m=bpy.data.materials.new(nama); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']
    if isinstance(warna,str): warna=hexa(warna)
    b.inputs['Base Color'].default_value=(*warna,1); b.inputs['Roughness'].default_value=kasar; b.inputs['Metallic'].default_value=logam
    if sss: b.inputs['Subsurface Weight'].default_value=sss; b.inputs['Subsurface Radius'].default_value=(1,.35,.2); b.inputs['Subsurface Scale'].default_value=.012
    if pijar: b.inputs['Emission Color'].default_value=(*(hexa(pijar) if isinstance(pijar,str) else pijar),1); b.inputs['Emission Strength'].default_value=kuat
    if mantel: b.inputs['Coat Weight'].default_value=mantel
    return m
def hexa(h):
    c=np.array([int(h[i:i+2],16) for i in (1,3,5)])/255; return tuple(np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4))
def area(nama,pos,ke,ukuran,daya,warna=(1,1,1)):
    l=bpy.data.lights.new(nama,'AREA'); l.energy=daya; l.size=ukuran; l.color=warna
    o=bpy.data.objects.new(nama,l); o.location=pos; o.rotation_euler=(Vector(ke)-Vector(pos)).to_track_quat('-Z','Y').to_euler(); bpy.context.scene.collection.objects.link(o); return o
def studio(latar=.42,lantai=True):
    s=bpy.context.scene; w=bpy.data.worlds.new('W'); s.world=w; w.use_nodes=True
    w.node_tree.nodes['Background'].inputs[0].default_value=(.78,.84,.92,1); w.node_tree.nodes['Background'].inputs[1].default_value=.28
    e=bpy.data.objects.new('panggung',None); s.collection.objects.link(e)
    L=[area('kunci',(-2.4,-3.2,3.3),(0,0,1.15),1.5,185,(1,.94,.86)),area('isi',(3.2,-2.4,1.7),(0,0,1),2.4,42,(.80,.89,1)),area('tepi1',(1.9,2.4,2.9),(0,0,1.25),.9,95,(.80,.92,1)),area('tepi2',(-2.3,2.2,2.0),(0,0,1.1),.9,80,(1,.90,.78))]
    if lantai:
        n=24; prof=[(-9,0)]+[(3.4+1.8*math.sin(a),1.8-1.8*math.cos(a)) for a in np.linspace(0,math.pi/2,n)]+[(5.2,9)]
        V=[(x,y,z) for y,z in prof for x in (-14,14)]; F=[(2*i,2*i+1,2*i+3,2*i+2) for i in range(len(prof)-1)]
        L.append(jaring('latar',V,F,mat=bahan('latar',(latar,latar*1.01,latar*1.03),.9)))
    for o in L: o.parent=e
    return e
def kamera(sudut=0,pusat=(0,0,.88),jarak=6,lensa=85,tinggi=0.12):
    s=bpy.context.scene; c=s.camera; e=bpy.data.objects['panggung']
    if not c:
        c=bpy.data.objects.new('kam',bpy.data.cameras.new('kam')); s.collection.objects.link(c); s.camera=c; c.parent=e
    a=math.radians(sudut); e.rotation_euler=(0,0,a); R=Matrix.Rotation(-a,3,'Z'); p=R@Vector(pusat); c.location=p+Vector((0,-jarak,tinggi*jarak/6)); c.data.lens=lensa; c.data.sensor_fit='VERTICAL'; c.data.sensor_height=36
    c.rotation_euler=(p-c.location).to_track_quat('-Z','Y').to_euler(); return c
def foto(path,w=480,h=720,sampel=24):
    s=bpy.context.scene; s.render.engine='CYCLES'; s.cycles.device='CPU'; s.cycles.samples=sampel; s.cycles.use_denoising=True; s.cycles.use_adaptive_sampling=True
    s.cycles.max_bounces=5; s.render.resolution_x=w; s.render.resolution_y=h; s.render.filepath=path; s.view_settings.view_transform='AgX'; s.render.use_persistent_data=True
    try: s.view_settings.look='AgX - Medium High Contrast'
    except Exception: pass
    import os; fd=os.dup(1); dn=os.open('/dev/null',1); os.dup2(dn,1); bpy.ops.render.render(write_still=True); os.dup2(fd,1)

def grup(o,W,nama):
    for j,n in enumerate(nama):
        i=np.where(W[:,j]>1e-4)[0]
        if len(i):
            g=o.vertex_groups.new(name=n)
            for v in i: g.add([int(v)],float(W[v,j]),'REPLACE')
def aktif(o):
    for q in bpy.context.selected_objects: q.select_set(False)
    o.select_set(True); bpy.context.view_layer.objects.active=o
def terapkan(o,m): aktif(o); bpy.ops.object.modifier_apply(modifier=m)
def titik(o): a=np.zeros(len(o.data.vertices)*3,np.float32); o.data.vertices.foreach_get('co',a); return a.reshape(-1,3).astype(float)
def muka(o): return [tuple(p.vertices) for p in o.data.polygons]
def tabrak(o,tebal=.004,gesek=8):
    o.modifiers.new('tabrak','COLLISION'); o.collision.thickness_outer=tebal; o.collision.cloth_friction=gesek
def simulasi(o,pin,n=45,susut=-.05,kaku=18,lentur=.35,massa=.35,jarak=.004,mutu=7,diri=False,tekan=0):
    g=o.vertex_groups.new(name='pin')
    for i,w in enumerate(pin):
        if w>0: g.add([i],float(w),'REPLACE')
    cl=o.modifiers.new('kain','CLOTH'); s=cl.settings; s.quality=mutu; s.mass=massa; s.tension_stiffness=s.compression_stiffness=kaku; s.shear_stiffness=kaku/3; s.bending_stiffness=lentur; s.air_damping=2; s.vertex_group_mass='pin'; s.pin_stiffness=1; s.shrink_min=susut
    if tekan: s.use_pressure=True; s.uniform_pressure_force=tekan
    c=cl.collision_settings; c.use_self_collision=diri; c.self_distance_min=.003; c.distance_min=jarak; c.collision_quality=3
    cl.point_cache.frame_start=1; cl.point_cache.frame_end=n; sc=bpy.context.scene; sc.frame_end=n
    for fr in range(1,n+1): sc.frame_set(fr)
    ev=o.evaluated_get(bpy.context.evaluated_depsgraph_get()); P=np.zeros(len(ev.data.vertices)*3,np.float32); ev.data.vertices.foreach_get('co',P)
    o.modifiers.remove(cl); o.vertex_groups.remove(g); o.data.vertices.foreach_set('co',P); o.data.update(); sc.frame_set(1); return P.reshape(-1,3).astype(float)
def buka_uv(o,seam,sudut=False):
    """seam: fungsi (a,b)->bool pada koordinat dua ujung sisi, atau himpunan pasangan"""
    me=o.data; V=titik(o)
    for e in me.edges: e.use_seam=bool(seam(e.vertices[0],e.vertices[1],V))
    if not me.uv_layers: me.uv_layers.new(name='UVMap')
    aktif(o); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.unwrap(method='ANGLE_BASED',margin=.02); bpy.ops.uv.select_all(action='SELECT'); bpy.ops.uv.average_islands_scale(); bpy.ops.uv.pack_islands(margin=.015,rotate=False); bpy.ops.object.mode_set(mode='OBJECT')
def warnai(o,m): o.data.materials.clear(); o.data.materials.append(m)

def tajam(o,sudut=33):
    o.data.shade_smooth(); o.data.set_sharp_from_angle(angle=math.radians(sudut))
