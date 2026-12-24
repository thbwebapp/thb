"""Angklung: tiga tabung bambu berlidah (bagian depan disayat) yang bergeser di alur, bingkai bambu berikat rotan, kaki kayu, rumbai benang. Klip: Diam, Bergetar, Bunyi Berurutan."""
import sys; sys.path.insert(0, '..'); sys.path.insert(0, '.')
from mesin import *
h = Mesin('Angklung'); h.tulang('akar', None, (0, 0, 0))
TB = [(-.118, .0270, .098, .800, .33), (.012, .0225, .098, .640, .275), (.124, .0185, .098, .520, .230)]                                       # x, r, y bawah, y ujung lidah, y sayatan
for i, (x, r, y0, y1, yc) in enumerate(TB): h.tulang('tabung_%d' % (i + 1), 'akar', (x, y1 - .030, 0))
h.tulang('rumbai', 'akar', (.186, .800, .012)); h.tulang('rumbai_ujung', 'rumbai', (.186, .715, .012))
bb, bg = bambu('#d2ab58', .19, 1, .03), bambu('#c79c49', .13, 1); bx = bambu('#c79c49', .15, 0); rt = polos('#7a4a22', .55, 0, .18, .004)
def tabung(x, r, y0, y1, yc, tb=.0034, m=56, nv=30):
    """Dinding tabung: bagian bawah utuh, ke atas tinggal lidah setengah lingkaran di belakang."""
    th = np.linspace(-np.pi, np.pi, m + 1); a = np.abs(th); H = yc + (y1 - yc) * ss((2.02 - a) / .30); H = np.where(a > 1.74, H, y1 - .012 * (a / 1.7) ** 4); v = np.linspace(0, 1, nv); V, N = [], []
    for sg, rr in ((1, r), (-1, r - tb)):
        for i in range(m + 1):
            y = y0 + (H[i] - y0) * v; q = rr * (1 - .10 * ss((y - yc) / (y1 - yc + 1e-9)) + .0025 / r * .0); V.append(np.stack([x - np.sin(th[i]) * q, y, -np.cos(th[i]) * q], 1)); N.append(np.tile((-np.sin(th[i]) * sg, 0, -np.cos(th[i]) * sg), (nv, 1)))
    V, N = np.vstack(V), np.vstack(N); o = (m + 1) * nv; q = np.arange(m * nv).reshape(m, nv)[:, :-1].ravel(); F = np.vstack([np.stack([q, q + nv, q + nv + 1], 1), np.stack([q, q + nv + 1, q + 1], 1)]); F = np.vstack([F, F[:, ::-1] + o]); e = np.arange(m + 1) * nv + nv - 1; V2 = np.vstack([V[e], V[e + o]]); d = np.gradient(V[e], axis=0); n2 = satuan_baris(np.cross(d, V[e + o] - V[e])); n2 = np.where((n2 @ (0, 1, 0))[:, None] < -.2, -n2, n2); k = len(V); G = np.vstack([np.stack([k + np.arange(m), k + m + 1 + np.arange(m), k + m + 2 + np.arange(m)], 1), np.stack([k + np.arange(m), k + m + 2 + np.arange(m), k + 1 + np.arange(m)], 1)]); V, N, F = np.vstack([V, V2]), np.vstack([N, n2, n2]), np.vstack([F, G]); fn = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]); b = (fn * N[F].sum(1)).sum(1) < 0; F[b] = F[b][:, ::-1]; ok = np.linalg.norm(fn, axis=1) > 1e-13; return Jala(V, F[ok], N, None)
for i, (x, r, y0, y1, yc) in enumerate(TB):
    t = 'tabung_%d' % (i + 1); sy = (y1 - y0) / 3.4; cb = bambu('#dab562', sy, 1, -y0 + sy * .02, .38); h.tambah(tabung(x, r, y0, y1, yc), cb, t, kepadatan=1.3, bayang=False); h.tambah([silin((x, y0 + .001, 0), (x, y0 + .007, 0), r - .0025, bevel=.001, sisi=30), silin((x, yc - .030, 0), (x, yc - .026, 0), r - .003, bevel=.0008, sisi=30)], polos('#c9a45a', .6, 0, .12, .01), t, kepadatan=.8, bayang=False); h.tambah([balok((.0075, .050, r * .85), .002, c=(x + sg * r * .72, y0 - .018, 0)) for sg in (-1, 1)], cb, t, kepadatan=.8, bayang=False)
# tabung alas beralur, kaki kayu, tiang, dan palang
YB = .083; M = Medan().tambah(silinder((-.208, YB, 0), (.208, YB, 0), .0240, .003)); [M.kurang(kotak((x, YB + .022, 0), (r * 2.9, .034, r * 1.30), .003), .0) for x, r, *_ in TB]; h.sdf(M, .0036, 3000, bambu('#cfa551', .139, 0, .0), kepadatan=1.2); kk = kayu('#8a5a2e', '#4f2f16', 2, 1., .5)
for sg in (-1, 1): h.tambah(ubah(ekstrusi(poli_bulat([(-.168, 0), (.168, 0), (.168, .018), (.120, .030), (.040, .062), (-.040, .062), (-.120, .030), (-.168, .018)], .010), .034, .004), roty(np.pi / 2), (sg * .158, 0, 0)), kk, kepadatan=1.1)
TX = [(-.186, .866), (-.052, .866), (.070, .700), (.186, .866)]
for x, yt in TX: h.tambah(silin((x, YB + .012, 0), (x, yt, 0), .0088, bevel=.0012, sisi=20), bg)
PL = [((-.206, .846, 0), (.206, .846, 0)), ((-.198, .772, .0), (-.040, .772, .0)), ((-.064, .612, 0), (.084, .612, 0)), ((.058, .494, 0), (.198, .494, 0)), ((.058, .690, 0), (.198, .690, 0))]
for a, b in PL: h.tambah(silin(a, b, .0066, bevel=.001, sisi=16), bx, kepadatan=.8)
for x, y in ((-.186, .846), (-.052, .846), (.186, .846), (-.186, .772), (-.052, .772), (-.052, .612), (.070, .612), (.070, .494), (.186, .494), (.070, .690), (.186, .690)):
    h.tambah([lilitan((x, y - .013, 0), (x, y - .0070, 0), .0088, .0016, 3, 5, 12), lilitan((x, y + .0070, 0), (x, y + .013, 0), .0088, .0016, 3, 5, 12), lilitan((x - .0135, y, 0), (x - .0088, y, 0), .0066, .0015, 2, 5, 12), lilitan((x + .0088, y, 0), (x + .0135, y, 0), .0066, .0015, 2, 5, 12)], rt, kepadatan=.5); [h.tambah(sapu([(x - .010, y - .011 * s, .0094), (x, y, .0108), (x + .010, y + .011 * s, .0094)], lingkaran(.0016, 5)), rt, kepadatan=.4) for s in (-1, 1)]
for x in (-.186, -.052, .070, .186): h.tambah(lilitan((x, YB + .024, 0), (x, YB + .034, 0), .0090, .0016, 4, 5, 12), rt, kepadatan=.5)
# rumbai benang warna-warni
rg = np.random.default_rng(5); w = [lin(c) for c in ('#d5282e', '#e8a71c', '#1f8f4e', '#2a5fb0', '#f3ede0')]; m = 90; a = rg.uniform(0, TAU, m); r = np.sqrt(rg.uniform(0, 1, m)) * .0075; P = np.stack([.186 + np.cos(a) * r, .812 - rg.uniform(0, .004, m), .014 + np.sin(a) * r], 1); W = np.array([w[k] for k in rg.integers(0, 5, m)]); J = jumbai(P, np.stack([np.cos(a) * .10, -np.ones(m), np.sin(a) * .10], 1), .165, .0042, W, tebal=.5, n=5, lengkung=.15, seed=3, acak=.10, ujung=.7, bahan=bahan_serat('benang', 5, 3, .7, .4), gelap_pangkal=.8); J.J, J.W = empat(h.ruas_bobot(['rumbai', 'rumbai_ujung'], (.186, .640, .012), .5)(J.V)); h.jala.append(J); h.tambah([lilitan((.186, .794, .014), (.186, .806, .014), .0085, .0013, 6, 5, 12), sapu(haluskan_jalur([(.186, .812, .014), (.186, .835, .013), (.180, .848, .009), (.186, .856, 0), (.192, .848, -.004)], 4), lingkaran(.0013, 6))], polos('#d5282e', .7), 'rumbai', kepadatan=.6)
h.rakit(1280, 1024)
AY = [.026, .030, .034]
def getar(t, g):
    """g = kekuatan tiap tabung (3)."""
    R, T = {}, {}
    for i in range(3): s = np.sin(TAU * (8 + i) * t + i); R['tabung_%d' % (i + 1)] = rotz(AY[i] * .9 * g[i] * s); T['tabung_%d' % (i + 1)] = np.array([.0042 * g[i] * np.sin(TAU * (8 + i) * t + i + .5), 0, 0])
    return R, T
def rb(R, a, t, D, k): R['rumbai'] = euler((.05 * np.sin(TAU * k * t / D), 0, a * np.sin(TAU * k * t / D + .6))); R['rumbai_ujung'] = euler((.06 * np.sin(TAU * k * t / D - .8), 0, a * 1.2 * np.sin(TAU * k * t / D - .3))); return R
def diam(t, u): R, T = getar(t, (0, 0, 0)); [R.update({'tabung_%d' % (i + 1): rotz(.004 * np.sin(TAU * u + i))}) for i in range(3)]; return rb(R, .05, t, 4., 1), T
def bergetar(t, u): e = float(jendela(t, 0, 3., .18)); e *= .72 + .28 * np.sin(TAU * 2 * u); R, T = getar(t, (e, e, e)); return rb(R, .10 * e, t, 3., 9), T
def urut(t, u): g = [float(jendela(t, a, a + 1.15, .12)) * (1 - .35 * ss((t - a - .5) / .6)) for a in (.20, 1.75, 3.30)]; g = [max(x, float(jendela(t, 4.60, 5.30, .12))) if False else x for x in g]; R, T = getar(t, g); return rb(R, .04 + .06 * max(g), t, 5.4, 7), T
klip(h, 'Diam', 4., diam); klip(h, 'Bergetar', 3., bergetar); klip(h, 'Bunyi Berurutan', 5.4, urut); h.simpan('angklung')
