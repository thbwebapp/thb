"""lembar.py daftar id... [k=5 s=370] - lembar kontak pose bawaan (tanpa klip) dan satu klip lain."""
import json, subprocess, sys, cek
opt = dict(a.split('=', 1) for a in sys.argv[1:] if '=' in a); S = []
for i in [a for a in sys.argv[1:] if '=' not in a]:
    S.append(dict(file='/kerja/nyata/keluar/%s.glb' % i, auto=1, size=int(opt.get('s', 370)), title=i, clip=None, dir=[float(x) for x in opt.get('d', '.75,.3,1').split(',')]))
subprocess.run(['./f.sh', opt.get('o', 't0.jpg'), json.dumps(S), opt.get('k', '5')])
