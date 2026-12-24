"""Merpati: abu-abu, leher hijau-ungu berkilau, dua garis hitam di sayap, kaki merah. Klip: Diam, Jalan, Mematuk, Terbang."""
import sys; sys.path.insert(0, '..'); sys.path.insert(0, '.')
from unggas import *
h = Unggas('Merpati'); h.sigma = .006
KK = [(.027, .130, -.004), (.036, .098, .030), (.031, .052, -.010), (.031, .0085, .012), (.031, .0060, .034)]
h.rangka_std((.148, -.010), (.166, .026), [(.186, .054), (.216, .064)], (.2425, .0680), (.2405, .0790), (.140, -.072), KK)
M = Medan(); bd = lorong([((.128, -.080), .017, .015, .016), ((.138, -.055), .034, .028, .030), ((.150, -.020), .046, .037, .044), ((.160, .015), .050, .039, .053), ((.172, .042), .043, .036, .045), ((.183, .056), .033, .030, .034)], (.018, .014)); M.tambah(bd, .01, h.tb); lh = lorong([((.170, .040), .034, .034, .036), ((.198, .056), .0250, .0240, .0265), ((.222, .0640), .0168, .0158, .0178), ((.240, .0675), .0145, .0138, .0150)], (.01, .006)); M.tambah(lh, .018, h.tl_)
kp = lorong([((.2440, .0610), .0132, .0122, .0140), ((.2470, .0725), .0140, .0126, .0138), ((.2448, .0840), .0105, .0092, .0106), ((.2415, .0915), .0058, .0054, .0062)], (.007, .003)); M.tambah(kp, .006, 'kepala')
for q, sg in SISI.items():
    B = [((sg * .026, .132, -.006), .020, .026, .024), ((sg * .033, .110, .014), .0170, .0210, .0200), ((sg * .036, .094, .022), .0115, .0140, .0150), ((sg * .034, .076, .010), .0065, .0070, .0080), ((sg * .032, .060, -.004), .0040, .0042, .0046)]; M.tambah(lorong(B, (.01, .004)), .012, h.tag_kaki('b', q, .3)); M.kurang(elips((sg * .0138, .2480, .0795), (.0036, .0038, .0040)), .001)
ab, tua, uj = lin('#8791a0'), lin('#4d5563'), lin('#c9ced6'); hijau, ungu = lin('#2f7d5c'), lin('#6d4180')
jl = lorong([((.128, -.085), .018, .016, .016), ((.150, -.020), .046, .037, .044), ((.170, .040), .042, .036, .045), ((.198, .056), .0265, .0255, .028), ((.224, .0645), .0185, .018, .019), ((.246, .068), .016, .016, .016)], n=70)
def warna(P, N, px, info, b):
    x, y, z = P.T; n = len(P); w = np.tile(ab, (n, 1)); w = campur(w, uj, ss((-z - .035) / .02) * ss((y - .150) / .01) * .8); k = ss((y - .175) / .010) * ss((.2415 - y) / .006); c = .5 + .5 * np.sin((y - .19) * 90 + 3.2 * np.abs(N[:, 0]) + 2.4 * N[:, 2]); w = campur(w, campur(np.tile(hijau, (n, 1)), ungu, c), k * .92); w = campur(w, tua, ss((y - .2360) / .006) * .65); return dict(warna=w, kasar=np.where(k > .5, .34, .80))
cat, tg = kat_unggas(jl, warna, .0105, .0072, maju=True, relief=.0006, halus=lambda P: ss((P[:, 1] - .212) / .016)); h.kulit(M, .0024, 9000, cat, tg, halus_bobot=6, fokus=[((0, .246, .076), .035, 1.8)], sisa=.01)
gelap = lambda u, v: campur(np.tile(tua, (len(u), 1)), lin('#23262e'), ss((v - .45) / .3)); hit = lin('#1d2027')
bh = bahan_bulu([gelap, lambda u, v: campur(np.tile(ab * 1.05, (len(u), 1)), hit, ss((v - .56) / .03) * ss((.84 - v) / .03)), lambda u, v: campur(np.tile(ab * 1.12, (len(u), 1)), uj, ss((v - .82) / .1) * .5), lambda u, v: campur(np.tile(ab * .95, (len(u), 1)), hit, ss((v - .76) / .03) * ss((.95 - v) / .03)), lambda u, v: campur(np.tile(ab * 1.08, (len(u), 1)), hit, ss((v - .60) / .04) * ss((.95 - v) / .03))])
lg = kat_unggas(lorong([((0, .186, .04), .02, .02), ((.2, .186, .04), .02, .02)], n=20), lambda P, N, px, info, b: np.tile(ab * 1.08, (len(P), 1)), .010, .008, relief=.0005)
h.sayap((.036, .187, .038), (.046, .056, .040), (.100, .150, .80), (.080, .090), bh, w_p=.17, w_s=.24, tertial=3, jenis=(0, 1, 2), cat_lengan=lg, tebal=.0068, lipat=dict(n=(1, .55, .06), turun=.36, atas=(.10, -.38, -.92), bawah=(.12, .22, .96), tangan=(.0, -.26, -.96), kipas=(.12, .02, .08, .03)))
h.ekor((.139, -.066), .112, .022, bh, n=6, sebar=.75, jenis=3, jenis_tutup=2, turun=.22)
bk = polos('#3a3230', .38, 0, .06, .003); h.paruh([((.2425, .0870), .0040, .0040, .0020), ((.2412, .0970), .0028, .0025, .0014), ((.2392, .1060), .0017, .0016, .0014), ((.2374, .1105), .0011, .0011, .0012)], [((.2408, .0870), .0036, .0010, .0022), ((.2398, .0970), .0024, .0008, .0015), ((.2382, .1060), .0012, .0006, .0009)], bk, bulat=(.003, .0014), res=.0007, segitiga=(420, 300))
dua(lambda sg: h.keras(ubah(bola((.0027, .0023, .0050), sisi=14, baris=9), rotx(.12), (sg * .0019, .2454, .0915)), polos('#e4dfdc', .6), 'kepala', kepadatan=.8))
h.mata((.0101, .2480, .0788), .0037, (.94, .08, .30), iris='#d9601c', pupil='kecil', kelopak='#8f8f98', tutup=.20, bawah=.16, sklera='#d9601c', besar_iris=1.25, tepi='#b9a9a6')
mr = lin('#b8434a'); sk = kat_sisik(lambda P, N, px, info: np.tile(mr, (len(P), 1)), .0022, .55, .00022, .4); tk = urat([KK[2] + np.array([0, .010, .002]), KK[2], lerp(KK[2], KK[3], .5), KK[3]], [.0036, .0034, .0027, .0033])
for q, sg in SISI.items(): h.b.tambah(dari_medan(Medan().tambah(tk if sg > 0 else cbentuk(tk), .002), .0008, 420), sk[0], tulang=h.ruas_bobot(['betis_' + q, 'tarsus_' + q, 'kaki_' + q], np.array(KK[4]) * (sg, 1, 1), .25), tinggi=sk[1])
h.jari_kaki(.0030, .027, sk[0], '#2c2624', pc=.42, belakang=.55, tinggi=sk[1]); h.rakit(1024, 1024)
h.klip_diam(3., napas=.0014, toleh=.75, angguk=.12); h.klip_jalan(.6, .070, .014, naik=.0025, goyang=.06, belakang=(.30, .80, .9), maju_kepala=.034)
ds = {'badan': .80, 'dada': .12, 'leher1': .85, 'leher2': .62, 'kepala': -1.05, 'T:badan': (0, -.010, -.006)}; pt = h.tunduk((.2374, .1115), .002, ds); sd = {n: np.asarray(v) * .72 for n, v in pt.items()}; sd = {n: (tuple(v) if np.ndim(v) else float(v)) for n, v in sd.items()}
h.klip_kunci('Mematuk', 1.2, [(0, {}), (.26, {**sd, 'ekor': (.1, 0, 0)}), (.40, {**pt, 'mulut': .16}), (.50, {**sd, 'mulut': .10}), (.64, {**pt, 'mulut': .16}), (.76, {**sd, 'mulut': .02}), (1.2, {})])
def terbang(t):
    R, T = h.terbang(t / .25, 1.05, badan=.36, leher={'leher1': -.14, 'leher2': -.10, 'kepala': -.10}, naik_=.012, ekor=(.75, .10)); return h.fk(R, {'badan': np.array([0, .16, 0]) + T})
h.tambah_klip('Terbang', .5, terbang); h.simpan('burung_merpati')
