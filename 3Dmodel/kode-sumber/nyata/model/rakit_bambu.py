"""Rakit bambu: sembilan batang bambu diikat tali pada tiga palang, alas anyaman, tiang kecil berbendera merah. Klip: Diam, Mengapung."""
import sys; sys.path.insert(0, '..'); sys.path.insert(0, '.')
from mesin import *
h = Mesin('Rakit Bambu'); h.tulang('akar', None, (0, 0, 0)); h.tulang('badan', 'akar', (0, .08, 0)); FB = np.array([.560, 1.210, 1.300]); h.tulang('bendera', 'badan', FB); h.tulang('bendera_ujung', 'bendera', FB - (0, .02, .20))
rg = np.random.default_rng(3); rt = polos('#8a6538', .8, 0, .25, .004); wb = ('#d0ad5f', '#c39d4f', '#d9ba70', '#b9924a')
for i in range(9):
    x = (i - 4) * .152; r = .0700 * rg.uniform(.92, 1.08); a, b = -1.56 + rg.uniform(-.10, .10), 1.56 + rg.uniform(-.10, .10); z = np.linspace(a, b, 70); g = rg.uniform(0, .36); rr = r * (1 + .055 * np.exp(-(((z + g) % .36 - .18) / .014) ** 2)) * (1 + .02 * np.sin(z * 3 + i)); h.tambah(sapu(np.stack([0 * z + x + .006 * np.sin(z * 2.1 + i), 0 * z + .080 + .005 * np.sin(z * 1.7 + 2 * i), z], 1), lingkaran(1., 20), skala=rr, tajam=70), bambu(wb[i % 4], .36, 2, g + .18, .45), 'badan', kepadatan=.8)
    h.tambah([silin((x, .080, q), (x, .080, q + .004), r * .74, bevel=.0008, sisi=18) for q in (b - .0005, a - .0035)], polos('#5a4224', .9), 'badan', kepadatan=.4, bayang=False)
for z in (-1.12, 0., 1.12):
    q = np.linspace(-.76, .76, 40); h.tambah(sapu(np.stack([q, 0 * q + .185, 0 * q + z], 1), lingkaran(1., 16), skala=.0400 * (1 + .06 * np.exp(-(((q + .1) % .26 - .13) / .012) ** 2)), tajam=70), bambu('#b48b43', .26, 0, .03, .45), 'badan', kepadatan=.8)
    for i in range(9): x = (i - 4) * .152; h.tambah([ring((x, .135, z + s * .0), d, .088, .0085, 22, 6, e) for s, d, e in ((0, (.75, 0, .66), (1.6, 1.)), (0, (-.75, 0, .66), (1.6, 1.)))], rt, 'badan', kepadatan=.35, bayang=False)
# alas anyaman tipis di tengah
def anyam(P): u, v = P[:, 0] / .055, P[:, 2] / .055; c = (np.floor(u) + np.floor(v)) % 2; return np.where(c > .5, np.sin(np.pi * (u % 1)), np.sin(np.pi * (v % 1))), c
def cat_any(P, N, px, info): t, c = anyam(P); n = len(P); w = campur(np.tile(lin('#cda65c'), (n, 1)), lin('#a97a37'), c * .55) * (.62 + .38 * t)[:, None]; w = campur(w, lin('#8f2f24'), ss((np.abs(np.abs(P[:, 0]) - .50) * -1 + .030) / .006) * .85); return dict(warna=np.clip(w * (1 + .12 * fbm(P / .05, 3, 5))[:, None], 0, 1), kasar=np.full(n, .80), logam=np.zeros(n))
h.tambah(balok((1.16, .014, 1.86), .005, 2, c=(0, .232, 0)), cat_any, 'badan', kepadatan=1.2, tinggi=lambda P: .004 * anyam(P)[0])
# tiang dan bendera segitiga
y = np.linspace(.12, 1.42, 30); h.tambah(sapu(np.stack([0 * y + FB[0], y, 0 * y + FB[2]], 1), lingkaran(1., 12), skala=.0155 * (1 + .08 * np.exp(-(((y + .02) % .22 - .11) / .010) ** 2)), tajam=70), bambu('#c9a65c', .22, 1, .09, .45), 'badan', kepadatan=.7); h.tambah(bola(.026, (FB[0], 1.435, FB[2]), 16, 10), polos('#e0ab33', .35), 'badan', kepadatan=.5)
nx, ny = 15, 9; V = np.array([(FB[0] + .018 * np.sin(i / (nx - 1) * 6.) * i / (nx - 1), FB[1] + .035 + .30 * (j / (ny - 1) - .5) * (1 - .94 * i / (nx - 1)), FB[2] - .014 - .46 * i / (nx - 1)) for i in range(nx) for j in range(ny)]); q = np.arange((nx - 1) * ny).reshape(nx - 1, ny)[:, :-1].ravel(); F = np.vstack([np.stack([q, q + ny, q + ny + 1], 1), np.stack([q, q + ny + 1, q + 1], 1)]); N = normal_jala(V, F); s = 1 if N[:, 0].mean() > 0 else -1; F = F if s > 0 else F[:, ::-1]; N *= s
h.b.tambah(Jala(np.vstack([V + N * .0014, V - N * .0014]), np.vstack([F, F[:, ::-1] + len(V)]), np.vstack([N, -N]), None), polos('#c62a22', .85, 0, .08, .004), tulang=h.ruas_bobot(['bendera', 'bendera_ujung'], FB - (0, 0, .47), .5), kepadatan=.9, bayang=False); h.rakit(1536, 1024)
bn = lambda t, D, k, a=1.: {'bendera': euler((0, .20 * a * np.sin(TAU * k * t / D), .06 * np.sin(TAU * k * t / D + 1))), 'bendera_ujung': roty(.55 * a * np.sin(TAU * k * t / D - 1.1))}
klip(h, 'Diam', 4., lambda t, u: (bn(t, 4., 3, .7), {})); klip(h, 'Mengapung', 4., lambda t, u: ({'badan': euler((.018 * np.sin(TAU * u), .012 * np.sin(TAU * u + 2.), .022 * np.sin(TAU * u + 1.1))), **bn(t, 4., 5)}, {'badan': np.array([.010 * np.sin(TAU * u + .5), .020 * np.sin(TAU * 2 * u), 0])})); h.simpan('rakit_bambu')
