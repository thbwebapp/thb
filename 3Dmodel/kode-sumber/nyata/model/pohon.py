"""Pohon: pohon rindang dengan akar banir, kulit batang berlekuk dan berlumut, dahan bercabang sampai ranting, dan ribuan helai daun yang ikut bergetar per gugus. Klip: Diam, Angin."""
import sys; sys.path.insert(0, '..'); sys.path.insert(0, '.')
from tumbuhan import *
h = Tumbuhan('Pohon'); rg = np.random.default_rng(12); TB = np.asarray(haluskan_jalur([(0, -.05, 0), (.035, .65, .015), (-.010, 1.30, -.02), (.020, 1.95, .015), (.010, 2.60, 0), (.05, 3.30, .03), (.0, 3.95, .0)], 8)); h.tulang('akar', None, (0, 0, 0)); bt = lambda y: np.array([np.interp(y, TB[:, 1], TB[:, i]) for i in range(3)])
h.tulang('batang_1', 'akar', (0, .05, 0)); h.tulang('batang_2', 'batang_1', bt(.85)); h.tulang('batang_3', 'batang_2', bt(1.60)); h.tulang('pucuk', 'batang_3', bt(2.45)); DH = []
for i, (a, y0, r1, y1) in enumerate(((.35, 1.62, 1.18, 3.02), (2.05, 1.86, 1.10, 3.32), (3.55, 1.50, 1.24, 2.86), (5.15, 1.98, 1.05, 3.46))): o = np.array([np.cos(a), 0, np.sin(a)]); s0 = bt(y0); e = o * r1 + (0, y1, 0); P = np.asarray(haluskan_jalur([s0, s0 + o * .26 + (0, .20, 0), lerp(s0, e, .55) + (0, .10, 0) + np.cross(o, (0, 1, 0)) * rg.uniform(-.12, .12), e], 8)); n = 'dahan_%d' % (i + 1); h.tulang(n, 'batang_3' if y0 > 1.55 else 'batang_2', P[2]); h.tulang(n + '_ujung', n, P[14]); DH.append((n, P, o))
# rangka titik berbobot untuk kulit batang
SP, SW = [], []
def bbt(d): w = np.zeros(64); [w.__setitem__(h.r.idx[k], v) for k, v in d.items()]; return w
for p in TB: y = p[1]; a, b, c = ss((y - .55) / .6), ss((y - 1.3) / .6), ss((y - 2.1) / .7); SP.append(p); SW.append(bbt({'batang_1': (1 - a), 'batang_2': a * (1 - b), 'batang_3': a * b * (1 - c), 'pucuk': a * b * c}))
for n, P, o in DH:
    i0 = np.argmin(np.linalg.norm(TB - P[0], axis=1)); w0 = SW[i0]
    for k, p in enumerate(P): u = k / (len(P) - 1); a, b = ss((u - .02) / .16), ss((u - .42) / .30); SP.append(p); SW.append(w0 * (1 - a) + a * bbt({n: 1 - b, n + '_ujung': b}))
SP, SW = np.array(SP), np.array(SW); ps = cKDTree(SP)
def wf(V): d, i = ps.query(V, k=5); w = 1 / (d + .02) ** 2; w /= w.sum(1, keepdims=True); return (SW[i] * w[..., None]).sum(1)[:, :len(h.r.nama)]
M = Medan(); rb = lambda y: np.interp(y, [-.05, .10, .45, 1.3, 2.2, 3.95], [.255, .225, .178, .150, .110, .030]); M.tambah(rantai([tuple(p) for p in TB[::3]], [float(rb(p[1])) for p in TB[::3]]))
for n, P, o in DH: M.tambah(rantai([tuple(p) for p in P[::3]] + [tuple(P[-1])], list(np.linspace(.098, .034, len(P[::3]))) + [.030]), .050)
for k in range(7): a = TAU * k / 7 + rg.uniform(-.25, .25); o = np.array([np.cos(a), 0, np.sin(a)]); q = np.cross(o, (0, 1, 0)); R = rg.uniform(.46, .70); M.tambah(rantai([tuple(o * .10 + (0, .42, 0)), tuple(o * .22 + (0, .16, 0)), tuple(o * R * .66 + (0, .040, 0) + q * rg.uniform(-.06, .06)), tuple(o * R + (0, -.035, 0) + q * rg.uniform(-.12, .12))], [.085, .080, .050, .022]), .075)
M.iris(kotak((0, 2.98, 0), (6, 6, 6), .001), .004); ck, rl = kulit_kayu('#7a6248', '#33271b', .060, 3.4, .016, 3, .55); h.sdf(M, .032, 9000, ck, 'akar', tinggi=rl, h_normal=.010); h.b.L[-1]['tulang'] = wf
# cabang dan ranting
bk = Bahan('ranting', '#ffffff', .9); TJ = np.array([0, 3.72, 0]); GB = []
def cabang(P, r0, r1, W, s=6): h.warna_(sapu(P, lingkaran(1., s), skala=np.linspace(r0, r1, len(P))), bk, '#665038', W)
UJ = []
for n, P, o in DH + [('pucuk', TB[TB[:, 1] > 2.2], None)]:
    m = 7 if o is not None else 9
    for k in range(m):
        u = .34 + .64 * k / (m - 1); j = u * (len(P) - 1); i = min(int(j), len(P) - 2); c = lerp(P[i], P[i + 1], j - i); d = satuan(P[i + 1] - P[i]); a = 2.39996 * k + (0 if o is None else o[0] * 3); q = np.array([np.cos(a), .25, np.sin(a)]); dd = satuan(d * .75 + q * .95 + (c - TJ) * .28 + (0, .18, 0)); L = rg.uniform(.42, .72) * (1.05 - .35 * (u - .34)); PC = lengkung(c, dd, L, -.10, 6, 1.6) + rg.normal(size=(6, 3)) * .008 * np.arange(6)[:, None] / 5; W = wf(c[None])[0]; cabang(PC, .021 * (1.15 - .5 * u), .006, np.repeat(W[None], len(sapu(PC, lingkaran(1., 6)).V), 0)); UJ.append((PC[-1], satuan(PC[-1] - PC[-2]), W, n))
        for z in range(3): e = PC[2 + z]; b = a + 2.1 * z; d3 = satuan(dd * .6 + np.array([np.cos(b), .35, np.sin(b)]) + (e - TJ) * .25); P3 = lengkung(e, d3, rg.uniform(.22, .38), -.06, 4, 1.5); cabang(P3, .0075, .0030, np.repeat(W[None], len(sapu(P3, lingkaran(1., 4)).V), 0), 4); UJ.append((P3[-1], d3, W, n)); UJ.append((P3[1], d3, W, n))
# gugus daun: tiap gugus punya tulang getar sendiri
E = np.array([q[0] for q in UJ]); NG = 16; C = E[rg.choice(len(E), NG, False)]
for _ in range(12): lb = cKDTree(C).query(E)[1]; C = np.array([E[lb == g].mean(0) if (lb == g).any() else C[g] for g in range(NG)])
lb = cKDTree(C).query(E)[1]; ind = []
for g in range(NG): ns = [UJ[i][3] for i in np.flatnonzero(lb == g)]; n = max(set(ns), key=ns.count) if ns else 'pucuk'; n = n if n == 'pucuk' else n + '_ujung'; h.tulang('daun_%d' % (g + 1), n, C[g]); ind.append(n)
bd = tekstur_rumpun('daun', 10, 512, (.27, .34), .19, (32, 78), ('#38611f', '#6c9732'), '#a5c069', seed=4, kasar=.74); VV, FF, NN, UU, CC, WW, o_ = [], [], [], [], [], [], 0
def tempel_daun(p, d, g, sk):
    global o_
    nk = satuan((p - (0, 3.35, 0)) * (1, 1.15, 1) + (0, .35, 0)); n = satuan(nk + rg.normal(size=3) * .55); V, F, N, U = kartu(p - d * sk * .25, satuan(d + rg.normal(size=3) * .45 - (0, .25, 0)), n, sk, .20, nk); dl = np.clip(np.linalg.norm((p - (0, 3.55, 0)) / (1.75, 1.75, 1.75)), 0, 1); c = (.62 + .46 * dl + .10 * nk[1]) * rg.uniform(.84, 1.14) * np.array([rg.uniform(.92, 1.14), 1., rg.uniform(.80, 1.05)]); VV.append(V); FF.append(F + o_); NN.append(N); UU.append(U); CC.append(np.tile(np.clip(c, 0, 1.0), (len(V), 1))); w = np.zeros(64); w[h.r.idx['daun_%d' % (g + 1)]] = 1; WW.append(np.tile(w, (len(V), 1))); o_ += len(V)
for (p, d, W, n), g in zip(UJ, lb):
    for z in range(6): tempel_daun(p + rg.normal(size=3) * (.13, .11, .13), satuan(d + rg.normal(size=3) * .8), g, rg.uniform(.34, .50))
jd = Jala(np.vstack(VV), np.vstack(FF), np.vstack(NN), bd, np.vstack(UU), C=np.vstack(CC)); jd.Wb = np.vstack(WW)[:, :len(h.r.nama)]; h.jala.append(jd)
for j in h.jala:
    if getattr(j, 'Wb', None) is not None and j.Wb.shape[1] > len(h.r.nama): j.Wb = j.Wb[:, :len(h.r.nama)]
h.rakit(1024, 1024, ukuran_orm=512, ao_kuat=.35)
def tiup(u, A, mr=0., k1=1):
    R = {'batang_1': euler((gab(u, (1, A * .06, .4)), 0, -mr * .06 + gab(u, (1, A * .07, 0)))), 'batang_2': euler((gab(u, (1, A * .10, .7)), 0, -mr * .10 + gab(u, (1, A * .12, .3)))), 'batang_3': euler((gab(u, (1, A * .14, 1.)), 0, -mr * .14 + gab(u, (1, A * .18, .6)))), 'pucuk': euler((gab(u, (1, A * .30, 1.3)), 0, -mr * .25 + gab(u, (1, A * .34, .9), (2, A * .12, 0))))}
    for i, (n, P, o) in enumerate(DH): f = 1.6 * i; R[n] = euler((gab(u, (1, A * .32, f)), gab(u, (1, A * .20, f + 1)), -mr * .22 + gab(u, (1, A * .34, f + .8), (2, A * .12, f)))); R[n + '_ujung'] = euler((gab(u, (1, A * .45, f + .7), (k1 + 1, A * .16, f)), 0, -mr * .30 + gab(u, (1, A * .48, f + 1.3), (k1 + 1, A * .18, f + 2))))
    for g in range(NG): f = C[g][0] * 1.6 + C[g][2] * 1.1 + g; R['daun_%d' % (g + 1)] = euler((gab(u, (k1 + 1, A * .50, f), (2 * k1 + 1, A * .24, f * 2)), gab(u, (k1, A * .45, f + 1)), gab(u, (k1 + 1, A * .50, f + 2), (2 * k1 + 1, A * .24, f * 1.7))))
    return R, {}
h.angin('Diam', 4., lambda t, u: tiup(u, .035, 0., 1)); h.angin('Angin', 2., lambda t, u: tiup(u, .115, .16, 2)); h.simpan('pohon')
