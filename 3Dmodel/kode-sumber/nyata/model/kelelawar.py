"""Kelelawar buah (kalong): bergelantung di ranting dengan sayap terlipat saat Diam; sayap berselaput dengan lima jari saat terbang. Klip: Diam, Terbang, Ekolokasi (lingkaran gelombang suara)."""
import sys; sys.path.insert(0, '..'); sys.path.insert(0, '.')
from mamalia import *
h = Mamalia('Kelelawar'); h.sigma = .010; Y = .50
h.tulang('badan', None, (0, .500, -.010)); h.tulang('dada', 'badan', (0, .504, .045)); h.tulang('leher1', 'dada', (0, .514, .092)); h.tulang('kepala', 'leher1', (0, .524, .128)); h.tulang('rahang', 'kepala', (0, .514, .158)); h.nl, h.ne = ['leher1'], []
S, E_, W_ = np.array([.040, .518, .062]), np.array([.142, .514, -.004]), np.array([.300, .518, .092]); JR = {'dua': [W_, (.372, .518, .104), (.440, .517, .096)], 'tiga': [W_, (.455, .518, .058), (.600, .516, -.008), (.745, .513, -.108)], 'empat': [W_, (.420, .517, -.012), (.512, .515, -.128), (.560, .512, -.248)], 'lima': [W_, (.358, .516, -.046), (.384, .514, -.142), (.388, .511, -.236)]}; JR = {k: [np.asarray(p, float) for p in v] for k, v in JR.items()}
h.pasang('lengan_atas_%s', 'dada', S); h.pasang('lengan_bawah_%s', 'lengan_atas_%s', E_); h.pasang('tangan_%s', 'lengan_bawah_%s', W_); h.pasang('ibu_jari_%s', 'tangan_%s', (.303, .522, .104))
for k, v in JR.items():
    p = 'tangan_%s'
    for i, q in enumerate(v[:-1]): n = 'jari_%s%d_%%s' % (k, i + 1); h.pasang(n, p, q); p = n
H, L_, A_ = np.array([.026, .495, -.075]), np.array([.048, .492, -.125]), np.array([.042, .490, -.180]); h.pasang('paha_%s', 'badan', H); h.pasang('betis_%s', 'paha_%s', L_); h.pasang('kaki_%s', 'betis_%s', A_)
h.tulang('selaput_dada', 'dada', (0, .504, .045)); h.tulang('selaput_badan', 'badan', (0, .500, -.010)); h.pasang('selaput_paha_%s', 'paha_%s', H); h.pasang('selaput_betis_%s', 'betis_%s', L_); h.pasang('telinga_%s', 'kepala', (.017, .551, .139)); h.tulang('sayap_lipat', 'dada', (0, .500, -.02)); h.tulang('ranting', None, (0, .80, 0)); [h.tulang('gelombang%d' % i, 'kepala', (0, .516, .222)) for i in (1, 2, 3)]
# badan
M = Medan(); tb = h.ruas_bobot(['badan', 'dada'], (0, .514, .092), .5); M.tambah(lorong([((.494, -.080), .030, .030, .031), ((.499, -.045), .043, .040, .043), ((.502, .008), .051, .046, .053), ((.507, .055), .053, .046, .054), ((.511, .088), .043, .040, .043)], (.024, .02)), .01, tb); M.tambah(lorong([((.512, .080), .040, .037, .040), ((.520, .112), .034, .033, .035), ((.526, .130), .030, .029, .030)], (.012, .01)), .016, 'leher1')
for q, sg in SISI.items():
    c = lambda p: np.asarray(p, float) * (sg, 1, 1); M.tambah(urat([c((.020, .510, .055)), c(S), c(lerp(S, E_, .45)), c(E_)], [.030, .021, .0135, .0072]), .018, h.ruas_bobot(['lengan_atas_' + q], c(E_))); M.tambah(urat([c((.012, .498, -.062)), c(H), c(L_), c(A_)], [.020, .0155, .0085, .0048]), .010, h.ruas_bobot(['paha_' + q, 'betis_' + q, 'kaki_' + q], c(A_ + (0, 0, -.02)), .35))
A = Moncong(h, M, [((.526, .118), .027, .026, .027), ((.533, .142), .0305, .0290, .0285), ((.531, .165), .0265, .0240, .0235), ((.526, .187), .0170, .0150, .0135), ((.522, .209), .0118, .0100, .0085, 2.2)], [((.513, .160), .0170, .0075, .0125), ((.5085, .185), .0115, .0042, .0085), ((.5075, .205), .0085, .0034, .0065)], .34, .012, bulat=(.012, .0050), bulat_b=(.007, .0045), bibir_a=[(.0065, .5135, .2085), (.0100, .5125, .197), (.0125, .5130, .183), (.0150, .5150, .168)], ra=(.0040, .0042, .0042, .0044), bibir_b=[(.0050, .5095, .203), (.0080, .5095, .191), (.0110, .5105, .178)], rb=.0028, rongga_a=((0, .5130, .194), (.0078, .0036, .018)), rongga_b=((0, .5130, .190), (.0066, .0030, .017)), rapat=.08)
A.hidung(M, (0, .5245, .2135), (.0068, .0052, .0048), (.0036, .5238, .2180), (.0018, .0014, .0022)); dua(lambda sg: M.kurang(elips((sg * .0200, .5345, .1735), (.0068, .0066, .0068), roty(sg * .7)), .002))
ck, em, htm = lin('#3b2519'), lin('#a86a2c'), lin('#1c1310')
def warna(P, N, px, info):
    x, y, z = P.T; n = len(P); v = fbm(P / .025, 3, 4); w = campur(np.tile(ck, (n, 1)) * (1 + .15 * v)[:, None], htm, .3); w = campur(w, em, ss((z - .045 + .010 * v) / .022) * ss((.128 - z + .008 * v) / .012) * ss((.062 - np.abs(x)) / .012)); w = campur(w, em * .8, ss((z - .115) / .01) * ss((.160 - z) / .02) * ss((y - .535) / .012) * .7); kk = ss((np.abs(x) - .085) / .03) + ss((-z - .115) / .02); w = campur(w, htm, np.clip(kk, 0, 1) * .9); return A.cat(P, N, dict(warna=w, kasar=np.full(n, .86), bulu=1 - .7 * np.clip(kk, 0, 1)), hidung='#1a1110', dalam='#8a4648')
cat, tg = kat_bulu(warna, sk=.0012, kontras=.55, panjang=7, relief=.0008, bercak=.12); h.kulit(M, .0030, 11000, cat, tg, halus_bobot=6, fokus=[((0, .525, .175), .07, 1.8)], sisa=.004)
pasang_telinga(h, (.0155, .549, .138), (.55, 1, -.05), .036, [(0, .017), (.3, .020), (.65, .014), (.9, .006), (1, .002)], [(0, 3.4), (.4, 2.2), (1, 1.)], (.5, 0, 1), .0016, '#2a1a13', '#6b4638', sk=.0014)
h.mata((.0163, .5345, .1700), .0066, (.72, .10, .69), iris='#7a431a', pupil='bulat', kelopak='#2a1a13', tutup=.34, bawah=.24, sklera='#1a0f0a', besar_iris=1.2); A.gigi(((.0050, .5140, .2055), .0052, .0011), [((.0016, .5140, .2075), .0022, .0007)], [], ((.0044, .5085, .2010), .0044, .0010), [((.0014, .5085, .2030), .0018, .0006)], [])
A.lidah([((.5095, .172), .0058, .0016, .002), ((.5105, .188), .0062, .0016, .002), ((.5100, .202), .0044, .0012, .0015)], bulat=(.002, .003))
# tulang sayap (lengan bawah, jari) dan cakar
kj = lambda P, N, px, info: dict(warna=np.tile(lin('#2b1c16'), (len(P), 1)) * (1 + .2 * fbm(P / .006, 3, 3))[:, None], kasar=np.full(len(P), .55), logam=np.zeros(len(P)))
def batang(T, r, nm, ujung):
    j = pipa(haluskan_jalur(T, 6) if len(T) > 2 else T, 1., 8, skala=np.linspace(r[0], r[1], (len(T) - 1) * 6 + 1 if len(T) > 2 else 2))
    for q, sg in SISI.items(): h.b.tambah(j if sg > 0 else cermin(j), kj, tulang=h.ruas_bobot([n % q for n in nm], np.asarray(ujung) * (sg, 1, 1), .2), kepadatan=.6)
batang([lerp(S, E_, .7), E_, lerp(E_, W_, .5) + (0, .002, 0), W_], (.0072, .0050), ['lengan_atas_%s', 'lengan_bawah_%s', 'tangan_%s'], W_ + (.02, 0, 0))
for k, v in JR.items(): batang(v, (.0040, .0011), ['jari_%s%d_%%s' % (k, i + 1) for i in range(len(v) - 1)], v[-1])
ck_ = cat_tanduk('#1b1412', None, sk=.003, kasar=.35); h.keras([duri([(.300, .519, .094), (.303, .524, .112), (.306, .523, .126)], .0036, .0022, 8, 4), duri([(.306, .524, .124), (.307, .522, .136), (.306, .513, .143)], .0024, .0003, 8, 4)], ck_, 'ibu_jari_%s', dua=True, kepadatan=.6); h.keras([duri([(.442, .517, .096), (.452, .516, .096), (.458, .512, .094)], .0014, .0002, 6, 3)], ck_, 'jari_dua2_%s', dua=True, kepadatan=.5)
h.keras([duri([A_ + (dx * .5, 0, -.004), A_ + (dx, -.001, -.018), A_ + (dx * 1.1, -.004, -.029), A_ + (dx * 1.1, -.016, -.034), A_ + (dx * 1.1, -.024, -.028)], .0026, .0004, 7, 4) for dx in (-.008, -.004, 0, .004, .008)], ck_, 'kaki_%s', dua=True, kepadatan=.6)
# selaput sayap
def kurva(T, n=40): Q = haluskan_jalur(np.asarray(T, float), 10); d = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(Q, axis=0), axis=1))]); return lambda s: np.stack([np.interp(s, d / d[-1], Q[:, k]) for k in range(3)], -1)
def cekung(a, b, pusat, c): return lambda t: lerp(a, b, t[..., None]) + (np.asarray(pusat) - lerp(a, b, t[..., None])) * (c * 4 * t * (1 - t))[..., None]
KV = {k: kurva(v) for k, v in JR.items()}; P_, F_ = [], []; o = 0
def lembar(kiri, kanan, depan, belakang, ns=12, nt=12):
    """Tambalan Coons: s dari depan (0) ke belakang (1), t dari kiri (0) ke kanan (1)."""
    global o
    s, t = np.meshgrid(np.linspace(0, 1, ns), np.linspace(0, 1, nt), indexing='ij'); a, b, c, d = kiri(s), kanan(s), depan(t), belakang(t); e = lambda p, q: (kiri if q == 0 else kanan)(np.array(float(p))); X = (1 - t)[..., None] * a + t[..., None] * b + (1 - s)[..., None] * c + s[..., None] * d - ((1 - s) * (1 - t))[..., None] * e(0, 0) - (s * (1 - t))[..., None] * e(1, 0) - ((1 - s) * t)[..., None] * e(0, 1) - (s * t)[..., None] * e(1, 1); r = np.arange((ns - 1) * nt).reshape(ns - 1, nt)[:, :-1].ravel(); P_.append(X.reshape(-1, 3)); F_.append(np.vstack([np.stack([r, r + 1, r + nt + 1], 1), np.stack([r, r + nt + 1, r + nt], 1)]) + o); o += ns * nt
titik = lambda p: (lambda t: np.broadcast_to(np.asarray(p, float), np.shape(t) + (3,)))
tr = lambda k: JR[k][-1]
lembar(KV['empat'], KV['tiga'], titik(W_), cekung(tr('empat'), tr('tiga'), W_, .16)); lembar(KV['lima'], KV['empat'], titik(W_), cekung(tr('lima'), tr('empat'), W_, .15)); lembar(KV['dua'], lambda s: KV['tiga'](s * .55), titik(W_), lambda t: lerp(tr('dua'), KV['tiga'](np.array(.55)), t[..., None]), 8, 6)
sisi_b = kurva([(.040, .512, .050), (.046, .502, .000), (.036, .496, -.055), (.046, .493, -.125), (.043, .491, -.178)]); lembar(sisi_b, KV['lima'], kurva([(.040, .512, .050), E_, W_]), cekung((.043, .491, -.178), tr('lima'), (.15, .51, .0), .22), 14, 16)
lembar(kurva([(.040, .520, .070), S, lerp(S, E_, .5), E_]), kurva([W_, W_ + (-.02, 0, -.012), lerp(E_, W_, .55), E_]), cekung((.040, .520, .070), W_, E_, .07), titik(E_), 8, 12)
V, F = np.vstack(P_), np.vstack(F_); V, F = bersihkan(V, F, 2e-5); N = normal_jala(V, F); m = N[:, 1] < 0; F = F if (N[:, 1] > 0).mean() > .5 else F[:, ::-1]; N = np.where(N[:, 1:2] < 0, -N, N); V = V + np.stack([0 * V[:, 0], .010 * np.sin(np.clip((V[:, 0] - .05) / .65, 0, 1) * np.pi) * 0, 0 * V[:, 0]], 1); tb_ = .0007; Vs = np.vstack([V + N * tb_, V - N * tb_]); Ns = np.vstack([N, -N]); Fs = np.vstack([F, F[:, ::-1] + len(V)]); sl = Jala(Vs, Fs, Ns, None)
def bobot_selaput(sg, q):
    ru = [('selaput_dada', (0, .505, .06), (0, .50, -.01)), ('selaput_badan', (0, .5, -.01), (0, .495, -.07)), ('lengan_atas_', S, E_), ('lengan_bawah_', E_, W_), ('selaput_paha_', H, L_), ('selaput_betis_', L_, A_)] + [('jari_%s%d_' % (k, i + 1), v[i], v[i + 1]) for k, v in JR.items() for i in range(len(v) - 1)]
    def f(V):
        Q = V * (sg, 1, 1); W = np.zeros((len(V), len(h.r.nama)))
        for n, a, b in ru: a, b = np.asarray(a, float), np.asarray(b, float); e = b - a; t = np.clip(((Q - a) @ e) / (e @ e), 0, 1); d = np.linalg.norm(Q - a - t[:, None] * e, axis=1); d = np.maximum(d - (.035 if n in ('selaput_dada', 'selaput_badan') else 0), 0); W[:, h.r.idx[n + q if n.endswith('_') else n]] += (d + .006) ** -3.
        return W / W.sum(1, keepdims=True)
    return f
def cat_sel(P, N, px, info): v = fbm(P / .03, 3, 4); q = P / (.022, .02, .034); g = 1 - np.minimum(np.abs(derau(q, 5)) * 3.2, 1); g2 = 1 - np.minimum(np.abs(derau(P / (.010, .02, .016), 9)) * 3, 1); w = np.tile(lin('#4a3029'), (len(P), 1)) * (1 + .15 * v)[:, None]; w = campur(w, lin('#7a4a3a'), np.clip(g ** 3 * .75 + g2 ** 4 * .25, 0, 1)); return dict(warna=w, kasar=np.full(len(P), .58), logam=np.zeros(len(P)))
for q, sg in SISI.items(): h.b.tambah(sl if sg > 0 else cermin(sl), cat_sel, tulang=bobot_selaput(sg, q), kepadatan=.55, tinggi=lambda P: .0006 * (1 - np.minimum(np.abs(derau(P / (.022, .02, .034), 5)) * 3.2, 1)))
# sayap terlipat membungkus badan
K = Medan(); K.tambah(lorong([((.504, .075), .057, .050, .057), ((.501, .035), .066, .056, .064), ((.498, -.030), .066, .055, .064), ((.494, -.095), .054, .046, .052), ((.491, -.150), .034, .030, .033)], (.012, .035)), .004); K.kurang(lorong([((.508, .100), .050, .043, .049), ((.504, .050), .050, .045, .050), ((.500, .010), .040, .040, .040)], (.02, .02)), .004)
for sg in (1, -1):
    for T, r in (([(.052, .515, .070), (.068, .500, .010), (.060, .492, -.070)], .0062), ([(.060, .492, -.070), (.070, .487, .010), (.052, .478, .088)], .0052), ([(.052, .478, .088), (.052, .462, .020), (.040, .458, -.060), (.018, .468, -.165)], .0036), ([(.050, .480, .086), (.034, .448, .020), (.026, .447, -.060), (.010, .468, -.160)], .0030), ([(.048, .480, .086), (.016, .441, .020), (.010, .444, -.050), (.004, .466, -.140)], .0028)): K.tambah(urat([np.array(p) * (sg, 1, 1) for p in T], [r] * len(T)), .005)
K.kurang(kapsul((0, .432, .10), (0, .446, -.12), .0016), .004); h.b.tambah(dari_medan(K, .0036, 3200), cat_sel, tulang='sayap_lipat', kepadatan=.8, tinggi=lambda P: .0007 * bukit(P / (.006, .006, .05), 2, 3)); h.keras([duri([(.052, .478, .086), (.056, .474, .102), (.057, .464, .110)], .0032, .0004, 8, 5)], ck_, 'sayap_lipat', dua=True, kepadatan=.6)
# ranting, daun, gelombang suara
rt = haluskan_jalur([(-.30, .812, .012), (-.14, .800, -.004), (0, .797, 0), (.15, .803, .006), (.32, .822, -.008)], 8); h.keras([pipa(rt, 1., 12, skala=np.interp(np.linspace(0, 1, len(rt)), [0, .3, .7, 1], [.0135, .0115, .0105, .0062])), pipa([(.16, .804, .006), (.20, .775, .03), (.235, .752, .045)], 1., 8, halus=5, skala=np.linspace(.006, .003, 11)), pipa([(-.17, .802, -.002), (-.215, .835, -.025)], .0045, 8)], kayu('#6b4d33', arah=0, skala=.35, kasar=.8), 'ranting')
def daun(p, arah, pj, lb): d = satuan(arah); s = satuan(np.cross((0, 1., 0), d)); u = np.cross(d, s); t = np.linspace(0, 1, 9); w = lb * np.sin(np.pi * t ** .8) ** .9; V, F = [], []; [V.extend([np.asarray(p) + d * pj * a - u * pj * .25 * a * a + s * b * k + u * abs(k) * b * .25 for k in (-1, 0, 1)]) for a, b in zip(t, w)]; V = np.array(V); r = np.arange(8) * 3; F = np.vstack([np.stack([r + k, r + k + 1, r + k + 4], 1) for k in (0, 1)] + [np.stack([r + k, r + k + 4, r + k + 3], 1) for k in (0, 1)]); N = normal_jala(V, F); return Jala(np.vstack([V + N * .0005, V - N * .0005]), np.vstack([F, F[:, ::-1] + 27]), np.vstack([N, -N]), None)
h.keras([daun((.235, .752, .045), (.5, -.6, .4), .085, .022), daun((.215, .765, .037), (.9, -.1, .5), .080, .021), daun((-.215, .835, -.025), (-.6, .5, .2), .085, .022), daun((.32, .822, -.008), (.9, .2, .2), .09, .023), daun((-.30, .812, .012), (-.9, -.1, .4), .09, .023)], polos('#4f7d3a', .55, 0, .16, .02, motif=((lambda P, i: np.abs(derau(P / .012, 3)) * .01 - .0006, '#7ba35c'),)), 'ranting'); h.rakit(1536, 1024, dua_sisi=True)
for i in (1, 2, 3): t = bubut([(.030 + .0022 * np.cos(a), .0022 * np.sin(a)) for a in np.linspace(0, TAU, 9)[:-1]], 36, (0, .516, .222), (0, 0, 1), 80, tutup=True); j = Jala(t.V, t.F, t.N, Bahan('gelombang', '#8fd3ff', .3, 0., pancar='#4aa8e8', tembus=.6)); h.jala.append(j.kaku(h.r.idx['gelombang%d' % i]))
NOL = np.diag([1e-3, 1e-3, 1e-3, 1.]); OPEN = [n for n in h.r.nama if n.startswith(('lengan_atas',))]
def tampil(W, terbang, gl=None):
    W = dict(W); hd = ['sayap_lipat', 'ranting'] if terbang else [n for n in h.r.nama if n.startswith(('lengan_', 'tangan_', 'jari_', 'ibu_jari', 'selaput'))]
    for n in hd: W[n] = W[n] @ NOL
    if not terbang:
        for n in hd: W[n] = W['dada'] @ NOL
    for i in (1, 2, 3): k = 1e-3 if gl is None else gl[i - 1][0]; dz = 0 if gl is None else gl[i - 1][1]; L = np.diag([k, k, max(k * .7, 1e-3), 1.]); L[2, 3] = dz; W['gelombang%d' % i] = W['gelombang%d' % i] @ L
    return W
def diam(t):
    u = t / 4.; g = np.sin(TAU * u); R = {'badan': roty(np.pi + .22 * np.sin(TAU * u + .5)) @ rotx(np.pi / 2 + .035 * g), 'leher1': euler((.38 + .05 * g, .20 * np.sin(TAU * u + 1), 0)), 'kepala': euler((.86 + .06 * np.sin(TAU * u + .8), .30 * np.sin(TAU * u + 1.2), .05 * g)), 'dada': rotx(-.02 * np.sin(TAU * 2 * u)), 'telinga_kiri': euler((0, .3 * jendela(u, .2, .35, .05), 0)), 'telinga_kanan': euler((0, -.3 * jendela(u, .55, .7, .05), 0))}
    for q, sg in SISI.items(): R['paha_' + q] = euler((.04, sg * .12, 0)); R['betis_' + q] = euler((-.05, sg * -.10, 0)); R['kaki_' + q] = np.eye(3)
    R = gab(R, h.kedipan(t, 4.), h.mulut(0)); W = h.fk(R, {}); c = (W['kaki_kiri'] @ np.array([0, -.012, -.031, 1]) + W['kaki_kanan'] @ np.array([0, -.012, -.031, 1]))[:3] / 2; return tampil(h.fk(R, {'badan': np.array([0, .7975, 0]) - c}), False)
def kepak(p, kuat=1.):
    """Fase kepakan p (0..1): turun merentang, naik menekuk."""
    a = np.cos(TAU * p); naik_ = np.clip(-np.sin(TAU * p), 0, 1) * -1; f = ss((np.sin(TAU * p + np.pi) + .15) / 1.0); R = {}
    for q, sg in SISI.items():
        R['lengan_atas_' + q] = euler((.10 * np.sin(TAU * p), sg * (.30 * f), sg * (.62 * a * kuat + .08))); R['lengan_bawah_' + q] = euler((0, sg * (-.55 * f), sg * (.22 * np.cos(TAU * (p - .06)) * kuat))); R['tangan_' + q] = euler((0, sg * (.50 * f), sg * (.26 * np.cos(TAU * (p - .12)) * kuat)))
        for i, k in enumerate(('dua', 'tiga', 'empat', 'lima')):
            for j in range(len(JR[k]) - 1): R['jari_%s%d_%s' % (k, j + 1, q)] = euler((0, sg * (.10 * (2 - i) * f if j == 0 else 0), sg * (.10 + .05 * j) * np.cos(TAU * (p - .20 - .05 * j)) * kuat))
        R['paha_' + q] = euler((-.12 - .08 * np.sin(TAU * p), sg * .10, 0)); R['kaki_' + q] = rotx(-.2)
    return R
def terbang(t, D=.8, n=2, gl=None, toleh=0., mul=0.):
    p = n * t / D; R = kepak(p); a = np.cos(TAU * (p - .25)); R.update({'badan': rotx(-.20 + .05 * a), 'dada': rotx(-.03 * a), 'leher1': euler((.10, toleh * .5, 0)), 'kepala': euler((.12 - .04 * a, toleh * .5, 0))}); R = gab(R, h.mulut(mul)); return tampil(h.fk(R, {'badan': np.array([0, .045 + .022 * np.cos(TAU * (p + .30)), .01 * np.sin(TAU * p)])}), True, gl)
h.tambah_klip('Diam', 4., diam); h.tambah_klip('Terbang', .8, terbang)
def eko(t):
    e = jendela(t, .3, 4.7, .3); G = []
    for i in range(3): u = ((t - .5) / 1.2 - i / 3.) % 1.; hid = e * ss(u / .08) * ss((1 - u) / .18); G.append((max(hid * (.35 + 3.4 * u), 1e-3), .02 + .62 * u))
    return terbang(t, 5., 12, G, .35 * np.sin(TAU * t / 5.), .75 * e * (.5 + .5 * np.sin(TAU * 5 * t)))
h.tambah_klip('Ekolokasi', 5., eko); h.simpan('kelelawar')
