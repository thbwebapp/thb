"""Truk molen (truk pengaduk beton, tanpa merek): kabin berkaca dan berjok, sasis rel baja, tangki air, tabung pengaduk bergaris ulir di atas
gir pemutar dan dua rol penyangga, ulir pengaduk di dalam mulut tabung, corong isi, corong keluar, talang ayun berdongkrak hidrolik dengan
sambungan lipat, tangga, dan adukan beton yang mengalir ke tanah. Klip: Diam, Melaju, Mengaduk, Menuang."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mesin import *
def mur(c, arah, r, t=None):
    """Kepala baut segi enam yang hemat titik."""
    t = t or r * .7; w = satuan(arah); return ubah(ekstrusi(lingkaran(r, 6), t, 0, bawah=False), ke_sumbu(w, (.3, .9, .2)), np.asarray(c, float) + w * t * .45)
h = Mesin('Truk Molen'); RW, LW = .218, .130; ZD, ZT, ZB = .905, -.520, -1.010; XW = .455; RA = .262; WK, WS = '#12807a', '#f2f0e8'
# ---------------------------------------------------------------- letak tabung (sumbu miring 15 derajat, mulut di belakang atas)
MR = np.radians(15); A0 = np.array([0, .945, .250]); DT = np.array([0, np.sin(MR), -np.cos(MR)]); UT = np.array([0, np.cos(MR), np.sin(MR)]); sb = lambda s, x=0., u=0.: A0 + DT * s + UT * u + (x, 0, 0)
S_REL, R_REL, R_ROL, A_ROL = 1.050, .4455, .07425, np.radians(34); C_ROL = lambda sg: sb(S_REL, sg * (R_REL + R_ROL) * np.sin(A_ROL), -(R_REL + R_ROL) * np.cos(A_ROL))
PV = np.array([0, .905, -1.500]); LT, LU = .580, .430; RT = .096                          # poros talang, panjang talang dan sambungannya, jari-jari talang
EU = PV + (0, .030, -LT); DA, DB = PV + (0, -.360, -.045), PV + (0, -.118, -.330)           # engsel sambungan, dua ujung dongkrak talang
h.tulang('akar', None, (0, 0, 0)); h.tulang('badan', 'akar', (0, .45, 0))
for n_, z in (('depan', ZD), ('tengah', ZT), ('belakang', ZB)): h.pasang('roda_' + n_ + '_%s', 'akar', (XW, RW, z))
h.tulang('tabung', 'badan', A0)
for q, sg in SISI.items(): h.tulang('rol_' + q, 'badan', C_ROL(sg))
h.tulang('talang_putar', 'badan', PV); h.tulang('talang', 'talang_putar', PV); h.tulang('talang_ujung', 'talang', EU); h.tulang('dongkrak_a', 'talang_putar', DA); h.tulang('dongkrak_b', 'dongkrak_a', DB)
h.tulang('alir_1', 'talang', PV + (0, 0, .045)); h.tulang('alir_2', 'talang_ujung', EU + (0, 0, .004)); h.tulang('alir_0', 'badan', (0, 1.150, -1.420))
NG = 7
for i in range(NG): h.tulang('gumpal_%d' % i, 'akar', (0, .5, -1.8))
h.tulang('curah', 'akar', (0, .40, -2.36)); ZP = -2.44; h.tulang('timbunan', 'akar', (0, 0, ZP))
# ---------------------------------------------------------------- kabin
SM = haluskan_jalur([(1.272, .330), (1.300, .420), (1.308, .640), (1.304, .860), (1.288, .985), (1.226, 1.400), (1.180, 1.530), (1.070, 1.578), (.700, 1.580), (.600, 1.550), (.562, 1.450), (.555, .800), (.555, .400), (.575, .330)], 4, True)
DP = haluskan_jalur([(.505, .32), (.540, .38), (.550, .60), (.550, .95), (.532, 1.25), (.500, 1.460), (.440, 1.552), (.300, 1.584), (0, 1.592)], 4); DP = np.vstack([DP, DP[::-1][1:] * (-1, 1)])
AT = haluskan_jalur([(0, 1.316), (.300, 1.308), (.450, 1.278), (.532, 1.186), (.554, 1.02), (.554, .66), (.537, .585), (.480, .552), (0, .548)], 4); AT = np.vstack([AT, AT[::-1][1:-1] * (-1, 1)])
B0 = Medan().tambah(prisma(SM, -.6, .6, 0, 'x')); B0.iris(prisma(DP, .4, 1.4, 0, 'z'), .05); B0.iris(prisma(AT, 0, 1.7, 0, 'y'), .045)
for sg in (-1, 1): F_ = Medan().tambah(torus((sg * .530, RW + .004, ZD), RA + .012, .022, (1, 0, 0))); F_.iris(kotak((sg * .53, RW + .30, ZD), (.3, .60, 1.), .02), .05); B0.tambah(bebas(lambda P, F_=F_: F_.nilai(P), np.array([sg * .53 - .05, .20, ZD - .31]), np.array([sg * .53 + .05, .54, ZD + .31])), .04)
K = KulitBodi(B0, .0135, 5000, (), .24); K.halus = .034; K.sisa = .25
s2 = lambda w, r=0.: (lambda P: d_poli(P[:, 2], P[:, 1], w) + r); dua_s = lambda f: (lambda P: np.maximum(f(P), .30 - np.abs(P[:, 0])))
JD = poli_bulat([(.680, .940), (1.150, .940), (1.215, .985), (1.140, 1.420), (.680, 1.440)], .035); PT = poli_bulat([(.635, .440), (.665, .440), (.700, .520), (.800, .560), (1.010, .560), (1.105, .500), (1.215, .500), (1.235, .900), (1.165, 1.480), (.635, 1.490)], .03)
def bidang(p0, p1, wa, wb, r=.04):
    a, b = np.array([0, p0[1], p0[0]]), np.array([0, p1[1], p1[0]]); u = satuan(b - a); L = np.linalg.norm(b - a); n = np.cross([1., 0, 0], u); w = poli_bulat([(-wa, 0), (wa, 0), (wb, L), (-wb, L)], r); return lambda P: np.maximum(d_poli(P[:, 0], (P - a) @ u, w), np.abs((P - a) @ n) - .10)
KD = bidang((1.286, 1.000), (1.222, 1.432), .468, .440); KB = lambda P: np.maximum(d_poli(P[:, 0], P[:, 1], poli_bulat([(-.32, 1.10), (.32, 1.10), (.32, 1.42), (-.32, 1.42)], .03)), P[:, 2] - .70)
dpn = lambda w, z0=1.0: (lambda P: np.maximum(d_poli(np.abs(P[:, 0]), P[:, 1], w), z0 - P[:, 2])); GR = poli_bulat([(-.300, .555), (.300, .555), (.325, .790), (-.325, .790)], .025); LD = poli_bulat([(.392, .548), (.502, .556), (.504, .770), (.400, .775)], .03); rod = lambda P: np.maximum(np.hypot(P[:, 1] - RW, P[:, 2] - ZD) - RA, .32 - np.abs(P[:, 0])); lub = [dua_s(s2(JD)), KD, KB, dpn(GR, 1.1), dpn(LD), rod]
tk = tulisan('MOLEN', 150); lt = .230; tt = lt * tk.height / tk.width; CT = cap(tk, (1, 0, 0), (0, 1, 0), (-lt / 2, .882 - tt / 2, 1.2), (lt, tt))
cp, ht, pu = cat_mobil(WK, .20, 0., kotor=.35), lin('#15171a'), lin(WS); G = [garis_poli(PT, lebar=.003, dalam=.005, syarat=lambda P: np.abs(P[:, 0]) > .3), garis_poli([(-.6, .815), (.6, .815)], 0, 1, .003, .004, syarat=lambda P: P[:, 2] > 1.1, tutup=False)]; tg = lambda P: np.min([g[1](P) for g in G], 0)
def cat_b(P, N, px, info):
    r = cp(P, N, px, info); d = np.min([g[0](P) for g in G], 0); w = r['warna']; sp = np.abs(P[:, 1] - .720 - .55 * np.clip(P[:, 2] - 1.02, -.6, 0)) - .030                    # pita putih menanjak ke belakang di pintu
    w = campur(w, pu, topeng(sp, px, 1.5) * ss((np.abs(P[:, 0]) - .49) / .01)); w = campur(w, ht, ss((.0032 - d) / .002) * .88); w = campur(w, ht, ss((.405 - P[:, 1]) / .005)); w = campur(w, pu, CT(P, info) * (P[:, 2] > 1.2)); r['warna'] = w; return r
panel(h, K, lambda P: -np.min([f(P) for f in lub], 0), cat_b, 'badan', .020, polos('#4a4d52', .85, 0, .05), tg, .30, kepadatan=1.1); kc = lambda f, m=.008: K.ambil(lambda P: f(P) - .004, m); h.kaca([kc(dua_s(s2(JD))), kc(KD), kc(KB)], 'badan', '#a9c4ce', .27, .03, dua_sisi=True); [h.tambah(lubang_roda((RW, ZD), RA + .003, sg * .34, sg * .520, .345), polos('#17181a', .95), 'badan', kepadatan=.4) for sg in (-1, 1)]
kr, hp, bj, pth = logam('#d9dde0', .12, .03), polos('#17191c', .5, 0, .05, .01), polos('#26292d', .55, .4, .06, kotor=.5), polos(WS, .32, 0, .03, .05, kotor=.45)
h.tambah(K.ambil(lambda P: dpn(GR, 1.1)(P) - .003, .045), polos('#0b0c0e', .9), 'badan', kepadatan=.4); h.tambah([balok((.020, .222, .018), .005, 1, c=(x, .673, 1.294 - .10 * x * x)) for x in np.linspace(-.275, .275, 12)] + [balok((.62, .018, .020), .005, 1, c=(0, y, 1.292)) for y in (.612, .735)], kr, 'badan', kepadatan=.6)
for sg in (-1, 1):
    st = lambda P, s=sg: -s * P[:, 0]; h.kaca(K.ambil(lambda P: np.maximum(dpn(LD)(P) + .002, st(P)), .002), 'badan', '#eef6fa', .22, .03); h.tambah(K.ambil(lambda P: np.maximum(dpn(LD)(P) - .003, st(P)), .052), polos('#202327', .35, .3), 'badan', kepadatan=.6)
    for y in (.612, .706): h.tambah(ubah(bubut([(.042, 0), (.039, -.010), (.025, -.024), (0, -.029)], 24, tajam=60), rotx(np.pi / 2), (sg * .446, y, 1.262)), kr, 'badan', kepadatan=.8); h.nyala(bola(.011, (sg * .446, y, 1.248), 12, 8), 'badan', '#fffdf2', '#fff1c8')
    h.tambah(ubah(bola((.010, .030, .040), sisi=14, baris=9), None, (sg * .548, .700, 1.185)), polos('#e8861a', .2), 'badan')
    M = Medan().tambah(kotak((sg * .632, 1.180, 1.210), (.080, .240, .040), .016)); M.kurang(kotak((sg * .632, 1.180, 1.186), (.066, .224, .020), .010), .002); h.sdf(M, .0072, 380, hp, 'badan', kepadatan=.7); h.tambah(balok((.060, .216, .004), .001, 1, c=(sg * .632, 1.180, 1.1975)), logam('#e4eaee', .04, 0), 'badan', kepadatan=.6); h.tambah([pipa([(sg * .532, y, 1.170), (sg * .590, y + .01, 1.215), (sg * .628, y - .01, 1.220)], .0060, 7, 4) for y in (1.09, 1.28)], hp, 'badan', kepadatan=.5); h.tambah(balok((.016, .020, .110), .005, 1, c=(sg * .558, .790, .735)), kr, 'badan', kepadatan=.7)
    h.tambah([balok((.10, .016, .20), .005, 1, c=(sg * .505, .290, .635)), balok((.075, .014, .16), .005, 1, c=(sg * .515, .400, .640))], bj, 'badan', kepadatan=.6); h.tambah([pipa([(sg * .520, .86, .628), (sg * .556, .87, .622), (sg * .556, 1.30, .622), (sg * .520, 1.31, .628)], .0075, 8, 3)], kr, 'badan', kepadatan=.5)
h.tambah(sapu(haluskan_jalur([(-.550, .400, 1.140), (-.540, .400, 1.265), (-.460, .400, 1.330), (0, .400, 1.342), (.460, .400, 1.330), (.540, .400, 1.265), (.550, .400, 1.140)], 5), persegi(.046, .118, .014, 2), atas=(0, 1, 0)), pth, 'badan', kepadatan=.8); h.tambah(balok((.230, .062, .006), .003, 1, c=(0, .400, 1.3665)), polos('#1b1d20', .4, motif=[(lambda P, info: np.maximum(np.abs(P[:, 0]) - .103, np.abs(P[:, 1] - .400) - .021), '#f0efe9')]), 'badan')
for sg in (-1, 1): h.tambah(bubut([(.034, 0), (.034, .010), (.028, .014), (0, .016)], 22, (sg * .335, .400, 1.350), (0, 0, 1), tajam=40), polos('#f1e7b8', .16), 'badan', kepadatan=.7); h.tambah(ring((sg * .335, .400, 1.360), (0, 0, 1), .035, .005, 24, 6), kr, 'badan', kepadatan=.5)
WP = lambda x0, x1: [sapu([(x0, .990, 1.312), ((x0 + x1) / 2, 1.075, 1.296), (x1, 1.135, 1.284)], persegi(.010, .006, .0015, 1), atas=(0, .2, 1)), sapu([(x1 + .15, 1.115, 1.290), (x1, 1.135, 1.284), (x1 - .15, 1.155, 1.276)], persegi(.008, .008, .0015, 1), atas=(0, .2, 1))]; h.tambah(WP(.34, .22) + WP(-.06, -.18), hp, 'badan', kepadatan=.6)
h.tambah([silin((.470, .47, .490), (.470, 1.700, .490), .026, bevel=.003, sisi=20), silin((.470, .92, .490), (.470, 1.360, .490), .040, bevel=.006, sisi=24), sapu([(.470, 1.690, .490), (.470, 1.728, .484), (.470, 1.746, .466)], lingkaran(1., 16), skala=[.026, .026, .025])], kr, 'badan', kepadatan=.7); h.tambah(balok((.070, .050, .070), .008, 1, c=(.455, .470, .490)), bj, 'badan', kepadatan=.5)
for x in (-.22, .22): h.tambah(silin((x, 1.575, .86), (x, 1.602, .86), .044, bevel=.005, sisi=22), hp, 'badan', kepadatan=.6); h.kaca(bubut([(.037, 1.600), (.036, 1.642), (.026, 1.660), (0, 1.665)], 22, (x, 0, .86), tajam=50), 'badan', '#ff9a1f', .62, .08); h.nyala(silin((x, 1.603, .86), (x, 1.640, .86), .014, bevel=.003, sisi=12), 'badan', '#ffd27a', '#ff9a2a')
VX = haluskan_jalur([(-.470, 1.496, 1.216), (-.400, 1.506, 1.262), (-.220, 1.512, 1.296), (0, 1.514, 1.306), (.220, 1.512, 1.296), (.400, 1.506, 1.262), (.470, 1.496, 1.216)], 4); h.tambah(sapu(VX, persegi(.110, .010, .0045, 2), atas=(0, .93, .36)), cat_mobil(WK, .20, 0., kotor=.2), 'badan', kepadatan=.8); h.tambah([balok((.022, .030, .070), .006, 1, c=(x, 1.522, 1.215), R=rotx(.36)) for x in (-.36, 0, .36)], hp, 'badan', kepadatan=.5)      # tudung penahan silau
# ---- isi kabin
h.tambah(balok((.98, .016, .62), .004, 1, c=(0, .565, .92)), polos('#34383e', .9), 'badan', kepadatan=.4); [h.sdf(kursi((x, .820, .700), w, .30, .40, .14, .07, True, .09), .0145, 700, cat_jok('#5a4a3c'), 'badan', kepadatan=.5) for x, w in ((-.255, .30), (.255, .30))]; M = Medan().tambah(prisma(poli_bulat([(1.10, .57), (1.06, .85), (1.11, .945), (1.225, .940), (1.225, .57)], .03), -.44, .44, .012, 'x')); h.sdf(M, .0150, 460, polos('#33373d', .8), 'badan', kepadatan=.5); L_, J_ = setir((-.255, .985, 1.015), .85, .130, .0100); h.tambah(L_, karet('#1a1b1e', .6), 'badan', kepadatan=.6); h.tambah([J_, silin((-.255, .980, 1.020), (-.255, .865, 1.115), .016, bevel=.002, sisi=10)], polos('#3a3f46', .5), 'badan', kepadatan=.6)
# ---------------------------------------------------------------- sasis, as, tangki solar, kotak alat, spatbor, lampu belakang
h.tambah([balok((.060, .110, 2.68), .010, 1, c=(sg * .200, .400, -.13)) for sg in (-1, 1)] + [balok((.36, .060, .060), .008, 1, c=(0, .400, z)) for z in (-1.40, -.76, -.10, .45)] + [balok((.94, .080, .050), .010, 1, c=(0, .400, -1.440))], bj, 'badan', kepadatan=.6); h.tambah([silin((-.40, RW, z), (.40, RW, z), .032, bevel=.004, sisi=14) for z in (ZD, ZT, ZB)] + [bola((.085, .085, .10), (0, RW, z), 16, 11) for z in (ZT, ZB)] + [silin((0, .32, .30), (0, .26, -.45), .022, bevel=.003, sisi=12)], bj, 'akar', kepadatan=.5); h.tambah([sapu(haluskan_jalur([(sg * .300, .290, ZT - .02), (sg * .300, .335, (ZT + ZB) / 2), (sg * .300, .290, ZB + .02)], 5), persegi(.050, .012, .002, 1), atas=(0, 1, 0)) for sg in (-1, 1)], bj, 'akar', kepadatan=.5)
h.tambah([silin((-.420, .365, -.09), (-.420, .365, .36), .105, bevel=.014, sisi=28)], logam('#b9bec3', .26, .06, 2), 'badan', kepadatan=.7); h.tambah([ring((-.420, .365, z), (0, 0, 1), .108, .007, 28, 6, (2., 1.)) for z in (.00, .27)] + [silin((-.420, .460, .14), (-.420, .490, .14), .024, bevel=.004, sisi=16)], hp, 'badan', kepadatan=.5)
h.tambah(balok((.17, .21, .40), .014, 2, c=(.420, .365, .13)), polos('#30343a', .45, .1, .05, kotor=.5, motif=[(lambda P, info: np.abs(np.maximum(np.abs(P[:, 1] - .365) - .085, np.abs(P[:, 2] - .13) - .180)) - .0016, '#0c0d0f')]), 'badan', kepadatan=.8); h.tambah([balok((.012, .016, .050), .004, 1, c=(.508, .400, z)) for z in (.03, .23)], kr, 'badan', kepadatan=.7)
for sg in (-1, 1):
    a = np.linspace(-.10, 1.18, 17) * np.pi / 1.08; P = [(sg * XW, RW + .262 * np.sin(q), (ZB if q > np.pi / 2 else ZT) + .262 * np.cos(q)) for q in a]; h.tambah(sapu(P, persegi(.165, .008, .002, 1), atas=[(0, np.sin(q), np.cos(q)) for q in a]), hp, 'badan', kepadatan=.6); h.tambah(balok((.15, .20, .008), .002, 1, c=(sg * XW, .210, -1.310)), karet('#1f2022'), 'badan', kepadatan=.5); h.tambah(balok((.15, .060, .026), .008, 1, c=(sg * .385, .400, -1.474)), polos('#b3121a', .2, 0, .02, motif=[(lambda P, info: np.abs(np.abs(P[:, 0]) - .345) - .020, '#e8961a'), (lambda P, info: np.abs(np.abs(P[:, 0]) - .435) - .014, '#f1efe8')]), 'badan', kepadatan=.9)
    h.tambah([balok((.012, .030, .070), .003, 1, c=(sg * .236, .420, z)) for z in (.40, -.20)], polos('#e8861a', .2), 'badan', kepadatan=.6)
# ---------------------------------------------------------------- dudukan depan: rangka A, gir pemutar, motor hidrolik; tangki air
h.tambah([sapu([(sg * .200, .450, .330), (sg * .150, .960, .345)], persegi(.070, .110, .010, 1), atas=(0, 0, 1)) for sg in (-1, 1)] + [balok((.40, .060, .110), .010, 1, c=(0, .720, .340))], bj, 'badan', kepadatan=.6)
h.tambah([silin(sb(-.030), sb(-.110), .165, bevel=.012, sisi=36), silin(sb(-.100), sb(-.165), .118, .098, bevel=.010, sisi=30)], polos('#4a5056', .42, .35, .06, kotor=.5), 'badan', kepadatan=.7); h.tambah([silin(sb(-.155), sb(-.235), .052, bevel=.006, sisi=22)] + [mur(sb(-.110, np.cos(a) * .143, np.sin(a) * .143), -DT, .009) for a in np.arange(12) * TAU / 12], logam('#8f959a', .34, .10, kotor=.4), 'badan', kepadatan=.6)
h.tambah([pipa([sb(-.200, sg * .050, .010), sb(-.215, sg * .110, .010), (sg * .165, .82, .425), (sg * .175, .55, .420), (sg * .175, .44, .380)], .011, 8, 5) for sg in (-1, 1)], hp, 'badan', kepadatan=.5)
YA_, ZA_, RA_ = 1.400, .425, .092; h.tambah(bubut([(0, -.335), (.060, -.332), (.084, -.318), (RA_, -.292), (RA_, .292), (.084, .318), (.060, .332), (0, .335)], 32, (0, YA_, ZA_), (1, 0, 0), tajam=55), polos('#dfe5e6', .30, 0, .03, .05, kotor=.35, motif=[(lambda P, info: np.abs(np.abs(P[:, 0]) - .255) - .010, WK)]), 'badan', kepadatan=.8)
h.tambah([sapu([(sg * .225, .450, .455), (sg * .225, 1.300, .425)], persegi(.036, .050, .006, 1), atas=(0, 0, 1)) for sg in (-1, 1)] + [ring((sg * .225, YA_, ZA_), (1, 0, 0), RA_ + .003, .007, 28, 6, (2.2, 1.)) for sg in (-1, 1)] + [silin((.05, YA_ + .085, ZA_), (.05, YA_ + .118, ZA_), .026, bevel=.004, sisi=18)], bj, 'badan', kepadatan=.6)
h.tambah(pipa([(-.300, 1.325, .425), (-.305, 1.20, .420), (-.315, .90, .420), (-.300, .50, .420)], .009, 8, 5), polos('#2459a8', .4), 'badan', kepadatan=.5)
# ---------------------------------------------------------------- dudukan belakang: dua rol
for q, sg in SISI.items():
    c = C_ROL(sg); h.tambah(silin(c - DT * .034, c + DT * .034, R_ROL, bevel=.005, sisi=24), logam('#a9aeb2', .26, .08, kotor=.35), 'rol_' + q, kepadatan=.7, bayang=False); h.tambah([mur(c + s * DT * .034 + UT * np.sin(a) * .028 + (np.cos(a) * .028, 0, 0), s * DT, .006) for s in (-1, 1) for a in np.arange(4) * TAU / 4 + .4], bj, 'rol_' + q, kepadatan=.5, bayang=False)
    h.tambah([silin(c - DT * .064, c + DT * .064, .016, bevel=.002, sisi=14)] + [ubah(ekstrusi(poli_bulat([(-.048, -.100), (.048, -.100), (.028, .024), (-.028, .024)], .012, 2), .012, .002, n=1), np.stack([(1., 0, 0), UT, np.cross((1., 0, 0), UT)], 1), c + s * DT * .052) for s in (-1, 1)] + [balok((.120, .018, .140), .004, 1, c=c - UT * .104, R=rotx(MR))], bj, 'badan', kepadatan=.6)
    h.tambah([sapu([(sg * .205, .445, z0), c - UT * .108 + DT * dz], persegi(.052, .040, .007, 1), atas=(0, 0, 1)) for z0, dz in ((-.700, -.045), (-1.030, .045))], bj, 'badan', kepadatan=.6)
yb_ = float((C_ROL(1) - UT * .108)[1]); h.tambah([balok((.520, .046, .060), .008, 1, c=(0, yb_ - .070, -.862))], bj, 'badan', kepadatan=.6)
# ---------------------------------------------------------------- tabung pengaduk
PR = haluskan_jalur([(.150, .000), (.235, .012), (.345, .070), (.425, .160), (.468, .270), (.480, .370), (.480, .620), (.480, .860), (.468, .940), (.430, 1.040), (.355, 1.230), (.285, 1.410), (.262, 1.500), (.254, 1.580)], 2); PR = np.vstack([[(0, .0)], PR, [(.262, 1.592), (.268, 1.604), (.262, 1.616), (.250, 1.618), (.240, 1.610)]])
def lokal(P): Q = P - A0; return Q @ DT, np.arctan2(Q @ UT, Q[:, 0]), np.hypot(Q @ UT, Q[:, 0])
def cat_tabung(P, N, px, info):
    s, a, r = lokal(P); n = len(P); info['ao'][...] = 1 - .22 * np.exp(-((s - S_REL) / .05) ** 2) * (np.abs(s - S_REL) > .028)               # bayangan rangka diam tidak ikut berputar
    f0 = polos(WS, .30, 0, .02, .05)(P, N, px, info); w = f0['warna']; k = f0['kasar']; u = (a / TAU * 1. + s / .56) % 1.; d = (np.abs(u - .5) - .150) * .50; d = np.where((s > .10) & (s < 1.46), d, 1.); w = campur(w, lin(WK), topeng(d, px, 1.5)); u2 = np.abs(np.abs(u - .5) - .205) * .50 - .007; w = campur(w, lin('#e8932a'), topeng(np.where((s > .10) & (s < 1.46), u2, 1.), px, 1.5))
    for q in (.370, .860): w = w * (1 - .45 * np.exp(-((s - q) / .0030) ** 2))[:, None]                                                                                       # las keliling
    v = fbm(np.stack([a * 1.2, s / .10, 0 * a], 1), 4, 5); v2 = fbm(P / .035, 4, 8); sm = np.clip(ss((s - 1.38 + .10 * v) / .20) * .85 + .55 * ss((v2 - .22) / .25) * ss((s - .75) / .6), 0, .92); w = campur(w, lin('#a7a59d') * (1 + .15 * v2)[:, None], sm); k = campur(k, .92, sm); return dict(warna=np.clip(w, 0, 1), kasar=k, logam=np.zeros(n))
def tg_tabung(P): s, a, r = lokal(P); return .0022 * sum(np.exp(-((s - q) / .0035) ** 2) for q in (.370, .860)) + .0016 * ss((fbm(P / .030, 3, 9) - .15) / .2) * ss((s - 1.40) / .15)
h.tambah(bubut(PR, 64, A0, DT, tajam=48), cat_tabung, 'tabung', kepadatan=1.25, tinggi=tg_tabung, bayang=False)
def beton(basah=.5, terang=1.):
    a = lin('#8e8d87') * terang
    def f(P, N, px, info): n = len(P); g, v = fbm(P / .008, 3, 3), fbm(P / .06, 4, 5); d1, d2, c = voronoi(P / .026, 7, .9); b = ss((.30 - d1) / .08) * (c > .45); w = np.tile(a, (n, 1)) * (1 + .16 * g + .14 * v)[:, None]; w = campur(w, np.tile(a, (n, 1)) * (.62 + .7 * c)[:, None], b * .75); return dict(warna=np.clip(w, 0, 1), kasar=np.clip(basah + .10 * g, .2, 1), logam=np.zeros(n))
    return f, (lambda P: (lambda q: .0045 * ss((.34 - q[0]) / .16) * (q[2] > .45) + .0025 * fbm(P / .02, 3, 3))(voronoi(P / .026, 7, .9)))
bt, bt_t = beton(.52)
dl = [(.241, 1.612), (.242, 1.500), (.272, 1.400), (.340, 1.230), (.412, 1.050), (.440, .920), (.440, .760), (0, .760)]; D_ = bubut(dl, 48, A0, DT, tajam=50); D_ = D_ if ((D_.N * (D_.V - sb(1.15))).sum(1)).mean() < 0 else balik(D_); h.tambah(D_, beton(.9, .62)[0], 'tabung', kepadatan=.5, bayang=False)
rd = lambda s: np.interp(s, [q[1] for q in dl[::-1][1:]], [q[0] for q in dl[::-1][1:]])
for k in (0, 1):                                                                       # dua bilah ulir di dalam mulut
    t = np.linspace(.90, 1.585, 46); a = TAU * (t / .56) * 1.0 + np.pi * k; u = np.cos(a)[:, None] * np.array([1., 0, 0]) + np.sin(a)[:, None] * UT; tg_ = .100 * np.clip((1.62 - t) / .10, .25, 1); P = A0 + DT * t[:, None] + u * (rd(t) - tg_ / 2 + .004)[:, None]; h.tambah(sapu(P, persegi(1., 1., 0), skala=np.stack([np.full(46, .010), tg_], 1), atas=u), beton(.8, .80)[0], 'tabung', kepadatan=.6, bayang=False)
h.tambah(bubut([(.420, S_REL - .034), (R_REL, S_REL - .030), (R_REL, S_REL + .030), (.420, S_REL + .034)], 60, A0, DT, tajam=30), logam('#9ba1a6', .28, .10, kotor=.4), 'tabung', kepadatan=.7, bayang=False)
rp = lambda s: np.interp(s, PR[:-5, 1], PR[:-5, 0])
def tempel_tabung(s, a, t=0.):
    e = .01; dr = (rp(s + e) - rp(s - e)) / (2 * e); u = np.cos(a) * np.array([1., 0, 0]) + np.sin(a) * UT; n = satuan(u - DT * dr); return A0 + DT * s + u * rp(s) + n * t, n
for a in (.9, .9 + np.pi):                                                             # pintu periksa berbaut di dinding tabung
    c, n = tempel_tabung(.62, a, -.006); Q = bingkai(DT, n); L = poli_bulat([(-.075, -.110), (.075, -.110), (.075, .110), (-.075, .110)], .035, 4); e = ekstrusi(L, .030, .006, n=2); v = e.V.copy(); v[:, 2] -= .48 - np.sqrt(np.maximum(.48 ** 2 - v[:, 0] ** 2, 0)); e = Jala(v, e.F, e.N, None); h.tambah(ubah(e, Q, c), polos(WK, .3, kotor=.4), 'tabung', kepadatan=.9, bayang=False)
    B = []
    for x, y in [(sx * .060, sy) for sx in (-1, 1) for sy in (-.070, 0, .070)] + [(0, .094), (0, -.094)]: z = .015 - (.48 - np.sqrt(.48 ** 2 - x * x)); nn = satuan((x / .48, 0, 1)); B.append(ubah(mur((x, y, z), nn, .0075), Q, c))
    h.tambah(B, kr, 'tabung', kepadatan=.6, bayang=False)
h.tambah([mur(sb(.012 + .001, np.cos(a) * .200, np.sin(a) * .200), -DT, .010) for a in np.arange(10) * TAU / 10], bj, 'tabung', kepadatan=.5, bayang=False); h.tambah(silin(sb(-.032), sb(.012), .150, bevel=.006, sisi=36), bj, 'tabung', kepadatan=.5, bayang=False)
# ---------------------------------------------------------------- rangka belakang, corong isi, corong keluar, tangga
XP_ = .322; ZR_ = -1.352; J = []
for sg in (-1, 1): J += [sapu([(sg * .230, .440, -1.400), (sg * XP_, .640, ZR_ - .010), (sg * XP_, 1.560, ZR_)], persegi(.044, .044, .007, 1), atas=(0, 0, 1))]
h.tambah(J + [balok((2 * XP_, .040, .040), .007, 1, c=(0, 1.745, ZR_))] + [sapu([(sg * XP_, 1.545, ZR_), (sg * XP_, 1.745, ZR_)], persegi(.044, .044, .007, 1), atas=(0, 0, 1)) for sg in (-1, 1)], bj, 'badan', kepadatan=.6)
ca, cb_ = np.array([0, 1.470, -1.285]), np.array([0, 1.850, -1.480]); wc = satuan(cb_ - ca); Lc = np.linalg.norm(cb_ - ca)
cg = bubut([(.105, 0), (.110, .12), (.200, Lc - .070), (.215, Lc), (.221, Lc + .004), (.224, Lc - .002), (.209, Lc - .074), (.118, .118), (.113, 0)], 36, ca, wc, tajam=50, elips=(1.10, .80), acuan=(1, 0, 0), tutup=True); h.tambah(cg, polos('#e8932a', .42, 0, .04, .05, kotor=.6), 'badan', kepadatan=.8, bayang=False); a = np.linspace(0, TAU, 41)[:-1]; vv = np.cross(wc, (1., 0, 0)); h.tambah(sapu(cb_ + (np.cos(a) * .220 * 1.10)[:, None] * np.array([1., 0, 0]) + (np.sin(a) * .220 * .80)[:, None] * vv, lingkaran(.010, 8), tutup=True), bj, 'badan', kepadatan=.5)
h.tambah([sapu([(sg * XP_, 1.700, ZR_), (sg * .200, 1.745, -1.415)], persegi(.030, .030, .004, 1), atas=(0, 1, 0)) for sg in (-1, 1)], bj, 'badan', kepadatan=.5)
CK = np.array([0, 0, -1.485]); yk0, yk1 = .985, 1.330
def corong(t_=.007, n=40, m=5):
    """Corong berdinding tipis: penampang lonjong, tepi atas miring (rendah di sisi mulut tabung, tinggi di belakang)."""
    a = np.arange(n) * TAU / n; at = np.interp(np.sin(a), [-1, -.35, .35, 1], [1.325, 1.300, 1.075, 1.050]); L = []        # sin(a) = +1 ke depan (+z)
    for e in (0., t_):
        for k in (range(m + 1) if e == 0 else range(m, -1, -1)):
            y = yk0 + (at - yk0) * k / m; t = np.clip((y - yk0) / (yk1 - yk0), 0, 1); L.append(np.stack([np.cos(a) * (.078 + .215 * t ** .8 - e), y, CK[2] - .012 * t + np.sin(a) * (.078 + .105 * t ** .8 - e)], 1))
    V = np.vstack(L); M_ = len(L); F = []
    for i in range(M_):
        for k in range(n): p, q, u, v = i * n + k, i * n + (k + 1) % n, ((i + 1) % M_) * n + (k + 1) % n, ((i + 1) % M_) * n + k; F += [(p, q, u), (p, u, v)]
    V, F = np.array(V), np.array(F); N = np.zeros_like(V); w = len(L) // 2 * n; F1 = F[(F[:, 0] // n < w // n - 1)]; F2 = F[(F[:, 0] // n >= w // n) & (F[:, 0] // n < M_ - 1)]; js = [Jala(V[:w], F1, normal_jala(V[:w], F1), None), Jala(V[w:], F2 - w, normal_jala(V[w:], F2 - w), None)]
    c = np.array([0, 1.1, CK[2]]); js = [j if ((j.N * (j.V - c) * (1, 0, 1)).sum() > 0) == (i == 0) else balik(j) for i, j in enumerate(js)]; tp = (L[m] + L[m + 1]) / 2; bw = (L[0] + L[-1]) / 2
    return js, tp, bw
jc, tp_, bw_ = corong(); oc = polos('#e8932a', .42, 0, .04, .05, kotor=.6); h.tambah(jc, oc, 'badan', kepadatan=.8, bayang=False); h.tambah([sapu(tp_, lingkaran(.0085, 6), tutup=True), sapu(bw_, lingkaran(.0060, 5), tutup=True)], oc, 'badan', kepadatan=.5, bayang=False)
h.tambah([sapu([(sg * XP_, 1.190, ZR_), (sg * .232, 1.190, -1.470)], persegi(.030, .030, .004, 1), atas=(0, 1, 0)) for sg in (-1, 1)], bj, 'badan', kepadatan=.5)
XL = -.440; h.tambah([silin((XL + s * .082, .440, -1.462), (XL + s * .082, 1.560, -1.392), .0115, bevel=.002, sisi=12) for s in (-1, 1)] + [sapu([(XL - .082, .440 + 1.12 * t, -1.462 + .07 * t), (XL + .082, .440 + 1.12 * t, -1.462 + .07 * t)], persegi(.022, .018, .004, 1), atas=(0, 1, 0)) for t in np.linspace(.08, .90, 7)] + [sapu([(XL + .082, .440 + 1.12 * t, -1.462 + .07 * t), (-XP_, .440 + 1.12 * t, ZR_)], persegi(.018, .018, .003, 1), atas=(0, 1, 0)) for t in (.45, .92)] + [balok((.200, .030, .030), .005, 1, c=(XL + .01, .445, -1.455))], polos('#e8b52a', .42, 0, .04, .04, kotor=.5), 'badan', kepadatan=.6)
# ---------------------------------------------------------------- talang ayun, sambungan lipat, dongkrak (pose ikat: mendatar ke belakang)
def penampang(R, t=.007, naik=.028, n=14): b = np.linspace(np.pi, TAU, n + 1); L = [(-R, naik)] + [(R * np.cos(x), R * np.sin(x)) for x in b] + [(R, naik), (R - t, naik)] + [((R - t) * np.cos(x), (R - t) * np.sin(x)) for x in b[::-1]] + [(-R + t, naik)]; return np.array(L)
ct = polos('#d9dcdc', .40, .10, .05, .05, kotor=.7, motif=[(lambda P, info: .14 - .55 * ss((np.hypot(P[:, 0], P[:, 1] - PV[1] - .002) - (RT - .004)) / -.001) - .25 * fbm(P / .03, 3, 4), '#9c9a93', .9, 0.)]); tl = lambda z0, z1, R=RT, y=PV[1]: [sapu([(0, y, z0), (0, y, z1)], penampang(R), atas=(0, 1, 0))] + [silin((s * (R - .0035), y + .028, z0), (s * (R - .0035), y + .028, z1), .0085, bevel=.002, sisi=10) for s in (-1, 1)]
b = np.linspace(np.pi, TAU, 15); BK = np.array([(-RT, .028)] + [(RT * np.cos(x), RT * np.sin(x)) for x in b] + [(RT, .028)]); h.tambah(tl(PV[2] + .095, PV[2] - LT) + [ubah(ekstrusi(BK, .008, .0015, n=1), None, (0, PV[1], PV[2] + .095))] + [sapu([(RT * 1.03 * np.cos(x), PV[1] + RT * 1.03 * np.sin(x), z) for x in b], persegi(.010, .024, .002, 1), atas=(0, 0, 1)) for z in (PV[2] - .16, PV[2] - .33, PV[2] - LT + .016)], ct, 'talang', kepadatan=.9, bayang=False)
h.tambah(tl(EU[2] - .003, EU[2] - LU) + [sapu([(RT * 1.03 * np.cos(x), PV[1] + RT * 1.03 * np.sin(x), z) for x in b], persegi(.010, .024, .002, 1), atas=(0, 0, 1)) for z in (EU[2] - .018, EU[2] - LU + .016)], ct, 'talang_ujung', kepadatan=.9, bayang=False)
h.tambah([silin((s * (RT + .004), EU[1], EU[2]), (s * (RT + .026), EU[1], EU[2]), .013, bevel=.002, sisi=14) for s in (-1, 1)] + [balok((.010, .026, .050), .003, 1, c=(s * (RT + .009), EU[1] - .004, EU[2] + .028)) for s in (-1, 1)], bj, 'talang', kepadatan=.6, bayang=False); h.tambah([balok((.010, .026, .050), .003, 1, c=(s * (RT + .021), EU[1] - .004, EU[2] - .028)) for s in (-1, 1)] + [pipa([(-.045, PV[1] - RT * .92, EU[2] - LU + .06), (-.045, PV[1] - RT - .030, EU[2] - LU + .06), (.045, PV[1] - RT - .030, EU[2] - LU + .06), (.045, PV[1] - RT * .92, EU[2] - LU + .06)], .0065, 8, 4)], bj, 'talang_ujung', kepadatan=.6, bayang=False)
h.tambah([silin((0, .440, PV[2]), (0, .560, PV[2]), .044, bevel=.006, sisi=24), balok((.120, .034, .120), .008, 1, c=(0, .430, PV[2] + .020))], bj, 'badan', kepadatan=.6); YV = PV[1] - RT - .014
h.tambah([silin((0, .545, PV[2]), (0, YV - .020, PV[2]), .032, bevel=.004, sisi=22), silin((0, .560, PV[2]), (0, .600, PV[2]), .050, bevel=.006, sisi=24)] + [balok((.012, .110, .070), .004, 1, c=(s * (RT + .016), PV[1] - .050, PV[2])) for s in (-1, 1)] + [balok((2 * RT + .044, .016, .070), .004, 1, c=(0, YV - .010, PV[2]))] + [balok((.012, .060, .080), .004, 1, c=(s * .026, DA[1], PV[2] - .035)) for s in (-1, 1)] + [silin((-.036, *DA[1:]), (.036, *DA[1:]), .010, bevel=.002, sisi=12)], bj, 'talang_putar', kepadatan=.6, bayang=False)
h.tambah([silin((s * (RT - .002), PV[1], PV[2]), (s * (RT + .030), PV[1], PV[2]), .015, bevel=.002, sisi=14) for s in (-1, 1)] + [balok((.012, .044, .040), .003, 1, c=(s * .022, DB[1] + .012, DB[2])) for s in (-1, 1)] + [silin((-.032, *DB[1:]), (.032, *DB[1:]), .008, bevel=.001, sisi=12)], bj, 'talang', kepadatan=.6, bayang=False)
dd = satuan(DB - DA); Ld = np.linalg.norm(DB - DA); h.tambah([silin(DA - dd * .012, DA + dd * (Ld * .62), .021, bevel=.003, sisi=18), silin(DA + dd * (Ld * .62 - .02), DA + dd * (Ld * .62 + .006), .025, bevel=.003, sisi=18)], bj, 'dongkrak_a', kepadatan=.6, bayang=False); h.tambah([silin(DA + dd * (Ld * .30), DB, .011, bevel=.002, sisi=14), bola(.017, tuple(DB), 14, 9)], logam('#e6eaed', .08, .02), 'dongkrak_b', kepadatan=.6, bayang=False)
# ---------------------------------------------------------------- adukan beton: isi talang, curah, gumpalan, timbunan
def isi(z0, z1, R=RT - .0075, y=-.040, puncak=.014, n=9):
    a0 = np.arcsin(y / R); b = np.linspace(np.pi - a0, TAU + a0, n); K_ = [(R * np.cos(x), R * np.sin(x)) for x in b]; x = np.linspace(K_[-1][0], K_[0][0], 9)[1:-1]; K_ += [(q, y + puncak * (1 - (q / K_[-1][0]) ** 2)) for q in x]; Z = np.linspace(z0, z1, 12); return sapu([(0, PV[1], z) for z in Z], np.array(K_), atas=(0, 1, 0), tajam=50)
h.tambah(isi(PV[2] + .045, EU[2] - .002), bt, 'alir_1', tinggi=bt_t, bayang=False); h.tambah(isi(EU[2] + .004, EU[2] - LU + .004), bt, 'alir_2', tinggi=bt_t, bayang=False)
def tirai(P, w0, w1, t0, t1, seed): m = len(P); t = np.linspace(0, 1, m); rg = np.random.default_rng(seed); g = 1 + .10 * np.sin(t * 9 + seed); return sapu(P, lingkaran(1., 12), skala=np.stack([(w0 + (w1 - w0) * t) * g, (t0 + (t1 - t0) * t) * g], 1), atas=(0, 0, 1), tajam=70)
h.tambah(tirai(haluskan_jalur([(0, 1.175, -1.345), (0, 1.140, -1.395), (0, 1.060, -1.445), (0, .960, -1.485), (0, .850, -1.500)], 4), .075, .050, .022, .040, 1), bt, 'alir_0', tinggi=bt_t, bayang=False)
def gunung(rx, tg0, n=16, m=36):
    V = [(0, tg0, ZP)]
    for i in range(1, n + 1):
        r = i / n
        for k in range(m): a = TAU * k / m; b = 1 + .07 * np.sin(3 * a + .6) + .05 * np.sin(5 * a + 2); V.append((np.cos(a) * r * rx * b, tg0 * (1 - r ** 1.7) * (1 - .10 * r) + .010 * np.sin(r * 17 + 2 * np.sin(a * 2)) * r * (1 - r) * 3 - .003 * (i == n), ZP + np.sin(a) * r * rx * .86 * b))
    F = [(0, 1 + (k + 1) % m, 1 + k) for k in range(m)]
    for i in range(n - 1):
        for k in range(m): p, q = 1 + i * m + k, 1 + i * m + (k + 1) % m; F += [(p, q, q + m), (p, q + m, p + m)]
    V, F = np.array(V), np.array(F); N = normal_jala(V, F); return Jala(V, F, N, None) if N[:, 1].mean() > 0 else Jala(V, F[:, ::-1].copy(), -N, None)
h.tambah(gunung(.470, .190), bt, 'timbunan', tinggi=bt_t, bayang=False, kepadatan=1.1)
TH = np.radians(31); Rt_ = rotx(-TH); E1 = PV + Rt_ @ (EU - PV); E2 = E1 + Rt_ @ np.array([0, -.030, -LU])       # pangkal dan ujung sambungan saat menuang
yc, zc = E2[1] - .045, E2[2]; h.r.pos['curah'] = np.array([0, yc + .012, zc]); h.tambah(tirai(haluskan_jalur([(0, yc + .030, zc + .030), (0, yc + .010, zc - .012), (0, yc - .080, zc - .042), (0, yc - .170, zc - .058), (0, .130, ZP)], 4), .072, .060, .020, .050, 3), bt, 'curah', tinggi=bt_t, bayang=False)
rg = np.random.default_rng(5)
for i in range(NG):
    j = bola((.030, .020, .034), sisi=10, baris=7); j.V = j.V * (1 + .28 * fbm(j.V / .022 + i * 7, 2, i + 2))[:, None]; h.tambah(Jala(j.V + h.r.pos['gumpal_%d' % i], j.F, normal_jala(j.V, j.F), None), bt, 'gumpal_%d' % i, tinggi=bt_t, bayang=False, kepadatan=.8)
# ---------------------------------------------------------------- roda
def roda_truk(nm, c, R, L, sg, ganda=False):
    """Ban berkembang + pelek baja berbentuk piring dengan lubang angin dan mur roda."""
    c = np.asarray(c, float); rd, w = R * .60, L / 2; cbn, tbn = cat_ban(R=R, lebar=L, pusat=c, m=34, dalam=.0055, miring=.8); h.tambah(ubah(ban(R, L, rd, 36, 2), None, c), cbn, nm, tinggi=tbn, kepadatan=.9, bayang=False); an = np.arange(8) * TAU / 8 + .2; o = -1 if ganda else 1
    lb = lambda P, info: np.min([np.hypot(P[:, 1] - c[1] - np.cos(b) * rd * .64, P[:, 2] - c[2] - np.sin(b) * rd * .64) for b in an], 0) - rd * .098
    pd = [(rd * .84, w * .10), (rd * .56, w * .30), (rd * .40, w * .34), (rd * .30, w * .36), (rd * .25, w * .80), (0, w * .84)] if not ganda else [(rd * .86, -w * .10), (rd * .78, -w * .34), (rd * .42, -w * .42), (rd * .30, -w * .40), (rd * .25, w * .46), (0, w * .50)]
    h.tambah(ubah(bubut([(0, -w * .6), (rd * .86, -w * .6), (rd * .90, -w * .88), (rd * 1.04, -w * .88), (rd * 1.04, w * .86), (rd * .985, w * .90), (rd * .95, w * .68)] + pd, 32, (0, 0, 0), (sg, 0, 0), tajam=38), None, c), polos('#d8d9d5', .34, .35, .04, .05, kotor=.45, motif=[(lb, '#0c0d0e', .9, 0.)]), nm, kepadatan=1., bayang=False)
    h.tambah([mur(c + (sg * w * (.33 if not ganda else -.41), np.cos(b) * rd * .36, np.sin(b) * rd * .36), (sg, 0, 0), rd * .040) for b in an], logam('#8f959a', .3, .08), nm, kepadatan=.6, bayang=False)
for n_, z in (('depan', ZD), ('tengah', ZT), ('belakang', ZB)):
    for q, sg in SISI.items(): roda_truk('roda_%s_%s' % (n_, q), (sg * XW, RW, z), RW, LW * (1. if n_ == 'depan' else 1.35), sg, n_ != 'depan')
h.rakit(1536, 1024); print('segitiga', sum(len(j.F) for j in h.jala))
# ---------------------------------------------------------------- gerak
YW0, TL0, LP0 = np.radians(-84), np.radians(-4), np.pi * .988                           # talang tersimpan: menyamping, hampir datar, sambungan terlipat
JL = np.array([PV + Rt_ @ np.array([0, -.030, .03]), E1 + Rt_ @ np.array([0, -.058, 0]), E2 + Rt_ @ np.array([0, -.028, 0]), (0, yc - .080, zc - .045), (0, .165, ZP)]); dj = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(JL, axis=0), axis=1))]); FJ = PchipInterpolator(dj, JL)
def pose(roda_=0., tab=0., yaw=YW0, miring=TL0, lipat=LP0, alir=(0, 0, 0, 0), timbun=0., gum=None, g=0.):
    """miring > 0 = talang menurun ke ujungnya; alir = panjang aliran (corong, talang, sambungan, curah)."""
    R = {'roda_%s_%s' % (x, q): rotx(roda_) for x in ('depan', 'tengah', 'belakang') for q in SISI}; T = {'badan': np.array([0, g, 0])}; k = R_REL / R_ROL; R['tabung'] = putar(DT, tab)
    for q in SISI: R['rol_' + q] = putar(DT, -tab * round(k))
    R['talang_putar'] = roty(yaw); R['talang'] = rotx(-miring); R['talang_ujung'] = rotx(lipat); B = PV + rotx(-miring) @ (DB - PV); d0, d1 = DB - DA, B - DA; R['dongkrak_a'] = dari_ke(satuan(d0), satuan(d1)); T['dongkrak_b'] = satuan(d0) * (np.linalg.norm(d1) - np.linalg.norm(d0)); m = lambda x: max(float(x), .001)
    R['alir_0'] = np.diag([m(alir[0]) ** .3, m(alir[0]), m(alir[0]) ** .3]); R['alir_1'] = np.diag([m(alir[1]) ** .25] * 2 + [m(alir[1])]); R['alir_2'] = np.diag([m(alir[2]) ** .25] * 2 + [m(alir[2])]); R['curah'] = np.diag([m(alir[3]) ** .3, m(alir[3]), m(alir[3]) ** .3]); R['timbunan'] = np.diag([m(timbun) ** .45, m(timbun) ** .75, m(timbun) ** .45]); T['timbunan'] = np.zeros(3) if timbun > .01 else np.array([0, .4, -ZP])
    if alir[3] < .01: T['curah'] = np.array([0, 0, 1.4])
    for a, i in (('alir_1', 1), ('alir_2', 2)): T[a] = np.array([0, -.030 * (1 - m(alir[i]) ** .25), 0])
    for i in range(NG):
        n = 'gumpal_%d' % i
        if gum is None or gum[i][1] < .01: R[n] = np.eye(3) * .001; T[n] = np.array([0, .12, .35])
        else: s, b = gum[i]; T[n] = FJ(s * dj[-1]) - h.r.pos[n]; R[n] = rotx(-TH) @ np.diag([b, b, b])
    return R, T
gt = lambda t, a, f=8: a * np.sin(TAU * f * t + 1)
klip(h, 'Diam', 2., lambda t, u: pose(g=gt(t, .0010)))
def maju(t, u): R, T = pose(TAU * 8 * u, TAU * u); T['badan'] = np.array([0, .006 * np.sin(TAU * 8 * u) + .002 * np.sin(TAU * 13 * u), 0]); R['badan'] = euler((.006 * np.sin(TAU * 4 * u), 0, .005 * np.sin(TAU * 3 * u + 1))); return R, T
klip(h, 'Melaju', 4., maju); klip(h, 'Mengaduk', 4., lambda t, u: pose(0., TAU * u, g=gt(t, .0016, 9)))
mul = lambda t, a, b: (lambda x: float(x * x * x * (x * (6 * x - 15) + 10)))(np.clip((t - a) / (b - a), 0, 1)); D = 16.
TB = PchipInterpolator([0, 3.6, 5.0, 10.6, 12.0, D], [0, 0, -.18, -1.78, -2., -2.])            # tabung berputar balik saat menuang (2 putaran penuh)
def tuang(t, u):
    b = mul(t, .5, 2.6) * (1 - mul(t, 13.6, 15.6)); c = mul(t, 2.4, 4.0) * (1 - mul(t, 12.1, 13.8)); e = mul(t, 3.0, 4.6) * (1 - mul(t, 11.7, 13.2)); y0, y1 = YW0 * (1 - b), TL0 + (TH - TL0) * e
    keluar = lambda a, z: mul(t, a, a + .5) * (1 - mul(t, z, z + .5)); al = (keluar(5.0, 10.3), keluar(5.3, 10.7), keluar(5.7, 11.0), keluar(6.1, 11.2)); G_ = []
    for i in range(NG): s = ((t - 5.6) / 1.75 + i / NG) % 1.; hid = jendela(t, 5.9, 10.6, .4); G_.append((s, float(hid * ss(s / .08) * ss((1 - s) / .06)) * (.8 + .3 * np.sin(i * 2.1))))
    return pose(0., TAU * float(TB(t)), y0, y1, LP0 * (1 - c), al, mul(t, 6.2, 11.2) * (1 - mul(t, 14.8, 15.8)), G_, gt(t, .0018, 9))
klip(h, 'Menuang', D, tuang); h.simpan('truk_molen', 'Truk Molen')
