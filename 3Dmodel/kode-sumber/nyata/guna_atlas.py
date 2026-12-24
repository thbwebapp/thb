"""guna_atlas.py berkas... - bagian atlas yang terpakai (0..1), batas UV, dan banyaknya titik."""
import sys, numpy as np, cek, json
TP = {5121: np.uint8, 5123: np.uint16, 5125: np.uint32, 5126: np.float32, 5122: np.int16, 5120: np.int8}; NK = {'SCALAR': 1, 'VEC2': 2, 'VEC3': 3, 'VEC4': 4}
def ak(g, b, i):
    a = g['accessors'][i]; v = g['bufferViews'][a['bufferView']]; o = v.get('byteOffset', 0) + a.get('byteOffset', 0); d = np.frombuffer(b, TP[a['componentType']], a['count'] * NK[a['type']], o).reshape(a['count'], -1).astype(float) if not v.get('byteStride') else np.stack([np.frombuffer(b, TP[a['componentType']], NK[a['type']], o + k * v['byteStride']) for k in range(a['count'])]).astype(float)
    if a.get('normalized'): d = d / {5121: 255., 5123: 65535., 5122: 32767., 5120: 127.}[a['componentType']]
    return d
for f in sys.argv[1:]:
    g, b = cek.baca(f); L = {}
    for m in g['meshes']:
        for p in m['primitives']:
            if 'TEXCOORD_0' not in p['attributes']: continue
            mt = g['materials'][p['material']]; uv = ak(g, b, p['attributes']['TEXCOORD_0']); F = ak(g, b, p['indices']).astype(int).reshape(-1, 3); q = uv[F]; A = .5 * np.abs((q[:, 1, 0] - q[:, 0, 0]) * (q[:, 2, 1] - q[:, 0, 1]) - (q[:, 2, 0] - q[:, 0, 0]) * (q[:, 1, 1] - q[:, 0, 1])).sum(); r = L.setdefault(mt.get('name', '?'), [0, uv.max(0), len(F)]); r[0] += A; r[1] = np.maximum(r[1], uv.max(0))
    print(f.split('/')[-1], {k: (round(v[0], 2), v[1].round(2).tolist(), v[2]) for k, v in L.items() if v[2] > 3000})
