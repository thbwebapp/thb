"""klip -> aksi Blender"""
import bpy; from alat import *; from gerak import *; from mathutils import Matrix, Quaternion
def isi_aksi(ar,fps=30):
    bpy.context.scene.render.fps=fps; R={b.name:np.array(b.matrix_local.to_3x3()) for b in ar.data.bones}
    for b in ar.pose.bones: b.rotation_mode='QUATERNION'
    if not ar.animation_data: ar.animation_data_create()
    for a in [a for a in bpy.data.actions if a.name in KLIP]: bpy.data.actions.remove(a)
    for nk,(L,f) in KLIP.items():
        n=int(round(L*fps)); ac=bpy.data.actions.new(nk); ac.use_fake_user=True; ar.animation_data.action=ac; lama={}
        for k in range(n+1):
            t=min(k/fps,L) if k<n else L; G,p=hitung(f(t)); q=lokal(G)
            for b in ar.pose.bones:
                m=R[b.name].T@q[b.name]@R[b.name]; Q=Matrix(m.tolist()).to_quaternion(); 
                if b.name in lama and Q.dot(lama[b.name])<0: Q.negate()
                lama[b.name]=Q.copy(); b.rotation_quaternion=Q; b.keyframe_insert('rotation_quaternion',frame=k)
            for nb_ in('pinggul','kain_depan_kiri','kain_depan_kanan','kain_belakang_kiri','kain_belakang_kanan','sabuk_ekor_1'):
                i=IND[nb_]; g=R[nb_].T@(G[i].T@(p[nb_]-p[i])-(H[nb_]-H[i])); ar.pose.bones[nb_].location=Vector(g); ar.pose.bones[nb_].keyframe_insert('location',frame=k)
    ar.animation_data.action=None
    for b in ar.pose.bones: b.rotation_quaternion=(1,0,0,0); b.location=(0,0,0)
if __name__=='__main__':
    bpy.ops.wm.open_mainfile(filepath='/home/claude/kaizen/tahap7.blend'); isi_aksi(bpy.data.objects['Kerangka_Kaizen']); bpy.ops.wm.save_as_mainfile(filepath='/home/claude/kaizen/tahap8.blend'); print('aksi',[a.name for a in bpy.data.actions])
