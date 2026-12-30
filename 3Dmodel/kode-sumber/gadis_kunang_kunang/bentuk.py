# bentuk.py - semua bagian tokoh "Gadis Kunang-kunang"
from dasar import *; from dasar import _poli2; import trimesh
B = []                                                              # daftar bagian
def bagian(nama, V, T, N, W, warna, uv=None, tex="kain", garis=.0016, rapat=1.0, **x):
    B.append(dict(nama=nama, V=V, T=np.asarray(T), N=N, W=W / W.sum(1, keepdims=True), warna=warna, uv=uv, tex=tex, garis=garis, rapat=rapat, **x))
def kerucut(prof, zc=None, k=0):
    """badan lonjong: prof = [(y, a, b[, zc])...]"""
    Y = [p[0] for p in prof]; a_, b_ = [p[1] for p in prof], [p[2] for p in prof]; z_ = [p[3] if len(p) > 3 else 0 for p in prof]; m = max(a_ + b_) + .02
    def f(P):
        y = P[..., 1]; s = y.shape; y = np.clip(y, min(Y), max(Y)).ravel(); a, b, z = (interp(y, Y, q).reshape(s) for q in (a_, b_, z_)); x, w = P[..., 0], P[..., 2] - z; q = np.hypot(x / a, w / b); g = np.hypot(x / a ** 2, w / b ** 2); d = np.where(q < 1e-6, -np.minimum(a, b), q * (q - 1) / np.maximum(g, 1e-9)); return np.maximum(d, np.maximum(P[..., 1] - max(Y), min(Y) - P[..., 1]))
    return Bentuk(f, (-m, min(Y), -m), (m, max(Y), m))
def medan(f, lo, hi): return Bentuk(f, lo, hi)

TORSO = [(.78, .128, .108, .004), (.86, .114, .098, .008), (.905, .112, .098, .010), (.97, .114, .100, .012), (1.03, .121, .106, .013), (1.08, .122, .098, .008), (1.115, .108, .082, .002), (1.145, .072, .064, -.004), (1.175, .055, .056, -.008), (1.215, .056, .058, -.010)]
torso = kerucut(TORSO)
def bahu_(r, x=.112, y=1.104): return kapsul((-x, y, -.002), (x, y, -.002), r)

# ================================================================= KULIT (kepala, leher, dada)
C0 = A(0, 1.365, -.012)
tengkorak = elips(C0, (.101, .110, .114)).atau(elips((0, 1.283, .016), (.077, .080, .080)), .05).atau(elips((0, 1.216, .052), (.030, .022, .032)), .045).atau(elips((0, 1.345, .062), (.070, .050, .036)), .04)
muka_ = tengkorak.atau(elips((0, 1.287, .103), (.009, .010, .014)), .02)
for sd in (-1, 1): muka_ = muka_.atau(elips((sd * .098, 1.312, -.026), (.010, .026, .018), (0, sd * 18, sd * -8)), .008).kurang(elips((sd * .110, 1.313, -.019), (.008, .016, .010)))
leher = kapsul((0, 1.12, -.004), (0, 1.25, -.006), .040, .037).atau(elips((0, 1.105, .012), (.070, .045, .060)), .03)
def rongga_f(P):                                                     # wajah bawah di balik topeng dibuat cekung gelap
    x, y, z = P[..., 0], P[..., 1], P[..., 2]; return np.maximum(np.maximum(.030 - z, y - 1.268), 1.150 - y)
rongga = medan(rongga_f, (-.12, 1.15, .03), (.12, 1.268, .2)).dan(tengkorak.tebal(.02))
isi_rongga = elips((0, 1.262, .022), (.066, .054, .060))
kulit = muka_.kurang(rongga).atau(isi_rongga.dan(tengkorak.tebal(-.006)), 0).atau(leher, .02)
V, T, N = sdf(kulit, .0030, 6000); bagian("kulit", V, T, N, w_leher(V), "kulit", tex="wajah", garis=.0015)

# ================================================================= TOPENG
mx = lambda *a: np.maximum.reduce(np.broadcast_arrays(*a)); mn = lambda *a: np.minimum.reduce(np.broadcast_arrays(*a))
R2 = lambda rx, ry: ((rx / 5 - 107) * PX, (678 - ry / 5) * PX)          # koordinat potongan gambar acuan -> meter
def cermin2(L): return L + [(-x, y) for x, y in reversed(L)]
MULUT_DLM = [R2(*p) for p in ((455, 655), (468, 634), (492, 634), (530, 643), (580, 633), (596, 633), (610, 655), (596, 672), (565, 668), (530, 662), (497, 668), (468, 674))]
MULUT_DLM = [((x + (-1 if x < 0 else 1) * abs(xm)) / 2 if 0 else x, y) for (x, y), xm in zip(MULUT_DLM, [0] * 12)]
mulut2 = _poli2(MULUT_DLM); LIP = .0048
def rahang_y(x): return 1.2385 + .030 * sst(np.abs(x), .030, .082)       # garis belah rahang
def atas_topeng(x): x = np.abs(x); return 1.3005 - .0165 * sst(x, .002, .034) + .004 * sst(x, .045, .078)
dasar_t = tengkorak.tebal(.0085).atau(kapsul((0, 1.300, .096), (0, 1.276, .123), .010, .0125), .022).atau(elips((0, 1.252, .098), (.040, .010, .012)), .02).atau(elips((0, 1.208, .078), (.026, .016, .018)), .018).atau(elips((-.050, 1.268, .068), (.018, .012, .016)), .02).atau(elips((.050, 1.268, .068), (.018, .012, .016)), .02)
for sd in (-1, 1): dasar_t = dasar_t.kurang(elips((sd * .0125, 1.272, .124), (.0055, .0035, .008)))
def bibir_f(P): return np.abs(mulut2(P[..., 0], P[..., 1]) - LIP / 2) - LIP / 2
def topeng_f(P):
    x, y, z = P[..., 0], P[..., 1], P[..., 2]; d = dasar_t(P); b = bibir_f(P); d = smin(d, mx(d - .0030, b), .002); lub = mx(-mulut2(x, y), -(z - .02)) * -1; lub = mx(mulut2(x, y), .03 - z); return mx(d, -lub, .012 - z - .10 * (np.abs(x) - .03), -(dasar_t(P) + .0075))
tl, th = A(-.11, 1.18, -.0), A(.11, 1.315, .15)
atas = medan(lambda P: mx(topeng_f(P), P[..., 1] - atas_topeng(P[..., 0]), rahang_y(P[..., 0]) + .0004 - P[..., 1]), tl, th)
bawah = medan(lambda P: mx(topeng_f(P), P[..., 1] - rahang_y(P[..., 0]) + .0004), tl, th)
V, T, N = sdf(atas, .0021, 4600); bagian("topeng", V, T, N, satu(len(V), "kepala"), "topeng", garis=.0012, rapat=3.0)
V, T, N = sdf(bawah, .0021, 3400); bagian("topeng_rahang", V, T, N, satu(len(V), "rahang"), "topeng", garis=.0012, rapat=3.0)
# gigi: runcing, taring di sudut
def permukaan_z(b, x, y, z0=.2):
    P = np.array([[x, y, z0]]); 
    for _ in range(60): P[0, 2] -= max(-.01, min(.02, float(b(P)[0]))) * .8
    return P[0, 2]
G = []
for atas_, t_ in ((True, "kepala"), (False, "rahang")):
    J = []
    for i, x in enumerate(np.linspace(-.0300, .0300, 9)):
        tar = i in (1, 7); y0 = 1.2385 + (.0085 if atas_ else -.0085); pj = .0105 if tar else .0078; y1 = y0 - pj if atas_ else y0 + pj; za, zb = permukaan_z(dasar_t, x, 1.2525 if atas_ else 1.2255) - .0105, permukaan_z(dasar_t, x, y1) - .0062; ar = A(x * .5, 0, 1); ar /= np.linalg.norm(ar); r = .0044; x_ = x + (0 if atas_ else .0018 * np.sign(x))
        J.append(helai([(x_, y0 + (.006 if atas_ else -.006), za), (x_, (y0 + y1) / 2, (za + zb * 2) / 3), (x_ * .985, y1, zb)], [r * .95, r, r * .75, .0004], [.0026, .0030, .0022, .0004], np.tile(ar, (5, 1)), 5, 5, 1.0))
    V, T, _ = gabung(*J); V, T, N, _ = normal_halus(V, T); bagian("gigi_" + t_, V, T, N, satu(len(V), t_), "gigi", garis=0, rapat=1.0)
# tali topeng ke telinga
for n, sd in SISI:
    V, T, u = pipa([(sd * .078, 1.262, .016), (sd * .092, 1.270, -.010), (sd * .101, 1.292, -.036), (sd * .097, 1.318, -.046)], .0022, 9, 6); V, T, N, _ = normal_halus(V, T); bagian("tali_topeng", V, T, N, satu(len(V), "kepala"), "hitam", garis=0, rapat=.4)

# ================================================================= RAMBUT
rng = np.random.default_rng(7); CR = A(0, 1.366, -.010); RR = A(.1165, .1250, .1290)
def bl(az, el, off=0.0):                                               # titik di atas kepala; az 0 = depan, + = kiri tokoh (+X)
    a, e = math.radians(az), math.radians(el); return CR + (RR + off) * A(math.sin(a) * math.cos(e), math.sin(e), math.cos(a) * math.cos(e))
def luar(p): q = (p - (CR + A(0, min(0, p[1] - CR[1]), 0))) / RR ** 2; return q / np.linalg.norm(q)
def rambut(nama, titik, w, d, n=12, m=7, garis=.0014, bobot_=None, acuan=luar, lipat=.4):
    V, T, uv = helai(titik, w, d, acuan, n, m, lipat); V, T, N, _ = normal_halus(V, T); bagian(nama, V, T, N, (bobot_ or w_rambut)(V), "rambut", uv=uv, tex="rambut", garis=garis)
kep = lambda V: satu(len(V), "kepala")
# kulit kepala berambut
nu, nv = 13, 28; V = []
for i in range(nu):
    for j in range(nv):
        az = 360 * j / nv; a_ = abs((az + 180) % 360 - 180); eb = np.interp(a_, [0, 35, 60, 85, 110, 180], [24, 16, -8, -30, -46, -50]); el = 90 + (eb - 90) * i / (nu - 1); V.append(bl(az, el, -.006 + .0165 * float(sst(el, 62, 84))))
V = np.array(V); T = pal(V - CR, kisi(nu, nv, True)); T = T[[len(set(map(tuple, np.round(V[t], 7)))) == 3 for t in T]]; V, T, N, _ = normal_halus(V, T); bagian("rambut_dasar", V, T, N, kep(V), "rambut", uv=np.zeros((len(V), 2)), tex="rambut", garis=0)
mhk = (0, 88)
# lapisan bawah belakang: ujung toska
for i, az in enumerate(np.linspace(84, 276, 17)):
    j = rng.uniform(-1, 1, 4); a = math.radians(az); r = lambda y, k: A(math.sin(a) * .1165 * k, y, -.010 + math.cos(a) * .124 * k); dz = 7 * j[0]; b = math.radians(az + dz); r2 = lambda y, k: A(math.sin(b) * .1165 * k, y, -.010 + math.cos(b) * .124 * k); ye = 1.196 + .012 * j[1] + .012 * abs(math.sin(a))
    rambut("rambut_blk", [bl(az, 28, -.002), bl(az, 4, .002), r(1.305, 1.03), r2(1.250, 1.00 + .03 * j[2]), r2(ye + .012, .93 + .05 * j[2]), r2(ye - .006, .97 + .10 * j[3])], [.016, .026, .028, .026, .017, .0008], [.006, .011, .013, .012, .008, .0008], 13)
# lapisan atas belakang & samping dari ubun-ubun ke kepang
for i, az in enumerate(np.linspace(58, 302, 17)):
    j = rng.uniform(-1, 1, 2); e_ = 6 + 5 * math.cos(math.radians(az)); rambut("rambut_ats", [bl(az * .9 + 18, 87, .0110), bl(az + 6, 76, .0115), bl(az + 3 * j[0], 60, .0100), bl(az, 37, .0085), bl(az, 12, .0055), bl(az, -14, -.004)], [.004, .012, .022, .027, .027, .020], [.002, .006, .008, .010, .009, .0015], 12, bobot_=kep)
# poni: ujung mengikuti gambar acuan
PONI = [(-46, -52, (365, 428), .0135), (-33, -30, (432, 432), .0170), (-19, -20, (500, 440), .0165), (-7, -3, (522, 470), .0150), (7, 6, (556, 468), .0150), (19, 15, (588, 432), .0165), (32, 40, (703, 452), .0140), (46, 50, (722, 520), .0150)]
for k, (a0, a1, (rx_, ry_), w) in enumerate(PONI):
    x, y = R2(rx_, ry_); z = -.010 + .1290 * math.sqrt(max(0, 1 - (x / .1165) ** 2)) * math.sqrt(max(.2, 1 - ((y - 1.366) / .150) ** 2)) + .002; up = .004 + .0035 * (k % 2)
    rambut("poni", [bl(a0 * .5, 86, .0095), bl(a0 * .75, 74, up + .0055), bl(a0 * .9, 60, up + .0055), bl(a0, 40, up + .010), bl((a0 + a1) / 2, 18, up + .010), (x * 1.02, y + .020, z + .006), (x, y, z - .001)], [.004, w * .6, w * .95, w * 1.18, w * 1.15, w * .72, .0006], [.002, .006, .008, .010, .009, .006, .0006], 15, bobot_=kep)
for a0, tip in ((-60, (400, 445)), (12, (470, 455)), (24, (606, 446))):   # helai tipis pengisi
    x, y = R2(*tip); z = .112 * math.sqrt(max(0, 1 - (x / .1165) ** 2)) + .004; rambut("poni", [bl(a0 * .8, 66, .010), bl(a0, 40, .015), (x * 1.05, y + .035, z + .008), (x, y, z)], [.003, .008, .007, .0005], [.003, .006, .005, .0005], 11, bobot_=kep)
# helai samping depan (membingkai topeng), ujung toska
for n, sd in SISI:
    for (az, x1, z1, x2, z2, ye, w) in ((60, .104, .062, .086, .072, 1.178, .0165), (73, .111, .040, .101, .050, 1.200, .0150)):
        rambut("rambut_smp", [bl(sd * az * .7, 72, .006), bl(sd * az * .95, 46, .014), bl(sd * az, 16, .013), (sd * x1, 1.318, z1), (sd * (x1 - .002), 1.265, z1 + .006), (sd * x2, 1.215, z2), (sd * (x2 + (.004 if az == 60 else -.012)), ye, z2 - .004)], [.005, .018, .022, w * 1.12, w * 1.05, w * .75, .0006], [.003, .009, .011, .010, .009, .007, .0006], 16)
    # helai luar bergelombang, ujung melentik ke luar
    for (z0, dx, ye, w) in ((-.018, .018, 1.236, .0120), (-.052, .010, 1.222, .0135)):
        rambut("rambut_smp", [bl(sd * 96, 26, .006), (sd * .121, 1.356, z0), (sd * (.119 + dx * .3), 1.318, z0 - .004), (sd * (.128 + dx), 1.280, z0 - .006), (sd * (.122 + dx * .7), 1.250, z0 - .004), (sd * (.140 + dx), ye, z0 - .010)], [.010, .015, .013, w, w * .8, .0006], [.004, .008, .009, .009, .007, .0006], 16)
    # kepang dari pelipis ke belakang
    J = []; K = 13
    for i in range(K):
        t = i / (K - 1); az = sd * (74 + 88 * t); el = 11 - 15 * t; p = bl(az, el, .0165); q = bl(sd * (74 + 88 * t + 5), el - 1, .0165); tg = q - p; tg /= np.linalg.norm(tg); o = luar(p); sm = np.cross(o, tg); k = 1 if i % 2 else -1; ar = tg * .82 + sm * k * .57 * sd; ar /= np.linalg.norm(ar); s2 = np.cross(ar, o); R = np.stack([s2 / np.linalg.norm(s2), ar, np.cross(s2 / np.linalg.norm(s2), ar)], 1); f = 1 - .25 * t
        J.append(elip_jaring(p + sm * k * .0066 * sd, (.0108 * f, .0205 * f, .0105 * f), R, 7, 8))
    V, T, u = gabung(*J); V, T, N, _ = normal_halus(V, T); bagian("kepang", V, T, N, kep(V), "rambut", uv=u, tex="rambut", garis=.0013)
    # ekor kepang di belakang, melengkung dan berujung toska
    p = bl(sd * 166, -8, .010); rambut("rambut_blk", [bl(sd * 150, -4, .006), p, p + A(sd * -.006, -.040, -.004), p + A(sd * .010, -.078, -.002), p + A(sd * .006, -.108, .004), p + A(sd * .026, -.130, -.002)], [.008, .013, .014, .012, .009, .0006], [.006, .010, .010, .009, .006, .0006], 15)
# hiasan rambut (sisi kiri tokoh)
jc = bl(118, 11, .014); o = luar(jc)
def bingkai(o, atas=(0, 1, 0)): s = np.cross(atas, o); s /= np.linalg.norm(s); return np.stack([s, np.cross(o, s), o], 1)
Rj = bingkai(o); V, T, u = elip_jaring(jc, (.0135, .0175, .0075), Rj, 7, 10); V, T, N, _ = normal_halus(V, T, 30); bagian("permata", V, T, N, kep(V), "permata", garis=.0011, rapat=1.5)
KR = [(jc + A(.030, .040, -.012), A(.45, .85, -.28)), (jc + A(.040, -.004, -.022), A(.92, .05, -.40))]
J, K2 = [], []
for c, a_ in KR:
    a_ = a_ / np.linalg.norm(a_); J.append(putar_jaring([(0, -.0190), (.0085, -.003), (.0070, .006), (0, .0220)], c, 6, arah(a_))); m0 = jc + o * .004 + (c - jc) * .15; e = c - a_ * .018
    for t in (.12, .42, .72, 1.0): K2.append(elip_jaring(m0 + (e - m0) * t, (.0032,) * 3, None, 5, 7))
    K2.append(pipa([m0, (m0 + e) / 2, e], .0012, 3, 5))
V, T, u = gabung(*J); V, T, N, _ = normal_halus(V, T, 25); bagian("permata", V, T, N, kep(V), "permata", garis=.0011, rapat=1.5)
V, T, u = gabung(*K2); V, T, N, _ = normal_halus(V, T); bagian("manik", V, T, N, kep(V), "emas_tua", garis=.0007, rapat=.8)
g0 = POS["jepit"] = jc + A(.010, -.018, .002); J = []
for i in range(5): J.append(elip_jaring(g0 + A(0, -.0065 * i, 0), (.0030, .0034, .0030), None, 5, 7))
V, T, u = gabung(*J); V, T, N, _ = normal_halus(V, T); bagian("manik", V, T, N, satu(len(V), "jepit"), "emas_tua", garis=.0007, rapat=.8)
V, T, u = putar_jaring([(0, .014), (.0020, .010), (.0058, -.003), (.0062, -.008), (.0040, -.0135), (0, -.0155)], g0 + A(0, -.046, 0), 8); V, T, N, _ = normal_halus(V, T, 40); bagian("permata", V, T, N, satu(len(V), "jepit"), "permata", garis=.0010, rapat=1.5)

# ================================================================= KIMONO ATAS + KERAH
def jarak_garis(P, a, b):                                                 # jarak bertanda (kiri +) ke garis a->b di bidang XY
    a, b = A(*a), A(*b); d = (b - a) / np.linalg.norm(b - a); return (P[..., 0] - a[0]) * -d[1] + (P[..., 1] - a[1]) * d[0]
XV = 1.103                                                              # titik silang kerah
L_ats = ((.041, 1.168), (0, XV), (-.068, .975))                       # kerah luar (sisi kiri tokoh, menutup di atas)
def d_ats(P): return np.where(P[..., 1] > XV, jarak_garis(P, (.041, 1.168), (0, XV)), jarak_garis(P, (0, XV), (-.068, .975)))        # + = sisi kain (kiri tokoh)
def d_bwh(P): return -jarak_garis(P, (-.041, 1.168), (.030, 1.0555))                                                                     # + = sisi kanan tokoh
def buka_v(P, ins=0.0): return mn(d_ats(P), d_bwh(P)) - ins                # < 0 = di luar kain (bukaan V): kain ada bila salah satu > 0
def buka_V(P, ins=0.0): return -mx(d_ats(P) + ins, d_bwh(P) + ins)          # < 0 = ada kain
dada = torso.atau(bahu_(.050), .045)
for sd in (-1, 1): dada = dada.atau(elips((sd * .044, 1.030, .068), (.052, .046, .044)), .05)
leher_lubang = kapsul((0, 1.10, -.008), (0, 1.30, -.010), .0455)
def depan(P): return sst(P[..., 2], -.015, .035)
def tinggi_kerah(P, t): return t + .022 * sst(-P[..., 2], -.03, .06)
def kimono_f(P): v = np.where(P[..., 2] > .0, buka_V(P, -.004), -1); return mx(dada(P), v, P[..., 1] - 1.166, .80 - P[..., 1])
kim = medan(kimono_f, (-.17, .80, -.12), (.17, 1.18, .15))
for n, sd in SISI: b1 = SENDI[n][0]; d = ARAH[n]; kim = kim.atau(kapsul(b1 - d * .02, b1 + d * (.115 if sd > 0 else .03), .048, .046), .03)
kim = kim.kurang(leher_lubang)
V, T, N = sdf(kim, .0046, 4600); q = (V[:, 1] > .86)
W = np.where((V[:, 0] * -1 > 0)[:, None], w_lengan(V, -1), w_lengan(V, 1)); ln_ = np.min([kapsul(SENDI[n][0], SENDI[n][0] + ARAH[n] * .20, .048, .046)(V) for n, _ in SISI], 0); W = campur(w_batang(V), W, sst(np.abs(V[:, 0]), .05, .09) * sst(torso(V) - ln_, -.030, .012)); bagian("kimono_atas", V, T, N, rapikan(W, T, 5), "kimono_atas", rapat=1.15)
def kerah(ofs, d_, lebar, y0, tk, ins):
    def f(P):
        x, y, z = P[..., 0], P[..., 1], P[..., 2]; g = d_(P) + ins; dp = mx(-g, g - lebar); bk = mx(1.140 - (.010 if ins else 0) - y - .02 * 0, -1); m = np.where(z > .012, dp, np.where(z > -.02, mn(mx(dp, -1), mx(1.150 - y, -d_(P) - .02)), bk)); s = 1 if d_ is d_ats else -1; sisi_ = np.where(z > -.02, -s * x - (.075 if 1 else 0), -1); m = (mx(m, np.where((z > .0) & (y < XV + .01), d_bwh(P) - .006, -1)) if ins else m) if d_ is d_ats else mx(m, np.where(z > .0, d_ats(P) - .012, -1)); m = np.where(z < .020, mx(m, np.abs(x) - .076), m); return mx(dada(P) - ofs, m, y - tinggi_kerah(P, tk), y0 - y, np.where((z > .0) & (y > XV + .002), -s * x, -1))
    return medan(f, (-.12, y0, -.10), (.12, 1.215, .16)).kurang(leher_lubang)
for nm, ofs, d_, lb, y0, tk, ins, w in (("juban_kanan", .0012, d_bwh, .030, 1.086, 1.178, .0105, "juban"), ("juban_kiri", .0030, d_ats, .030, 1.086, 1.178, .0105, "juban"), ("kerah_kanan", .0050, d_bwh, .034, 1.02, 1.170, 0, "kerah"), ("kerah_kiri", .0085, d_ats, .036, .975, 1.170, 0, "kerah")):
    V, T, N = sdf(kerah(ofs, d_, lb, y0, tk, ins), .0023, 2600); W = campur(satu(len(V), "badan"), satu(len(V), "kepala"), sst(V[:, 1], 1.15, 1.23) * .30); bagian(nm, V, T, N, W, w, rapat=1.6, sisi=d_, ins=ins, garis=.0013)

# ================================================================= KIMONO BAWAH, ROK LIPIT
def tabung_kain(Y0, hem, prof, tebal, nt=72, ny=11, lipat=None, tajam=180):
    """kain melingkar badan dua lapis (luar + dalam); hem(th) = tinggi ujung; prof = [(y, a, b, zc)]"""
    th = np.linspace(0, TAU, nt, endpoint=False); Y, a_, b_, z_ = map(list, zip(*prof)); V, U = [], []
    for s in (0, 1):
        for v in np.linspace(0, 1, ny):
            y = Y0 + (np.array([hem(t) for t in th]) - Y0) * v; a, b, z = interp(y, Y, a_), interp(y, Y, b_), interp(y, Y, z_); g = (lipat(th, y, v) if lipat else 0) - s * tebal; V.append(np.stack([(a + g) * np.sin(th), y, z + (b + g) * np.cos(th)], 1)); U.append(np.stack([th / TAU, np.full(nt, v + 2 * s)], 1))
    V = np.concatenate(V); U = np.concatenate(U); a = kisi(ny, nt, True); b = a + ny * nt; k = (ny - 1) * nt; rim = [(k + j, k + (j + 1) % nt, k + ny * nt + (j + 1) % nt) for j in range(nt)] + [(k + j, k + ny * nt + (j + 1) % nt, k + ny * nt + j) for j in range(nt)]
    f = np.cross(V[a[:, 1]] - V[a[:, 0]], V[a[:, 2]] - V[a[:, 0]]); m = V[a].mean(1) * [1, 0, 1]; ok = np.einsum("ij,ij->i", f, m).sum() > 0; a, b = (a, b[:, ::-1]) if ok else (a[:, ::-1], b); T = np.concatenate([a, b, np.array(rim) if not ok else np.array(rim)[:, ::-1]])
    # arah pinggir: samakan dengan normal ke bawah
    r = np.arange(len(a) + len(b), len(T)); fr = np.cross(V[T[r, 1]] - V[T[r, 0]], V[T[r, 2]] - V[T[r, 0]]); T[r] = T[r] if fr[:, 1].sum() < 0 else T[r][:, ::-1]; V2, T2, N, as_ = normal_halus(V, T, tajam); return V2, T2, N, U[as_]
D2 = lambda rx, ry: ((rx / 3 + 100 - 266) * PX, (538 - ry / 3) * PX)
_hx, _hy = zip(*[(-.20, .585), (-.155, .580), (-.120, .592), (-.085, .618), (-.050, .655), (-.044, .660), (-.030, .640), (.010, .606), (.060, .578), (.110, .560), (.155, .553), (.20, .553)])
def hem_kimono(t): x = .178 * math.sin(t); f = sst(math.cos(t), -.2, .25); return float(np.interp(x, _hx, _hy) * f + .560 * (1 - f))
PK = [(.88, .112, .096, .010), (.82, .122, .106, .008), (.76, .143, .128, .004), (.70, .160, .144, .002), (.62, .178, .160, .002), (.54, .190, .172, .002)]
V, T, N, U = tabung_kain(.86, hem_kimono, PK, .0045, 84, 11, lambda th, y, v: .0025 * v * np.sin(9 * th + .8)); bagian("kimono_bawah", V, T, N, w_kain(V), "kimono_bawah", uv2=U, rapat=1.15)
PR = [(.80, .110, .095, .004), (.72, .136, .122, .002), (.62, .160, .148, .002), (.52, .186, .170, .002), (.44, .205, .188, .002)]; NL = 20
def lipit(th, y, v): u = (th / TAU * NL + .5) % 1; z = np.where(u < .86, (u / .86 - .5), (.5 - (u - .86) / .14)); return .0125 * v * z
nt = NL * 6; V, T, N, U = tabung_kain(.79, lambda t: .4470 - .004 * math.cos(t), PR, .0035, nt, 7, lipit, 50); bagian("rok", V, T, N, w_kain(V, .755, .60), "rok", uv2=U, rapat=.8)

# ================================================================= HAORI
HAO = [(1.175, .052, .062, -.018), (1.14, .098, .088, -.016), (1.10, .130, .108, -.012), (1.04, .142, .122, -.010), (.97, .148, .132, -.010), (.90, .152, .136, -.010), (.80, .168, .150, -.010), (.70, .190, .172, -.008), (.60, .212, .190, -.004), (.49, .232, .206, -.002)]
hb = kerucut(HAO).atau(kapsul((-.105, 1.100, -.006), (.105, 1.100, -.006), .064), .05)
LGN = [(.050, 1.168), (.118, 1.166), (.161, 1.146), (.266, 1.018), (.404, .846), (.404, .846), (.256, .766), (.256, .766), (.214, .790), (.205, .840), (.192, .900), (.160, .955), (.100, .985), (.050, 1.03)]
KTG = [(.205, .870), (.250, .836), (.272, .802), (.297, .742), (.297, .742), (.281, .668), (.281, .668), (.226, .678), (.226, .678), (.212, .790)]
def lempeng_l(sd, poli, bag):
    g = _poli2(halus2(poli, 2)); c0 = A(.118, 1.112); q_ = np.array(poli)
    def f(P):
        x, y, z = sd * P[..., 0], P[..., 1], P[..., 2] + .002; s = (x - c0[0]) * ARAH["kiri"][0] + (y - c0[1]) * ARAH["kiri"][1]; t = .024 + .022 * sst(y, .70, .82) if bag else .060 - .010 * sst(s, 0, .22); rr = .014 if bag else .030; q = g(x, y) + rr; u = np.abs(z) - (t - rr); return np.minimum(np.maximum(q, u), 0) + np.hypot(np.maximum(q, 0), np.maximum(u, 0)) - rr
    a, b = q_.min(0), q_.max(0); return Bentuk(f, (a[0] if sd > 0 else -b[0], a[1], -.075), (b[0] if sd > 0 else -a[0], b[1], .075))
kantong = {sd: lempeng_l(sd, KTG, True) for sd in (-1, 1)}
def lengan_h(sd): return lempeng_l(sd, LGN, False).atau(kantong[sd], .012)
def lipatan(P):                                                          # gelombang kain makin ke bawah makin dalam
    x, y, z = P[..., 0], P[..., 1], P[..., 2]; th = np.arctan2(x, z + .01); u = sst(-y, -.98, -.52); return u * (.0065 * np.sin(8 * th + .6) + .003 * np.sin(13 * th + 2.0)) * (np.abs(x) < .30)
hs = hb.atau(lengan_h(1), .012).atau(lengan_h(-1), .012)
hsol = Bentuk(lambda P: hs(P) - lipatan(P), hs.lo - .01, hs.hi + .01); TH = .0036
def xk(y): return np.interp(y, [.49, .60, .75, .90, .97, 1.03, 1.08], [.138, .130, .118, .104, .108, .124, .150])
def bukaan(P):
    """< 0 = daerah yang dibuang (bukaan depan, leher, bahu kiri melorot)"""
    x, y, z = P[..., 0], P[..., 1], P[..., 2]; kn = mx(-(x + np.interp(y, [.49, .75, .97, 1.08, 1.17], [.112, .108, .104, .098, .074])), .0 - z)                     # kanan tokoh: x > -.10 di depan
    kr = mx(x - xk(y), -.0 - z); ye = np.interp(z, [-.115, -.075, -.03, .02, .06, .12], [1.200, 1.178, 1.138, 1.085, 1.055, 1.03]); bh = mx(ye - y, -x - 0.02 + .06 * sst(-z, .02, .07)); dep = mx(kn, kr); lh = np.hypot(x / 1.12, z + .012) - .0660; lh = mx(lh, 1.09 - y); return smin(smin(dep, bh, .03), lh, .02)
def hem_haori(P): x, z = P[..., 0], P[..., 2]; return .512 + .040 * sst(np.abs(x), .13, .235) * sst(z, -.10, .03) + .004 * np.cos(3 * np.arctan2(x, z)) - .006 * sst(-z, .02, .15)
CF = {}
def mulut_lengan(sd):                                                     # lubang di ujung lengan
    a, b = A(.374, .878), A(.250, .809); c = (a + b) / 2; u = (a - b) / np.linalg.norm(a - b); m = A(-u[1], u[0]); m = m if m @ ARAH["kiri"][:2] > 0 else -m; L_ = np.linalg.norm(a - b) / 2 - .0070
    def f(P): x, y = sd * P[..., 0] - c[0], P[..., 1] - c[1]; p, q = x * u[0] + y * u[1], x * m[0] + y * m[1]; return mx(-(q + .002), -(p + L_ + .030), .20 - sd * P[..., 0], .0100 - kantong[sd](P))
    CF[sd] = (c, u, m, L_); return f
ml = {sd: mulut_lengan(sd) for sd in (-1, 1)}
def haori_f(P): h = hsol(P); return mx(np.abs(h + TH) - TH, -bukaan(P), hem_haori(P) - P[..., 1], -mx(ml[1](P), h - .02), -mx(ml[-1](P), h - .02))
if __name__ != "__main__" or 1:
    from halus3d import potong_di
    from skimage.measure import marching_cubes
    hh = .0168 if RINGAN else .0126; lo = hsol.lo - 2 * hh; nn_ = np.ceil((hsol.hi + 2 * hh - lo) / hh).astype(int) + 1; GG = np.stack(np.meshgrid(*[lo[q] + np.arange(nn_[q]) * hh for q in range(3)], indexing="ij"), -1); V, T, _, _ = marching_cubes(hsol(GG).astype(np.float32), 0.0, spacing=(hh,) * 3); V = V.astype(float) + lo; T = pal(V - V.mean(0), T.astype(int))
    import scipy.sparse as sp
    E_ = np.concatenate([T[:, [0, 1]], T[:, [1, 2]], T[:, [2, 0]]]); Gm = sp.coo_matrix((np.ones(len(E_) * 2), (np.r_[E_[:, 0], E_[:, 1]], np.r_[E_[:, 1], E_[:, 0]])), shape=(len(V),) * 2).tocsr(); Gm.data[:] = 1; Gm = sp.diags(1 / np.asarray(Gm.sum(1)).ravel()) @ Gm
    def gr(f, P, e=8e-4): return np.stack([f(P + A(*(np.eye(3)[k] * e))) - f(P - A(*(np.eye(3)[k] * e))) for k in range(3)], -1) / (2 * e)
    def tempel(V, n=2):
        for _ in range(n): G = gr(hsol, V); V = V - G / np.maximum((G ** 2).sum(1, keepdims=True), .1) * np.clip(hsol(V), -.006, .006)[:, None]
        return V
    for _ in range(6): V = tempel(V * .45 + (Gm @ V) * .55, 1)                 # segitiga merata, tetap menempel pada bentuk
    V = tempel(V, 3)
    PT = [lambda P: bukaan(P), lambda P: P[..., 1] - hem_haori(P), lambda P: ml[1](P), lambda P: ml[-1](P)]
    for f in PT:
        V, T = potong_di(V, T, f); T = T[f(V[T].mean(1)) > 0]
    u, r = np.unique(T, return_inverse=True); V, T = V[u], r.reshape(-1, 3)
    def tepi_(T): E1 = np.concatenate([T[:, [0, 1]], T[:, [1, 2]], T[:, [2, 0]]]); q = np.sort(E1, 1); _, iv, ct = np.unique(q, axis=0, return_inverse=True, return_counts=True); return E1[ct[iv.ravel()] == 1]
    def gr(f, P, e=8e-4): return np.stack([f(P + A(*(np.eye(3)[k] * e))) - f(P - A(*(np.eye(3)[k] * e))) for k in range(3)], -1) / (2 * e)
    et0 = tepi_(T); print('tepi haori', len(et0)); bt = np.unique(et0); bt = bt[np.min(np.abs(np.stack([f(V[bt]) for f in PT], 1)), 1) < .004]; FF = np.stack([f(V[bt]) for f in PT], 1); pil = np.abs(FF).argmin(1)
    for _ in range(6):                                                    # titik tepi ditarik tepat ke garis potong dan ke permukaan kain
        for k, f in enumerate(PT): q = bt[pil == k]; G = gr(f, V[q]); g2 = np.maximum((G ** 2).sum(1), .05); V[q] -= G * np.clip(f(V[q]) / g2, -.004, .004)[:, None]
        G = gr(hsol, V[bt]); V[bt] -= G / np.maximum(np.linalg.norm(G, axis=1, keepdims=True), 1e-9) * np.clip(hsol(V[bt]), -.004, .004)[:, None]
    # haluskan garis tepi sepanjang tepi
    et = tepi_(T); et = et[np.isin(et, bt).all(1)]; tet = {}; [(tet.setdefault(a, []).append(b), tet.setdefault(b, []).append(a)) for a, b in et]
    for _ in range(5): X = V.copy(); [X.__setitem__(a, V[a] * .5 + V[q].mean(0) * .5) for a, q in tet.items() if len(q) == 2]; V = X
    n0 = len(V); Np = gr(hsol, V); Np /= np.maximum(np.linalg.norm(Np, axis=1, keepdims=True), 1e-9); TB_ = .0062; Vd = V - Np * TB_; rim = np.concatenate([np.stack([et[:, 1], et[:, 0], et[:, 0] + n0], 1), np.stack([et[:, 1], et[:, 0] + n0, et[:, 1] + n0], 1)]); V = np.concatenate([V, Vd]); hv = np.r_[np.zeros(n0), -np.ones(n0)]; T = np.concatenate([T, T[:, ::-1] + n0, rim]); _, _, N, _ = normal_halus(V, T); N[:n0], N[n0:] = N[:n0] * .35 + Np * .65, N[n0:] * .35 - Np * .65; N /= np.linalg.norm(N, axis=1, keepdims=True)
    sd_ = np.where(V[:, 0] < 0, -1, 1); WL = {}
    for n, sd in SISI:
        b1 = SENDI[n][0]; s = (V - b1) @ ARAH[n]; nn = (V - b1) @ NORM[n]; bdn = campur(w_batang(V), satu(len(V), f"bahu_{n}"), sst(sd * V[:, 0], .03, .10) * sst(V[:, 1], 1.02, 1.12) * .7); w = w_lengan(V, sd, w_kain(V, .78, .58, .93) * (1 - 0) if 0 else bdn, (-.060, .075), .045, .02); w[:, IX[f"lengan_bawah_{n}"]] += w[:, IX[f"tangan_{n}"]]; w[:, IX[f"tangan_{n}"]] = 0
        jb = sst(-nn, .052, .135) * sst(s, .10, .22) * .92; g = campur(w, satu(len(V), f"lengan_baju_{n}"), jb)
        # apakah titik milik lengan? bandingkan jarak ke badan dan ke lengan
        db, dl = hb(V), lengan_h(sd)(V); mk = sst(db - dl, -.012, .030); WL[n] = (g, mk)
    Wk = w_kain(V, .80, .60, .95, .8); W = np.zeros((len(V), NB))
    for n, sd in SISI:
        q = (V[:, 0] * sd > 0) if sd > 0 else (V[:, 0] <= 0); g, mk = WL[n]; W[q] = campur(campur(Wk, g, sst(V[:, 1], .93, 1.06)), g, mk)[q]
    bagian("haori", V, T, N, rapikan(W, T, 14), "haori", rapat=1.25, dalam=hv < -.5, garis=.0018)
    hs_h = hsol
# manset putih kimono dalam di ujung lengan haori
for n, sd in SISI:
    c, u, m, L_ = CF[sd]
    def f(P, c=c, u=u, m=m, L_=L_, sd=sd): x, y = sd * P[..., 0] - c[0], P[..., 1] - c[1]; p, q = x * u[0] + y * u[1], x * m[0] + y * m[1]; e = np.hypot(np.maximum(np.abs(p) - (L_ - .034), 0), np.maximum(np.abs(P[..., 2] + .002) - .006, 0)) - .0335; return mx(np.abs(e) - .0026, q - .0125, -q - .030)
    ct = A(sd * c[0], c[1], 0); V, T, N = sdf(medan(f, ct - .10, ct + .10), .0022, 1100); W = campur(satu(len(V), f"lengan_bawah_{n}"), satu(len(V), f"lengan_baju_{n}"), sst(-(V - SENDI[n][0]) @ NORM[n], .052, .135) * .92); bagian("manset", V, T, N, W, "putih", rapat=.6, garis=.0013)

# ================================================================= OBI, TALI, SIMPUL BUNGA, RUMBAI
OB = [(1.00, .118, .105, .013), (.968, .1215, .109, .012), (.905, .1205, .110, .010), (.842, .1235, .109, .008), (.80, .130, .115, .006)]
def permukaan_obi(th, y, g=0.0): a, b, z = (interp(np.array([y]), [q[0] for q in OB], [q[i] for q in OB])[0] for i in (1, 2, 3)); return A((a + g) * math.sin(th), y, z + (b + g) * math.cos(th))
def cincin(ys, gs, nt=56): th = np.linspace(0, TAU, nt, endpoint=False); V = np.array([[permukaan_obi(t, y, g) for t in th] for y, g in zip(ys, gs)]).reshape(-1, 3); T = kisi(len(ys), nt, True); return V, pal(V - A(0, .9, 0), T), np.stack([np.tile(th / TAU, len(ys)), np.repeat(ys, nt)], 1)
V, T, u = cincin([.970, .9695, .966, .94, .905, .87, .845, .8415, .841], [-.010, .000, .003, .0035, .004, .0035, .003, .000, -.010]); V, T, N, _ = normal_halus(V, T, 60); bagian("obi", V, T, N, w_batang(V, .84, .905), "obi", rapat=1.5)
V, T, u = cincin([.991, .990, .983, .974, .967, .9655], [-.012, -.003, .0055, .0065, .002, -.008]); V, T, N, _ = normal_halus(V, T); bagian("obiage", V, T, N, w_batang(V, .84, .905), "obiage", garis=.0013)
def kepang_tali(P, r, acuan, lilit=80, m=5, tutup=False, ujung=True):
    m = min(m, 4) if RINGAN else m   # dua untai saling melilit
    J = []; P = np.asarray(P, float); q = np.r_[P, P[:1]] if tutup else P; pj = np.r_[0, np.cumsum(np.linalg.norm(np.diff(q, axis=0), axis=1))]; L_ = pj[-1]; k = max(2, round(L_ * lilit)); t = np.gradient(q, axis=0); t /= np.linalg.norm(t, axis=1, keepdims=True); o = np.array([acuan(p) for p in q]); s = np.cross(t, o); s /= np.linalg.norm(s, axis=1, keepdims=True); o = np.cross(s, t)
    nn_ = int(k * (1.7 if RINGAN else 2.6)); u = np.linspace(0, L_, nn_ + 1); f = lambda M: np.stack([np.interp(u, pj, M[:, i]) for i in range(3)], 1); Q, S_, O_ = f(q), f(s), f(o)
    for h in (0, math.pi): a = TAU * k * u / L_ / 2 + h; X = Q + (S_ * np.cos(a)[:, None] + O_ * np.sin(a)[:, None]) * r * .62; J.append(pipa(X[:-1] if tutup else X, r * .66, m=m, acuan=acuan, tutup=tutup, halus=False, ujung=ujung))
    return gabung(*J)
keluar = lambda p: A(p[0], 0, p[2]) / max(np.hypot(p[0], p[2]), 1e-9)
th = np.linspace(0, TAU, 90, endpoint=False); J = [kepang_tali([permukaan_obi(t, .906 + dy, .0070) for t in th], .0036, keluar, 50, 5, True) for dy in (0,)]
xs, ys = .078, .906; ths = math.asin(xs / .1245); ct = permukaan_obi(ths, ys, .0105); os_ = keluar(ct); ss_ = np.cross((0, 1, 0), os_)
def lok(a, b, g=0.0): p = ct + ss_ * a + A(0, b, 0); r = np.hypot(p[0] / .1245, (p[2] - .010) / .114); return A(p[0] / r, p[1], .010 + (p[2] - .010) / r) + os_ * (.0065 + g)
for a0, l_ in ((38, .034), (142, .034), (-40, .026), (220, .026)):
    a = np.linspace(-1, 1, 15); q = []
    for t in a: r = l_ * (1 - t * t) ** .55 if abs(t) < 1 else 0; ph = math.radians(a0 + 32 * t * (1 if a0 < 90 else 1)); q.append(lok(r * math.cos(ph), r * math.sin(ph), .002))
    J.append(kepang_tali(q, .0026, keluar, 90, 4))
V, T, u = gabung(*J); V, T, N, _ = normal_halus(V, T); bagian("tali_obi", V, T, N, w_batang(V, .84, .905), "tali_obi", garis=.0010, rapat=.8)
V, T, u = elip_jaring(lok(0, 0, .003), (.0075, .0085, .0060), None, 7, 9); V, T, N, _ = normal_halus(V, T); bagian("simpul", V, T, N, w_batang(V, .84, .905), "tali_obi", garis=.0010)
POS["rumbai"] = lok(0, -.004, .003); J, K2 = [], []
for a_, ye in ((-.0085, .812), (.0085, .806)):
    q = [lok(a_ * .2, -.004, .004)] + [A(*(lok(a_ * (.6 + .4 * t), 0, .006 + .012 * t)[[0]]), ys + (ye - ys) * t, lok(a_, 0, .006 + .012 * t)[2]) for t in (.35, .7, 1)]; J.append(kepang_tali(kurva(q, 14), .0024, keluar, 90, 4)); e = q[-1]
    K2 += [elip_jaring(e, (.0052, .0050, .0052), None, 6, 8), putar_jaring([(0, .001), (.0048, -.002), (.0062, -.012), (.0080, -.034), (.0070, -.036), (0, -.034)], e + A(0, -.002, 0), 10)]
V, T, u = gabung(*J); V, T, N, _ = normal_halus(V, T); Wr = lambda V: campur(w_batang(V, .84, .905), satu(len(V), "rumbai"), sst(-V[:, 1], -.902, -.880)); bagian("tali_obi", V, T, N, Wr(V), "tali_obi", garis=.0010, rapat=.8)
V, T, u = gabung(*K2); V, T, N, _ = normal_halus(V, T, 60); bagian("rumbai", V, T, N, Wr(V), "rumbai", garis=.0011)

# ================================================================= PITA BESAR DI PUNGGUNG
def zp(x, y): P = np.array([[x, y, -.30]]); [P.__setitem__((0, 2), P[0, 2] + min(.02, float(hs_h(P)[0])) * .8) for _ in range(60)]; return P[0, 2]      # permukaan belakang haori
ZB = zp(0, .905); F2 = lambda rx, ry: ((466 - rx) / 4 * PX, (678 - ry / 4) * PX)          # potongan belakang: +x = kiri tokoh
simpul = kotak((0, .925, ZB - .024), (.037, .047, .025), .018)
def sayap(sd):
    P_ = [(.016, .950), (.050, .972), (.110, .985), (.153, .976), (.150, .950), (.128, .858), (.118, .845), (.070, .872), (.016, .902)]; g = _poli2(halus2(P_, 2))
    def f(P):
        x, y = sd * P[..., 0], P[..., 1]; zc = ZB - .020 + .040 * sst(x, .05, .16) - .006; t = .0100 + .016 * sst(x, .02, .10); q = g(x, y) + .012; u = np.abs(P[..., 2] - zc) - (t - .010) + .0028 * np.sin(150 * (y - .92) / (.55 + 6 * np.abs(x))) * sst(x, .02, .05); return np.minimum(np.maximum(q, u), 0) + np.hypot(np.maximum(q, 0), np.maximum(u, 0)) - .012
    return Bentuk(f, (.0, .83, ZB - .07) if sd > 0 else (-.17, .83, ZB - .07), (.17, 1.0, ZB + .06) if sd > 0 else (-.0, 1.0, ZB + .06))
def ekor_(sd):
    g = _poli2([(.006, .905), (.040, .905), (.142, .832), (.112, .772), (.064, .800), (.012, .860)])
    def f(P):
        x, y = sd * P[..., 0], P[..., 1]; zc = ZB - .010 - .10 * sst(.90 - y, 0, .20) * .25 + .035 * sst(x, .07, .16); q = g(x, y) + .004; u = np.abs(P[..., 2] - zc) - .0008 - .0; return np.minimum(np.maximum(q, u), 0) + np.hypot(np.maximum(q, 0), np.maximum(u, 0)) - .0045
    return Bentuk(f, (.0, .765, ZB - .07) if sd > 0 else (-.15, .765, ZB - .07), (.15, .91, ZB + .05) if sd > 0 else (0, .91, ZB + .05))
for n, sd in SISI:
    V, T, N = sdf(sayap(sd), .0034, 1900); bagian("pita_sayap", V, T, N, campur(satu(len(V), "badan"), satu(len(V), f"pita_{n}"), sst(sd * V[:, 0], .02, .08)), "pita", rapat=1.2)
    V, T, N = sdf(ekor_(sd), .0032, 1300); bagian("pita_ekor", V, T, N, campur(satu(len(V), "badan"), satu(len(V), f"pita_{n}"), sst(.90 - V[:, 1], 0, .06) * .8), "pita", rapat=1.2)
V, T, N = sdf(simpul, .0036, 1200); bagian("pita_simpul", V, T, N, satu(len(V), "badan"), "pita", rapat=1.2)
th = np.linspace(math.pi - 1.0, math.pi + 1.0, 21)                         # sabuk obi yang tampak di bawah pita
q = [[A(x, y, zp(x, y) - g) for x in np.linspace(-.098, .098, 21)] for y, g in ((.948, -.004), (.946, .003), (.905, .005), (.852, .003), (.850, -.004))]; V = np.array(q).reshape(-1, 3); T = kisi(5, 21); f = np.cross(V[T[:, 1]] - V[T[:, 0]], V[T[:, 2]] - V[T[:, 0]]); T = T if f[:, 2].sum() < 0 else T[:, ::-1]; V, T, N, _ = normal_halus(V, T); bagian("obi_belakang", V, T, N, w_batang(V, .84, .905), "pita", rapat=1.2)

# ================================================================= TALI + LENTERA (sisi kiri tokoh)
xl = .088; zt = ZB - .060; POS["lentera_1"] = A(xl * .95, .972, zt + .010); yl0 = .762; zl = min(zp(xl, .66), zp(xl, .62)) - .060; POS["lentera_2"] = A(xl, yl0, zl)
blk = lambda p: A(0, 0, -1); J = [kepang_tali(kurva([(xl * .55, .930, ZB - .046), (xl * .62, .962, zt), (xl * .95, .978, zt - .006), (xl * 1.18, .950, zt - .004), (xl * .98, .915, zt - .004), (xl * .62, .905, ZB - .044)], 26), .0040, blk, 60, 5)]
V, T, u = gabung(*J); V, T, N, _ = normal_halus(V, T); bagian("tali_lentera", V, T, N, satu(len(V), "badan"), "tali_lentera", garis=.0011, rapat=.8)
V, T, u = kepang_tali(kurva([(xl * .95, .975, zt - .004), (xl * .98, .92, zt - .010), (xl, .85, (zt + zl) / 2 - .008), (xl, yl0 + .004, zl)], 26), .0040, blk, 60, 5); V, T, N, _ = normal_halus(V, T); bagian("tali_lentera", V, T, N, satu(len(V), "lentera_1"), "tali_lentera", garis=.0011, rapat=.8)
def lt(y): return A(xl, yl0 - y, zl)
a = np.linspace(0, TAU, 14, endpoint=False); J = [pipa([lt(.006) + A(math.cos(t) * .0080, math.sin(t) * .0080, 0) for t in a], .0022, m=6, acuan=blk, tutup=True)]
J.append(putar_jaring([(0, -.013), (.0055, -.014), (.0060, -.021), (.010, -.024), (.041, -.038), (.0425, -.042), (.034, -.0445), (0, -.0445)], lt(0), 6, None, TAU / 12))       # atap
J.append(putar_jaring([(0, -.092), (.034, -.092), (.0400, -.095), (.0390, -.099), (.020, -.110), (.0070, -.114), (.0050, -.120), (0, -.121)], lt(0), 6, None, TAU / 12))      # alas
for k in range(6):
    a0 = TAU * (k + .5) / 6; r_ = .0310; p = lambda y: lt(0) + A(math.sin(a0) * r_, -y, math.cos(a0) * r_); J.append(pipa([p(.043), p(.068), p(.094)], .0028, 3, 6))
    a1 = TAU * k / 6; m_ = .0282; nr = A(math.sin(a1), 0, math.cos(a1)); tr = A(math.cos(a1), 0, -math.sin(a1)); q = [lt(0) + nr * m_ + tr * (math.cos(t) * .0088) + A(0, -.068 + math.sin(t) * .0185, 0) for t in np.linspace(0, TAU, 14, endpoint=False)]; J.append(pipa(q, .0013, m=5, acuan=lambda _p, nr=nr: nr, tutup=True))
V, T, u = gabung(*J); V, T, N, _ = normal_halus(V, T, 35); bagian("lentera", V, T, N, satu(len(V), "lentera_2"), "emas", garis=.0011)
V, T, u = putar_jaring([(0, -.0440), (.0285, -.0442), (.0285, -.0935), (0, -.0937)], lt(0), 6, None, TAU / 12); V, T, N, _ = normal_halus(V, T, 35); bagian("cahaya", V, T, N, satu(len(V), "lentera_2"), "cahaya", garis=0)
J = [elip_jaring(lt(.127), (.0062, .0060, .0062), None, 6, 8), putar_jaring([(0, .002), (.0045, 0), (.0058, -.010), (.0095, -.048), (.0080, -.051), (0, -.049)], lt(.131), 10)]; V, T, u = gabung(*J); V, T, N, _ = normal_halus(V, T, 60); bagian("rumbai_lentera", V, T, N, satu(len(V), "lentera_2"), "rumbai_emas", garis=.0011)

# ================================================================= KAKI, PELINDUNG KAKI, TALI, SANDAL
def w_kaki(V, sd): n = "kanan" if sd < 0 else "kiri"; y = V[:, 1]; N = len(V); W = campur(satu(N, f"betis_{n}"), satu(N, f"paha_{n}"), sst(y, YL - .034, YL + .034)); W = campur(satu(N, f"kaki_{n}"), W, sst(y, YA - .002, YA + .030)); return campur(W, satu(N, "pinggul"), sst(y, .67, .75) * .8)
for n, sd in SISI:
    x = sd * LP; X = lambda dx, y, z: A(x + sd * dx, y, z)
    kk = kapsul(X(-.004, .72, 0), X(0, .53, .004), .066, .058).atau(kapsul(X(0, .53, .004), X(0, .40, .006), .058, .0445), .03).atau(elips(X(0, .388, .016), (.038, .036, .034)), .02).atau(kapsul(X(0, .39, .002), X(.002, .29, -.010), .0425, .0440), .02).atau(kapsul(X(.002, .29, -.010), X(0, .10, -.004), .0430, .025), .03)
    V, T, N = sdf(kk.kurang(medan(lambda P: P[..., 1] - .20, (-1, 0, -1), (1, .2, 1))), .0050, 1400); bagian("kaki", V, T, N, w_kaki(V, sd), "ketat", rapat=.7)
    def bg(P, x=x): t = np.arctan2(P[..., 0] - x, P[..., 2]); return .336 + .006 * np.abs(np.sin(1.5 * t)) - .012 * np.exp(-(t / .35) ** 2)
    gt = kapsul(X(0, .40, .000), X(.002, .29, -.009), .0485, .0490).atau(kapsul(X(.002, .29, -.009), X(0, .08, -.003), .0480, .0300), .02); GT = gt
    V, T, N = sdf(medan(lambda P, gt=gt, bg=bg: mx(np.abs(gt(P) + .003) - .003, P[..., 1] - bg(P), .110 + .0025 * np.sin(5 * np.arctan2(P[..., 0] - x, P[..., 2])) - P[..., 1]), gt.lo, gt.hi), .0034, 2000); bagian("pelindung", V, T, N, w_kaki(V, sd), "pelindung", rapat=.9)
    def pk(t, y, g=.0030): d = A(math.sin(t), 0, math.cos(t)); r = .02; c = X(0, y, np.interp(y, [.10, .29, .34], [-.003, -.009, -.005])); [None for _ in ()]; lo, hi = .01, .09
        # radius permukaan pelindung
    def pk(t, y, g=.0030, gt=gt, X=X):
        d = A(math.sin(t), 0, math.cos(t)); c = X(0, y, float(np.interp(y, [.10, .29, .34], [-.003, -.009, -.005]))); lo, hi = .005, .09
        for _ in range(24): md = (lo + hi) / 2; lo, hi = (md, hi) if gt((c + d * md)[None])[0] < 0 else (lo, md)
        return c + d * (lo + g)
    pus = lambda p, X=X: (lambda v: v / np.linalg.norm(v))(A(p[0] - x, 0, p[2])); J = []; tt = np.linspace(0, TAU, 30, endpoint=False)
    for y in (.322, .128): J.append(kepang_tali([pk(t, y) for t in tt], .0033, pus, 46, 4, True))
    for h in (1, -1):
        for a0, y0, y1 in ((0, .322, .225), (0, .225, .128)): t = np.linspace(0, 1, 20); J.append(kepang_tali([pk(h * (math.pi * .5 - math.pi * u * 1.0) + 0, y0 + (y1 - y0) * u, .0030 + (.0032 if h > 0 else 0) * math.exp(-((u - .5) / .14) ** 2)) for u in t], .0030, pus, 46, 4))
        for y in (.225,): t = np.linspace(0, 1, 12); J.append(kepang_tali([pk(h * math.pi * .5 + h * math.pi * .5 * u, y, .0030) for u in t], .0030, pus, 46, 4))
    V, T, u = gabung(*J); V, T, N, _ = normal_halus(V, T); bagian("tali_kaki", V, T, N, w_kaki(V, sd), "tali_kaki", garis=.0009, rapat=.6)
    # telapak kaki telanjang + jari
    y0 = .0290; f = kapsul(X(0, .150, -.004), X(0, .085, -.008), .0265, .0255).atau(elips(X(0, y0 + .024, -.030), (.0255, .026, .030)), .02).atau(elips(X(0, y0 + .026, .018), (.0275, .026, .048), (14, 0, 0)), .025).atau(elips(X(.001, y0 + .0135, .058), (.0355, .0150, .030)), .02)
    for i, (dx, zz, r) in enumerate(((-.0225, .098, .0118), (-.0035, .098, .0088), (.0100, .093, .0082), (.0215, .086, .0076), (.0315, .076, .0070))): f = f.atau(kapsul(X(dx * .92, y0 + r + .002, zz - .026), X(dx, y0 + r, zz), r * .95, r), .006 if i else .008)
    f = f.dan(medan(lambda P: y0 - P[..., 1], (-1, y0, -1), (1, 1, 1))); V, T, N = sdf(f, .0030, 2200); bagian("telapak", V, T, N, w_kaki(V, sd), "kulit_tubuh", garis=.0011, rapat=.7)
    sol = _poli2(halus2([(-.030, -.066), (.030, -.066), (.038, -.030), (.040, .030), (.0475, .070), (.036, .108), (.004, .121), (-.030, .114), (-.0440, .080), (-.0400, .030), (-.036, -.030)], 3))
    def sl(P, x=x, sd=sd): u, y, z = (P[..., 0] - x) * sd, P[..., 1], P[..., 2]; q = sol(u, z) + .004; v = np.abs(y - .0150) - .0140 + .004; d = np.minimum(np.maximum(q, v), 0) + np.hypot(np.maximum(q, 0), np.maximum(v, 0)) - .004; t = kotak((0, 0, .016), (.2, .0105, .020), .006)(np.stack([u, y, z], -1)); return mx(d, -t)
    V, T, N = sdf(medan(sl, X(0, 0, 0) - A(.055, 0, .075), X(0, 0, 0) + A(.055, .03, .130)), .0030, 1300); bagian("sandal", V, T, N, satu(len(V), f"kaki_{n}"), "sandal", garis=.0014, rapat=.7)
    J = []; dep = X(-.013, y0 + .021, .080); kaki_sdf = f
    def atasan(p, g=.0035):
        q = A(*p); 
        for _ in range(40): e = float(kaki_sdf(q[None])[0]) - g; q = q + A(0, 1, 0) * max(-.004, min(.004, -e * .8)) if abs(p[0] - x) < .030 else q + A(np.sign(p[0] - x), 0, 0) * max(-.004, min(.004, -e * .8))
        return q
    for ex, wz in ((-.036, .0), (.040, -.004)): q = [X(-.0130, y0 - .002, .083), X(-.0130, y0 + .026, .076), atasan(X(-.013 + (ex + .013) * .35, y0 + .045, .058)), atasan(X(-.013 + (ex + .013) * .72, y0 + .040, .034), .004), X(ex, y0 + .014, .010 + wz), X(ex * 1.0, y0 - .004, -.004 + wz)]; J.append(pipa(q, [.0040, .0050, .0070, .0072, .0066, .0050], 16, 8, pipih=.62, acuan=lambda p: A((p[0] - x) * 1.2, .035, .0)))
    V, T, u = gabung(*J); V, T, N, _ = normal_halus(V, T); bagian("tali_sandal", V, T, N, satu(len(V), f"kaki_{n}"), "tali_sandal", garis=.0010, rapat=.7)

# ================================================================= TANGAN
for n, sd in SISI:
    b1, b2, b3 = SENDI[n]; d, pn, z = ARAH[n], JARI[n]["pn"], A(0, 0, 1); R = np.stack([pn, d, np.cross(pn, d)], 1); Q = lambda a, b, c: b3 + d * a * TG + z * b * TG + pn * c * TG      # a sepanjang tangan, b ke arah ibu jari, c ke telapak
    f = kapsul(b3 - d * .10, b3 + d * .004, .0250, .0185).atau(elips(Q(.27, .00, .02), (.0125, .037, .0270), R), .018).atau(elips(Q(.20, .13, .05), (.0110, .024, .0130), R), .012)
    KUKU = []; FJ = []
    for i, (b, pj, r) in enumerate(((.165, .43, .0066), (.055, .49, .0069), (-.055, .45, .0066), (-.160, .36, .0060))):
        p0 = Q(.44, b, .01); p1 = Q(.44 + pj * .46, b * 1.10, .025); p2 = Q(.44 + pj * .78, b * 1.14, .055); p3 = Q(.44 + pj * 1.0, b * 1.15, .085); g = kapsul(p0, p1, r, r * .94).atau(kapsul(p1, p2, r * .94, r * .84), .003).atau(kapsul(p2, p3, r * .84, r * .62), .003); f = f.atau(g, .0045); FJ.append((g, "telunjuk" if i < 2 else "manis")); KUKU.append((p3, (p3 - p2) / np.linalg.norm(p3 - p2), r * .72, f"{'telunjuk' if i < 2 else 'manis'}2_{n}"))
    q0, q1, q2 = Q(.17, .17, .05), Q(.38, .33, .11), Q(.58, .39, .16); g = kapsul(q0, q1, .0095, .0078).atau(kapsul(q1, q2, .0078, .0056), .003); f = f.atau(g, .010); KUKU.append((q2, (q2 - q1) / np.linalg.norm(q2 - q1), .0052, f"ibu_jari_{n}")); ibu = g
    V, T, N = sdf(f, .0026, 4000); s = (V - b3) @ d / TG; W = campur(satu(len(V), f"lengan_bawah_{n}"), satu(len(V), f"tangan_{n}"), sst(s, -.10, .12)); dF = np.stack([g(V) for g, _ in FJ], 1); im = dF.argmin(1); jr = np.array(["telunjuk", "telunjuk", "manis", "manis"])[im]; t1 = sst(s, .40, .56); t2 = sst(s, .62, .75)
    for g in ("telunjuk", "manis"): q = jr == g; w = campur(campur(W, satu(len(V), f"{g}1_{n}"), t1), satu(len(V), f"{g}2_{n}"), t2); W[q] = w[q]
    ti = sst(-(ibu(V) - np.minimum(dF.min(1), elips(Q(.27, .0, .02), (.0125, .037, .0270), R)(V))), .0, .006) * sst((V - q0) @ (q2 - q0) / np.linalg.norm(q2 - q0), -.002, .012); W = campur(W, satu(len(V), f"ibu_jari_{n}"), ti); bagian("tangan", V, T, N, rapikan(W, T, 3), "kulit_tubuh", garis=.0010, rapat=.9)
    J = []; WK = []
    for p, a_, r, t in KUKU: e = helai([p - a_ * .0072 - pn * .0024, p + a_ * .001 - pn * .0026, p + a_ * .0088 - pn * .0008], [r * .85, r, r * .55, .0004], [.0014, .0017, .0014, .0004], np.tile(-pn, (6, 1)), 6, 5, .8); J.append(e); WK.append(satu(len(e[0]), t))
    V, T, u = gabung(*J); W = np.concatenate(WK); V, T, N, as_ = normal_halus(V, T); bagian("kuku", V, T, N, W, "kuku", garis=.0006, rapat=.8)
for b in B:
    if b["nama"] in ("kimono_atas", "obi", "obiage", "tali_obi"):
        c = b["V"][b["T"]].mean(1); bk = bukaan(c); mg = np.where(c[:, 0] > 0, .012, .006) if b["nama"] == "kimono_atas" else .002; m = (hsol(c) < .004) & (bk > mg) & (c[:, 1] > .84); u, r = np.unique(b["T"][~m], return_inverse=True); b.update(V=b["V"][u], N=b["N"][u], W=b["W"][u], T=r.reshape(-1, 3), uv=None if b["uv"] is None else b["uv"][u])
        d = hsol(b["V"]); t = np.clip(d + .022, 0, .020) * sst(bukaan(b["V"]), -.006, .008) * (b["V"][:, 1] > .84); b["V"] = b["V"] - b["N"] * t[:, None]            # di bawah haori: sedikit masuk
if __name__ == "__main__":
    tot = 0
    for b in B: tot += len(b["T"]); print(f"{b['nama']:16s} {len(b['T']):6d} seg  {len(b['V']):6d} titik  lo {np.round(b['V'].min(0), 3)} hi {np.round(b['V'].max(0), 3)}")
    print("total", tot)
