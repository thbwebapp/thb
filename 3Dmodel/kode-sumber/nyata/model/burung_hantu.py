"""Burung hantu: cokelat bergaris, piringan muka, mata kuning besar, jumbai telinga, kaki berbulu. Klip: Diam, Menoleh, Terbang."""
import sys; sys.path.insert(0, '..'); sys.path.insert(0, '.')
from unggas import *
h = Unggas('Burung hantu'); h.sigma = .010
KK = [(.036, .140, .000), (.050, .104, .040), (.046, .052, .006), (.046, .0140, .030), (.046, .0100, .056)]
h.rangka_std((.170, -.010), (.232, .014), [(.284, .014)], (.312, .014), (.322, .074), (.112, -.058), KK)
M = Medan(); M.tambah(lorong([((.092, -.048), .028, .027, .032), ((.118, -.026), .060, .052, .062), ((.165, .000), .084, .070, .084), ((.222, .012), .086, .071, .080), ((.268, .014), .072, .063, .068)], (.030, .020)), .012, h.tb); M.tambah(lorong([((.252, .013), .070, .062, .066), ((.300, .014), .067, .060, .062)], (.01, .02)), .02, h.tl_)
M.tambah(lorong([((.334, -.022), .058, .050, .056), ((.340, .012), .073, .060, .068), ((.337, .042), .068, .054, .062)], (.036, .026), datar=True), .022, 'kepala'); dua(lambda sg: M.tambah(elips((sg * .031, .340, .052), (.040, .046, .022), roty(sg * .30)), .010, 'kepala')); M.tambah(elips((0, .345, .066), (.009, .034, .012)), .010, 'kepala')
dua(lambda sg: (M.tambah(elips((sg * .031, .3625, .0660), (.025, .0065, .010), rotz(sg * .22)), .007, 'kepala'), M.kurang(elips((sg * .0300, .3440, .0735), (.0148, .0140, .010)), .003)))
h.celana(M, [((.034, .148, .002), .034, .040, .040), ((.045, .118, .024), .030, .034, .036), ((.049, .092, .026), .022, .025, .028), ((.048, .062, .012), .0150, .0165, .0185), ((.046, .032, .020), .0125, .0125, .0140), ((.046, .020, .028), .0135, .0120, .0125)], .02, .34)
ck, tua, kr, gd = lin('#8a6038'), lin('#3a2415'), lin('#dcc39a'), lin('#b98a55')
jl = lorong([((.092, -.050), .030, .028, .032), ((.165, .000), .079, .066, .077), ((.225, .012), .081, .068, .075), ((.285, .014), .070, .062, .066), ((.345, .012), .072, .060, .066), ((.395, .010), .040, .035, .040)], n=70)
def warna(P, N, px, info, b):
    x, y, z = P.T; u, v, e, a = b; n = len(P); v2 = fbm(P / .02, 3, 5); punggung = ss((-N[:, 2] + .15 + .25 * v2) / .3); kp = y > .300; w = campur(np.tile(kr, (n, 1)), ck, punggung * .92); bint = np.exp(-(u / (.13 + .10 * a)) ** 2) * ss((v - .30) / .1) * ss((.96 - v) / .05); br = ss((np.sin(v * 13 + a * 6 + 1.6 * np.abs(u)) - .35) / .4) * ss((.80 - np.abs(u)) / .3); w = campur(w, tua, np.maximum(bint * (.55 + .35 * a), br * (.10 + .16 * a))); w = campur(w, kr, punggung * ss((e - .55) / .2) * ss((v - .7) / .1) * .35)
    X = np.abs(x); d = np.hypot((X - .031) / .92, y - .342); mk = ss((z - .034) / .012) * (y > .285); ds = mk * ss((.0440 - d) / .003); r = .5 + .5 * np.cos(d * 900 + 2 * derau(P / .004, 3)); w = campur(w, campur(np.tile(gd, (n, 1)), kr, .35 + .35 * r), ds); w = campur(w, tua, mk * np.exp(-((d - .0445) / .0032) ** 2) * .95); w = campur(w, tua, mk * ss((.0195 - d) / .005) * .75); w = campur(w, lin('#efe2c6'), mk * ss((.0105 - X) / .005) * ss((np.abs(y - .350) - .004) / .01) * .8); kk = ss((.060 - y) / .02) * (np.abs(x) > .02); w = campur(w, kr, kk * .8); return dict(warna=w, kasar=np.full(n, .86), bulu=1 - .8 * ds)
cat, tg = kat_unggas(jl, warna, .0165, .0120, maju=True, relief=.0011, halus=lambda P: np.maximum(ss((P[:, 2] - .040) / .01) * (P[:, 1] > .29), ss((.055 - P[:, 1]) / .02))); h.kulit(M, .0038, 10500, cat, tg, halus_bobot=6, fokus=[((0, .342, .055), .07, 1.7)], sisa=.01)
br = lambda dsr, gl, f, a=.9: (lambda u, v: campur(np.tile(dsr, (len(u), 1)), gl, ss((np.sin(v * f * TAU) - .1 + .25 * np.abs(u)) / .25) * a))
bh = bahan_bulu([br(gd * .85, tua, 4.5), br(gd * .9, tua, 4.), br(ck, tua, 2.2, .7), br(gd * .9, tua, 5.), lambda u, v: campur(np.tile(tua, (len(u), 1)), ck, ss((np.abs(u) - .45) / .2))])
lg = kat_unggas(lorong([((0, .27, .01), .04, .04), ((.4, .27, .01), .04, .04)], n=20), lambda P, N, px, info, b: campur(np.tile(ck, (len(P), 1)), tua, np.exp(-(b[0] / .25) ** 2) * .7), .014, .012, relief=.0010)
h.sayap((.070, .268, .008), (.075, .092, .064), (.150, .205, .52), (.135, .145), bh, np_=10, ns=10, w_p=.25, w_s=.32, tertial=3, jenis=(0, 1, 2), cat_lengan=lg, tebal=.0115, lipat=dict(n=(1, .10, -.28), turun=1.18, atas=(.02, -.96, -.28), bawah=(.04, .95, .30), tangan=(.0, -.95, -.30), kipas=(.06, .0, .02, -.02)))
h.ekor((.110, -.050), .115, .036, bh, n=6, sebar=.75, jenis=3, jenis_tutup=2, turun=1.05)
bk = polos('#4a4238', .35, 0, .10, .004); h.paruh([((.3370, .0700), .0070, .0060, .0050), ((.3300, .0790), .0066, .0062, .0045)], [((.3200, .0720), .0050, .0024, .0035), ((.3150, .0785), .0034, .0018, .0026)], bk, bulat=(.003, .003), kail=[((.3280, .0800), .0062), ((.3190, .0850), .0046), ((.3095, .0858), .0026), ((.3040, .0835), .0008)], res=.0013, segitiga=(420, 200))
h.mata((.0298, .3440, .0560), .0155, (.16, .0, .98), iris='#e2a21c', pupil='bulat', kelopak='#8a6a45', tutup=.34, bawah=.20, sklera='#e2a21c', besar_iris=1.28, tepi_iris=.25)
for i, (dx, l, a) in enumerate(((0, .052, .35), (.008, .044, .55), (-.008, .044, .15), (.015, .034, .75))):
    for q, sg in SISI.items(): j = lembar_bulu((.044 + dx, .385 - .5 * abs(dx), .016), (a, 1, -.35), (.2, .3, 1), l, l * .30, bh, 4, 4, camber=-.05); h.jala.append((j if sg > 0 else cermin_bulu(j)).kaku(h.r.idx['kepala']))
sk = kat_sisik(lambda P, N, px, info: np.tile(lin('#a08a5a'), (len(P), 1)), .0040, .60, .0004, .35); h.jari_kaki(.0066, .044, sk[0], '#1b1715', pc=.62, belakang=.70, tinggi=sk[1], tebal_cakar=.62, lengkung_cakar=1.1); h.rakit(1280, 1024)
h.klip_diam(3., napas=.002, toleh=.55, angguk=.08)
def kunci_kepala(a, b=0, c=0): return {'leher1': (0, a * .5, 0), 'kepala': (b, a * .5, c)}
h.klip_kunci('Menoleh', 3., [(0, {}), (.45, kunci_kepala(1.9, .02)), (1.05, kunci_kepala(1.9, .06, .10)), (1.75, kunci_kepala(-1.9, .02)), (2.3, kunci_kepala(-1.9, .06, -.10)), (3., {})])
def terbang(t): R, T = h.terbang(t / .35, .95, badan=1.02, leher={'leher1': -.42, 'kepala': -.50}, naik_=.018, ekor=(.80, .85), kaki=(1.0, -1.0, .5)); return h.fk(R, {'badan': np.array([0, .24, 0]) + T})
h.tambah_klip('Terbang', .7, terbang); h.simpan('burung_hantu')
