"""Bangau (kuntul) putih: leher panjang melengkung S, paruh lancip kuning, kaki jangkung. Klip: Diam, Jalan, Terbang, Mematuk."""
import sys; sys.path.insert(0, '..'); sys.path.insert(0, '.')
from unggas import *
h = Unggas('Bangau'); h.sigma = .010
KK = [(.042, .500, -.010), (.058, .435, .050), (.046, .262, -.020), (.046, .0120, .008), (.046, .0070, .066)]
LH = [(.612, .108), (.672, .158), (.735, .150), (.795, .118), (.852, .114)]
h.rangka_std((.552, -.035), (.578, .055), LH, (.900, .142), (.8955, .164), (.522, -.150), KK)
M = Medan(); M.tambah(lorong([((.522, -.155), .021, .020, .022), ((.533, -.110), .046, .041, .044), ((.550, -.040), .066, .056, .066), ((.570, .030), .064, .056, .068), ((.592, .078), .046, .044, .050)], (.03, .02)), .014, h.tb)
jlh = lorong([((.590, .076), .042, .040, .044), ((.632, .130), .027, .025, .029), ((.690, .160), .0205, .0195, .0225), ((.740, .147), .0175, .0165, .0185), ((.795, .118), .0160, .0150, .0170), ((.852, .113), .0152, .0142, .0160), ((.888, .130), .0150, .0140, .0158), ((.897, .140), .0150, .0140, .0155)], (.01, .006), n=90); M.tambah(jlh, .060, h.tl_)
M.tambah(lorong([((.898, .132), .0150, .0140, .0155), ((.905, .150), .0180, .0155, .0168), ((.902, .174), .0142, .0112, .0135), ((.897, .192), .0090, .0072, .0085)], (.007, .003)), .008, 'kepala')
h.celana(M, [((.038, .508, -.012), .030, .042, .038), ((.050, .468, .018), .026, .032, .032), ((.056, .428, .036), .018, .022, .024), ((.0545, .378, .026), .0112, .0126, .0136), ((.0505, .328, .006), .0076, .0082, .0088)], .018); dua(lambda sg: M.kurang(elips((sg * .0165, .9060, .1665), (.0052, .0050, .0056)), .0012))
pt = lin('#f5f4f0')
jl = lorong([((.522, -.158), .022, .021, .023), ((.550, -.040), .066, .056, .066), ((.575, .040), .062, .055, .066), ((.612, .110), .034, .032, .036), ((.640, .165), .025, .023, .026)], n=70)
def warna(P, N, px, info, b): x, y, z = P.T; n = len(P); w = np.tile(pt, (n, 1)); k = ss((z - .1745) / .006) * (y > .87); w = campur(w, lin('#c9c98a'), k * .9); return dict(warna=w, kasar=np.full(n, .84))
cat, tg = kat_unggas(jl, warna, .0165, .0125, maju=True, kontras=.30, relief=.0010, halus=lambda P: ss((P[:, 1] - .640) / .03)); h.kulit(M, .0036, 10500, cat, tg, halus_bobot=6, fokus=[((0, .90, .16), .045, 1.8), ((0, .75, .13), .14, 1.2)], sisa=.01)
ds_ = lambda c: (lambda u, v: np.tile(c, (len(u), 1))); bh = bahan_bulu([ds_(pt * .98), ds_(pt), ds_(pt), ds_(pt * .98)]); lg = kat_unggas(lorong([((0, .60, .05), .04, .04), ((.4, .60, .05), .04, .04)], n=20), lambda P, N, px, info, b: np.tile(pt, (len(P), 1)), .014, .012, relief=.0009, kontras=.3)
h.sayap((.047, .608, .050), (.118, .140, .088), (.170, .250, .66), (.150, .165), bh, np_=10, ns=12, w_p=.17, w_s=.26, tertial=4, jenis=(0, 1, 2), cat_lengan=lg, tebal=.0105, lipat=dict(n=(1, .88, .0), turun=.30, atas=(.06, -.52, -.85), bawah=(.08, .34, .94), tangan=(.0, -.30, -.95), kipas=(.12, .02, .10, .05)))
h.ekor((.524, -.142), .100, .026, bh, n=5, sebar=.70, jenis=3, jenis_tutup=2, turun=.26)
bk = polos('#dba62c', .34, 0, .08, .006, motif=((lambda P, i: .305 - P[:, 2], '#3a342a'),)); h.paruh([((.8985, .1860), .0072, .0062, .0040), ((.8950, .2300), .0052, .0044, .0032), ((.8880, .2800), .0032, .0029, .0024), ((.8810, .3180), .0013, .0013, .0012)], [((.8945, .1850), .0062, .0014, .0044), ((.8915, .2300), .0044, .0010, .0030), ((.8850, .2780), .0026, .0008, .0018), ((.8792, .3120), .0011, .0005, .0008)], bk, bulat=(.004, .002), res=.0012, segitiga=(460, 300))
h.mata((.0128, .9058, .1655), .0050, (.92, .02, .38), iris='#e8c62e', pupil='kecil', kelopak='#c9c98a', tutup=.24, bawah=.18, sklera='#e8c62e', besar_iris=1.25, tepi='#8a8a4a')
sk = kat_sisik(lambda P, N, px, info: campur(np.tile(lin('#2b2a27'), (len(P), 1)), lin('#8a8a3a'), ss((P[:, 1] - .33) / .04)), .0048, .55, .0004, .35); h.tarsus(.0056, *sk, atas=.42, segitiga=600); h.jari_kaki(.0044, .074, sk[0], '#1b1917', pc=.18, belakang=.55, tinggi=sk[1]); h.rakit(1280, 1024)
h.klip_diam(3., napas=.0018, toleh=.55, angguk=.08, extra=lambda t, u, R, T: R.update({'leher1': rotx(.03 * np.sin(TAU * u)), 'leher4': rotx(-.03 * np.sin(TAU * u))}))
h.klip_jalan(2., .230, .070, naik=.008, goyang=.04, guling=.03, belakang=(.26, .70, 1.0), cengkeram=.8, maju_kepala=.060)
ds = {'badan': .58, 'dada': .10, 'leher1': .55, 'leher2': .42, 'leher3': .35, 'leher4': .30, 'leher5': .20, 'kepala': -.95, 'T:badan': (0, -.05, -.02)}; pt_ = h.tunduk((.8790, .3185), .010, ds); tr = {n: (tuple(np.asarray(v) * .66) if np.ndim(v) else v * .66) for n, v in pt_.items()}
h.klip_kunci('Mematuk', 1.6, [(0, {}), (.42, {**tr, 'leher2': .10, 'leher3': .55, 'mulut': .02}), (.62, {**tr, 'leher2': .10, 'leher3': .55}), (.74, {**pt_, 'mulut': .16}), (.92, {**pt_, 'mulut': .02}), (1.15, {**tr, 'mulut': .04}), (1.6, {})])
def terbang(t):
    R, T = h.terbang(t / .8, .95, badan=.20, leher={'leher1': -.55, 'leher2': -.55, 'leher3': .75, 'leher4': 1.05, 'leher5': .20, 'kepala': -1.05}, naik_=.030, ekor=(.55, .06), kaki=(1.30, -.78, .42)); return h.fk(R, {'badan': np.array([0, .10, 0]) + T})
h.tambah_klip('Terbang', .8, terbang); h.simpan('bangau')
