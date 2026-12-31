# Rakael - pengembara berjubah hijau dengan pedang bersarung, dibuat dari gambar turnaround (depan, samping, belakang).
from perlengkapan import *; from tokoh_ukuran import *; from muka import kulit_rata
NAMA = "Rakael"; VERSI = "1.1"
UKURAN = dict(tinggi=1.70, kepala=.86, kaki=1.15, badan=1.07, lengan=1.12, bahu=1.02, pinggul=1.0)
EFEK = dict(utama="#4fcf8e", terang="#dcffe9", kedua="#3fb0a8", percik="#ffe39a", inti="#ffffff")
KULIT = "#f9dbc6"; BADAN = lambda V: satu(len(V), "badan"); WP = lambda V: w_batang(V, .815, .955); FT = dada_(True, .0045)

# ================================================================= rambut gelap berujung perak, kuncir tinggi
def gelap(V): return np.full(len(V), .16)
def rambut_rakael():
    rambut_dasar(); g = np.random.default_rng(37); T0 = A(.004, 1.462, -.098)
    for sd in (-1, 1):                                                      # ditarik ke ikatan kuncir
        for i, az in enumerate(np.linspace(52, 178, 13)):
            j = g.uniform(-1, 1, 3); e0 = np.interp(az, [52, 110, 178], [-2, -14, -26]); up = .0025 * (i % 2); q = T0 + A(sd * .018 * (1 - i / 13), -.004, .010 - .012 * i / 13); m_ = bl(sd * az * .98, (e0 + 70) / 2, .013 + up); rambut("rambut_ats", [bl(sd * az, e0 - 8, .0015), bl(sd * az, e0 + 10, .0085 + up), bl(sd * az, e0 + 28, .0115 + up), m_, (m_ * .35 + q * .65) + luar(m_) * .012, q], [.010, .021, .0245, .0230, .0165, .0080], [.004, .009, .011, .011, .010, .007], 20, bobot_=kep, naik_warna=gelap)
        for az, el, L_, nk, w in ((62, 34, .070, .15, .0150), (76, 14, .078, .05, .0160), (92, -4, .070, -.05, .0150), (70, -8, .060, -.10, .0140)):       # ujung mencuat di sisi
            p, q = bl(sd * az, el + 14, .017), bl(sd * (az + 3), el, .020); o = luar(q); t = nrm(q - p); e = nrm(t * .5 + o * .8 + A(0, nk, 0)); rambut("rambut_ats", [bl(sd * az, el + 38, .010), bl(sd * az, el + 26, .015), p, q, q + nrm(t + o * .5) * L_ * .45, q + nrm(t + o * .5) * L_ * .45 + e * L_ * .60], [.006, w * 1.2, w * 1.5, w * 1.35, w * .8, .0005], [.004, .009, .012, .012, .008, .0005], 15, bobot_=kep, naik_warna=gelap)
        for a0, a1, x, y, z, w, up in ((44, 58, .0920, 1.206, .070, .0150, .003), (54, 68, .1010, 1.178, .054, .0160, .001), (66, 80, .1090, 1.222, .028, .0140, .004)): rambut("poni", [bl(sd * a0 * .5, 85, .0095), bl(sd * a0 * .8, 72, up + .0065), bl(sd * a0, 54, up + .0085), bl(sd * (a0 + a1) / 2, 32, up + .0100), bl(sd * a1, 10, up + .0085), (sd * (x + .009), (1.330 + y) / 2, z + .006), (sd * x, y + .020, z + .003), (sd * (x + .006), y - .006, z + .004)], [.004, w * .6, w * .95, w * 1.15, w * 1.10, w * .85, w * .52, .0005], [.002, .006, .008, .010, .009, .007, .005, .0005], 24, bobot_=kep)
    for az in np.linspace(118, 242, 9): j = g.uniform(-1, 1, 2); a = rad(az); c = lambda k, y: A(sin(a) * .1165 * k, y, -.010 + cos(a) * .124 * k); rambut("rambut_blk", [bl(az, 20, .000), bl(az, -4, .003), c(.98, 1.262), c(.96, 1.226 + .010 * j[0]), c(1.02, 1.196 + .012 * j[1])], [.014, .024, .024, .015, .0006], [.006, .011, .011, .008, .0006], 13, naik_warna=gelap)
    c = 12
    for a0, a1, x, y, w, tw, up in ((-52, -64, -.1000, 1.270, .0170, -.006, .001), (-40, -52, -.0850, 1.306, .0185, -.014, .005), (-27, -40, -.0600, 1.330, .0195, -.016, .001), (-14, -26, -.0330, 1.316, .0190, -.016, .006), (-2, -12, -.0080, 1.300, .0185, -.012, .002), (24, 38, .0560, 1.332, .0185, .014, .002), (36, 52, .0820, 1.302, .0180, .012, .006), (50, 64, .1000, 1.262, .0165, .005, .001)):      # poni menyapu ke kanan, ujung tajam
        zf = lambda x, y: -.010 + .1215 * math.sqrt(max(0, 1 - (x / .1165) ** 2)) * math.sqrt(max(.2, 1 - ((y - 1.366) / .150) ** 2)) + .003; rambut("poni", [bl(c + (a0 - c) * .22, 83, .0085), bl(c + (a0 - c) * .55, 71, up + .0070), bl(c + (a0 - c) * .88, 56, up + .0095), bl(a0, 40, up + .0110), (x * .92 - tw * .8, y + .046, zf(x * .9, y + .046) + .010 + up * .4), (x - tw * .2, y + .019, zf(x, y + .019) + .007 + up * .4), (x + tw * .7, y - .004, zf(x, y) + .004)], [.004, w * .62, w, w * 1.18, w * .95, w * .44, .0005], [.002, .006, .009, .0115, .0095, .0055, .0005], 22, bobot_=kep, naik_warna=gelap)
    # kuncir tinggi berduri, jatuh ke belakang kiri
    P_ = kurva([T0, (.022, 1.482, -.150), (.056, 1.446, -.202), (.082, 1.360, -.226), (.094, 1.262, -.226), (.100, 1.190, -.216)], 46); w = tulang_rantai("kuncir", P_, [0, 16, 30, 45], "kepala", kaku=(46, 34, 28), redam=3.8, batas=("kepala", .0, -1)); n = 13
    for i in range(n):
        a = TAU * i / n; d = nrm(A(cos(a), .15, sin(a) * .7)); j = g.uniform(-1, 1, 3); L_ = .74 + .30 * g.uniform(); K = []
        for q in np.linspace(0, 1, 7): K.append(P_[min(45, int(q * L_ * 45))] + d * np.interp(q, [0, .2, .55, .85, 1], [.007, .026, .036, .040, .058]))
        rambut("kuncir", K, [.009, .0160, .0195, .0190, .0160, .0100, .0005], [.007, .012, .013, .012, .010, .006, .0005], 24, bobot_=w, acuan=lambda p, d=d: d, gantung=True)
    for P2, ww in (([T0, (-.006, 1.500, -.106), (-.022, 1.530, -.098), (-.052, 1.546, -.086)], .0120), ([T0, (.012, 1.500, -.112), (.004, 1.532, -.122), (.022, 1.560, -.104)], .0130), ([T0, (.030, 1.498, -.122), (.066, 1.530, -.124), (.112, 1.530, -.112)], .0130), ([T0, (.044, 1.480, -.140), (.098, 1.478, -.160), (.146, 1.446, -.160)], .0130)): rambut("jambul", P2, [.008, ww, ww * .85, .0005], [.007, ww * .8, ww * .6, .0005], 14, bobot_=lambda V: campur(kep(V), satu(len(V), w.tulang[0]), sst(np.linalg.norm(V - T0, axis=1), .02, .08) * .7), acuan=lambda p: A(.2, 1, .2), naik_warna=gelap)
    o = nrm(P_[4] - T0); B_ = bingkai(o); J = [pipa([T0 + o * h + B_ @ A(cos(b) * .0165, sin(b) * .0165, 0) for b in np.linspace(0, TAU, 20, endpoint=False)], .0036, m=6, acuan=lambda _: o, tutup=True) for h in (.004, .010, .016)]; jaring("tali_hijau", gabung(*J), "kepala", "tali_hijau", garis=.0008); q0 = T0 + A(.010, .006, -.020); t = tulang("tali_rambut", "kepala", q0, (.02, -.14, -.05), 22, 3.0, 1.0, 70, batas=("kepala", .0, -1)); f = lambda *P: pipa(kurva([q0 + A(*p) for p in P], 20), .0030, 20, 6, halus=False); jaring("tali_hijau", gabung(f((0, 0, 0), (-.012, -.020, -.030), (-.018, -.054, -.050), (-.004, -.058, -.054), (.002, -.030, -.040), (0, 0, 0)), f((0, 0, 0), (.004, -.040, -.040), (.006, -.090, -.056), (.002, -.134, -.060)), elip_jaring(q0 + A(.002, -.136, -.060), (.0050, .0060, .0050), None, 6, 8), helai([q0 + A(.002, -.138, -.060), q0 + A(.004, -.156, -.061), q0 + A(.005, -.172, -.060)], [.0030, .0072, .0085], [.0030, .0030, .0016], lambda _: A(0, 0, -1), 7, 6, 1.0)), t, "tali_hijau", garis=.0008)

# ================================================================= tunik tanpa lengan, kerah tegak, tali silang
def tunik():
    atasan("tunik", perempuan=True, longgar=.0045, lengan=0, leher="bulat", y_bawah=.845, y_leher=1.158); B_ = TK.B[-1]; B_["nama"] = "tunik"; B_["rapat"] = 1.7
    def f(u, v): bk = .30 + .30 * (1 - v) ** 1.2; t2 = np.sign(u) * (bk + (math.pi - bk) * abs(u)); y = 1.188 - .062 * v - .008 * cos(t2) * v; a = .0590 + .0040 * v + .0180 * v ** 2.2; return A(a * sin(t2), y, -.008 + a * 1.04 * cos(t2) + .010 * v ** 2 * max(0, cos(t2))), nrm(A(sin(t2), .2 + .5 * v, cos(t2)))
    for sd in (-1, 1): papan("kerah", lambda u, v, sd=sd: f(sd * max(1e-6, .5 + .5 * u), v), 27, 9, .0050, lambda V: campur(BADAN(V), satu(len(V), "kepala"), .08 * sst(V[:, 1], 1.14, 1.18)), "kerah", 50, garis=.0013, uk=(.11, .062), sisi=sd, rapat=1.3)
    Z2 = lambda x, y, g=.0: A(x, y, permukaan_z(FT, x, y) + g); J = [elip_jaring(Z2(sd * .034, y, .0012), (.0062, .0062, .0034), None, 6, 12) for sd in (-1, 1) for y in (1.075, 1.000, .944, .892)]; jaring("emas", gabung(*J), WP, "emas", garis=.0008)
    F1 = lambda x, y: (x, y, permukaan_z(FT, x, y) + .004); bk = lambda x, y: (x, y, -.12)
    A1 = [bk(.070, 1.120), (.085, 1.158, -.045), (.084, 1.150, .035), F1(.062, 1.100), F1(.010, 1.045), F1(-.050, .992), F1(-.098, .950), (-.125, .930, .02), (-.110, .925, -.06), bk(-.050, .935), bk(.030, 1.030), bk(.070, 1.120)]; B1 = [F1(-.066, 1.092), F1(-.036, 1.050), F1(.004, 1.006), F1(.052, .972), F1(.098, .952), (.126, .948, .01), (.106, .952, -.075), bk(.040, .972), bk(-.040, 1.020), (-.090, 1.090, -.080), (-.092, 1.140, -.02), (-.080, 1.130, .06), F1(-.066, 1.092)]
    tali_jalur("tali_dada", FT.tebal(.002), A1, .026, .0052, "kulit", BADAN, g=.0020, n=84, rapat=1.5); tali_jalur("tali_dada", FT.tebal(.002), B1, .024, .0052, "kulit", BADAN, g=.0078, n=84, rapat=1.5)
    p = Z2(-.034, 1.047, .0155); R = np.stack([nrm(A(.70, -.72, 0)), nrm(A(.72, .70, 0)), Z_], 1); jaring("gesper", gabung(gesper_(p, R, .0200, .0180, .0034), pipa([p + R @ A(-.020, 0, 0), p + R @ A(.010, 0, .003)], .0022, 3, 6, halus=False)), "badan", "gesper_tua", 50, garis=.0009); q = [Z2(-.020, 1.034, .0150), Z2(.002, 1.008, .0165), Z2(.022, .984, .0150), Z2(.036, .962, .0135)]; jaring("tali_ujung", helai(q, [.0125, .0130, .0130, .0110], [.0040] * 4, lambda _: Z_, 11, 6, .8), "badan", "kulit", 60, garis=.0012); u = Z2(.006, 1.004, .0195); padat("tali_ujung", kotak(u, (.0165, .0058, .0030), .002, (0, 0, 45)), .0022, 300, "badan", "kulit", garis=.0010)
    # jahitan silang di sisi kiri: dilukis

# ================================================================= sabuk kain, sabuk kulit, kantong, belahan tunik
PB_ = [(.90, .116, .102, .010), (.84, .128, .114, .007), (.76, .150, .134, .003), (.68, .172, .156, .001), (.60, .192, .176, 0), (.48, .216, .200, 0), (.40, .228, .212, 0)]
def pada(th, y, g=0.0):
    Y = [p[0] for p in PB_][::-1]; a, b, z = (float(np.interp(y, Y, [p[i] for p in PB_][::-1])) for i in (1, 2, 3)); n = nrm(A(sin(th) / a, 0, cos(th) / b)); return A(a * sin(th), y, z + b * cos(th)) + n * g, n
WK = lambda V: w_kain(V, .80, .62, .95, .8)
def bawahan():
    sbk = np.random.default_rng(8).uniform(-1, 1, 60)
    for sd in (-1, 1):                                                      # dua belahan panjang dengan belahan di punggung
        t0, t1 = (.78, math.pi - .012) if sd > 0 else (.70, math.pi - .012); n, m = 13, 33; G = np.zeros((n, m, 3))
        for i in range(m):
            u = i / (m - 1); th = sd * (t0 + (t1 - t0) * u); dp = 1 - sst(u, .0, .30); bl_ = sst(u, .82, 1.0); hem = .520 - .040 * dp - .026 * bl_ + (.010 * sbk[i] if .25 < u < .8 else 0)
            for j in range(n): v = j / (n - 1); y = .866 + (hem - .866) * v; lp = .0065 * sin(u * 15 + sd) * v + .004 * sin(u * 29) * v; th2 = th - sd * (.16 * sst(v, .1, 1) * (1 - u) ** 3 * -1) - sd * .10 * sst(v, .25, 1) * bl_ * (u - .82) / .18; G[j, i] = pada(th2, y, .0060 + lp)[0]
        nk = np.cross(G[6, 17] - G[6, 16], G[7, 16] - G[6, 16]) @ (G[6, 16] * [1, 0, 1]); lembar("bawahan", G if nk > 0 else G[:, ::-1], .0046, WK, "bawahan", 80, garis=.0016, rapat=1.5, balik=nk <= 0)
    def tb(u, v): y = .866 - (.170 + .020 * (1 - abs(u))) * v; x = -.030 + (.054 + .012 * v) * u; Y = [p[0] for p in PB_][::-1]; a = float(np.interp(y, Y, [p[1] for p in PB_][::-1])); p, n_ = pada(math.asin(np.clip(x / a, -1, 1)), y, .0035); return p, n_
    papan("panel_depan", tb, 13, 11, .0046, WK, "panel_depan", 60, uk=(.060, .188), garis=.0014, rapat=1.4)
Y1, Y2 = lambda t: .860 - .012 * sin(t + .3), lambda t: .842 + .030 * sin(t - .25)
def sabuk_():
    fk = kerucut([(1.0, .122, .110, .010), (.93, .1175, .1050, .009), (.90, .1175, .1040, .008), (.86, .1250, .1110, .007), (.80, .142, .128, .004), (.74, .158, .143, .002)]); lilit("kain_pinggang", fk, .884, .064, lambda t: .0010 + .0022 * sin(3 * t + .5), .0070, "kain_mustar", WP, 72, rapat=1.6); lilit("sabuk", fk, Y1, .024, .0085, .0050, "kulit", WP, 72, rapat=1.4); lilit("sabuk", fk, Y2, .024, .0120, .0050, "kulit", WP, 72, rapat=1.4); FB.append(fk); pm = lambda t, y, g: titik_lilit(fk, t, y, g)
    # simpul dan ekor selempang di kiri depan
    p, o = pm(.42, .896, .0140); jaring("simpul_kain", gabung(elip_jaring(p, (.0190, .0165, .0120), bingkai(o), 9, 14), helai([p + A(-.030, .012, -.006), p + A(-.010, .003, .004), p + A(.012, -.004, .004), p + A(.030, .008, -.006)], [.0100, .0125, .0125, .0100], [.0070] * 4, lambda _: o, 12, 8, .9)), WP, "kain_mustar", garis=.0014)
    strip_kain("ekor_kain", [p + A(.002, -.006, .002), pm(.41, .845, .030)[0], pada(.37, .775, .034)[0], pada(.33, .700, .034)[0], pada(.30, .630, .034)[0], pada(.28, .565, .034)[0]], [.014, .022, .026, .029, .030, .030], .0052, o, "pinggul", "ekor_mustar", ("ekor_kain", (2, 10, 18, 27), (40, 32, 26)), "lurus", 28, 9, .0014, .0045, batas=("pinggul", .0, 1)); TK.LUAR.update({f"ekor_kain_{i}": .022 for i in (1, 2, 3)})
    q, n_ = pm(-1.16, .815, .012); kantong_kulit(q, n_, (.034, .044, .0170), "pinggul", "kulit_kantong", None, "gesper_tua")
    # karung kecil di belakang kiri
    q, n_ = pm(2.55, .812, .030); t = tulang("karung", "pinggul", q + A(0, .030, 0), (0, -.08, 0), 34, 3.4, 1.1, 40, tegak=False); TK.KAKU.add(t); jaring("karung", putar_jaring([(0, -.052), (.0170, -.050), (.0290, -.036), (.0310, -.016), (.0220, .008), (.0090, .020), (.0105, .026), (.0180, .038), (.0150, .040), (0, .030)], q, 22), t, "karung", garis=.0014, rapat=1.3, pusat=q); jaring("tali_karung", gabung(pipa([q + A(sin(b) * .0112, .0215, cos(b) * .0112) for b in np.linspace(0, TAU, 18, endpoint=False)], .0030, m=6, acuan=lambda _: A(0, 1, 0), tutup=True), pipa(kurva([q + n_ * .012 + A(0, .021, 0), q + n_ * .026 + A(.006, .000, 0), q + n_ * .033 + A(.008, -.022, 0)], 9), .0018, 9, 5, halus=False)), t, "kulit", garis=.0008)
FB = []

# ================================================================= celana gembung, balutan betis, sepatu
def bentuk_celana():
    b = kerucut([(.665, .092, .068, -.002), (.70, .121, .102, .000), (.76, .128, .111, .003), (.82, .1205, .1045, .006), (.86, .1155, .1000, .008), (.895, .1135, .0985, .009)])
    for n, sd in SISI: X = titik_kaki(sd); b = b.atau(kapsul(X(.000, .73, 0), X(.012, .56, .003), .0750, .0745).atau(kapsul(X(.012, .56, .003), X(.016, .43, .004), .0745, .0760), .03).atau(kapsul(X(.016, .43, .004), X(.008, .365, -.002), .0760, .0680), .03).atau(kapsul(X(.008, .365, -.002), X(.002, .325, -.006), .0680, .0510), .02), .010)
    kr = lambda P: .0046 * np.exp(-((P[..., 1] - .365) / .032) ** 2) * np.sin(110 * P[..., 1] + 3 * np.sin(6 * P[..., 0] * 9 + P[..., 2] * 30)) + .0040 * np.exp(-((P[..., 1] - .47) / .09) ** 2) * np.sin(34 * np.arctan2(np.abs(P[..., 0]) - LP, P[..., 2]) * .28 + 18 * P[..., 1]); c = b; return Bentuk(lambda P: c(P) - kr(P), c.lo - .006, c.hi + .006)
CL = bentuk_celana()
def celana_():
    b = CL.dan(medan(lambda P: mx(.318 - P[..., 1], P[..., 1] - .872), (-1, .31, -1), (1, .88, 1)))
    for n, sd in SISI: b = b.kurang(kapsul(titik_kaki(sd)(.002, .276, -.006), titik_kaki(sd)(.002, .332, -.006), .048, .042))
    V, T, N = sdf(b, .0048, 6400, .023); W = np.where((V[:, 0] <= 0)[:, None], w_kaki(V, -1), w_kaki(V, 1)); W = campur(satu(len(V), "pinggul"), W, np.where(V[:, 1] > .62, sst(np.abs(V[:, 0]), 0, .03), 1)); W = campur(W, WP(V), sst(V[:, 1], .78, .81)); bagian("celana", V, T, N, rapikan(W, T, 6), "celana", rapat=1.1)
    for n, sd in SISI:
        w = lambda V, sd=sd: w_kaki(V, sd); f = bentuk_kaki(sd).tebal(.0050); padat("balut_betis", f.dan(medan(lambda P: mx(P[..., 1] - .352, .150 - P[..., 1]), (-1, .15, -1), (1, .36, 1))), .0036, 1500, w, "balut_betis", rapat=1.3); c = (sd * LP, -.006)
        q = A(c[0], .318, c[1]) + nrm(A(sd, 0, .25)) * .052; o = nrm(A(sd, 0, .4)); s_ = nrm(np.cross(A(0, 1, 0), o)); J = [elip_jaring(q, (.0070, .0065, .0070), None, 6, 9)] + [helai([q, q + s_ * k * .012 + A(0, .006, 0) + o * .006, q + s_ * k * .026 + A(0, .003, 0) + o * .002], [.0040, .0085, .0075], [.0030, .0036, .0018], lambda _: o, 8, 6, 1.0) for k in (-1, 1)] + [helai([q, q + s_ * k * .008 + A(0, -.028, 0) + o * .008, q + s_ * k * .016 + A(0, -.062, 0) + o * .006], [.0040, .0080, .0095], [.0026, .0026, .0014], lambda _: o, 9, 6, 1.0) for k in (-1, 1)]; jaring("pita_betis", gabung(*J), w, "perban", garis=.0010)
def sepatu_():
    sepatu(.170, "bot", "sol", None, longgar=.005)
    for n, sd in SISI:
        X = titik_kaki(sd); g = .005; y0 = .024; w = lambda V, sd=sd: w_kaki(V, sd); f = kapsul(X(0, .14, -.004), X(0, .080, -.010), .0290 + g, .0300 + g).atau(elips(X(0, y0 + .028, -.030), (.0300 + g, .032, .036)), .02).atau(elips(X(0, y0 + .026, .025), (.0330 + g, .030, .062), (12, 0, 0)), .03).atau(elips(X(.001, y0 + .018, .070), (.0390 + g, .0230, .040)), .025).atau(kapsul(X(0, .12, -.004), X(.002, .200, -.006), .0300 + g, .0390 + g), .025); lilit("lipat_bot", f, .158, .034, .0012, .0050, "bot_lipat", w, 34, c=(sd * LP, -.006), garis=.0012); lilit("tali_bot", f, lambda t: .086 - .014 * cos(t), .018, .0008, .0046, "kulit", w, 34, c=(sd * LP, -.004), garis=.0010); a = sd * .85; d = A(sin(a), 0, cos(a)); yy = .086 - .014 * cos(a); c = A(sd * LP, yy, -.004); p = c + d * (cari_luar(f, c, d) + .0070); jaring("gesper", gesper_(p, ry(math.degrees(a)), .0078, .0105, .0020), w, "gesper_tua", 50, garis=.0007)

# ================================================================= lengan: baju krem kanan, ban lengan kiri, pelindung kulit berbalut
def lengan_():
    lengan_kulit(dari=-.01, sisi=("kiri",))
    for n, sd in SISI:
        b, d, o = SENDI[n][0], ARAH[n], NORM[n]; w = lambda V, sd=sd: w_lengan(V, sd); pr = lambda s: float(np.interp(s, [.20, .24, .30, .34, .375, .39], [.0400, .0385, .0345, .0310, .0285, .0285]))
        if n == "kanan":
            f = lengan_bentuk(-1, .300, .0510, .0480); g = Bentuk(lambda P, f=f, b=b, d=d, o=o: f(P) - .0036 * np.sin(70 * ((P - b) @ d) + 2.5 * np.sin(np.arctan2(P[..., 2], (P - b) @ o))) * np.exp(-(((P - b) @ d - .17) / .07) ** 2), f.lo - .005, f.hi + .005); padat("lengan_krem", g.dan(medan(lambda P, b=b, d=d: (P - b) @ d - .262, g.lo, g.hi)), .0040, 1700, w, "lengan_krem", maks=.022, rapat=1.2)
        else:                                                               # ban lengan berpelat dan dua tali
            for s_ in (.128, .160): jaring("tali_lengan", putar_jaring([(.036, s_ - .008), (.0462, s_ - .008), (.0476, s_ - .006), (.0476, s_ + .006), (.0462, s_ + .008), (.036, s_ + .008)], b, 26, arah(d)), w, "kulit", 60, garis=.0011)
            def pl(u, v, b=b, d=d, o=o): a = u * .62 + .15; q = o * cos(a) + Z_ * sin(a); s_ = .112 + .064 * v; return b + d * s_ + q * (.0500 + .0030 * (1 - u * u)), q
            papan("pelat_ban", pl, 11, 10, .0062, w, "pelat_kulit", 55, uk=(.031, .064), garis=.0014, rapat=1.4)
        jaring("balut_lengan", putar_jaring([(pr(s) + (.0040 if 0 < k < 7 else -.004), s) for k, s in enumerate((.222, .224, .25, .28, .31, .345, .374, .375))], b, 24, arah(d)), w, "balut_lengan", 60, garis=.0012, rapat=1.3)
        def pg(u, v, b=b, d=d, o=o): s = .214 - .014 * (1 - abs(u)) * (1 - v) + .172 * v; a = u * (1.12 - .10 * v); q = o * cos(a) + Z_ * sin(a); return b + d * s + q * (pr(max(.205, s)) + .0085 + .0085 * (1 - v) ** 2.5 + .0040 * v ** 5), q
        papan("pelindung", pg, 15, 13, .0052, w, "pelindung", 55, uk=(.044, .172), garis=.0015, rapat=1.6)
        for s_, w_ in ((.248, "perban"), (.292, "kulit"), (.330, "perban"), (.366, "kulit")): jaring("ikat_lengan", pipa([b + d * (s_ + .004 * sin(2 * t)) + (o * cos(t) + Z_ * sin(t)) * (pr(s_) + .0052 + .0118 * float(sst(cos(t), .22, .50))) for t in np.linspace(0, TAU, 28, endpoint=False)], .0058, m=7, acuan=lambda p, d=d: d, tutup=True, pipih=.42), w, w_, garis=.0010)
        def h(u, v, n=n, d=d, o=o): p = SENDI[n][2] + d * (-.002 + .046 * v); a = u * (.86 - .22 * v); q = o * cos(a) + Z_ * sin(a); return p + o * -.005 + q * (.0290 - .0035 * v) + Z_ * .010 * sin(a), q
        papan("pelat_tangan", h, 11, 7, .0042, f"tangan_{n}", "pelindung", 55, uk=(.024, .046), garis=.0011)

# ================================================================= tudung, jubah hijau di bahu kanan, kain krem di bahu kiri, bros sayap
def tudung():
    """tudung terbuka tergantung di punggung, bibirnya mengelilingi leher sampai kelepak depan"""
    n, m = 15, 49; G = np.zeros((n, m, 3)); a0 = math.pi - .16
    for i in range(m):
        u = 2 * i / (m - 1) - 1; k = abs(u); t = math.pi + u * a0; s, c = sin(t), cos(t); bl_ = (.5 - .5 * c) ** 1.5                 # 1 = belakang, 0 = depan
        sp = sin(t) ** 2 * (1 - bl_) * (c < .55); dp = 1 - bl_                                        # sp = samping (di atas bahu)
        yb_ = float(np.interp(k, [0, .30, .52, .78, 1], [1.040, 1.078, 1.158, 1.132, 1.066])); rb = float(np.interp(k, [0, .30, .52, .78, 1], [.150, .150, .134, .126, .132])); yr = float(np.interp(k, [0, .45, .75, 1], [1.200, 1.198, 1.158, 1.098])); rr = float(np.interp(k, [0, .45, .75, 1], [.114, .102, .100, .112]))
        Pf = [(rr - .022, yr - .062), (rr - .014, yr - .024), (rr, yr), (rr + (rb - rr) * .45, yr - .006), (rb + .012 * (1 - k), yr - (yr - yb_) * .34), (rb + .016 * (1 - k), yr - (yr - yb_) * .70), (rb - .010, yb_)]
        K_ = kurva([(r, y, 0) for r, y in Pf], n)
        for j in range(n): r, y, _ = K_[j]; lp = .0045 * sin(7 * t + 1.2 * j / n) * sst(j / n, .25, .6) * (.3 + .7 * bl_); p = A((r + lp) * s * 1.02, y, -.010 + (r + lp) * c * .98); G[j, i] = keluarkan(p, FT, .0065) if j > 6 else p
    nk = np.cross(G[8, 25] - G[8, 24], G[9, 24] - G[8, 24]); lembar("tudung", G if nk[2] < 0 else G[:, ::-1], .0060, lambda V: campur(BADAN(V), satu(len(V), "kepala"), .10 * sst(V[:, 1], 1.15, 1.20)), "tudung", 80, garis=.0016, rapat=1.4)
def jubah_():
    for n, sd in SISI: t = tulang(f"zirah_bahu_{n}", f"bahu_{n}", SENDI[n][0]); TK.KAKU.add(t)
    wa = lambda V: campur(BADAN(V), satu(len(V), "zirah_bahu_kanan"), sst(-V[:, 0], .060, .130) * .85); P3 = lambda *Q: (lambda u: A(*[np.interp(u, [0, .28, .52, .74, .90, 1], [q[i] for q in Q]) for i in range(3)])); g = np.random.default_rng(4); sb = np.cumsum(g.uniform(-1, 1, 60)); sb -= np.linspace(sb[0], sb[-1], 60); robek = lambda u: .020 * sin(u * 23) + .030 * float(np.interp(u, np.linspace(0, 1, 26), np.random.default_rng(11).uniform(-1, 1, 26)))
    jubah_bahu("jubah", P3((.066, 1.136, -.102), (-.030, 1.158, -.104), (-.092, 1.172, -.030), (-.092, 1.160, .036), (-.056, 1.138, .092), (.022, 1.112, .122)), P3((-.010, .790, -.255), (-.150, .650, -.315), (-.290, .600, -.290), (-.395, .640, -.190), (-.400, .740, -.080), (-.330, .850, .010)), "jubah", nu=45, nv=37, lipat=3.0, dalam=(.0040, .0165), punggung=.012, atas=wa, mulai=((.14, .32), (.42, .60), (.70, .88)), tepi=robek, gantung=True,
        baris=[(.12, P3((.060, 1.084, -.122), (-.050, 1.098, -.132), (-.160, 1.124, -.044), (-.176, 1.106, .038), (-.128, 1.078, .094), (-.030, 1.062, .128))), (.34, P3((.040, .986, -.158), (-.090, .960, -.186), (-.228, .990, -.110), (-.258, .980, -.012), (-.232, .974, .050), (-.150, .976, .098))), (.64, P3((.016, .880, -.206), (-.120, .800, -.256), (-.268, .800, -.208), (-.330, .814, -.106), (-.318, .862, -.014), (-.250, .912, .050)))], rapat=1.4)
    # kain krem menutup bahu kiri
    b, d, o = SENDI["kiri"][0], ARAH["kiri"], NORM["kiri"]; n, m = 13, 33; G = np.zeros((n, m, 3))
    for i in range(m):
        u = 2 * i / (m - 1) - 1; k = abs(u); a = u * 1.62; q = o * cos(a) + Z_ * sin(a); pk = A(.052 + .012 * (1 - k), 1.150 - .034 * k ** 2, .100 * u - .006)
        for j in range(n): v = j / (n - 1); s = .150 - .030 * k + .018 * sin(u * 9); r_ = .066 + .010 * v + .0050 * sin(u * 8 + 2.2 * v) * v; e = b + d * (s * v - .012) + q * r_; h_ = sst(v, 0, .42); p = pk * (1 - h_) + e * h_ + A(0, .006 * sin(math.pi * v), 0); G[j, i] = keluarkan(p, FT.atau(kapsul(b, b + d * .2, .0475, .044), .01), .0065)
    G[1:-1] = (G[:-2] + 2 * G[1:-1] + G[2:]) / 4; nk = np.cross(G[8, 17] - G[8, 16], G[9, 16] - G[8, 16]) @ o; lembar("kain_bahu", G if nk > 0 else G[:, ::-1], .0050, lambda V: campur(BADAN(V), satu(len(V), "zirah_bahu_kiri"), sst(V[:, 0], .062, .125)), "kain_bahu", 80, garis=.0015, rapat=1.3)
def bros():
    c = A(.026, 1.112, permukaan_z(FT, .026, 1.112) + .030); D = lambda x, y, z=0: c + A(x, y, z); J = [helai([D(-.026, -.020, -.002), D(-.014, -.010, .003), D(.000, .000, .005), D(.012, .008, .003)], [.0012, .0058, .0115, .0085], [.0014, .0045, .0060, .0050], lambda _: Z_, 12, 9, .9), cin(D(-.001, .003, .007), .0080, np.eye(3), .0022, 18), helai([D(.004, -.008, .002), D(.010, -.022, .003), D(.013, -.032, .001)], [.0042, .0046, .0010], [.0030, .0030, .0010], lambda _: Z_, 7, 6, .9)]
    for i, a in enumerate((50, 38, 26, 13, 0)): e = A(cos(rad(a)), sin(rad(a)), 0); s = A(-e[1], e[0], 0); L_ = .062 - .009 * i; J.append(helai([D(.004, .004, .003 - .001 * i) + e * .004, D(.004, .004, .005 - .001 * i) + e * L_ * .5 - s * .003, D(.004, .004, .001 - .001 * i) + e * L_ + s * .003], [.0040, .0070, .0008], [.0024, .0030, .0008], lambda _: Z_, 9, 6, .9))
    jaring("emas", gabung(*J), "badan", "emas", 50, garis=.0009, rapat=1.2); jaring("permata", elip_jaring(D(-.001, .003, .008), (.0060, .0060, .0040), None, 7, 12), "badan", "permata", garis=.0006)

# ================================================================= pedang lurus bersarung kulit berbalut
def ramping_(J, tsu, k=.80):                                             # gagang ramping di telapak supaya jari melingkar penuh
    V = np.array(J[0], float); r = np.hypot(V[:, 0], V[:, 2]); q = np.where(V[:, 1] < tsu + .002, k + (1 - k) * sst(r, .0175, .027), 1.0); V[:, 0] *= q; V[:, 2] *= q; return (V, *J[1:])
def rangka_tangan():
    R, c = rangka_genggam("kanan", MIRING, TSU - .042); return R, SENDI["kanan"][2] + c
def bagian_pedang():
    """jaring lokal: titik genggam = 0"""
    k = 20; t = np.linspace(0, 1, k); y = TSU + .010 + BIL * t; L_ = .0215; w = L_ * np.interp(t, [0, .82, .94, 1], [1, .84, .52, .02]); V = []
    for i in range(k): V += [(0, y[i], w[i]), (.0034, y[i], w[i] * .30), (.0022, y[i], 0), (.0034, y[i], -w[i] * .30), (0, y[i], -w[i]), (-.0034, y[i], -w[i] * .30), (-.0022, y[i], 0), (-.0034, y[i], w[i] * .30)]
    V = np.array(V); T = np.concatenate([kisi(k, 8, True), [(0, a, a + 1) for a in range(1, 7)], [((k - 1) * 8, (k - 1) * 8 + a + 1, (k - 1) * 8 + a) for a in range(1, 7)]]); bil = (V, pal(V - V.mean(0), T), np.zeros((len(V), 2)))
    E_ = lambda pr, seg, a=.90, b=1.08: (lambda J: (J[0] * A(a, 1, b), J[1], J[2]))(putar_jaring(pr, (0, 0, 0), seg)); gag = E_([(0, -.124), (.0118, -.123), (.0126, -.08), (.0116, -.02), (.0122, .04), (.0132, .074), (0, .075)], 16)
    em = [E_([(0, -.156), (.0110, -.154), (.0165, -.146), (.0168, -.136), (.0120, -.128), (.0140, -.122), (.0130, -.118), (0, -.117)], 14, .92, 1.05), E_([(.008, .066), (.0160, .067), (.0170, .080), (.008, .081)], 14)]
    for s in (-1, 1): em.append(helai([A(0, TSU - .004, 0), A(0, TSU - .002, s * .022), A(0, TSU + .004, s * .040), A(0, TSU + .012, s * .052)], [.0095, .0085, .0080, .0098], [.0080, .0070, .0062, .0056], lambda p: A(1, 0, 0), 12, 8, .9))
    em.append(helai([A(0, TSU - .016, 0), A(0, TSU + .002, 0), A(0, TSU + .022, 0), A(0, TSU + .034, 0)], [.0080, .0150, .0100, .0006], [.0085, .0092, .0070, .0006], lambda p: A(1, 0, 0), 10, 8, 1.0)); gm = []
    return bil, gag, gabung(*em), None
def pedang_panjang():
    R, o = rangka_pedang(), MULUT; tulang("sarung", "pinggul", o); TK.KAKU.add("sarung"); g0 = o - T_SARUNG * TSU; tulang("pedang_sarung", "sarung", g0); TK.KAKU.add("pedang_sarung"); Rt, ct = rangka_tangan(); tulang("pedang_tangan", "tangan_kanan", ct); TK.KAKU.add("pedang_tangan"); TK.SKALA.update(pedang_sarung=lambda h: h < .5, pedang_tangan=lambda h: h >= .5)
    bil, gag, em, gm = bagian_pedang(); gag, em = ramping_(gag, TSU), ramping_(em, TSU); ps = lambda J, R, c: (J[0] @ R.T + c, J[1], J[2])
    for nm, Rr, c, t in (("sarung", R, g0, "pedang_sarung"), ("tangan", Rt, ct, "pedang_tangan")):
        if nm == "tangan": jaring("bilah", ps(bil, Rr, c), t, "bilah", 25, garis=.0011, lokal=(Rr, c))
        jaring("gagang", ps(gag, Rr, c), t, "gagang", garis=.0011, lokal=(Rr, c)); jaring("emas_pedang", ps(em, Rr, c), t, "emas", 45, garis=.0010)
    ya, yb_ = TSU + .012, TSU + .012 + BIL + .034; n_ = 22
    def sr(a, b, w0, d0, n=10, k=1.0): q = np.linspace(a, b, n); wd = np.interp(q, [ya, yb_ - .075, yb_ - .035, yb_], [w0, w0 * .84, w0 * .66, .002]) * k; return helai([(0, y, 0) for y in q], list(wd), list(np.interp(q, [ya, yb_ - .035, yb_], [d0, d0 * .85, .002]) * k), lambda p: A(1, 0, 0), n, 10, 1.0)
    jaring("sarung_pedang", ps(sr(ya, yb_ - .040, .0260, .0125, 18), R, g0), "sarung", "sarung_kayu", 60, garis=.0013, rapat=1.7); jaring("sarung_emas", ps(sr(yb_ - .066, yb_ + .002, .0260, .0125, 9, 1.16), R, g0), "sarung", "emas", 50, garis=.0010)
    for a, b, k_, w_ in ((ya - .002, ya + .070, 1.17, "sarung_kulit"), (ya + .205, ya + .345, 1.12, "sarung_perban"), (yb_ - .085, yb_ - .062, 1.20, "tali_kulit_tua")): jaring("sarung_lilit", ps(sr(a, b, .0260, .0125, 9, k_), R, g0), "sarung", w_, 60, garis=.0011, rapat=1.6)
    p = g0 + R @ A(-.012, yb_ - .072, -.012); u = tulang("bulu_sarung", "sarung", p, (0, -.13, 0), 16, 2.6, .9, 100, tegak=False); TK.KAKU.add(u); q = p + A(0, -.050, 0); jaring("tali_bulu", pipa(kurva([p, p + A(.003, -.024, .002), q], 8), .0022, 8, 6, halus=False), u, "tali_kulit_tua", garis=.0008); jaring("manik", elip_jaring(q + A(0, -.006, 0), (.0088, .0092, .0088), None, 9, 13), u, "manik", garis=.0009)
    for a_, pj, w_ in ((-.25, .078, .0095), (.20, .086, .0110), (.0, .066, .0090)): e = q + A(0, -.014, 0); s_ = A(sin(a_), 0, .3 * cos(a_ * 4)); jaring("bulu", helai([e, e + A(0, -pj * .30, 0) + s_ * .012, e + A(0, -pj * .68, 0) + s_ * .030, e + A(0, -pj, 0) + s_ * .034], [.0022, w_, w_ * .85, .0005], [.0016, .0024, .0020, .0005], lambda _: nrm(A(.3, 0, 1)), 11, 7, 1.0), u, "bulu", garis=.0009)

# ================================================================= warna
def warna():
    def luka(K): K.garis([(.0520, 1.2860), (.0600, 1.2740), (.0640, 1.2620), (.0615, 1.2500)], [.0003, .0015, .0014, .0003], "#96503f", .9); K.garis([(.0555, 1.2640), (.0665, 1.2590)], [.0004, .0011, .0004], "#96503f", .85, False)
    lukis.acak(71); wajah(kulit=KULIT, iris="#9a6c3a", iris_bawah="#e6c487", mata="tajam", bentuk="lancip", pola=None, sorot="jendela", alis="#352d2c", alis_gaya="tegas", alis_tebal=1.10, alis_miring=.22, hidung="tegas", mulut="datar", rona_pipi=0, garis_mata="#241c1c", tinggi_mata=.94, tanda=luka)
    warna_rambut("#3b3535", ujung="#c3c2c8", y_ujung=1.268, lembut=.055, kilau="#6e6664", sorot="#4c4545", y_bawah=1.10)
    cat_polos(emas="#a58a4c", gesper_tua="#8a7a5e", manik="#2f8a78", permata="#4a3a22", tali_hijau="#24513f", tali_kulit_tua="#4a362a", perban="#b9ab95", sol="#2c2723", gagang="#4a342a")
    bahan("kilap", "emas", "bilah", "manik", "permata"); bahan("licin", "gesper_tua"); g = garis_tipis; TU = rgb("#16160f"); KL, KL2 = rgb("#4c382d"), rgb("#2a1d17"); HJ, HJ2 = rgb("#525f47"), rgb("#36402f"); TN, TN2 = rgb("#4c4d3a"), rgb("#303125"); KR = rgb("#a3987c"); KE, KE2 = rgb("#66583b"), rgb("#b3a06e"); TP = rgb("#9a8d70")
    def usang(P, k=1.0): q = np.sin(P @ A(38, 21, 27) + 1.7 * np.sin(P @ A(23, -31, 19))) + .6 * np.sin(P @ A(-61, 47, 52) + 1.9 * np.sin(P @ A(41, 29, -33))) + .3 * np.sin(P @ A(131, -97, 88)); return np.clip((q - .55) * .9, 0, 1) * k
    def kulit_(P, N, b):
        c = np.tile(KL, (len(P), 1)) * (1 + .11 * np.sin(P[:, 0] * 160 + P[:, 1] * 90) * np.sin(P[:, 1] * 210 + P[:, 2] * 130))[:, None]
        if b.get("uvp") is None: return c
        t, v = b["uvp"].T; return lerp(c, KL2, .75 * g(np.abs(v) - .66, .07))
    def kantong_(P, N, b): return np.tile(rgb("#523a2e"), (len(P), 1)) * ((1 + .09 * np.sin(P[:, 0] * 150) * np.sin(P[:, 1] * 170)) * (1 + .12 * N[:, 1]))[:, None]
    def tunik_(P, N, b):
        x, y, z = P.T; c = np.tile(TN, (len(P), 1)) * (1 + .16 * sst(y, 1.00, 1.08) * sst(z, .0, .06))[:, None]; dp = z > 0; c = lerp(c, TN2, .55 * np.exp(-((y - 1.004 - .010 * np.cos(x * 40)) / .012) ** 2) * dp * (np.abs(x) < .1)); c = lerp(c, TN2, .85 * g(x - .010, .0011) * dp * (y < 1.12)); c = lerp(c, TN2, .75 * (g(np.abs(x) - .070 - .10 * (y - .95) ** 2 * 10, .0010)) * dp); c = lerp(c, TN2, .75 * g(np.abs(x) - .066, .0010) * ~dp); c = lerp(c, TN2, .7 * g(x, .0009) * ~dp)
        for n in ("kanan", "kiri"): q = P - SENDI[n][0]; s = q @ ARAH[n]; c = np.where(((np.abs(s - .012 + .010 * np.cos(np.arctan2(q[:, 2], q @ NORM[n]))) < .0045) & (np.abs(x) > .085) & (y > 1.03))[:, None], KR * .92, c)
        k = np.zeros(len(P))
        for i in range(4): yy = .935 + i * .017; k = np.maximum(k, np.clip(1.4 - np.abs((y - yy) - (z - .022) * .55 * (1 if i % 2 else -1)) / .0015, 0, 1) * (np.abs(z - .022) < .012) * (x > .08))
        return lerp(c, KL2 * 1.3, .95 * k)
    def kerah_(P, N, b): u, v = b["uvp"].T; v = v % 2; hw, hh = b["uk"]; dd = (1 + u * -b["sisi"]) * hw if 0 else np.where(np.abs(P[:, 0]) < 9, np.minimum((1 + u) * hw * (b["sisi"] > 0) + (1 - u) * hw * (b["sisi"] < 0) + 0, 9), 9); d0 = np.minimum((1 + u) * hw, (1 - u) * hw); fr = P[:, 2] > .02; d = np.minimum(np.where(fr, d0, 9), v * hh); c = np.tile(TN * 1.02, (len(P), 1)) * (1.06 - .14 * v)[:, None]; c = np.where((d < .0050)[:, None], KR, c); return lerp(c, TN2, .8 * g(d - .0054, .0009))
    def bawahan_(P, N, b):
        u, v = b["uvp"].T; bl_ = v > 1.5; v = v % 2; u = 1 - u if b["balik"] else u; H = .37; X_, X2 = u * .42, (1 - u) * .42; Y_ = (1 - v) * H; d = np.minimum(np.minimum(X_, X2), Y_); c = np.tile(TN * 1.05, (len(P), 1)) * (1 + .12 * np.sin(u * 15 + (1 if P[:, 0].mean() > 0 else -1)) * sst(v, .1, .8))[:, None]; us = usang(P) * sst(v, .55, .95); c = lerp(c, rgb("#7d7350"), .55 * us); c = np.where((d < .0135)[:, None], KR * .88, c); c = lerp(c, TN2, .85 * g(d - .0140, .0011)); c = lerp(c, TN2, .5 * us * (d < .0135)); return np.where(bl_[:, None], TN2 * 1.1, c)
    def panel_(P, N, b): u, v = b["uvp"].T; v = v % 2; hw, hh = b["uk"]; d = np.minimum((1 - np.abs(u)) * hw * .95, (1 - v) * hh * .92); c = np.tile(TN * 1.08, (len(P), 1)) * (1.05 - .12 * np.abs(np.sin(u * 4 + 1)))[:, None]; c = np.where((d < .0070)[:, None], KR * .9, c); return lerp(c, TN2, .85 * g(d - .0074, .0010))
    def mustar(P, N, b):
        c = np.tile(rgb("#836b3c"), (len(P), 1))
        if b.get("uvp") is None: return c * (1 + .14 * N[:, 1])[:, None]
        t, v = b["uvp"].T; f = v * 5 + 7 * np.sin(t * TAU * 2 + 1); c = lerp(c, rgb("#5f4822"), .7 * sst(np.sin(f), .3, .9)); a, e = (t * 26 + v * 1.1) % 1, (t * 26 - v * 1.1) % 1; return lerp(c, rgb("#c0a058"), .55 * np.clip(g(np.minimum(a, 1 - a), .07) + g(np.minimum(e, 1 - e), .07), 0, 1) * (np.abs(v) < .8))
    def ekor(P, N, b): u, v = b["uvp"].T; c = np.tile(rgb("#886f3e"), (len(P), 1)); w_ = np.abs(((v * 9 + np.abs(u) * .9) % 1) - .5); c = lerp(c, rgb("#c9aa63"), .8 * sst(-w_, -.13, -.06) * (np.abs(u) < .80) * (v > .12) * (v < .90)); c = lerp(c, rgb("#66501f"), .7 * g(np.abs(u) - .85, .04)); rb = v > .925; c = np.where(rb[:, None], rgb("#a88746") * (1 + .30 * np.sin(u * 34))[:, None], c); return lerp(c, rgb("#5a441a"), .8 * g(v - .922, .010))
    def karung_(P, N, b): a = np.arctan2(P[:, 0] - b["pusat"][0], P[:, 2] - b["pusat"][2]); y = P[:, 1] - b["pusat"][1]; return np.tile(rgb("#7d7050"), (len(P), 1)) * (1 + .16 * np.sin(a * 9) * sst(y, -.02, .02) + .05 * np.sin(P[:, 0] * 900) * np.sin(P[:, 1] * 900))[:, None]
    def celana_(P, N, b): x, y, z = P.T; a = np.arctan2((np.abs(x) - LP), z); c = ramp(np.clip((y - .32) / .55, 0, 1), [(0, "#2b302b"), (.4, "#333933"), (1, "#2d332d")]); f = np.sin(34 * a * .28 + 18 * y) * np.exp(-((y - .47) / .10) ** 2) + np.sin(110 * y + 3 * np.sin(a * 3)) * np.exp(-((y - .362) / .032) ** 2); c = c * (1 + .20 * f)[:, None]; c = lerp(c, rgb("#181c18"), .6 * np.clip(f - .4, 0, 1) * 1.4); c = lerp(c, rgb("#5d5c43"), .35 * usang(P) * (y < .55)); return lerp(c, rgb("#181c18"), .7 * g(a - 1.45, .02) * (y > .36))
    def betis_(P, N, b): sd = np.sign(P[:, 0].mean()); return balutan(P, (sd * LP, -.006), P[:, 1], .0235, .62 * sd, ("#a5977f", "#5d5141"))
    def balut_l(P, N, b): n = "kanan" if P[:, 0].mean() < 0 else "kiri"; q = P - SENDI[n][0]; s = q @ ARAH[n]; a = np.arctan2(q[:, 2], q @ NORM[n]); f = ((s + .012 * a / math.pi) / .017) % 1; c = np.tile(rgb("#a3967f"), (len(P), 1)) * (1.08 - .22 * f)[:, None]; return lerp(c, rgb("#5a4d3d"), .85 * g(np.minimum(f, 1 - f) * .017, .0011))
    def lengan_k(P, N, b): q = P - SENDI["kanan"][0]; s = q @ ARAH["kanan"]; a = np.arctan2(q[:, 2], q @ NORM["kanan"]); f = np.sin(70 * s + 2.5 * np.sin(a)) * np.exp(-((s - .17) / .07) ** 2); c = np.tile(rgb("#b5a990"), (len(P), 1)) * (1 + .10 * f)[:, None]; return lerp(c, rgb("#7d705a"), .5 * np.clip(-f - .3, 0, 1) + .25 * usang(P))
    def pelindung_(P, N, b): u, v = b["uvp"].T; v = v % 2; hw, hh = b["uk"]; X_, Y_ = u * hw, v * hh; d = np.minimum((1 - np.abs(u)) * hw, np.minimum(v, 1 - v) * hh); c = np.tile(rgb("#4f392e"), (len(P), 1)) * (1.06 + .16 * np.cos(u * 1.8) - .10 * v)[:, None]; c = lerp(c, KL2, .8 * g(d - .0050, .0010)); c = lerp(c, rgb("#7c5a43"), .55 * g(d - .0030, .0010)); pk = np.min([np.hypot(X_ - sx * (hw - .0095), Y_ - y_) for sx in (-1, 1) for y_ in ((.018, hh * .5, hh - .014) if hh > .1 else (.012,))], 0); c = np.where((pk < .0034)[:, None], rgb("#8f8069"), c); return lerp(c, KL2, .8 * g(pk - .0040, .0008))
    def pelat_k(P, N, b): u, v = b["uvp"].T; v = v % 2; hw, hh = b["uk"]; X_, Y_ = u * hw, v * hh; d = np.minimum((1 - np.abs(u)) * hw, np.minimum(v, 1 - v) * hh); c = np.tile(rgb("#50362a"), (len(P), 1)) * (1.10 - .14 * v)[:, None]; k = np.sin(X_ * 330 + 2 * np.sin(Y_ * 190)) * np.sin(Y_ * 260 + 2 * np.sin(X_ * 210)); c = lerp(c, KL2, .7 * sst(np.abs(k), .45, .7) * (d > .008)); return lerp(c, rgb("#84604a"), .8 * g(d - .0055, .0011))
    def tangan_(P, N, b): n = "kanan" if P[:, 0].mean() < 0 else "kiri"; b3 = SENDI[n][2]; d, pn = ARAH[n], JARI[n]["pn"]; q = (P - b3) / TG; s = q @ d; zz = q[:, 2]; ds, pj = kulit_rata(KULIT); ib = sst(zz, .19, .23) * (s < .62); bt = np.where(ib > .5, .40, .600 + .02 * np.cos(zz * 18)); sr = s < bt; hit = np.tile(rgb("#3f2c23"), (len(P), 1)) * (1 + .10 * np.sin(zz * 30) * np.sin(s * 26))[:, None]; hit = lerp(hit, KL2 * .7, .8 * g(s - bt + .030, .010)); return np.where(sr[:, None], hit, ds), np.where(sr[:, None], 0, pj)
    def bot_(P, N, b):
        x, y, z = P.T; sd = np.sign(x.mean()); u = (x - sd * LP) * sd; c = ramp(np.clip(y / .17, 0, 1), [(0, "#35322b"), (1, "#454135")]); tm = z - .062 - .10 * np.clip(.060 - y, 0, 1) + 2.0 * u * u * 6; c = np.where((tm > 0)[:, None], ramp(np.clip((y - .024) / .036, 0, 1), [(0, "#4a4843"), (.6, "#6e6b64"), (1, "#87847c")]), c); c = lerp(c, TU, .85 * g(tm, .0014)); hl = -z - .040 - .06 * np.clip(y - .06, 0, 1); c = np.where(((hl > 0) & (y < .082))[:, None], rgb("#65625b"), c); return lerp(c, TU, .8 * g(hl, .0012) * (y < .085) + .8 * g(y - .082, .0012) * (hl > 0))
    def lipat_b(P, N, b): t, v = b["uvp"].T; return np.tile(rgb("#46423a"), (len(P), 1)) * (1 + .12 * v + .06 * np.sin(t * TAU * 5))[:, None]
    def tudung_(P, N, b): u, v = b["uvp"].T; bl_ = v > 1.5; v = v % 2; t = (u * 2 - 1); c = ramp(np.clip(v, 0, 1), [(0, HJ * 1.04), (.45, HJ * 1.08), (1, HJ * .82)]) if 0 else np.tile(HJ, (len(P), 1)) * (1.10 - .28 * np.clip(v, 0, 1))[:, None]; c = np.where((v < .27)[:, None], KR * (.80 + .5 * v)[:, None], c); c = lerp(c, KE2, .95 * np.clip(1.5 - np.abs(v - .315) / .016, 0, 1)); c = lerp(c, HJ2, .8 * g(v - .27, .010)); f = np.sin(t * 17 + 3 * v); c = c * (1 + .15 * f * sst(v, .35, .7))[:, None]; c = lerp(c, KE, .30 * usang(P) * (v > .35)); return np.where(bl_[:, None], KR * .8, c)
    def jubah_c(P, N, b):
        u, v = b["uvp"].T; bl_ = v < 1.5; v = v % 2; lp = np.sin(u * TAU * 3.0 + .6 + .7 * v); c = np.tile(HJ, (len(P), 1)) * (1.06 - .10 * v)[:, None]; c = lerp(c, HJ2, .72 * sst(lp, .05, 1.0) * sst(v, .02, .25)); c = lerp(c, HJ * 1.32, .35 * sst(-lp, .5, 1.0) * sst(v, .1, .4)); w_ = .30 + .35 * v; X_, Y_ = np.minimum(u, 1 - u) * w_, (1 - v) * .46; d = np.minimum(X_, Y_); us = usang(P); c = lerp(c, KE, (.75 * sst(v, .74, 1.0) * (.35 + .65 * us)) + .25 * us * sst(v, .3, .6)); c = lerp(c, KE2, .9 * np.clip(1.5 - np.abs(X_ - .0070) / .0020, 0, 1)); c = lerp(c, KE2, .75 * np.clip(1.4 - np.abs(X_ - .0180) / .0013, 0, 1) * (np.sin(v * 60) > -.55))
        k = np.zeros(len(P)); Xa, Ya = X_ - .040, (1 - v) * .46
        for y0, s_ in ((.075, 1), (.175, -1), (.285, 1)): r_ = np.hypot(Xa, (Ya - y0) * .8); k = np.maximum(k, np.clip(1.5 - np.abs(r_ - .020 + .004 * s_ * np.arctan2(Ya - y0, Xa)) / .0015, 0, 1)); k = np.maximum(k, np.clip(1.4 - np.abs(Xa - .018 * np.sin((Ya - y0) * 60)) / .0014, 0, 1) * (np.abs(Ya - y0) < .050) * (np.abs(Ya - y0) > .020))
        c = lerp(c, KE2, .75 * k * (1 - .6 * us)); return np.where(bl_[:, None], rgb("#4b5a50") * (1 + .16 * lp)[:, None], c)
    def krem(P, N, b): u, v = b["uvp"].T; v = v % 2; f = np.sin(u * 27 + 4.5 * v); c = np.tile(rgb("#b3a88f"), (len(P), 1)) * (1 + .11 * f * sst(v, .1, .5))[:, None]; c = lerp(c, rgb("#7f745c"), .55 * np.clip(f - .4, 0, 1) * sst(v, .1, .5) + .22 * usang(P)); return lerp(c, rgb("#7f745c"), .6 * g((1 - v) * .15 - .010, .0011))
    def bilah_(P, N, b): R, c0 = b["lokal"]; q = (P - c0) @ R; y, zz = q[:, 1], q[:, 2]; c = np.where((q[:, 0] * zz > 0)[:, None], rgb("#b9bdc4"), rgb("#8d929c")); c = lerp(c, rgb("#6c717c"), .8 * g(zz, .0028) * (y < TSU + .40)); return lerp(c, rgb("#e3e6ea"), .7 * np.clip((np.abs(zz) - .0150) / .003, 0, 1))
    def gagang_(P, N, b): R, c0 = b["lokal"]; q = (P - c0) @ R; f = ((q[:, 1] + .12) / .0115 + np.arctan2(q[:, 0], q[:, 2]) / TAU) % 1; c = np.tile(rgb("#4e372b"), (len(P), 1)) * (1.10 - .25 * f)[:, None]; return lerp(c, rgb("#21150f"), .85 * g(np.minimum(f, 1 - f) * .0115, .0009))
    def sar(P): R = rangka_pedang(); q = (P - (MULUT - T_SARUNG * TSU)) @ R; return q[:, 1], np.arctan2(q[:, 0], q[:, 2])
    def sarung_(P, N, b): y, a = sar(P); return np.tile(rgb("#4c342a"), (len(P), 1)) * (1 + .10 * np.sin(a * 6 + 3 * np.sin(y * 22)))[:, None]
    def lil(w, wg, j):
        def f(P, N, b): y, a = sar(P); q = (y / j + a / TAU * 1.0) % 1; c = np.tile(rgb(w), (len(P), 1)) * (1.08 - .22 * q)[:, None]; return lerp(c, rgb(wg), .85 * g(np.minimum(q, 1 - q) * j, .0010))
        return f
    def bulu_(P, N, b): t = np.clip((P[:, 1].max() - P[:, 1]) / .08, 0, 1); c = ramp(t, [(0, "#d8d0c0"), (.55, "#b9b0a0"), (1, "#5d5248")]); return c * (1 + .08 * np.sin(P[:, 1] * 900 + P[:, 0] * 700))[:, None]
    for n in ("gagang",): TK.POLOS.pop(n)
    for n, f in dict(kulit=kulit_, kulit_kantong=kantong_, tunik=tunik_, kerah=kerah_, bawahan=bawahan_, panel_depan=panel_, kain_mustar=mustar, ekor_mustar=ekor, karung=karung_, celana=celana_, balut_betis=betis_, balut_lengan=balut_l, lengan_krem=lengan_k, pelindung=pelindung_, pelat_kulit=pelat_k, tangan=tangan_, bot=bot_, bot_lipat=lipat_b, tudung=tudung_, jubah=jubah_c, kain_bahu=krem, bilah=bilah_, gagang=gagang_, sarung_kayu=sarung_, sarung_kulit=lil("#5a4030", "#2a1c14", .0115), sarung_perban=lil("#a5987f", "#5d5141", .017), bulu=bulu_).items(): cat_fungsi(n, f)

def bentuk():
    warna(); kulit(); rambut_rakael(); tunik(); celana_(); sabuk_(); bawahan(); sepatu_(); lengan_(); jubah_(); tudung(); bros(); tangan(warna="tangan"); pedang_panjang()

from jurus import gerak, EFEK_SENDIRI
