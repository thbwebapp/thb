"""Kemas data tubuh manusia dasar (MakeHuman/MPFB2, CC0) menjadi satu berkas npz kecil. Hanya membaca teks/JSON (tidak menjalankan kode paket)."""
import json, gzip, os, sys, numpy as np, glob
S = '/home/claude/unduh/anny/isi/anny/data/mpfb2/'
V, VT, F, FT, G, grup = [], [], [], [], [], []
g = None
for ln in open(S + '3dobjs/base.obj'):
    p = ln.split()
    if not p: continue
    if p[0] == 'v': V.append([float(x) for x in p[1:4]])
    elif p[0] == 'vt': VT.append([float(x) for x in p[1:3]])
    elif p[0] == 'g':
        g = p[1]
        if g not in grup: grup.append(g)
    elif p[0] == 'f':
        a = [q.split('/') for q in p[1:]]; f = [int(q[0]) - 1 for q in a]; t = [int(q[1]) - 1 if len(q) > 1 and q[1] else 0 for q in a]
        if len(f) == 3: f.append(f[2]); t.append(t[2])
        F.append(f); FT.append(t); G.append(grup.index(g))
V, VT, F, FT, G = np.array(V), np.array(VT), np.array(F), np.array(FT), np.array(G)
print(V.shape, VT.shape, F.shape, V.min(0), V.max(0), len(grup))
rig = json.load(open(S + 'rigs/standard/rig.default.json')); w = json.load(open(S + 'rigs/standard/weights.default.json')); print(w['license'], w['copyright'])
bones = [b for b in rig]
out = dict(V=V.astype(np.float32), VT=VT.astype(np.float32), F=F.astype(np.uint16), FT=FT.astype(np.uint16), G=G.astype(np.uint8), grup=np.array(grup))
wi, wj, wv = [], [], []
for j, b in enumerate(bones):
    for i, x in w['weights'][b]: wi.append(i); wj.append(j); wv.append(x)
out.update(tulang=np.array(bones), W_i=np.array(wi, np.uint16), W_j=np.array(wj, np.uint8), W_v=np.array(wv, np.float32))
out['rig'] = np.array(json.dumps({b: dict(p=r['parent'], h=r['head'].get('cube_name') or r['head'].get('vertex_index') or r['head'].get('vertex_indices'), hs=r['head']['strategy'], t=r['tail'].get('cube_name') or r['tail'].get('vertex_index') or r['tail'].get('vertex_indices'), ts=r['tail']['strategy'], roll=r['roll']) for b, r in rig.items()}))
def target(path):
    I, D = [], []
    for ln in gzip.open(path, 'rt'):
        if ln.startswith('#') or not ln.strip(): continue
        a = ln.split(); I.append(int(a[0])); D.append([float(x) for x in a[1:4]])
    return np.array(I, np.int64), np.array(D, float).reshape(-1, 3)
T = S + 'targets/'
fs = sorted(glob.glob(T + 'macrodetails/*.target.gz'))
fs += [f for f in sorted(glob.glob(T + 'macrodetails/height/*.target.gz')) if 'averagemuscle-averageweight' in f]
fs += [f for f in sorted(glob.glob(T + 'macrodetails/proportions/*.target.gz')) if 'averagemuscle-averageweight' in f and 'ideal' in f]
for d in ('head', 'nose', 'eyes', 'mouth', 'ears', 'cheek', 'chin', 'eyebrows', 'forehead', 'neck', 'stomach', 'hands', 'torso', 'hip', 'arms', 'legs', 'feet'): fs += sorted(glob.glob(T + d + '/*.target.gz'))
fs += sorted(glob.glob(T + 'expression/units/asian/*.target.gz'))
nama, awal, II, DD, sk = [], [0], [], [], []
for f in fs:
    I, D = target(f); m = np.abs(D).max(1) > 2e-4 if len(D) else np.zeros(0, bool); I, D = I[m], D[m]
    n = os.path.relpath(f, T).replace('.target.gz', ''); s = np.abs(D).max() if len(D) else 1.
    nama.append(n); II.append(I); DD.append(np.round(D / s * 32000).astype(np.int16)); sk.append(s / 32000); awal.append(awal[-1] + len(I))
out.update(t_nama=np.array(nama), t_awal=np.array(awal, np.int32), t_i=np.concatenate(II).astype(np.uint16), t_d=np.concatenate(DD), t_s=np.array(sk, np.float32))
print(len(nama), awal[-1])
from PIL import Image
for n in ('lips', 'eyelids', 'fingernails', 'ears', 'face', 'toenails', 'inside-mouth'):
    im = Image.open(S + 'textures/mpfb_%s.jpg' % n).convert('L'); print(n, im.size); out['topeng_' + n.replace('-', '_')] = np.array(im.resize((1024, 1024), Image.LANCZOS)).astype(np.uint8)
np.savez_compressed('manusia_dasar.npz', **out); print(os.path.getsize('manusia_dasar.npz') / 1e6, 'MB')
