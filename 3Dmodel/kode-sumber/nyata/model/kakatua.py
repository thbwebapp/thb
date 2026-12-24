"""Kakatua jambul kuning: bulu putih, jambul kuning yang bisa mengembang, paruh kait hitam. Klip: Diam, Jalan, Mengepak, Jambul Mengembang."""
import sys; sys.path.insert(0, '..'); sys.path.insert(0, '.')
from unggas import *
h = Unggas('Kakatua'); h.sigma = .009
KK = [(.038, .168, -.006), (.053, .128, .036), (.046, .064, -.002), (.046, .0140, .018), (.046, .0100, .048)]
h.rangka_std((.215, -.025), (.262, .024), [(.306, .044)], (.340, .053), (.340, .082), (.158, -.086), KK)
M = Medan(); M.tambah(lorong([((.146, -.092), .023, .021, .024), ((.166, -.068), .044, .038, .043), ((.202, -.030), .064, .053, .064), ((.240, .006), .069, .057, .070), ((.278, .032), .061, .052, .062), ((.300, .043), .051, .046, .052)], (.025, .018)), .012, h.tb); M.tambah(lorong([((.284, .034), .052, .048, .052), ((.322, .049), .043, .040, .044)], (.01, .015)), .025, h.tl_); M.tambah(lorong([((.346, .030), .038, .036, .041), ((.353, .054), .0415, .0370, .0420), ((.348, .078), .0335, .0285, .0350)], (.017, .012)), .014, 'kepala')
h.celana(M, [((.036, .172, -.008), .032, .040, .038), ((.048, .142, .018), .028, .033, .034), ((.051, .114, .026), .0195, .0235, .0260), ((.048, .086, .008), .0115, .0130, .0155)], .018); dua(lambda sg: M.kurang(elips((sg * .0365, .3580, .0660), (.0070, .0074, .0076)), .002))
pt, kn = lin('#f4f1ea'), lin('#f0c62e')
jl = lorong([((.146, -.094), .024, .022, .025), ((.202, -.030), .064, .053, .064), ((.262, .022), .066, .055, .067), ((.322, .049), .044, .041, .045), ((.365, .066), .038, .034, .038)], n=70)
def warna(P, N, px, info, b): x, y, z = P.T; n = len(P); w = np.tile(pt, (n, 1)); Q = P * np.where(x[:, None] < 0, [[-1, 1, 1]], [[1, 1, 1]]); d = np.linalg.norm(Q - (.033, .342, .060), axis=1); w = campur(w, kn, ss((.016 - d) / .010) * .35); e = np.linalg.norm(Q - (.036, .358, .066), axis=1); w = campur(w, lin('#cfd8df'), np.clip(1 - np.abs(e - .0100) / .0035, 0, 1) * .8); return dict(warna=w, kasar=np.full(n, .84))
cat, tg = kat_unggas(jl, warna, .0175, .0135, maju=True, kontras=.30, relief=.0012, halus=lambda P: ss((P[:, 1] - .330) / .02)); h.kulit(M, .0036, 9000, cat, tg, halus_bobot=6, fokus=[((0, .35, .07), .055, 1.7)], sisa=.01)
ds_ = lambda c: (lambda u, v: np.tile(c, (len(u), 1))); bh = bahan_bulu([ds_(pt * .97), lambda u, v: campur(np.tile(pt, (len(u), 1)), kn, ss((u - .1) / .5) * .10), ds_(pt), lambda u, v: campur(np.tile(pt, (len(u), 1)), kn, .06), lambda u, v: campur(np.tile(kn, (len(u), 1)), lin('#f7dd6b'), ss((v - .6) / .4) * .5)])
lg = kat_unggas(lorong([((0, .30, .03), .04, .04), ((.4, .30, .03), .04, .04)], n=20), lambda P, N, px, info, b: np.tile(pt, (len(P), 1)), .014, .012, relief=.0009, kontras=.3)
h.sayap((.062, .300, .030), (.070, .082, .058), (.140, .190, .55), (.125, .135), bh, np_=10, ns=10, w_p=.21, w_s=.29, tertial=3, jenis=(0, 1, 2), cat_lengan=lg, tebal=.0105, lipat=dict(n=(1, .34, -.02), turun=.92, atas=(.05, -.80, -.58), bawah=(.08, .72, .68), tangan=(.0, -.76, -.65), kipas=(.10, .01, .05, .0)))
h.ekor((.160, -.078), .125, .036, bh, n=6, sebar=.80, jenis=3, jenis_tutup=2, turun=.88)
bk = polos('#33312f', .36, 0, .08, .005); h.paruh([((.3520, .0800), .0165, .0165, .0080), ((.3480, .0960), .0128, .0135, .0075)], [((.3300, .0800), .0140, .0050, .0090), ((.3262, .0940), .0105, .0052, .0070)], bk, bulat=(.006, .005), kail=[((.3440, .1010), .0108), ((.3340, .1085), .0086), ((.3210, .1108), .0056), ((.3110, .1085), .0030), ((.3060, .1050), .0008)], res=.0018, segitiga=(560, 300))
h.mata((.0300, .3580, .0650), .0074, (.90, .06, .42), iris='#241610', pupil='penuh', kelopak='#c9d4dc', tutup=.24, bawah=.18, sklera='#1a100a', besar_iris=1.25)
JB = []
for i in range(7):                                                                      # jambul: bulu melengkung ke atas-depan
    z = .062 - .0085 * i; y = .388 - .0012 * i * i * .4; nm = 'jambul%d' % (i + 1); h.tulang(nm, 'kepala', (0, y - .004, z)); JB.append(nm); L = .062 + .010 * i - .0012 * i * i
    for dx in (-.0035, .0035): sg = np.sign(dx); h.jala.append(lembar_bulu((dx, y - .006, z), (dx * 6, .30, -1), (sg * .9, .55, .16), L, .0150, bh, 4, 6, camber=-.20, sapuan=-sg * .32, profil=([0, .1, .5, .85, 1], [.4, .7, 1, .8, .2])).kaku(h.r.idx[nm]))
sk = kat_sisik(lambda P, N, px, info: np.tile(lin('#54514f'), (len(P), 1)), .0042, .65, .0005, .40); h.tarsus(.0066, *sk); h.jari_kaki(.0062, .046, sk[0], '#1c1a19', pc=.50, sudut=(-.32, .32, 2.72), belakang=.78, tinggi=sk[1], tebal_cakar=.6, lengkung_cakar=.9); h.rakit(1280, 1024)
def jambul(f, s=0.): return {n: rotx(f * (1.28 - .055 * i) + s * (i - 3) * .02) for i, n in enumerate(JB)}
h.klip_diam(3., napas=.0022, toleh=.55, angguk=.14, extra=lambda t, u, R, T: R.update(jambul(.04 + .03 * np.sin(TAU * 2 * u)))); h.klip_jalan(1., .095, .022, naik=.004, goyang=.10, guling=.12, belakang=(.30, .70, .8), cengkeram=.6, maju_kepala=.020, extra=lambda t, u, R, T: R.update(jambul(.06)))
def kepak(t):
    e = jendela(t, .02, .98, .20); p = t * 5; c = np.cos(TAU * p); R = h.sayap_pose(e, (e * (.45 * c + .20), e * .20 * np.cos(TAU * (p - .08)), e * .26 * np.cos(TAU * (p - .15))), siku=.35 * e * ss((np.sin(TAU * p + np.pi) + .1) / 1.05)); R.update(h.ekor_pose(.05 + .6 * e, .12 * e)); R['badan'] = rotx(.16 * e); R['kepala'] = rotx(-.14 * e); R.update(jambul(.04 + .55 * e)); return h.berdiri(R, {'badan': np.array([0, .010 * e + .004 * e * c, 0])})
h.tambah_klip('Mengepak', 1., kepak)
def kembang(t, u, R, T): e = jendela(t, .5, 3.1, .35); R.update(jambul(.04 + e * (.96 + .05 * np.sin(TAU * 3 * t)), e * np.sin(TAU * 3 * t))); R['rahang'] = rotx(.28 * jendela(t, 1.1, 2.5, .15) * (.6 + .4 * np.sin(TAU * 4 * t)))
h.klip_kunci('Jambul Mengembang', 3.6, [(0, {}), (.6, {'badan': -.06, 'leher1': -.05, 'kepala': .06}), (1.1, {'badan': .16, 'leher1': .10, 'kepala': -.10}), (1.6, {'badan': -.08, 'leher1': -.08, 'kepala': .04, 'ekor': (.3, .05, 0)}), (2.1, {'badan': .16, 'leher1': .10, 'kepala': -.10}), (2.7, {'badan': -.04}), (3.6, {})], extra=kembang); h.simpan('kakatua')
