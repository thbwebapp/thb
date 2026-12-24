"""dk.py id klip t clay 'cam:tgt:fov' ... - foto dekat"""
import json, subprocess, sys
i, k, t, c = sys.argv[1:5]; S = []
for a in sys.argv[5:]:
    p = a.split(':'); s = dict(file='/kerja/nyata/keluar/%s.glb' % i, clip=k, t=float(t), cam=[float(x) for x in p[0].split(',')], tgt=[float(x) for x in p[1].split(',')], fov=float(p[2]) if len(p) > 2 else 25, size=620)
    if int(c): s['clay'] = int(c)
    S.append(s)
subprocess.run(['./f.sh', 't0.jpg', json.dumps(S), '3'])
