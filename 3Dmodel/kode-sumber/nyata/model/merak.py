"""Merak jantan: leher biru berkilau, mahkota kecil, ekor hias panjang bermata yang bisa mengembang menjadi kipas. Klip: Diam, Jalan, Membuka Ekor, Pamer Ekor."""
import sys; sys.path.insert(0, '..'); sys.path.insert(0, '.')
from unggas import *
h = Unggas('Merak'); h.sigma = .014
KK = [(.058, .385, -.012), (.080, .310, .062), (.066, .180, -.018), (.066, .0170, .024), (.066, .0110, .090)]
LH = [(.560, .130), (.640, .165), (.725, .170), (.805, .165)]
h.rangka_std((.455, -.035), (.490, .070), LH, (.870, .172), (.864, .196), (.470, -.165), KK)
M = Medan(); M.tambah(lorong([((.462, -.170), .036, .034, .036), ((.452, -.120), .076, .066, .074), ((.446, -.040), .104, .084, .108), ((.462, .040), .106, .086, .114), ((.496, .100), .082, .078, .090), ((.525, .126), .058, .057, .062)], (.035, .026)), .02, h.tb); M.tambah(lorong([((.505, .100), .066, .064, .066), ((.575, .140), .044, .042, .047), ((.655, .166), .031, .029, .033), ((.745, .170), .0235, .0222, .0248), ((.820, .169), .0195, .0186, .0204), ((.862, .171), .0185, .0175, .0190)], (.02, .008), n=80), .060, h.tl_)
M.tambah(lorong([((.866, .156), .0215, .0205, .0225), ((.876, .178), .0245, .0220, .0240), ((.871, .202), .0195, .0165, .0190), ((.864, .218), .0120, .0100, .0120)], (.010, .004)), .020, 'kepala')
h.celana(M, [((.054, .390, -.014), .046, .058, .054), ((.071, .340, .030), .038, .045, .046), ((.077, .295, .046), .028, .033, .037), ((.072, .240, .016), .0160, .0185, .0215), ((.068, .200, -.006), .0100, .0110, .0125)], .028); dua(lambda sg: M.kurang(elips((sg * .0225, .8780, .1920), (.0058, .0060, .0064)), .0015))
bi, bt, hj, em, pg = lin('#1238a8'), lin('#0a7fb0'), lin('#1f7a4a'), lin('#b98f2e'), lin('#c9b38a')
jl = lorong([((.462, -.176), .036, .034, .036), ((.446, -.040), .104, .084, .108), ((.475, .070), .100, .084, .108), ((.540, .128), .054, .052, .058), ((.620, .170), .036, .034, .038)], n=80)
def warna(P, N, px, info, b):
    x, y, z = P.T; u, v, e, a = b; n = len(P); f = .5 + .5 * np.sin(2.6 * N[:, 0] ** 2 * np.sign(N[:, 0]) * 2 + 4 * N[:, 1] + 9 * y); w = campur(np.tile(bi, (n, 1)), bt, f * .75); k = ss((.05 - z + .30 * (y - .47)) / .03) * ss((y - .455) / .02); w = campur(w, campur(np.tile(hj, (n, 1)), em, .55 * ss((e - .35) / .2) * ss((v - .35) / .2)), k); w = campur(w, lin('#0d1f2a'), k * np.exp(-((e - .28) / .10) ** 2) * .8); w = campur(w, lin('#1c2430'), ss((.408 - y) / .02) * .8); w = campur(w, lin('#8a6a42'), ss((.335 - y) / .02) * .85); Q = P * np.where(x[:, None] < 0, [[-1, 1, 1]], [[1, 1, 1]]); m1 = np.hypot((Q[:, 2] - .194) / .018, (y - .8885) / .0045); m2 = np.hypot((Q[:, 2] - .190) / .016, (y - .8660) / .0055); w = campur(w, lin('#f0eee6'), np.maximum(ss((1.1 - m1) / .3), ss((1.1 - m2) / .3)) * (y > .84)); return dict(warna=w, kasar=np.where(y > .50, .30, .45))
cat, tg = kat_unggas(jl, warna, .0200, .0145, maju=True, kontras=.32, relief=.0012, halus=lambda P: ss((P[:, 1] - .600) / .04)); h.kulit(M, .0050, 10500, cat, tg, halus_bobot=7, fokus=[((0, .87, .19), .055, 1.9)], sisa=.01)
def mata_ekor(u, v):
    """Bulu hias: batang berumbai hijau keemasan dengan mata biru di ujung."""
    n = len(u); hv = lin('#3f7a2e'); w = campur(np.tile(hv, (n, 1)), lin('#8f8a2c'), .45 + .4 * np.sin(v * 60 + 6 * np.abs(u))); y = (v - .885) / .085; x = u / .80; r = np.hypot(x, y * .95); w = campur(w, lin('#9a7a2a'), ss((1.02 - r) / .06)); w = campur(w, lin('#2f8a4e'), ss((.88 - r) / .05) * ss((r - .70) / .05)); w = campur(w, lin('#a0642a'), ss((.72 - r) / .05)); w = campur(w, lin('#19a3a8'), ss((.52 - np.hypot(x, (y + .05) * .95)) / .05)); w = campur(w, lin('#101a5e'), ss((.30 - np.hypot(x * 1.05, (y + .13) * 1.0)) / .05) * ss((np.hypot(x * 2.2, (y - .22) * 2.0) - .42) / .06)); return w
cg = lambda u, v: campur(np.tile(pg, (len(u), 1)), lin('#2c241c'), ss((np.sin(v * 34 + 3 * u) - .1) / .3) * .85)
bh = bahan_bulu([lambda u, v: campur(np.tile(lin('#a5562a'), (len(u), 1)), lin('#5a2c16'), ss((v - .6) / .3)), cg, cg, lambda u, v: campur(np.tile(lin('#6b543c'), (len(u), 1)), lin('#3a2c20'), ss((np.sin(v * 40) - .2) / .3) * .5), mata_ekor, lambda u, v: campur(np.tile(hj, (len(u), 1)), em, ss((.7 - np.abs(u)) / .2) * .6)], W=128, H=384, kasar=.42)
lg = kat_unggas(lorong([((0, .52, .08), .04, .04), ((.4, .52, .08), .04, .04)], n=20), lambda P, N, px, info, b: campur(np.tile(pg, (len(P), 1)), lin('#2c241c'), ss((np.sin(b[1] * 20) - .1) / .3) * .7), .018, .015, relief=.0011)
h.sayap((.098, .510, .074), (.092, .104, .066), (.140, .185, .65), (.135, .150), bh, np_=9, ns=10, w_p=.20, w_s=.28, tertial=3, jenis=(0, 1, 2), cat_lengan=lg, tebal=.0125, lipat=dict(n=(1, .42, -.06), turun=.12, atas=(.08, -.42, -.90), bawah=(.10, .30, .95), tangan=(.0, -.18, -.98), kipas=(.10, .0, .06, .02)))
h.ekor((.462, -.150), .230, .050, bh, n=6, sebar=1.30, jenis=3, jenis_tutup=3, turun=.12)
# ekor hias: 4 baris bulu bermata, tiap bulu bertulang sendiri; pose ikat = terjulur ke belakang
BR = [(1.28, 19, 1.42), (1.06, 18, 1.36), (.84, 17, 1.28), (.62, 14, 1.15)]; EK = []; prf = ([0, .10, .55, .74, .86, .95, 1], [.10, .22, .30, .55, 1., .72, .12])
for r, (L, nb, bk_) in enumerate(BR):
    for i in range(nb):
        t = (2 * i / (nb - 1) - 1); nm = 'hias%d_%d' % (r + 1, i + 1); p = np.array([.040 * t * (1 - .12 * r), .486 + .014 * r - .016 * t * t, -.140 + .008 * r]); h.tulang(nm, 'ekor', p); l = L * (1 - .10 * abs(t) ** 2); j = lembar_bulu(p, (0, 0, -1), (0, 1, 0), l, .105 - .006 * r, bh, 4, 9, camber=.02, profil=prf, lipat=.04); h.bulu_.append((j, nm)); EK.append((nm, r, t, bk_))
for r in range(3):
    for i in range(9): t = (i - 4) / 4.; nm = 'hias%d_%d' % (4 if r < 2 else 3, min(int((t + 1) / 2 * (13 if r < 2 else 16)) + 1, 14 if r < 2 else 17)); p = np.array([.046 * t, .508 - .020 * t * t + .004 * r, -.118 + .020 * r]); h.bulu_.append((lembar_bulu(p, (.18 * t, .02, -1), (.4 * t, 1, 0), .16 + .03 * (2 - r), .034, bh, 5, 4, camber=.04), nm))
def hias(f, getar=0., t=0.):
    """f = 0 terlipat ke belakang, 1 kipas penuh tegak di belakang badan."""
    R = {}
    for nm, r, t_, sb in EK:
        g = ss(np.clip(f * 1.25 - .25 * abs(t_) * .6, 0, 1)); fold = euler((-.055 + .012 * r + .025 * abs(t_), -.10 * t_, 0)); a = sb * t_; d = np.array([np.sin(a), np.cos(a), -.26 + .05 * r]); d = satuan(d); n_ = satuan(np.array([0, 0, 1.]) - d * d[2]); B1 = np.stack([np.cross(n_, -d), n_, -d], 1); q = getar * np.sin(TAU * 11 * t + 3.1 * t_ * 5 + r); k = slerp(fold, B1, g) if g > 0 else fold; R[nm] = roty(q * .02) @ rotx(q * .012) @ k
    return R
MK = []
for i in range(7): a = (i - 3) / 3.; nm = 'mahkota%d' % (i + 1); h.tulang(nm, 'kepala', (0, .8915 - .0006 * i * i * .5, .180 - .006 * i)); MK.append(nm); p = np.array([0, .8905 - .0003 * i * i, .180 - .0055 * i]); d = satuan([.0, 1, -.10 - .16 * i + .30]); h.keras([pipa([p, p + d * .030, p + d * .044], .0007, 5)], polos('#e8e2d0', .5), nm, kepadatan=.5); h.jala.append(lembar_bulu(p + d * .038, d, (1, 0, .02), .022, .014, bh, 5, 4, camber=0, profil=([0, .4, .8, 1], [.15, .9, 1, .2]), lipat=0).kaku(h.r.idx[nm]))
bk = polos('#8f8a7c', .40, 0, .08, .005); h.paruh([((.8655, .2120), .0085, .0082, .0040), ((.8625, .2270), .0060, .0058, .0030), ((.8570, .2400), .0030, .0034, .0024)], [((.8585, .2120), .0070, .0018, .0046), ((.8565, .2260), .0046, .0014, .0030), ((.8535, .2360), .0022, .0008, .0016)], bk, bulat=(.004, .002), kail=[((.8560, .2410), .0027), ((.8510, .2445), .0011), ((.8490, .2448), .0005)], res=.0012, segitiga=(420, 260))
h.mata((.0170, .8780, .1908), .0058, (.93, .05, .36), iris='#3a2412', pupil='bulat', kelopak='#1a3a8a', tutup=.24, bawah=.18, sklera='#24160c', besar_iris=1.2)
sk = kat_sisik(lambda P, N, px, info: np.tile(lin('#8a7a66'), (len(P), 1)), .0056, .60, .0006, .35); h.tarsus(.0078, *sk); h.jari_kaki(.0066, .072, sk[0], '#4a4038', pc=.32, belakang=.42, tinggi=sk[1]); h.rakit(1280, 1024)
P0 = hias(0.)
h.klip_diam(4., napas=.003, toleh=.70, angguk=.10, ekor=.01, extra=lambda t, u, R, T: R.update(hias(0.)))
def jl_(t, u, R, T): R.update(hias(0.)); R['ekor'] = R.get('ekor', np.eye(3)) @ euler((.012 * np.cos(TAU * 2 * u), .05 * np.sin(TAU * u - .6), 0))
h.klip_jalan(1.6, .230, .055, naik=.007, goyang=.05, guling=.03, belakang=(.28, .80, 1.0), maju_kepala=.055, extra=jl_)
pm = {'badan': -.10, 'dada': -.06, 'leher1': -.16, 'leher2': -.06, 'leher3': .08, 'kepala': .16}
def buka(t):
    f = ss((t - .9) / 2.6) * ss((8.4 - t) / 2.4); g = jendela(t, 3.2, 6.2, .5); e = jendela(t, .4, 8.6, .8); R = {n: rotx(v * e) for n, v in pm.items()}; a = .35 * jendela(t, 3.6, 4.8, .5) - .35 * jendela(t, 4.7, 5.9, .5); R['leher3'] = R['leher3'] @ roty(a * .5); R['kepala'] = R['kepala'] @ roty(a * .6); R.update(h.sayap_pose(.03 * e)); R.update(h.ekor_pose(.05 + .95 * f, -.95 * f * -1 * 0 + 1.05 * f)); hs = hias(f, g, t); T = {'badan': np.array([0, .004 * np.sin(TAU * t / 3.) * e, 0])}; Re = R['ekor']; R.update({k: Re.T @ (rotx(-.10 * e).T) @ v if f > 1e-6 else v for k, v in hs.items()}) if f > 1e-6 else R.update(hs)
    R = gab(R, h.kedipan(t, 9., [1.4, 4.2, 6.9])); return h.berdiri(R, T)
h.tambah_klip('Membuka Ekor', 9., buka)
def pamer(t):
    u = t / 4.; R = {n: rotx(v) for n, v in pm.items()}; a = .45 * np.sin(TAU * u); R['leher3'] = R['leher3'] @ roty(a * .4); R['kepala'] = R['kepala'] @ roty(a * .5); R.update(h.sayap_pose(.03)); R.update(h.ekor_pose(1., 1.05)); Re = R['ekor']; R['badan'] = R['badan'] @ roty(.10 * np.sin(TAU * u)); R.update({k: Re.T @ rotx(-.10).T @ v for k, v in hias(1., .55 + .45 * np.sin(TAU * 2 * u) ** 2, t).items()}); R = gab(R, h.kedipan(t, 4.)); return h.berdiri(R, {'badan': np.array([0, .004 * np.sin(TAU * 2 * u), 0])}, {'bk': (0, .02 * max(np.sin(TAU * u), 0) ** 2, 0, 0), 'bn': (0, .02 * max(-np.sin(TAU * u), 0) ** 2, 0, 0)})
h.tambah_klip('Pamer Ekor', 4., pamer); h.simpan('merak')
