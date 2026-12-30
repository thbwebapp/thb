from dasar import *
M='macrodetails/'
def smooth(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def bangun_tubuh(ekspresi=()):
    V,VT,F,FT,G=muat()
    dt=[(M+'asian-male-young',.7),(M+'caucasian-male-young',.3),(M+'universal-male-young-maxmuscle-averageweight',.72),(M+'universal-male-young-averagemuscle-averageweight',.28),
     (M+'proportions/male-young-maxmuscle-averageweight-idealproportions',.72),(M+'proportions/male-young-averagemuscle-averageweight-idealproportions',.28),
     ('torso/torso-vshape-incr',.30),('torso/torso-muscle-pectoral-incr',.35),('torso/torso-muscle-dorsi-incr',.35),('torso/measure-shoulder-dist-decr',.25),
     ('arms/l-upperarm-muscle-incr',.45),('arms/l-lowerarm-muscle-incr',.35),('arms/l-upperarm-shoulder-muscle-incr',.25),('neck/neck-scale-horiz-incr',.25),
     ('hands/l-hand-scale-incr',.25),
     # wajah anime: oval lancip, hidung & mulut kecil
     ('head/head-age-decr',.45),('head/head-oval',.20),('head/head-square',.15),('head/head-invertedtriangular',.10),('chin/chin-triangle',.15),('chin/chin-width-decr',.25),('chin/chin-bones-decr',.05),('chin/chin-prominent-incr',.35),('chin/chin-height-decr',.10),
     ('nose/nose-scale-horiz-decr',.55),('nose/nose-scale-vert-decr',.15),('nose/nose-greek-incr',.15),('nose/nose-volume-decr',.7),('nose/nose-width1-decr',.4),('nose/nose-width2-decr',.5),('nose/nose-point-width-decr',.6),('nose/nose-nostrils-width-decr',.6),('nose/nose-flaring-decr',.6),('nose/nose-point-up',.3),('nose/nose-trans-up',.1),
     ('mouth/mouth-scale-horiz-decr',.30),('mouth/mouth-lowerlip-volume-decr',.75),('mouth/mouth-upperlip-volume-decr',.75),('mouth/mouth-upperlip-height-decr',.65),('mouth/mouth-lowerlip-height-decr',.6),('mouth/mouth-philtrum-volume-decr',.6),('mouth/mouth-trans-up',.12),
     ('cheek/l-cheek-volume-decr',.50),('cheek/l-cheek-bones-incr',.15),('cheek/l-cheek-inner-decr',.45),('ears/l-ear-scale-decr',.25),('ears/l-ear-wing-decr',.35),
     ('eyes/l-eye-scale-incr',.7),('eyes/l-eye-height2-incr',.5),('eyes/l-eye-corner2-up',.45),('eyes/l-eye-epicanthus-out',.4),('eyes/l-eye-bag-decr',.6),('eyes/l-eye-eyefold-up',.2)]
    V=terap(V,dt); 
    for p,w in ekspresi: V=terap(V,[(p,w)])
    B=ke_blender(V); ib=np.unique(np.concatenate([F[i] for i in range(len(F)) if G[i]=='body']))
    z0=B[ib,2].min(); tg=B[ib,2].max()-z0; B[:,2]-=z0; B*=1.75/tg*.985   # rambut menambah tinggi sedikit
    return B,np.array(VT),F,FT,G,ib
def sendi(B,F,G,nama): 
    i=np.unique(np.concatenate([F[k] for k in range(len(F)) if G[k]==nama])); return B[i].mean(0)
