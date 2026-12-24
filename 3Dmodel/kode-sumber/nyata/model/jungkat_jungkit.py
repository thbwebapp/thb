"""Jungkat-jungkit taman: papan kayu berserat, dudukan cetak, pegangan pipa bergagang karet, tumpuan rangka A dengan poros, ban bekas penahan. Klip: Diam, Berayun, Menyeimbangkan."""
import sys; sys.path.insert(0, '..'); sys.path.insert(0, '.')
from mesin import *
h = Mesin('Jungkat-jungkit'); YP = .500; h.tulang('akar', None, (0, 0, 0)); h.tulang('papan', 'akar', (0, YP, 0))
bi, bj = polos('#2467b4', .34, 0, .05, .04, kotor=.5), logam('#b7bcc1', .32, .08, kotor=.35); ky = kayu('#d9a441', '#8d5a1c', 0, 1.6, .42, (.01, .4))
or_ = lambda P, info: np.minimum(np.abs(np.abs(P[:, 0]) - .985) - .030, np.abs(np.abs(P[:, 0]) - .420) - .018); h.tambah(balok((2.500, .046, .250), .010, 3, c=(0, YP + .062, 0)), kayu('#dba23c', '#8d5a1c', 0, 1.6, .42, (.01, .4), motif=[(or_, '#d95d1c', .40)]), 'papan', kepadatan=1.3, bayang=False)
h.tambah([balok((.060, .040, .180), .006, c=(sg * .30, YP + .020, 0)) for sg in (-1, 1)] + [balok((.700, .012, .180), .003, c=(0, YP + .034, 0))], bi, 'papan', bayang=False); [h.tambah(baut((x, YP + .085, z), (0, 1, 0), .0105, segi=0), bj, 'papan', kepadatan=.5, bayang=False) for x in (-.30, -.18, .18, .30) for z in (-.070, .070)]
# poros dan tumpuan
h.tambah(silin((0, YP, -.190), (0, YP, .190), .0210, bevel=.002, sisi=24), bj); h.tambah(silin((0, YP, -.105), (0, YP, .105), .0340, bevel=.003, sisi=28), bi, 'papan', bayang=False); h.tambah(balok((.120, .034, .170), .006, c=(0, YP + .020, 0)), bi, 'papan', bayang=False)
for sz in (-1, 1):
    z = sz * .150; h.tambah(ring((0, YP, z), (0, 0, 1), .0300, .010, 30, 8, (1., 1.6)), bi); h.tambah(baut((0, YP, z + sz * .040), (0, 0, sz), .0170), bj, kepadatan=.6)
    for sx in (-1, 1): a, b = np.array([sx * .018, YP - .022, z]), np.array([sx * .300, .034, sz * .285]); h.tambah(silin(a, b, .0215, bevel=.002, sisi=22), bi); h.tambah(balok((.095, .012, .095), .003, c=(b[0], .006, b[2])), bi, kepadatan=.8); h.tambah(sapu([b + (0, -.024, 0), b + (0, .004, 0)], lingkaran(1., 18), skala=[.030, .0225], ujung=False), bi, kepadatan=.5); [h.tambah(baut((b[0] + dx, .012, b[2] + dz), (0, 1, 0), .0070), bj, kepadatan=.5) for dx, dz in ((-.034, .034 * sz), (.034, .034 * sz))]
    h.tambah(silin((-.205, .180, sz * .236), (.205, .180, sz * .236), .0145, bevel=.0015, sisi=18), bi)
[h.tambah(silin((sx * .205, .180, -.240), (sx * .205, .180, .240), .0145, bevel=.0015, sisi=18), bi) for sx in (-1, 1)]
# dudukan cetak dan pegangan
for sg in (-1, 1):
    M = Medan().tambah(prisma(poli_bulat([(-.150, -.115), (.120, -.125), (.150, -.090), (.150, .090), (.120, .125), (-.150, .115)], .05), YP + .083, YP + .122, .010, 'y', c=(sg * 1.060, 0, 0), R=None if sg > 0 else rotz(0) @ roty(np.pi))); M.tambah(kapsul((sg * 1.205, YP + .125, -.070), (sg * 1.205, YP + .125, .070), .022), .035); M.kurang(elips((sg * 1.040, YP + .158, 0), (.120, .048, .088)), .025); h.sdf(M, .0085, 2200, polos('#c92f2b', .36, 0, .04, .03, kotor=.35), 'papan', bayang=False)
    x = sg * .790; p = [(x, YP + .080, -.095), (x, YP + .250, -.095), (x - sg * .010, YP + .300, -.075), (x - sg * .014, YP + .312, -.035), (x - sg * .014, YP + .312, .035), (x - sg * .010, YP + .300, .075), (x, YP + .250, .095), (x, YP + .080, .095)]; h.tambah(pipa(p, .0125, 12, 6), logam('#c4c9cd', .24, .05), 'papan', kepadatan=.8, bayang=False); gg = karet('#1f2226', .8); h.tambah(sapu([(x - sg * .014, YP + .312, z) for z in np.linspace(-.052, .052, 27)], lingkaran(1., 14), skala=.0170 + .0014 * np.sin(np.arange(27) * np.pi), tajam=80), gg, 'papan', kepadatan=.8, bayang=False); [h.tambah([ring((x, YP + .087, z), (0, 1, 0), .0145, .0045, 22, 8), silin((x, YP + .084, z), (x, YP + .089, z), .024, bevel=.001, sisi=20)], bj, 'papan', kepadatan=.6, bayang=False) for z in (-.095, .095)]
# ban bekas setengah terkubur
for sg in (-1, 1):
    c = np.array([sg * 1.125, -.020, 0]); j = ban(.200, .120, .118, alur=3, sisi=60); cb, tb = cat_ban('#26272a', .200, .120, (0, 0, 0), .5, 40, .0045); V = j.V; q = ubah(j, None, c); f = c.copy(); keep = (q.V[q.F][:, :, 1].max(1) > -.004); q = Jala(q.V, q.F[keep], q.N, None); cb2, tb2 = cat_ban('#26272a', .200, .120, tuple(c), .5, 40, .0045); u = np.unique(q.F); m = -np.ones(len(q.V), int); m[u] = np.arange(len(u)); q = Jala(np.maximum(q.V[u], (-9, 0, -9)), m[q.F], q.N[u], None); h.tambah(ubah(q, None), cb2, tinggi=tb2)
h.rakit(1280, 1024)
MX = np.arcsin((YP - .235) / 1.19) * .82
klip(h, 'Diam', 4., lambda t, u: ({'papan': rotz(.035 * np.sin(TAU * u))}, {}))
def ayun(t, u): s = np.sin(TAU * u); return {'papan': rotz(MX * np.sign(s) * min(abs(s) * 1.12, 1) ** .95 * (1 - .0 * abs(s)))}, {}
klip(h, 'Berayun', 4., ayun); klip(h, 'Menyeimbangkan', 4.6, lambda t, u: ({'papan': rotz(MX * .9 * np.sin(TAU * t / 1.15) * np.exp(-1.15 * t) * ss(t / .25) * ss((4.6 - t) / .8))}, {})); h.simpan('jungkat_jungkit')
