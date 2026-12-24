"""Siput darat: tubuh lunak berbintil dan basah dengan kaki perut berombak, sepasang tentakel panjang bermata di ujung, sepasang tentakel peraba, cangkang ulir berpita cokelat dengan garis tumbuh, dan tepi mantel di mulut cangkang. Klip: Diam, Jalan, Sembunyi."""
import sys; sys.path.insert(0, '..'); sys.path.insert(0, '.')
from serangga import *
h = Hewan('Siput'); h.sigma = .012; C = np.array([0, .222, -.055]); RU, RT, GR, HP, PE = .128, .096, 2.25, .150, np.radians(-38)
h.tulang('akar', None, (0, 0, 0)); h.tulang('cangkang', 'akar', C - (0, .06, 0)); h.tulang('badan', 'akar', (0, .150, .02)); h.tulang('ekor1', 'badan', (0, .05, -.13)); h.tulang('ekor2', 'ekor1', (0, .035, -.27)); h.tulang('leher', 'badan', (0, .075, .13)); h.tulang('kepala', 'leher', (0, .125, .275))
TK, PR = {}, {}
for q, sg in SISI.items():
    d = satuan((sg * .36, .86, .36)); a = np.array([sg * .024, .163, .322]); TK[q] = (a, a + d * .085, a + d * .178, d); h.tulang('mata1_' + q, 'kepala', a); h.tulang('mata2_' + q, 'mata1_' + q, a + d * .085); e = satuan((sg * .42, -.30, .86)); p = np.array([sg * .024, .112, .362]); PR[q] = (p, p + e * .046); h.tulang('peraba_' + q, 'kepala', p)
# ---------------------------------------------------------------- cangkang ulir: tabung spiral logaritmik, bibir, dinding dalam
AP = C + RU * np.array([0, np.sin(PE), np.cos(PE)]); RC = roty(-.42) @ rotz(-.34); er_ = lambda t: np.array([0, np.sin(PE - t), np.cos(PE - t)]); putar_c = lambda V: AP + (V - AP) @ RC.T + (0, .004, 0); n_ = 60; al = TAU * np.arange(n_) / n_; TH, KK, JN = [], [], []
def pusat_t(t): g = GR ** (t / TAU); return C + er_(t) * RU * g + np.array([-HP * (1 - g), 0, 0]), g
for t in np.concatenate([np.linspace(-3.7 * TAU, -2 * TAU, 46, endpoint=False), np.linspace(-2 * TAU, -TAU, 44, endpoint=False), np.linspace(-TAU, 0, 72)]): TH.append(t); KK.append(1.); JN.append(0)
for a in np.linspace(.2, np.pi, 8): TH.append(.040 * np.sin(a) + .012); KK.append(1.028 - .052 * (1 - np.cos(a))); JN.append(1)
for t in np.linspace(-.05, -2.2, 18): TH.append(t); KK.append(.915 + .10 * t / 2.2); JN.append(2)
def cincin(t, k): c, g = pusat_t(t); e = 1. - .10 * np.clip(np.cos(al - np.pi) - .55, 0, 1); return c + (np.cos(al)[:, None] * er_(t) * 1. + np.sin(al)[:, None] * np.array([-1.04, 0, 0])) * (RT * g * k * e)[:, None]
V = np.array([cincin(t, k) for t, k in zip(TH, KK)]); nr = len(V); i, j = np.meshgrid(np.arange(nr - 1), np.arange(n_), indexing='ij'); i, j = i.ravel(), j.ravel(); j2 = (j + 1) % n_; F = np.vstack([np.stack([i * n_ + j, i * n_ + j2, (i + 1) * n_ + j2], 1), np.stack([i * n_ + j, (i + 1) * n_ + j2, (i + 1) * n_ + j], 1)]); V = V.reshape(-1, 3)
e0 = len(V); V = np.vstack([V, V[:n_].mean(0), V[-n_:].mean(0)]); k = np.arange(n_); F = np.vstack([F, np.stack([k, np.full(n_, e0), (k + 1) % n_], 1), np.stack([(nr - 1) * n_ + (k + 1) % n_, np.full(n_, e0 + 1), (nr - 1) * n_ + k], 1)]); N = normal_jala(V, F); b = 110 * n_
if ((V[b:b + n_] - V[b:b + n_].mean(0)) * N[b:b + n_]).sum() < 0: F, N = F[:, ::-1].copy(), -N
Tv = np.append(np.repeat(TH, n_), [TH[0], TH[-1]]); Jv = np.append(np.repeat(JN, n_), [0, 2]); pk = cKDTree(putar_c(V)); ck = Jala(putar_c(V), F, N @ RC.T, None); YMIN = ck.V[:, 1].min()
def ulir(P):
    """Titik cangkang -> (sudut ulir, sudut penampang derajat: 0 = tepi terluar, + = ke puncak, jenis 0 luar 1 bibir 2 dalam)."""
    d, i = pk.query(P, k=3); t0 = Tv[i[:, 0]]; Q = (P - (0, .004, 0) - AP) @ RC + AP; ph = np.arctan2(Q[:, 1] - C[1], Q[:, 2] - C[2]); t = PE - ph; t = t + TAU * np.round((t0 - t) / TAU); g = GR ** (t / TAU); er = np.stack([0 * t, np.sin(PE - t), np.cos(PE - t)], 1); c = C + er * (RU * g)[:, None] + np.stack([-HP * (1 - g), 0 * t, 0 * t], 1); D = Q - c; u, v = (D * er).sum(1), -D[:, 0] / 1.04; a = np.arctan2(v, u); rr = np.hypot(u, v) / (RT * g * (1 - .10 * np.clip(np.cos(a - np.pi) - .55, 0, 1))); lp = ss((t + .012) / .012); return t, np.degrees(a), np.maximum(lp, 2 * ss((.968 - rr) / .016) * (t > -2.4))
k_ = lambda v, f, s: derau(np.stack([v * f, 0 * v + s, 0 * v], 1), s)
def cat_cangkang(P, N, px, info):
    t, a, jn = ulir(P); n = len(P); v, g = fbm(P / .05, 4, 3), fbm(P / .012, 3, 6); w = campur(np.tile(lin('#b98a55'), (n, 1)), lin('#d9bd8c'), np.clip(.45 + .8 * v, 0, 1) * .7); w = campur(w, lin('#8a6238'), ss((k_(t, 9., 4) + .3 * g - .05) / .35) * .55)
    goy = 3.5 * k_(t, 3.2, 7) + 2.0 * g; api = .86 + .30 * k_(t, 3.1, 2) + .22 * k_(t, 11., 5)
    for a0, lb, kuat in ((3., 9., 1.), (47., 6.5, .9), (-37., 5.5, .85), (76., 3., .55), (-66., 3., .5)): w = campur(w, lin('#4a2a17'), ss((lb - np.abs(a - a0 + goy)) / 2.6 + .5) * np.clip(api, .45, 1) * kuat * .90)
    w = campur(w, lin('#f0e2c4'), .55 * np.exp(-((np.abs(a - 24. + goy) / 4.5) ** 2))); w = w * (1 - .20 * ss((np.sin(t * 46 + 1.6 * k_(t, 5., 9) + .8 * g) - .3) / .7) - .22 * ss((k_(t, 2.3, 11) - .42) / .10))[:, None]; w = campur(w, lin('#a58f73'), ss((-1.35 * TAU - t) / (1.1 * TAU)) * .75); w = campur(w, lin('#5b4430'), .5 * ss((.62 - info['ao']) / .35))
    bb = ss((jn - .25) / .4) * ss((1.5 - jn) / .3); w = campur(w, lin('#efe3cc'), bb); w = campur(w, lin('#d9c6ad') * (1 - .1 * g)[:, None], ss((jn - 1.2) / .3)); return dict(warna=np.clip(w, 0, 1), kasar=np.clip(.34 + .16 * g + .20 * ss((-1.3 * TAU - t) / TAU) - .08 * bb, .1, 1), logam=np.zeros(n))
def tg_cangkang(P): t, a, jn = ulir(P); g = GR ** (t / TAU); return g * (.0011 * np.sin(t * 46 + 1.6 * k_(t, 5., 9)) + .0006 * np.sin(t * 131 + 2.2 * k_(t, 9., 3)) - .0022 * np.exp(-((k_(t, 2.3, 11) - .5) / .05) ** 2)) * (jn < .3)
h.keras(ck, cat_cangkang, 'cangkang', kepadatan=1.25, tinggi=tg_cangkang)
# ---------------------------------------------------------------- tubuh lunak
idx = h.r.idx
def bobot_z(V):
    z = V[:, 2] + .25 * np.clip(V[:, 1] - .06, 0, .1); W = np.zeros((len(V), len(h.r.nama))); f = lambda a, r: ss((z - a) / (2 * r) + .5); c = [np.ones(len(V)), f(-.27, .060), f(-.125, .055), f(.125, .055), f(.292, .034) * ss((V[:, 1] - .052) / .030), np.zeros(len(V))]
    for i, nm in enumerate(('ekor2', 'ekor1', 'badan', 'leher', 'kepala')): W[:, idx[nm]] = np.clip(c[i] - c[i + 1], 0, 1)
    return W / W.sum(1, keepdims=True)
M = Medan(); M.tambah(lorong([((.010, -.430), .010, .010, .02), ((.016, -.365), .032, .026, .03), ((.024, -.255), .056, .046, .04), ((.030, -.125), .080, .064, .05), ((.034, .015), .094, .074, .05), ((.032, .140), .092, .062, .05), ((.026, .240), .074, .048, .04), ((.020, .312), .046, .032, .03)], (.012, .022)), .01, bobot_z)
M.tambah(lorong([((.007, -.448), .012, .007, .02), ((.008, -.365), .046, .010, .02), ((.009, -.255), .074, .012, .02), ((.010, -.125), .101, .013, .02), ((.010, .015), .117, .014, .02), ((.010, .140), .114, .014, .02), ((.010, .245), .092, .013, .02), ((.009, .330), .056, .010, .02)], (.010, .016)), .016, bobot_z)
M.tambah(elips((0, .098, .020), (.074, .078, .100)), .045, 'badan'); M.tambah(lorong([((.062, .050), .070, .062, .05), ((.082, .150), .064, .058, .05), ((.108, .232), .055, .052, .048), ((.130, .300), .051, .046, .044), ((.133, .345), .041, .036, .036)], (.05, .026)), .040, bobot_z)
for q, sg in SISI.items():
    a, b, c, d = TK[q]; fb = h.ruas_bobot(['kepala', 'mata1_' + q, 'mata2_' + q], c, .5); M.tambah(urat([a - d * .022, a + d * .010, b, c - d * .018, c], [.0165, .0128, .0098, .0082, .0082], 8), .016, fb); M.tambah(elips(c + d * .001, (.0112, .0118, .0112)), .005, fb)
    p, e = PR[q]; M.tambah(urat([p - (e - p) * .3, p, e], [.0125, .0095, .0072], 6), .012, 'peraba_' + q); M.tambah(elips(e, .0088), .005, 'peraba_' + q); M.tambah(elips((sg * .0155, .096, .366), (.0150, .0125, .0135)), .009, 'kepala')
M.kurang(kapsul((0, .104, .384), (0, .084, .376), .0032, .0030), .004); M.kurang(kotak((0, -.2, 0), (4, .4, 4), .001), .004)
omb = lambda P: .0042 * np.sin(P[:, 2] * 105 + 9 * np.sign(P[:, 0]) + 1.3 * derau(P / .05, 3)) * ss((.026 - P[:, 1]) / .012) * ss((np.abs(P[:, 0]) - .035) / .02); M.geser(omb)
ab, gl, tr, kk = lin('#8d7f6b'), lin('#4c4136'), lin('#b9ab93'), lin('#c7b798')
def warna(P, N, px, info):
    x, y, z = P.T; n = len(P); v, g = fbm(P / .06, 4, 3), fbm(P / .014, 3, 8); w = np.tile(ab, (n, 1)) * (1 + .18 * v)[:, None]; w = campur(w, gl, np.clip(ss((N[:, 1] + .1) / .9) * .50 + .25 * v, 0, .75)); w = campur(w, tr, ss((.052 - y) / .040) * .55); pt = np.exp(-((np.abs(x) - .020) / .0085) ** 2) * ss((z - .06) / .08) * ss((.33 - z) / .04) * ss((N[:, 1] - .2) / .4); w = campur(w, gl * .7, pt * .65); w = campur(w, kk, np.exp(-(x / .0055) ** 2) * ss((z - .06) / .08) * ss((.32 - z) / .04) * ss((N[:, 1] - .3) / .4) * .5)
    sk = ss((.0165 - y) / .005); w = campur(w, kk, sk * .55); w = campur(w, gl, sk * .5 * ss((np.sin(z * 210 + 4 * g) - .2) / .6)); 
    for q in SISI: a, b, c, d = TK[q]; s = np.clip(((P - a) @ d) / .178, -1, 1.2); r = np.linalg.norm(P - a - np.outer(s * .178, d), axis=1); w = campur(w, campur(np.tile(lin('#6f6353'), (n, 1)), lin('#a2947e'), ss((s - .2) / .7)), ss((.022 - r) / .008) * ss((s - .02) / .12) * .8)
    return dict(warna=np.clip(w, 0, 1), kasar=np.clip(.27 + .10 * g, .1, 1))
S1, S2 = (kat_sisik(warna, sk=sk, kasar=.36, relief=rl, kontras=.27, regang=(1, 1, 1.55), seed=sd, tepi=.34, acak=.80) for sk, rl, sd in ((.0098, .0026, 3), (.0046, .0009, 8)))
kecil = lambda P: np.clip(ss((.020 - P[:, 1]) / .006) + sum(ss((((P - TK[q][0]) @ TK[q][3]) - .006) / .016) * ss((.034 - np.linalg.norm(np.cross(P - TK[q][0], TK[q][3]), axis=1)) / .008) for q in SISI) + ss((P[:, 2] - .372) / .008), 0, 1)
def cat_kulit(P, N, px, info): a, b, m = S1[0](P, N, px, info), S2[0](P, N, px, info), kecil(P); r = {k: (a[k] * (1 - m[:, None]) + b[k] * m[:, None]) if np.ndim(a[k]) == 2 else a[k] * (1 - m) + b[k] * m for k in ('warna', 'kasar', 'logam')}; return r
tg_kulit = lambda P: S1[1](P) * (1 - kecil(P)) + S2[1](P) * kecil(P)
h.kulit(M, .0048, 13500, cat_kulit, tg_kulit, halus_bobot=6, fokus=[((0, .150, .350), .110, 1.9), (TK['kiri'][2], .040, 1.8), (TK['kanan'][2], .040, 1.8)], sisa=.002)
# tepi mantel: bibir lunak mengelilingi mulut cangkang
a = np.linspace(0, TAU, 49)[:-1]; c0, g0 = pusat_t(.012); mt = putar_c(c0 + (np.cos(a)[:, None] * er_(.012) + np.sin(a)[:, None] * np.array([-1.04, 0, 0])) * RT * .93); arh = RC @ (np.array([0, -np.cos(PE), np.sin(PE)]) * 1.); arh = -arh if arh[1] > 0 else arh; mt = mt + arh * .004
h.tambah = None; h.keras(sapu(mt, lingkaran(1., 12), skala=.0150 * (1 + .16 * np.sin(a * 11 + 1) + .10 * np.sin(a * 5)), tutup=True, tajam=80), cat_kulit, 'cangkang', kepadatan=.9, tinggi=lambda P: S2[1](P))
# mata: butir hitam mengilap di ujung tentakel
for q, sg in SISI.items(): a, b, c, d = TK[q]; f = satuan(d * .55 + np.array([sg * .10, .05, .62])); h.keras(bola(.0064, c + f * .0106, 20, 13), polos('#0b0908', .08, 0, .02, .01), 'mata2_' + q, kepadatan=1.2); 
h.rakit(1536, 1024)
# ---------------------------------------------------------------- gerak
sn = lambda t, D, k=1, f=0.: np.sin(TAU * k * t / D + f)
def tentakel(t, D, amp=1.):
    R = {}
    for q, s in SISI.items(): f = 0. if s > 0 else 1.9; R['mata1_' + q] = np.array([amp * .09 * sn(t, D, 1, f), 0, amp * s * .09 * sn(t, D, 1, f + 1.1)]); R['mata2_' + q] = np.array([amp * .16 * sn(t, D, 1, f - .8), 0, amp * s * .14 * sn(t, D, 1, f + .3)]); R['peraba_' + q] = np.array([amp * .16 * sn(t, D, 2, f), amp * s * .10 * sn(t, D, 1, f), 0])
    return R
def diam(t, D=5.): return {**tentakel(t, D), 'cangkang': np.array([.012 * sn(t, D), 0, .014 * sn(t, D, 1, 1.)]), 'leher': np.array([.035 * sn(t, D, 1, .5), .09 * sn(t, D), 0]), 'kepala': np.array([.05 * sn(t, D, 1, -.2), .15 * sn(t, D, 1, -.6), .03 * sn(t, D, 1, .4)]), 'ekor1': np.array([0, .035 * sn(t, D, 1, .6), 0]), 'ekor2': np.array([0, .07 * sn(t, D, 1, .1), 0])}, {'badan': np.array([0, .0012 * sn(t, D), 0])}
def jalan(t, D=2.6):
    A = .021; g = lambda f: sn(t, D, 1, f); R = tentakel(t, D, .8); T = {n: np.array([0, 0, v]) for n, v in dict(kepala=A * .6 * g(-2.4), leher=A * g(-1.8), badan=A * .55 * g(-.9), ekor1=A * g(2.6), ekor2=A * 1.1 * g(3.1)).items()}
    R.update(kepala=np.array([.05 * g(-1.2), .04 * g(.4), 0]), leher=np.array([-.03 * g(-1.4), .03 * g(1.), 0]), ekor1=np.array([0, .03 * g(.3), 0]), ekor2=np.array([0, .05 * g(-.4), 0]), cangkang=np.array([.030 * g(-1.7), 0, .020 * g(-.2)])); T['kepala'][1] = .004 * g(-1.6); T['cangkang'] = np.array([0, .0030 * sn(t, D, 2, .4), A * .55 * g(-1.15)]); return R, T
def sembunyi(t, D=8.):
    e = lambda a, b, c, d: float(ss((t - a) / (b - a)) * ss((d - t) / (d - c))); et, ek, eb = e(.35, 1.25, 6.2, 7.6), e(.7, 1.9, 5.2, 6.7), e(1.2, 2.5, 4.5, 6.0); R, T = diam(t * 5. / D); R = {n: v * (1 - .9 * ek) for n, v in R.items()}; T = {n: v * (1 - ek) for n, v in T.items()}; goy = .05 * np.sin(TAU * (t - 3.) / .9) * float(ss((t - 2.9) / .3) * ss((4.5 - t) / .8)); z3 = np.zeros(3); turun = -(YMIN - .001) * eb
    # telapak kaki tetap di tanah selama badan memendek, lalu seluruh badan masuk ke mulut cangkang
    sk = {'badan': 1 - .76 * eb, 'leher': 1 - .30 * ek, 'kepala': 1 - .30 * ek, 'ekor1': 1 - .30 * ek, 'ekor2': 1 - .40 * ek, **{'mata1_' + q: 1 - .66 * et for q in SISI}, **{'mata2_' + q: 1 - .35 * et for q in SISI}, **{'peraba_' + q: 1 - .70 * et for q in SISI}}
    m = float(ss((eb - .40) / .60)); yb = (1 - m) * -.150 * (1 - sk['badan']) + m * (turun + .044)
    for n, r, g in (('kepala', (.12 * ek, 0, 0), (0, -.004 * ek, -.070 * ek)), ('leher', (0, 0, 0), (0, -.075 * .30 * ek, -.090 * ek)), ('ekor1', (0, 0, 0), (0, -.050 * .30 * ek, .095 * ek)), ('ekor2', (0, 0, 0), (0, -.035 * .40 * ek, .075 * ek)), ('cangkang', (0, 0, goy), (0, turun + .12 * abs(goy), 0)), ('badan', (0, 0, goy), (0, yb, .010 * eb)), *[('mata1_' + q, (.25 * et, 0, s * .10 * et), z3) for q, s in SISI.items()]): R[n] = R.get(n, z3) + r; T[n] = T.get(n, z3) + g
    return R, T, sk
def klip_(nm, D, f, loop=True):
    def g(t): o = f(t); R, T = {n: euler(v) for n, v in o[0].items()}, o[1]; [R.__setitem__(n, R.get(n, np.eye(3)) * s) for n, s in (o[2] if len(o) > 2 else {}).items()]; return h.fk(R, T)
    h.tambah_klip(nm, D, g, loop)
klip_('Diam', 5., diam); klip_('Jalan', 2.6, jalan); klip_('Sembunyi', 8., sembunyi, False); print('YMIN cangkang', YMIN); h.simpan('siput')
