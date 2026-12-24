"""hl.py id[:Klip:t[:dx,dy,dz[:zoom[:fov]]]] ... - lembar cek hewan dengan kamera otomatis. K=kolom S=ukuran O=keluaran F='cam=..' """
import json, subprocess, sys
S = []; opt = dict(a.split('=', 1) for a in sys.argv[1:] if '=' in a); uk = int(opt.get('s', 475))
import cek
for a in [a for a in sys.argv[1:] if '=' not in a]:
    p = a.split(':'); f = '/kerja/nyata/keluar/%s.glb' % p[0]; base = dict(file=f, auto=1, size=uk)
    if len(p) == 1:
        g, _ = cek.baca('keluar/%s.glb' % p[0]); an = [q['name'] for q in g['animations']]; c = 'Diam' if 'Diam' in an else an[0]
        for d in ([.75, .35, 1], [1, .12, .05], [-.6, .3, -1]): S.append({**base, 'clip': c, 't': .4, 'dir': d, 'title': p[0]})
    else:
        s = {**base, 'clip': p[1], 't': float(p[2]), 'title': p[0] + ' ' + p[1] + ' ' + p[2]}
        if len(p) > 3 and p[3]: s['dir'] = [float(x) for x in p[3].split(',')]
        if len(p) > 4 and p[4]: s['zoom'] = float(p[4])
        if len(p) > 6: s.pop('auto'); s['cam'] = [float(x) for x in p[5].split(',')]; s['tgt'] = [float(x) for x in p[6].split(',')]; s['fov'] = float(p[7]) if len(p) > 7 else 30
        S.append(s)
subprocess.run(['./f.sh', opt.get('o', 't0.jpg'), json.dumps(S), opt.get('k', '3')])
