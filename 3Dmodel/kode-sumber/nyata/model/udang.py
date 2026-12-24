"""Udang: karapas bermoncong gergaji, enam ruas perut yang melengkung, kipas ekor, kaki jalan dan kaki renang, sungut panjang. Klip: Diam, Berenang, Melesat."""
import sys; sys.path.insert(0, '..'); sys.path.insert(0, '.')
from serangga import *
h = Artropoda('Udang'); S_ = .125
or_, pk, kr, mr = lin('#e2885a'), lin('#f4c3a0'), lin('#fbe9d6'), lin('#b5422a')
YZ = [(.665, .285), (.675, .030), (.665, -.235), (.630, -.485), (.575, -.715), (.510, -.915)]; TL = (.455, -1.150); JR = [.222, .222, .212, .192, .165, .132]
h.tulang('dada', None, (0, .62, .55)); par = 'dada'
for i, p in enumerate(YZ): h.tulang('ruas%d' % (i + 1), par, (0, *p)); par = 'ruas%d' % (i + 1)
h.tulang('telson', 'ruas6', (0, *TL)); h.pasang('kipas1_%s', 'ruas6', (.040, .455, -1.155)); h.pasang('kipas2_%s', 'ruas6', (.065, .460, -1.150)); h.pasang('tangkai_mata_%s', 'dada', (.070, .705, 1.130)); h.ne = ['ruas%d' % (i + 1) for i in range(6)]
def w_u(P, N, px, info): x, y, z = P.T; n = len(P); v = fbm(P / .20, 4, 4); w = campur(np.tile(pk, (n, 1)), or_, ss((y - .52 + .10 * v) / .25)); w = campur(w, kr, ss((.52 - y) / .22) * .65); w = campur(w, mr, ss((fbm(P / .028, 2, 9) - .27) / .10) * .62); return w * (1 + .08 * v)[:, None]
def w_r(i):
    z1 = ([p[1] for p in YZ] + [TL[1]])[i + 1]
    def f(P, N, px, info): w = w_u(P, N, px, info); w = campur(w, mr, np.exp(-((P[:, 2] - z1 - .025) / .024) ** 2) * .85); return campur(w, kr, np.exp(-((P[:, 2] - z1 + .010) / .012) ** 2) * .7)
    return f
kt = lambda f: kat_kitin(f, .30, .05, .03)
M = Medan().tambah(lorong([((.625, .200), .150, .225, .235, 2.2), ((.622, .500), .176, .252, .262, 2.2), ((.622, .800), .164, .230, .230), ((.640, 1.020), .122, .160, .160), ((.662, 1.160), .070, .085, .090)], (.03, .04))); M.tambah(lorong([((0, .835, .760), .018, .040, .040), ((0, .850, 1.050), .017, .044, .040), ((0, .885, 1.330), .012, .030, .028), ((0, .930, 1.590), .005, .009, .009)], (.12, .02)), .020)
for z in np.linspace(.86, 1.42, 7): y = np.interp(z, [.76, 1.05, 1.33, 1.59], [.872, .892, .914, .938]); M.tambah(urat([(0, y - .012, z), (0, y + .034, z + .050)], [.012, .003], 3), .008)
M.kurang(elips((.0, .60, .93), (.30, .012, .10), rotx(.5)), .012); dua(lambda sg: M.kurang(urat([(sg * .175, .70, .72), (sg * .185, .60, .62), (sg * .175, .50, .60)], [.010, .012, .010]), .018)); h.ruas(M, .0145, 3000, kt(w_u), 'dada')
PT = YZ + [TL]
for i in range(6):
    a, b = np.array(PT[i]), np.array(PT[i + 1]); d = satuan(b - a); r0, r1 = JR[i], (JR + [.095])[i + 1]; M = Medan().tambah(lorong([(tuple(a - d * .055), r0 * .74, r0 * .90, r0 * .95, 2.3), (tuple(lerp(a, b, .30)), r0 * .80, r0 * 1.0, r0 * 1.14, 2.4), (tuple(lerp(a, b, .80)), lerp(r0, r1, .4) * .82, lerp(r0, r1, .4) * 1.02, lerp(r0, r1, .4) * 1.20, 2.4), (tuple(b + d * .022), r1 * .80, r1 * 1.02, r1 * 1.06, 2.4)], (.012, .012), n=36)); h.ruas(M, .0145, 900, kt(w_r(i)), 'ruas%d' % (i + 1))
# kipas ekor
kk_ = kt(lambda P, N, px, info: campur(campur(w_u(P, N, px, info), mr, ss((-P[:, 2] - 1.36) / .22) * .75), lin('#5a2a5c'), ss((-P[:, 2] - 1.56) / .12) * .5))
M = Medan().tambah(lorong([((0, .465, -1.120), .078, .050, .036), ((0, .440, -1.350), .062, .030, .022), ((0, .420, -1.560), .030, .016, .012), ((0, .412, -1.660), .008, .007, .007)], (.03, .012))); h.ruas(M, .011, 500, kk_, 'telson')
for nm, L in (('kipas1_%s', [((.045, .452, -1.150), .032, .020), ((.105, .440, -1.320), .066, .016), ((.165, .428, -1.500), .072, .012), ((.205, .420, -1.640), .042, .008)]), ('kipas2_%s', [((.070, .458, -1.140), .034, .022), ((.185, .446, -1.270), .074, .017), ((.300, .432, -1.420), .080, .012), ((.375, .424, -1.540), .044, .008)])):
    M = Medan().tambah(sirip(L, (1, 0, 0), (.02, .02), pangkat=2.4)); h.ruas(M, .0105, 480, kk_, nm, dua=True); e = np.array(L[-1][0]); w_ = L[-1][1]; d = satuan(np.array(L[-1][0]) - np.array(L[-2][0])); sd = satuan(np.cross((0, 1, 0), d)); tt = np.linspace(-1, 1, 16); J = jumbai([e + sd * w_ * 1.45 * t - d * (.050 * t * t) for t in tt], [d + sd * .45 * t for t in tt], .085, .0065, '#d06a4a', tebal=.4, n=2, lengkung=.05, seed=3, acak=.12, ujung=.2, bahan=bahan_serat('bulu_kitin', 3, 5, .6, .25))
    for q, sg in SISI.items(): x = J if sg > 0 else cermin(J); h.jala.append(Jala(x.V, x.F, x.N, J.bahan, J.UV, C=J.C).kaku(h.r.idx[nm % q]))
# mata, sisik sungut, sungut
M = Medan().tambah(urat([(.060, .700, 1.110), (.105, .722, 1.190)], [.026, .030])); h.ruas(M, .008, 160, kt(w_u), 'tangkai_mata_%s', dua=True); h.keras(bola((.046, .050, .046), (.128, .732, 1.222), 18, 11), cat_majemuk('#0c0a0c', '#2a1a1a', .010, .08)[0], 'tangkai_mata_%s', dua=True, kepadatan=.8); M = Medan().tambah(sirip([((.060, .590, 1.100), .034, .022), ((.110, .592, 1.260), .052, .012), ((.150, .600, 1.420), .036, .008), ((.165, .604, 1.480), .012, .005)], (1, 0, 0))); h.ruas(M, .0095, 320, kt(w_u), 'dada', dua=True); M = Medan().tambah(urat([(.058, .560, 1.100), (.070, .550, 1.210), (.082, .552, 1.320)], [.034, .030, .022])); h.ruas(M, .0095, 220, kt(w_u), 'dada', dua=True)
ks = kat_kitin('#c25836', .4, .1, .03); s1 = h.sungut('sungut', 'dada', [(.082, .552, 1.300), (.190, .760, 1.640), (.360, .985, 1.690), (.520, 1.060, 1.200), (.610, .980, .400), (.660, .820, -.450)], (.0150, .0060), ks, tulang_=7, ruas_=44); s2 = h.sungut('sungut_kecil', 'dada', [(.038, .655, 1.180), (.070, .770, 1.480), (.110, .850, 1.800)], (.0110, .0045), ks, tulang_=3, ruas_=22)
# kaki jalan
kj = kt(lambda P, N, px, info: campur(w_u(P, N, px, info), mr, .30 + .35 * ss((.10 - P[:, 1]) / .08))); RK = [(.026, .030, .024), (.022, .020, .014), (.013, .010, .004)]
h.kaki(1, 'dada', [(.080, .420, .980), (.190, .340, 1.220), (.215, .200, 1.420), (.200, .110, 1.560)], [(.030, .036, .028), (.026, .026, .024), (.022, .016, .005)], kj, segitiga=(160, 160, 120))
for no, z0, a, b, c in ((2, .860, .200, .270, .330), (3, .710, .110, .140, .160), (4, .560, .010, -.030, -.070), (5, .410, -.080, -.170, -.250)): h.kaki(no, 'dada', [(.095, .410, z0), (.270, .345, z0 + a), (.345, .150, z0 + b), (.375, .008, z0 + c)], RK, kj, segitiga=(160, 140, 100))
# kaki renang di bawah perut
for i in range(5):
    y, z = YZ[i]; r = JR[i]; c = np.array([.085, y - r * .98, z - .125]); h.pasang('renang%d_%%s' % (i + 1), 'ruas%d' % (i + 1), c); L = .24 * r / .222; M = Medan().tambah(lorong([(tuple(c + (0, .02, 0)), .034, .020), (tuple(c + (.018, -L * .50, -.030)), .050, .016), (tuple(c + (.024, -L * .92, -.075)), .026, .009)], (.02, .02), acuan=(1, 0, 0))); h.ruas(M, .0100, 260, kt(w_u), 'renang%d_%%s' % (i + 1), dua=True); J = jumbai([c + (.024 + .024 * t, -L * .92 - .010, -.075) for t in np.linspace(-1, 1, 7)], [(.4 * t, -1, -.4) for t in np.linspace(-1, 1, 7)], .060, .006, '#e8a88a', tebal=.4, n=2, lengkung=.1, seed=i, acak=.15, ujung=.2, bahan=bahan_serat('bulu_kitin', 3, 5, .6, .25))
    for q, sg in SISI.items(): x = J if sg > 0 else cermin(J); h.jala.append(Jala(x.V, x.F, x.N, J.bahan, J.UV, C=J.C).kaku(h.r.idx['renang%d_%s' % (i + 1, q)]))
h.rakit(1280, 1024)
def sgt(t, D, a=.05, k=2, tarik=0.):
    R = {}
    for q, sg in SISI.items():
        f = 0 if sg > 0 else 1.4
        for i, n in enumerate(s1): R[n % q] = euler((a * np.sin(TAU * k * t / D - .7 * i + f) - tarik * (.16 if i < 3 else .05), sg * a * .8 * np.sin(TAU * k * t / D - .7 * i + 1 + f), 0))
        for i, n in enumerate(s2): R[n % q] = euler((a * 1.8 * np.sin(TAU * (k + 1) * t / D - .6 * i + f) - tarik * .25, 0, 0))
        R['tangkai_mata_' + q] = euler((.08 * np.sin(TAU * k * t / D + f), sg * .06 * np.sin(TAU * k * t / D), 0))
    return R
def rng(t, D, k, a, dasar=0.): return {'renang%d_%s' % (i + 1, q): rotx(dasar + a * np.sin(TAU * k * t / D + .9 * i)) for i in range(5) for q in SISI}
def kip(b): return {**{'kipas1_' + q: roty(-sg * .22 * b) for q, sg in SISI.items()}, **{'kipas2_' + q: roty(-sg * .42 * b) for q, sg in SISI.items()}}
def perut(b, g=0., f=0.): return {n: rotx(-b * w + g * np.sin(f - .5 * i)) for i, (n, w) in enumerate(zip(h.ne, (.35, .7, .95, 1.1, 1.1, .95)))}
def diam(t): u = t / 2.; s = np.sin(TAU * u); return h.berdiri(gab(sgt(t, 2., .045, 1), rng(t, 2., 2, .22), perut(0., .018, TAU * u), kip(.10 + .10 * s)), {'dada': np.array([0, .012 * s, 0])}, {'k1': (0, .02 * s, 0, 0, 0), 'n1': (0, -.02 * s, 0, 0, 0)})
def ang(b): return {('k' if sg > 0 else 'n') + str(i): (-sg * .13 * b, .28 * b, (-.20 if i > 1 else -.05) * b, .75 * b, 0) for sg in (1, -1) for i in range(1, 6)}
def berenang(t): u = t / 1.; s = np.sin(TAU * u); return h.berdiri(gab(sgt(t, 1., .06, 1, .25), rng(t, 1., 2, .62, .10), perut(.02, .045, TAU * u), kip(.15), {'dada': rotx(.03 * np.sin(TAU * u))}), {'dada': np.array([0, .36 + .030 * np.sin(TAU * u - .6), 0])}, {k: (a, b + .33, c, d, e) for k, (a, b, c, d, e) in ang(1.).items()})
LT = PchipInterpolator([0, .16, .30, .40, .54, .70, .95, 1.2], [0, -.10, .02, .62, .50, .10, 0, 0]); Zz = PchipInterpolator([0, .28, .42, .60, .80, 1.2], [0, .05, -.95, -1.30, -1.05, 0]); Yy = PchipInterpolator([0, .20, .42, .62, .9, 1.2], [0, .10, .52, .48, .22, 0])
def melesat(t): b = float(LT(t)); g = float(jendela(t, .10, 1.10, .22)); y = float(Yy(t)); z = float(Zz(t)); return h.berdiri(gab(sgt(t, 1.2, .05, 1, -.6 * g + .2), rng(t, 1.2, 2, .30 * (1 - g), .55 * g), perut(b), kip(.1 + .75 * float(jendela(t, .08, .46, .12))), {'dada': rotx(-.16 * float(jendela(t, .30, .85, .2)))}), {'dada': np.array([0, y, z])}, {k: (a, b_ + y * (g > 0), c + z, d, e) for k, (a, b_, c, d, e) in ang(g).items()})
h.tambah_klip('Diam', 2., diam); h.tambah_klip('Berenang', 1., berenang); h.tambah_klip('Melesat', 1.2, melesat); h.simpan('udang', skala=S_)
