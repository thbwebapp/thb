"""banding.py id... - bandingkan model baru (keluar/) dengan versi di repo: klip, lama klip, tulang, bahan, ukuran."""
import sys, json, struct, numpy as np
R = '/home/claude/thb/3Dmodel/'; D = {m['id']: m for m in json.load(open(R + 'models.json'))['model']}
def baca(p):
    b = open(p, 'rb').read()
    if b[:4] != b'glTF': return json.loads(b)
    n = struct.unpack('<I', b[12:16])[0]; return json.loads(b[20:20 + n])
def info(g):
    A = g['accessors']; kl = {a['name']: round(max(A[s['input']]['max'][0] for s in a['samplers']), 2) for a in g.get('animations', [])}; J = [g['nodes'][j]['name'] for j in g['skins'][0]['joints']] if g.get('skins') else []; lo, hi = np.full(3, 9e9), np.full(3, -9e9)
    for m in g['meshes']:
        for p in m['primitives']: a = A[p['attributes']['POSITION']]; lo, hi = np.minimum(lo, a['min']), np.maximum(hi, a['max'])
    return kl, set(J), {m.get('name') for m in g.get('materials', [])}, lo, hi
for i in sys.argv[1:]:
    a, b = info(baca(R + D[i]['glb'])), info(baca('keluar/%s.glb' % i)); c = []
    if a[0] != b[0]: c.append('klip %s -> %s' % (a[0], b[0]))
    if a[1] - b[1]: c.append('tulang hilang %s' % sorted(a[1] - b[1]))
    if 'crushbot' in i and ({'cat', 'cat2', 'velg', 'lampu'} if 'bodi' in i else {'aksen'}) - b[2]: c.append('bahan hilang %s' % (({'cat', 'cat2', 'velg', 'lampu'} if 'bodi' in i else {'aksen'}) - b[2]))
    d = np.maximum(np.abs(a[3] - b[3]), np.abs(a[4] - b[4])); r = d / np.maximum((a[4] - a[3]).max(), 1e-6)
    if r.max() > .12: c.append('ukuran lama %s..%s baru %s..%s' % (a[3].round(2), a[4].round(2), b[3].round(2), b[4].round(2)))
    print(i, 'OK' if not c else ' | '.join(c))
