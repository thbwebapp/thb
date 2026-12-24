"""Orangutan jantan: rambut merah panjang, bantalan pipi, tangan dan kaki berjari beruas. Klip: Diam, Jalan, Melambai."""
import sys; sys.path.insert(0, '..'); sys.path.insert(0, '.')
from mamalia import *
h = Mamalia('Orangutan'); h.sigma = .028
D = [(.225, .800, .190), (.318, .455, .215), (.288, .105, .320), (.285, .050, .405), (.285, .030, .450)]; B = [(.110, .560, -.290), (.240, .375, -.130), (.172, .080, -.320), (.172, .035, -.215), (.172, .020, -.160)]
h.tulang('pinggul', None, (0, .585, -.29)); h.tulang('punggung', 'pinggul', (0, .660, -.09)); h.tulang('dada', 'punggung', (0, .740, .10)); h.nl = h.deret('leher', 'dada', [(0, .850, .245)]); h.tulang('kepala', 'leher1', (0, .935, .335)); h.tulang('rahang', 'kepala', (0, .895, .385)); h.ne = []; h.pasang('bahu_%s', 'dada', (.150, .850, .150)); h.kaki4(D, B, nama_depan=('lengan_atas_%s', 'lengan_bawah_%s', 'tangan_%s', 'buku_jari_%s'), nama_belakang=('paha_%s', 'betis_%s', 'kaki_%s', 'buku_kaki_%s')); h.tb = h.ruas_bobot(['pinggul', 'punggung', 'dada'], (0, .850, .245), .5); h.tl_ = h.ruas_bobot(['leher1'], (0, .935, .335), .5)
M = Medan(); h.tubuh(M, [((.575, -.330), .175, .165, .160), ((.605, -.240), .205, .190, .195), ((.660, -.070), .228, .205, .230, 2.1), ((.735, .095), .238, .215, .220, 2.1), ((.800, .205), .205, .190, .200)], [((.800, .150), .175, .175, .150), ((.870, .250), .140, .135, .140), ((.915, .310), .118, .115, .120)],
    [((.205, .820, .180), .090, .115, .110), ((.258, .690, .195), .078, .080, .082), ((.295, .560, .205), .064, .062, .064), ((.316, .460, .212), .057, .054, .057), ((.312, .350, .245), .056, .058, .058), ((.300, .220, .285), .043, .044, .044), ((.290, .125, .315), .034, .032, .032), ((.287, .080, .350), .037, .026, .026), ((.285, .055, .395), .042, .022, .023)],
    [((.120, .560, -.300), .115, .150, .135), ((.185, .475, -.215), .095, .110, .110), ((.232, .385, -.165), .070, .076, .080), ((.222, .270, -.205), .056, .058, .062), ((.192, .155, -.275), .041, .042, .046), ((.176, .090, -.310), .038, .036, .042), ((.173, .055, -.270), .040, .028, .030), ((.172, .042, -.215), .042, .023, .025)],
    k_badan=.04, k_leher=.08, k_kaki=.055, bulat=(.130, .110), bulat_kaki=(.05, .018), lebar_sendi=.34, otot=[((.150, .850, .150), (.105, .100, .105), None, .06, 'bahu_%s')])
A = Moncong(h, M, [((.965, .275), .085, .085, .090), ((.995, .340), .102, .102, .115), ((.972, .400), .094, .092, .100), ((.922, .450), .070, .060, .072), ((.890, .500), .064, .046, .050, 2.2), ((.880, .530), .057, .037, .040, 2.2)], [((.888, .385), .066, .034, .048), ((.856, .440), .061, .024, .038), ((.843, .486), .055, .020, .034, 2.2), ((.840, .512), .047, .017, .030, 2.2)], .26, .05, bulat=(.045, .022), bulat_b=(.03, .020),
    bibir_a=[(.012, .853, .546), (.034, .852, .533), (.050, .855, .500), (.057, .862, .450)], ra=(.0125, .0125, .0120, .0110), bibir_b=[(.010, .840, .532), (.030, .840, .520), (.045, .844, .488), (.053, .853, .445)], rb=.0100, rongga_a=((0, .854, .490), (.038, .012, .046)), rongga_b=((0, .853, .480), (.036, .012, .044)), rapat=.06)
dua(lambda sg: (M.tambah(elips((sg * .066, .925, .405), (.040, .058, .050)), .035, 'kepala'), M.tambah(elips((sg * .032, .998, .440), (.034, .012, .020)), .016, 'kepala'), M.tambah(elips((sg * .0115, .906, .530), (.0125, .0085, .0110)), .010, 'kepala')))
ZM = depan_kulit(M, .031, .972, .30, .60); dua(lambda sg: (M.kurang(elips((sg * .0315, .9715, ZM + .001), (.0140, .0100, .012)), .004), M.kurang(elips((sg * .0090, .901, .5420), (.0052, .0038, .0060), rotz(sg * .5)), .002)))
org, tua, klt = lin('#8e4320'), lin('#552410'), lin('#5b4840')
def muka(P):
    """Topeng kulit wajah tanpa rambut."""
    x, y, z = np.abs(P[:, 0]), P[:, 1], P[:, 2]; a = np.hypot(x / .062, (y - .955) / .048); b = np.hypot(x / .068, (y - .885) / .050); return np.maximum(ss((1.10 - a) / .2), ss((1.14 - b) / .2)) * ss((z - .395) / .03)
def warna(P, N, px, info):
    x, y, z = P.T; n = len(P); v = fbm(P / .09, 3, 4); w = campur(np.tile(org, (n, 1)) * (1 + .15 * v)[:, None], tua, np.clip(.35 + .4 * v, 0, .7) * .6); m = muka(P); t = np.maximum(ss((.085 - y) / .02), 0); dd = ss((N[:, 2] - .35) / .3) * ss((.80 - y) / .05) * ss((y - .52) / .05) * ss((.13 - np.abs(x)) / .04) * (z < .34) * (z > .05) * .6; k = np.maximum.reduce([m, t, dd]); kl = np.tile(klt, (n, 1)) * (1 + .12 * fbm(P / .02, 3, 7))[:, None]; Q = P * np.where(x[:, None] < 0, [[-1, 1, 1]], [[1, 1, 1]]); d = np.linalg.norm((Q - (.0315, .9715, ZM)) * (1, 1.1, 1), axis=1); kl = campur(kl, lin('#a07a68'), np.clip(1 - np.abs(d - .021) / .008, 0, 1) * .8); kl = campur(kl, lin('#8d6a5c'), ss((.045 - np.abs(y - .866)) / .02) * (z > .44) * .75); w = campur(w, kl, k); e = np.linalg.norm((Q - (.0095, .900, .541)), axis=1); w = campur(w, lin('#140d0b'), ss((.0075 - e) / .003) * .9); return A.cat(P, N, dict(warna=w, kasar=np.where(k > .5, .62, .85), bulu=1 - k), dalam='#8f5a58', bibir='#5d453d', tebal_bibir=.3)
cat, tg = kat_bulu(warna, sk=.0034, kontras=.55, kaki=lambda P: ss((np.abs(P[:, 0]) - .12) / .06), panjang=9, relief=.0020, bercak=.14); h.kulit(M, .0074, 16000, cat, tg, halus_bobot=9, fokus=[((0, .93, .43), .22, 2.2)], sisa=.004)
kj = lambda P, N, px, info: dict(warna=np.tile(klt, (len(P), 1)) * (1 + .16 * fbm(P / .006, 3, 3))[:, None], kasar=np.full(len(P), .62), logam=np.zeros(len(P))); kk = dict(cat=cat_tanduk('#2a211d', None, sk=.004, kasar=.4)); JR = []
for i, (dx, L) in enumerate(((-.030, .92), (-.010, 1.05), (.011, 1.02), (.031, .86))):
    a = np.array([.285 + dx, .046, .425 - abs(dx - .001) * .25]); T = [a, a + np.array([dx * .12, .004, .052 * L]), a + np.array([dx * .16, -.008, .088 * L]), a + np.array([dx * .18, -.024, .110 * L])]; JR.append(jari_ruas(h, 'jari%d' % (i + 1), 'tangan_%s', T, .0128, kj, kk))
JR.append(jari_ruas(h, 'jempol', 'tangan_%s', [(.254, .052, .352), (.232, .044, .382), (.222, .032, .404)], .0110, kj, kk)); JK = []
for i, (dx, L) in enumerate(((-.026, .95), (-.008, 1.05), (.010, 1.0), (.028, .84))):
    a = np.array([.172 + dx, .034, -.190 - abs(dx - .001) * .25]); T = [a, a + np.array([dx * .12, .004, .044 * L]), a + np.array([dx * .16, -.016, .080 * L])]; JK.append(jari_ruas(h, 'jarikaki%d' % (i + 1), 'kaki_%s', T, .0118, kj, kk, segitiga=240))
JK.append(jari_ruas(h, 'jempolkaki', 'kaki_%s', [(.140, .040, -.262), (.112, .036, -.232), (.098, .022, -.212)], .0118, kj, kk, segitiga=240))
pasang = telinga((.098, .975, .335), (.118, 1.002, .325), [(0, .020), (.4, .028), (.8, .022), (1, .008)], [(0, 2.), (1, 1.2)], (.3, 0, 1), .004); h.keras(pasang[0], kj, 'kepala', dua=True, kepadatan=.7); h.keras(pasang[1], kj, 'kepala', dua=True, kepadatan=.7)
h.mata((.0308, .9715, ZM - .0095), .0122, (.14, .02, .99), iris='#5a3014', kelopak='#9a7566', tutup=.40, bawah=.28, sklera='#2a1a12', besar_iris=1.1, tepi='#2a1c17'); A.gigi(((.0190, .859, .524), .016, .0040), [((x, .860, .531), .010, .0042) for x in (.0045, .0130)], [((.030, .858, z), .008, .0045) for z in (.505, .485)], ((.0175, .840, .508), .014, .0038), [((x, .840, .515), .009, .0036) for x in (.004, .0115)], [((.028, .842, z), .007, .0042) for z in (.492, .472)])
h.rakit(1536, 1024)
# rambut panjang: contoh titik pada kulit, helai jatuh mengikuti gravitasi
rg = np.random.default_rng(7); K = h.kulit_[0]; A3 = np.linalg.norm(np.cross(K.V[K.F[:, 1]] - K.V[K.F[:, 0]], K.V[K.F[:, 2]] - K.V[K.F[:, 0]]), axis=1); f = K.F[rg.choice(len(A3), 9000, p=A3 / A3.sum())]; b = rg.dirichlet((1, 1, 1), 9000); P = np.einsum('nk,nkd->nd', b, K.V[f]); N = satuan_baris(np.einsum('nk,nkd->nd', b, K.N[f])); mk = muka(P) < .05; ok = mk & (P[:, 1] > .13) & ~((np.abs(P[:, 0]) < .12) & (N[:, 1] < -.3) & (P[:, 2] < .3)) & ~((P[:, 2] > .40) & (P[:, 1] > .80) & (np.abs(P[:, 0]) < .055) & (P[:, 1] > .865)); P, N = P[ok], N[ok]; pil = []; tr = np.zeros((0, 3))
for i in range(len(P)):                                                      # jarak antarhelai merata
    if len(tr) == 0 or np.min(((tr - P[i]) ** 2).sum(1)) > (.049 if P[i, 1] > .3 else .040) ** 2: pil.append(i); tr = np.vstack([tr, P[i]])
P, N = P[pil], N[pil]; lg = np.abs(P[:, 0]) > .20; L = np.where(lg & (P[:, 2] > -.05), .155, .115) * rg.uniform(.8, 1.2, len(P)); L = np.where(P[:, 1] > .93, .075, L); L = np.where((P[:, 1] < .32), .075, L); L = np.where((P[:, 2] > .36) & (P[:, 1] < .87) & (np.abs(P[:, 0]) < .09), .085, L); arah = N * .75 + np.where((lg & (P[:, 1] < .5))[:, None], [[.3, -.6, -.45]], np.where((P[:, 1] > .93)[:, None], [[0, .1, -.8]], [[0, -.5, -.55]])); w = np.array([lerp(org, tua, rg.uniform(0, .75)) for _ in P])
j = jumbai(P - N * .004, arah, L, .041, w, n=3, lengkung=.85, seed=8, acak=.22, warna2=w * 1.35, profil=([0, .25, .65, 1], [.8, 1, .75, .08])); W = h.bobot_medan(K.medan, np.repeat(P, len(j.V) // len(P), 0), .03); j.J, j.W = empat(W); h.jala.append(j); print('helai', len(P))
def jari(a, b=None, c=None, q='semua', nama=JR):
    b = a if b is None else b; c = b if c is None else c; R = {}
    for k in (SISI if q == 'semua' else (q,)):
        for nm in nama[:4]: R.update({n % k: rotx(v) for n, v in zip(nm, (a, b, c))})
        R.update({nama[4][0] % k: euler((a * .5, 0, 0)), nama[4][1] % k: euler((b * .5, 0, 0))})
    return R
kepal = jari(.30, .55, .45)
def diam(t, u, R, T): R.update(gab(jari(.30 + .05 * np.sin(TAU * u), .50 + .08 * np.sin(TAU * u + .6), .40), jari(.12, .35, nama=JK)))
h.klip_diam(4., napas=.006, toleh=.22, kepala=(.03, .05), extra=diam)
h.klip_jalan(1.5, .44, .060, naik=.010, goyang=.05, angguk=.06, depan=(0, .55, 0), belakang=(0, .45, .1), tapak=True, tumit=.45, guling=.05, extra=lambda t, u, R, T: R.update(gab({**jari(.38, .60, .45), **jari(.10, .35, nama=JK)})))
# melambai: duduk, tangan kanan terangkat, jari terbuka
ds = {'pinggul': -.72, 'punggung': .10, 'dada': .16, 'leher1': .22, 'kepala': .32}
def lambai(t):
    e = jendela(t, .15, 4.85, .85); w = jendela(t, 1.2, 4.0, .4); s = np.sin(TAU * 1.25 * t); T = {'pinggul': np.array([0, -.265, .02]) * e}; R = {n: rotx(v * e) for n, v in ds.items()}; R['kepala'] = R['kepala'] @ euler((0, -.12 * e, .06 * w * np.sin(TAU * .6 * t))); R['dada'] = R['dada'] @ euler((0, 0, .05 * e))
    R.update({'lengan_atas_kanan': euler((-1.05 * e, -.15 * e, -.95 * e - .10 * w * s)), 'lengan_bawah_kanan': euler((-1.35 * e, 0, (.10 + .30 * s) * w)), 'tangan_kanan': euler((-.10 * e, .55 * e, .22 * w * np.sin(TAU * 1.25 * t - .7)))}); R = gab(R, h.kedipan(t, 5.), jari(.30 * (1 - e) - .02 * e + .06 * w * s, .50 * (1 - e) + .10 * e, .40 * (1 - e) + .06 * e, 'kanan'), jari(.30, .50, .40, 'kiri'), jari(.12, .35, nama=JK), h.mulut(.55 * w))
    return h.berdiri(R, T, {'bk': (.19 * e, 0, -.10 * e, 0), 'bn': (.19 * e, 0, -.10 * e, 0), 'dk': (-.10 * e, 0, 0, 0)}, lepas=('dn',)) if e > .02 else h.berdiri(gab(R), T)
def lambai2(t):                                                           # peralihan halus dari pose berdiri (IK) ke tangan terangkat
    W = lambai(t); e = jendela(t, .15, 4.85, .85)
    if e >= .999 or e <= .02: return W
    R, T = {}, {'pinggul': np.array([0, -.265, .02]) * e}; R = {n: rotx(v * e) for n, v in ds.items()}; Wa = h.berdiri(R, T, {'bk': (.19 * e, 0, -.10 * e, 0), 'bn': (.19 * e, 0, -.10 * e, 0), 'dk': (-.10 * e, 0, 0, 0), 'dn': (0, 0, 0, 0)}); k = ss(e / .6); Rl = {}
    for n in h.r.nama: p = h.r.induk[n]; a = W[n][:3, :3] if p is None else W[p][:3, :3].T @ W[n][:3, :3]; b = Wa[n][:3, :3] if p is None else Wa[p][:3, :3].T @ Wa[n][:3, :3]; Rl[n] = slerp(b, a, k) if n in ('lengan_atas_kanan', 'lengan_bawah_kanan', 'tangan_kanan', 'buku_jari_kanan') else a
    return h.fk(Rl, T)
h.tambah_klip('Melambai', 5., lambai2); h.simpan('orangutan')
