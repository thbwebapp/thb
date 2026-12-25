"""Burung unta jantan: badan berbulu hitam yang gondrong (helai bulu berumbai), sayap dan ekor berbulu putih, leher panjang merah muda berbulu halus,
kepala pipih berparuh lebar, mata besar berbulu mata lentik, paha telanjang berotot, tarsus bersisik, kaki berjari dua. Klip: Diam, Jalan, Lari, Mematuk, Membentangkan Sayap."""
import sys; sys.path.insert(0, '..'); sys.path.insert(0, '.')
from unggas import *
from serangga import png_rgba, titik_acak
h = Unggas('Burung Unta'); h.sigma = .038; GAIT['lari_dua'] = (dict(bk=0., bn=.5), .38)
KK = [(.108, 1.090, -.040), (.124, .925, .130), (.126, .500, -.085), (.122, .046, .030), (.119, .030, .150)]
LH = [(1.285, .425), (1.430, .505), (1.610, .522), (1.805, .497), (2.000, .476), (2.180, .482)]
h.rangka_std((1.170, -.100), (1.185, .130), LH, (2.330, .532), (2.322, .566), (1.235, -.430), KK)
M = Medan(); M.tambah(lorong([((1.215, -.500), .070, .065, .075), ((1.220, -.400), .155, .125, .150), ((1.205, -.210), .228, .195, .225), ((1.185, .000), .245, .210, .250), ((1.178, .190), .222, .185, .228), ((1.195, .325), .160, .130, .160), ((1.235, .415), .100, .088, .102)], (.06, .04)), .05, h.tb); Mb = Medan().tambah(M.L[0][0])
M.tambah(lorong([((1.200, .345), .110, .100, .112), ((1.290, .440), .074, .070, .078), ((1.430, .510), .054, .052, .057), ((1.615, .524), .0450, .0430, .0470), ((1.810, .498), .0395, .0380, .0415), ((2.000, .477), .0365, .0350, .0380), ((2.180, .482), .0360, .0340, .0370), ((2.290, .506), .0375, .0350, .0380), ((2.335, .528), .0370, .0340, .0370)], (.03, .012), n=110), .14, h.tl_)
M.tambah(lorong([((2.336, .505), .0370, .0350, .0370), ((2.352, .548), .0480, .0400, .0410), ((2.340, .592), .0400, .0290, .0330), ((2.326, .618), .0300, .0200, .0230)], (.018, .008)), .020, 'kepala')
h.celana(M, [((.100, 1.125, -.050), .115, .170, .150), ((.114, 1.020, .040), .098, .150, .138), ((.127, .930, .088), .082, .118, .116), ((.130, .830, .066), .066, .082, .086), ((.129, .710, .016), .0455, .0500, .0560), ((.1275, .612, -.029), .0325, .0340, .0370), ((.1265, .568, -.050), .0290, .0305, .0320), ((.1260, .530, -.069), .0200, .0210, .0220)], .06, lebar=.26); dua(lambda sg: M.kurang(elips((sg * .0445, 2.3540, .5560), (.0190, .0190, .0205)), .004))
ht, pt, kl, ks = lin('#17151a'), lin('#f1ece0'), lin('#cf9482'), lin('#b9a79c')
jl = lorong([((1.215, -.510), .070, .065, .075), ((1.205, -.210), .228, .195, .225), ((1.185, .000), .245, .210, .250), ((1.180, .220), .215, .180, .222), ((1.250, .420), .095, .085, .098), ((1.430, .510), .054, .052, .057)], n=80)
dl_ = lambda P: (P[:, 1] - 1.375) * .82 + (P[:, 2] - .480) * .42                                          # > 0 = kulit leher
def bulu_(P): return ss((-dl_(P) + .012 * fbm(P / .03, 2, 5)) / .020) * ss((P[:, 1] - (.915 - .20 * np.clip(np.abs(P[:, 2] + .02) - .17, 0, .2)) + .015 * fbm(P / .04, 2, 7)) / .030)
def warna(P, N, px, info, b):
    x, y, z = P.T; u, v, e, a = b; n = len(P); m = bulu_(P); w = campur(np.tile(kl, (n, 1)), ks, np.clip(.35 + .7 * fbm(P / .05, 3, 4), 0, .85)); lh = ss((y - 1.40) / .1); f = np.clip(derau(np.stack([x / .0035, y / .016, z / .0035], 1), 5) * 1.6 - .25, 0, 1); w = campur(w, lin('#a89c92'), .60 * f * lh); w = campur(w, lin('#8e6a5c'), .45 * ss((fbm(np.stack([x / .03, y / .012, z / .03], 1), 3, 8) - .1) / .3) * (1 - lh)); at = ss((y - 2.362) / .014) * ss((.60 - z) / .03); w = campur(w, lin('#6e5f55'), at * .75); w = campur(w, lin('#d9a08c'), ss((z - .585) / .02) * (y > 2.2) * .6)
    bw = np.tile(ht, (n, 1)) * (1 + .6 * (a - .5))[:, None]; bw = campur(bw, lin('#3a3230'), .35 * ss((v - .75) / .2)); return dict(warna=campur(w, bw, m), kasar=.66 + .22 * m, bulu=m)
cat, tg0 = kat_unggas(jl, warna, .062, .046, maju=True, kontras=.34, relief=.0046, halus=lambda P: 1 - bulu_(P))
def tg(P): m = bulu_(P); y = P[:, 1]; return tg0(P) * m + (1 - m) * (.0016 * fbm(np.stack([P[:, 0] / .022, y / .010, P[:, 2] / .022], 1), 3, 8) * (y < 1.3) + .0007 * fbm(np.stack([P[:, 0] / .006, y / .014, P[:, 2] / .006], 1), 2, 3))
h.kulit(M, .0125, 11500, cat, tg, halus_bobot=6, fokus=[((0, 2.35, .56), .11, 2.0), ((0, 1.9, .49), .42, 1.3)], sisa=.01)
# ---------------------------------------------------------------- bulu berumbai: tekstur dengan tepi berjumbai (alfa potong)
def bahan_umbai(warna_, nama='umbai', H=256, W=112, seed=3, n=26):
    K = len(warna_); v, u = np.mgrid[0:H, 0:W]; v = (v + .5) / H; u = ((u + .5) / W * 2 - 1); C, A = [], []
    for k, (c0, c1) in enumerate(warna_):
        rg = np.random.default_rng(seed + k); a = np.abs(u); sd = (u > 0).astype(int); lk = v - .13 * a ** .8 * 1.0 + .012 * np.sin(u * 9 + k); q = lk * n + sd * .37; i = np.clip(np.floor(q).astype(int), -8, n + 4) + 8; pj = rg.uniform(.70, 1.0, (2, n + 16))[sd, i]; tb = rg.uniform(.75, 1.05, (2, n + 16))[sd, i]; s = np.abs(q - np.floor(q) - .5) * 2; bt = np.interp(v, [0, .06, .20, .55, .80, .94, 1], [.10, .34, .80, 1., .90, .55, .12]); r = a / np.maximum(bt * pj, 1e-3); al = (r < 1) & ((s < tb * (1.10 - .62 * np.clip((r - .30) / .70, 0, 1))) | (r < .34)); al |= (a < .035) & (v < .985); A.append(al.astype(float))
        st = .5 + .5 * np.cos((q % 1 - .5) * TAU); w = lin(c0) * (1 - ss((v - .15) / .8))[..., None] + lin(c1) * ss((v - .15) / .8)[..., None]; g = bukit(np.stack([u.ravel() * 5, v.ravel() * 40 + 3 * np.abs(u.ravel()), 0 * u.ravel() + k], 1), 2, seed).reshape(H, W); C.append(np.clip(w * (.62 + .34 * st + .30 * g)[..., None] * (1 + .5 * np.exp(-(u / .05) ** 2))[..., None], 0, 1))
    b = Bahan(nama, '#ffffff', .82, 0., t_warna=png_rgba(ke_srgb(np.concatenate(C, 1)), np.concatenate(A, 1)), dua_sisi=True, potong=.45); b.K = K; return b
bu = bahan_umbai([('#e2dccd', '#fbf8f0'), ('#15131a', '#262126'), ('#1a171c', '#2e282b')])
lg = kat_unggas(lorong([((0, 1.28, .20), .1, .1), ((.7, 1.28, .20), .1, .1)], n=20), lambda P, N, px, info, b: np.tile(ht, (len(P), 1)), .050, .042, relief=.0035, kontras=.3)
h.sayap((.168, 1.292, .175), (.250, .225, .110), (.360, .480, .55), (.330, .330), bu, np_=8, ns=8, w_p=.40, w_s=.42, tertial=3, jenis=(0, 1, 2), cat_lengan=lg, bahu=1, tebal=.023, penutup=(.55, .34), lipat=dict(n=(1, .42, .05), turun=.24, atas=(.05, -.34, -.94), bawah=(.10, .22, .97), tangan=(.0, -.30, -.95), kipas=(.30, .16, .12, -.30)))
h.ekor((1.265, -.485), .300, .150, bu, n=4, sebar=.95, jenis=0, jenis_tutup=0, turun=-.10, camber=.32, n_ruas=6)
rg = np.random.default_rng(12); prf = ([0, .12, .45, .80, 1], [.35, .75, 1., .85, .30])
jk = h.kulit_[0]; Mk = jk.medan; pohon = cKDTree(jk.V)
def helai(p, d, n_, L, w, jn, cb, W=None, tulang=None, nn=4):
    j = lembar_bulu(p, d, n_, L, w, bu, jn, nn, camber=cb, profil=prf, sapuan=float(rg.uniform(-.16, .16)))
    if tulang: h.jala.append(j.kaku(h.r.idx[tulang])); return
    if W: j.J, j.W = empat(W(np.tile(p, (len(j.V), 1)))); h.jala.append(j); return
    i = int(pohon.query(p)[1]); j.J, j.W = np.tile(jk.J[i], (len(j.V), 1)), np.tile(jk.W[i], (len(j.V), 1)); h.jala.append(j)          # ikut kulit di pangkalnya
for i in range(16): t = rg.uniform(-1, 1); a = rg.uniform(-.5, .35); helai(np.array([.075 * t, 1.262 - .050 * t * t + .02 * rg.uniform(-1, 1), -.470 - .03 * rg.random()]), np.array([.55 * t, .10 + a, -1.]), (.5 * t, 1, .35), rg.uniform(.22, .32), .125, 0, rg.uniform(.30, .60), tulang='ekor', nn=5)
# helai bulu badan yang gondrong, mengikuti bentuk kulit
P_, N_ = titik_acak(jk, 900, 5, pilih=lambda C, n: (bulu_(C) > .85) * (C[:, 1] > 1.03) * (.5 + .8 * (np.abs(n[:, 0]) > .3))); sudah = []; jm = 0
for p, n_ in zip(P_, N_):
    if any(np.linalg.norm(p - q) < .043 for q in sudah): continue
    sudah.append(p); b = np.array([0, -.38 - .35 * (1.2 - p[1]) * 2, -1.]); b = b - n_ * (b @ n_); b = satuan(b); dp = p[2] > .28; L = rg.uniform(.15, .22) * (.65 if dp else 1.); helai(p - n_ * .004, satuan(b + n_ * rg.uniform(.16, .30) + np.array([rg.uniform(-.2, .2), rg.uniform(-.12, .10), 0])), n_, L, L * rg.uniform(.42, .54), 1 if rg.random() < .6 else 2, rg.uniform(.16, .30)); jm += 1
# rumbai bawah perut dan pangkal paha
for k in range(46):
    a = TAU * k / 46; sg = np.sign(np.sin(a) + 1e-9); q = np.array([np.sin(a) * .235, 1.060 + .02 * rg.uniform(-1, 1), -.04 + np.cos(a) * .36]); p = di_kulit(Mk, q, .004)[0]; n_ = Mk.normal(p[None], detail=False)[0]
    if bulu_(p[None])[0] < .5: continue
    helai(p, satuan(np.array([0, -.85, -.55]) + n_ * .35), n_, rg.uniform(.13, .18), .080, 1, .10)
P2, N2 = titik_acak(jk, 900, 21, pilih=lambda C, n: (bulu_(C) > .45) * (C[:, 1] > .975) * (C[:, 1] < 1.075) * (np.abs(C[:, 0]) > .05)); sudah = []
for p, n_ in zip(P2, N2):
    if any(np.linalg.norm(p - q) < (.024 if p[1] < 1.050 and p[2] > -.10 else .040) for q in sudah): continue
    sudah.append(p); b = np.array([0, -1., -.45]); b = satuan(b - n_ * (b @ n_)); helai(p - n_ * .003, satuan(b + n_ * rg.uniform(.10, .22) + np.array([0, 0, rg.uniform(-.2, .2)])), n_, rg.uniform(.10, .15), .070, 1, .16)
# tirai bulu di lambung: berakar di badan, menutup pangkal paha saat kaki berayun
for r, (yr, L0) in enumerate(((1.085, .20), (1.125, .24), (1.170, .24))):
    for i in range(15):
        for sg in (-1, 1): z = lerp(-.36, .30, (i + .5 * (r % 2)) / 14.5) + rg.uniform(-.008, .008); p = di_kulit(Mb, (sg * .30, yr + rg.uniform(-.012, .012), z), -.004)[0]; n_ = Mb.normal(p[None], detail=False)[0]; b = np.array([0, -1., -.42]); b = satuan(b - n_ * (b @ n_) * .75); helai(p, satuan(b + n_ * (.10 + .05 * r)), n_, L0 * rg.uniform(.88, 1.10), .105, 1 if rg.random() < .6 else 2, .10, W=h.tb, nn=5)
# kerah putih di pangkal leher
c0, d0 = np.array([0, 1.372, .482]), satuan(np.array([0, .86, .51])); e0 = np.cross(d0, (1., 0, 0))
for r in range(3):
    for i in range(26):
        a = TAU * (i + .5 * r + rg.uniform(-.2, .2)) / 26; o = np.array([1., 0, 0]) * np.sin(a) + e0 * np.cos(a); p = di_kulit(Mk, c0 + d0 * (.022 - .013 * r) + o * .06, .002)[0]; n_ = Mk.normal(p[None], detail=False)[0]; helai(p + n_ * .003, satuan(-d0 + n_ * (.62 + .10 * r)), n_, rg.uniform(.046, .060), .040, 0, .34, nn=3)
# ---------------------------------------------------------------- paruh, mata, bulu mata, rambut halus kepala
bk = polos('#b98f7c', .42, 0, .09, .012, motif=((lambda P, i: .664 - P[:, 2] + .10 * np.abs(P[:, 0]), '#8f6a58'),))
h.paruh([((2.3270, .600), .0330, .0220, .0105), ((2.3215, .630), .0320, .0170, .0085, 2.3), ((2.3140, .662), .0275, .0120, .0070, 2.5), ((2.3075, .688), .0195, .0085, .0060, 2.4), ((2.3040, .702), .0105, .0055, .0045)], [((2.3145, .592), .0315, .0050, .0150), ((2.3105, .626), .0300, .0040, .0120, 2.3), ((2.3050, .658), .0250, .0032, .0090, 2.4), ((2.3000, .682), .0170, .0026, .0070, 2.3), ((2.2980, .694), .0090, .0020, .0050)], bk, bulat=(.010, .006), lubang=((.0125, 2.3330, .648), (.0042, .0040, .0130)), res=.0040, segitiga=(800, 560))
h.mata((.0372, 2.3545, .5560), .0200, (.93, .04, .36), iris='#5a3114', pupil='bulat', kelopak='#b48672', tutup=.25, bawah=.16, sklera='#24140c', besar_iris=1.22, tepi='#2a1712')
ec = np.array([.0372, 2.3545, .5560]); ar = satuan((.93, .04, .36)); sm = satuan(np.cross((0, 1, 0), ar)); up_ = np.cross(ar, sm); tm, am = [], []
for a in np.radians(np.linspace(24, 156, 15)): d = sm * np.cos(a) + up_ * np.sin(a); tm.append(ec + ar * .0096 + d * .0182); am.append(satuan(ar * .85 + d * .75 + up_ * .10))
jb = jumbai(np.array(tm), np.array(am), .021, .0021, '#120d0b', tebal=.4, n=4, lengkung=.75, jatuh=(0, 1, 0), seed=2, acak=.12, ujung=.15, bahan=bahan_serat('bulu_mata', 3, 5, .6, .2))
for q, sg in SISI.items(): j = jb if sg > 0 else cermin_bulu(jb); h.jala.append(j.kaku(h.r.idx['kelopak_atas_' + q]))
Ph, Nh = titik_acak(jk, 420, 9, pilih=lambda C, n: (C[:, 1] > 2.335) * (C[:, 2] < .585) * (n[:, 1] > .1) + .30 * (C[:, 1] > 1.95) * (C[:, 2] < .50) * (n[:, 2] < .2)); jr = jumbai(Ph, satuan_baris(Nh + (0, .05, -.95)), .015, .0013, '#83746a', tebal=.4, n=2, lengkung=.35, seed=4, acak=.45, ujung=.12, bahan=bahan_serat('rambut_halus', 3, 6, .8, .2)); W = np.zeros((len(jr.V), len(h.r.nama))); k_ = ss((jr.V[:, 1] - 2.27) / .05); W[:, h.r.idx['kepala']] = k_; W[:, h.r.idx['leher6']] = 1 - k_; jr.J, jr.W = empat(W); h.jala.append(jr)
# ---------------------------------------------------------------- tarsus bersisik, kaki berjari dua
def w_sisik(P, N, px, info): y = P[:, 1]; dp = ss((N[:, 2] - .35) / .25) * ss((.46 - y) / .05); w = campur(np.tile(lin('#c7998a'), (len(P), 1)), lin('#b65f4c'), dp * .85); g = np.abs((y / .026) % 1 - .5) * 2; w = w * (1 - .45 * dp * ss((g - .82) / .12))[:, None]; return campur(w, lin('#86685c'), .45 * ss((.05 - y) / .04))
sk = kat_sisik(w_sisik, .020, .58, .0014, .30); h.tarsus(.0275, *sk, atas=.16, segitiga=900)
T = h.pb[3]; h.njari = []; rj = .0275
for i, (a, L, k, x0) in enumerate(((-.05, .205, rj, -.006), (.50, .128, rj * .74, .020))):
    d = np.array([np.sin(a), 0, np.cos(a)]); c = np.array([T[0] + x0, k * 1.02, T[2] - .010]); p = [c + d * k * .5, c + d * L * .52 + (0, k * .10, 0), c + d * L * .90 - (0, k * .14, 0)]; nm = 'jari%d' % (i + 1); jari_ruas(h, nm, 'kaki_%s', p, k, sk[0], res=k * .34, segitiga=420, pangkal=.45, sk_uj=.80, tinggi=sk[1]); h.njari.append(nm); e = p[-1]
    kk_ = Medan().tambah(lorong([(tuple(e - d * k * .1 + (0, k * .28, 0)), k * .62, k * .42, k * .40), (tuple(e + d * k * .75 + (0, k * .10, 0)), k * .56, k * .36, k * .42), (tuple(e + d * k * (1.65 if i == 0 else 1.2) - (0, k * .32, 0)), k * .26, k * .18, k * .26)], (k * .3, k * .12))); h.keras(dari_medan(kk_, k * .16, 200), cat_tanduk('#4a3d36', None, sk=k, kasar=.4), nm + 'b_%s', dua=True, kepadatan=.8)
bt = Medan().tambah(elips((T[0] + .004, .0225, T[2] - .004), (.042, .0225, .050)), 0); bt.iris(kotak((T[0], .10, T[2]), (.4, .2, .4), .001), .004); j = dari_medan(bt, .008, 260)
for q, sg in SISI.items(): h.b.tambah(j if sg > 0 else cermin(j), sk[0], tulang='kaki_' + q, tinggi=sk[1])
h.jari_pose = lambda tutup=0., q=None: {nm + s_ + '_' + k: euler((v * tutup, 0, 0)) for k in (SISI if q is None else (q,)) for nm in h.njari for s_, v in (('a', .45), ('b', .70))}
h.rakit(1536, 1024, ukuran_orm=512)
print('helai badan', jm)
# ---------------------------------------------------------------- gerak
lm = lambda a: (lambda t, u, R, T: R.update({**h.sayap_pose(.016 + .006 * np.sin(TAU * 2 * u)), 'leher1': R['leher1'] @ rotx(a * np.sin(TAU * u)), 'leher3': R['leher3'] @ rotx(a * np.sin(TAU * u - 1)), 'leher5': R['leher5'] @ rotx(-a * 1.7 * np.sin(TAU * u - .5))}))
h.klip_diam(4., napas=.006, toleh=.55, angguk=.07, extra=lm(.030)); h.klip_jalan(1.35, .74, .170, naik=.016, goyang=.035, guling=.022, belakang=(.26, .85, .9), cengkeram=.7, maju_kepala=.100)
def lari(t, D=.70):
    u = t / D; c = np.cos(TAU * 2 * (u - .19)); R = {'badan': euler((.060 + .020 * np.sin(TAU * 2 * u), .035 * np.cos(TAU * u), .025 * np.sin(TAU * u))), 'dada': euler((-.02, -.03 * np.cos(TAU * u), -.02 * np.sin(TAU * u)))}; k = .030 * np.sin(TAU * 2 * u - .4)
    for i, n in enumerate(h.nl): R[n] = rotx((.16 if i == 0 else -.012) - k * (.5 if i < 2 else .12))
    R['kepala'] = rotx(-.15 + k * .9); R.update(h.sayap_pose(.16, (.06 + .05 * c, .05 * c, .05 * c))); R.update(h.ekor_pose(.35 + .06 * c, .22 + .05 * c)); sas = h.langkah(u, 'lari_dua', 1.02, .230, belakang=(.34, .90, 1.0))
    for kd, q in (('bk', 'kiri'), ('bn', 'kanan')): v = GAIT['lari_dua']; ph = (u + 1 - v[0][kd]) % 1.; a = 0 if ph < v[1] else np.sin(np.pi * (ph - v[1]) / (1 - v[1])); R.update(h.jari_pose(.8 * a, q))
    return h.berdiri(R, {'badan': np.array([0, -.030 - .034 * c, .02])}, sas)
h.tambah_klip('Lari', .70, lari)
ds = {'badan': .46, 'dada': .16, 'leher1': .70, 'leher2': .60, 'leher3': .44, 'leher4': .26, 'leher5': .02, 'leher6': -.20, 'kepala': -.98, 'T:badan': (0, -.06, -.05)}; pt_ = h.tunduk((2.3010, .702), .012, ds); tr = {n: (tuple(np.asarray(v) * .78) if np.ndim(v) else v * .78) for n, v in pt_.items()}
print('tunduk', pt_['leher1'] / ds['leher1'])
h.klip_kunci('Mematuk', 4.2, [(0, {}), (1.0, {**tr, 'mulut': .02}), (1.30, {**pt_, 'mulut': .20}), (1.48, {**pt_, 'mulut': .02}), (1.80, {**tr, 'leher4': tr['leher4'] - .06, 'mulut': .05}), (2.15, {**pt_, 'leher1': (pt_['leher1'], .12, 0), 'mulut': .20}), (2.33, {**pt_, 'leher1': (pt_['leher1'], .12, 0), 'mulut': .02}), (2.75, {**tr, 'mulut': .05}), (4.2, {})])
def bentang(t, D=5.):
    e = jendela(t, .15, 4.85, .95); g = jendela(t, 1.0, 4.1, .5); p = t * 1.6; c = np.cos(TAU * p); R = h.sayap_pose(e, (e * .34 + g * .20 * c, e * .10 + g * .14 * np.cos(TAU * (p - .10)), g * .16 * np.cos(TAU * (p - .18))), sapu=-.28 * e, putar_=-.85 * e, siku=.12 * g * (1 - c) / 2); R.update(h.ekor_pose(.10 + .75 * e, .45 * e)); yw = .22 * g * np.sin(TAU * t / 2.5)
    R['badan'] = euler((-.10 * e, .10 * g * np.sin(TAU * t / 2.5), .03 * g * np.sin(TAU * t / 2.5 + .6))); R['leher1'] = euler((-.10 * e, yw * .3, 0)); R['leher2'] = rotx(-.08 * e); R['leher4'] = euler((.10 * e, yw * .3, 0)); R['leher5'] = euler((.06 * e, yw * .2, 0)); R['kepala'] = euler((.16 * e, yw * .4, 0)); R = gab(R, h.kedipan(t, D)); return h.berdiri(R, {'badan': np.array([.014 * g * np.sin(TAU * t / 2.5), .004 * g * c, 0])})
h.tambah_klip('Membentangkan Sayap', 5., bentang); h.simpan('burung_unta')
