# Sumire - pahlawan tumbuhan: baju tempur hijau dan lavender bermotif daun, jubah pendek hijau muda, pelindung lengan dari sulur, sabuk berkantong, rambut hijau berujung ungu. Dibuat dari gambar turnaround (depan, samping, belakang).
from baju_tempur import *; import lukisan as LK
NAMA = "Sumire"; VERSI = "1.0"
UKURAN = dict(tinggi=1.68, kepala=.870, kaki=1.15, badan=1.04, lengan=1.09, bahu=1.03, pinggul=1.06)
EFEK = dict(utama="#7fd05a", terang="#f0ffd8", kedua="#a56fd0", percik="#d8f58a", inti="#ffffff")
KULIT = "#fbdcc6"

# ================================================================= rambut hijau tua berujung ungu, poni menyamping, dua kepang depan, bunga ungu
def rambut_sumire():
    rambut_dasar((26, 20, -6, -28, -44, -50)); lukis.acak(91); rambut_ombak(.925, 1.15, 1.35, w=.0310, benih=27)
    poni_runcing([(-62, -75, -.1060, 1.232, .0145, -.004, .001), (-49, -62, -.0970, 1.268, .0160, -.010, .005), (-36, -48, -.0800, 1.300, .0170, -.016, .002), (-23, -35, -.0570, 1.322, .0175, -.018, .006), (-9, -20, -.0320, 1.318, .0175, -.020, .001), (4, -6, -.0080, 1.312, .0170, -.018, .005), (31, 42, .0700, 1.330, .0160, .014, .002), (43, 56, .0890, 1.290, .0165, .012, .006), (56, 69, .1010, 1.248, .0155, .006, .001), (66, 78, .1075, 1.226, .0135, .004, .005)], pusat=19, pilin=.42, tipis=.85)
    for sd in (-1, 1):
        for x, z, yb, ph in ((.120, .010, 1.090, .3), (.130, -.022, 1.030, 1.8)): rambut("rambut_smp", [bl(sd * 76, 46, .012), bl(sd * 83, 22, .014), bl(sd * 88, 0, .012), (sd * x, 1.235, z), (sd * (x + .016), 1.180, z - .012), (sd * (x + .040), 1.130, z - .030), (sd * (x + .054 + .012 * cos(ph)), yb + .035, z - .044), (sd * (x + .094), yb + .004, z - .046), (sd * (x + .106), yb + .022, z - .044)], [.010, .0150, .0145, .0130, .0115, .0100, .0080, .0052, .0005], [.006, .009, .009, .008, .007, .006, .005, .004, .0005], 30, bobot_=w_rambut_panjang)
        n = "kanan" if sd < 0 else "kiri"; zf = lambda x, y: permukaan_z(FB, x, y); P_ = kurva([(sd * .098, 1.250, .036), (sd * .096, 1.205, .062), (sd * .086, 1.160, .088), (sd * .078, 1.110, zf(.078, 1.110) + .026), (sd * .074, 1.066, zf(.074, 1.066) + .022)], 52); w = tulang_rantai(f"kepang_{n}", P_, [0, 17, 34, 51], "kepala", kaku=(48, 40, 34), batas=("badan", .0, 1)); p, tg, sm, o = kepang("kepang_depan", P_, 16, .275, .215, w, lambda p, sd=sd: nrm(A(sd * .35, .1, .95)), inti=(.0078, .0056)); R = np.stack([sm, -tg, np.cross(sm, -tg)], 1)
        jaring("ikat_ungu", putar_jaring([(.003, .0064), (.0080, .0058), (.0086, 0), (.0080, -.0058), (.003, -.0064)], p, 14, R), w, "ungu_ikat", 60, garis=.0009); ujung_rambut(p, tg, sm, o, .066, w, 8, .56, 5 + sd)
        P2 = np.array([bl(sd * az, el, .0215) for az, el in zip(np.linspace(88, 150, 26), np.interp(np.linspace(0, 1, 26), [0, .5, 1], [22, 17, 7]))]); [kepang("kepang_sisi", P2 + luar(P2[13]) * .002 * q + A(0, -.017 * q, 0), 10, .290, .250, kep, lambda p: luar(p), inti=(.0080, .0076)) for q in (0, 1)]
        c = bl(sd * 78, 25, .0270); K, U = bunga_kelopak(c, luar(c), .0350, 6, 2, putar=.4 + sd); jaring("bunga", K, "kepala", "bunga", garis=.0010, uv2=K[2]); jaring("putik", U, "kepala", "putik", garis=.0007)

# ================================================================= baju tempur
FB = dada_(True, .0022); OB = [(1.00, .118, .106, .012), (.955, .1185, .1070, .011), (.905, .1165, .1050, .009), (.862, .1215, .1080, .007), (.82, .1290, .1140, .006), (.76, .1320, .1150, .004)]; FO = kerucut(OB)
def baju():
    atasan("baju", perempuan=True, longgar=.0022, lengan=.375, r0=.0455, r1=.0345, leher="bulat", y_bawah=.838, y_leher=1.158); TK.B[-1]["nama"] = "baju"; TK.B[-1]["rapat"] = 1.9; celana_ketat("celana", .296, .0016, pinggul_=(.123, .134, .128), paha=.0675)
    def kr(u, v): bk = .20 + .10 * (1 - v); t2 = np.sign(u) * (bk + (math.pi - bk) * abs(u)); y = 1.198 - .058 * v - .014 * cos(t2) * (1 - v); a = .0500 + .0050 * v + .0050 * v ** 2 + .006 * (1 - v) * max(0, cos(t2)); return A(a * sin(t2), y, -.008 + a * 1.05 * cos(t2) + .006 * v * max(0, cos(t2))), nrm(A(sin(t2), .1, cos(t2)))
    for sd in (-1, 1): papan("kerah", lambda u, v, sd=sd: kr(sd * max(1e-6, .5 + .5 * u), v), 23, 8, .0040, lambda V: campur(BADAN(V), satu(len(V), "kepala"), .14 * sst(V[:, 1], 1.14, 1.19)), "kerah", 50, garis=.0011, uk=(.070, .058), sisi=sd, rapat=1.4)
    zf = lambda x, y, g=0: A(x, y, permukaan_z(FB, x, y) + g); jaring("ritsleting", pipa([zf(0, y, .0008) for y in np.linspace(1.140, 1.046, 9)], .0021, 9, 6, halus=False, pipih=.6), BADAN, "logam", garis=.0007)
def tali_dada():
    yd = .966; lilit("tali_dada", FB, lambda t: yd + .004 * cos(t), .0270, .0012, .0052, "kulit", WP, 76, rapat=1.4); p, o = titik_lilit(FB, 0, yd + .004, .0085); klip_plastik(p, o, (.0190, .0150, .0050), WP)
    for t in (-.62, -.40, .40, .62): p, o = titik_lilit(FB, t, yd + .004 * cos(t), .0070); balok(p, tegak_(o), (.0052, .0165, .0026), WP, "tali_hijau" if t > .5 else "kulit_tua", .002, "simpai", 220)
    F1 = lambda x, y: (x, y, permukaan_z(FB, x, y) + .003); bk = lambda x, y: (x, y, -.13); Q = [bk(-.060, 1.060), bk(-.086, 1.110), (-.098, 1.150, -.046), (-.097, 1.150, .014), (-.090, 1.124, .056), F1(-.080, 1.098)]; tali_jalur("tali_dada", FB, Q, .0250, .0046, "kulit", BADAN, g=.0012, n=34, rapat=1.4, tempel=True)
    tali_jalur("tali_dada", FB, [F1(-.092, 1.096), F1(-.060, 1.098), F1(-.014, 1.106), F1(.030, 1.118), F1(.066, 1.130), (.090, 1.148, .040), (.094, 1.156, -.010)], .0230, .0048, "kulit", BADAN, g=.0024, n=40, rapat=1.4, tempel=True); p = A(.016, 1.114, permukaan_z(FB, .016, 1.114) + .0110); jaring("gesper", gesper_(p, tegak_(A(.05, 0, 1)) @ rz(16), .0130, .0150, .0026), BADAN, "logam", 50, garis=.0009)
    for s in (-1, 1): tali_jalur("tali_dada", FB, [bk(s * .112, yd + .004), bk(s * .078, 1.000), bk(s * .040, 1.034), bk(s * .010, 1.062)], .0220, .0044, "kulit", WP, g=.0050 + .0014 * (s > 0), n=22, rapat=1.4, tempel=True)
def sabuk_():
    Y1 = lambda t: .856 - .008 * sin(t); Y2 = lambda t: float(np.interp(t, [-1.9, -1.1, .2], [.812, .806, .846])); lilit("sabuk", FO, Y1, .0400, .0030, .0060, "kulit", WP, 80, rapat=1.5); lilit("sabuk", FO, Y2, .0230, .0090, .0046, "kulit_tua", WP, 60, dari=(-1.9, .2), rapat=1.4); p, o = titik_lilit(FO, .06, Y1(.06), .0130); klip_plastik(p, o, (.0235, .0195, .0056), WP)
    for t in (-.42, .38, 1.9, 2.6, -2.5): p, o = titik_lilit(FO, t, Y1(t), .0100); balok(p, tegak_(o), (.0060, .0230, .0028), WP, "kulit_tua", .002, "simpai", 240)
    sabuk_kantong(FO, Y1, [(.72, -.014, (.0230, .0300, .0135)), (1.24, -.012, (.0210, .0285, .0140)), (-1.24, -.012, (.0225, .0310, .0140))], WP)

# ================================================================= jubah pendek daun di bahu kiri
FJ = dada_(True, .0050).atau(kapsul((-.105, 1.108, -.004), (.105, 1.108, -.004), .054), .02).atau(kapsul(SENDI["kiri"][0], SENDI["kiri"][0] + ARAH["kiri"] * .24, .0480, .0450), .045)
def w_jubah_(V): W = campur(BADAN(V), satu(len(V), "bahu_kiri"), .7 * sst(V[:, 0], .070, .125) * sst(V[:, 1], 1.02, 1.10)); return campur(W, satu(len(V), "lengan_atas_kiri"), .85 * sst(V[:, 0], .125, .205))
def jubah_():
    from scipy.interpolate import PchipInterpolator as Pc
    T_ = [(.034, 1.122, .092), (.062, 1.140, .072), (.080, 1.164, .036), (.088, 1.172, -.010), (.072, 1.164, -.070), (.030, 1.150, -.092), (-.010, 1.140, -.098)]; B_ = [(.040, 1.098, .102), (.100, 1.050, .096), (.186, 1.010, .056), (.244, 1.000, -.004), (.190, 1.004, -.076), (.090, 1.036, -.112), (.000, 1.066, -.120)]
    K_ = np.linspace(0, 1, len(T_)); ft, fb = Pc(K_, np.array(T_)), Pc(K_, np.array(B_)); n, m = 13, 50; G = np.zeros((n, m, 3))
    for i in range(m):
        u = i / (m - 1); a, b = ft(u), fb(u)
        for j in range(n): v = j / (n - 1); lp = .0036 * sin(v * 9 + 11 * u) + .0024 * sin(u * 30 + v * 5); G[j, i] = tempelkan(a * (1 - v) + b * v, FJ, .0095 + lp * min(1, u / .06) + .004 * sin(math.pi * v))
    for _ in range(2): G[:, 1:-1] = (G[:, :-2] + 2 * G[:, 1:-1] + G[:, 2:]) / 4
    nk = np.cross(G[6, 8] - G[6, 7], G[7, 7] - G[6, 7]); lembar("jubah", G if nk[2] > 0 else G[:, ::-1], .0052, w_jubah_, "jubah_bahu", 80, garis=.0016, rapat=1.6)
    L_ = lambda *Q: (lambda u: A(*[np.interp(u, np.linspace(0, 1, len(Q)), [q[i] for q in Q]) for i in range(3)])); jubah_bahu("jubah_daun", L_((.014, 1.122, -.104), (.085, 1.130, -.098), (.160, 1.098, -.074), (.214, 1.040, -.042)), L_((.050, .690, -.246), (.170, .640, -.280), (.300, .650, -.236), (.440, .560, -.150)), "jubah", nu=27, nv=27, tebal=.0046, lipat=2.4, dalam=(.004, .022), punggung=.004, kaku=(26, 22, 20), garis=.0016, baris=[(.28, L_((.018, .975, -.112), (.100, .975, -.112), (.190, .962, -.096), (.246, .930, -.070)))], rapat=1.7)

# ================================================================= lengan: pelindung kulit kayu dan sulur, pelindung siku
def lengan_():
    pr = lambda s: float(np.interp(s, [.20, .24, .30, .34, .375, .39], [.0370, .0365, .0330, .0302, .0290, .0288]))
    for n, sd in SISI:
        d = ARAH[n]; pelat_lengan("pelindung", n, .222, .386, lambda s: pr(max(.21, s)) + .0085, (1.30, 1.05), "kulit_kayu", atas=.0130, bawah=.0040, cekung=-.024, ujung=.010, uk=(.048, .164), rapat=1.8); gelang(n, .214, .232, (pr(.214) + .0010, pr(.232) + .0010), "kulit", .0046, .010); J = []
        for ph, s0, s1, pt_ in ((0, .236, .378, 1.6), (2.4, .246, .360, 1.3)): t = np.linspace(0, 1, 34); J.append(pipa([di_lengan(n, s0 + (s1 - s0) * q, ph + TAU * pt_ * q, pr(s0 + (s1 - s0) * q) + .0066 + .0100 * float(sst(cos(ph + TAU * pt_ * q), .05, .5)))[0] for q in t], np.interp(t, [0, .1, .9, 1], [.0014, .0040, .0036, .0012]), 34, 7, halus=False))
        jaring("sulur", gabung(*J), kaku(n), "sulur", garis=.0009); D = []
        for s, a, l_, tk in ((.232, -.55, .046, -.35), (.236, .60, .042, -.30), (.330, -.95, .034, .30), (.352, .80, .036, .35), (.372, -.25, .030, .60)): p, o = di_lengan(n, s, a, pr(max(.21, s)) + .0140); e = nrm(-d * (1 if tk < 0 else -.2) * .9 + o * abs(tk) * 1.6 + Z_ * .35 * np.sign(a)); D.append(helai([p, p + e * l_ * .45 + o * .004, p + e * l_], [.0022, l_ * .27, .0006], [.0018, .0028, .0005], lambda _, o=o: o, 9, 7, 1.0))
        jaring("daun_lengan", gabung(*D), kaku(n), "daun_muda", garis=.0009)
        def sk(u, v, n=n): s = .186 + .046 * v; k = 1 - .45 * abs(2 * v - 1); a = -1.25 + u * .42 * k; p, o = di_lengan(n, s, a, .0400 + .0040 * (1 - u * u) * (1 - (2 * v - 1) ** 2)); return p, o
        papan("siku", sk, 9, 7, .0050, lambda V, n=n: campur(satu(len(V), f"lengan_atas_{n}"), satu(len(V), f"lengan_bawah_{n}"), np.full(len(V), .5)), "pelindung_hijau", 45, uk=(.017, .046), garis=.0012); pelat_tangan(n, "kulit_kayu", .026, .62, .20)

# ================================================================= pelindung lutut dan bot
KK = {sd: bentuk_kaki(sd).tebal(.0028) for sd in (-1, 1)}
def kaki_():
    sepatu(.300, "bot", "sol", None, longgar=.0045)
    for n, sd in SISI:
        pelat_lutut(n, sd, KK[sd], "pelindung_hijau", "kulit", .412, (.76, .050), .0066, .0100, .0075, .36, .034); f = bentuk_bot(sd, .300, .0045); w = lambda V, sd=sd: w_kaki(V, sd)
        def ct(u, v, sd=sd, f=f): a = u * (math.pi - .015); lk = max(0, 1 - abs(a) / .62); top = .340 - .064 * lk ** .9; y = top - .028 * v; d = A(sin(a), 0, cos(a)); C = A(sd * LP + .001, float(np.clip(y, .15, .335)), -.007); return C * A(1, 0, 1) + A(0, y, 0) + d * (cari_luar(f, C, d) + .0042 + .0016 * (1 - v)), nrm(d)
        papan("lis_bot", ct, 45, 6, .0052, w, "lis_bot", 70, uk=(.16, .028), garis=.0014, rapat=1.3); D = []
        for s_ in (-1, 1): C = A(sd * LP + .001, .262, -.007); q = lambda y, a: (lambda e, c: c + e * (cari_luar(f, c, e) + .0042))(A(sin(a), 0, cos(a)), A(sd * LP + .001, y, -.007)); D.append(helai([q(.216, 0), q(.236, s_ * .20), q(.268, s_ * .42)], [.0010, .0125, .0010], [.0014, .0030, .0008], lambda _: Z_, 9, 7, .9))
        jaring("daun_bot", gabung(*D), w, "daun_bot", garis=.0010)
        pelat_ujung(sd, f, "lavender", .070, 52, 88, .0022, .0036); pelat_tumit(sd, f, "lavender", .088, 58, .0024, .0036)

# ================================================================= warna
def warna():
    lukis.acak(167); wajah(kulit=KULIT, iris="#6d5fa6", iris_bawah="#c9b8ee", mata="tajam", bentuk="oval", pola="cincin", sorot="lonjong", alis="#1f3b32", alis_gaya="tegas", alis_tebal=.95, alis_miring=.14, hidung="kecil", mulut="senyum", rona_pipi=.16, garis_mata="#1f2c2a", tinggi_mata=1.04)
    warna_rambut("#3b544b", ujung="#735a84", y_ujung=1.075, lembut=.075, kilau="#86b5a0", y_bawah=.90, sorot="#3a6052", serat=.7)
    cat_polos(ungu_ikat="#6f4f86", putik="#c9b65a", logam="#8b8f98", logam_tua="#5c5f68", sulur="#526343", daun_muda="#7b8f60", daun_bot="#7b8f60", tali_hijau="#5f7d46"); bahan("licin", "logam", "klip", "pelindung_hijau"); g = g_
    HJ, HJ2, HJ3 = rgb("#3a574b"), rgb("#273f36"), rgb("#4c6b5e"); UN, UN2 = rgb("#3d3a57"), rgb("#2a283f"); LV, LV2 = rgb("#bab2c8"), rgb("#9187a6"); HM = rgb("#808f69"); TT = rgb("#152a24"); MD = LK.motif("#bab2c8", "#84937a", "#6b7a64", 5, 25, .026); MJ = LK.motif("#9fae88", "#7d9068", "#677a55", 9, 16, .034); LB = LK.lambang()
    def ubin(M, x, y): return M.contoh(np.mod(x, .2999), np.mod(y, .2999))
    def panel(c, m, P, X_, Y_): return np.where(m[:, None], ubin(MD, X_ + .07, Y_), c)
    def baju_c(P, N, b):
        x, y, z = P.T; ax = np.abs(x); dp = N[:, 2] > -.02; th = np.arctan2(x, z); c = np.tile(HJ, (len(P), 1)); f = np.sin(7 * np.abs(th) + 24 * y + 1.5 * np.sin(30 * y)); c = lipat_kain(c, f)
        xb_ = np.interp(y, [.80, .86, .91, .955, 1.0], [.060, .056, .050, .056, .066]); m = (ax > xb_) & (y < .975); X_ = np.where(dp, ax, .24 - ax); c = panel(c, m, P, X_ + (x > 0) * .11, y); d = np.where(y < .975, ax - xb_, 9.0); c = garis_cat(c, d, .0024, HM_, "#1c3a30")
        for s_, a_, l_ in ((1, 62, .050), (1, 100, .034)):                    # helai daun di bawah tali dada
            u = nrm(A(cos(rad(-a_)), sin(rad(-a_)), 0)); q = (ax - .016) * u[0] + (y - .950) * u[1]; r = np.abs(-(ax - .016) * u[1] + (y - .950) * u[0]); w_ = .0085 * np.sin(np.pi * np.clip(q / l_, 0, 1)) ** .8; k = dp & (q > 0) & (q < l_) & (y < .955); c = np.where((k & (r < w_))[:, None], HM, c); c = lerp(c, TT, .8 * g(r - w_, .0009) * k)
        ya = np.interp(ax, [0, .012, .035, .062, .088, .105, .125], [1.040, 1.048, 1.070, 1.084, 1.083, 1.074, 1.060]); bd = dp & (y > .968) & (y < ya) & (ax < .128); lv = lerp(np.tile(LV, (len(P), 1)), LV2, .55 * sst(-y, -1.000, -.978) + .35 * np.exp(-(ax / .010) ** 2)); lv = lerp(lv, LV2, .75 * g(ax - .052 - .35 * np.clip(1.03 - y, 0, 1), .0010) + .7 * g(x, .0011)); c = np.where(bd[:, None], lv, c); da = np.where(dp & (ax < .128) & (y > .97), y - ya, 9.0); c = lerp(c, TT, .9 * g(da, .0013)); c = np.where(((da > .0012) & (da < .0044))[:, None], HM, c); c = lerp(c, TT, .7 * g(da - .0050, .0009))
        L_ = LB.contoh(np.clip(x, -.099, .099), np.clip(y, 1.001, 1.159)); k = dp & (ax < .099) & (y > ya + .004); c = np.where((k & (L_[:, 0] > .5))[:, None], HM * .92, c); c = np.where((k & (L_[:, 0] > .3) & (L_[:, 0] < .7))[:, None], TT * 1.6, c); c = lerp(c, TT, .8 * g(x, .0011) * (z < 0))
        for n, s, a, j, il in ruas_lengan(P):
            f = np.sin(a * 4 + s * 44 + 1.4 * np.sin(s * 60)); bt = .128 + .020 * np.cos(a); w_ = np.where((s > bt)[:, None], UN, HJ); w_ = lipat_kain(w_, f); w_ = garis_cat(w_, s - bt, .0030, HM_, "#1b2430"); sk = (np.abs(a) < 1.25 - 4.2 * np.clip(s - .040, 0, 1)) & (s < .094); ds = np.minimum(1.25 - 4.2 * np.clip(s - .040, 0, 1) - np.abs(a), (.094 - s) * 20) * .050; w_ = np.where(sk[:, None], ubin(MD, a * .050 + .3, s), w_); w_ = np.where((np.abs(ds) < .0028)[:, None], HM, w_); w_ = lerp(w_, TT, .8 * g(np.abs(ds) - .0033, .0009)); w_ = np.where((s > .235)[:, None], HJ * .92, w_); c = np.where(il[:, None], w_, c)
        return c
    HM_ = "#808f69"
    def celana_c(P, N, b):
        x, y, z = P.T; sd = np.sign(x); u = np.abs(x) - LP; a = np.arctan2(u, z); c = np.tile(HJ, (len(P), 1)); c = lipat_kain(c, np.sin(5 * a + 16 * y)); ak = np.interp(y, [.50, .56, .64, .74, .86], [1.72, 1.10, .80, .70, .62]); at = np.pi - np.interp(y, [.50, .56, .64, .74, .86], [1.42, .98, .78, .74, .70]); m = (a > ak) & (a < at) & (y > .498); c = panel(c, m, P, a * .062 + (sd > 0) * .13, y); d = np.where(y > .498, np.minimum(a - ak, at - a) * .058, 9.0); c = garis_cat(c, d, .0020, HM_, "#1c3a30")
        bw = y < .500 + .020 * np.cos(a); c = np.where(bw[:, None], lipat_kain(np.tile(UN, (len(P), 1)), np.sin(4 * a + 40 * y)), c); yp = .592 + .072 * np.sin(np.clip(a * np.where(z > -.2, 1, 1), -1.6, 1.6)) * 1.0; yp = np.where(np.abs(a) > np.pi / 2, .592 + .072 * np.sin(a), yp); k = np.abs(y - yp); pt = k < .0130; lv = np.where((y < yp - .004)[:, None], LV * .90, LV); c = np.where(pt[:, None], lv, c); c = lerp(c, TT, .85 * g(k - .0134, .0012)); c = lerp(c, HJ2, .7 * g(x, .0011) * (y > .70)); return np.where((y < .335)[:, None], UN, c)
    def kerah_c(P, N, b): u, v = b["uvp"].T; v = v % 2; hw, hh = b["uk"]; d = np.minimum(v * hh, (1 + u) * hw); c = np.tile(HJ * 1.02, (len(P), 1)) * (1.06 - .18 * v)[:, None]; c = np.where((d < .0068)[:, None], LV, c); return lerp(c, TT, .8 * g(d - .0072, .0010))
    def jubah_c(P, N, b): u, v = b["uvp"].T; dlm = v > 1.5; v = v % 2; X_, Y_ = u * .42, v * .52; c = ubin(MJ, X_, Y_); f = np.sin(u * 24 + 1.5 * np.sin(v * 5)); c = lerp(c, c * .80, .55 * sst(f, .35, .95)); c = np.where(dlm[:, None], c * A(.70, .78, .74), c); d = np.minimum(np.minimum(u, 1 - u) * .40, (1 - v) * .50); c = np.where((d < .0060)[:, None], rgb("#b3c09c"), c); return lerp(c, rgb("#5d7b48"), .75 * g(d - .0064, .0010))
    def jubah_b(P, N, b): u, v = b["uvp"].T; v = v % 2; c = ubin(MJ, u * .42 + .05, v * .15); f = np.sin(v * 9 + 11 * u + 3 * np.sin(u * 14)); c = lerp(c, c * .80, .55 * sst(f, .35, .95)); d = np.minimum(np.minimum(v, 1 - v) * .13, 9); c = np.where((d < .0060)[:, None], rgb("#b3c09c"), c); return lerp(c, rgb("#5d7b48"), .75 * g(d - .0064, .0010))
    def bot_(P, N, b): x, y, z = P.T; sd = sd_kaki(P); u = (x - sd * LP) * sd; a = np.arctan2(u, z + .007); c = np.tile(HJ, (len(P), 1)) * (.94 + .3 * y)[:, None]; f = np.sin(y * 150 + 3 * np.sin(a * 2)) * np.exp(-((y - .112) / .026) ** 2); c = lipat_kain(c, f); k = np.abs(u) - np.where(y > .09, .0085, .0085 + .05 * np.clip(z - .02, 0, .05)); st = (z > .0) & (y < .225) & (z < .078); c = np.where(((k < 0) & st)[:, None], LV, c); c = np.where(((k >= 0) & (k < .0026) & st)[:, None], HM * .8, c); c = lerp(c, TT, .8 * g(k - .0030, .0010) * st); lk = np.clip(1 - np.abs(a) / .62, 0, 1); atas_ = y > .320 - .064 * lk ** .9; return np.where(atas_[:, None], UN, c)
    def kayu(P, N, b): u, v = b["uvp"].T; v = v % 2; hw, hh = b["uk"]; X_, Y_ = u * hw, v * hh; q = np.sin(X_ * 330 + 4 * np.sin(Y_ * 34 + X_ * 60) + 2 * np.sin(Y_ * 90)); c = ramp(v, [(0, "#808f66"), (.4, "#687a52"), (1, "#5a6b48")]); c = lerp(c, rgb("#465c34"), .60 * sst(q, .55, .95)); c = lerp(c, rgb("#94a478"), .45 * sst(-q, .6, .97)); d = np.minimum((1 - np.abs(u)) * hw, np.minimum(v, 1 - v) * hh); return lerp(c, rgb("#33452a"), .7 * g(d - .0035, .0011))
    def bng(P, N, b): u, v = b["uvp"].T; c = ramp(np.clip(v, 0, 1), [(0, "#6d4d95"), (.4, "#8a68b0"), (1, "#a98cc8")]); return lerp(c, rgb("#5d3f84"), .55 * np.clip(1.3 - np.abs(u - .5) * 2 / .10, 0, 1) * (v < .85))
    def hijau_(c, u, v, X_, Y_, d): c = np.where((v < .42 - .0 * u)[:, None], c * 1.18, c); return lerp(c, rgb("#4e6a3a"), .55 * g(np.abs(u) - .46 + .30 * np.abs(2 * v - 1), .03) + .6 * g(v - .42, .02))
    def lvd(P, N, b): v = b["uvp"][:, 1] % 2; return np.tile(LV, (len(P), 1)) * (1.03 - .12 * v)[:, None]
    for n, f in dict(baju=baju_c, celana=celana_c, kerah=kerah_c, jubah=jubah_c, jubah_bahu=jubah_b, bot=bot_, sol=cat_sol("#66775a", "#3f4c3a"), kulit_kayu=kayu, bunga=bng, pelindung_hijau=cat_pelat("#687858", None, None, .0045, .45, hijau_), lis_bot=lvd, lavender=lvd, kulit=cat_kulit("#5f4a38"), kulit_tua=cat_kulit("#4a392c"), kulit_kantong=cat_kulit("#5d4636"), klip=cat_klip("#9a9da6"), tangan=cat_tangan(KULIT, .46, "#35324c")).items(): cat_fungsi(n, f)

def bentuk():
    warna(); kulit(); rambut_sumire(); baju(); tali_dada(); sabuk_(); lengan_(); kaki_(); jubah_(); tangan(warna="tangan")

try: from jurus import gerak, EFEK_SENDIRI
except ImportError:
    def gerak(): klip_siap("Diam", "Jalan")
