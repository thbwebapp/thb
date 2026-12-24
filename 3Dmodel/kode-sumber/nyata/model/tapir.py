"""Tapir asia (tenuk): badan gempal hitam berpelana putih keabuan, belalai pendek lentur berlubang hidung, telinga bertepi putih, empat kuku depan dan tiga kuku belakang, ekor pendek. Klip: Diam, Jalan, Mengendus."""
import sys; sys.path.insert(0, '..'); sys.path.insert(0, '.')
from ungulata import *
h = Ungulata('Tapir'); h.sigma = .024
D = [(.150, .720, .450), (.178, .520, .325), (.160, .265, .385), (.160, .078, .378), (.160, .012, .462)]; B = [(.145, .800, -.455), (.188, .530, -.270), (.160, .300, -.535), (.160, .078, -.470), (.160, .012, -.385)]
TH, L = .40, .425; O = np.array([0, .945, .735]); d_, up_ = np.array([0, -np.sin(TH), np.cos(TH)]), np.array([0, np.cos(TH), np.sin(TH)]); RH = np.stack([[1., 0, 0], up_, d_], 1)
K = lambda x, u, v: O + L * (np.array([x, 0, 0]) + v * up_ + u * d_); k2 = lambda u, v: tuple(K(0, u, v)[1:])
h.rangka_std((.800, -.42), (.830, -.12), (.800, .16), [(.790, .400), (.850, .585)], (.915, .720), k2(.22, -.17), [(.865, -.705), (.835, -.750), (.795, -.780)], (.125, .790, .370), D, B, tuple(K(.170, .055, .185))); M = h.M = Medan(); h.u = .66
kd = [((.125, .770, .400), .070, .140, .125), ((.170, .600, .345), .088, .108, .106), ((.176, .470, .335), .071, .077, .079), ((.165, .330, .366), .055, .059, .059), ((.160, .200, .380), .049, .052, .053), ((.160, .110, .380), .051, .056, .053), ((.160, .050, .386), .055, .064, .050)]
kb = [((.120, .800, -.470), .080, .160, .160), ((.168, .650, -.375), .104, .150, .140), ((.184, .505, -.345), .083, .101, .101), ((.173, .385, -.438), .061, .069, .067), ((.162, .285, -.508), .051, .057, .061), ((.160, .185, -.498), .048, .052, .052), ((.160, .105, -.476), .051, .056, .053), ((.160, .048, -.468), .055, .064, .050)]
kd, kb = [[(c, rx * f, a * f, b_ * f) for (c, rx, a, b_), f in zip(q, w)] for q, w in ((kd, (1, 1.04, 1.10, 1.14, 1.15, 1.12, 1.06)), (kb, (1.06, 1.10, 1.12, 1.14, 1.14, 1.14, 1.12, 1.06)))]; kb[1] = (kb[1][0], kb[1][1], kb[1][2], .190)
h.tubuh(M, [((.775, -.600), .165, .185, .185, 2.1), ((.765, -.450), .240, .272, .245, 2.15), ((.735, -.160), .280, .272, .292, 2.2), ((.728, .110), .268, .262, .280, 2.15), ((.748, .320), .226, .242, .248), ((.775, .455), .176, .208, .205)], [((.770, .300), .120, .140, .140), ((.795, .440), .160, .190, .185), ((.836, .580), .138, .172, .168), ((.888, .715), .112, .130, .140), ((.892, .800), .098, .098, .118)], kd, kb, k_badan=.03, k_leher=.11, k_kaki=.09, bulat=(.145, .11), bulat_kaki=(.05, .022), lebar_sendi=.40,
    otot=[((.130, .800, -.490), (.112, .170, .185), None, .12, 'pinggul')])
S_ = lambda q: [(k2(u, v), rx * L, ra * L, rb * L, *p) for u, v, rx, ra, rb, *p in q]
h.L, h.RK, h.OK, h.k3, h.mt = L, RH, O, K, (.205, .425, .062, .041); MX, MU, MV, MR = h.mt
E = lambda x, u, v, rx, rv, ru, k_=.03, tg='kepala', Rx=None: M.tambah(elips(K(x, u, v), (rx * L, rv * L, ru * L), RH if Rx is None else RH @ Rx), k_ * L, tg)
M.tambah(lorong(S_([(-.02, -.005, .240, .215, .255), (.16, .035, .282, .268, .300), (.34, .035, .250, .245, .275), (.52, .000, .205, .212, .225), (.70, -.040, .168, .178, .165), (.86, -.070, .140, .145, .118), (.96, -.085, .120, .110, .090)]), (.14 * L, .06 * L)), .16 * L, 'kepala')
# belalai: moncong atas memanjang dan menjuntai di depan mulut
BL = [K(0, .88, -.040), K(0, 1.045, -.095)]; h.bl = h.deret('belalai', 'kepala', BL); uj = K(0, 1.165, -.300); tb = h.ruas_bobot(['kepala'] + h.bl, uj, .62)
M.tambah(lorong(S_([(.66, .012, .124, .132, .110), (.84, -.012, .118, .120, .110), (.97, -.050, .110, .104, .102), (1.075, -.122, .100, .091, .092), (1.135, -.205, .092, .082, .084), (1.162, -.275, .088, .077, .080)]), (.05 * L, .040 * L)), .060 * L, tb)
dt = satuan(K(0, 1.170, -.30) - K(0, 1.135, -.205)); RT = np.stack([[1., 0, 0], np.cross(dt, (1., 0, 0)), dt], 1); cu = K(0, 1.170, -.305)
for sg in (-1, 1): M.tambah(elips(cu + RT @ (np.array([sg * .040, .010, -.004]) * L), (.044 * L, .056 * L, .036 * L), RT), .022 * L, 'belalai2')
for sg in (-1, 1): M.kurang(elips(cu + RT @ (np.array([sg * .040, .040, .030]) * L), (.0215 * L, .036 * L, .040 * L), RT @ rotx(-.5) @ rotz(-sg * .25)), .010 * L)
# rahang bawah, pipi, alis, rongga mata, celah mulut
M.tambah(lorong(S_([(.18, -.200, .150, .080, .110), (.42, -.205, .135, .070, .095), (.64, -.196, .110, .055, .078), (.80, -.192, .088, .044, .062), (.885, -.190, .072, .034, .046)]), (.06 * L, .040 * L)), .045 * L, h.ruas_bobot(['kepala', 'rahang'], K(0, .95, -.19), .8))
for sg in (-1, 1):
    E(sg * .130, .22, -.075, .110, .155, .170, .07); E(sg * (MX - MR * 1.05), MU, MV, MR * 1.25, MR * 1.30, MR * 1.75, .035); E(sg * (MX - MR * .70), MU + MR * .1, MV + MR * 1.05, MR * 1.05, MR * .50, MR * 1.45, .025); M.kurang(elips(K(sg * (MX + MR * .12), MU, MV), (MR * 1.02 * L, MR * .92 * L, MR * 1.15 * L), RH), .010 * L)
ML = [(0, .950, -.158), (.045, .935, -.157), (.086, .865, -.152), (.112, .765, -.143), (.130, .650, -.130), (.138, .570, -.112)]
def garis_mulut(P):
    X, U, V = h.uv_kepala(P); ax = np.abs(X); dm = np.full(len(P), 9.); T_ = np.array(ML)
    for i in range(len(T_) - 1): a_, b_ = T_[i], T_[i + 1]; q = np.stack([ax, U, V], 1) - a_; dv = b_ - a_; t = np.clip((q @ dv) / (dv @ dv), 0, 1); dm = np.minimum(dm, np.linalg.norm(q - t[:, None] * dv, axis=1))
    return dm
# jari kaki: empat di depan (yang luar kecil dan tinggi), tiga di belakang
JARI_ = {'d': [(-34, .100, 1., 0.), (4, .112, 1.08, 0.), (40, .094, .95, 0.), (82, .070, .72, .020)], 'b': [(-38, .098, .95, 0.), (0, .114, 1.10, 0.), (38, .098, .95, 0.)]}; KK = []
def rata(j): V = j.V.copy(); V[:, 1] = np.maximum(V[:, 1], 0); N = j.N.copy(); N[j.V[:, 1] <= 1e-5] = (0, -1, 0); return Jala(V, j.F, N, None)                      # alas kuku rata di tanah
for kode, P0, nm in (('d', D, 'jari_depan_%s'), ('b', B, 'jari_belakang_%s')):
    c = np.array([P0[3][0], 0, P0[3][2] + .004])
    for a, pj, s_, y_ in JARI_[kode]:
        t = np.radians(a); v = np.array([np.sin(t), 0, np.cos(t)])
        for q, sg in SISI.items(): S = np.array([sg, 1, 1.]); M.tambah(urat([(c + v * .010 + (0, .082 + y_, 0)) * S, (c + v * pj * .55 + (0, .058 + y_, 0)) * S, (c + v * pj * .90 + (0, .032 + y_, 0)) * S], [.034 * s_, .030 * s_, .019 * s_], 5), .016, nm % q)
        KK.append((ubah(rata(kuku_kaki((0, 0, 0), .0315 * s_, .0290 * s_, .0300 * s_, .050 * s_, 0, .55, 300)), roty(t), c + v * (pj * 1.0 + .013) + (0, y_, 0)), nm))
E_ = lorong([((.870, -.690), .048, .044), ((.835, -.760), .034, .032), ((.785, -.802), .021, .021)], (.02, .020)); M.tambah(E_, .035, h.ruas_bobot(['pinggul'] + h.ne, (0, .770, -.815), .5))
# ---- warna: hitam cokelat, pelana putih keabuan dari belakang bahu sampai pantat, tepi berbulu
hitam, putih = lin('#332e2e'), lin('#cfcac0')
def pelana(P, N=None):
    x, y, z = P.T; f = .030 * fbm(P / (.05, .05, .10), 3, 5) + .012 * derau(P / (.012, .012, .040), 9); a = ss((.215 - .10 * np.clip((.78 - y) / .3, -1, 1) ** 2 + .05 * np.clip((y - .80) / .2, 0, 1) - z + f) / .020 + .5)
    yb = .475 + .185 * ss((-.215 - z) / .16) + .050 * ss((-.50 - z) / .16); b = ss((y - yb + f) / .020 + .5); return a * b
def warna(P, N, px, info):
    x, y, z = P.T; n = len(P); v, g = fbm(P / .16, 3, 3), fbm(P / .03, 3, 8); m = pelana(P); w = np.tile(hitam, (n, 1)) * (1 + .20 * v)[:, None]; w = campur(w, lin('#6a5d57'), np.clip(.34 * ss((N[:, 1] - .1) / .8) + .18 * g, 0, .5) * (1 - m)); p = np.tile(putih, (n, 1)) * (1 + .06 * v)[:, None]; p = campur(p, lin('#a49c90'), np.clip(.55 * ss((-N[:, 1] - .05) / .7) + .22 * g + .25 * ss((.60 - y) / .12), 0, .75)); w = campur(w, p, m)
    X, U, V = h.uv_kepala(P); kp = (z > .74) & (y > .45); ax = np.abs(X); e = np.hypot((U - MU) / .085, (V - MV) / .080); w = campur(w, lin('#5d5350'), np.exp(-e ** 2) * (ax > .10) * kp * .45); w = campur(w, lin('#6a5f5b'), ss((-.165 - V) / .05) * ss((U - .45) / .2) * kp * .5)
    dm = np.hypot(garis_mulut(P), 0)
    w = campur(w, lin('#0c0909'), ss((.0190 - dm) / .012) * kp * .92); Q = (P - cu) @ RT / L; bs = ss((Q[:, 2] + .012) / .016) * (np.abs(Q[:, 0]) < .12) * (np.abs(Q[:, 1]) < .12) * (z > .90); w = campur(w, lin('#57494a'), bs * .8); lb = np.sqrt(((np.abs(Q[:, 0]) - .040) / .0250) ** 2 + ((Q[:, 1] - .040) / .044) ** 2 + ((Q[:, 2] - .022) / .046) ** 2); w = campur(w, lin('#080505'), ss((1.08 - lb) / .25) * (z > .90) * .95)
    return dict(warna=np.clip(w, 0, 1), kasar=np.where(bs > .5, .42, .74 - .06 * m), bulu=1 - .9 * bs)
cat, tg0 = kat_bulu(warna, sk=.0026, kontras=.20, kaki=lambda P: ss((.42 - P[:, 1]) / .10), panjang=10, relief=.0006, bercak=.07)
lipat = lambda P: -.0050 * np.exp(-(garis_mulut(P) / .016) ** 2) * (P[:, 2] > .8) -.0022 * np.exp(-(derau(P * (1, .30, 1) / .075, 6) / .18) ** 2) * ss((P[:, 2] - .44) / .06) * ss((.74 - P[:, 2]) / .08) - .0007 * np.exp(-((((P[:, 1] - .19) / .030) % 1. - .5) / .16) ** 2) * ss((P[:, 1] - .13) / .02) * ss((.25 - P[:, 1]) / .03) - .0012 * np.exp(-((((np.linalg.norm(P - K(0, .80, -.045), axis=1) / .0125) % 1.) - .5) / .20) ** 2) * ss((((P - O) @ d_) / L - .93) / .06) * ss((1.13 - ((P - O) @ d_) / L) / .05)
h.kulit(M, .0082, 19000, cat, lambda P: tg0(P) + lipat(P), halus_bobot=9, fokus=[(K(0, .55, 0), .34, 1.8), (cu, .070, 2.2)], sisa=.003)
for j, t in KK: h.keras(j, cat_tanduk('#5a5048', '#332c27', sk=.012, kasar=.55), t, dua=True, kepadatan=.8)
tl = np.asarray(K(.165, .050, .165)); at = satuan((.40, 1., -.10)); PT = .125
def luar_(P, N, px, info): Q = P * np.where(P[:, :1] < 0, [[-1, 1, 1]], [[1, 1, 1]]); u = ((Q - tl) @ at) / PT; return campur(np.tile(hitam * 1.15, (len(P), 1)), lin('#e9e5dc'), ss((u - .82 + .03 * derau(P / .006, 3)) / .07))
def dalam_(P, N, px, info): Q = P * np.where(P[:, :1] < 0, [[-1, 1, 1]], [[1, 1, 1]]); u = ((Q - tl) @ at) / PT; return campur(campur(np.tile(lin('#6b5450'), (len(P), 1)), lin('#3a3032'), ss((u - .35) / .4)), lin('#e9e5dc'), ss((u - .80 + .03 * derau(P / .006, 3)) / .07))
pasang_telinga(h, tl, at, PT, [(0, .052), (.22, .082), (.55, .090), (.82, .066), (.95, .036), (1, .008)], [(0, 4.0), (.30, 2.7), (1, 1.3)], (.55, .05, 1), .0085, luar_, dalam_, lentik=.05, sk=.0030)
h.mata_kuku(iris='#3b2415', pupil='bulat', kelopak='#393133', arah=(.86, .12, .50), tutup=.40, bawah=.28, tepi_iris=.4, tepi='#141011'); h.rakit(1536, 1024)
# ---- gerak
def bel(a, b=None): b = a if b is None else b; return {'belalai1': euler(a), 'belalai2': euler(b)}
def hd(t, u, R, T): R.update(gab(R, bel((.07 * np.sin(TAU * 2 * u + .3), .12 * np.sin(TAU * u + 2.), 0), (.12 * np.sin(TAU * 2 * u - .4), .16 * np.sin(TAU * u + 1.4), 0))))
h.klip_diam(4., napas=.006, ekor=.16, toleh=.12, kepala=(.05, .06), telinga=.40, extra=hd)
def jl(t, u, R, T): R.update(gab(R, bel((.06 * np.sin(TAU * 2 * u - .4), .05 * np.sin(TAU * u), 0), (.10 * np.sin(TAU * 2 * u - 1.1), .08 * np.sin(TAU * u - .6), 0)), {'telinga_kiri': rotx(-.06 * np.sin(TAU * 2 * u)), 'telinga_kanan': rotx(-.06 * np.sin(TAU * 2 * u))}))
h.klip_jalan(1.5, .56, .065, naik=.009, goyang=.035, angguk=.07, ekor=.12, guling=.025, depan=(.26, .70, .6), belakang=(.26, .50, .5), extra=jl)
mc = K(0, 1.180, -.35); ds = {'dada': (.10, 0, 0), 'T:pinggul': (0, -.015, 0), 'K:dk': (.05, 0, -.06, 0), 'K:dn': (-.05, 0, .06, 0)}; b0, b1, b2 = [h.tunduk(mc, y, .42, (.55, .45), ds, p) for y, p in ((.030, -.02), (.055, .16), (.040, -.16))]
tk = {'telinga_kiri': (-.25, 0, 0), 'telinga_kanan': (-.25, 0, 0)}; an = {'leher1': (-.08, .03, 0), 'leher2': (-.12, 0, 0), 'kepala': (-.34, 0, 0), **tk}
def endus(t, u, R, T):
    e, w = jendela(t, 1.0, 4.1, .5), jendela(t, 4.6, 7.0, .6); s1, s2 = np.sin(TAU * t / .62), np.sin(TAU * t / .62 - .8); R.update(gab(R, gelombang(h.ne, t, 8., .12, 1, 5, .4, 1.4), bel((-.10 * e + .10 * s1 * e - .52 * w + .05 * s1 * w, .16 * np.sin(TAU * t / 1.25) * e, 0), (-.12 * e + .14 * s2 * e - .62 * w + .08 * s2 * w, .20 * np.sin(TAU * t / 1.25 - .7) * e, 0)))); R['rahang'] = rotx(.012 * e * (1 + s1))
h.klip_kunci('Mengendus', 8., [(0, {}), (1.4, b0), (2.2, b1), (3.1, b2), (3.8, b0), (5.0, an), (6.0, {**an, 'leher1': (-.08, -.10, 0), 'leher2': (-.12, -.08, 0)}), (6.8, an), (8., {})], loop=False, extra=endus); h.simpan('tapir')
