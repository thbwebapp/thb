"""Rumput laut: rumput laut cokelat (kelp) dengan cengkeraman akar di batu karang, tangkai lentur, gelembung pengapung, dan bilah daun bergelombang bertepi kerut. Klip: Diam, Gelombang, Dimakan."""
import sys; sys.path.insert(0, '..'); sys.path.insert(0, '.')
from tumbuhan import *
h = Tumbuhan('Rumput Laut'); rg = np.random.default_rng(9); h.tulang('akar', None, (0, 0, 0)); N = 5; KP = []
for i in range(N):
    a = TAU * i / N + .5; r = .055 if i else .0; r = .050 + .012 * (i % 2); p = np.array([r * np.cos(a), .042, r * np.sin(a)]); L = (.74, .60, .69, .54, .64)[i]; t = np.linspace(0, 1, 25); P = p + np.stack([np.cos(a) * .10 * t ** 1.3 + .022 * np.sin(t * 5.5 + i * 1.3) * t, L * t, np.sin(a) * .10 * t ** 1.3 + .022 * np.cos(t * 4.7 + i * 2.1) * t], 1); nm = ['kelp%d_%d' % (i + 1, k) for k in range(3)]
    for k, (n, e) in enumerate(zip(nm, (0, 8, 16))): h.tulang(n, 'akar' if k == 0 else nm[k - 1], P[e])
    KP.append((P, L, nm))
bh = bahan_helai('daun', 7, .10, .30, .34, 128, 320, miring=1.3, bintik=.22, gelombang=.30, tepi=.35); bt = Bahan('tangkai', '#ffffff', .4)
for i, (P, L, nm) in enumerate(KP):
    po = cKDTree(P); T = satuan_baris(np.gradient(P, axis=0)); t = np.linspace(0, 1, 25); wf = lambda V, po=po, nm=nm: h.bobot_rantai(nm, po.query(V)[1] / 24., [0, 1 / 3, 2 / 3]); j = sapu(P, lingkaran(1., 8), skala=.0056 * (1 - .55 * t)); h.warna_(j, bt, '#6b4a1a', wf(j.V), '#a07a2c', po.query(j.V)[1] / 24.); m = int(L / .048)
    for b in range(m):
        u = .10 + .88 * b / (m - 1); k = min(int(u * 24), 23); c = lerp(P[k], P[k + 1], u * 24 - k); d = T[k]; a = 2.6 * b + i; o = satuan(np.cross(d, (np.cos(a), 0, np.sin(a)))); W = wf(c[None]); rb = .0098 * (1 - .35 * u); f0 = c + satuan(o + d * .7) * .006; f1 = f0 + satuan(o + d * .7) * rb * 3.0; jb = sapu(np.array([lerp(f0, f1, q) for q in np.linspace(0, 1, 9)]), lingkaran(1., 9), skala=rb * np.array([.28, .55, .85, 1., .98, .82, .55, .30, .20])); h.warna_(jb, bt, '#9a7426', np.repeat(W, len(jb.V), 0), '#c9a03c', np.linspace(0, 1, len(jb.V)))
        Lb = (.175 if u < .85 else .150) * rg.uniform(.80, 1.12) * (1 - .22 * abs(u - .55)); PP = lengkung(f1, satuan(o * 1.1 + d * rg.uniform(.45, 1.0)), Lb, .24, 15, 1.7) + np.array([0, 1., 0]) * (.010 * np.sin(np.linspace(0, 1, 15) * 7 + b))[:, None]; s = putar(satuan(PP[1] - PP[0]), rg.uniform(-.7, .7)) @ np.cross(satuan(PP[1] - PP[0]), (0, 1., 0)); tt = np.linspace(0, 1, 15); H = helai(PP, s, .0215 * rg.uniform(.85, 1.15) * np.interp(tt, [0, .10, .35, .75, 1], [.12, .62, 1., .72, .04]), 7, .10, .20, 2.6, b); Wh = np.repeat(W, len(H[0]), 0); g = rg.uniform(.82, 1.15); h.daun(H, bh, lin('#6f5118') * g, Wh, lin('#b8922f') * g)
    for e in range(9): a = TAU * e / 9 + i; o = np.array([np.cos(a), 0, np.sin(a)]); q = P[0]; jj = sapu(haluskan_jalur([q + (0, .012, 0), q + o * .014 + (0, .002, 0), q + o * .030 - (0, .012, 0), q + o * .040 - (0, .026, 0)], 3), lingkaran(1., 5), skala=np.linspace(.0040, .0014, 10)); h.warna_(jj, bt, '#7a5520', 'akar')
# batu karang dan dasar pasir
M = Medan(); [M.tambah(elips(c, r, putar(satuan(rg.normal(size=3)), rg.uniform(0, .5))), .012) for c, r in (((0, .012, 0), (.105, .036, .095)), ((.060, .012, .045), (.055, .030, .048)), ((-.058, .010, -.035), (.062, .032, .052)), ((.010, .012, -.062), (.055, .028, .044)))]; M.iris(kotak((0, .10, 0), (.5, .20, .5), .001), .002); rl = lambda P: .0050 * fbm(P / .020, 4, 6) - .0030 * np.exp(-((voronoi(P / .022, 3, .8)[0]) / .22) ** 2)
def cat_k(P, N, px, info): n = len(P); f = fbm(P / .022, 4, 5); g = fbm(P / .005, 3, 8); w = np.tile(lin('#77706a'), (n, 1)) * (1 + .40 * f + .22 * g)[:, None]; w = campur(w, lin('#a45c78'), ss((fbm(P / .030, 3, 17) - .10) / .06) * .75); w = campur(w, lin('#56662f'), ss((fbm(P / .028, 3, 27) - .14) / .06) * .7); return dict(warna=np.clip(w, 0, 1), kasar=np.full(n, .88), logam=np.zeros(n))
h.sdf(M, .0065, 2600, cat_k, 'akar', tinggi=rl); h.tanah(.190, .190, .012, '#cdb48a', 10, 21, segitiga=1200, warna_batu='#b7a78e'); h.rakit(512, 512, ukuran_orm=256)
def ombak(u, A, k1=1):
    R = {}
    for i, (P, L, nm) in enumerate(KP):
        f = P[0][0] * 8 + P[0][2] * 6 + .4 * i
        for k, n in enumerate(nm): a = A * (.50 + .50 * k); R[n] = euler((gab(u, (k1, a * .55, f - k * .85), (2 * k1, a * .22, 2 * f - k)), gab(u, (1, a * .4, f + k)), gab(u, (k1, a, f + 1.1 - k * .85), (k1 + 1, a * .22, f - k))))
    return R, {}
h.angin('Diam', 3.5, lambda t, u: ombak(u, .05)); h.angin('Gelombang', 3.5, lambda t, u: ombak(u, .19))
def dimakan(t, u):
    s = float(ss(t / .3) * ss((1.2 - t) / .4)); R = {}
    for i, (P, L, nm) in enumerate(KP): R[nm[0]] = rotx(.05 * s * np.sin(TAU * 3 * u + i + 2)); R[nm[1]] = rotx(.26 * s * np.sin(TAU * 3 * u + i + 1)); R[nm[2]] = rotz(.42 * s * np.sin(TAU * 3 * u + i))
    return R, {}
h.angin('Dimakan', 1.2, dimakan, False); h.simpan('rumput_laut')
