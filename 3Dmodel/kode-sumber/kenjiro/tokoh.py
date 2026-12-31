# Kenjiro - petarung bersyal merah dengan golok di belakang pinggang, dibuat dari gambar turnaround (depan, samping, belakang).
from perlengkapan import *; from tokoh_ukuran import *; from muka import kulit_rata
NAMA = "Kenjiro"; VERSI = "1.1"
UKURAN = dict(tinggi=1.78, kepala=.84, kaki=1.15, badan=1.11, lengan=1.14, bahu=1.10, pinggul=1.0)
EFEK = dict(utama="#ff4a2e", terang="#ffd9a8", kedua="#c81f2e", percik="#ffb02e", inti="#ffffff")
KULIT = "#f6d3bb"; BADAN = lambda V: satu(len(V), "badan"); WP = lambda V: w_batang(V, .815, .955)

# ================================================================= rambut jabrik hitam berujung merah
def merah(V): d = np.linalg.norm((V - A(0, 1.366, -.010)) / A(1, 1.02, 1.05), axis=1); return -.36 * sst(d, .148, .196)
def rambut_kenjiro():
    rambut_dasar(); lukis.acak(19); g = np.random.default_rng(23)
    for i, az in enumerate(np.linspace(66, 294, 14)): j = g.uniform(-1, 1, 3); a = rad(az + 5 * j[0]); y = 1.240 + .010 * j[1]; c = lambda k, y: A(sin(a) * .1165 * k, y, -.010 + cos(a) * .124 * k); rambut("rambut_blk", [bl(az, 40, .002), bl(az, 14, .006), bl(az + 3 * j[0], -12, .006), c(1.02, y + .024), c(1.14, y - .012)], [.014, .025, .026, .017, .0006], [.006, .011, .012, .009, .0006], 13, bobot_=kep, naik_warna=merah)
    def duri(az, el0, el1, L_, naik, w=1.0, sisi=0.0, depan=0.0, up=0.0):
        """helai runcing: mengikuti kepala dari el0 ke el1 lalu mencuat sepanjang L_"""
        p, q = bl(az, el1 + 15, .016 + up), bl(az, el1, .019 + up); o = luar(q); t = nrm(q - p); s = nrm(np.cross(o, t)); e = nrm(t + o * .55 + A(0, naik, depan) + s * sisi); rambut("rambut_ats", [bl(az, min(89, el0 + 10), .008), bl(az, el0, .013 + up), bl(az, (el0 + el1 + 15) / 2, .017 + up), p, q, q + nrm(t + o * .25) * L_ * .42, q + nrm(t + o * .25) * L_ * .42 + e * L_ * .62], [.004, .015 * w, .026 * w, .031 * w, .030 * w, .019 * w, .0005], [.003, .008, .012, .014, .014, .010, .0005], 17, bobot_=kep, naik_warna=merah)
    for az, el, L_, nk, sd_ in ((66, 8, .070, .10, .1), (88, 4, .086, .15, -.1), (110, 6, .080, .10, .1), (132, 2, .074, .0, 0), (156, 4, .070, -.05, .1), (180, 0, .066, -.1, 0), (204, 4, .072, -.05, -.1), (228, 2, .074, .0, 0), (250, 6, .082, .10, -.1), (272, 4, .088, .15, .1), (294, 8, .070, .10, -.1)): duri(az + g.uniform(-3, 3), 64, el, L_, nk, 1.0, sd_)
    for az, el, L_, nk, sd_ in ((72, 32, .084, .42, .2), (98, 30, .092, .50, -.1), (124, 28, .086, .40, .2), (152, 30, .084, .30, 0), (180, 26, .084, .30, 0), (208, 30, .084, .30, 0), (236, 28, .088, .40, -.2), (262, 30, .096, .52, .1), (288, 32, .088, .42, -.2)): duri(az + g.uniform(-3, 3), 78, el, L_, nk, .96, sd_, up=.002)
    for az, el, L_, nk, sd_, dp in ((22, 70, .074, 1.3, .5, .25), (-22, 70, .080, 1.4, -.4, .25), (62, 66, .080, 1.2, .3, .1), (-62, 66, .086, 1.2, -.3, .1), (125, 70, .078, 1.3, .2, -.2), (-125, 70, .078, 1.3, -.2, -.2), (180, 68, .080, 1.1, 0, -.35), (40, 60, .076, 1.1, .4, .10), (100, 56, .084, .95, .2, 0), (150, 54, .088, .85, 0, -.2), (205, 55, .090, .90, 0, -.2), (255, 56, .092, 1.0, -.2, 0), (318, 60, .096, 1.15, -.5, .10)): duri(az, 86, el, L_, nk, .86, sd_, dp, .003)
    for P_, w in (([bl(200, 84, .006), (.004, 1.516, -.012), (-.014, 1.548, .010), (-.046, 1.578, .012)], .013), ([bl(160, 84, .006), (.022, 1.512, -.010), (.036, 1.540, .010), (.030, 1.566, .040)], .012)): rambut("jambul", P_, [.008, w, w * .78, .0005], [.006, w * .8, w * .6, .0005], 14, bobot_=kep, acuan=lambda p: A(.1, 1, .3), naik_warna=merah)
    for a0, a1, x, y, w, tw, up in ((-56, -68, -.1020, 1.250, .0165, -.003, .001), (-44, -56, -.0920, 1.296, .0175, -.012, .005), (-31, -42, -.0690, 1.334, .0190, -.016, .001), (-19, -30, -.0430, 1.326, .0185, -.016, .006), (-8, -16, -.0190, 1.332, .0170, -.012, .002), (4, -1, .0030, 1.292, .0180, -.004, .005), (16, 17, .0330, 1.334, .0180, .010, .001), (28, 36, .0600, 1.340, .0185, .014, .005), (42, 54, .0880, 1.304, .0175, .012, .001), (57, 69, .1035, 1.246, .0160, .003, .004)):       # poni runcing tajam
        zf = lambda x, y: -.010 + .1215 * math.sqrt(max(0, 1 - (x / .1165) ** 2)) * math.sqrt(max(.2, 1 - ((y - 1.366) / .150) ** 2)) + .003; rambut("poni", [bl(a0 * .5, 85, .0095), bl(a0 * .8, 72, up + .0070), bl(a0 * .95, 57, up + .0095), bl(a0, 41, up + .0115), (x * .92 - tw * .7, y + .044, zf(x * .9, y + .044) + .012 + up * .4), (x - tw * .2, y + .018, zf(x, y + .018) + .009 + up * .4), (x + tw * .8, y - .004, zf(x, y) + .006)], [.004, w * .65, w * 1.02, w * 1.18, w * .92, w * .42, .0005], [.002, .007, .010, .012, .010, .0055, .0005], 21, bobot_=kep, naik_warna=lambda V: merah(V) - .20 * sst(np.abs(V[:, 0]), .070, .105) * sst(-V[:, 1], -1.33, -1.27))
    e = A(.1085, 1.268, -.012); jaring("anting", cin(e, .0072, ry(80), .0014), "kepala", "perak", garis=.0006); jaring("anting", cin(A(-.1085, 1.268, -.012), .0072, ry(-80), .0014), "kepala", "perak", garis=.0006)

# ================================================================= jaket pendek bertudung
prK = [(1.175, .052, .062, -.014), (1.14, .100, .092, -.012), (1.10, .126, .114, -.006), (1.04, .134, .126, .002), (.97, .134, .126, .005), (.91, .135, .122, .006), (.878, .130, .115, .007), (.80, .131, .113, .006)]
LK = .262; HEM = .878
bdK = kerucut([(y, a + .004, b + .004, z) for y, a, b, z in prK]).atau(dada_(False, .018), .02).atau(kapsul((0, 1.120, -.006), (-.112, 1.092, -.004), .062), .03).atau(kapsul((0, 1.120, -.006), (.112, 1.092, -.004), .062), .03)
lgK = lambda sd: lengan_bentuk(sd, LK + .06, .0585, .0600, .022)
def kisut(P):
    r = np.zeros(P.shape[:-1])
    for n in ("kanan", "kiri"): q = P - SENDI[n][0]; s = q @ ARAH[n]; a = np.arctan2(q[..., 2], q @ NORM[n]); r = r + .0026 * np.sin(62 * s + 2.4 * np.sin(a + .6)) * np.exp(-((s - .195) / .055) ** 2) * (np.linalg.norm(np.cross(q, ARAH[n]), axis=-1) < .10)
    return r
f0K = bdK.atau(lgK(1), .008).atau(lgK(-1), .008); JK = Bentuk(lambda P: f0K(P) - kisut(P), f0K.lo - .01, f0K.hi + .01)
def xb(y): return np.interp(y, [.86, .94, 1.02, 1.08, 1.13], [.074, .070, .064, .060, .060])
def d_buka(P): return mx(np.abs(P[..., 0]) - xb(P[..., 1]), -P[..., 2])
def s_lengan(P, n): return (P - SENDI[n][0]) @ ARAH[n]
def jr_lengan(P, n): return np.linalg.norm(np.cross(P - SENDI[n][0], ARAH[n]), axis=-1)
def jaket_():
    pt = [d_buka, lambda P: P[..., 1] - HEM, lambda P: mx(np.hypot(P[..., 0] / 1.1, P[..., 2] + .012) - .070, 1.09 - P[..., 1]), lambda P: 1.148 + .022 * sst(-P[..., 2], -.02, .05) + .10 * sst(np.abs(P[..., 0]), .074, .097) - P[..., 1]] + [lambda P, n=n: mx(LK - s_lengan(P, n), jr_lengan(P, n) - .096) for n, sd in SISI]
    r = kain_tipis("jaket", JK, pt, lambda V: w_jubah(V, lgK, bdK, ketiak=.022), "jaket", "jaket_dalam", rapat=1.7); buang_ketiak(r[1], .104); sembunyikan(JK, d_buka, ("kaos",)); w = lambda V: w_jubah(V, lgK, bdK, ketiak=.022)
    for n, sd in SISI:                                                      # manset tergulung, saku lengan
        b, d, o = SENDI[n][0], ARAH[n], NORM[n]; wl = lambda V, sd=sd: w_lengan(V, sd); jaring("manset", putar_jaring([(.0520, .222), (.0640, .220), (.0668, .226), (.0670, .244), (.0655, .262), (.0610, .268), (.0500, .266), (.0480, .250)], b, 26, arah(d)), wl, "manset", 60, garis=.0014)
        def sk(u, v, b=b, d=d, o=o, tb=.0105): s = .068 + .092 * v; a = u * .46 + .10; q = o * cos(a) + Z_ * sin(a); return b + d * s + q * (.0625 + tb * (1 - .5 * abs(u) ** 3) * (1 - .4 * abs(2 * v - 1) ** 4)), q
        def tp(u, v, sk=sk): p, q = sk(u * 1.06, .30 * v - .03); return p + q * .0050, q
        papan("saku_lengan", sk, 11, 9, .0090, wl, "saku_lengan", 60, uk=(.034, .092), garis=.0012); papan("saku_lengan", tp, 11, 4, .0052, wl, "saku_lengan", 60, uk=(.036, .030), garis=.0011); p, q = tp(0, .72); jaring("kancing", elip_jaring(p + q * .003, (.0042, .0042, .0020), bingkai(q), 5, 9), wl, "perak_tua", garis=.0007)
    b, d, o = SENDI["kiri"][0], ARAH["kiri"], NORM["kiri"]; wl = lambda V: w_lengan(V, 1); jaring("ban_lengan", putar_jaring([(.050, .170), (.0632, .170), (.0645, .173), (.0642, .190), (.0635, .193), (.050, .193)], b, 26, arah(d)), wl, "merah_tua", 60, garis=.0012)
    p = b + d * .182 + o * .030 + Z_ * -.060; strip_kain("ban_ekor", [p, p + A(.020, -.020, -.018), p + A(.044, -.052, -.024), p + A(.056, -.092, -.022)], [.008, .010, .011], .0034, (.3, .3, -1), "lengan_atas_kiri", "merah_tua", None, "lekuk", 14, 7, .0011)
    for sd in (-1, 1):                                                      # kepala ritsleting
        y = (.905, 1.012)[sd > 0]; p = A(sd * xb(y), y, permukaan_z(JK, sd * xb(y), y) + .004); jaring("ritsleting", gabung(elip_jaring(p, (.0050, .0068, .0036), None, 6, 9), helai([p + A(0, -.004, .003), p + A(0, -.016, .004), p + A(0, -.026, .003)], [.0024, .0034, .0030], [.0016] * 3, lambda _: Z_, 6, 5, 1.0)), "badan", "perak_tua", garis=.0007)
def tudung():
    """tudung terbuka tergantung di punggung, bibirnya mengelilingi leher sampai kelepak depan"""
    n, m = 15, 49; G = np.zeros((n, m, 3)); a0 = math.pi - .60
    for i in range(m):
        u = 2 * i / (m - 1) - 1; k = abs(u); t = math.pi + u * a0; s, c = sin(t), cos(t); bl_ = (.5 - .5 * c) ** 1.5                 # 1 = belakang, 0 = depan
        sp = sin(t) ** 2 * (1 - bl_) * (c < .55); dp = 1 - bl_                                        # sp = samping (di atas bahu)
        yb_ = float(np.interp(k, [0, .30, .52, .78, 1], [1.040, 1.078, 1.158, 1.150, 1.088])); rb = float(np.interp(k, [0, .30, .52, .78, 1], [.150, .150, .134, .120, .106])); yr = float(np.interp(k, [0, .45, .75, 1], [1.204, 1.206, 1.176, 1.132])); rr = float(np.interp(k, [0, .45, .75, 1], [.114, .100, .096, .092]))
        Pf = [(rr - .022, yr - .062), (rr - .014, yr - .024), (rr, yr), (rr + (rb - rr) * .45, yr - .006), (rb + .012 * (1 - k), yr - (yr - yb_) * .34), (rb + .016 * (1 - k), yr - (yr - yb_) * .70), (rb - .010, yb_)]
        K_ = kurva([(r, y, 0) for r, y in Pf], n)
        for j in range(n): r, y, _ = K_[j]; lp = .0045 * sin(7 * t + 1.2 * j / n) * sst(j / n, .25, .6) * (.3 + .7 * bl_); p = A((r + lp) * s * 1.02, y, -.010 + (r + lp) * c * .98); G[j, i] = keluarkan(p, JK, .0065) if j > 6 else p
    nk = np.cross(G[8, 25] - G[8, 24], G[9, 24] - G[8, 24]); lembar("tudung", G if nk[2] < 0 else G[:, ::-1], .0060, lambda V: campur(BADAN(V), satu(len(V), "kepala"), .10 * sst(V[:, 1], 1.15, 1.20)), "tudung", 80, garis=.0016, rapat=1.4)
def tali_bahu():
    """tali kulit di kedua bahu bergesper, ujung menjuntai; tali dada"""
    for sd in (-1, 1):
        Q = [(sd * .118, .985, -.075), (sd * .104, 1.045, -.120), (sd * .098, 1.110, -.100), (sd * .097, 1.158, -.030), (sd * .098, 1.146, .040), (sd * .100, 1.090, .110), (sd * .100, 1.052, .125)]; tali_jalur("tali_bahu", JK, Q, .031, .0058, "kulit", BADAN, g=.0022, n=46, rapat=1.4)
        y = 1.088; p = A(sd * .100, y, permukaan_z(JK, sd * .100, y) + .0095); R = rx(-8) @ ry(sd * 24); jaring("gesper", gabung(gesper_(p, R, .0195, .0155, .0028), pipa([p + R @ A(0, -.0155, 0), p + R @ A(0, .012, .003)], .0020, 3, 6, halus=False)), "badan", "perak", 50, garis=.0008)
        p = A(sd * .102, 1.060, permukaan_z(JK, sd * .102, 1.060) + .0100); jaring("tali_ujung", helai([p + A(0, .020, .001), p, p + A(sd * .001, -.030, .001), p + A(sd * .002, -.055, -.001)], [.0125, .0130, .0130, .0125], [.0040] * 4, lambda _: nrm(A(sd * .4, 0, 1)), 9, 6, .8), "badan", "kulit", 60, garis=.0012)
        q = A(sd * .098, 1.128, permukaan_z(JK, sd * .098, 1.128) + .0088); jaring("tali_ujung", helai([q + A(-.017, 0, 0), q, q + A(.017, 0, 0)], [.0045] * 3, [.0030] * 3, lambda _: Z_, 5, 6, 1.0), "badan", "perak_tua", 60, garis=.0008)
def kaos():
    atasan("kaos", perempuan=False, longgar=.0015, lengan=0, leher="bulat", y_bawah=.850); B_ = TK.B[-1]; B_["nama"] = "kaos"; c = B_["V"][B_["T"]].mean(1); f = dada_(False, .0030); y = 1.054; lilit("tali_dada", f, lambda t: y - .004 * cos(t), .026, .0010, .0050, "kulit", BADAN, 26, dari=(-.72, .72), rapat=1.4); z = permukaan_z(f, -.020, y) + .0085; padat("gesper_klip", kotak((-.020, y - .003, z), (.0165, .0150, .0050), .003), .0024, 420, "badan", "gesper_klip", garis=.0010)

# ================================================================= syal merah sobek
def syal_merah():
    J = []; a = np.linspace(0, TAU, 60, endpoint=False)
    for q, (y0, dr, r, fs, dp) in enumerate(((1.176, .000, .0180, .2, .030), (1.150, .006, .0215, .9, .046), (1.124, .006, .0195, 2.0, .050))):
        P_ = np.array([keluarkan((sin(t) * (.070 + dr), y0 - dp * sst(cos(t), -.2, 1) * (1 + .20 * sin(t + fs)) + .006 * sin(2 * t + fs) + .012 * sst(-cos(t), .2, 1), -.004 + cos(t) * (.070 + dr) + .012 * sst(cos(t), 0, 1)), dada_(False, .0015), .013) for t in a])
        for _ in range(2): P_ = (np.roll(P_, 1, 0) + P_ * 2 + np.roll(P_, -1, 0)) / 4
        J.append(pipa(P_, r * (1 + .09 * np.sin(5 * a + q) + .06 * np.sin(9 * a)), m=11, acuan=lambda p: A(p[0] * 1.5, .06, p[2] * 1.5), tutup=True, pipih=.56))
    G = gabung(*J); jaring("syal", G, lambda V: campur(WP(V), satu(len(V), "kepala"), .12 * sst(V[:, 1], 1.13, 1.20)), "syal", garis=.0015, uv2=np.stack([G[2][:, 0] + 10, G[2][:, 1]], 1), rapat=1.3)
    f = dada_(False, .0015); zf = lambda x, y, g=.010: A(x, y, permukaan_z(f, x, y) + g); strip_kain("syal_depan", [zf(.004, 1.110, .034), zf(.014, 1.080, .024), zf(.020, 1.040, .016), zf(.023, 1.000, .014), zf(.024, .952, .014)], [.026, .027, .025, .027, .030], .0052, (0, .1, 1), "badan", "syal", ("syal_depan", (6, 17, 27), (34, 24)), "sobek", 28, 11, batas=("badan", .0, 1))
    strip_kain("syal_ekor", [(.052, 1.104, -.118), (.086, 1.072, -.170), (.136, 1.018, -.214), (.200, .950, -.250), (.282, .885, -.284), (.360, .832, -.306), (.430, .750, -.316)], [.026, .036, .040, .042, .045, .050, .046], .0052, (.55, .60, -.55), "badan", "syal", ("syal_ekor", (3, 11, 19, 31), (22, 18, 14)), "sobek", 32, 11)

# ================================================================= celana, sabuk, pisau, saku, lutut, pembalut, bot
def bentuk_celana():
    b = kerucut([(.665, .092, .068, -.002), (.70, .121, .102, .000), (.76, .130, .113, .003), (.82, .1225, .1060, .006), (.86, .1180, .1020, .008), (.895, .1165, .1005, .009)])
    for n, sd in SISI: X = titik_kaki(sd); b = b.atau(kapsul(X(.000, .73, 0), X(.004, .56, .003), .0750, .0720).atau(kapsul(X(.004, .56, .003), X(.005, .42, .006), .0720, .0640), .03).atau(kapsul(X(.005, .42, .006), X(.005, .345, -.001), .0640, .0660), .03).atau(kapsul(X(.005, .345, -.001), X(.003, .300, -.005), .0660, .0520), .02), .022)
    kr = lambda P: .0042 * np.exp(-((P[..., 1] - .335) / .030) ** 2) * np.sin(125 * P[..., 1] + 3 * np.sin(6 * P[..., 0] * 9 + P[..., 2] * 30)) + .0026 * np.exp(-((P[..., 1] - .470) / .04) ** 2) * np.sin(95 * P[..., 1] + 40 * P[..., 2]) + .0022 * np.exp(-((P[..., 1] - .66) / .05) ** 2) * np.sin(70 * P[..., 1] + 30 * np.abs(P[..., 0])); c = b; return Bentuk(lambda P: c(P) - kr(P), c.lo - .006, c.hi + .006)
CL = bentuk_celana()
def permukaan(t, y, g=0.0, f=None): d = A(sin(t), 0, cos(t)); return A(0, y, 0) + d * (cari_luar(f or CL, A(0, y, 0), d) + g)
def celana_():
    b = CL.dan(medan(lambda P: mx(.292 - P[..., 1], P[..., 1] - .872), (-1, .29, -1), (1, .88, 1)))
    for n, sd in SISI: b = b.kurang(kapsul(titik_kaki(sd)(.003, .250, -.006), titik_kaki(sd)(.003, .306, -.006), .049, .043))
    V, T, N = sdf(b, .0048, 6400, .023); W = np.where((V[:, 0] <= 0)[:, None], w_kaki(V, -1), w_kaki(V, 1)); W = campur(satu(len(V), "pinggul"), W, np.where(V[:, 1] > .62, sst(np.abs(V[:, 0]), 0, .03), 1)); W = campur(W, WP(V), sst(V[:, 1], .78, .81)); bagian("celana", V, T, N, rapikan(W, T, 6), "celana", rapat=1.2)
    for n, sd in SISI:
        X = titik_kaki(sd); w = lambda V, sd=sd: w_kaki(V, sd); f = bentuk_kaki(sd).tebal(.0035); padat("lilitan_kaki", f.dan(medan(lambda P: mx(P[..., 1] - .335, .165 - P[..., 1]), (-1, .16, -1), (1, .34, 1))), .0036, 1300, w, "lilitan_kaki", rapat=1.0); fk = f.tebal(.0010); c = (sd * LP, -.006)
        for y0, y1 in ((.300, .268), (.262, .292), (.246, .212)): P_ = []
        J = [pipa([A(c[0], y + am * sin(t + fs), c[1]) + A(sin(t), 0, cos(t)) * (cari_luar(fk, A(c[0], y + am * sin(t + fs), c[1]), A(sin(t), 0, cos(t))) + .0012) for t in np.linspace(0, TAU, 28, endpoint=False)], .0050, m=6, acuan=lambda p, c=c: nrm(A(p[0] - c[0], 0, p[2] - c[1])), tutup=True, pipih=.42) for y, am, fs in ((.292, .002, 0), (.268, .013, .6), (.246, .015, 2.6), (.222, .010, 1.2))]; jaring("pita_kaki", gabung(*J), w, "merah_tua", garis=.0009)
        if sd > 0: q = A(c[0], .292, c[1]) + nrm(A(1, 0, -.1)) * .056; J = [elip_jaring(q, (.0060, .0065, .0065), None, 6, 8)] + [helai([q, q + A(.010, .010 * s_ + .004, -.012 * s_), q + A(.022, .016 * s_ - .002, -.022 * s_)], [.0035, .0080, .0070], [.0030, .0034, .0016], lambda p: nrm(A(1, 0, .2)), 8, 6, 1.0) for s_ in (-1, 1)] + [helai([q, q + A(.012, -.024, s_ * .008), q + A(.016, -.056, s_ * .016)], [.0035, .0060, .0075], [.0026, .0026, .0014], lambda p: nrm(A(1, .2, .2)), 8, 6, 1.0) for s_ in (-1, 1)]; jaring("pita_kaki", gabung(*J), w, "merah_tua", garis=.0010)
Y1 = lambda t: .864; Y2 = lambda t: .822 + .022 * sin(t - .10)
def sabuk_():
    f = CL; lilit("kain_pinggang", f, lambda t: .820 - .008 * sin(t + .5), .068, lambda t: .0010 + .0016 * sin(3 * t), .0062, "kain_merah", WP, 72, rapat=1.4); lilit("sabuk", f, Y1, .034, .0045, .0056, "kulit", WP, 72, rapat=1.4); lilit("sabuk", f, Y2, .030, .0088, .0052, "kulit", WP, 72, rapat=1.4)
    kk = lambda p: (lambda V: WP(np.tile(A(*p), (len(V), 1)))); p = permukaan(-.18, .864, .0125); padat("gesper_klip", kotak(p, (.0240, .0180, .0056), .003, (0, math.degrees(-.18), 0)), .0026, 520, kk(p), "gesper_klip", garis=.0011)
    q = permukaan(-.66, Y2(-.66), .0160); jaring("gesper", gabung(gesper_(q, ry(math.degrees(-.66)), .0175, .0190, .0030), pipa([q + ry(-37.8) @ A(-.0175, 0, 0), q + ry(-37.8) @ A(.006, 0, .003)], .0020, 3, 6, halus=False)), kk(q), "perak", 50, garis=.0008)
    fl = f.tebal(.012)
    for t, y, uk in ((-1.42, .818, (.026, .036, .0150)), (1.34, .826, (.024, .034, .0150)), (-2.38, .812, (.027, .034, .0140)), (-1.96, .806, (.020, .030, .0130))): p = permukaan(t, y, .0135); kantong_kulit(p, A(sin(t), 0, cos(t)), uk, kk(p), "kulit_kantong", None, "perak_tua")
    # tiga pisau lempar di depan kiri
    for i, t in enumerate((.40, .60, .80)):
        y = Y2(t) + .026; p = permukaan(t, y, .0200); n_ = A(sin(t), 0, cos(t)); R = np.stack([np.cross(A(0, 1, 0), n_), A(0, 1, 0), n_], 1); D = lambda x, yy, z=0, p=p, R=R: p + R @ A(x, yy, z); w = kk(A(p[0], .84, p[2])); jaring("pisau_gagang", gabung(cin(D(0, .036), .0072, R, .0022), helai([D(0, .030), D(0, .012), D(0, -.010)], [.0040, .0050, .0046], [.0040, .0044, .0040], lambda _: n_, 7, 7, 1.0)), w, "besi_tua", garis=.0009); jaring("pisau_bilah", helai([D(0, -.030), D(0, -.044), D(0, -.066), D(0, -.094)], [.0052, .0088, .0072, .0004], [.0030, .0034, .0026, .0004], lambda _: n_, 10, 6, 1.0), w, "bilah_kecil", 30, garis=.0009); padat("wadah_pisau", kotak(D(0, -.019, .0005), (.0080, .0140, .0062), .003, (0, math.degrees(t), 0)), .0026, 300, w, "kulit", garis=.0010)
    # tali merah bergantung dengan cincin
    t0 = .56; p0 = permukaan(t0, .800, .0110); t = tulang("tali_gantung", "pinggul", p0, (0, -.13, .004), 26, 3.2, 1.0, 50, batas=("pinggul", .0, 1)); o = nrm(A(sin(t0), .0, cos(t0))); P_ = [p0, p0 + A(0, -.045, .006), p0 + A(.001, -.090, .008), p0 + A(.002, -.118, .008)]; jaring("tali_merah", helai(P_, [.0098, .0100, .0100, .0072], [.0032] * 4, lambda p: o, 9, 6, 1.0), lambda V: campur(satu(len(V), "pinggul"), satu(len(V), t), sst(-V[:, 1], -p0[1] - .002, -p0[1] + .016)), "tali_merah", 60, garis=.0011); e = A(*P_[-1]); jaring("gesper", pipa([e + A(-.009, .002, 0), e + A(.009, .002, 0), e + A(.0095, -.010, 0), e + A(0, -.020, 0), e + A(-.0095, -.010, 0)], .0018, m=6, acuan=lambda _: o, tutup=True, halus=False), t, "perak", garis=.0007)
    # tali kulit miring di belakang kiri
    tali_jalur("tali_belakang", f.tebal(.004), [permukaan(2.55, .790, 0), permukaan(2.25, .762, 0), permukaan(1.95, .748, 0), permukaan(1.60, .760, 0), permukaan(1.20, .800, 0)], .020, .0040, "kulit", "pinggul", g=.0020, n=24)
def perlengkapan_kaki():
    for n, sd in SISI:
        c = A(sd * (LP + .004), 0, .004); w = lambda V, sd=sd: w_kaki(V, sd)
        if sd < 0:                                                          # dua tali paha dan pisau bersarung di paha kanan
            for y in (.632, .568): lilit("tali_paha", CL.dan(medan(lambda P: P[..., 0] + .004, (-1, 0, -1), (0, 1, 1))), y, .027, .0012, .0050, "kulit", w, 44, c=(c[0], c[2]), rapat=1.3); a = -.10; p = A(c[0], y, c[2]) + A(sin(a), 0, cos(a)) * (cari_luar(CL, A(c[0], y, c[2]), A(sin(a), 0, cos(a))) + .0085); padat("gesper_klip", kotak(p, (.0170, .0130, .0045), .0025, (0, math.degrees(a), 0)), .0024, 380, w, "gesper_klip", garis=.0010)
            a = -1.42; d = A(sin(a), 0, cos(a)); q = lambda y, g: A(c[0], y, c[2]) + d * (cari_luar(CL, A(c[0], .62, c[2]), d) + g); s_ = nrm(np.cross(A(0, 1, 0), d)); jaring("sarung_pisau", helai([q(.716, .016), q(.700, .017), q(.600, .017), q(.545, .015), q(.532, .013)], [.0160, .0165, .0150, .0125, .0080], [.0100, .0105, .0095, .0085, .0050], lambda p: d, 14, 9, .7), w, "kulit_kantong", 60, garis=.0014); jaring("pisau_gagang", gabung(helai([q(.712, .017), q(.740, .017), q(.790, .018)], [.0078, .0074, .0082], [.0078, .0074, .0080], lambda p: d, 9, 9, 1.0), elip_jaring(q(.796, .018), (.0088, .0072, .0088), None, 6, 9)), w, "gagang_pisau", garis=.0010); jaring("gesper", pipa([q(.718, .017) + s_ * x + d * z for x, z in ((-.016, -.008), (.016, -.008), (.016, .008), (-.016, .008))], .0032, m=6, acuan=lambda p: A(0, 1, 0), tutup=True, halus=False), w, "besi_tua", garis=.0008)
        else:                                                               # saku kargo di paha kiri
            def fk(u, v, sd=sd, c=c): a = sd * (rad(66) + u * rad(30)); y = .660 - .130 * v; r = cari_luar(CL, c + A(0, y, 0), A(sin(a), 0, cos(a))) + .002 + .0140 * (1 - .55 * abs(u) ** 3) * (1 - .45 * abs(2 * v - 1) ** 4); n_ = A(sin(a), 0, cos(a)); return c + A(0, y, 0) + n_ * r, n_
            def fl(u, v, fk=fk): p, q = fk(u * 1.05, .30 * v - .02); return p + q * .0060, q
            papan("saku", fk, 13, 11, .011, w, "saku", 60, uk=(.040, .130)); papan("saku", fl, 11, 4, .0055, w, "saku", 60, uk=(.042, .038)); p, q = fl(0, .74); jaring("kancing", elip_jaring(p + q * .0032, (.0046, .0046, .0022), bingkai(q), 5, 9), w, "perak_tua", garis=.0007)
        # pelindung lutut segi enam dan talinya
        ck = A(sd * (LP + .005), 0, .006); wl = lambda V, n=n: campur(satu(len(V), f"paha_{n}"), satu(len(V), f"betis_{n}"), np.full(len(V), .52)); yk = .408
        def lt(u, v, ck=ck, sd=sd): y = yk + .056 - .112 * v; k = 1 - .38 * max(0, abs(2 * v - 1) - .42) / .58; a = u * .70 * k + sd * .05; n_ = A(sin(a), .30 * (1 - 2 * v) * .6, cos(a)); return ck + A(0, y, 0) + A(sin(a), 0, cos(a)) * (.0735 + .010 * (1 - (2 * v - 1) ** 2) * (1 - .4 * u * u)), nrm(n_)
        papan("lutut", lt, 15, 13, .0085, wl, "lutut", 45, uk=(.050, .112), garis=.0016, rapat=1.6); jaring("paku", gabung(*[elip_jaring(lt(u, v)[0] + lt(u, v)[1] * .0045, (.0040, .0040, .0022), bingkai(lt(u, v)[1]), 5, 8) for u, v in ((-.62, .20), (.62, .20), (-.62, .80), (.62, .80))]), wl, "perak_tua", garis=.0007); lilit("tali_lutut", CL.dan(medan(lambda P, sd=sd: -sd * P[..., 0] + .004, (-1, 0, -1), (1, 1, 1))), yk + .004, .034, .0010, .0045, "kulit", w, 44, c=(ck[0], ck[2]), rapat=1.2)
def bot():
    sepatu(.212, "bot", "sol", None, longgar=.006)
    for n, sd in SISI:
        X = titik_kaki(sd); g = .006; y0 = .024; w = lambda V, sd=sd: w_kaki(V, sd); f = kapsul(X(0, .14, -.004), X(0, .080, -.010), .0290 + g, .0300 + g).atau(elips(X(0, y0 + .028, -.030), (.0300 + g, .032, .036)), .02).atau(elips(X(0, y0 + .026, .025), (.0330 + g, .030, .062), (12, 0, 0)), .03).atau(elips(X(.001, y0 + .018, .070), (.0390 + g, .0230, .040)), .025).atau(kapsul(X(0, .12, -.004), X(.002, .242, -.009), .0300 + g, .0439 + g), .025)
        lilit("lis_bot", f, .203, .020, .0005, .0045, "bot_lis", w, 34, c=(sd * LP, -.006)); jaring("lis_bot", helai([X(0, .216, -.050), X(0, .190, -.054), X(0, .150, -.050)], [.0070, .0075, .0070], [.0040] * 3, lambda p: A(0, 0, -1), 8, 6, .8), w, "bot_lis", garis=.0010)
        def muka(x, s):                                                     # titik pada garis tali sepatu: s 0 = punggung kaki, 1 = atas
            y = .066 + .128 * s; z0 = .052 - .064 * min(1, s * 2.0); c = X(0, y - .022 * (1 - s), z0 - .030); d = nrm(A(x * 11, .55 * (1 - s) ** .8 + .02, 1)); return c + d * (cari_luar(f, c, d) + .0020)
        J = []
        for i in range(6): s0, s1 = i / 6.4, (i + .85) / 6.4; J += [pipa(kurva([muka(-.0135, s0), muka(0, (s0 + s1) / 2), muka(.0135, s1)], 8), .0019, 8, 5, halus=False), pipa(kurva([muka(.0135, s0), muka(0, (s0 + s1) / 2) + A(0, .0010, .0010), muka(-.0135, s1)], 8), .0019, 8, 5, halus=False)]
        q = muka(0, .93); J += [pipa(kurva([q, q + A(s_ * .010, .006, .006), q + A(s_ * .020, -.002, .004), q + A(s_ * .010, -.007, .005), q], 12), .0017, 12, 5, halus=False) for s_ in (-1, 1)] + [pipa(kurva([q, q + A(s_ * .008, -.018, .008), q + A(s_ * .013, -.034, .010)], 7), .0017, 7, 5, halus=False) for s_ in (-1, 1)]; jaring("tali_sepatu", gabung(*J), w, "tali_sepatu", garis=.0007, rapat=.5)

# ================================================================= lengan bawah, sarung tangan taktis
def lengan_bawah():
    lengan_kulit(dari=.215)
    for n, sd in SISI:
        b, d, o = SENDI[n][0], ARAH[n], NORM[n]; w = lambda V, sd=sd: w_lengan(V, sd); pr = lambda s: float(np.interp(s, [.23, .30, .34, .375, .39], [.0370, .0330, .0300, .0275, .0275]))
        if n == "kanan": jaring("lilitan_lengan", putar_jaring([(pr(s) + (.0036 if 0 < k < 6 else -.004), s) for k, s in enumerate((.292, .293, .31, .33, .35, .372, .373))], b, 24, arah(d)), w, "lilitan_lengan", 60, garis=.0012, rapat=1.2)
        jaring("gelang_kulit", putar_jaring([(.022, .350), (.0350, .350), (.0368, .353), (.0368, .374), (.0350, .377), (.022, .377)], b, 24, arah(d)), w, "sarung_t", 60, garis=.0013)
        def pg(u, v, b=b, d=d, o=o): a = u * .62; q = o * cos(a) + Z_ * sin(a); return b + d * (.353 + .021 * v) + q * .0400, q
        papan("pelat_gelang", pg, 9, 4, .0060, w, "pelat_t", 60, uk=(.022, .021), garis=.0011)
        def h(u, v, n=n, d=d, o=o): p = SENDI[n][2] + d * (.010 + .032 * v); a = u * .62; q = o * cos(a) + Z_ * sin(a); return p + o * -.005 + q * .0300 + Z_ * .010 * sin(a), q
        papan("pelat_punggung", h, 9, 6, .0052, f"tangan_{n}", "pelat_t", 60, uk=(.019, .032), garis=.0011); J = [elip_jaring(SENDI[n][2] + d * .0545 + o * .0145 + Z_ * z, (.0046, .0075, .0046), np.stack([Z_, d, o], 1), 6, 8) for z in (-.021, -.007, .007, .021)]; jaring("buku_jari", gabung(*J), f"tangan_{n}", "pelat_t", garis=.0009)

# ================================================================= golok
def ramping_(J, tsu, k=.80):                                             # gagang ramping di telapak supaya jari melingkar penuh
    V = np.array(J[0], float); r = np.hypot(V[:, 0], V[:, 2]); V[:, 1] = np.where(V[:, 1] < 0, V[:, 1] * .52, V[:, 1]); q = np.where(V[:, 1] < tsu + .002, k + (1 - k) * sst(r, .0175, .027), 1.0); V[:, 0] *= q; V[:, 2] *= q; return (V, *J[1:])
def rangka_tangan():
    R, c = rangka_genggam("kanan", MIRING, TSU - .042); return R, SENDI["kanan"][2] + c
def bagian_golok():
    """bilah satu mata melebar dengan ujung condong; +Z mata"""
    k = 26; t = np.linspace(0, 1, k); y = TSU + .006 + BIL * t; lb = np.interp(t, [0, .10, .55, .80, .92, 1], [.0165, .0180, .0205, .0190, .0120, .0006]); pg = np.interp(t, [0, .60, .82, 1], [-.0165, -.0165, -.0150, -.0010]); ms = np.interp(t, [0, .10, .60, .84, .95, 1], [.0165, .0190, .0245, .0200, .0100, .0000]); zc = lengkung_z(y); V = []
    for i in range(k): h = float(np.interp(t[i], [0, .85, 1], [.0034, .0028, .0006])); z0, z1 = zc[i] + pg[i], zc[i] + ms[i]; V += [(0, y[i], z1), (h, y[i], z1 - (z1 - z0) * .36), (h, y[i], z0 + (z1 - z0) * .04), (-h, y[i], z0 + (z1 - z0) * .04), (-h, y[i], z1 - (z1 - z0) * .36)]
    V = np.array(V); T = np.concatenate([kisi(k, 5, True), [(0, 2, 1), (0, 3, 2), (0, 4, 3)], [((k - 1) * 5 + a, (k - 1) * 5 + b, (k - 1) * 5 + c) for a, b, c in ((0, 1, 2), (0, 2, 3), (0, 3, 4))]]); bil = (V, pal(V - V.mean(0), T), np.zeros((len(V), 2)))
    E_ = lambda pr, seg: (lambda J: (J[0] * A(.84, 1, 1.12), J[1], J[2]))(putar_jaring(pr, (0, 0, 0), seg)); gag = E_([(0, -.074), (.0140, -.073), (.0136, -.03), (.0128, .01), (.0136, .05), (.0144, .076), (0, .077)], 16); bs = [E_([(0, -.094), (.0125, -.093), (.0165, -.086), (.0165, -.074), (.0140, -.070), (0, -.069)], 12), E_([(.010, TSU - .010), (.0170, TSU - .009), (.0170, TSU - .001), (.0150, TSU + .012), (.006, TSU + .016)], 12), helai([A(0, TSU - .004, -.034), A(0, TSU - .004, -.012), A(0, TSU - .004, .014), A(0, TSU - .002, .038)], [.0068, .0085, .0085, .0060], [.0060, .0066, .0066, .0052], lambda p: A(1, 0, 0), 12, 8, .9)]; return bil, gag, gabung(*bs)
def golok():
    R, o = rangka_pedang(), MULUT; tulang("sarung", "pinggul", o); TK.KAKU.add("sarung"); g0 = o - T_SARUNG * TSU; tulang("pedang_sarung", "sarung", g0); TK.KAKU.add("pedang_sarung"); Rt, ct = rangka_tangan(); tulang("pedang_tangan", "tangan_kanan", ct); TK.KAKU.add("pedang_tangan"); TK.SKALA.update(pedang_sarung=lambda h: h < .5, pedang_tangan=lambda h: h >= .5); bil, gag, bs = bagian_golok(); gag, bs = ramping_(gag, TSU), ramping_(bs, TSU); ps = lambda J, R, c: (J[0] @ R.T + c, J[1], J[2])
    for Rr, c, t in ((R, g0, "pedang_sarung"), (Rt, ct, "pedang_tangan")): jaring("golok_bilah", ps(bil, Rr, c), t, "golok_bilah", 20, garis=.0012, lokal=(Rr, c), rapat=2.0); jaring("golok_gagang", ps(gag, Rr, c), t, "golok_gagang", garis=.0011, lokal=(Rr, c), rapat=2.0); jaring("golok_besi", ps(bs, Rr, c), t, "besi_tua", 40, garis=.0010)
    for s_ in (.16, .235): p = g0 + R[:, 1] * s_; jaring("pengait", ps(gabung(helai([A(0, 0, -.030), A(-.0065, 0, -.018), A(-.0075, 0, .010), A(-.0060, 0, .034), A(.004, 0, .038)], [.0085] * 5, [.0030] * 5, lambda q: A(-1, 0, 0) if q[2] < .030 else A(0, 0, 1), 16, 7, .8)), np.stack([-R[:, 0] if R[:, 0][2] > 0 else R[:, 0], R[:, 1], R[:, 2]], 1), p), "pinggul", "kulit", 60, garis=.0011)

# ================================================================= warna
def garis_putih(x0, x1, y0, y1, ppm, gb): K = Kanvas(x0, x1, y0, y1, ppm); K.dasar([(y1, "#000000"), (y0, "#000000")]); gb(K); return K.beku()
def warna():
    def plester(K):
        def pl(cx, cy, a, h, t, w="#6e5a52", tg="#55443e"):
            c, s = cos(rad(a)), sin(rad(a)); R = lambda x, y: (cx + x * c - y * s, cy + x * s + y * c); q = [R(sx * (h - t * .5 + t * .5 * cos(b)) if 0 else sx * (h - t) + t * cos(b), t * sin(b)) for sx, bs in ((1, np.linspace(-math.pi / 2, math.pi / 2, 9)), (-1, np.linspace(math.pi / 2, math.pi * 1.5, 9))) for b in bs]; K.bidang(q, w, 1, False); K.bidang([R(-h * .36, -t), R(h * .36, -t), R(h * .36, t), R(-h * .36, t)], tg, .75, False); K.garis(q + [q[0]], .0007, "#3a2a26", .9, False)
        pl(.0005, 1.2935, 0, .0185, .0052); pl(.0640, 1.2560, 128, .0165, .0052); pl(-.0660, 1.2590, 28, .0120, .0042)
    lukis.acak(47); wajah(kulit=KULIT, iris="#8e3a30", iris_bawah="#e08a5c", mata="tegas", bentuk="tegas", pola=None, sorot="lonjong", alis="#2a1c1e", alis_gaya="tegas", alis_tebal=1.35, alis_miring=.30, hidung="tegas", mulut="cemberut", rona_pipi=0, garis_mata="#201517", tinggi_mata=.80, tanda=plester)
    warna_rambut("#26222a", ujung="#7e2024", y_ujung=1.150, lembut=.10, kilau="#4c4650", sorot="#332e37", y_bawah=1.05)
    cat_polos(perak="#8d9099", perak_tua="#6c6e77", besi_tua="#4a4c55", merah_tua="#642829", jaket_dalam="#5e2526", manset="#4e2a2b", bilah_kecil="#9aa0ac", gagang_pisau="#3b3c44", bot_lis="#2c2829", tali_sepatu="#17161a", sol="#26242a", pelat_t="#4b4c52", sarung_t="#26262b")
    bahan("kilap", "perak", "bilah_kecil", "golok_bilah"); bahan("licin", "besi_tua", "perak_tua", "lutut", "pelat_t", "gesper_klip", "bot"); TK.POLOS.pop("manset")
    g = garis_tipis; TU = rgb("#121115"); KL, KL2 = rgb("#43332c"), rgb("#261c18"); MR, MR2, MR3 = rgb("#80322c"), rgb("#4f1c1d"), rgb("#994438")
    def lipat_(K, L):
        for P, w in L: K.garis(P, [0, w, w * .8, 0], "#ffffff", .75, blur=.0018); K.garis(P, [0, w * .35, w * .25, 0], "#ffffff", .8, blur=.0004)
    def ldp(K): [lipat_(K, [([(s * .105, 1.060), (s * .118, 1.010), (s * .108, .950)], .014), ([(s * .130, .985), (s * .116, .940), (s * .122, .900)], .012), ([(s * .084, .985), (s * .094, .940), (s * .088, .905)], .010)]) for s in (-1, 1)]
    def lbk(K): lipat_(K, [([(-.09, 1.02), (-.02, .985), (.06, 1.00), (.10, 1.03)], .010), ([(-.12, .97), (-.05, .925), (.04, .935), (.11, .975)], .014), ([(-.10, .915), (0, .895), (.09, .915)], .010), ([(-.125, 1.05), (-.112, 1.00), (-.122, .94)], .012), ([(.125, 1.05), (.112, 1.00), (.122, .94)], .012)])
    def lambang(K):
        for s in (-1, 1):
            for P, r in (([(0, .938), (.004, .985), (.014, 1.022), (.012, 1.055)], .0050), ([(.004, .950), (.020, .985), (.040, .996), (.048, 1.018), (.036, 1.034), (.030, 1.020)], .0052), ([(.006, .945), (.032, .966), (.060, .980), (.074, 1.004), (.070, 1.036), (.056, 1.058)], .0056), ([(.018, .990), (.030, 1.022), (.026, 1.050)], .0040), ([(.046, .975), (.068, .968), (.080, .976)], .0036)): K.garis([(s * x, y) for x, y in P], [.0004, r, r * .8, .0004], "#ffffff", .85)
        K.garis([(0, .935), (0, .990), (0, 1.045)], [.0004, .0050, .0004], "#ffffff", .85)
    LD, LB, LM = garis_putih(-.2, .2, .86, 1.12, 1100, ldp), garis_putih(-.2, .2, .86, 1.12, 1100, lbk), garis_putih(-.1, .1, .92, 1.07, 2200, lambang)
    def lap(y): return np.interp(y, [1.000, 1.020, 1.090, 1.130], [0, .016, .046, .030])
    def jaket_c(P, N, b):
        x, y, z = P.T; sL, sR = s_lengan(P, "kiri"), s_lengan(P, "kanan"); kr = x > 0; s = np.where(kr, sL, sR); jr = np.where(kr, jr_lengan(P, "kiri"), jr_lengan(P, "kanan")); n1 = np.where(kr[:, None], NORM["kiri"], NORM["kanan"]); qv = P - np.where(kr[:, None], SENDI["kiri"][0], SENDI["kanan"][0]); a = np.arctan2(qv[:, 2], (qv * n1).sum(1)); ln = (s > .055) & (jr < .090) & (np.abs(x) > .135); c = ramp(np.clip((y - .87) / .3, 0, 1), [(0, "#322f31"), (.5, "#383536"), (1, "#3f3b3c")])
        fl = np.sin(62 * s + 2.4 * np.sin(a + .6)) * np.exp(-((s - .195) / .065) ** 2); c = np.where(ln[:, None], c * (1 + .20 * fl)[:, None], c); c = np.where(ln[:, None], lerp(c, TU, .55 * np.clip(-fl - .30, 0, 1)), c); bw = ~ln; lp = np.where(z > 0, LD.contoh(x, y)[:, 0], LB.contoh(-x, y)[:, 0]) * bw; c = lerp(c, TU, .60 * np.clip(lp, 0, 1)); c = c * (1 + .16 * sst(y, 1.10, 1.17) * bw)[:, None]
        em = LM.contoh(-x, y)[:, 0] * (z < 0) * bw * (np.abs(x) < .098); nk = .62 + .38 * np.sin(x * 160 + 3 * np.sin(y * 120)) * np.sin(y * 190); c = lerp(c, rgb("#8c8075"), .62 * np.clip(em, 0, 1) * np.clip(nk, .25, 1))
        q = np.abs(x) - xb(y); m = (q < lap(y)) & (z > .02) & (y > 1.0) & bw; c = np.where(m[:, None], lerp(MR, MR2, .5 * sst(-y, -1.09, -1.02)), c); c = lerp(c, TU, .9 * g(q - lap(y), .0012) * (z > .02) * (y > 1.0) * bw); c = lerp(c, rgb("#8a8d96"), .95 * (g(q - .0030, .0012) * (np.sin(y * 1500) > -.2) + .6 * g(q - .0062, .0007)) * (z > .02) * (y < 1.03) * bw)
        c = lerp(c, TU, .85 * g(y - .902, .0011) * bw); c = lerp(c, TU, .7 * g(y - 1.056 - .010 * np.cos(x * 20), .0010) * bw * (z < 0)); c = lerp(c, TU, .75 * (g(np.abs(x) - .104, .0010)) * bw * (z < 0) * (y < 1.05) * (y > .902)); c = lerp(c, TU, .8 * g(s - .014 - .010 * np.cos(a), .0011) * (jr < .09) * (y > 1.0) * (np.abs(x) > .11))
        k = (np.abs(x) - .100) + (y - .960) * .55; c = lerp(c, KL * .8, .95 * np.clip(1.5 - np.abs(k) / .0038, 0, 1) * (np.abs(y - .953) < .024) * (z > .02) * bw); c = lerp(c, TU, .8 * g(np.abs(k) - .0048, .0008) * (np.abs(y - .953) < .024) * (z > .02) * bw); v2 = np.sin(P @ A(210, 130, 90) + 3 * np.sin(P @ A(31, 47, 23))) * np.sin(P @ A(-60, 90, 70) + 2 * np.sin(P @ A(50, -20, 40))); return lerp(c, rgb("#5c5350"), .22 * np.clip((v2 - .80) * 6, 0, 1))
    def tudung_c(P, N, b): u, v = b["uvp"].T; bl_ = v > 1.5; v = v % 2; t = (u * 2 - 1); c = ramp(np.clip(v, 0, 1), [(0, "#45403f"), (.45, "#413d3e"), (1, "#2d2a2c")]); c = np.where((v < .27)[:, None], lerp(MR2, MR, sst(v, .05, .25)), c); c = lerp(c, TU, .85 * g(v - .27, .010)); c = lerp(c, TU, .55 * g(v - .34, .008)); c = lerp(c, TU, .7 * g(np.abs(t) - .22, .010) * (v > .34)); f = np.sin(t * 17 + 3 * v); c = c * (1 + .13 * f * sst(v, .35, .7))[:, None]; return np.where(bl_[:, None], MR2, c)
    def manset_(P, N, b): c = np.tile(rgb("#472b2c"), (len(P), 1)); v = np.sin(P @ A(60, 150, 40) + 2.5 * np.sin(P @ A(40, -30, 70))); c = lerp(c, rgb("#2f1a1c"), .6 * sst(v, .3, .95)); return c * (1 + .14 * N[:, 1])[:, None]
    def saku_(P, N, b): u, v = b["uvp"].T; hw, hh = b["uk"]; d = np.minimum((1 - np.abs(u)) * hw, np.minimum(v % 2, 1 - v % 2) * hh); c = np.tile(rgb("#3a3637"), (len(P), 1)) * (1.08 - .18 * (v % 2))[:, None]; return lerp(c, TU, .8 * g(d - .0055, .0009))
    def syal_(P, N, b):
        x, y, z = P.T; q = P; c = np.tile(MR, (len(P), 1)) * (1 + .13 * np.sin(q @ A(30, 60, 25)))[:, None]
        if b["nama"] == "syal":
            a = np.arctan2(z + .01, x); e = N[:, 1]; k = np.zeros(len(P))
            for h, w_, f_ in ((.62, .11, 1.0), (.10, .13, 1.7), (-.40, .11, 2.3)): k = np.maximum(k, g(e - h - .16 * np.sin(3 * a * f_ + h * 9), w_) * (.45 + .55 * np.sin(2 * a * f_ + h * 5) ** 2))
            return lerp(lerp(c, MR3, .35 * sst(e, .3, .9)), MR2, .75 * k)
        if b.get("uvp") is not None: u, v = b["uvp"].T; c = lerp(c, MR2, .60 * sst(v, .45, .95)); c = lerp(c, MR2, .55 * g(np.sin(u * 2.6 + v * 5.0) - .3, .16)); c = lerp(c, MR3, .25 * g(np.sin(u * 2.6 + v * 5.0) + .5, .20)); lb = np.maximum(1 - np.hypot((u - .35) * 1.6, (v - .80) * 13), 1 - np.hypot((u + .42) * 2.2, (v - .90) * 15)); c = lerp(c, rgb("#2a0d10"), .85 * sst(lb, .0, .25))
        return c
    def kaos_(P, N, b): x, y, z = P.T; c = np.tile(rgb("#2b2a2e"), (len(P), 1)); k = np.exp(-((y - 1.005 - .012 * np.cos(x * 34)) / .010) ** 2) + np.exp(-((y - .960 + .3 * np.abs(x)) / .008) ** 2) * .8 + np.exp(-((y - .905 - .010 * np.sin(x * 60)) / .007) ** 2) * .7; c = c * (1 + .22 * sst(y, .98, 1.07) * sst(z, .0, .06))[:, None]; return lerp(c, rgb("#131216"), .6 * np.clip(k, 0, 1) * (z > .03) * (np.abs(x) < .085))
    def kulit_(P, N, b):
        c = np.tile(KL, (len(P), 1)) * (1 + .12 * np.sin(P[:, 0] * 160 + P[:, 1] * 90) * np.sin(P[:, 1] * 210 + P[:, 2] * 130))[:, None]
        if b.get("uvp") is None: return c
        t, v = b["uvp"].T; return lerp(c, KL2, .75 * g(np.abs(v) - .66, .07))
    def kantong_(P, N, b): return np.tile(rgb("#3e302a"), (len(P), 1)) * ((1 + .10 * np.sin(P[:, 0] * 150) * np.sin(P[:, 1] * 170)) * (1 + .12 * N[:, 1]))[:, None]
    def kain_(P, N, b): t, v = b["uvp"].T; k = np.sin(v * 5 + 9 * np.sin(t * TAU * 2 + 1)); return lerp(np.tile(MR * .92, (len(P), 1)), MR2, .7 * sst(k, .35, .9))
    def klip_(P, N, b): c0 = P.mean(0); n_ = nrm(A(c0[0], 0, c0[2])) if np.ptp(P[:, 1]) < .06 else Z_; c = np.tile(rgb("#6f727b"), (len(P), 1)); return lerp(c, rgb("#33353c"), .8 * np.clip(1.4 - np.abs(np.abs(P[:, 1] - c0[1]) - .0075) / .0022, 0, 1) * (N[:, 1] < .5) * (N[:, 1] > -.5))
    def celana_(P, N, b):
        x, y, z = P.T; sd = np.sign(x); a = np.arctan2((np.abs(x) - LP), z); c = ramp(np.clip((y - .29) / .60, 0, 1), [(0, "#28272a"), (.35, "#302e31"), (.8, "#343234"), (1, "#2c2a2d")]); f = np.sin(58 * y + 4 * np.sin(a * 2)) * np.exp(-((y - .475) / .05) ** 2) * .8 + np.sin(110 * y + 3 * np.sin(a * 3)) * np.exp(-((y - .335) / .035) ** 2) + .8 * np.sin(48 * y + 26 * np.abs(x) + 2 * np.sin(a * 2)) * np.exp(-((y - .67) / .06) ** 2); c = c * (1 + .17 * f)[:, None]; c = lerp(c, TU, .50 * np.clip(f - .40, 0, 1) * 1.4)
        c = lerp(c, TU, .8 * g(x, .0011) * (y > .70) * (y < .80)); c = lerp(c, TU, .75 * g(np.abs(x) - .062 - (.79 - y) * .55, .0010) * (z > .02) * (y > .70) * (y < .79)); c = lerp(c, TU, .7 * g(y - .595 - .012 * np.sin(a * 2), .0010) * (z > .0) * (x > 0)); bx, by = np.abs(np.abs(x) - .062) - .030, np.abs(y - .735) - .032; return lerp(c, TU, .75 * g(np.maximum(bx, by + .3 * np.clip(np.abs(np.abs(x) - .062) - .012, 0, 1) * (y < .735)), .0010) * (z < -.02))
    def lutut_(P, N, b): u, v = b["uvp"].T; v = v % 2; hw, hh = b["uk"]; d = np.minimum((1 - np.abs(u)) * hw, np.minimum(v, 1 - v) * hh); c = np.tile(rgb("#4c4a4d"), (len(P), 1)) * (1.10 - .28 * v + .10 * u)[:, None]; c = lerp(c, rgb("#77747a"), .8 * g(d - .0080, .0011)); c = lerp(c, rgb("#2b292c"), .8 * g(d - .0100, .0009)); r = np.sin(u * 23 + 7 * v) * np.sin(v * 31 + 3 * u); return lerp(c, rgb("#716d73"), .6 * sst(r, .86, .97))
    def lilit_k(P, N, b): c = balutan(P, (np.sign(P[:, 0].mean()) * LP, -.006), P[:, 1], .021, .5, ("#3a3436", "#191719")); return c
    def lilit_l(P, N, b): q = P - SENDI["kanan"][0]; s = q @ ARAH["kanan"]; a = np.arctan2(q[:, 2], q @ NORM["kanan"]); f = ((s + .010 * a / math.pi) / .013) % 1; c = np.tile(rgb("#37343a"), (len(P), 1)) * (1.10 - .2 * f)[:, None]; return lerp(c, TU, .8 * g(np.minimum(f, 1 - f) * .013, .0010))
    def tangan_(P, N, b):
        n = "kanan" if P[:, 0].mean() < 0 else "kiri"; b3 = SENDI[n][2]; d, pn = ARAH[n], JARI[n]["pn"]; q = (P - b3) / TG; s = q @ d; zz = q[:, 2]; ds, pj = kulit_rata(KULIT); ib = sst(zz, .19, .23) * (s < .62); bt = np.where(ib > .5, .40, .600 + .02 * np.cos(zz * 18)); sr = s < bt; hit = np.tile(rgb("#28272b"), (len(P), 1)); hit = lerp(hit, rgb("#0f0e11"), .8 * g(s - bt + .030, .010)); hit = hit * (1 + .10 * np.sin(zz * 30) * np.sin(s * 26))[:, None]; return np.where(sr[:, None], hit, ds), np.where(sr[:, None], 0, pj)
    def bot_(P, N, b):
        x, y, z = P.T; sd = np.sign(x.mean()); u = (x - sd * LP) * sd; c = ramp(np.clip(y / .2, 0, 1), [(0, "#262223"), (1, "#353031")]) * (1 + .10 * np.sin(y * 170 + 20 * u) * np.exp(-((y - .105) / .03) ** 2))[:, None]; tm = z - .070 - .10 * np.clip(.060 - y, 0, 1) + 2.2 * u * u * 6; mt = tm > 0; c = np.where(mt[:, None], ramp(np.clip((y - .024) / .036, 0, 1), [(0, "#4b4a4e"), (.6, "#5f5e64"), (1, "#75747b")]), c); c = lerp(c, TU, .85 * g(tm, .0014)); lk = np.abs(u) - .021 - .14 * np.clip(.055 - z, 0, .05) * (y < .10); c = lerp(c, TU, .8 * g(lk, .0011) * (z > .0) * (y > .050) * (y < .195)); c = np.where(((lk < 0) & (z > .0) & (y > .050) & (y < .195) & ~mt)[:, None], c * .72, c); return lerp(c, TU, .75 * g(z + .030 + .25 * (y - .06), .0011) * (y < .095) * (y > .03))
    def bilah_(P, N, b): R, c0 = b["lokal"]; q = (P - c0) @ R; y, zz = q[:, 1], q[:, 2] - lengkung_z(q[:, 1]); c = ramp(np.clip((zz + .017) / .040, 0, 1), [(0, "#2e3036"), (.42, "#454850"), (.60, "#5a5e68"), (.66, "#a9afbb"), (.86, "#c5cad4"), (1, "#e6e9ef")]); c = lerp(c, rgb("#24262b"), .85 * np.clip(1.5 - np.abs(zz + .0070) / .0028, 0, 1) * (y > TSU + .03) * (y < TSU + .24)); k = np.sin((y - TSU) * 190) * np.sin((zz + .007) * 900 + 5 * np.sin(y * 90)); return lerp(c, rgb("#7d828d"), .7 * sst(np.abs(k), .5, .8) * (np.abs(zz + .007) < .0030) * (y > TSU + .04) * (y < TSU + .17))
    def gagang_(P, N, b): R, c0 = b["lokal"]; q = (P - c0) @ R; y, zz = q[:, 1], q[:, 2]; k = (y + .066) / .0190; i = np.round(k); dd = np.abs(zz) / .0085 + np.abs(k - i) * .0190 / .0075; c = np.tile(rgb("#2b2a2e"), (len(P), 1)); c = np.where((dd < 1)[:, None], rgb("#4f4d54"), c); return lerp(c, rgb("#141317"), .9 * g(dd - 1, .14))
    def talim(P, N, b): return np.tile(rgb("#6f2a28"), (len(P), 1)) * (1 + .10 * N[:, 2])[:, None]
    def sarung_t_(P, N, b): return np.tile(rgb("#29282c"), (len(P), 1)) * (1 + .12 * N[:, 1])[:, None]
    TK.POLOS.pop("sarung_t")
    for n, f in dict(jaket=jaket_c, tudung=tudung_c, manset=manset_, saku_lengan=saku_, saku=saku_, syal=syal_, kaos=kaos_, kulit=kulit_, kulit_kantong=kantong_, kain_merah=kain_, gesper_klip=klip_, celana=celana_, lutut=lutut_, lilitan_kaki=lilit_k, lilitan_lengan=lilit_l, tangan=tangan_, bot=bot_, golok_bilah=bilah_, golok_gagang=gagang_, tali_merah=talim, sarung_t=sarung_t_).items(): cat_fungsi(n, f)

def bentuk():
    warna(); kulit(); rambut_kenjiro(); kaos(); celana_(); sabuk_(); perlengkapan_kaki(); bot(); jaket_(); tudung(); tali_bahu(); syal_merah(); lengan_bawah(); tangan(warna="tangan"); golok()

from jurus import gerak, EFEK_SENDIRI
