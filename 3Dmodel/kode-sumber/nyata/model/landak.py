"""Landak Jawa: badan gempal berambut kasar cokelat tua, moncong tumpul, kumis panjang, telinga bundar kecil, gigi seri jingga, duri panjang belang hitam-putih di punggung dan pinggul,
duri pendek berujung putih di bahu dan lambung, duri tabung di ujung ekor. Duri terbagi menjadi puluhan rumpun bertulang sehingga benar-benar dapat tegak. Klip: Diam, Jalan, Menegakkan Duri, Makan."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mamalia import *; from inti import slerp, dari_ke
h = Mamalia('Landak'); h.sigma = .009; rg = np.random.default_rng(21)
D = [(.050, .125, .118), (.061, .080, .078), (.055, .032, .104), (.055, .010, .126), (.055, .0055, .152)]; B = [(.048, .130, -.140), (.070, .088, -.092), (.060, .034, -.158), (.060, .011, -.118), (.060, .0055, -.082)]
h.rangka_std((.152, -.145), (.166, -.03), (.158, .070), [(.152, .125), (.154, .168)], (.160, .200), (.140, .222), [(.140, -.232), (.128, -.262)], (.042, .168, .112), D, B, (.038, .196, .206))
M = Medan(); h.tubuh(M, [((.146, -.200), .078, .080, .078), ((.156, -.145), .104, .100, .098), ((.160, -.045), .114, .105, .108), ((.154, .045), .102, .094, .098), ((.150, .105), .082, .078, .082)], [((.150, .095), .080, .077, .080), ((.153, .155), .069, .067, .070), ((.158, .195), .056, .055, .056)],
    [((.050, .128, .110), .032, .050, .046), ((.062, .098, .088), .029, .036, .036), ((.061, .070, .084), .021, .024, .026), ((.057, .046, .096), .0165, .017, .018), ((.055, .026, .108), .0155, .014, .015), ((.055, .015, .122), .0165, .011, .011)],
    [((.048, .130, -.145), .044, .062, .058), ((.066, .102, -.120), .042, .050, .050), ((.070, .074, -.116), .028, .033, .036), ((.064, .046, -.142), .0185, .020, .022), ((.060, .026, -.150), .0165, .015, .018), ((.060, .017, -.128), .0175, .011, .012)],
    k_badan=.018, k_leher=.030, k_kaki=.022, bulat=(.062, .040), bulat_kaki=(.010, .005), lebar_sendi=.36)
h.tapak(M, 'd', .040, .032, r=.0054, tinggi=.021, k=.0035, n=4, cakar=(.0135, .0024), warna_cakar='#3a2d24'); h.tapak(M, 'b', .042, .034, r=.0052, tinggi=.021, k=.0035, n=5, cakar=(.0120, .0022), warna_cakar='#3a2d24')
A = Moncong(h, M, [((.158, .188), .046, .044, .044), ((.164, .222), .0525, .048, .046), ((.162, .258), .0470, .043, .038), ((.153, .290), .0380, .039, .026, 2.2), ((.147, .315), .0330, .034, .020, 2.3), ((.143, .335), .0275, .027, .016, 2.3)], [((.134, .225), .032, .014, .022), ((.124, .262), .026, .010, .018), ((.1195, .292), .021, .008, .014), ((.118, .312), .016, .0065, .011)], .30, .013, bulat=(.022, .012), bulat_b=(.012, .008),
    bibir_a=[(.012, .1285, .336), (.0185, .1255, .318), (.0240, .1240, .292), (.0285, .1265, .268), (.0320, .1330, .246)], ra=(.0085, .0092, .0086, .0080, .0080), bibir_b=[(.0085, .1180, .315), (.0150, .1180, .292), (.0215, .1205, .264), (.0270, .1270, .242)], rb=.0052, rongga_a=((0, .1255, .302), (.0140, .0072, .036)), rongga_b=((0, .1245, .290), (.0125, .0064, .034)), rapat=.06, kr=.005)
dua(lambda sg: (M.tambah(elips((sg * .036, .150, .240), (.018, .026, .028)), .012, 'kepala'), M.tambah(elips((sg * .0325, .186, .262), (.012, .0065, .013), rotx(.30)), .007, 'kepala')))
A.hidung(M, (0, .1555, .3495), (.0180, .0125, .0095), (.0080, .1535, .3585), (.0038, .0028, .0036), k=.005); A.soket(M, (.0415, .1785, .2645), (.0076, .0064, .0070), roty(.9), .002); M.kurang(kapsul((0, .1430, .3600), (0, .1270, .3500), .0009), .0015)
ck, gl, kr_, pc = lin('#3d2e24'), lin('#1f1712'), lin('#b9a58a'), lin('#8b7a6a')
def warna(P, N, px, info):
    x, y, z = P.T; n = len(P); v = fbm(P / .035, 3, 4); w = campur(np.tile(ck, (n, 1)), gl, np.clip(.45 + 1.1 * v, 0, 1)) * (1 + .10 * v)[:, None]; w = campur(w, lin('#5a4738'), ss((z - .20) / .05) * .55); mc = ss((z - .318 + .012 * v) / .022); w = campur(w, pc, .75 * mc); kl = ss((.016 - np.abs(np.hypot(z - .150, 0) - .0 - .30 * (.105 - y))) / .010) * ss((.128 - y) / .02) * (y > .06) * (z > .05); w = campur(w, kr_, .22 * kl); w = campur(w, gl * .8, ss((.035 - y) / .012) * .7); bt = ss((-N[:, 1] - .72) / .15) * (y < .010); w = campur(w, lin('#6a5548'), bt); r = A.cat(P, N, dict(warna=w, kasar=np.full(n, .84), bulu=1 - bt), hidung='#54423a', dalam='#9a565a', bibir='#33241c'); r['kasar'] = np.where(z > .338, np.maximum(r['kasar'], .56), r['kasar']); return r
cat, tg = kat_bulu(warna, sk=.0015, kontras=.60, kaki=lambda P: ss((.075 - P[:, 1]) / .02), panjang=10, relief=.0009, bercak=.14); jk = h.kulit(M, .0032, 11500, cat, tg, halus_bobot=8, fokus=[((0, .158, .275), .11, 2.0)], sisa=.004)
pasang_telinga(h, (.0375, .1930, .2040), (.62, 1, -.35), .031, [(0, .020), (.25, .031), (.55, .034), (.82, .025), (1, .008)], [(0, 3.4), (.3, 2.2), (.7, 1.5), (1, 1.)], (.35, 0, 1), .0024, '#3a2c23', '#7d6152', lentik=.04, sk=.0014)
h.mata((.0385, .1775, .2630), .0076, (.86, .18, .47), iris='#120b07', pupil='penuh', kelopak='#33261d', tutup=.30, bawah=.24, sklera='#120b07', besar_iris=1.3)
h.keras([ubah(balok((.0048, .0125, .0030), .0012, 2), rotx(-.10), (sx, .1225, .3335)) for sx in (-.0027, .0027)], polos('#d98a3a', .30, 0, .10, .004), 'kepala', kepadatan=1.); h.keras([ubah(balok((.0040, .0125, .0028), .0010, 2), A.J.R @ rotx(.12), A.J((sx, .1245, .3120))) for sx in (-.0023, .0023)], polos('#d98a3a', .30, 0, .10, .004), 'rahang', kepadatan=1.)
T_ = [(.0205 + .0030 * (i % 4), .1400 + .0060 * (i // 4 - 1), .3380 - .0065 * (i % 4)) for i in range(12)]; A_ = [(1, .30 * (i // 4 - 1) + .15, .30 - .22 * (i % 4)) for i in range(12)]
dua(lambda sg: h.jala.append(kumis(np.array(T_) * (sg, 1, 1), np.array(A_) * (sg, 1, 1), .098, '#1d1512', .0009, seed=3).kaku(h.r.idx['kepala'])))
# ---------------------------------------------------------------- duri: satu tekstur belang bersama, tabung lancip, terbagi rumpun bertulang
def tekstur_duri():
    y = (np.arange(512) + .5) / 512; k = np.interp(y, [0, .10, .30, .36, .60, .66, .74, .80, 1], [0, 0, 0, 1, 1, .15, 1, 0, 0]); a, b = lin('#efe6d3'), lin('#1c130e'); c = a * (1 - k[:, None]) + b * k[:, None]; c = np.repeat(c[:, None], 32, 1); g = fbm(np.stack([np.tile(np.arange(32) / 3., 512), np.repeat(y * 30, 32), np.zeros(512 * 32)], 1), 3, 4).reshape(512, 32, 1); return jpeg(ke_srgb(np.clip(c * (1 + .16 * g), 0, 1)), 88, 0)
bd = Bahan('duri', '#ffffff', .42, 0., t_warna=tekstur_duri())
def satu_duri(p, d, L, r, turun=.10, v0=0., sisi=5, tint=1.):
    """Duri tabung: menebal sedikit di tengah, meruncing di ujung, melengkung turun halus. v0 = awal belang (0 = putih-hitam-putih, .4 = gelap berujung putih)."""
    t = np.array([0, .30, .74, 1.]); sk = np.array([.75, 1., .70, .02]) * r; J = p + np.outer(t, d) * L + np.outer(t ** 2, (0, -1., 0)) * turun * L; j = sapu(J, lingkaran(1., sisi), skala=sk, tajam=80, ujung=False); n = len(t); u = np.tile(np.arange(sisi) / sisi, n); v = np.repeat(v0 + (1 - v0) * t, sisi); return Jala(j.V, j.F, j.N, bd, np.stack([u, v], 1), C=np.tile(np.clip(np.asarray(tint) * np.ones(3), 0, 1), (len(j.V), 1)))
RP = []; back = np.array([0, .10, -1.]); W0 = h.r.pos
def kulit_di(z, a):
    """Titik permukaan badan pada penampang z dan sudut a dari puncak punggung (+ = kiri)."""
    c = np.array([0, .150, z]); d = np.array([np.sin(a), np.cos(a), 0]); t = np.linspace(.03, .17, 80); P = c + t[:, None] * d; f = M.nilai(P, detail=False); i = int(np.argmax(f > 0)); return P[i], M.normal(P[i][None], 3e-3, detail=False)[0]
zz = [.095, .060, .025, -.010, -.045, -.080, -.115, -.150, -.185, -.215]
for iz, z in enumerate(zz):
    na = [5, 7, 9, 9, 11, 11, 11, 11, 9, 7][iz]; am = np.radians([62, 78, 90, 100, 106, 108, 108, 106, 102, 96][iz])
    for ia, a in enumerate(np.linspace(-am, am, na)):
        p, n = kulit_di(z, a); tl = 'dada' if z > .04 else 'punggung' if z > -.09 else 'pinggul'; nm = 'duri_%d_%d' % (iz + 1, ia + 1); h.tulang(nm, tl, p); e0 = np.radians(np.interp(z, [-.22, -.10, .10], [30, 26, 18])); sm = np.array([np.sin(a), 0, 0]); d0 = satuan(satuan(back - n * (back @ n) + 1e-6) * np.cos(e0) + n * np.sin(e0) + .22 * sm); d1 = satuan(n * 1.0 + np.array([0, .30, -.30]) + .25 * sm); RP.append((nm, p, n, d0, d1, z, a))
for el in (-28, 0, 15, 30, 42):                               # rumpun di pantat, menghadap belakang
    for ia, az_ in enumerate((-58, -30, 0, 30, 58) if el not in (15, 42) else (-17, 17)):
        a_, e_ = np.radians(az_), np.radians(el); v = np.array([np.sin(a_) * np.cos(e_), np.sin(e_), -np.cos(a_) * np.cos(e_)]); t = np.linspace(.03, .16, 90); Q = np.array([0, .148, -.150]) + t[:, None] * v; i = int(np.argmax(M.nilai(Q, detail=False) > 0)); p = Q[i]
        if el in (-28, 0) and ia == 2: continue
        n = M.normal(p[None], 3e-3, detail=False)[0]; nm = 'duri_pantat_%d_%d' % (el + 30, ia + 1); h.tulang(nm, 'pinggul', p); RP.append((nm, p, n, satuan(n * .45 + np.array([.10 * np.sign(p[0]), .06 if el > -20 else -.10, -.85])), satuan(n * 1.0 + np.array([.20 * np.sign(p[0]), .12 if el > 0 else 0., -.30])), None, None))
Jd = []; pn = lambda z, a: np.interp(z, [-.22, -.17, -.10, -.03, .02, .06, .10], [.150, .185, .185, .150, .105, .070, .045]) * (1 - .52 * ss((abs(a) - .55) / 1.1)); jarak = .0345
for nm, p, n, d0, d1, z, a in RP:
    b = h.r.idx[nm]; k = 5 if a is None or abs(a) < 1.2 else 4
    if a is None:
        for q in range(6): u = satuan(np.cross(n, (.2, 1, .1))); v = np.cross(n, u); f = rg.uniform(0, TAU); P = p + (u * np.cos(f) + v * np.sin(f)) * .018 * np.sqrt(rg.random()); d = satuan(d0 + rg.normal(size=3) * .09); L = rg.uniform(.085, .125) * (1.2 if p[1] > .19 else 1.); Jd.append(satu_duri(P - d * .016, d, L + .016, rg.uniform(.0020, .0025), .10, 0. if rg.random() > .25 else .5, 5, rg.uniform(.80, 1.) * np.array([1, .97, .92])).kaku(b))
        continue
    for q in range(k):
        zq, aq = z + rg.uniform(-.5, .5) * jarak, a + rg.uniform(-.5, .5) * .40; P, N = kulit_di(np.clip(zq, -.232, .11), aq); L = pn(zq, aq) * rg.uniform(.78, 1.12); gelap = z > .03 or abs(aq) > 1.15 or rg.random() < .16; r = np.interp(L, [.03, .08, .19], [.0013, .0019, .0027]) * rg.uniform(.9, 1.1); d = satuan(d0 + rg.normal(size=3) * .085); Jd.append(satu_duri(P - d * .012, d, L + .012, r, .13 * L / .15, .52 if gelap else 0., 5, rg.uniform(.80, 1.) * np.array([1, rg.uniform(.94, 1.), rg.uniform(.86, 1.)])).kaku(b))
# duri tabung di ekor (rattle) dan duri pendek pangkal ekor
for q in range(26): f = q / 26 * TAU; u = np.array([np.cos(f), np.sin(f), 0]); P = np.array([0, .130, -.262]) + u * .012; d = satuan(u * rg.uniform(.25, .55) + (0, .15, -1)); Jd.append(satu_duri(P, d, rg.uniform(.050, .075), .0019, .10, 0. if q % 3 else .5, 5).kaku(h.r.idx['ekor1']))
def tabung_ekor(p, d, L, r):
    t = np.array([0, .30, .36, 1.]); sk = np.array([.35, .35, 1., .94]) * r; j = sapu(p + np.outer(t, d) * L, lingkaran(1., 7), skala=sk, tajam=80); return Jala(j.V, j.F, j.N, bd, np.stack([np.zeros(len(j.V)), np.full(len(j.V), .12)], 1), C=np.ones((len(j.V), 3)))
for q in range(13): f = q * 2.4; u = np.array([np.cos(f), np.sin(f), 0]) * (.35 + .65 * (q % 3) / 2); Jd.append(tabung_ekor(np.array([0, .124, -.285]) + u * .008, satuan(u * .30 + (0, -.05, -1)), rg.uniform(.034, .044), .0030).kaku(h.r.idx['ekor2']))
h.jala += Jd
e = lorong([((.142, -.215), .030, .030), ((.134, -.250), .020, .020), ((.126, -.285), .012, .012)], (.012, .010)); ec, eg = kat_bulu(lambda P, N, px, info: np.tile(ck * .8, (len(P), 1)), sk=.0015, badan=1); h.lentur(dari_medan(Medan().tambah(e), .004, 260), ec, h.ne, (0, .124, -.300), tinggi=eg)
# ---------------------------------------------------------------- rambut kasar: jambul tengkuk, bahu, lambung, pipi
def rambut_(n, seed, pilih, arah, L, lb, w1, w2, lk=.45, jt=(0, -1, -.3), nr=2):
    g = np.random.default_rng(seed); C = jk.V[jk.F].mean(1); Q = jk.V[jk.F]; ar = np.linalg.norm(np.cross(Q[:, 1] - Q[:, 0], Q[:, 2] - Q[:, 0]), axis=1); nf = satuan_baris(jk.N[jk.F].mean(1)); pr = ar * pilih(C, nf); f = g.choice(len(C), n, p=pr / pr.sum()); u = g.dirichlet((1, 1, 1), n); P = (Q[f] * u[..., None]).sum(1); Nn = nf[f]; l = L(P) if callable(L) else L; j = jumbai(P - Nn * .002, satuan_baris(Nn * arah[0] + np.asarray(arah[1])), l, lb, w1, tebal=.35, n=nr, lengkung=lk, jatuh=jt, seed=seed, acak=.30, ujung=.12, warna2=w2, bahan=bahan_serat('rambut_kasar', 5, 6, .75, .45)); i = np.repeat(cKDTree(jk.V).query(P)[1], len(j.V) // n); j.J, j.W = jk.J[i], jk.W[i]; h.jala.append(j)
X_ = lambda C: np.abs(C[:, 0])
rambut_(170, 2, lambda C, n: (n[:, 1] > .45) * (C[:, 2] < .235) * (C[:, 2] > .085) * (X_(C) < .036), (.42, (0, .18, -1)), lambda P: np.interp(P[:, 2], [.09, .15, .22], [.070, .060, .034]), .0021, '#241a13', '#a89678', .25, (0, -1, -1.), 2)
rambut_(230, 3, lambda C, n: (C[:, 1] > np.where((C[:, 2] > .05) | (C[:, 2] < -.06), .128, .085)) * (C[:, 2] < .190) * (C[:, 2] > -.21) * (np.abs(n[:, 0]) > .35) * (1.6 - (C[:, 2] < .02) * 1.), (.16, (0, -.22, -1)), .026, .0024, '#2b2018', '#57463a', .30, (0, -1, -1.2))
rambut_(80, 4, lambda C, n: (C[:, 2] > .180) * (C[:, 2] < .300) * (C[:, 1] > .130) * (np.hypot(X_(C) - .0385, C[:, 1] - .1775) + np.abs(C[:, 2] - .263) * .5 > .020), (.30, (0, -.08, -1)), .016, .0020, '#3f3026', '#7d6854', .30)
rambut_(190, 5, lambda C, n: (C[:, 2] < -.200) * (C[:, 1] > .085) * (.4 + (C[:, 2] < -.235)), (.45, (0, -.10, -1)), .046, .0030, '#2b2018', '#9c8a70', .30, (0, -1, -1.2), 1)
# ---------------------------------------------------------------- ubi (hanya terlihat saat makan)
h.tulang('ubi', 'pinggul', (0, 0, .43)); mu = Medan().tambah(lorong([((-.062, .023, .430), .010, .010, .010), ((-.030, .024, .433), .022, .021, .021), ((.012, .024, .428), .024, .023, .023), ((.050, .020, .434), .012, .012, .012)], (.010, .014), acuan=(0, 0, 1))); mu.kurang(elips((-.030, .046, .418), (.013, .012, .016)), .002)
def cu(P, N, px, info): v, f = fbm(P / .02, 3, 3), fbm(P / .004, 3, 5); n = len(P); g = ss((.0018 - np.abs(Medan().tambah(elips((-.030, .046, .418), (.013, .012, .016))).nilai(P))) / .0012); w = np.tile(lin('#8f4f45'), (n, 1)) * (1 + .22 * v + .12 * f)[:, None]; w = campur(w, lin('#5b2a2c'), .6 * ss((derau(P * (90, 400, 400), 3) - .45) / .1)); return dict(warna=np.clip(campur(w, lin('#f0b45a') * (1 + .1 * f)[:, None], g), 0, 1), kasar=np.full(n, .8), logam=np.zeros(n))
h.keras(dari_medan(mu, .0032, 700), cu, 'ubi', kepadatan=.8); h.rakit(1344, 896, q=77); print('duri', len(Jd), 'rumpun', len(RP), 'segitiga', sum(len(j.F) for j in h.jala))
# ---------------------------------------------------------------- gerak
def tegak(R, t, r, getar=0., f=11., goyang=0.):
    """r 0..1 = seberapa tegak duri; getar = gemetar (rad)."""
    for i, (nm, p, n, d0, d1, z, a) in enumerate(RP):
        z, a = (z, a) if a is not None else (-.23, p[0]); w = np.clip(r * 1.25 - .25 * (z + .22) / .34, 0, 1) if r > 0 else 0.; Q = slerp(np.eye(3), dari_ke(d0, d1), float(ss(w)) * .92) if w > 0 else np.eye(3); s = satuan(np.cross(n, d0) + 1e-9); g = getar * np.sin(TAU * f * t + i * 1.9) + goyang * np.sin(TAU * t + .5 * z / .1 + (.7 if a > 0 else 0)); R[nm] = putar(s, g) @ Q
    return R
def ekstra(gy, hz=1): return lambda t, u, R, T: tegak(R, 0, 0, 0, 0, 0) and None
def letak_ubi(W, k, putar_=0.): return {**W, 'ubi': np.block([[roty(putar_) * max(k, .001), np.array([[0.], [0.], [ZU]])], [np.array([[0., 0., 0., 1.]])]])}
def sembunyi(f): return lambda t: letak_ubi(f(t), 0)
def goyang(D, a, k): 
    def f(t, u, R, T):
        for i, (nm, p, n, d0, d1, z, q) in enumerate(RP): z, q = (z, q) if q is not None else (-.23, p[0]); R[nm] = putar(satuan(np.cross(n, d0) + 1e-9), a * np.sin(TAU * k * u + z * 14 + (.6 if q > 0 else 0)))
    return f
def endus(t, u, R, T): goyang(4., .020, 1)(t, u, R, T); e = jendela(t, .5, 1.8, .3) + jendela(t, 2.6, 3.4, .3); R['kepala'] = R['kepala'] @ rotx(.022 * e * np.sin(TAU * 4 * t)); R['rahang'] = R['rahang'] @ rotx(.02 * e * (1 + np.sin(TAU * 4 * t)))
h.klip_diam(4., napas=.0030, ekor=.10, toleh=.20, kepala=(.05, .07), telinga=.35, extra=endus)
h.klip_jalan(1.1, .125, .020, naik=.0040, goyang=.09, angguk=.05, ekor=.12, guling=.05, depan=(0, .75, .55), belakang=(0, .50, .45), tapak=True, tumit=.70, extra=goyang(1.1, .055, 2))
def siaga(t, u, R, T):
    D = 5.; r = float(ss((t - .35) / .55) * ss((4.65 - t) / .9)); g = float(ss((t - .9) / .3) * ss((3.9 - t) / .4)); tegak(R, t, r, .045 * g, 9.); R['ekor1'] = euler((-.55 * r, .30 * g * np.sin(TAU * 7 * t), 0)); R['ekor2'] = euler((-.25 * r, .35 * g * np.sin(TAU * 7 * t - .8), 0)); T['pinggul'] = np.array([0, -.010 * r + .0010 * g * np.sin(TAU * 9 * t), 0])
# mengentak kaki belakang bergantian sambil memutar badan sedikit
hk = lambda t, t0: float(np.sin(np.pi * np.clip((t - t0) / .26, 0, 1)) ** 1.2) * .026
def siaga_klip():
    g0 = jalur_pose([(0, {}), (.9, {'leher1': (.16, 0, 0), 'leher2': (.10, 0, 0), 'kepala': (.02, 0, 0), 'pinggul': (.03, 0, 0)}), (2., {'leher1': (.16, .22, 0), 'leher2': (.10, .18, 0), 'kepala': (.02, .12, 0), 'pinggul': (.03, .10, 0)}), (3.2, {'leher1': (.16, -.22, 0), 'leher2': (.10, -.18, 0), 'kepala': (.02, -.12, 0), 'pinggul': (.03, -.10, 0)}), (4.1, {'leher1': (.08, 0, 0), 'leher2': (.05, 0, 0)}), (5., {})])
    def f(t):
        R, T = g0(t); R = gab(h.mulut(0), R); siaga(t, t / 5., R, T); R = gab(R, h.kedipan(t, 5., [.5, 4.2])); K = {'bk': (0, hk(t, 1.35) + hk(t, 2.75), .15 * hk(t, 1.35) / .026 + .15 * hk(t, 2.75) / .026, 0), 'bn': (0, hk(t, 1.72) + hk(t, 3.12), .15 * hk(t, 1.72) / .026 + .15 * hk(t, 3.12) / .026, 0)}; return h.berdiri(R, T, K)
    h.tambah_klip('Menegakkan Duri', 5., f)
siaga_klip()
nd = h.tunduk((.126, .338), .043, .42, bagi=[.55, .45], dasar={'dada': (.16, 0, 0), 'T:pinggul': (0, -.004, 0)}); Rm, Tm_ = jalur_pose([(0, nd), (1, nd)])(0); W_ = h.r.fk(Rm, Tm_); mc = (W_['kepala'] @ np.append(np.array([0, .126, .338]) - h.r.pos['kepala'], 1))[:3]; ZU = float(mc[2]) + .010; print('pose makan', {k: np.round(v, 2) for k, v in nd.items()}, 'moncong', np.round(mc, 3))
def makan(t, u, R, T):
    b = float(ss((t - 1.0) / .3) * ss((4.6 - t) / .3)); R['rahang'] = R['rahang'] @ rotx(.17 * b * (.5 - .5 * np.cos(TAU * 3 * t))); R['kepala'] = R['kepala'] @ rotx(.018 * b * np.sin(TAU * 3 * t)); goyang(5.4, .018, 2)(t, u, R, T); 
h.klip = [(n, d, sembunyi(f), l) for n, d, f, l in h.klip]
h.klip_kunci('Makan', 5.4, [(0, {}), (1., nd), (2.6, {**nd, 'kepala': tuple(np.array(nd['kepala']) + (0, .07, .05))}), (4.6, nd), (5.4, {})], extra=makan); n_, d_, f_, l_ = h.klip[-1]; h.klip[-1] = (n_, d_, lambda t: letak_ubi(f_(t), float(ss(t / .35) * ss((5.4 - t) / .35)), .06 * float(ss((t - 1.0) / .3) * ss((4.6 - t) / .3)) * np.sin(TAU * 1.5 * t)), l_); h.simpan('landak', 'Landak')
