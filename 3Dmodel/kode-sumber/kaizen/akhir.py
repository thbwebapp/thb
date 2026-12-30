import bpy,sys; from alat import *
bpy.ops.wm.open_mainfile(filepath='tahap8.blend'); s=bpy.context.scene; s.cycles.adaptive_threshold=.02
s.cycles.denoiser='OPENIMAGEDENOISE'
for nm,a in(('depan',0),('tigaperempat',35),('samping',90),('belakang',180)):
    if len(sys.argv)>1 and nm not in sys.argv[1:]: continue
    kamera(a,(0,-.02 if a!=90 else -.02,.915),5.12,85,.16); foto(f'hasil/kaizen_{nm}.png',1200,1600,72)
    print(nm,flush=True)
