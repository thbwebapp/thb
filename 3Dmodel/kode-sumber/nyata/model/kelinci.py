"""Kelinci: bulu cokelat abu, perut dan ekor putih, telinga panjang, kumis. Klip: Diam, Jalan (melompat), Makan."""
import sys; sys.path.insert(0, '..'); sys.path.insert(0, '.')
from mamalia import *
GAIT['loncat'] = (dict(bk=0., bn=.015, dk=.50, dn=.58), .42)
h = Mamalia('Kelinci'); h.sigma = .008
D = [(.044, .125, .112), (.050, .084, .072), (.037, .032, .098), (.036, .010, .110), (.036, .005, .134)]; B = [(.040, .138, -.085), (.070, .092, -.004), (.054, .030, -.112), (.054, .009, -.014), (.054, .005, .024)]
h.rangka_std((.142, -.080), (.158, -.015), (.146, .050), [(.150, .092), (.172, .128)], (.198, .160), (.190, .188), [(.166, -.176), (.176, -.196)], (.036, .150, .092), D, B, (.0185, .240, .166))
M = Medan(); h.tubuh(M, [((.132, -.118), .070, .068, .072), ((.150, -.080), .086, .084, .094), ((.153, -.015), .084, .078, .090), ((.142, .050), .068, .066, .076), ((.136, .096), .052, .056, .058)], [((.144, .085), .048, .054, .046), ((.170, .128), .041, .044, .042), ((.190, .152), .038, .038, .038)],
    [((.040, .130, .102), .024, .036, .034), ((.047, .098, .086), .021, .026, .026), ((.045, .070, .082), .0155, .0165, .0175), ((.040, .048, .092), .0122, .0125, .0125), ((.037, .030, .101), .0118, .0118, .0110), ((.036, .017, .108), .0122, .0108, .0100)],
    [((.042, .138, -.090), .034, .055, .050), ((.062, .112, -.062), .036, .056, .056), ((.068, .082, -.052), .027, .042, .046), ((.062, .054, -.078), .018, .022, .025), ((.056, .032, -.105), .0135, .0135, .0150), ((.054, .020, -.088), .0135, .0115, .0125), ((.054, .015, -.050), .0138, .0105, .0115), ((.054, .013, -.018), .0140, .0102, .0105)],
    k_badan=.012, k_leher=.026, k_kaki=.020, bulat=(.055, .040), otot=[((.036, .142, .084), (.020, .042, .032), (.2, 0, 0), .02, 'bahu_%s')], bulat_kaki=(.012, .006), lebar_sendi=.34)
h.tapak(M, 'd', .023, .026, tinggi=.016, k=.0035, cakar=(.0060, .0013), warna_cakar='#4a3f36'); h.tapak(M, 'b', .027, .034, tinggi=.017, k=.0035, cakar=(.0070, .0014), warna_cakar='#4a3f36')
kep = lorong([((.204, .146), .034, .033, .036), ((.213, .178), .0425, .036, .0415), ((.206, .213), .0365, .0315, .037), ((.193, .243), .0275, .0245, .0285), ((.187, .259), .0225, .0195, .0225)], (.020, .0135)); M.tambah(kep, .012, 'kepala'); M.tambah(elips((0, .176, .238), (.017, .0125, .022)), .010, 'rahang')
dua(lambda sg: (M.tambah(elips((sg * .0115, .183, .262), (.0125, .0118, .0115)), .007, 'kepala'), M.tambah(elips((sg * .031, .216, .204), (.0125, .0135, .0160)), .009, 'kepala'), M.tambah(elips((sg * .026, .190, .205), (.016, .020, .024)), .012, 'kepala')))
dua(lambda sg: (M.kurang(elips((sg * .0435, .2135, .2075), (.0095, .0092, .0104)), .003), M.kurang(urat([(sg * .0015, .1905, .2745), (sg * .0050, .1935, .2715), (sg * .0085, .1920, .2690)], [.0012, .0014, .0006]), .0015), M.kurang(urat([(0, .1815, .2740), (sg * .0050, .1765, .2690), (sg * .0110, .1745, .2560), (sg * .0150, .1760, .2400)], [.0010, .0010, .0009, .0004]), .0015))); M.kurang(kapsul((0, .1890, .2765), (0, .1810, .2745), .0010), .0015)
ck, tua, pt = lin('#9a7a58'), lin('#5c4430'), lin('#efe9df')
def warna(P, N, px, info):
    x, y, z = P.T; n = len(P); v = fbm(P / .035, 3, 4); ag = derau(P / .0016, 8); w = campur(np.tile(ck, (n, 1)) * (1 + .12 * v)[:, None], tua, np.clip(ss((N[:, 1] - .1) / .9) * .45 + .30 * np.clip(ag, 0, 1), 0, .8)); pr = np.maximum(ss((-N[:, 1] - .30 + .12 * v) / .25), ss((.028 + .004 * v - y) / .006)) * (z < .15); w = campur(w, pt, pr); w = campur(w, lin('#a8815a'), ss((.030 - np.abs(z - .125)) / .015) * ss((y - .165) / .01) * .6 * (z < .16)); kp = z > .155; w = campur(w, pt, ss((.183 + .003 * v - y) / .006) * kp); Q = P * np.where(x[:, None] < 0, [[-1, 1, 1]], [[1, 1, 1]]); d = np.linalg.norm((Q - (.040, .2135, .2065)) * (1, 1.1, 1), axis=1); w = campur(w, lin('#cbb394'), np.clip(1 - np.abs(d - .0138) / .0045, 0, 1) * kp * .65); w = campur(w, tua * .5, np.clip(1 - (d - .0100) / .0016, 0, 1) * .9)
    hd = ss((.0085 - np.hypot(x, (y - .1915) * 1.25)) / .003) * ss((z - .2675) / .002); w = campur(w, lin('#c98d86'), hd * .85); bt = ss((-N[:, 1] - .8) / .12) * (y < .006); return dict(warna=campur(w, lin('#b99a86'), bt * .6), kasar=np.full(n, .92), bulu=1 - hd)
cat, tg = kat_bulu(warna, sk=.0011, kontras=.50, kaki=lambda P: ss((.05 - P[:, 1]) / .015), panjang=7, relief=.0007, bercak=.12); h.kulit(M, .0027, 14000, cat, tg, halus_bobot=8, fokus=[((0, .20, .215), .085, 2.0)], sisa=.004)
pasang_telinga(h, (.0165, .240, .160), (.26, 1, -.42), .125, [(0, .030), (.22, .045), (.55, .046), (.82, .032), (1, .006)], [(0, 4.4), (.25, 3.0), (.7, 1.9), (1, 1.2)], (.55, .1, 1), .0032, lambda P, N, px, info: campur(np.tile(ck * .85, (len(P), 1)), tua * .7, ss((P[:, 1] - .325) / .02)), '#d8a99a', lentik=.05, sk=.0013)
h.mata((.0345, .2135, .2060), .0100, (.93, .08, .32), iris='#4a2d18', pupil='kecil', kelopak='#6b4f38', tutup=.40, bawah=.30, sklera='#1d130d', besar_iris=1.25, tepi_iris=.4)
T_ = [(.0135 + .003 * (i % 2), .186 + .0045 * (i // 2 - 1), .2650 - .004 * (i % 2)) for i in range(6)]; A_ = [(1, .14 * (i // 2 - 1) + .05, .15 - .25 * (i % 2)) for i in range(6)]
dua(lambda sg: h.jala.append(kumis(np.array(T_) * (sg, 1, 1), np.array(A_) * (sg, 1, 1), .060, '#efe9df', .0007, seed=3).kaku(h.r.idx['kepala'])))
h.keras(dari_medan(Medan().tambah(elips((0, .172, -.186), (.022, .024, .022))), .0045, 260), kat_bulu(lambda P, N, px, info: np.tile(pt, (len(P), 1)), sk=.0014)[0], 'ekor1', kepadatan=.8); h.rakit(1536, 1024)
rg = np.random.default_rng(3); T_, A_ = [], []
for i in range(150): a, b = rg.uniform(0, TAU), np.arccos(rg.uniform(-1, 1)); d = np.array([np.sin(b) * np.cos(a), np.cos(b), np.sin(b) * np.sin(a)]); T_.append(np.array([0, .172, -.186]) + d * (.0205, .0225, .0205)); A_.append(d + (0, .1, -.35))
h.jala.append(jumbai(T_, A_, .0095, .0075, '#f1ece3', n=2, lengkung=.2, seed=6, acak=.25, warna2='#ffffff').kaku(h.r.idx['ekor1']))
def hidung(t, u, R, T): R['rahang'] = rotx(.020 * np.sin(TAU * 4 * t)); R['kepala'] = R['kepala'] @ rotx(.006 * np.sin(TAU * 4 * t))
h.klip_diam(3., napas=.003, ekor=.06, toleh=.18, kepala=(.05, .06), telinga=.5, extra=hidung)
def telinga_ayun(t, u, R, T):
    for q in SISI: R['telinga_' + q] = rotx(-.35 - .18 * np.sin(TAU * (u - .1)))
h.klip_jalan(.8, .20, .030, 'loncat', naik=.026, goyang=0, angguk=.12, ekor=.10, lentur=.34, nama='Jalan', depan=(0, .9, .6), belakang=(0, .55, .5), tapak=True, tumit=.95, turun=-.010, hd=.026, Sd=.16, extra=telinga_ayun)
def makan(t, u, R, T): e = jendela(t, .9, 4.2, .3); R['rahang'] = euler((.060 * e * (.5 - .5 * np.cos(TAU * 4 * t)), .05 * e * np.sin(TAU * 4 * t), 0)); R['kepala'] = R.get('kepala', np.eye(3)) @ rotx(.018 * e * np.sin(TAU * 4 * t))
b, b1, b2 = h.tunduk((.178, .270), .010, .30, [.55, .45], dict(dada=(.10, 0, 0)), 0), h.tunduk((.178, .270), .014, .26, [.55, .45], dict(dada=(.10, 0, 0)), .16), h.tunduk((.178, .270), .010, .32, [.55, .45], dict(dada=(.10, 0, 0)), -.14)
h.klip_kunci('Makan', 5., [(0, {}), (1.0, b), (2.0, b1), (3.0, b2), (4.0, {**b, 'telinga_kiri': (0, .4, 0)}), (5., {})], extra=makan); h.simpan('kelinci')
