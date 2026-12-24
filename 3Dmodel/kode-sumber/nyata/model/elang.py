"""Elang bondol: kepala, leher, dan dada putih; badan cokelat kemerahan; paruh kait; cakar kuat. Klip: Diam, Terbang, Melayang."""
import sys; sys.path.insert(0, '..'); sys.path.insert(0, '.')
from unggas import *
h = Unggas('Elang'); h.sigma = .011
KK = [(.046, .222, -.008), (.062, .168, .046), (.053, .088, -.012), (.053, .0155, .020), (.053, .0110, .058)]
h.rangka_std((.250, -.025), (.300, .035), [(.335, .060), (.368, .076)], (.398, .086), (.394, .108), (.205, -.108), KK)
M = Medan(); M.tambah(lorong([((.186, -.118), .027, .025, .027), ((.206, -.085), .052, .046, .050), ((.236, -.035), .075, .062, .076), ((.270, .010), .083, .066, .087), ((.305, .043), .073, .062, .076), ((.330, .060), .056, .052, .060)], (.03, .02)), .015, h.tb); M.tambah(lorong([((.305, .045), .056, .055, .060), ((.345, .066), .045, .043, .048), ((.376, .080), .036, .033, .038), ((.394, .086), .033, .030, .034)], (.015, .01)), .028, h.tl_)
M.tambah(lorong([((.402, .070), .030, .028, .032), ((.408, .091), .0325, .0285, .0325), ((.403, .112), .0255, .0205, .0250), ((.397, .126), .0155, .0130, .0155)], (.014, .005)), .012, 'kepala')
h.celana(M, [((.044, .228, -.012), .036, .046, .044), ((.056, .190, .024), .032, .040, .042), ((.061, .155, .034), .024, .030, .034), ((.057, .122, .014), .0145, .0170, .0200), ((.054, .098, -.006), .0088, .0095, .0110)], .022)
dua(lambda sg: (M.tambah(elips((sg * .0235, .4185, .1045), (.0105, .0052, .0135), rotx(.28)), .006, 'kepala'), M.kurang(elips((sg * .0282, .4085, .1080), (.0080, .0072, .0084)), .002)))
ck, tua, pt = lin('#7c3f1d'), lin('#4a2412'), lin('#efe9de')
jl = lorong([((.186, -.120), .028, .026, .028), ((.236, -.035), .075, .062, .076), ((.300, .042), .072, .062, .076), ((.345, .066), .045, .043, .048), ((.385, .084), .033, .031, .034), ((.408, .100), .030, .028, .030)], n=70)
def warna(P, N, px, info, b):
    x, y, z = P.T; u, v, e, a = b; n = len(P); w = campur(np.tile(ck, (n, 1)), tua, .5 * ss((v - .55) / .4) * ss((.95 - e) / .5)); bt = y - .262 - .85 * np.clip(-(z - .05), -.05, .2) - .02 * np.clip(-N[:, 2], 0, 1); k = ss((bt + .012 * (a - .5) + .006 * (v - .5)) / .010 + .5); w = campur(w, pt, k); w = campur(w, lin('#6b5a4c'), k * np.exp(-(u / .16) ** 2) * ss((v - .45) / .2) * .75 * ss((.385 - y) / .02)); return dict(warna=w, kasar=np.full(n, .80))
cat, tg = kat_unggas(jl, warna, .0175, .0125, maju=True, relief=.0012, halus=lambda P: ss((P[:, 1] - .372) / .02)); h.kulit(M, .0042, 9500, cat, tg, halus_bobot=6, fokus=[((0, .405, .10), .06, 1.9)], sisa=.01)
bh = bahan_bulu([lambda u, v: campur(np.tile(ck * .9, (len(u), 1)), lin('#17100c'), ss((v - .52) / .12)), lambda u, v: campur(np.tile(ck, (len(u), 1)), tua * .7, ss((v - .86) / .06) * .8), lambda u, v: campur(np.tile(ck * 1.1, (len(u), 1)), lin('#b77a4a'), ss((v - .88) / .06) * .6), lambda u, v: campur(np.tile(ck * 1.12, (len(u), 1)), lin('#d9b793'), ss((v - .90) / .05) * .8)])
lg = kat_unggas(lorong([((0, .32, .05), .04, .04), ((.4, .32, .05), .04, .04)], n=20), lambda P, N, px, info, b: np.tile(ck, (len(P), 1)), .016, .014, relief=.0010)
h.sayap((.060, .322, .048), (.112, .132, .092), (.235, .350, .62), (.190, .215), bh, np_=10, ns=11, w_p=.155, w_s=.24, tertial=3, jenis=(0, 1, 2), cat_lengan=lg, tebal=.0125, sapuan_p=.04, lipat=dict(n=(1, .42, .06), turun=.72, atas=(.08, -.66, -.74), bawah=(.10, .58, .80), tangan=(.0, -.60, -.80), kipas=(.12, .02, .07, .02)))
h.ekor((.206, -.096), .235, .056, bh, n=6, sebar=.80, jenis=3, jenis_tutup=2, turun=.62)
kn = polos('#d9a92f', .42, 0, .08, .004); bk = polos('#8f8b7c', .34, 0, .10, .006, motif=((lambda P, i: .142 - P[:, 2] - .3 * (P[:, 1] - .39), '#3f3b36'), (lambda P, i: P[:, 2] - .1315 - .25 * (P[:, 1] - .40), '#d9a92f')))
h.paruh([((.4005, .1200), .0115, .0120, .0060), ((.3985, .1360), .0092, .0102, .0050), ((.3935, .1490), .0065, .0076, .0048)], [((.3925, .1190), .0092, .0026, .0055), ((.3898, .1360), .0068, .0022, .0042), ((.3872, .1470), .0038, .0014, .0026)], bk, bulat=(.005, .003), kail=[((.3915, .1510), .0058), ((.3850, .1580), .0042), ((.3760, .1605), .0024), ((.3705, .1590), .0008)], lubang=((.0085, .4035, .1290), (.0030, .0020, .0032)), res=.0015, segitiga=(620, 320))
h.mata((.0205, .4082, .1068), .0079, (.86, .02, .50), iris='#6b3a14', pupil='kecil', kelopak='#d8d0c2', tutup=.40, bawah=.20, sklera='#3a2412', besar_iris=1.2, miring=.12, tepi='#6b5a3a')
sk = kat_sisik(lambda P, N, px, info: np.tile(lin('#d8a632'), (len(P), 1)), .0050, .55, .0005, .35); h.tarsus(.0070, *sk); h.jari_kaki(.0066, .058, sk[0], '#1b1715', pc=.62, belakang=.62, tinggi=sk[1], tebal_cakar=.72, lengkung_cakar=1.1); h.rakit(1280, 1024)
h.klip_diam(3., napas=.002, toleh=.80, angguk=.10)
def udara(t, D, n, kuat, buka=1.): R, T = h.terbang(n * t / D, kuat, badan=.72, leher={'leher1': -.30, 'leher2': -.26, 'kepala': -.20}, naik_=.030, ekor=(.80, .52), kaki=(1.2, -1.2, .7)); return R, np.array([0, .32, 0]) + T
def terbang(t): R, T = udara(t, .9, 2, .95); return h.fk(R, {'badan': T})
def melayang(t):
    u = t / 3.; R, T = udara(.0, 3., 1, 0.); s = np.sin(TAU * u); R.update(h.sayap_pose(1., (.13 + .02 * s, .05 + .015 * np.sin(TAU * u - .5), .08 + .03 * np.sin(TAU * u - .9)), sapu=-.04, putar_=-.05)); R['badan'] = euler((.72 + .02 * np.sin(TAU * u + 1), 0, .14 * s)); R['kepala'] = euler((-.20, .30 * np.sin(TAU * u + .8), -.10 * s)); R.update(h.ekor_pose(.95 + .05 * s, .52, .05 * s, -.10 * s)); R = gab(R, h.kedipan(t, 3.)); return h.fk(R, {'badan': np.array([0, .34 + .02 * np.sin(TAU * u + .4), 0])})
h.tambah_klip('Terbang', .9, terbang); h.tambah_klip('Melayang', 3., melayang); h.simpan('elang')
