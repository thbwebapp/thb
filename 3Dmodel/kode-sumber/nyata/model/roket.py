"""Roket peluncur bertingkat (rancangan sendiri, tanpa merek) di landasannya: tingkat pertama bermesin empat, dua pendorong samping bersirip, cincin antartingkat,
tingkat kedua, dan selubung hidung dua belah yang membuka memperlihatkan satelit berpanel surya lipat. Landasan beton berparit api, meja luncur dengan penjepit berengsel,
menara layanan rangka baja dengan dua lengan ayun, tangki bola, antena pelacak. Klip: Diam, Meluncur, Memisah."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mesin import *
from benda import _pecah
import mapbox_earcut as ec
_silin = silin
def silin(a, b, r, r2=None, bevel=.004, sisi=16, n=1): return _silin(a, b, r, r2, bevel, sisi, n)
def bata(a, b, w, d=None, atas=(0, 0, 1)):
    """Batang baja lurus hemat titik."""
    e = satuan(np.asarray(b, float) - a); atas = atas if abs(e @ satuan(atas)) < .95 else ((0, 1, 0) if abs(e[1]) < .9 else (0, 0, 1)); return sapu([a, b], persegi(w, d or w), atas=atas)
def bubut_sebagian(pr, a0, a1, n=22, c=(0, 0, 0), tajam=32):
    """Bubutan sebagian busur (a0..a1 dari +z ke +x) dari profil tertutup (r, y) berlawanan jarum jam, kedua ujungnya ditutup."""
    pr = np.asarray(pr, float); T, N2, S = _pecah(pr, tajam, True); A = np.linspace(a0, a1, n + 1); D = np.stack([np.sin(A), 0 * A, np.cos(A)], 1); m = n + 1; Y = np.array([0, 1., 0])
    V = (T[:, 0][:, None, None] * D[None] + T[:, 1][:, None, None] * Y).reshape(-1, 3); N = (N2[:, 0][:, None, None] * D[None] + N2[:, 1][:, None, None] * Y).reshape(-1, 3); i = np.arange(n); F = []
    for p, q in S: F += [np.stack([p * m + i, p * m + i + 1, q * m + i + 1], 1), np.stack([p * m + i, q * m + i + 1, q * m + i], 1)]
    F = np.vstack(F); tri = ec.triangulate_float64(pr, np.array([len(pr)], np.uint32)).reshape(-1, 3).astype(np.int64); Vs, Ns, Fs, o = [V], [N], [F], len(V)
    for a, sg in ((a0, -1.), (a1, 1.)): d = np.array([np.sin(a), 0, np.cos(a)]); Vs.append(pr[:, :1] * d + pr[:, 1:] * Y); Ns.append(np.tile(sg * np.array([np.cos(a), 0, -np.sin(a)]), (len(pr), 1))); Fs.append(tri + o); o += len(pr)
    V, N, F = np.vstack(Vs), satuan_baris(np.vstack(Ns)), np.vstack(Fs); fn = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]); ok = np.linalg.norm(fn, axis=1) > 1e-12; F, fn = F[ok], fn[ok]; b = (fn * N[F].sum(1)).sum(1) < 0; F[b] = F[b][:, ::-1]; return Jala(V + np.asarray(c, float), F, N, None)
h = Mesin('Roket')
# ---------------------------------------------------------------- ukuran
R1, RF, YB, Y12, YC2, YF, YTOP = .80, .93, 2.36, 9.95, 12.25, 12.62, 16.35            # jari-jari badan dan selubung; dasar, sambungan tingkat 1-2, pangkal kerucut, selubung, puncak
XP, RP, YP0, YP1 = 1.30, .43, 2.44, 8.35                                               # pendorong samping
ZT, WT, YT = -3.35, .72, 15.2                                                          # menara: pusat z, setengah lebar, tinggi
LA = (8.95, 11.35)                                                                     # tinggi lengan ayun
ES = np.array([-.62, 0, ZT + WT + .10])                                                # engsel lengan (x, -, z)
# ---------------------------------------------------------------- rangka tulang
h.tulang('akar', None, (0, 0, 0)); h.tulang('roket', 'akar', (0, YB, 0)); h.tulang('api_utama', 'roket', (0, 1.86, 0))
for q, sg in SISI.items(): h.tulang('pendorong_' + q, 'roket', (sg * XP, 5., 0)); h.tulang('api_' + q, 'pendorong_' + q, (sg * XP, 1.90, 0))
h.tulang('tingkat2', 'roket', (0, Y12, 0)); h.tulang('api_dua', 'tingkat2', (0, 9.40, 0))
for q, sg in SISI.items(): h.tulang('hidung_' + q, 'tingkat2', (sg * RF, YF, 0))
YS = 13.55; h.tulang('satelit', 'tingkat2', (0, YS, 0)); PX, PW = (.375, .420, .465), .30
for q, sg in SISI.items():
    par = 'satelit'
    for i, (x, z) in enumerate(((PX[0], -PW), (PX[1], PW), (PX[2], -PW))): n = 'panel%d_%s' % (i + 1, q); h.tulang(n, par, (sg * x, YS, z)); par = n
for i, y in enumerate(LA): h.tulang('lengan%d' % (i + 1), 'akar', ES + (0, y, 0))
JP = [((0, 0, 1.), 1.02), ((0, 0, -1.), 1.02), ((1., 0, 0), XP + RP + .20), ((-1., 0, 0), XP + RP + .20)]
for i, (d, r) in enumerate(JP): h.tulang('jepit%d' % (i + 1), 'akar', np.array(d) * r + (0, 2.14, 0))
AN = np.array([3.15, 0, 2.55]); h.tulang('antena', 'akar', AN + (0, 1.62, 0)); h.tulang('piring', 'antena', AN + (0, 1.95, 0)); h.tulang('suar', 'akar', (0, YT + .62, ZT))
NS, NU = 14, 6
for i in range(NS): h.tulang('asap%d' % (i + 1), 'akar', (0, .3, 0))
for i in range(NU): h.tulang('uap%d' % (i + 1), 'roket', (0, 9.3, 0))
# ---------------------------------------------------------------- bahan
putih, jingga, biru, arang = '#f1f0ea', '#e4602a', '#1f3c63', '#2a2e33'
def sudut(P, x0=0.): return np.arctan2(P[:, 0] - x0, P[:, 2])
KY = np.array([2.36, 2.98, 4.10, 5.60, 7.10, 8.60, 10.00, 10.62, 11.60, 12.24])
def kampuh(P, x0, r, K, m):
    """Jarak ke kampuh mendatar dan tegak serta paku kelingnya."""
    a = sudut(P, x0); dy = np.abs(P[:, 1:2] - K).min(1); u = a / TAU * m; dt = np.abs(u - np.round(u)) * TAU * r / m; nk = np.round(TAU * r / .11); v = (a / TAU * nk) % 1 - .5; pk = np.hypot(v * TAU * r / nk, dy - .045); return dy, dt, pk
def relief_badan(x0, r, K, m): return lambda P: (lambda q: -.006 * np.exp(-(q[0] / .008) ** 2) - .004 * np.exp(-(q[1] / .007) ** 2) + .0045 * np.sqrt(np.clip(1 - (q[2] / .014) ** 2, 0, 1)))(kampuh(P, x0, r, K, m))
def huruf(kata, y, t, jarak):
    fs = [(cap(tulisan(c, 110), (1, 0, 0), (0, 1, 0), (-t * tulisan(c, 110).width / tulisan(c, 110).height / 2, y - i * jarak, 0), (t * tulisan(c, 110).width / tulisan(c, 110).height, t))) for i, c in enumerate(kata)]; return lambda P, info: np.max([f(P, info) for f in fs], 0) * (P[:, 2] > 0)
TL = huruf('ROKET', 8.05, .46, .62)
def cat_badan(x0, r, K, m, pita, tulis=None, jelaga=None):
    def f(P, N, px, info):
        n = len(P); y = P[:, 1]; v, g = fbm(P / .35, 4, 3), fbm(P / .04, 3, 8); w = np.tile(lin(putih), (n, 1)) * (1 + .05 * v + .02 * g)[:, None]
        for a, b, c in pita: w = campur(w, np.tile(lin(c), (n, 1)) * (1 + .06 * v)[:, None], topeng(np.maximum(a - y, y - b), px, 1.4))
        if tulis is not None: w = campur(w, lin(biru), tulis(P, info))
        dy, dt, pk = kampuh(P, x0, r, K, m); w = w * (1 - .30 * np.exp(-(dy / .010) ** 2) - .22 * np.exp(-(dt / .008) ** 2))[:, None]; lt = ss((fbm(P * (1 / .05, 1 / .55, 1 / .05), 3, 21) - .20) / .32) * .16; w = campur(w, lin('#8f8a80'), lt)
        if jelaga: w = campur(w, lin('#3b352f'), np.clip(ss((jelaga - y + .35 * v) / .8) * .55, 0, 1))
        return dict(warna=np.clip(w, 0, 1), kasar=np.clip(.36 + .05 * g + .3 * lt, .05, 1), logam=np.zeros(n))
    return f
hitam, abu, baja, baja2 = polos(arang, .55, .1, .06, .05, kotor=.3), polos('#8b9197', .5, .35, .06, .05, kotor=.4), logam('#b2b8bd', .30, .06, kotor=.25), logam('#6d747b', .42, .08, kotor=.4)
merah = polos('#b8402a', .52, .05, .08, .06, kotor=.55); kuning = polos('#e9b021', .5, 0, .06, .05, kotor=.4)
def cat_corong(P, N, px, info):
    n = len(P); g = np.abs((P[:, 1] / .045) % 1 - .5) * 2; t = np.clip((2.35 - P[:, 1]) / .5, 0, 1); w = campur(np.tile(lin('#8d8f92'), (n, 1)), lin('#7a5038'), t) * (1 + .10 * fbm(P / .05, 3, 4))[:, None]; w = campur(w, lin('#2d3a5a'), .35 * np.exp(-((t - .45) / .16) ** 2)); return dict(warna=np.clip(w * (.86 + .14 * g)[:, None], 0, 1), kasar=np.full(n, .34) + .1 * (1 - g), logam=np.full(n, .9))
def corong(x, z, y0, y1, r0, r1, tl, sisi=26):
    """Mulut mesin roket: leher y0 (atas) melebar ke y1 (bawah), dinding berongga."""
    t = np.linspace(0, 1, 9); rr = r0 + (r1 - r0) * np.sin(t * np.pi / 2) ** .85; yy = y0 + (y1 - y0) * t; L = [(a, b) for a, b in zip(rr, yy)]; D = [(a - .018, b) for a, b in zip(rr, yy)][::-1]; h.tambah(bubut((L + D + [(.0, y0 - .02)])[::-1], sisi, (x, 0, z), tajam=60), cat_corong, tl, kepadatan=.9, bayang=False); h.tambah([bubut([(r1 - .012, y1 - .012), (r1 + .016, y1 - .012), (r1 + .016, y1 + .020), (r1 - .012, y1 + .020)], sisi, (x, 0, z), tajam=30, tutup=True), silin((x, y0 - .02, z), (x, y0 + .16, z), r0 * 1.15, bevel=.01, sisi=16)], baja2, tl, kepadatan=.6, bayang=False)
# ---------------------------------------------------------------- tingkat pertama
CP = cat_badan(0, R1, KY, 4, ((2.36, 2.62, arang), (2.98, 3.14, jingga), (8.74, 9.02, jingga), (9.06, 9.12, biru), (12.0, 12.24, biru)), TL, 3.0); rl = relief_badan(0, R1, KY, 4)
h.tambah(bubut([(0, YB + .10), (.70, YB + .10), (.74, YB), (R1 - .01, YB), (R1, YB + .01), (R1, 9.14), (R1 + .012, 9.15), (R1 + .012, 9.23), (R1, 9.24)], 56, tajam=40), CP, 'roket', tinggi=rl, kepadatan=1.2)
def cat_antara(P, N, px, info): n = len(P); a = sudut(P); g = np.cos(a * 40); w = np.tile(lin('#33383e'), (n, 1)) * (1 + .10 * g + .08 * fbm(P / .1, 3, 4))[:, None]; dl = np.hypot(P[:, 0], P[:, 2]) < R1 - .02; w = campur(w, lin('#8a8f94'), dl * .8); return dict(warna=np.clip(w, 0, 1), kasar=np.full(n, .5), logam=np.full(n, .25))
h.tambah(bubut([(R1, 9.24), (R1, Y12 - .01), (R1 - .01, Y12), (R1 - .045, Y12), (R1 - .05, Y12 - .01), (R1 - .05, 9.20), (.62, 9.10), (.30, 9.03), (0, 9.01)], 56, tajam=40), cat_antara, 'roket', tinggi=lambda P: .008 * np.cos(sudut(P) * 40) * (np.hypot(P[:, 0], P[:, 2]) > R1 - .02), kepadatan=.8, bayang=False)
h.tambah([bubut([(R1 - .002, y - .035), (R1 + .022, y - .030), (R1 + .022, y + .030), (R1 - .002, y + .035)], 56, tajam=30) for y in (9.24, Y12 - .04)], abu, 'roket', kepadatan=.6)
for x, z in ((.37, .37), (-.37, .37), (.37, -.37), (-.37, -.37)): corong(x, z, 2.42, 1.90, .11, .285, 'roket')
h.tambah([sapu(haluskan_jalur([(sg * .10, 2.44, .0), (sg * .14, 2.28, .0), (sg * .22, 2.22, .10), (sg * .32, 2.32, .24)], 4), lingkaran(.026, 8)) for sg in (-1, 1)], baja, 'roket', kepadatan=.4, bayang=False)
# talang kabel di sisi depan-kiri dan belakang, sirip depan-belakang
for a in (np.radians(52), np.radians(-128)): e = np.array([np.sin(a), 0, np.cos(a)]); h.tambah(sapu([e * (R1 + .022) + (0, y, 0) for y in (2.75, 2.90, 9.0, 9.12)], persegi(.15, .085, .02, 1), skala=[.55, 1, 1, .55], atas=e), polos('#dcdbd3', .42, 0, .05, .05, kotor=.3), 'roket', kepadatan=.6)
def sirip_(P2, t, a, r0, tl, x0=0., cat=None):
    """Lempeng sirip (jarak keluar, y) bersudut a mengelilingi badan."""
    e = np.array([np.sin(a), 0, np.cos(a)]); n = np.cross((0, 1., 0), e); h.tambah(ubah(ekstrusi(poli_bulat(P2, .04, 3), t, t * .42, n=2), np.stack([e, (0, 1., 0), np.cross(e, (0, 1., 0))], 1), e * r0 + (x0, 0, 0)), cat or cs_, tl, kepadatan=.8)
def cs_(P, N, px, info): n = len(P); v = fbm(P / .2, 3, 5); w = np.tile(lin(jingga), (n, 1)) * (1 + .06 * v)[:, None]; w = campur(w, lin(putih), topeng(P[:, 1] - 2.72, px, 1.4)); w = campur(w, lin('#3b352f'), np.clip(ss((2.95 - P[:, 1] + .3 * v) / .7) * .45, 0, 1)); return dict(warna=np.clip(w, 0, 1), kasar=np.full(n, .40), logam=np.zeros(n))
SR = [(-.06, 2.50), (.50, 2.42), (.56, 2.52), (.52, 3.05), (-.06, 4.10)]
for a in (0, np.pi): sirip_(SR, .075, a, R1, 'roket')
# ---------------------------------------------------------------- pendorong samping
KP = np.array([2.44, 3.05, 4.4, 5.75, 7.10])
for q, sg in SISI.items():
    x = sg * XP; tl = 'pendorong_' + q; og = [(RP * np.cos(t) ** .62, 7.10 + 1.25 * np.sin(t)) for t in np.linspace(0, np.pi / 2, 14)][1:-1]
    og = [(max(RP * (1 - (u ** 1.9)), .0), 7.10 + 1.25 * u) for u in np.linspace(.08, 1, 13)]; pf = [(0, YP0 + .06), (RP - .05, YP0 + .06), (RP - .03, YP0), (RP - .008, YP0), (RP, YP0 + .01), (RP, 7.10)] + og[:-1] + [(.045, 8.27), (.030, 8.31), (0, 8.325)]
    h.tambah(bubut(pf, 38, (x, 0, 0), tajam=40), cat_badan(x, RP, KP, 2, ((2.44, 2.62, arang), (3.05, 3.17, jingga), (7.10, 7.24, biru), (7.24, 8.4, jingga)), None, 3.1), tl, tinggi=relief_badan(x, RP, KP, 2), kepadatan=1.1)
    corong(x, 0, 2.52, 1.94, .10, .30, tl); sirip_([(-.05, 2.52), (.44, 2.44), (.50, 2.54), (.46, 3.0), (-.05, 3.85)], .06, sg * np.pi / 2, RP, tl, x)
    for y in (3.30, 6.70): h.tambah([sapu([(sg * (R1 - .02), y, z), (sg * (XP - RP + .03), y + .02, z)], lingkaran(.035, 8)) for z in (-.16, .16)] + [ring((x, y + .02, 0), (0, 1, 0), RP + .006, .020, 32, 6)], baja2, tl, kepadatan=.5)
# ---------------------------------------------------------------- tingkat kedua + adaptor + satelit
h.tambah(bubut([(0, Y12 + .02), (R1 - .12, Y12 + .02), (R1 - .02, Y12 + .002), (R1 - .004, Y12 + .004), (R1, Y12 + .02), (R1, YC2), (RF, YF - .02), (RF, YF - .005), (RF - .03, YF - .005), (.62, YF - .01), (.36, 12.98), (.36, 13.02), (0, 13.02)], 56, tajam=36), CP, 'tingkat2', tinggi=lambda P: rl(P) * (P[:, 1] < YC2 - .03), kepadatan=1.)
corong(0, 0, 10.02, 9.42, .10, .40, 'tingkat2', 30); h.tambah([silin((np.cos(a) * .46, Y12 + .03, np.sin(a) * .46), (np.cos(a) * .10, 9.88, np.sin(a) * .10), .022, sisi=8) for a in np.arange(4) * TAU / 4 + .4] + [bola(.17, (np.cos(a) * .44, 9.90, np.sin(a) * .44), 14, 9) for a in np.arange(4) * TAU / 4 + 1.2], baja, 'tingkat2', kepadatan=.5, bayang=False)
def emas(P, N, px, info): n = len(P); a, b, c = voronoi(P / .075, 5, .9); k = fbm(P / .03, 3, 9); w = np.tile(lin('#d9a02c'), (n, 1)) * (.82 + .35 * c + .20 * k)[:, None]; return dict(warna=np.clip(w, 0, 1), kasar=np.clip(.24 + .12 * k, .08, 1), logam=np.full(n, .62))
tk = lambda P: .010 * (lambda q: np.abs(q[2] - .5) * 1.2 + (q[1] - q[0]))(voronoi(P / .075, 5, .9))
h.tambah(balok((.62, .92, .62), .02, 1, c=(0, YS + .04, 0)), emas, 'satelit', tinggi=tk, kepadatan=1.2, bayang=False); h.tambah([silin((0, 13.0, 0), (0, YS - .40, 0), .33, bevel=.01, sisi=28)] + [balok((.66, .035, .66), .008, 1, c=(0, YS + y, 0)) for y in (-.42, .50)] + [balok((.035, .92, .035), .006, 1, c=(sx * .315, YS + .04, sz * .315)) for sx in (-1, 1) for sz in (-1, 1)], baja, 'satelit', kepadatan=.7, bayang=False)
yd = YS + .60; pr = [(0, 0), (.10, .006), (.20, .026), (.30, .062), (.36, .094)]; h.tambah(bubut([(a, b - .018) for a, b in pr] + [(.372, .088), (.36, .098)] + [(a, b) for a, b in pr[::-1][1:]], 34, (0, yd, 0), tajam=50), polos('#eceae2', .38, 0, .03), 'satelit', kepadatan=.8, bayang=False); h.tambah([silin((np.cos(a) * .28, yd + .05, np.sin(a) * .28), (0, yd + .30, 0), .010, sisi=6) for a in np.arange(3) * TAU / 3] + [bubut([(0, .24), (.035, .25), (.045, .30), (.03, .34), (0, .345)], 14, (0, yd, 0), tajam=40), silin((0, YS + .50, 0), (0, yd + .01, 0), .07, sisi=16)], baja2, 'satelit', kepadatan=.5, bayang=False)
def cat_surya(P, N, px, info):
    n = len(P); a, b = (P[:, 2] + PW) / (PW * 2 / 4), (P[:, 1] - YS + .42) / (.84 / 6); d = np.minimum(np.abs(a - np.round(a)) * .15, np.abs(b - np.round(b)) * .14); w = np.tile(lin('#14285a'), (n, 1)) * (1 + .25 * np.sin(np.floor(a) * 2.1 + np.floor(b) * 1.3))[:, None]; w = campur(w, lin('#c3c8cf'), topeng(d - .004, px, 1.4)); m = np.abs(N[:, 0]) > .5; w = campur(np.tile(lin('#c9ccd0'), (n, 1)), w, m * 1.); return dict(warna=w, kasar=np.full(n, .20), logam=np.full(n, .25))
for q, sg in SISI.items():
    for i, x in enumerate(PX): h.tambah(balok((.022, .84, PW * 2 - .03), .005, 1, c=(sg * x, YS, 0)), cat_surya, 'panel%d_%s' % (i + 1, q), kepadatan=1., bayang=False); z = -PW if i % 2 == 0 else PW; h.tambah([silin((sg * (x - (.0225 if i else .03)), YS + y, z), (sg * (x - (.0225 if i else .03)), YS + y + .10, z), .017, sisi=10) for y in (-.32, .22)], baja2, 'panel%d_%s' % (i + 1, q), kepadatan=.4, bayang=False)
# ---------------------------------------------------------------- selubung hidung: dua belah berongga
uu = np.linspace(0, 1, 17); og = [(RF * (1 - u ** 2.05) ** .92 if u < 1 else 0., 14.45 + (YTOP - 14.45) * u) for u in uu]; lu = [(RF, YF), (RF, 13.5)] + og[:-1] + [(.035, YTOP - .012), (.0, YTOP)]
lu = [p for i, p in enumerate(lu) if i < len(lu) - 2 or p[1] > lu[i - 1][1]]; dl = [(max(a - .045, 0.), b - (.05 if b > 14.45 else 0)) for a, b in lu]; dl = [p for p in dl if p[0] > .02]; PF = lu + [(0., dl[-1][1] + .0)] + dl[::-1]
def cat_hidung(P, N, px, info):
    n = len(P); y = P[:, 1]; v = fbm(P / .35, 4, 3); r = np.hypot(P[:, 0], P[:, 2]); w = np.tile(lin(putih), (n, 1)) * (1 + .05 * v)[:, None]; w = campur(w, lin(jingga), topeng(15.55 - y, px, 1.4)); w = campur(w, lin(biru), topeng(np.abs(y - 15.50) - .035, px, 1.4)); w = campur(w, lin(jingga), topeng(np.abs(y - 12.84) - .07, px, 1.4)); K = np.array([13.05, 14.45]); dy = np.abs(P[:, 1:2] - K).min(1); w = w * (1 - .28 * np.exp(-(dy / .010) ** 2) - .35 * np.exp(-(np.abs(P[:, 0]) / .010) ** 2))[:, None]
    rl_ = np.interp(y, [p[1] for p in lu], [p[0] for p in lu]); dd = ss((rl_ - r - .018) / .010); a = np.maximum(np.abs(sudut(P) / TAU * 20 % 1 - .5), np.abs(y / .24 % 1 - .5)); w = campur(w, np.tile(lin('#c7bd9c'), (n, 1)) * (1 - .25 * ss((a - .44) / .03))[:, None], dd); return dict(warna=np.clip(w, 0, 1), kasar=.36 + .3 * dd, logam=np.zeros(n))
for q, sg in SISI.items(): h.tambah(bubut_sebagian(PF, .004 if sg > 0 else -np.pi + .004, np.pi - .004 if sg > 0 else -.004, 22), cat_hidung, 'hidung_' + q, tinggi=lambda P: -.005 * np.exp(-(np.abs(P[:, 1:2] - [13.05, 14.45]).min(1) / .008) ** 2), kepadatan=1.1, bayang=False)
# ---------------------------------------------------------------- landasan: dua pelat beton mengapit parit api
def cat_beton(P, N, px, info):
    n = len(P); v, g = fbm(P / .9, 4, 3), fbm(P / .05, 3, 7); w = np.tile(lin('#a9a7a0'), (n, 1)) * (1 + .13 * v + .09 * g)[:, None]; r = np.hypot(P[:, 0], P[:, 2]); w = campur(w, lin('#4b4640'), np.clip(ss((3.3 - r + .9 * v) / 2.2) * .55, 0, .7)); at = N[:, 1] > .8; dz = np.abs(np.abs(P[:, 2]) - 1.0); s = np.abs(((P[:, 0] + P[:, 2]) / .36) % 1 - .5) * .36 - .09; pt = at * (P[:, 1] > .3) * topeng(np.abs(np.abs(P[:, 2]) - 1.13) - .09, px, 1.4); w = campur(w, campur(np.tile(lin('#2a2927'), (n, 1)), lin('#d8a51f'), topeng(s, px, 1.4)) * (1 + .15 * v)[:, None], pt * .92)
    dg = np.minimum(np.abs((P[:, 0] + 4.4) / 2.2 % 1 - .5) * 2.2, 9); k = at * np.exp(-((np.abs(((P[:, 0]) / 2.2 + .5) % 1 - .5) * 2.2) / .014) ** 2); w = w * (1 - .4 * k)[:, None]; return dict(warna=np.clip(w, 0, 1), kasar=np.clip(.90 + .06 * g, 0, 1), logam=np.zeros(n))
RY = np.array([[1., 0, 0], [0, 0, 1.], [0, -1., 0]]).T                                 # (x, y) poligon -> (x, -z)
def pelat(P2, y0, y1, cat, r=.03, kp=.5): h.tambah(ubah(ekstrusi(np.array([(x, -z) for x, z in P2]), y1 - y0, r, n=1), rotx(-np.pi / 2), (0, (y0 + y1) / 2, 0)), cat, 'akar', kepadatan=kp)
pelat(poli_bulat([(-4.4, 1.0), (4.4, 1.0), (4.4, 3.0), (3.6, 3.8), (-3.6, 3.8), (-4.4, 3.0)], .10), 0, .52, cat_beton); pelat(poli_bulat([(-4.4, -1.0), (-4.4, -4.2), (-3.8, -4.8), (3.8, -4.8), (4.4, -4.2), (4.4, -1.0)], .10), 0, .52, cat_beton)
h.tambah(balok((8.8, .06, 2.04), .01, 1, c=(0, .03, 0)), polos('#57524b', .95, 0, .2, .3), 'akar', kepadatan=.35); h.tambah(ekstrusi(poli_bulat([(-1.5, .04), (1.5, .04), (.10, .50), (-.10, .50)], [0, 0, .1, .1]), 1.99, .0), polos('#4c4640', .85, .2, .2, .2), 'akar', kepadatan=.5)
# meja luncur: pelat baja berlubang, kaki, palang, penjepit
LB = poli_bulat([(-1.95, -.93), (1.95, -.93), (1.95, .93), (-1.95, .93)], .62, 8); LU_ = poli_bulat([(-2.45, -1.42), (2.45, -1.42), (2.45, 1.42), (-2.45, 1.42)], .22, 3); h.tambah(ubah(ekstrusi(LU_, .20, .02, lubang=[LB], n=1), rotx(-np.pi / 2), (0, 2.02, 0)), abu, 'akar', kepadatan=.7)
h.tambah([bata((sx * 2.18, .50, sz * 1.24), (sx * 2.18, 1.94, sz * 1.24), .22) for sx in (-1, 1) for sz in (-1, 1)] + [bata((sx * 2.18, .62, sz * 1.24), (sx * .95, 1.93, sz * 1.24), .10) for sx in (-1, 1) for sz in (-1, 1)], merah, 'akar', kepadatan=.5); h.tambah([balok((.42, .06, .36), .01, 1, c=(sx * 2.18, .55, sz * 1.24)) for sx in (-1, 1) for sz in (-1, 1)], abu, 'akar', kepadatan=.4)
for i, (d, r) in enumerate(JP):
    d = np.array(d); s = np.cross((0, 1., 0), d); rb = R1 if i < 2 else (XP + RP); p = d * r + (0, 2.14, 0); Rj = np.stack([s, (0, 1., 0), d], 1); off = .56 if i < 2 else 0.                    # sirip depan/belakang diapit dua lengan penjepit
    for k in ((-1, 1)): c = p + s * k * (.17 if i < 2 else .15); h.tambah([balok((.05, .20, .24), .008, 1, c=c + s * k * .045 + (0, .02, 0) + d * .02, R=Rj), balok((.05, .20, .24), .008, 1, c=c - s * k * .045 + (0, .02, 0) + d * .02, R=Rj)], merah, 'akar', kepadatan=.4); h.tambah([sapu([c + (0, -.02, 0) + d * .02, c + (0, .20, 0) + d * .02, c + (0, .36, 0) - d * (r - rb - .05)], persegi(.036, .11, .01, 1), atas=d), silin(c - s * .07 + (0, .03, 0) + d * .02, c + s * .07 + (0, .03, 0) + d * .02, .030, sisi=10)], kuning, 'jepit%d' % (i + 1), kepadatan=.5, bayang=False)
# ---------------------------------------------------------------- menara layanan
TK = [np.array([sx * WT, 0, ZT + sz * WT]) for sx, sz in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; NB = 9; yb = np.linspace(.52, YT, NB + 1); J = [bata(k + (0, .5, 0), k + (0, YT, 0), .13) for k in TK]
for i, y in enumerate(yb[1:]):
    for k in range(4): a, b = TK[k], TK[(k + 1) % 4]; J.append(bata(a + (0, y, 0), b + (0, y, 0), .075, atas=(0, 1, 0))); f, g = (a, b) if (i + k) % 2 else (b, a); J.append(bata(f + (0, yb[i], 0), g + (0, y, 0), .055, atas=np.cross(b - a, (0, 1., 0))))
h.tambah(J, merah, 'akar', kepadatan=.45); h.tambah([balok((.34, .08, .34), .01, 1, c=k + (0, .55, 0)) for k in TK], abu, 'akar', kepadatan=.4)
kisi = polos('#7d848a', .6, .4, .1, .05, motif=[(lambda P, info: .5 * np.minimum(np.abs(P[:, 0] / .11 % 1 - .5), np.abs(P[:, 2] / .11 % 1 - .5)) * .11 - .009, '#3a3f45')], kotor=.4)
for y in (yb[3], yb[6], LA[0] - .05, LA[1] - .05, YT): h.tambah(balok((WT * 2 + .34, .05, WT * 2 + .34), .008, 1, c=(0, y + .05, ZT)), kisi, 'akar', kepadatan=.45)
for y in (LA[0] - .05, LA[1] - .05, YT):                                                 # pagar lantai kerja
    w = WT + .15; S4 = [np.array([sx * w, y + .07, ZT + sz * w]) for sx, sz in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; J = []
    for k in range(4):
        a, b = S4[k], S4[(k + 1) % 4]
        if k == 2 and y < YT: J += [bata(a, a + (0, .50, 0), .03), bata(b, b + (0, .50, 0), .03)]; continue
        J += [bata(a + (0, z, 0), b + (0, z, 0), .028) for z in (.27, .50)] + [bata(lerp(a, b, u), lerp(a, b, u) + (0, .50, 0), .028) for u in (0, .5)]
    h.tambah(J, kuning, 'akar', kepadatan=.35)
xl, zl = WT + .10, ZT - .30; h.tambah([bata((xl, .55, zl + d), (xl, YT + .30, zl + d), .035) for d in (0, .40)] + [bata((xl, y, zl), (xl, y, zl + .40), .025) for y in np.arange(.80, YT + .2, .32)], kuning, 'akar', kepadatan=.35)
h.tambah([silin((0, YT + .08, ZT), (0, YT + .50, ZT), .06, bevel=.01), silin((.42, YT + .08, ZT - .42), (.42, YT + 2.1, ZT - .42), .030, .008, sisi=10)], baja2, 'akar', kepadatan=.4); h.tambah(silin((0, YT + .48, ZT), (0, YT + .54, ZT), .13, bevel=.012, sisi=20), hitam, 'akar', kepadatan=.4); h.nyala(bubut([(.10, -.08), (.105, .0), (.09, .09), (.05, .145), (0, .16)], 20, (0, YT + .62, ZT), tajam=70), 'suar', '#e0281c', '#c81a10', .2)
h.tambah([sapu([(-.5 + .14 * i, .6, ZT + WT + .04), (-.5 + .14 * i, LA[i % 2] - .1, ZT + WT + .04)], lingkaran(.042, 8)) for i in range(4)], baja, 'akar', kepadatan=.35)
# lengan ayun: rangka kotak + slang ke badan roket
for i, y in enumerate(LA):
    tl = 'lengan%d' % (i + 1); z0, z1 = ES[2], -(R1 + .13); w = .17; o = np.array([0, y, 0]); pt = lambda sx, sy, u: np.array([lerp(ES[0], -.0, u) + sx * w, y + sy * .14, lerp(z0, z1, u)])
    J = [bata(pt(sx, sy, 0), pt(sx, sy, 1), .045) for sx in (-1, 1) for sy in (-1, 1)]; us = np.linspace(0, 1, 6)
    for k in range(6):
        J += [bata(pt(-1, sy, us[k]), pt(1, sy, us[k]), .032) for sy in (-1, 1)] + [bata(pt(sx, -1, us[k]), pt(sx, 1, us[k]), .032) for sx in (-1, 1)]
        if k < 5: J += [bata(pt(sx, -1 if k % 2 else 1, us[k]), pt(sx, 1 if k % 2 else -1, us[k + 1]), .028) for sx in (-1, 1)] + [bata(pt(-1, -1, us[k]), pt(1, -1, us[k + 1]), .028)]
    h.tambah(J, polos('#e6e4dc', .45, 0, .05, .05, kotor=.4), tl, kepadatan=.45, bayang=False); h.tambah([silin(ES + (0, y - .34, 0), ES + (0, y + .34, 0), .075, bevel=.012, sisi=18)], baja2, tl, kepadatan=.5, bayang=False); h.tambah([balok((.26, .07, .26), .01, 1, c=ES + (0, y + d, -.06)) for d in (-.38, .38)], merah, 'akar', kepadatan=.4)
    h.tambah(bubut([(0, .0), (.17, .0), (.18, .01), (.18, .10), (.16, .13), (0, .13)][::-1], 24, (0, y, z1 + .02), (0, 0, 1), tajam=35), hitam, tl, kepadatan=.5, bayang=False); h.tambah([sapu(haluskan_jalur([pt(d * 4.2, 1, .05), pt(d * 4, .4, .30), pt(d * 3.4, -.9, .62), pt(d * 2.6, .1, .90), (d * .55, y, z1 + .04)], 5), lingkaran(.035, 8)) for d in (-.16, .16)], karet('#1f2225', .6), tl, kepadatan=.4, bayang=False)
# ---------------------------------------------------------------- tangki bola, antena pelacak
CT = np.array([3.05, 1.72, -3.05]); h.tambah(bola(.86, CT, 36, 21), cat_badan(CT[0], 9, np.array([1.72]), 1, ((1.62, 1.82, biru),)), 'akar', kepadatan=.8); h.tambah([sapu([CT + (np.cos(a) * .74, -.44, np.sin(a) * .74), CT + (np.cos(a) * .84, -1.20, np.sin(a) * .84)], lingkaran(.055, 10)) for a in np.arange(6) * TAU / 6] + [silin(CT + (0, .82, 0), CT + (0, 1.0, 0), .10, sisi=16)], baja2, 'akar', kepadatan=.4); h.tambah(sapu(haluskan_jalur([CT + (0, .96, 0), CT + (-.02, 1.16, 0), CT + (-.45, 1.18, 0), CT + (-1.05, 1.10, 0), CT + (-1.20, .7, 0), CT + (-1.20, -1.02, 0), CT + (-1.20, -1.12, .5), CT + (-1.20, -1.12, 1.72), CT + (-1.20, -.9, 1.86), CT + (-1.20, .20, 1.86)], 4), lingkaran(.055, 9)), baja, 'akar', kepadatan=.4)
h.tambah([bata(AN + (np.cos(a) * .55, .52, np.sin(a) * .55), AN + (np.cos(a) * .12, 1.50, np.sin(a) * .12), .06) for a in np.arange(4) * TAU / 4 + .6] + [silin(AN + (0, 1.45, 0), AN + (0, 1.60, 0), .20, bevel=.02, sisi=22)], abu, 'akar', kepadatan=.4); h.tambah([silin(AN + (0, 1.60, 0), AN + (0, 1.74, 0), .16, bevel=.02, sisi=22)] + [balok((.05, .36, .16), .012, 1, c=AN + (s * .17, 1.86, 0)) for s in (-1, 1)], polos('#e6e4dc', .45, 0, .05, .05, kotor=.3), 'antena', kepadatan=.5, bayang=False)
cp_ = AN + (0, 1.95, 0); pr = [(.03, .0), (.18, .02), (.36, .08), (.52, .17), (.62, .25)]; Qp = lambda j: ubah(j, None, cp_ + (0, 0, .10)); h.tambah(Qp(bubut([(0, -.03)] + [(a, b - .03) for a, b in pr] + [(.64, .24), (.62, .255)] + pr[::-1][1:] + [(0, .0)], 38, (0, 0, 0), (0, 0, 1), tajam=50)), polos('#efeee8', .45, 0, .04, .05, kotor=.2), 'piring', kepadatan=.7, bayang=False); h.tambah([silin(cp_ - (.15, 0, 0), cp_ + (.15, 0, 0), .04, sisi=12), balok((.16, .16, .20), .02, 1, c=cp_), silin(cp_ + (0, 0, .09), cp_ + (0, 0, .50), .018, sisi=8), bubut([(0, 0), (.05, .0), (.06, .06), (.04, .10), (0, .10)], 14, cp_ + (0, 0, .48), (0, 0, 1), tajam=40)], baja2, 'piring', kepadatan=.4, bayang=False)
# ---------------------------------------------------------------- api, asap, uap
AL, AI = Bahan('api_luar', '#4a1402', .9, 0., pancar='#ff6210', tembus=.66), Bahan('api_inti', '#6a4a14', .9, 0., pancar='#ffe07c', tembus=.96)
def api(c, r, L, tl):
    for b, f, l in ((AL, 1.15, 1.), (AI, .80, .62)): j = bubut([(0, .02)] + [(r * f * (1 + .30 * np.sin(np.pi * min(u * 2.2, 1.))) * (1 - u ** 1.6), -L * l * u) for u in np.linspace(0, .97, 12)] + [(0, -L * l)], 18, c, tajam=70); q = Jala(j.V, j.F, j.N, b); q.tulang = tl; h.b.bening.append(q)
for x, z in ((.37, .37), (-.37, .37), (.37, -.37), (-.37, -.37)): api((x, 1.88, z), .26, 3.0, 'api_utama')
for q, sg in SISI.items(): api((sg * XP, 1.92, 0), .28, 2.7, 'api_' + q)
api((0, 9.40, 0), .37, 2.0, 'api_dua'); BA = Bahan('asap', '#e9e7e2', 1., 0., pancar='#1c1b1a'); BU = Bahan('uap', '#f4f7fa', 1., 0., tembus=.45)
for i in range(NS + NU):
    g = np.random.default_rng(i + 3); besar = i < NS; M = Medan(); [M.tambah(elips(tuple(g.normal(size=3) * (.34, .20, .34)), tuple(np.array([.40, .34, .40]) * g.uniform(.65, 1.05))), .10) for _ in range(6)]; M.geser(lambda P, i=i: .05 * fbm(P / .22, 3, i)); j = dari_medan(M, .07, 300 if besar else 90, detail=True); s = 1. if besar else .20; n = 'asap%d' % (i + 1) if besar else 'uap%d' % (i - NS + 1); q = Jala(j.V * s + h.r.pos[n], j.F, j.N, BA if besar else BU); q.tulang = n; h.b.bening.append(q)
h.fps = 24; h.rakit(int(os.environ.get('TEK', 1792)), 1088, q=78); print('segitiga', sum(len(j.F) for j in h.jala))
# ---------------------------------------------------------------- gerak
S_ = lambda t, D, k=1, f=0.: np.sin(TAU * k * t / D + f); kr = lambda t, a, b: float(ss((t - a) / (b - a)))
def pose(t, D, lengan=0., jepit=0., naik=0., api_=0., sisi=(0, 0, 0), dua=0., api2=0., hid=0., sat=0., panel_=0., putar_ant=1):
    """lengan/jepit/hid/panel_ = 0..1 bukaan; sisi = (jauh, turun, miring) pendorong; dua = jarak naik tingkat kedua; sat = jarak naik satelit."""
    R, T = {}, {}; ge = 1 + .07 * np.sin(TAU * 7 * t) + .05 * np.sin(TAU * 11 * t + 1); T['roket'] = np.array([.010 * api_ * np.sin(TAU * 6 * t), naik, .010 * api_ * np.sin(TAU * 7 * t + 1)]) if api_ > .01 and naik > .02 else np.array([0, naik, 0.])
    pj = min(1., .56 + max(naik, 0) * .25)
    for n, k in (('api_utama', api_), ('api_kiri', api_), ('api_kanan', api_), ('api_dua', api2)): p = 1. if n == 'api_dua' else pj; R[n] = np.diag([max(k * (.92 + .08 * ge), .001), max(k * p * ge, .001), max(k * (.92 + .08 * ge), .001)])
    for q, sg in SISI.items(): T['pendorong_' + q] = np.array([sg * sisi[0], -sisi[1], 0]); R['pendorong_' + q] = rotz(-sg * sisi[2]); R['hidung_' + q] = rotz(-sg * .62 * hid); T['hidung_' + q] = np.array([sg * 1.25 * ss((hid - .15) / .85), -.25 * hid ** 2, 0.])
    for q, sg in SISI.items(): p = [float(ss((panel_ - a) / .5)) for a in (0, .22, .44)]; R['panel1_' + q] = roty(sg * np.pi / 2 * p[0]); R['panel2_' + q] = roty(-sg * np.pi * p[1]); R['panel3_' + q] = roty(sg * np.pi * p[2])
    T['tingkat2'] = np.array([0, dua, 0]); T['satelit'] = np.array([0, sat, 0]); R['satelit'] = roty(.5 * ss(sat / 1.2)); R['lengan1'], R['lengan2'] = roty(-1.75 * lengan), roty(-1.75 * float(ss(lengan * 1.15 - .05)))
    for i, (d, r) in enumerate(JP): R['jepit%d' % (i + 1)] = putar(np.cross((0, 1., 0), d), .95 * jepit)
    R['antena'] = roty(TAU * putar_ant * t / D); R['piring'] = rotx(-.55 + .12 * S_(t, D)); R['suar'] = np.eye(3) * (.72 + .28 * np.cos(TAU * round(D) * t / D))
    for i in range(NS): R['asap%d' % (i + 1)] = roty(i * 1.3) * .001
    return R, T
def uap(R, T, t, D, kuat=1., lama=2.5):
    """Uap dingin keluar dari katup di sisi roket lalu turun menipis."""
    for i in range(NU):
        n = max(1, round(D / lama)); a = (t / D * n + i / NU) % 1.; s = kuat * (.5 + 1.6 * a) * float(ss(a / .12) * ss((1 - a) / .45)); b = 'uap%d' % (i + 1); sg = 1 if i % 2 else -1; R[b] = roty(i) * max(s, .001); T[b] = np.array([sg * (.80 + .75 * a ** .7), -.55 * a ** 1.5 + .05 * np.sin(i * 2), .42 + .25 * a])
def asap(R, T, t, t0, t1, besar=1., lama=3.4):
    """Awan asap menyembur dari kedua ujung parit api."""
    for i in range(NS):
        b = 'asap%d' % (i + 1); a0 = t0 + lama * i / NS; x = t - a0; a = x / lama; k = np.floor(a); a = a - k; mulai = a0 + k * lama
        if x < 0 or mulai > t1: T[b] = np.zeros(3); continue
        sg = 1 if i % 2 else -1; g = np.random.default_rng(i * 7 + int(k)); s = besar * (.35 + 2.0 * a ** .8) * float(ss(a / .06) * ss((1 - a) / .40)); R[b] = roty(i * 1.3) * max(s, .001); T[b] = np.array([sg * (.9 + 4.9 * a ** .62), .25 + 2.0 * a ** 1.5 + .2 * g.random(), (g.random() - .5) * 2.6 * a])
def diam(t, u): R, T = pose(t, 5.); uap(R, T, t, 5.); return R, T
klip(h, 'Diam', 5., diam)
def meluncur(t, u):
    D = 12.; x = max(t - 3.4, 0.); y = .5 * 1.05 * x * x * float(ss(x / .8) * .5 + .5) if x > 0 else 0.; R, T = pose(t, D, kr(t, .3, 2.2), kr(t, 3.0, 3.5), y, kr(t, 2.2, 3.0), putar_ant=2); uap(R, T, t, D, 1 - kr(t, 2.0, 3.0)); asap(R, T, t, 2.4, 6.6); return R, T
klip(h, 'Meluncur', 12., meluncur, False)
def memisah(t, u):
    D = 16.; s = t if t <= 8.4 else (8.4 - (t - 8.8) * (8.4 / 7.2) if t > 8.8 else 8.4); s = max(s, 0.); naik = 2.6 * kr(s, 1.3, 2.9); b = kr(s, 2.8, 4.0); d = kr(s, 3.9, 5.2); f = kr(s, 5.0, 6.4); st = kr(s, 6.0, 7.2); pn = kr(s, 6.7, 8.3)
    R, T = pose(t, D, kr(s, 0., 1.1), kr(s, .8, 1.3), naik + .06 * np.sin(TAU * t / 4) * kr(s, 2.9, 3.6), kr(s, 1.1, 1.6) * (1 - kr(s, 2.6, 3.0)), (1.55 * b, 1.1 * b, .20 * b), 2.1 * d, kr(s, 4.0, 4.5) * (1 - .0 * f), f, 1.15 * st, pn, 2); uap(R, T, t, D, 0.); return R, T
klip(h, 'Memisah', 16., memisah); h.simpan('roket', 'Roket')
