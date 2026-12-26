"""Ekskavator (tanpa merek): roda rantai baja yang benar-benar berjalan, rumah berputar dengan kabin berkaca, jok, tuas, lampu putar dan pemberat,
lengan baja tiga ruas berengsel pin, silinder hidrolik yang memanjang dan memendek, sambungan engkol sekop, sekop bergigi yang mengeruk tanah.
Klip: Diam, Melaju, Menggali, Memutar Badan."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mesin import *
_silin, _baut = silin, baut
def silin(a, b, r, r2=None, bevel=.001, sisi=24, n=1): return _silin(a, b, r, r2, bevel, max(8, int(round(sisi * .75))), n)
def baut(c, arah, r, t=None, segi=6, cincin=True): t = t or r * .8; c, w = np.asarray(c, float), satuan(arah); return ubah(ekstrusi(lingkaran(r, 6), t, 0, bawah=False), ke_sumbu(w, (.3, .9, .2)), c + w * t * .45)
def bata(uk, c=(0, 0, 0), R=None):
    """Balok polos hemat titik."""
    a, b, d = np.asarray(uk, float); return ubah(sapu([(0, -b / 2, 0), (0, b / 2, 0)], persegi(a, d), atas=(0, 0, 1)), R, c)
def tabung(a, b, r, sisi=16): a, b = np.asarray(a, float), np.asarray(b, float); return bubut([(r, 0), (r, np.linalg.norm(b - a))], sisi, a, b - a)
def tutup_(a, b, r, e=.006, sisi=16): a, b = np.asarray(a, float), np.asarray(b, float); L = np.linalg.norm(b - a); return bubut([(r, 0), (r, L - e), (r - e, L), (0, L)], sisi, a, b - a, tajam=30)
h = Mesin('Ekskavator'); KN = '#f0a51e'
cp, bj, ht = cat_mobil(KN, .30, 0., kotor=.45), polos('#3b3f45', .55, .30, .06, kotor=.6), polos('#17191c', .55, 0, .05, .01)
kr, bs, ck = logam('#dfe3e6', .12, .03), logam('#8f959a', .34, .10, kotor=.4), logam('#e6eaed', .08, .02); RZ = np.array([[0, 0, 1.], [0, 1., 0], [1., 0, 0]])
Z3 = lambda x, q: np.array([x, q[1], q[0]], float)                      # (z, y) -> titik 3D
# ---------------------------------------------------------------- titik engsel (z, y) pada pose Diam
A, B, C = np.array([.55, 1.42]), np.array([3.05, 2.86]), np.array([2.72, 1.24])
uS = satuan(B - C); D_ = C + uS * .36; F_ = C + (.27, .035); G_ = B + (.02, .47); J_1 = np.array([3.30, 2.55]); R1, R2 = .34, .36
def simpul(D, F):
    """Titik E engkol sekop: perpotongan lingkaran (D, R1) dan (F, R2) di sisi depan lengan."""
    d = F - D; L = np.linalg.norm(d); a = (R1 ** 2 - R2 ** 2 + L * L) / (2 * L); t = np.sqrt(max(R1 ** 2 - a * a, 0)); u = d / L; n = np.array([-u[1], u[0]]); return D + u * a + n * t * (1 if n[0] > 0 or L < 1e-6 else 1)
E_ = simpul(D_, F_); H1A, H1B, H2A = np.array([.98, 1.13]), np.array([1.50, 2.66]), np.array([1.62, 3.23])
RK, YK, ZK, XK, LK = .3124, .3725, 1.16, .88, .46                            # roda rantai: jari-jari jalur keping, tinggi poros, letak poros, x, lebar
# ---------------------------------------------------------------- tulang
h.tulang('akar', None, (0, 0, 0)); h.tulang('bodi', 'akar', (0, .60, 0)); h.tulang('rumah', 'bodi', (0, .92, 0)); h.tulang('lampu_putar', 'rumah', (.70, 2.80, -.10))
h.tulang('lengan1', 'rumah', Z3(0, A)); h.tulang('lengan2', 'lengan1', Z3(0, B)); h.tulang('sekop', 'lengan2', Z3(0, C)); h.tulang('tanah', 'sekop', Z3(0, C + (.22, -.50)))
PH = dict(h1=(H1A, H1B, 'rumah', 'lengan1'), h2=(H2A, G_, 'lengan1', 'lengan2'), h3=(J_1, E_, 'lengan2', 'engkol'), sb=(E_, F_, 'lengan2', None))
h.tulang('engkol', 'lengan2', Z3(0, D_)); h.tulang('sambung', 'engkol', Z3(0, E_))
for k in ('h1', 'h2', 'h3'): h.tulang('silinder_' + k, PH[k][2], Z3(0, PH[k][0])); h.tulang('batang_' + k, PH[k][3], Z3(0, PH[k][1]))
for q, sg in SISI.items(): h.tulang('roda_gigi_' + q, 'akar', (sg * XK, YK, -ZK)); h.tulang('roda_pandu_' + q, 'akar', (sg * XK, YK, ZK))
[h.tulang('asap_%d' % i, 'rumah', (-.62, 2.20, -1.02)) for i in (1, 2, 3)]; [h.tulang('gumpal_%d' % i, 'akar', (0, .3, 2.2)) for i in range(1, 7)]
NK = 37; LJ = 4 * ZK + TAU * RK
def jalur(u):
    """Letak keping rantai pada u (0..1): (z, y, sudut). Naik u = sisi atas bergerak ke depan."""
    q = (u % 1.) * LJ; D = 2 * ZK; w = np.floor(u) * TAU
    if q < D: return -ZK + q, YK + RK - .035 * np.sin(np.pi * q / D) ** 2 * 0, w
    if q < D + np.pi * RK: a = (q - D) / RK; return ZK + RK * np.sin(a), YK + RK * np.cos(a), a + w
    if q < 2 * D + np.pi * RK: return ZK - (q - D - np.pi * RK), YK - RK, np.pi + w
    a = (q - 2 * D - np.pi * RK) / RK; return -ZK - RK * np.sin(a), YK - RK * np.cos(a), np.pi + a + w
P0 = {}
for q, sg in SISI.items():
    for i in range(NK): z, y, a = jalur(i / NK); n = 'keping_%s_%02d' % (q, i); h.tulang(n, 'akar', (sg * XK, y, z)); P0[n] = (np.array([sg * XK, y, z]), a)
# ---------------------------------------------------------------- roda rantai
pt = LJ / NK; w = pt * .5; c0, a0 = P0['keping_kiri_00']; bk = polos('#5a5b5d', .55, .6, .12, .014, kotor=.7)
prf = [(-w * .97, -.009), (w * .95, -.009), (w * .95, .009), (w * .16, .009), (w * .08, .040), (-w * .16, .040), (-w * .24, .009), (-w * .97, .009)]
KJ = [ubah(ekstrusi(np.array(prf), LK, 0, n=1), RZ), bata((.085, .046, pt * .98), c=(0, -.032, 0))]
h.tambah([ubah(x, rotx(a0), c0) for x in KJ], bk, 'keping_kiri_00', kepadatan=1.6, bayang=False)
for sg, q in ((1, 'kiri'), (-1, 'kanan')):
    x = sg * XK; cg, cd = np.array([x, YK, -ZK]), np.array([x, YK, ZK]); rs = RK - .030; m = 11
    an = np.linspace(0, TAU, m * 6 + 1)[:-1]; g = rs - .050 + .050 * np.clip(np.cos(an * m) * 1.5, -.55, .62); hl = [poli_bulat([(np.cos(TAU * i / 6 + b) * r_, np.sin(TAU * i / 6 + b) * r_) for r_, b in ((rs * .46, -.30), (rs * .76, -.36), (rs * .76, .36), (rs * .46, .30))], .015, 1) for i in range(6)]
    h.tambah([ubah(ekstrusi(np.stack([np.cos(an) * g, np.sin(an) * g], 1), .060, .006, lubang=hl, n=1), RZ, cg), silin(cg + (-.09 * sg, 0, 0), cg + (.150 * sg, 0, 0), .115, .100, bevel=.012, sisi=28)], cp, 'roda_gigi_' + q, kepadatan=.8, bayang=False); h.tambah([baut(cg + (.148 * sg, np.cos(b) * .070, np.sin(b) * .070), (sg, 0, 0), .013, cincin=False) for b in np.arange(8) * TAU / 8], bs, 'roda_gigi_' + q, kepadatan=.6, bayang=False)
    h.tambah(ubah(bubut([(.05, .075), (.10, .080), (.115, .030), (.205, .030), (rs - .026, .070), (rs - .022, .036), (rs, .030), (rs, -.030), (rs - .022, -.036), (rs - .026, -.070), (.205, -.030), (.115, -.030), (.10, -.080), (.05, -.075)], 28, (0, 0, 0), (1, 0, 0), tajam=36, tutup=True), None, cd), cp, 'roda_pandu_' + q, kepadatan=.8, bayang=False); h.tambah([silin(cd - (.10, 0, 0), cd + (.10, 0, 0), .052, bevel=.006, sisi=20)] + [baut(cd + (.030 * sg, np.cos(b) * .160, np.sin(b) * .160), (sg, 0, 0), .014) for b in np.arange(6) * TAU / 6], bs, 'roda_pandu_' + q, kepadatan=.6, bayang=False)
    # rangka samping: balok miring, garpu pemandu, roda jalan bawah, roda penopang atas
    pr = poli_bulat([(-1.02, .255), (.86, .255), (.98, .330), (.98, .440), (.80, .520), (-.86, .520), (-1.02, .440)], .03); h.tambah([ubah(ekstrusi(np.array(pr), .150, .014, n=2), RZ, (x, 0, 0))], bj, 'akar', kepadatan=.7); h.tambah([balok((.022, .085, .42), .006, 1, c=(x + d, YK, ZK - .13)) for d in (-.104, .104)] + [silin((x + sg * .070, .39, z), (x + sg * .098, .39, z), .045, bevel=.006, sisi=16) for z in (-.30, .30)], bj, 'akar', kepadatan=.6)
    zr = np.linspace(-.84, .80, 6); h.tambah([ubah(bubut([(.030, .100), (.078, .098), (.078, .060), (.058, .056), (.058, -.056), (.078, -.060), (.078, -.098), (.030, -.100)], 12, (0, 0, 0), (1, 0, 0), tajam=30), None, (x, YK - RK + .046 + .062, z)) for z in zr] + [silin((x - .07, YK + RK - .104, z), (x + .07, YK + RK - .104, z), .048, bevel=.008, sisi=20) for z in (-.42, .42)], bk, 'akar', kepadatan=.6); h.tambah([baut((x + sg * .099, YK - RK + .108, z), (sg, 0, 0), .016, cincin=False) for z in zr] + [balok((.10, .10, .05), .008, 1, c=(x, YK + RK - .175, z)) for z in (-.42, .42)], bs, 'akar', kepadatan=.5)
M = Medan().tambah(kotak((0, .56, 0), (.86, .20, 1.10), .05)); [M.tambah(kotak((sg * .52, .47, z), (.66, .17, .26), .04, roty(sg * np.sign(z) * -.38)), .07) for sg in (-1, 1) for z in (-.44, .44)]; M.tambah(silinder((0, .60, 0), (0, .755, 0), .50, .02), .03); h.sdf(M, .022, 900, bj, 'akar', kepadatan=.6)
h.tambah(bubut([(.40, .74), (.535, .74), (.545, .752), (.545, .800), (.520, .810), (.520, .840), (.40, .840)], 32, tajam=32), bs, 'akar', kepadatan=.7); h.tambah([baut((np.cos(b) * .546, .776, np.sin(b) * .546), (np.cos(b), 0, np.sin(b)), .014, cincin=False) for b in np.arange(16) * TAU / 16], bs, 'akar', kepadatan=.4)
# ---------------------------------------------------------------- rumah: meja putar, pemberat, kap mesin, tangki, kabin
dk = poli_bulat([(-1.10, .72), (-.30, .86), (.30, .86), (.34, 1.02), (1.10, 1.02), (1.12, -1.20), (-1.12, -1.20)], .08)[::-1]; h.tambah(ubah(ekstrusi(np.array(dk), .125, .014, n=2), np.array([[1., 0, 0], [0, 0, 1.], [0, 1., 0]]), (0, .915, 0)), bj, 'rumah', kepadatan=.7)
KP_ = haluskan_jalur([(-1.13, -1.08), (-1.10, -1.24), (-.94, -1.43), (-.50, -1.545), (0, -1.575), (.50, -1.545), (.94, -1.43), (1.10, -1.24), (1.13, -1.08), (0, -1.06)], 5, True); M = Medan().tambah(prisma(KP_, .930, 1.640, .055, 'y')); M.kurang(kotak((0, 1.665, -1.58), (1.0, .13, .20), .03), .04)
def cat_pb(P, N, px, info): r = cp(P, N, px, info); d = np.abs(P[:, 1] - 1.030) - .052; s = np.abs(((P[:, 0] + P[:, 1]) / .20) % 1 - .5) * .20 - .050; m = topeng(d, px, 1.5) * (P[:, 2] < -1.16); r['warna'] = campur(r['warna'], campur(np.tile(lin('#1a1b1d'), (len(P), 1)), lin('#f2efe6'), topeng(s, px, 1.5)), m); return r
h.sdf(M, .026, 1300, cat_pb, 'rumah', kepadatan=.9); h.tambah([ring((sg * .55, 1.655, -1.32), (0, 0, 1), .045, .014, 14, 6) for sg in (-1, 1)], bj, 'rumah', kepadatan=.5); [h.tambah(balok((.19, .070, .030), .010, 1, c=(sg * .78, 1.32, -1.500), R=roty(sg * -.27)), polos('#b3121a', .2, 0, .02, motif=[(lambda P, info: np.abs(np.abs(P[:, 0]) - .73) - .028, '#e8961a')]), 'rumah', kepadatan=.9) for sg in (-1, 1)]
M = Medan().tambah(prisma(poli_bulat([(-1.10, .96), (-.42, .96), (-.42, 1.70), (-.50, 1.79), (-1.02, 1.79), (-1.10, 1.72)], .06), -1.10, 1.10, .045, 'x')); gk = [garis_poli([(-.76, 1.0), (-.76, 1.9)], lebar=.005, dalam=.010, tutup=False), garis_poli([(-1.2, 1.66), (0, 1.66)], lebar=.005, dalam=.010, syarat=lambda P: np.abs(P[:, 0]) > .9, tutup=False), garis_poli([(-.36, -1.2), (-.36, 0)], 0, 2, .005, .010, lambda P: P[:, 1] > 1.7, False), garis_poli([(.36, -1.2), (.36, 0)], 0, 2, .005, .010, lambda P: P[:, 1] > 1.7, False)]; tgk = lambda P: np.min([g[1](P) for g in gk], 0)
def cat_kap(P, N, px, info): r = cp(P, N, px, info); d = np.min([g[0](P) for g in gk], 0); r['warna'] = campur(r['warna'], lin('#20180a'), ss((.006 - d) / .004) * .85); return r
h.sdf(M, .024, 1100, cat_kap, 'rumah', kepadatan=.9, tinggi=tgk)
for sg in (-1, 1): h.tambah([bata((.016, .020, .240), c=(sg * 1.106, y, z), R=rotz(sg * -.6)) for y in np.linspace(1.14, 1.54, 10) for z in (-.93, -.59)], ht, 'rumah', kepadatan=.5); h.tambah([balok((.022, .030, .10), .006, 1, c=(sg * 1.112, 1.32, -.76 + d)) for d in (-.0,)], bj, 'rumah', kepadatan=.5)
h.tambah([bata((.40, .012, .020), c=(0, 1.796, z)) for z in np.linspace(-.98, -.56, 10)], ht, 'rumah', kepadatan=.5)
h.tambah([silin((-.62, 1.77, -1.02), (-.62, 1.80, -1.02), .075, bevel=.008, sisi=22), silin((-.62, 1.79, -1.02), (-.62, 2.12, -1.02), .044, bevel=.004, sisi=20), sapu([(-.62, 2.11, -1.02), (-.62, 2.165, -1.025), (-.62, 2.205, -1.055)], lingkaran(1., 18), skala=[.044, .044, .045])], logam('#6b6660', .5, .12, kotor=.5), 'rumah', kepadatan=.7)
# tangki dan kotak perkakas sisi kanan, tangga, pegangan
M = Medan().tambah(kotak((-.72, 1.235, .02), (.74, .52, .82), .05)); M.tambah(kotak((-.72, 1.08, .58), (.70, .21, .36), .04)); gt = [garis_poli([(-1.0, .395), (-.44, .395)], 0, 1, .004, .001, tutup=False)]; h.sdf(M, .022, 800, cp, 'rumah', kepadatan=.9)
tr = lambda P: .004 * ss((.5 - np.abs(((P[:, 0] + P[:, 2]) / .045) % 1 - .5) * 2 - .0) / .3) * (P[:, 1] > 0); h.tambah([balok((.60, .012, .28), .004, 1, c=(-.72, 1.192, .59)), balok((.62, .012, .66), .004, 1, c=(-.72, 1.501, .02))], logam('#4b4e52', .6, .1, kotor=.4), 'rumah', kepadatan=.9, tinggi=lambda P: .0035 * (np.maximum(np.cos((P[:, 0] + P[:, 2]) * 70), np.cos((P[:, 0] - P[:, 2]) * 70)) > .75))
h.tambah([silin((-.55, 1.50, -.24), (-.55, 1.545, -.24), .055, bevel=.010, sisi=22), silin((-.90, 1.50, .24), (-.90, 1.530, .24), .045, bevel=.008, sisi=20)], ht, 'rumah', kepadatan=.6); h.tambah([sapu(haluskan_jalur(q, 4), lingkaran(.016, 8)) for q in ([(-1.05, 1.19, .72), (-1.05, 1.62, .72), (-1.05, 1.86, .60), (-1.05, 1.88, .38), (-1.05, 1.88, -.14), (-1.05, 1.80, -.34), (-1.05, 1.50, -.36)], [(-1.05, 1.50, .18), (-1.05, 1.88, .18)])], ht, 'rumah', kepadatan=.5)
# braket kaki lengan dan silinder
br = poli_bulat([(.10, .95), (1.06, .95), (1.09, 1.12), (1.00, 1.23), (.86, 1.24), (.70, 1.52), (.55, 1.57), (.41, 1.48)], [.02, .03, .06, .05, .05, .08, .08, .08]); h.tambah([ubah(ekstrusi(np.array(br), .040, .008, n=1), RZ, (sg * .190, 0, 0)) for sg in (-1, 1)] + [balok((.34, .16, .05), .01, 1, c=(0, 1.03, .22))], cp, 'rumah', kepadatan=.7)
def pin(c, w, r, tl, kep=True): c = Z3(0, c); h.tambah([tabung(c - (w, 0, 0), c + (w, 0, 0), r, 14)], bs, tl, kepadatan=.6, bayang=False); h.tambah([tutup_(c + (s * (w - .004), 0, 0), c + (s * (w + .014), 0, 0), r * 1.42) for s in (-1, 1)] + ([baut(c + (s * (w + .013), 0, 0), (s, 0, 0), r * .42, cincin=False) for s in (-1, 1)] if kep else []), bj, tl, kepadatan=.6, bayang=False)
pin(A, .212, .045, 'rumah'); pin(H1A, .325, .036, 'rumah')
# ---------------------------------------------------------------- kabin
X0, X1 = .335, 1.105; SK = poli_bulat([(-.36, .985), (.98, .985), (1.03, 1.08), (.985, 1.55), (.80, 2.50), (.70, 2.625), (.56, 2.66), (-.28, 2.66), (-.36, 2.58)], [.03, .05, .06, .3, .10, .06, .10, .08, .06]); M = Medan().tambah(prisma(SK, X0, X1, .045, 'x')); K = KulitBodi(M, .020, 2600, (), .30); K.halus = .060; K.sisa = .24
XC = (X0 + X1) / 2; s2 = lambda w: (lambda P: d_poli(P[:, 2], P[:, 1], np.array(w))); J1 = poli_bulat([(.02, 1.62), (.885, 1.62), (.725, 2.47), (.66, 2.53), (.02, 2.53)], .05); J2 = poli_bulat([(-.29, 1.62), (-.06, 1.62), (-.06, 2.53), (-.29, 2.53)], .05)
sisi_ = lambda f: (lambda P: np.maximum(f(P), .325 - np.abs(P[:, 0] - XC)))
def bidang(p0, p1, wa, wb, r=.05): a, b = np.array([XC, p0[1], p0[0]]), np.array([XC, p1[1], p1[0]]); u = satuan(b - a); L = np.linalg.norm(b - a); n = np.cross([1., 0, 0], u); q = poli_bulat([(-wa, 0), (wa, 0), (wb, L), (-wb, L)], r); return lambda P: np.maximum(d_poli(P[:, 0] - XC, (P - a) @ u, q), np.abs((P - a) @ n) - .14)
KD = bidang((.985, 1.17), (.815, 2.46), .315, .305); KB = lambda P: np.maximum(d_poli(P[:, 0], P[:, 1], poli_bulat([(X0 + .08, 1.74), (X1 - .08, 1.74), (X1 - .08, 2.50), (X0 + .08, 2.50)], .05)), P[:, 2] + .25); lub = [sisi_(s2(J1)), sisi_(s2(J2)), KD, KB]
PTU = poli_bulat([(-.02, 1.03), (.74, 1.03), (.93, 1.16), (.925, 1.60), (.745, 2.52), (.68, 2.58), (-.02, 2.58)], .05); gp = garis_poli(PTU, lebar=.005, dalam=.010, syarat=lambda P: P[:, 0] > XC + .3)
def cat_kb(P, N, px, info):
    r = cp(P, N, px, info); r['warna'] = campur(r['warna'], lin('#20180a'), ss((.006 - gp[0](P)) / .004) * .85); d = np.min([f(P) for f in lub], 0); r['warna'] = campur(r['warna'], lin('#141518'), ss((.022 - d) / .004)); return r
panel(h, K, lambda P: -np.min([f(P) for f in lub], 0), cat_kb, 'rumah', .030, polos('#55585c', .85, 0, .05), gp[1], .22); h.kaca([K.ambil(lambda P, f=f: f(P) - .005, .010) for f in lub], 'rumah', '#a9c4ce', .26, .03, dua_sisi=True)
h.tambah(balok((X1 - X0 - .08, .020, 1.26), .004, 1, c=(XC, 1.045, .32)), karet('#2b2d30'), 'rumah', kepadatan=.4); h.sdf(kursi((XC, 1.50, -.12), .46, .44, .56, .16, .10, True, .12), .020, 800, cat_jok('#3b4048'), 'rumah', kepadatan=.6); h.tambah([silin((XC, 1.05, .10), (XC, 1.38, .10), .10, .07, bevel=.01, sisi=20), balok((.40, .05, .40), .015, 1, c=(XC, 1.375, .09))] + [balok((.10, .24, .42), .03, 2, c=(XC + s * .275, 1.46, .16)) for s in (-1, 1)], ht, 'rumah', kepadatan=.5)
for s in (-1, 1): a, b = np.array([XC + s * .275, 1.57, .30]), np.array([XC + s * .270, 1.78, .33]); h.tambah([silin(a, b, .012, bevel=.002, sisi=10), bubut([(.034, -.02), (.026, .02), (.014, .05)], 14, a, tajam=40), ubah(bola((.026, .040, .026), sisi=14, baris=9), None, b)] + [silin((XC + s * .10, 1.05, .70), (XC + s * .10, 1.44, .60), .011, bevel=.002, sisi=10), bola((.022, .022, .022), (XC + s * .10, 1.45, .598), 12, 8), ubah(balok((.09, .014, .17), .005, 1), rotx(-.45), (XC + s * .10, 1.10, .74))], ht, 'rumah', kepadatan=.5)
M = Medan().tambah(kotak((X0 + .115, 1.72, .76), (.05, .20, .24), .02, rotx(-.25))); h.sdf(M, .012, 260, ht, 'rumah', kepadatan=.6); h.tambah(balok((.004, .13, .17), .001, 1, c=(X0 + .142, 1.725, .757), R=rotx(-.25)), polos('#2f6f8a', .2, motif=[(lambda P, info: np.abs(((P[:, 1] - 1.66) / .035) % 1 - .5) * .035 - .006, '#bfe6ee')]), 'rumah', kepadatan=.8)
# perlengkapan luar kabin
h.tambah([sapu(haluskan_jalur([(X1 + .012, 1.22, .955), (X1 + .055, 1.26, .960), (X1 + .055, 1.50, .925), (X1 + .055, 1.95, .855), (X1 + .012, 2.00, .845)], 5), lingkaran(.012, 10)), balok((.030, .034, .12), .008, 1, c=(X1 + .010, 1.52, .13))] + [sapu([(XC + .24, 1.185, 1.005), (XC + .10, 1.52, .966), (XC - .03, 1.86, .915)], persegi(.016, .010, .002, 1), atas=(0, .2, 1)), sapu([(XC - .02, 1.52, .972), (XC - .055, 1.94, .912), (XC - .09, 2.28, .860)], persegi(.013, .016, .002, 1), atas=(0, .2, 1))], ht, 'rumah', kepadatan=.6)
for x, y, z, s in ((X1 + .16, 2.20, .90, 1), (-1.05, 1.98, .56, -1)):
    a = (X1 + .005, 2.30, .72) if s > 0 else (-1.05, 1.80, .56); h.tambah(pipa([a, ((a[0] + x) / 2 + s * .02, (a[1] + y) / 2 + .02, (a[2] + z) / 2), (x, y, z - .02)], .010, 8, 5), ht, 'rumah', kepadatan=.5); M = Medan().tambah(kotak((x, y, z), (.17, .27, .05), .022)); M.kurang(kotak((x, y, z - .030), (.145, .245, .030), .014), .003); h.sdf(M, .012, 220, ht, 'rumah', kepadatan=.7); h.tambah(balok((.140, .240, .005), .001, 1, c=(x, y, z - .0155)), logam('#e4eaee', .04, 0), 'rumah', kepadatan=.7)
def lampu(c, tl, arah=(0, -.12, 1), r=.055): Q = ke_sumbu(arah); h.tambah([ubah(bubut([(r * 1.06, .02), (r * 1.10, .0), (r * 1.0, -.03), (r * .55, -.065), (0, -.072)], 24, (0, 0, 0), (0, 0, 1), tajam=45), Q, c)], ht, tl, kepadatan=.6, bayang=False); h.nyala(ubah(bubut([(r * .98, 0), (r * .7, .010), (0, .016)], 22, (0, 0, 0), (0, 0, 1), tajam=60), Q, np.asarray(c) + Q[:, 2] * .008), tl, '#fffdf2', '#8f856a')
[lampu((x, 2.695, .60), 'rumah') for x in (X0 + .13, X1 - .13)]; h.tambah([silin((x, 2.62, .58), (x, 2.67, .585), .014, bevel=.002, sisi=10) for x in (X0 + .13, X1 - .13)], ht, 'rumah', kepadatan=.4); lampu((-.55, 1.26, .775), 'rumah')
cl = np.array([.70, 2.655, -.10]); h.tambah(silin(cl, cl + (0, .035, 0), .070, bevel=.008, sisi=26), ht, 'rumah', kepadatan=.6); h.kaca(bubut([(.060, .035), (.058, .120), (.045, .150), (0, .160)], 24, cl, tajam=50), 'rumah', '#ff9a1f', .55, .08); h.nyala([balok((.070, .070, .012), .003, 1, c=cl + (0, .085, 0))], 'lampu_putar', '#ffd27a', '#ff9a2a')
# ---------------------------------------------------------------- lengan: balok baja las
def ruas(P, tb, t, tl, lis=True):
    J = np.asarray(haluskan_jalur(P, 5)); s = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(J, axis=0), axis=1))]); s /= s[-1]; T_ = satuan_baris(np.gradient(J, axis=0)); N_ = np.stack([-T_[:, 1], T_[:, 0]], 1); q = PchipInterpolator(*tb)(s)[:, None]; pg = np.vstack([J + N_ * q, (J - N_ * q)[::-1]])
    h.tambah(ubah(ekstrusi(pg, t, .008, n=1), RZ), cp, tl, kepadatan=.8, bayang=False)
    if lis: [h.tambah(sapu([Z3(0, p) for p in (J + sg * N_ * q)[2:-2]], persegi(t + .036, .016), atas=[Z3(0, n * sg) for n in N_[2:-2]]), cp, tl, kepadatan=.7, bayang=False) for sg in (-1, 1)]
    return J, N_, q
def telinga_(P, t, x, tl, r=.03, cat=None): h.tambah([ubah(ekstrusi(np.array(poli_bulat(P, r)), t, .005, n=1), RZ, (s * x, 0, 0)) for s in (-1, 1)], cat or cp, tl, kepadatan=.7, bayang=False)
bos = lambda c, wd, r, tl: h.tambah(silin(Z3(-wd, c), Z3(wd, c), r, bevel=.008, sisi=28), cp, tl, kepadatan=.7, bayang=False)
JB, NB, qB = ruas([A, (.97, 2.14), (1.42, 2.70), (1.95, 2.985), (2.50, 3.00), B], ([0, .10, .42, .80, 1], [.105, .150, .215, .150, .100]), .260, 'lengan1'); bos(A, .165, .115, 'lengan1'); bos(B, .150, .105, 'lengan1'); bos(H1B, .168, .075, 'lengan1'); pin(B, .205, .042, 'lengan1'); pin(H1B, .310, .036, 'lengan1')
telinga_([(1.42, 2.86), (1.90, 3.06), (1.78, 3.20), (1.68, 3.315), (1.56, 3.315), (1.49, 3.20)], .032, .085, 'lengan1', .05); pin(H2A, .110, .034, 'lengan1')
telinga_([tuple(B + (-.46, -.02)), tuple(B + (-.08, -.12)), tuple(B + (.10, -.06)), tuple(B + (.10, .07)), tuple(B + (-.10, .12)), tuple(B + (-.46, .20))], .036, .172, 'lengan1', .05)
JS, NS_, qS = ruas([B + (.03, .02) + uS * .52, B + uS * .20 + (.035, 0), B + (.03, 0), lerp(B, C, .42) + (.045, 0), lerp(B, C, .80) + (.015, 0), C], ([0, .16, .28, .60, 1], [.070, .125, .195, .150, .080]), .200, 'lengan2'); bos(C, .130, .085, 'lengan2'); bos(B, .146, .090, 'lengan2'); telinga_([tuple(G_ + p) for p in ((-.10, -.16), (.10, -.18), (.095, .05), (0, .10), (-.095, .05))], .030, .116, 'lengan2', .045); pin(G_, .136, .034, 'lengan2')
telinga_([(3.06, 2.74), (3.20, 2.72), (3.36, 2.60), (3.37, 2.50), (3.27, 2.46), (3.02, 2.38)], .030, .080, 'lengan2', .05); pin(J_1, .104, .030, 'lengan2'); pin(D_, .150, .030, 'lengan2'); pin(C, .270, .040, 'lengan2')
# silinder hidrolik: tabung + batang krom
def hidro(k, xs, r, w, f=.56):
    a, b = PH[k][0], PH[k][1]; d = satuan(b - a); L = np.linalg.norm(b - a)
    for x in xs:
        p = lambda s: Z3(x, a + d * s); h.tambah([tabung(p(.02), p(L * f), r, 18), silin(p(L * f - .055), p(L * f + .012), r * 1.14, bevel=.006, sisi=24), silin(p(0) - (w, 0, 0), p(0) + (w, 0, 0), r * 1.02, bevel=.005, sisi=22), sapu([p(.12) + Z3(0, (d[1], -d[0])) * (r + .012), p(L * f - .07) + Z3(0, (d[1], -d[0])) * (r + .012)], .010)], cp if k != 'h1' else cp, 'silinder_' + k, kepadatan=.7, bayang=False)
        h.tambah(tabung(p(L * .42), p(L - .01), r * .56, 14), ck, 'batang_' + k, kepadatan=.6, bayang=False); h.tambah(silin(p(L) - (w, 0, 0), p(L) + (w, 0, 0), r * .92, bevel=.005, sisi=22), bs, 'batang_' + k, kepadatan=.6, bayang=False)
hidro('h1', (-.262, .262), .062, .040); hidro('h2', (0,), .070, .062); hidro('h3', (0,), .058, .058, .58)
# engkol dan sambungan sekop
def batang(p, q, r, t, x, tl): d = satuan(q - p); n = np.array([-d[1], d[0]]); a = np.linspace(np.pi / 2, 3 * np.pi / 2, 9); b = np.linspace(-np.pi / 2, np.pi / 2, 9); P = [p + d * np.cos(k) * r + n * np.sin(k) * r for k in a] + [q + d * np.cos(k) * r + n * np.sin(k) * r for k in b]; h.tambah([ubah(ekstrusi(np.array(P), t, .005, n=1), RZ, (s * x, 0, 0)) for s in ((-1, 1) if x else (1,))], cp, tl, kepadatan=.7, bayang=False)
batang(D_, E_, .055, .034, .128, 'engkol'); pin(E_, .150, .030, 'engkol'); batang(E_, F_, .055, .030, .086, 'sambung')
# ---------------------------------------------------------------- sekop: cangkang melengkung, pelat sisi, telinga, gigi
LU = [(-.13, -.155), (.02, -.115), (.22, -.105), (.40, -.170), (.53, -.330), (.545, -.560), (.43, -.760), (.22, -.865), (-.02, -.885), (-.23, -.865)]; lu = np.asarray(haluskan_jalur(LU, 5)) + C; T_ = satuan_baris(np.gradient(lu, axis=0)); N_ = np.stack([-T_[:, 1], T_[:, 0]], 1); pc = C + (.18, -.50); dl = lu + N_ * .030; dl = dl if np.linalg.norm(dl[20] - pc) < np.linalg.norm(lu[20] - pc) else lu - N_ * .030; WS = .78
sk = polos('#55585c', .5, .55, .16, .05, kotor=.6); h.tambah(ubah(ekstrusi(np.vstack([lu, dl[::-1]]), WS, .006, n=1), RZ), sk, 'sekop', kepadatan=.9, bayang=False); sp = np.vstack([lu, [C + (-.19, -.55)]]); h.tambah([ubah(ekstrusi(sp, .026, .005, n=1), RZ, (s * (WS / 2 - .012), 0, 0)) for s in (-1, 1)] + [ubah(ekstrusi(np.array(poli_bulat([tuple(C + p) for p in ((-.245, -.900), (-.10, -.905), (-.10, -.640), (-.15, -.560), (-.205, -.60))], .02)), .020, .004, n=1), RZ, (s * (WS / 2 + .008), 0, 0)) for s in (-1, 1)], sk, 'sekop', kepadatan=.8, bayang=False)
h.tambah([sapu([Z3(x, p) for p in (lu - (dl - lu) * .42)[17:43]], persegi(.055, .022), atas=[Z3(0, -(b_ - a_)) for a_, b_ in zip(lu[17:43], dl[17:43])]) for x in (-.27, 0, .27)], sk, 'sekop', kepadatan=.6, bayang=False)
telinga_([tuple(C + p) for p in ((-.075, .03), (0, .085), (.10, .070), (.27, .110), (.345, .035), (.36, -.16), (.20, -.13), (-.06, -.14))], .036, .222, 'sekop', .05, sk); telinga_([tuple(C + p) for p in ((.17, -.02), (.27, .100), (.345, .035), (.36, -.15), (.18, -.13))], .026, .136, 'sekop', .04, sk); bos_ = Z3(0, F_); pin(F_, .246, .032, 'sekop')
g0 = C + (-.225, -.872); GG = np.array([(-.185, -.014), (-.09, .018), (.02, .042), (.075, .042), (.075, -.030), (.02, -.036), (-.09, -.034), (-.18, -.026)]) + g0; h.tambah([ubah(ekstrusi(GG[::-1], .078, .008, n=1), RZ, (x, 0, 0)) for x in np.linspace(-.345, .345, 5)], logam('#a7a59f', .36, .12, kotor=.4), 'sekop', kepadatan=.7, bayang=False)
# tanah galian: gundukan dalam sekop dan gumpalan jatuh
def tnh(P, N, px, info): n = len(P); v, f = fbm(P / .09, 4, 3), fbm(P / .018, 3, 7); w = campur(np.tile(lin('#7a5232'), (n, 1)), lin('#4b301c'), np.clip(.45 + .9 * v, 0, 1)) * (1 + .25 * f)[:, None]; return dict(warna=np.clip(w, 0, 1), kasar=np.full(n, .97), logam=np.zeros(n))
tt = lambda P: .012 * fbm(P / .03, 4, 5); M = Medan().tambah(elips(Z3(0, C + (.16, -.52)), (.350, .315, .315))); M.tambah(elips(Z3(.08, C + (-.10, -.50)), (.26, .25, .15)), .10); M.tambah(elips(Z3(-.14, C + (-.06, -.62)), (.18, .15, .14)), .10); M.geser(lambda P: .030 * fbm(P / .11, 3, 9)); M.iris(prisma(np.asarray(haluskan_jalur([tuple(p) for p in np.vstack([dl[6:-3] * 1., [C + (-.32, -.80), C + (-.36, -.45), C + (-.26, -.18)]])], 1)), -.350, .350, .01, 'x'), .02); h.sdf(M, .020, 800, tnh, 'tanah', kepadatan=.8, tinggi=tt, bayang=False)
for i in range(1, 7): M = Medan().tambah(elips((0, .3, 2.2), np.array([.12, .085, .10]) * (.75 + .09 * i), roty(i))); M.geser(lambda P, i=i: .022 * fbm(P / .06, 3, 20 + i)); h.sdf(M, .018, 110, tnh, 'gumpal_%d' % i, kepadatan=.6, tinggi=tt, bayang=False)
# slang hidrolik dan pipa sepanjang lengan
def dua_tulang(t0, t1, i0, i1):
    def f(V): u = ss((t0(V) - i0) / (i1 - i0)); W = np.zeros((len(V), len(h.r.nama))); W[:, h.r.idx[t1[0]]] = 1 - u; W[:, h.r.idx[t1[1]]] = u; return W
    return f
h.tambah([sapu([Z3(x, p) for p in (JB + NB * (qB + .030))[6:23]], lingkaran(.013, 6)) for x in (-.085, -.050, .050, .085)], bs, 'lengan1', kepadatan=.4, bayang=False)
sl = karet('#191a1c', .6); pB = (JB + NB * (qB + .030))[22]
for x in (-.085, .085): h.b.tambah(sapu(haluskan_jalur([Z3(x, pB), Z3(x, pB + (.16, .05)), Z3(x * 1.5, B + (-.20, .30)), Z3(x * 1.55, B + (-.02, .26)), Z3(x * 1.45, B + (.06, .10)), Z3(x * 1.45, B + (.10, -.06))], 6), lingkaran(.016, 7)), sl, tulang=dua_tulang(lambda V: V[:, 2], ('lengan1', 'lengan2'), B[0] - .30, B[0] + .06), kepadatan=.5, bayang=False)
for x in (-.070, 0, .070): pA = (JB + NB * (qB + .030))[6]; h.b.tambah(sapu(haluskan_jalur([(x, 1.00, .30), (x, 1.30, .26), (x, 1.62, .34), Z3(x, pA + (-.10, -.16)), Z3(x, pA)], 6), lingkaran(.017, 7)), sl, tulang=dua_tulang(lambda V: V[:, 1], ('rumah', 'lengan1'), 1.15, 1.85), kepadatan=.5, bayang=False)
lampu(Z3(.175, (1.78, 2.80)), 'lengan1', (0, -.55, 1), .050); h.tambah(silin(Z3(.12, (1.76, 2.82)), Z3(.18, (1.755, 2.82)), .014, bevel=.002, sisi=10), ht, 'lengan1', kepadatan=.4, bayang=False)
ba = Bahan('asap', '#c9cbcd', 1., 0., tembus=.32)
for i in (1, 2, 3): j = asap_bola(np.random.default_rng(i + 4), 6, .085); q = Jala(j.V + (-.62, 2.20, -1.02), j.F, j.N, ba); q.tulang = 'asap_%d' % i; h.b.bening.append(q)
h.fps = 24; h.rakit(1792, 1152, q=80)
for b, j in list(zip(h.b.L, h.b.jala)):
    if b['tulang'] == 'keping_kiri_00': h.jala += [Jala((j.V - c0) @ rotx(a - a0).T + p, j.F, j.N @ rotx(a - a0).T, j.bahan, j.UV).kaku(h.r.idx[n]) for n, (p, a) in P0.items() if n != 'keping_kiri_00']
print('segitiga', sum(len(j.F) for j in h.jala))
# ---------------------------------------------------------------- gerak
from tarung import bidik
r2 = lambda a, v: np.array([v[0] * np.cos(a) - v[1] * np.sin(a), v[1] * np.cos(a) + v[0] * np.sin(a)])         # rotx(-a) pada (z, y)
rx = lambda a: (lambda v: np.array([v[0] * np.cos(a) + v[1] * np.sin(a), v[1] * np.cos(a) - v[0] * np.sin(a)]))   # rotx(a) pada (z, y)
def lengan(R, a, b, c):
    """a, b, c = putaran lengan1, lengan2, sekop (rad). Silinder, engkol, dan sambungan dihitung dari letak pin."""
    f1, f2, f3 = rx(a), rx(a + b), rx(a + b + c); B1 = A + f1(B - A); C1 = B1 + f2(C - B); q = {'rumah': lambda p: p, 'lengan1': lambda p: A + f1(p - A), 'lengan2': lambda p: B1 + f2(p - B), 'sekop': lambda p: C1 + f3(p - C)}
    Fl = C + rx(c)(F_ - C); El = simpul(D_, Fl); an = lambda v: np.arctan2(v[1], v[0]); e = an(E_ - D_) - an(El - D_); s = an(F_ - E_) - an(Fl - El); w = lambda x: (x + np.pi) % TAU - np.pi; e, s = w(e), w(s); R['lengan1'], R['lengan2'], R['sekop'] = rotx(a), rotx(b), rotx(c); R['engkol'], R['sambung'] = rotx(e), rotx(s - e); E1 = q['lengan2'](El)
    sud = {'rumah': 0, 'lengan1': a, 'lengan2': a + b, 'engkol': a + b + e}
    for k in ('h1', 'h2', 'h3'): p0, p1, t0, t1 = PH[k]; u, v = q[t0](p0), (E1 if t1 == 'engkol' else q[t1](p1)); g = w(an(p1 - p0) - an(v - u)); R['silinder_' + k] = rotx(g - sud[t0]); R['batang_' + k] = rotx(g - sud[t1]); PJ.setdefault(k, []).append(np.linalg.norm(v - u) / np.linalg.norm(p1 - p0))
    return R
PJ = {}; L1, L2 = np.linalg.norm(B - A), np.linalg.norm(C - B); aAB, aBC = np.arctan2(*(B - A)[::-1]), np.arctan2(*(C - B)[::-1])
def ik(cz, cy, phi):
    """Letak pin sekop (z, y) dan sudut dunia sekop -> (a, b, c)."""
    d = np.array([cz, cy]) - A; L = min(np.linalg.norm(d), (L1 + L2) * .995); t = np.arctan2(d[1], d[0]); k = np.arccos((L1 ** 2 + L * L - L2 ** 2) / (2 * L1 * L)); a1 = t + k; Bq = A + L1 * np.array([np.cos(a1), np.sin(a1)]); a2 = np.arctan2(*(np.array([cz, cy]) - Bq)[::-1]); a = aAB - a1; ab = aBC - a2; ab = (ab + np.pi) % TAU - np.pi; return a, ab - a, phi - ab
KEP = np.vstack([lu, [g0 + (-.185, -.026)]]) - C; rendah = lambda p: min(rx(p)(v)[1] for v in KEP)
def asap(t, D, kuat=1., lama=1.6):
    R, T = {}, {}
    for i in range(3): n = max(1, round(D / lama)); a = (t / D * n + i / 3.) % 1.; s = kuat * (.35 + 1.3 * a) * ss(a / .12) * ss((1 - a) / .45); R['asap_%d' % (i + 1)] = roty(TAU * a + i) * max(s, .001); T['asap_%d' % (i + 1)] = np.array([.03 * np.sin(5 * a + i), .02 + .60 * a, -.12 * a ** 1.4])
    return R, T
def dasar(t, D, kuat=1., putar_l=1.):
    R, T = asap(t, D, kuat); T['bodi'] = np.array([0, .0022 * np.sin(TAU * round(8 * D) / D * t), 0]); R['lampu_putar'] = roty(TAU * round(D * putar_l) / D * t); [tersembunyi(R, T, 'gumpal_%d' % i) for i in range(1, 7)]; tersembunyi(R, T, 'tanah'); return R, T
def rantai(R, T, k):
    """Rantai maju k keping (k bulat di akhir klip)."""
    for q in SISI:
        for i in range(NK): n = 'keping_%s_%02d' % (q, i); z, y, a = jalur((i + k) / NK); p, a_ = P0[n]; R[n] = rotx(a - a_); T[n] = np.array([0, y - p[1], z - p[0 + 2]])
        R['roda_gigi_' + q] = rotx(TAU * k / 11); R['roda_pandu_' + q] = rotx(TAU * k / 11)
    return R, T
S_ = lambda u, k=1, f=0.: np.sin(TAU * k * u + f)
def diam(t, u): R, T = dasar(t, 4., .8); return lengan(R, .006 * S_(u), .008 * S_(u, 1, 1.), .012 * S_(u, 1, 2.)), T
klip(h, 'Diam', 4., diam)
def melaju(t, u):
    D = 6.; R, T = dasar(t, D, 1.15); rantai(R, T, 33 * u); R['bodi'] = euler((.006 * S_(u, 4), 0, .005 * S_(u, 3, .5))); T['bodi'] = np.array([0, .006 * S_(u, 8) + .0022 * S_(u, 47), 0]); R['rumah'] = roty(.05 * S_(u)); a, b, c = ik(2.40, 1.52, .55); e = 1.
    return lengan(R, a * e + .010 * S_(u, 4, .6), b * e + .008 * S_(u, 4, 1.2), c * e + .010 * S_(u, 4, 2.)), T
klip(h, 'Melaju', 6., melaju, False)
# menggali: turun -> menancap -> menarik sambil melipat -> mengangkat -> berputar -> menumpahkan -> kembali
KT = [(0, 2.72, 1.24, 0., 0.), (.4, 2.72, 1.24, 0., 0.), (2.0, 3.70, 1.45, -.90, 0.), (2.8, 3.72, .80, -.92, 0.), (3.9, 3.05, .90, -.25, 0.), (4.9, 2.45, .93, .62, 0.), (5.5, 2.35, 1.12, 1.10, 0.), (6.8, 2.70, 2.05, 1.08, .25), (8.2, 3.20, 2.20, 1.02, 1.30), (8.7, 3.25, 2.18, .95, 1.35), (9.8, 3.35, 2.15, -.95, 1.35), (10.4, 3.32, 2.17, -1.00, 1.35), (12.0, 3.00, 1.80, -.30, .45), (13.2, 2.72, 1.24, 0., 0.), (13.6, 2.72, 1.24, 0., 0.)]
KT = np.array(KT); fk_ = PchipInterpolator(KT[:, 0], KT[:, 1:])
def menggali(t, u):
    D = 13.6; R, T = dasar(t, D, 1.2); z, y, p, yw = fk_(t); y = max(y, -rendah(p) + .012); s = float(ss((t - 3.2) / 1.9) * ss((9.75 - t) / .55)); g = float(ss((t - 2.8) / .3) * ss((5.4 - t) / .5)); R['rumah'] = roty(yw); T['bodi'] = T['bodi'] + np.array([0, .004 * g * np.sin(TAU * 5 * t), 0]); R['bodi'] = rotx(.006 * g)
    if s > .01: R['tanah'] = np.eye(3) * (.35 + .65 * s); o = float(ss((t - 9.1) / .65)); T['tanah'] = np.array([0, -.10 * o, -.24 * o])
    a, b, c = ik(z, y, p); lengan(R, a, b, c); C_ = np.array([z, y]); q = C_ + rx(p)(np.array([-.12, -.55])); w = roty(yw) @ np.array([0, q[1], q[0]])
    for i in range(1, 7):
        t0 = 9.20 + .11 * i; x = t - t0; n = 'gumpal_%d' % i; T[n] = np.array([0, 0, 0]); R[n] = np.eye(3) * .001
        if 0 < x < 2.4: px, pz = .20 * np.sin(i * 2.4), .16 * np.cos(i * 1.9); y0 = 1.55; yj = max(y0 - 4.9 * x * x, .07 + .035 * (i % 3)); s_ = float(ss(x / .10) * ss((2.4 - x) / .6)) * (1.25); w_ = roty(1.35) @ np.array([px, 0, 3.62 + pz]); R[n] = roty(i) @ rotx(min(x, .5) * 3) * max(s_, .001); T[n] = np.array([w_[0], yj, w_[2]]) - (0, .3, 2.2)
        else: R[n] = roty(i) @ rotx(0 if x <= 0 else 1.5) * .001; T[n] = (roty(1.35) @ np.array([0, 0, 3.62]) + (0, 1.5, 0)) * (1 if x <= 0 else 0) + (np.array([0, -.3, 0]) if x > 0 else 0) - (np.array([0, .3, 2.2]) if x <= 0 else 0)
    return R, T
klip(h, 'Menggali', 13.6, menggali, False)
def putar_b(t, u): D = 8.; R, T = dasar(t, D, 1.1); yw = TAU * float(PchipInterpolator([0, .3, 1.4, 6.6, 7.7, 8.], [0, 0, .06, .94, 1, 1])(t)); R['rumah'] = roty(yw); m = float(ss((t - .1) / 1.2) * ss((7.9 - t) / 1.2)); a, b, c = ik(2.72 - .15 * m, 1.24 + .45 * m, .50 * m); return lengan(R, a, b, c), T
klip(h, 'Memutar Badan', 8., putar_b)
h.simpan('ekskavator', 'Ekskavator'); print('panjang silinder (x pose diam):', {k: (round(min(v), 2), round(max(v), 2)) for k, v in PJ.items()})
