"""Kaktus: kaktus tiang berusuk dengan gugus duri di tiap mata duri, dua lengan melengkung ke atas, pangkal bergabus, bunga merah muda berbenang sari di pucuk, di atas pasir gurun berbatu. Klip: Diam, Angin, Mekar."""
import sys; sys.path.insert(0, '..'); sys.path.insert(0, '.')
from tumbuhan import *
h = Tumbuhan('Kaktus'); rg = np.random.default_rng(8); YB = 1.645; h.tulang('akar', None, (0, 0, 0)); h.tulang('batang_1', 'akar', (0, .05, 0)); h.tulang('batang_2', 'batang_1', (0, .62, 0)); h.tulang('pucuk', 'batang_2', (0, 1.18, 0))
AR = {'kanan': [(-.10, .62, 0), (-.27, .625, .01), (-.385, .665, .012), (-.430, .77, .012), (-.436, .92, .008), (-.430, 1.10, 0)], 'kiri': [(.10, .80, 0), (.27, .800, -.01), (.372, .838, -.012), (.412, .93, -.012), (.418, 1.08, -.008), (.412, 1.30, 0)]}
for q, P in AR.items(): h.tulang('lengan_%s_1' % q, 'batang_2' if q == 'kiri' else 'batang_1', P[0]); h.tulang('lengan_%s_2' % q, 'lengan_%s_1' % q, P[3])
h.tulang('bunga', 'pucuk', (0, YB, 0))
def rusuk(n, d, m=5): a = np.linspace(0, TAU, n * m * 2 + 1)[:-1]; r = 1 - d * (1 - np.abs(np.cos(a * n / 2)) ** .75); return np.stack([np.cos(a) * r, np.sin(a) * r], 1)
def tiang(P, R, n, dalam, tl, seed):
    """Batang berusuk: sapuan penampang bintang, kulit hijau berlilin, mata duri, gugus duri."""
    P, R = np.asarray(P, float), np.asarray(R, float); j = sapu(P, rusuk(n, dalam), skala=R, atas=(0, 0, 1), tajam=80); T = satuan_baris(np.gradient(P, axis=0)); po = cKDTree(P)
    U = np.array([0, 0, 1.]); sb = []; u0 = satuan(U - T[0] * (U @ T[0]))                      # bingkai sejajar seperti sapu
    for i in range(len(P)): u0 = satuan(u0 - T[i] * (u0 @ T[i])); sb.append((u0, np.cross(T[i], u0)))
    # sudut rusuk dicari langsung dari titik jala terluar tiap cincin
    k = len(rusuk(n, dalam)); V = j.V[:len(P) * k].reshape(len(P), -1, 3) if len(j.V) >= len(P) * k else None; a, b = lin('#3f7a3a'), lin('#8a7a52')
    def cat(P_, N, px, info):
        d, i = po.query(P_); c = P[i]; rr = np.linalg.norm(P_ - c - T[i] * ((P_ - c) * T[i]).sum(1, keepdims=True), axis=1) / np.maximum(R[i], 1e-4); e = ss((rr - (1 - dalam)) / dalam); f = fbm(P_ / .05, 4, seed); g = fbm(P_ / .010, 3, seed + 1); w = np.tile(a, (len(P_), 1)) * (.62 + .52 * e + .22 * f + .10 * g)[:, None]; w = campur(w, lin('#a9c77a'), .28 * e ** 3); y = P_[:, 1]; gb = ss((.26 + .10 * f - y) / .10) * (tl == 'batang'); w = campur(w, b * (1 + .3 * g)[:, None], gb * .9); l = ss((fbm(P_ / .035, 2, seed + 7) - .40) / .03) * (e > .4); w = campur(w, lin('#c5a774'), l * .7); return dict(warna=np.clip(w, 0, 1), kasar=np.clip(.48 + .35 * gb + .10 * f + .2 * l, 0, 1), logam=np.zeros(len(P_)))
    return j, cat, T
bd = Bahan('duri', '#ffffff', .5, dua_sisi=True); bobot_b = lambda V: h.bobot_rantai(['batang_1', 'batang_2', 'pucuk'], (V[:, 1] - .05) / 1.60, [0, .36, .71])
def duri(V0, cN, W, n, L):
    """Gugus duri lurus menyebar dari mata duri (segitiga tipis)."""
    V, F = [], []
    for c, nn in zip(V0, cN):
        s = satuan(np.cross(nn, (.3, 1, .2))); q = np.cross(nn, s)
        for k in range(n): a = TAU * k / n + rg.uniform(-.3, .3); e = 1.15 if k else 0.; d = satuan(nn * (1. if k else 1.6) + (s * np.cos(a) + q * np.sin(a)) * e * rg.uniform(.7, 1.2)); l = L * rg.uniform(.65, 1.1) * (1 if k else 1.25); z = satuan(np.cross(d, (.2, .5, .8))) * .0011; o = len(V); V += [c - z, c + z, c + d * l]; F.append((o, o + 1, o + 2))
    V, F = np.array(V), np.array(F); N = np.repeat(cN, 3 * n, 0); t = np.tile((0., 0., 1.), len(V) // 3); h.warna_(Jala(V, F, N, None), bd, '#c9a25a', W, '#f6efd8', t)
def mata(P, R, n, T, jarak, y0, y1, W, L, nd_, dalam):
    d = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]); s = np.arange(y0, y1, jarak); C, N_ = [], []; U = np.array([0, 0, 1.])
    for m, x in enumerate(s):
        p = np.array([np.interp(x, d, P[:, i]) for i in range(3)]); t = satuan(np.array([np.interp(x, d, T[:, i]) for i in range(3)])); r = np.interp(x, d, R); u = satuan(U - t * (U @ t)); v = np.cross(t, u)
        for k in range(n): a = TAU * k / n; e = u * np.cos(a) + v * np.sin(a); C.append(p + e * r * .995); N_.append(e)
    return np.array(C), np.array(N_)
# batang utama
yy = np.concatenate([np.linspace(-.02, 1.42, 30), 1.42 + .235 * np.sin(np.linspace(0, np.pi / 2, 10)[1:])]); rr = np.interp(yy, [-.02, .10, .50, 1.0, 1.42], [.120, .140, .166, .170, .158]); c_ = yy > 1.42; rr[c_] = .158 * np.cos(np.arcsin(np.clip((yy[c_] - 1.42) / .236, 0, 1))) ** .9; rr[-1] = .012; PB = np.stack([.010 * np.sin(yy * 3), yy, .008 * np.sin(yy * 2.3 + 1)], 1); jb, cb, TB = tiang(PB, rr, 15, .20, 'batang', 3); h.b.tambah(jb, cb, tulang=bobot_b, kepadatan=1., tinggi=lambda P: .0020 * fbm(P / .012, 3, 4)); C, Nn = mata(PB, rr, 15, TB, .052, .22, 1.62, None, .034, 7, .20); duri(C, Nn, bobot_b, 7, .036)
for q, A in AR.items():
    P = np.asarray(haluskan_jalur(A, 7)); n = len(P); t = np.linspace(0, 1, n); r = np.interp(t, [0, .10, .30, .75, 1], [.060, .074, .092, .098, .092]); e = np.linspace(0, np.pi / 2, 8)[1:]; d = satuan(P[-1] - P[-2]); P = np.vstack([P, [P[-1] + d * .118 * np.sin(x) for x in e]]); r = np.concatenate([r, .092 * np.cos(e) ** .9]); r[-1] = .008; ja, ca, TA = tiang(P, r, 11, .20, 'lengan', 5 if q == 'kiri' else 9); dl = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]); po = cKDTree(P); nl = ['lengan_%s_1' % q, 'lengan_%s_2' % q]; wf = lambda V, po=po, dl=dl, nl=nl: h.bobot_rantai(nl, dl[po.query(V)[1]] / dl[-1], [0, .52]); h.b.tambah(ja, ca, tulang=wf, kepadatan=.9, tinggi=lambda P: .0018 * fbm(P / .012, 3, 4)); C, Nn = mata(P, r, 11, TA, .050, .14, dl[-1] - .02, None, .03, 6, .20); duri(C, Nn, wf, 6, .031)
# bunga: tabung bersisik, kelopak dua lapis, benang sari, putik
B0 = np.array([.010 * np.sin(YB * 3), YB, .008 * np.sin(YB * 2.3 + 1)]); h.tambah(bubut([(.018, -.012), (.024, .012), (.020, .034), (.030, .058), (.028, .060), (0, .040)], 18, B0, tajam=50), polos('#7fa05a', .6, 0, .15, .01), 'bunga', kepadatan=.8, bayang=False); bk = bahan_helai('kelopak', 5, .04, .14, .5, 64, 160, tembus=1.); KL = []
for k in range(8):
    a = TAU * k / 8; p = B0 + np.array([np.cos(a) * .022, .050, np.sin(a) * .022]); h.tulang('kelopak_%d' % (k + 1), 'bunga', p); KL.append((a, p))
    for lp, (L, w0, a2, naik, c1, c2) in enumerate(((.115, .0250, 0., .50, '#f7b3cf', '#e0508f'), (.090, .0210, TAU / 16, .95, '#fbd3e2', '#ee7fae'))): b = a + a2; q = B0 + np.array([np.cos(b) * .020, .052 + .004 * lp, np.sin(b) * .020]); o = np.array([np.cos(b), 0, np.sin(b)]); t = np.linspace(0, 1, 9); PP = q + o * (L * .86 * t ** 1.05)[:, None] + np.array([0, 1., 0]) * (L * naik * np.sin(t * 2.0) * .75 - L * .10 * t ** 3)[:, None]; H = helai(PP, np.cross((0, 1, 0), o), w0 * np.interp(t, [0, .25, .62, .88, 1], [.80, .90, 1., .70, .06]), 5, -.34); h.daun(H, bk, c1, (lambda X, n='kelopak_%d' % (k + 1): (X.__setitem__((slice(None), h.r.idx[n]), 1.), X)[1])(h.W0(len(H[0])) if 0 else np.zeros((len(H[0]), 64))), c2)
bs = Bahan('benang', '#ffffff', .6)
for k in range(46): a, r = 2.39996 * k, .024 * np.sqrt((k + .5) / 46); p = B0 + np.array([np.cos(a) * r, .046, np.sin(a) * r]); d = satuan(np.array([np.cos(a) * r * 17, 1., np.sin(a) * r * 17])); L = .030 + .010 * rg.uniform(); h.warna_(sapu([p, p + d * L], lingkaran(.0008, 3), ujung=False), bs, '#f4e7a0', 'bunga'); h.warna_(bola((.0021, .0029, .0021), p + d * L, 6, 4), bs, '#f0b520', 'bunga')
h.warna_(sapu([B0 + (0, .045, 0), B0 + (0, .088, 0)], lingkaran(.0021, 6)), bs, '#d9e08a', 'bunga'); [h.warna_(sapu([B0 + (0, .086, 0), B0 + (np.cos(a) * .010, .096, np.sin(a) * .010)], lingkaran(.0014, 5)), bs, '#d9e08a', 'bunga') for a in np.arange(6) * TAU / 6]
h.tanah(.43, .43, .050, '#c9a368', 14, 7, segitiga=1800, warna_batu='#a5835a'); h.rakit(1024, 1024, ukuran_orm=512)
def ayun(t, u, A, mr=0., kn=0., buka=1.):
    R = {'batang_1': euler((gab(u, (1, A * .25, 0)), 0, -mr * .3 + gab(u, (1, A * .3, 1)))), 'batang_2': euler((gab(u, (1, A * .4, .5)), 0, -mr * .4 + gab(u, (1, A * .5, 1.4)))), 'pucuk': euler((gab(u, (1, A * .5, 1.)), 0, -mr * .5 + gab(u, (1, A * .6, 1.8))))}
    for q, f in (('kanan', 0.), ('kiri', 1.3)): R['lengan_%s_1' % q] = euler((gab(u, (1, A * .8, f)), 0, gab(u, (1, A * .7, f + 1), (2, A * .3, f)))); R['lengan_%s_2' % q] = euler((gab(u, (1, A * 1.1, f + .5)), 0, gab(u, (1, A * .9, f + 1.5), (2, A * .4, f))))
    R['bunga'] = euler((gab(u, (1, A * 1.5, 2)), 0, -mr + gab(u, (1, A * 1.8, 2.6))))
    for k, (a, p) in enumerate(KL): ax = np.array([-np.sin(a), 0, np.cos(a)]); b = (1 - buka) * (1.22 - .10 * (k % 2)) + gab(u, (1, A * 1.1, k * .8)); R['kelopak_%d' % (k + 1)] = putar(ax, b)
    return R, {}
MK = kunci_((0, 0), (.35, -1.), (.55, -1.), (2.35, .06), (2.65, 0), (3., 0)); h.angin('Diam', 4., lambda t, u: ayun(t, u, .010)); h.angin('Angin', 2., lambda t, u: ayun(t, u, .030, .035)); h.angin('Mekar', 3., lambda t, u: ayun(t, 0., .010, 0., 0., 1. + MK(t)), False); h.simpan('kaktus')
