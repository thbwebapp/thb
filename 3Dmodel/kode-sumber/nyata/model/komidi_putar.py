"""Komidi putar kuda kayu (rancangan sendiri): lantai papan berputar di atas alas tetap, delapan kuda kayu berukir dengan pelana, kekang, dan surai pahatan,
tiang kuningan berpilin yang naik turun oleh engkol dan batang beralur di bawah atap, tiang tengah bersisi delapan berpanel lukisan dan cermin, tenda bergaris,
papan hias berlekuk, lampu berkedip bergantian, dan panji di puncak. Klip: Diam, Berputar, Mulai dan Berhenti."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mesin import *
from benda import _luas
h = Mesin('Komidi Putar')
RH, NK, SK = 1.86, 8, .62                                             # jari-jari lingkaran kuda, jumlah kuda, skala kuda (dari ukuran kuda dewasa)
YL, YE, AY = .42, 2.80, .15                                           # tinggi lantai, tinggi poros engkol, ayunan naik turun
RT, YV0, YV1 = 2.66, 2.74, 3.13                                       # papan hias: jarak dari pusat, tinggi bawah dan atas
merah, krem, emas_, toska, biru = '#b92b27', '#f2e6c8', '#d8a53a', '#1f7f7a', '#22457a'
SD = [TAU * i / NK for i in range(NK)]; ar = lambda a: np.array([np.sin(a), 0, np.cos(a)])
# ---------------------------------------------------------------- tulang
h.tulang('akar', None, (0, 0, 0)); h.tulang('putar', 'akar', (0, YL, 0))
for i, a in enumerate(SD): h.tulang('kuda%d' % (i + 1), 'putar', ar(a) * RH + (0, 1.2, 0)); h.tulang('engkol%d' % (i + 1), 'putar', ar(a) * (RH - .06) + (0, YE, 0))
h.tulang('lampu_a', 'putar', (0, 3., 0)); h.tulang('lampu_b', 'putar', (0, 3., 0)); PB = h.deret('panji', 'putar', [(.02, 5.30, 0), (.20, 5.30, 0), (.38, 5.30, 0)])
# ---------------------------------------------------------------- bahan
def cat_kilap(warna, kasar=.26, motif=(), kotor=.3): return polos(warna, kasar, 0., .04, .06, motif, kotor)
emas, kng, baja = logam('#dca93f', .26, .05, kotor=.45), logam('#d9b255', .20, .05, kotor=.25), logam('#8e959b', .34, .08, kotor=.4)
def contoh(im, u, v, w, t):
    """Ambil gambar PIL 'L' pada koordinat (u dari tengah, v dari bawah) berukuran w x t meter."""
    A = np.asarray(im, float) / 255.; H, W = A.shape; x, y = (u / w + .5) * W - .5, (1 - v / t) * H - .5; ok = (x > 0) & (x < W - 1.01) & (y > 0) & (y < H - 1.01); return nd.map_coordinates(A, [np.clip(y, 0, H - 1), np.clip(x, 0, W - 1)], order=1) * ok
# ---------------------------------------------------------------- alas tetap dan lantai berputar
def cat_alas(P, N, px, info): n = len(P); r = np.hypot(P[:, 0], P[:, 2]); v = fbm(P / .3, 4, 3); a = np.arctan2(P[:, 0], P[:, 2]); w = np.tile(lin('#b9b2a4'), (n, 1)) * (1 + .12 * v + .06 * fbm(P / .02, 3, 6))[:, None]; g = np.abs((a / TAU * 24) % 1 - .5); w = w * (1 - .4 * np.exp(-((.5 - g) * TAU / 24 * r / .008) ** 2))[:, None]; return dict(warna=np.clip(w, 0, 1), kasar=np.full(n, .88), logam=np.zeros(n))
h.tambah(bubut([(0, 0), (2.86, 0), (2.88, .02), (2.88, .145), (2.85, .175), (2.80, .185), (2.40, .185), (0, .185)], 72, tajam=40), cat_alas, 'akar', kepadatan=.6)
def cat_lantai(P, N, px, info):
    n = len(P); r = np.hypot(P[:, 0], P[:, 2]); a = np.arctan2(P[:, 0], P[:, 2]); m = 72; k = np.floor(a / TAU * m); g = (.5 - np.abs((a / TAU * m) % 1 - .5)) * TAU / m * r; s = np.stack([r / .16, a * r / .006 % 977, k * 7.7], 1); u = derau(s, 4); w = np.tile(lin('#b07843'), (n, 1)) * (1 + .22 * u + .14 * np.sin(k * 5.3) + .08 * fbm(P / .15, 3, 5))[:, None]; w = w * (1 - .55 * np.exp(-(g / .006) ** 2))[:, None]
    for r0, l, c in ((2.41, .035, emas_), (1.18, .03, emas_), (2.33, .012, merah)): w = campur(w, lin(c), topeng(np.abs(r - r0) - l, px, 1.4))
    sisi_ = (np.abs(N[:, 1]) < .5) & (r > 2.4); q = (a / TAU * 32) % 1 - .5; y = (P[:, 1] - .335) / .055; d = np.abs(q) * 2 + np.abs(y) - .85; b = campur(np.tile(lin(toska), (n, 1)), lin(krem), topeng(d * .08, px, 1.3)); b = campur(b, lin(merah), topeng((d + .45) * .08, px, 1.3)); w = np.where(sisi_[:, None], b, w); return dict(warna=np.clip(w, 0, 1), kasar=np.where(sisi_, .3, .5 + .08 * u), logam=np.zeros(n))
h.tambah(bubut([(0, .235), (2.48, .235), (2.52, .25), (2.52, .400), (2.50, YL - .006), (2.48, YL), (1.4, YL), (0, YL)], 72, tajam=40), cat_lantai, 'putar', kepadatan=1.); h.tambah([bubut([(2.515, y - .016), (2.545, y - .010), (2.545, y + .010), (2.515, y + .016)], 64, tajam=60, tutup=True) for y in (.258, .402)], emas, 'putar', kepadatan=.4, bayang=False)
# ---------------------------------------------------------------- tiang tengah bersisi delapan: cermin dan lukisan berbingkai lengkung
AP = .70; sg8 = 2 * AP * np.tan(np.pi / 8); okt = lambda ap: np.array([(np.sin(a) * ap / np.cos(np.pi / 8), np.cos(a) * ap / np.cos(np.pi / 8)) for a in np.arange(8) * TAU / 8 + np.pi / 8])[::-1]
def prisma8(ap, y0, y1, cat, r=.012, kp=.6, tl='putar', **k): h.tambah(ubah(ekstrusi(okt(ap), y1 - y0, r, n=1), rotx(-np.pi / 2), (0, (y0 + y1) / 2, 0)), cat, tl, kepadatan=kp, **k)
prisma8(AP - .035, YL, 2.98, cat_kilap(merah), 0); prisma8(AP + .05, YL, YL + .16, cat_kilap(toska)); prisma8(AP + .075, YL + .16, YL + .20, emas, .01, .4); prisma8(AP + .05, 2.36, 2.60, cat_kilap(toska), .012, .6); prisma8(AP + .080, 2.33, 2.37, emas, .01, .4); prisma8(AP + .100, 2.60, 2.65, emas, .012, .4)
Y0P, TP = YL + .22, 1.68
def lukisan(u, v, k, n):
    """Pemandangan sederhana: langit, matahari, gunung kembar, sawah berteras, sungai. u, v dalam meter dari tengah bawah."""
    x = u / .24; y = v / TP; g = lambda s, f=1: fbm(np.stack([u / s, v / s, 0 * u + k], 1), 3, 4 + k); w = campur(np.tile(lin('#fdeec4'), (n, 1)), lin('#bfe3f2'), np.clip((y - .42) * 4., 0, 1)); w = campur(w, lin('#3f9ed6'), np.clip((y - .62) * 2.4, 0, 1)); w = campur(w, lin('#ffd44d'), ss((.075 - np.hypot(x * .24, (y - .74) * TP)) / .006)); w = campur(w, lin('#fbf7ee'), ss((g(.10) + .3 * np.sin(y * 40) - .42) / .12) * (y > .66) * .8); m1 = .62 - .30 * np.abs(x + .38) ** 1.1 + .02 * g(.05); m2 = .57 - .34 * np.abs(x - .45) ** 1.1 + .02 * g(.04); w = campur(w, lin('#7fa6d8'), ss((m1 - y) / .006)); w = campur(w, lin('#2f8f86'), ss((m2 - y) / .006)); t = .34 + .03 * np.sin(x * 3 + k); w = campur(w, lin('#6cbb3f') * (1 + .3 * np.sin((y * 26 + .5 * np.sin(x * 2.4 + k)) * TAU / 2))[:, None], ss((t - y) / .006)); s = np.abs(x - .30 * np.sin(y * 13 + k)) - .05 - .16 * (.34 - y).clip(0); w = campur(w, lin('#7cc3dc'), ss(-s / .02) * (y < .34)); return w
def cat_panel(k):
    R = roty(TAU * k / 8)
    def f(P, N, px, info):
        Q = P @ R; u, v = Q[:, 0], P[:, 1] - Y0P; n = len(P)
        if k % 2: return dict(warna=lukisan(u, v, k, n) * (1 + .04 * fbm(P / .02, 3, 3))[:, None], kasar=np.full(n, .35), logam=np.zeros(n))
        b = np.minimum(np.abs(np.abs(u) - .185), np.abs(np.abs(v - TP / 2) - .69)); e = ss((.004 - b) / .003); return dict(warna=np.tile(lin('#e9eef0'), (n, 1)) * (1 - .35 * e)[:, None], kasar=.05 + .3 * e, logam=np.full(n, 1.))
    return f
lkg = lambda w, t, r, m=14: np.array([(-w, 0), (w, 0), (w, t - r)] + [(w * np.cos(q), t - r + r * np.sin(q)) for q in np.linspace(0, np.pi, m)[1:-1]] + [(-w, t - r)])
for k in range(8):
    R = roty(TAU * k / 8); L_ = sg8 / 2 - .020; h.tambah(ubah(ubah(ekstrusi(lkg(.232, TP - .10, .20), .012, 0, bawah=False), None, (0, Y0P + .04, AP - .012)), R), cat_panel(k), 'putar', kepadatan=1.2, bayang=False); J = [ubah(ekstrusi(poli_bulat([(-L_, 0), (L_, 0), (L_, TP), (-L_, TP)], .01, 2), .050, .010, lubang=[lkg(.215, TP - .125, .195) + (0, .055)], n=1), None, (0, Y0P, AP + .012))]; h.tambah([ubah(j, R) for j in J], cat_kilap(krem if k % 2 else krem), 'putar', kepadatan=.8); q = lkg(.226, TP - .105, .205) + (0, .045); h.tambah(ubah(sapu([(x, Y0P + y, AP + .040) for x, y in q], lingkaran(.011, 4), tutup=True), R), emas, 'putar', kepadatan=.5, bayang=False)
    c = R @ np.array([0, 2.48, AP + .052]); h.tambah(bubut([(0, .028), (.030, .024), (.050, .010), (.072, .012), (.082, .0), (0, 0)][::-1], 14, c, R[:, 2], tajam=50), emas, 'putar', kepadatan=.6, bayang=False); h.tambah([ubah(sapu(haluskan_jalur([(s * .09, 2.48, AP + .056), (s * .14, 2.52, AP + .056), (s * .19, 2.49, AP + .056), (s * .17, 2.45, AP + .056), (s * .145, 2.475, AP + .056)], 2), lingkaran(.0095, 4)), R) for s in (-1, 1)], emas, 'putar', kepadatan=.4, bayang=False)
# ---------------------------------------------------------------- balok atap, poros engkol, batang beralur
for i, a in enumerate(SD):
    R = roty(a); b = TAU / 16; h.tambah(ubah(balok((.07, .10, RT - .60), .008, 1, c=(0, 3.045, (RT + .62) / 2)), roty(a)), cat_kilap(krem, .4), 'putar', kepadatan=.5, bayang=False)
    h.tambah([ubah(j, R) for j in (silin((0, YE, .60), (0, YE, RH - .055), .020, bevel=.003, sisi=8, n=1), balok((.045, .24, .040), .006, 1, c=(0, 2.915, 1.36)), silin((0, YE, 1.33), (0, YE, 1.39), .036, bevel=.004, sisi=10, n=1))], baja, 'putar', kepadatan=.4, bayang=False)
    q = lambda P: ubah(P, R); w = AY; el = np.array(poli_bulat([(-.045, -.045), (.045, -.045), (.032, w + .030), (-.032, w + .030)], .028, 2)); h.tambah([q(ubah(ekstrusi(el, .022, 0), None, (0, YE, RH - .052))), q(silin((0, YE + w, RH - .05), (0, YE + w, RH + .022), .013, bevel=.002, sisi=8, n=1))], baja, 'engkol%d' % (i + 1), kepadatan=.5, bayang=False)
    h.tambah(q(ubah(ekstrusi(poli_bulat([(-.200, -.030), (.200, -.030), (.200, .030), (-.200, .030)], .028, 2), .020, 0, lubang=[poli_bulat([(-.176, -.0145), (.176, -.0145), (.176, .0145), (-.176, .0145)], .014, 2)]), None, (0, YE, RH))), kng, 'kuda%d' % (i + 1), kepadatan=.5, bayang=False)
# ---------------------------------------------------------------- tiang kuningan berpilin + cincin lantai
def batang_pilin(c, y0, y1, m=36, k=9, r=.0165, e=.0065, kisar=.22):
    """Batang kuningan berpilin dua alur: kisi tertutup dengan UV gulungan sendiri."""
    y = np.linspace(y0, y1, m); q = np.arange(k + 1) * TAU / k; Y, Q = np.meshgrid(y, q, indexing='ij'); tw = TAU * (Y - y0) / kisar; rr = r + e * np.cos(2 * Q); A = Q + tw; V = np.stack([rr * np.sin(A), Y, rr * np.cos(A)], -1).reshape(-1, 3); f = np.arange((m - 1) * (k + 1)).reshape(m - 1, k + 1)[:, :-1].ravel(); F = np.vstack([np.stack([f, f + 1, f + k + 2], 1), np.stack([f, f + k + 2, f + k + 1], 1)]); N = normal_jala(V, F); g = N.reshape(m, k + 1, 3); g[:, 0] = g[:, -1] = satuan_baris(g[:, 0] + g[:, -1]); N = g.reshape(-1, 3); s_ = np.sign((N * (V * (1, 0, 1))).sum()); F = F if s_ > 0 else F[:, ::-1]; return Jala(V + c, F, N * s_, None), np.stack([Q * r, Y - y0], -1).reshape(-1, 2)
yt = [YL - AY - .01, 1.60 + .0, 1.72, YE - .10, YE - .025]; prt = [(0, yt[0]), (.0165, yt[0]), (.0165, YE - .030), (0, YE - .030)]
for i, a in enumerate(SD):
    c = ar(a) * RH; tl = 'kuda%d' % (i + 1); jp, up = batang_pilin(c, 1.60, 2.60); h.b.tambah(jp, kng, tulang=tl, kepadatan=.5, uv=up, bayang=False)
    h.tambah([ubah(sapu([(0, a_, 0), (0, b_, 0)], lingkaran(.0165, 8), tajam=170, ujung=False), None, c) for a_, b_ in ((yt[0], 1.60), (2.60, YE - .030))] + [ubah(bubut([(.015, y - .022), (.031, y - .009), (.031, y + .009), (.015, y + .022)], 9, tajam=170), None, c) for y in (1.60, 2.60)] + [ubah(bubut([(.016, -.030), (.040, -.028), (.034, .0), (.016, .012)], 9, tajam=170), None, c + (0, YE - .030, 0))], kng, tl, kepadatan=.5, bayang=False)
    h.tambah(ubah(bubut([(.019, .0), (.060, .0), (.056, .012), (.026, .018), (.019, .018)], 18, tajam=40), None, c + (0, YL - .001, 0)), kng, 'putar', kepadatan=.5, bayang=False)
# ---------------------------------------------------------------- kuda kayu berukir: bentuk dalam ukuran kuda dewasa, menghadap +z
bdn = lorong([((1.21, -.62), .225, .262, .24), ((1.18, -.48), .258, .305, .26), ((1.14, -.28), .272, .312, .262), ((1.12, -.05), .285, .295, .295, 2.1), ((1.12, .16), .275, .325, .335, 2.1), ((1.13, .33), .225, .370, .350, 1.95), ((1.12, .46), .190, .33, .30)], (.16, .15))
lhr = lorong([((1.20, .38), .125, .27, .25), ((1.38, .58), .098, .205, .19), ((1.56, .75), .080, .165, .135), ((1.70, .87), .072, .125, .112), ((1.81, .94), .066, .085, .10)], (.03, .03))
kep = lorong([((1.850, .905), .062, .058, .085), ((1.805, .965), .088, .072, .135), ((1.735, 1.040), .095, .076, .142), ((1.650, 1.120), .070, .067, .108), ((1.560, 1.200), .054, .056, .072), ((1.490, 1.264), .048, .052, .060), ((1.450, 1.300), .048, .050, .048)], (.03, .034), 48)
def kaki_(T, J): return lorong([(p, *(np.atleast_1d(j) if np.ndim(j) else (j,) * 3)) for p, j in zip(T, J)], (.05, .01), 90)
Jd = [(.075, .125, .130), (.075, .100, .115), (.056, .066, .070), (.046, .050, .050), (.034, .036, .040), (.030, .032, .038), (.040, .043, .046), (.032, .034, .036), (.044, .046, .046)]
Jb = [(.110, .200, .215), (.115, .190, .200), (.090, .130, .140), (.056, .066, .080), (.045, .050, .062), (.034, .036, .046), (.032, .034, .042), (.042, .044, .048), (.032, .034, .036), (.044, .046, .046)]
D1 = [(.140, 1.10, .42), (.158, .98, .47), (.156, .955, .67), (.152, .940, .84), (.150, .855, .885), (.148, .70, .840), (.147, .625, .805), (.146, .565, .760), (.146, .515, .712)]
D2 = [(.140, 1.10, .42), (.158, .95, .43), (.156, .840, .56), (.152, .765, .665), (.150, .690, .660), (.148, .555, .575), (.147, .490, .525), (.146, .445, .465), (.146, .405, .410)]
B1 = [(.115, 1.18, -.52), (.145, 1.02, -.50), (.158, .88, -.50), (.152, .755, -.62), (.145, .665, -.745), (.143, .595, -.865), (.142, .520, -.985), (.142, .475, -1.055), (.142, .420, -1.100), (.142, .365, -1.135)]
B2 = [(.115, 1.18, -.52), (.145, 1.02, -.48), (.158, .87, -.44), (.152, .720, -.53), (.145, .615, -.640), (.143, .520, -.725), (.142, .420, -.810), (.142, .365, -.860), (.142, .310, -.895), (.142, .255, -.925)]
KK = [kaki_(T, J) for T, J in ((D1, Jd), ([cr_x(p, -1) for p in D2], Jd), ([cr_x(p, 1) for p in B2], Jb), ([cr_x(p, -1) for p in B1], Jb))]; kuku_ = []
for T, s in ((D1, 1), (D2, -1), (B2, 1), (B1, -1)): a, b = cr_x(T[-1], s), cr_x(T[-2], s); d = satuan(a - b); kuku_.append(lorong([(a - d * .012, .046, .050, .050, 2.2), (a + d * .035, .055, .062, .058, 2.3), (a + d * .070, .061, .072, .062, 2.4)], n=14))
MB, MT, MK = Medan().tambah(bdn), Medan().tambah(bdn).tambah(lhr, .06), Medan().tambah(kep); MH = Medan().tambah(kuku_)
# surai dan ekor: untaian pahatan
MS = Medan(); m_ = len(lhr.pusat); rg = np.random.default_rng(3); pk = lambda u: (lambda k: lerp(lhr.pusat[k], lhr.pusat[k + 1], u * (m_ - 1) - k) + lhr.ats[k] * lhr.jari[k, 1] * .96)(min(int(u * (m_ - 1)), m_ - 2)); MS.tambah(urat([pk(u) for u in np.linspace(.10, .99, 9)], [.020, .034, .036, .036, .036, .036, .034, .032, .026]), .010)
for i, u in enumerate(np.linspace(.13, .97, 9)):
    for s in (-1, 1): p = pk(u); L = (1. if i % 2 else .80) * (.9 + .15 * rg.random()); q = [p + (0, .008, 0), p + (s * .062, -.030, -.004), p + (s * .108, -.125 * L, -.035), p + (s * .128, -.225 * L, -.020), p + (s * .134, -.320 * L, -.065)]; MS.tambah(urat(q, [.026, .036, .038, .030, .005]), .007)
MS.tambah(urat([(0, 1.895, .93), (0, 1.905, .985), (.012, 1.850, 1.030), (.006, 1.795, 1.052)], [.022, .030, .026, .005]), .008); [MS.tambah(urat([(s * .02, 1.89, .94), (s * .036, 1.885, .99), (s * .046, 1.83, 1.015)], [.018, .022, .005]), .007) for s in (-1, 1)]
for k, (dx, dz, L) in enumerate(((0, 0, 1.), (.038, .02, .92), (-.038, .02, .94), (.020, -.045, .86), (-.022, -.040, .82))): MS.tambah(urat([(dx * .3, 1.36, -.72), (dx * .7, 1.42 + dz * .3, -.86 + dz), (dx * 1.2, 1.24, -1.02 + dz * 1.4), (dx * 1.6, 1.00, -1.00 + dz * 1.5 - .02 * k), (dx * 1.5, .82 + .10 * (1 - L), -1.10 + dz), (dx, .62 + .30 * (1 - L), -1.20 + dz)], [.028, .044, .056, .050, .036, .005]), .010)
MPL = Medan().tambah(elips((0, 1.432, -.080), (.185, .050, .215))); MPL.tambah(elips((0, 1.505, -.270), (.165, .085, .042), rotx(-.35)), .05); MPL.tambah(elips((0, 1.500, .085), (.085, .070, .038), rotx(.25)), .05); [MPL.tambah(elips((s * .235, 1.27, -.070), (.030, .170, .135)), .04) for s in (-1, 1)]                      # pelana
r_alas = lambda P: np.maximum(np.abs(P[:, 2] + .085) - .325, .985 + .028 * np.cos(P[:, 2] * TAU / .108) - P[:, 1])
bid = lambda P, c, n, w: np.abs((P - np.asarray(c, float)) @ satuan(n)) - w
r_dada = lambda P: np.maximum(np.maximum(bid(P, (0, 1.17, .455), (0, .50, .87), .032), .20 - P[:, 2]), .985 - P[:, 1]); r_perut = lambda P: np.maximum(np.abs(P[:, 2] - .010) - .030, P[:, 1] - 1.02)
def ruas2(P, a, b): a, b = np.asarray(a, float), np.asarray(b, float); X = P[:, 1:]; e = b - a; t = np.clip(((X - a) @ e) / (e @ e), 0, 1); return np.linalg.norm(X - a - t[:, None] * e, axis=1)
def r_kekang(P): s, x, y = posisi_lorong(kep, P); return np.minimum(np.minimum(np.abs(s - .645) - .028, np.abs(s - .150) - .022) * .62, np.minimum(np.maximum(ruas2(P, (1.795, .935), (1.545, 1.185)) - .011, .030 - np.abs(P[:, 0])), 9.))
lo, hi = bdn.lo, bdn.hi; kulit_ = lambda Mx, reg, t: bebas(lambda P: np.maximum(Mx.nilai(P, detail=False) - t, reg(P)), *[f(*[np.asarray(q) for q in Mx.kotak()]) for f in ((lambda a, b: a - .03), (lambda a, b: b + .03))])
M = Medan().tambah(bdn).tambah(lhr, .06).tambah(kep, .035); [M.tambah(k, .045) for k in KK]; [M.tambah(k, .004) for k in kuku_]
for s in (1, -1):
    M.tambah(elips((s * .110, 1.20, .38), (.095, .23, .14), rotx(.40)), .05); M.tambah(elips((s * .135, 1.22, -.50), (.125, .16, .23)), .06); M.tambah(elips((s * .058, 1.700, 1.010), (.034, .082, .078), rotx(.7)), .03); M.tambah(elips((s * .070, 1.788, 1.080), (.020, .010, .032), rotx(.5)), .014); M.tambah(elips((s * .033, 1.452, 1.322), (.024, .036, .026), rotx(.7)), .020)
    M.tambah(rantai([(s * .045, 1.855, .925), (s * .060, 1.920, .932), (s * .074, 2.015, .955)], [.027, .030, .004]), .012)                                                     # telinga
M.tambah(elips((0, 1.420, 1.312), (.041, .030, .034)), .020); M.tambah(elips((0, 1.388, 1.284), (.032, .022, .036)), .016)
for s in (1, -1): M.kurang(elips((s * .047, 1.462, 1.340), (.013, .022, .013), rotx(.6) @ rotz(s * -.35)), .008); M.kurang(urat([(0, 1.396, 1.332), (s * .022, 1.397, 1.326), (s * .040, 1.410, 1.304), (s * .050, 1.440, 1.262), (s * .056, 1.470, 1.222)], [.0034, .0034, .0032, .0026, .0012]), .004); M.kurang(elips((s * .072, 1.965, .966), (.012, .040, .010), rotx(-.22)), .006); M.kurang(elips((s * .098, 1.762, 1.080), (.016, .0185, .0225), rotx(.6)), .003)
M.tambah(kulit_(MB, r_alas, .018), .003); M.tambah(kulit_(MT, r_dada, .015), .003); M.tambah(kulit_(MB, r_perut, .013), .003); M.tambah(kulit_(MK, r_kekang, .007), .002); M.tambah(bebas(lambda P: MPL.nilai(P), *MPL.kotak()), .010); M.tambah(bebas(lambda P: MS.nilai(P), *MS.kotak()), .006)
V, F = jala_medan(M, .0125, detail=False); V, F = kurangi(V, F, 2500, fokus=[((0, 1.66, 1.10), .42, 1.7)]); V = tempel(V, M, 2, detail=False, maks=.0125); F = arah_luar(V, F, M); V, F = bersihkan(V, F, 1e-6); V, F = buang_serpihan(V, F, .02); KDJ = Jala(V, F, M.normal(V, .005, detail=False), None); print('kuda', len(F))
VAR = [('#f1e7d2', '#d9a441', merah, biru, 0), ('#a9632f', '#f3e3bd', '#1d6b63', '#c98a1e', 1), ('#aeb4ba', '#2d2f36', '#5b2c6b', '#d9a441', 2), ('#54301d', '#17110e', '#d2701f', '#1f6f86', 3)]
GS = np.array([0, .515, 0]); keluar_ = lambda V, a: ((V - (0, 0, .17)) * SK + GS) @ roty(a + np.pi / 2).T + ar(a) * RH; masuk_ = lambda P, a: ((P - ar(a) * RH) @ roty(a + np.pi / 2) - GS) / SK + (0, 0, .17)
def kuda(j, a): return ubah(j, roty(a + np.pi / 2), roty(a + np.pi / 2) @ (GS - np.array([0, 0, .17 * SK])) + ar(a) * RH, SK)
def cat_kuda(a, var):
    bd, sr, pl, al, jn = var
    def f(P0, N0, px0, info):
        P = masuk_(P0, a); N = N0 @ roty(a + np.pi / 2); px = px0 / SK; n = len(P); v, g = fbm(P / .20, 4, 3 + jn), fbm(P / .012, 3, 8); y = P[:, 1]; w = np.tile(lin(bd), (n, 1)) * (1 + .07 * v + .03 * g)[:, None]
        if jn == 2: q1, q2, _ = voronoi(P / .085, 4, .8); w = campur(w, lin('#e4e7e8'), ss((.42 - q1) / .22) * .75 * (P[:, 1] > .85)); w = campur(w, lin('#4c5158'), ss((.72 - y) / .25) * .7)
        if jn in (1, 3): w = campur(w, lin('#2a1811'), ss((.66 - y + .05 * v) / .15) * .75)
        if jn == 3: s_, x_, _ = posisi_lorong(kep, P); w = campur(w, lin('#f0e8da'), ss((.030 - np.abs(P[:, 0])) / .006) * ss((s_ - .25) / .05) * ss((.85 - s_) / .05) * (N[:, 2] > .25) * (P[:, 1] > 1.42))
        mk = MK.nilai(P); w = campur(w, w * .55 + lin('#6d4a42') * .3, ss((P[:, 2] - 1.245 + .02 * v) / .06) * (y < 1.56) * .7); w = campur(w, lin('#140d0b'), ss((.0215 - np.linalg.norm((P * np.where(P[:, :1] < 0, [[-1, 1, 1]], [[1, 1, 1]]) - (.049, 1.462, 1.345)), axis=1)) / .006) * .9)
        E = P * np.where(P[:, :1] < 0, [[-1, 1, 1]], [[1, 1, 1]]); e = np.linalg.norm((E - (.082, 1.762, 1.080)) / (.030, .023, .029), axis=1); w = campur(w, w * .30, ss((1.18 - e) / .16)); mt = e < 1.02
        ks = np.full(n, .30) + .04 * g; lg = np.zeros(n); w = campur(w, lin('#c9a24c'), (mh := ss((.004 - MH.nilai(P)) / .003))); ks = ks - .02 * mh; lg = lg + .8 * mh
        tb = MB.nilai(P); ra = r_alas(P); m = ss((tb - .007) / .004) * ss((.034 - tb) / .006) * ss((.006 - ra) / .003); pt = campur(np.tile(lin(al), (n, 1)), lin(krem), topeng(np.hypot((P[:, 2] + .085 + .054) % .108 - .054, (y - 1.075)) - .016, px, 1.4)); pt = campur(pt, lin(emas_), topeng(np.abs(ra + .018) - .009, px, 1.4)); w = campur(w, pt * (1 + .05 * v)[:, None], m)
        for rgn, Md, t0, c, c2 in ((r_dada, MT, .006, pl, .016), (r_perut, MB, .005, '#4a2a18', 0), (r_kekang, MK, .0028, '#5a2417', 0)):
            r_, dm = rgn(P), Md.nilai(P); m = (ss((dm - t0) / .002) * ss((t0 + .016 - dm) / .003) if Md is not MK else ss((dm + .002) / .002) * ss((.050 - dm) / .010) * ss((MT.nilai(P) - .008) / .006)) * ss((.003 - r_) / .002) * (P[:, 2] > -.4); c_ = np.tile(lin(c), (n, 1)); c_ = campur(c_, lin(emas_), topeng(np.abs(r_ + .007) - .0035, px, 1.4)) if c2 else c_; w = campur(w, c_, m)
        m = ss((.004 - MPL.nilai(P)) / .003); w = campur(w, np.tile(lin('#6b3519'), (n, 1)) * (1 + .20 * v + .08 * g)[:, None], m); ks = ks + .12 * m
        m = ss((.0045 - MS.nilai(P)) / .003); gr = np.sin(P[:, 2] * 330 + 6 * np.sin(y * 16) + y * 60); w = campur(w, np.tile(lin(sr), (n, 1)) * (1 + .22 * gr + .1 * v)[:, None], m); d = np.clip((.93 - info['ao']) * 1.1, 0, .5); w = w * (1 - .8 * d)[:, None]; return dict(warna=np.clip(w, 0, 1), kasar=np.clip(np.where(mt, .06, ks), .05, 1), logam=lg)
    return f
def rel_kuda(a): return lambda P0: (lambda P: SK * (.0026 * ss((.0045 - MS.nilai(P)) / .003) * np.sin(P[:, 2] * 330 + 6 * np.sin(P[:, 1] * 16) + P[:, 1] * 60)))(masuk_(P0, a))
lo, hi = M.kotak()
for i in range(4):
    a = SD[i]; j = kuda(KDJ, a); q = np.array([[x, y, z] for x in (lo[0], hi[0]) for y in (lo[1], hi[1]) for z in (lo[2], hi[2])]); q = keluar_(q, a); MW = Medan().tambah(bebas(lambda P, a=a: M.nilai(masuk_(P, a), detail=False) * SK, q.min(0) - .05, q.max(0) + .05)); MW.h_normal = .0022; j.medan = MW; tl = 'kuda%d' % (i + 1); h.tambah(j, cat_kuda(a, VAR[i]), tl, tinggi=rel_kuda(a), kepadatan=2.2, bayang=False)
    T = lambda x: kuda(x, a); J = [T(bubut([(0, .016), (.018, .014), (.030, .004), (.044, .006), (.048, 0), (0, 0)][::-1], 10, di_kulit(MT, (s * .20, 1.12, .44))[0] + np.array([s, 0, .5]) * .012, (s, 0, .55), tajam=50)) for s in (-1, 1)] + [T(ring(di_kulit(MK, (s * .055, 1.520, 1.215))[0] + (s * .008, 0, 0), (1, 0, 0), .024, .0055, 9, 4)) for s in (-1, 1)]
    for s in (-1, 1): st = np.array([s * .300, .93, -.045]); J += [T(sapu([(s * .262, 1.16, -.055), (s * .292, 1.06, -.050), st + (0, .055, 0)], persegi(.030, .007), atas=(1, 0, 0))), T(sapu(haluskan_jalur([st + (0, .055, 0), st + (0, .030, .045), st + (0, -.045, .055), st + (0, -.050, -.055), st + (0, .030, -.045)], 2, True), lingkaran(.0085, 4), tutup=True))]
    h.tambah([T(bola((.0145, .0170, .0210), (s * .0905, 1.7620, 1.080), 10, 6, rotx(.6))) for s in (-1, 1)], lambda P, N, px, info: dict(warna=np.tile(lin('#1d0e07'), (len(P), 1)), kasar=np.full(len(P), .05), logam=np.zeros(len(P))), tl, kepadatan=.6, bayang=False)
    h.tambah(J, emas, tl, kepadatan=.6, bayang=False); hr = di_kulit(MK, (.055, 1.520, 1.215))[0]
    for s in (-1, 1): h.tambah(T(sapu(haluskan_jalur([hr * (s, 1, 1) + (s * .010, 0, 0), (s * .118, 1.555, 1.000), (s * .176, 1.570, .740), (s * .168, 1.590, .440), (s * .060, 1.575, .200), (0, 1.575, .115)], 2), lingkaran(.0085, 4))), kulit('#7a2f1c', .45), tl, kepadatan=.4, bayang=False)
# ---------------------------------------------------------------- papan hias berlekuk, bola lampu, tenda
gb = Image.new('L', (1040, 390), 0); dg = ImageDraw.Draw(gb)
def ulir_(cx, cy, r, sg, lw=13): P = [(cx + sg * np.cos(t) * r * (1 - t / 9.5), cy - np.sin(t) * r * (1 - t / 9.5)) for t in np.linspace(-.6, 7.6, 60)]; dg.line(P, fill=255, width=lw, joint='curve'); e = P[-1]; dg.ellipse([e[0] - 15, e[1] - 15, e[0] + 15, e[1] + 15], fill=255)
for s in (-1, 1): ulir_(520 + s * 205, 165, 66, s); ulir_(520 + s * 345, 140, 50, -s, 11); dg.line([(520 + s * 85, 180), (520 + s * 145, 222), (520 + s * 205, 236), (520 + s * 300, 205), (520 + s * 400, 180), (520 + s * 455, 186)], fill=255, width=12, joint='curve'); [dg.ellipse([520 + s * x - 9, y - 9, 520 + s * x + 9, y + 9], fill=255) for x, y in ((275, 95), (110, 110), (430, 115), (465, 200))]
W16 = 2 * RT * np.tan(np.pi / 16); TV = YV1 - YV0; PV = [(-W16 / 2, TV), (-W16 / 2, .120)] + [(x, .120 - .118 * (1 - (abs(x) / (W16 / 2)) ** 2) ** .8 - .018 * np.cos(x / W16 * TAU * 5)) for x in np.linspace(-W16 / 2, W16 / 2, 27)[1:-1]] + [(W16 / 2, .120), (W16 / 2, TV)]; PV = np.array(PV)
def cat_hias(k):
    R = roty(TAU * k / 16); dasar = merah if k % 2 else toska
    def f(P, N, px, info):
        Q = P @ R; u, v = Q[:, 0], P[:, 1] - YV0; n = len(P); w = np.tile(lin(dasar), (n, 1)) * (1 + .06 * fbm(P / .1, 3, 3))[:, None]; d = -d_poli(u, v, PV); r = np.hypot(u, v - .205); m = np.maximum(contoh(gb, u, v, 1.04, .39), topeng(np.abs(d - .028) - .008, px, 1.3)); m = np.maximum(m, topeng(np.abs(r - .074) - .010, px, 1.3)); w = campur(w, lin(krem), topeng(r - .064, px, 1.3)); b = np.abs(np.arctan2(u, v - .205) / TAU * 8 % 1 - .5) * 2; w = campur(w, lin(merah if k % 2 == 0 else toska), topeng(r - .024 - .034 * b, px, 1.3)); w = campur(w, lin(emas_), m); bl = N @ R[:, 2] < -.3; w = np.where(bl[:, None], lin(krem) * .8, w); m = m * ~bl; return dict(warna=np.clip(w, 0, 1), kasar=.32 - .05 * m, logam=.65 * m)
    return f
for k in range(16): h.tambah(ubah(ubah(ekstrusi(PV[::-1] if _luas(PV) < 0 else PV, .034, .008, n=1), None, (0, YV0, RT)), roty(TAU * k / 16)), cat_hias(k), 'putar', kepadatan=1.15)
h.tambah([bubut([(RT - .03, YV1 - .01), (RT + .085, YV1 - .008), (RT + .115, YV1 + .012), (RT + .115, YV1 + .034), (RT + .080, YV1 + .050), (RT - .03, YV1 + .050)], 64, tajam=36, tutup=True)], emas, 'putar', kepadatan=.45)
h.tambah(balik(bubut([(0, 4.30), (.36, 4.30)], 20)) if bubut([(0, 4.30), (.36, 4.30)], 20).N[0, 1] > 0 else bubut([(0, 4.30), (.36, 4.30)], 20), cat_kilap('#8a7a5a', .8), 'putar', kepadatan=.3)
PT = haluskan_jalur([(RT + .10, YV1 + .045), (2.10, 3.385), (1.40, 3.655), (.78, 3.970), (.33, 4.300)], 3); 
def cat_tenda(P, N, px, info):
    n = len(P); a = np.arctan2(P[:, 0], P[:, 2]) / TAU * 16 + .5; k = np.floor(a) % 2; r = np.hypot(P[:, 0], P[:, 2]); v = fbm(P / .3, 4, 5); an = np.stack([a * 60, r / .004, 0 * a], 1); w = campur(np.tile(lin(krem), (n, 1)), lin(merah), k) * (1 + .06 * v + .04 * derau(P / .006, 3))[:, None]; g = (.5 - np.abs(a % 1 - .5)) * TAU / 16 * r; w = campur(w, lin(emas_), topeng(g - .014, px, 1.3) * .95); bw = N[:, 1] < 0; w = np.where(bw[:, None], np.tile(lin('#d9c8a0'), (n, 1)) * (1 + .06 * v)[:, None], w); return dict(warna=np.clip(w, 0, 1), kasar=np.full(n, .78), logam=np.zeros(n))
gt = lambda P: (lambda r, g: .010 * np.exp(-(g / .012) ** 2) + .006 * np.cos((np.arctan2(P[:, 0], P[:, 2]) / TAU * 16 + .5) % 1 * TAU))(0, (.5 - np.abs((np.arctan2(P[:, 0], P[:, 2]) / TAU * 16 + .5) % 1 - .5)) * TAU / 16 * np.hypot(P[:, 0], P[:, 2])); h.tambah(bubut([(a, b) for a, b in PT] + [(a, b - .035) for a, b in PT[::-1]], 48, tajam=50, tutup=True), cat_tenda, 'putar', tinggi=lambda P: gt(P) * (P[:, 1] > np.interp(np.hypot(P[:, 0], P[:, 2]), PT[::-1, 0], PT[::-1, 1]) - .015), kepadatan=.75)
h.tambah(bubut([(.36, 4.265), (.40, 4.28), (.40, 4.315), (.365, 4.33)], 36, tajam=36), emas, 'putar', kepadatan=.5); h.tambah(bubut([(.34, 4.32), (.34, 4.52)], 36), cat_kilap(toska, motif=[(lambda P, info: np.hypot((np.arctan2(P[:, 0], P[:, 2]) / TAU * 12 % 1 - .5) * TAU / 12 * .34, P[:, 1] - 4.42) - .038, emas_, .25, .7)]), 'putar', kepadatan=.8); h.tambah(bubut([(.33, 4.505), (.385, 4.515), (.39, 4.54), (.36, 4.56)], 36, tajam=36), emas, 'putar', kepadatan=.5); PK = haluskan_jalur([(.375, 4.55), (.25, 4.63), (.12, 4.78), (.035, 5.00)], 4); h.tambah(bubut([(a, b) for a, b in PK], 32, tajam=60), cat_tenda, 'putar', kepadatan=.7); h.tambah([bola(.062, (0, 5.03, 0), 18, 11), silin((0, 5.0, 0), (0, 5.42, 0), .013, .010, bevel=.002, sisi=10), bola(.024, (0, 5.43, 0), 12, 8)], emas, 'putar', kepadatan=.5)
xs = np.linspace(.012, .56, 13); h.lentur(sapu([(x, 5.30, 0) for x in xs], persegi(.22, .006), skala=np.stack([1 - .93 * (xs - xs[0]) / np.ptp(xs), np.ones(13)], 1), atas=(0, 0, 1)), polos(merah, .75, 0, .06, .05, motif=[(lambda P, info: np.abs(np.abs(P[:, 1] - 5.30) - .5 * .22 * (1 - .93 * (P[:, 0] - .012) / .548) + .018) - .008, emas_)]), PB, (.56, 5.30, 0), kepadatan=.8)
# bola lampu: kaca redup tetap + kulit terang yang bergantian
NL = 32; LT = [(ar(TAU * (i + .5) / NL) * (RT + .128) + (0, YV1 + .022, 0), ar(TAU * (i + .5) / NL), .027) for i in range(NL)] + [(ar(TAU * (i + .5) / 12) * .405 + (0, 4.415, 0) - ar(TAU * (i + .5) / 12) * .065, ar(TAU * (i + .5) / 12), .020) for i in range(12)]
h.tambah([bubut([(r * .7, -.030), (r * .7, -.004)], 7, c, d) for c, d, r in LT[:NL]], emas, 'putar', kepadatan=.3, bayang=False); h.nyala([bola(r, c, 7, 5) for c, d, r in LT], 'putar', '#e9cf92', '#5a3f14', .15)
for s in (0, 1): h.nyala([bola(r * 1.10, c, 7, 5) for c, d, r in LT[s::2]], 'lampu_' + 'ab'[s], '#fff3cc', '#ffe49a', .3)
h.fps = 24; h.rakit(int(os.environ.get('TEK', 1920)), 1088, q=76)
tg_ = {'kuda%d' % (i + 1): 'kuda%d' % (i + 5) for i in range(4)}; RP = roty(np.pi)
for b, j in list(zip(h.b.L, h.b.jala)):                                                # kuda 5-8 = salinan kuda 1-4 di seberang (tiang dan batang beralurnya sudah ada)
    if b['tulang'] in tg_ and b['kp'] in (2.2, .6, .4): h.jala.append(Jala(j.V @ RP.T, j.F, j.N @ RP.T, j.bahan, j.UV).kaku(h.r.idx[tg_[b['tulang']]]))
print('segitiga', sum(len(j.F) for j in h.jala))
# ---------------------------------------------------------------- gerak
def pose(th, ph, t, D, kuat=0., kedip=1.):
    """th = sudut putar lantai, ph = fase engkol (rad)."""
    R, T = {'putar': roty(th)}, {}
    for i, a in enumerate(SD): q = ph + TAU * 3 * i / 8; T['kuda%d' % (i + 1)] = np.array([0, AY * np.sin(q), 0]); R['engkol%d' % (i + 1)] = putar(ar(a), q - np.pi / 2)
    f = (t * kedip) % 1.; s = float(ss((f - .46) / .06) - ss((f - .96) / .06) if f > .4 else 1 - ss((f + .04) / .06)); R['lampu_a'] = np.diag([.988 + .012 * (1 - s)] * 3); R['lampu_b'] = np.diag([.988 + .012 * s] * 3)
    R = gab(R, gelombang(PB, t, D, .22 + .10 * kuat, 1, max(1, round(D * .75)), 1.1, 1.5)); R['panji1'] = roty(.35 * kuat) @ R['panji1']; return R, T
klip(h, 'Diam', 4., lambda t, u: pose(0., 0., t, 4.)); klip(h, 'Berputar', 8., lambda t, u: pose(TAU * u, TAU * 3 * u, t, 8., 1.))
def mulai(t, u): D = 14.; r = 3.6; x = np.clip(t - .6, 0, 12.4); L = 12.4; v = 1 / (L - r); s = float(.5 * v * x * x / r if x < r else 1 - .5 * v * (L - x) ** 2 / r if x > L - r else v * (x - r / 2)); return pose(TAU * s, TAU * 3 * s, t, D, jendela(t, .8, 12.8, 2.5))
klip(h, 'Mulai dan Berhenti', 14., mulai); h.simpan('komidi_putar', 'Komidi Putar')
