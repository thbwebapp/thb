# Selene - pemanah bulan: gaun biru malam bersulam sabit perak, selendang putih dan jubah tipis tembus pandang, busur perak, tempat panah di pinggul, bot zirah. Dibuat dari gambar turnaround (depan, samping, belakang).
from bagian_siap import *; import lukisan as LK; from gerak_busur import busur_panah, panah_jaring, BUSUR
NAMA = "Selene"; VERSI = "1.0"
UKURAN = dict(tinggi=1.70, kepala=.865, kaki=1.17, badan=1.05, lengan=1.10, bahu=1.0, pinggul=1.0)
EFEK = dict(utama="#9db4ff", terang="#f4f7ff", kedua="#c3a9f5", percik="#dfe8ff", inti="#ffffff")
KULIT = "#fbe3d8"; WB = lambda V: w_batang(V, .84, .905)
def sabit_hias(c, R, r, t, a0=42, a1=318, pipih=.8, n=26):
    """bulan sabit pejal: busur jari-jari r, tebal t di tengah, runcing di kedua ujung; terbuka ke arah +x lokal"""
    a = np.radians(np.linspace(a0, a1, n)); u = np.linspace(0, 1, n); return pipa([A(*c) + R @ A(cos(q) * r, sin(q) * r, 0) for q in a], t * np.sin(np.pi * u) ** .75 + .0005, n, 9, halus=False, acuan=lambda _: R[:, 2], pipih=pipih)

# ================================================================= rambut perak panjang bergelombang, belah tengah, kepang mahkota, dua kepang depan
def rambut_selene():
    rambut_dasar((26, 20, -6, -28, -44, -50)); lukis.acak(83); g = np.random.default_rng(19)
    def blk(u, y): q = 1 - u * u; return A(u * float(np.interp(y, [.90, .97, 1.08, 1.17, 1.24], [.205, .205, .168, .122, .112])), y, -float(np.interp(y, [.90, .97, 1.08, 1.17, 1.24], [.120, .122, .112, .078, .040])) - q * float(np.interp(y, [.90, .97, 1.08, 1.17, 1.24], [.030, .030, .034, .048, .080])))
    for lapis, (n, w, yb, dalam_) in enumerate(((13, .0285, .930, -.010), (15, .0270, .905, .004))):
        for i in range(n):
            u = -1 + 2 * (i + (.5 if lapis else .0)) / (n - (0 if lapis else 1)); u = max(-1, min(1, u)); k = g.uniform(-1, 1, 4); az = 180 - u * 96; s = 1 if u >= 0 else -1; ph = i * 1.9 + k[0]; yy = yb + .040 * u * u + .022 * k[1]; o = lambda p: nrm(A(p[0], 0, p[2] + .01)); gl = lambda y, am: blk(u, y) + o(blk(u, y)) * (dalam_ + .010 * sin(38 * (1.2 - y) + ph)) + A(am * sin(33 * (1.2 - y) + ph), 0, 0)
            P_ = [bl(az * .30 + (0 if az < 180 else 252), 85, .008), bl(az * .85 + (0 if az < 180 else 54), 68, .0095 + .002 * lapis), bl(az, 44, .0112 + .002 * lapis), bl(az, 18, .0120 + .002 * lapis), bl(az, -8, .0110 + .002 * lapis), gl(1.185, .002), gl(1.13, .006), gl(1.07, .011), gl(1.01, .014), gl(yy + .035, .017), gl(yy, .020) + A(s * .012, 0, 0), gl(yy - .030, .010) + A(s * .030 * abs(u) + .012 * k[2], .010, -.004)]
            rambut("rambut_blk", P_, [.005, w * .70, w, w * 1.05, w, w * .86, w * .80, w * .84, w * .82, w * .66, w * .40, .0006], [.003, .009, .012, .013, .013, .012, .0115, .012, .0115, .009, .006, .0006], 40, bobot_=w_rambut_panjang)
    L1 = [(-7, -14, -.0260, 1.376, .0125, -.014, .002), (-18, -31, -.0530, 1.350, .0155, -.018, .005), (-32, -47, -.0790, 1.308, .0165, -.016, .002), (-47, -61, -.0955, 1.264, .0155, -.010, .003), (-60, -74, -.1050, 1.222, .0145, -.004, .000)]; poni_runcing(L1 + [(-a, -b, -x, y, w, -t, .007 - up) for a, b, x, y, w, t, up in L1], pusat=0, pilin=.38, tipis=.78)
    for sd in (-1, 1):                                                      # helai lepas panjang bergelombang di sisi leher
        for (x, z, yb, ph) in ((.118, .014, 1.075, 0), (.128, -.020, 1.020, 1.4)): rambut("rambut_smp", [bl(sd * 78, 46, .012), bl(sd * 84, 22, .014), bl(sd * 88, 0, .012), (sd * x, 1.235, z), (sd * (x + .010 + .006 * sin(ph)), 1.175, z - .012), (sd * (x + .034), 1.125, z - .030), (sd * (x + .052 + .010 * cos(ph)), yb + .035, z - .044), (sd * (x + .084), yb, z - .046)], [.010, .0150, .0145, .0125, .0110, .0095, .0070, .0006], [.006, .009, .009, .008, .007, .006, .005, .0005], 28, bobot_=w_rambut_panjang)
        n = "kanan" if sd < 0 else "kiri"; zf = lambda x, y: permukaan_z(FG, x, y); P_ = kurva([(sd * .098, 1.258, .040), (sd * .096, 1.215, .064), (sd * .080, 1.170, .088), (sd * .070, 1.120, max(.108, zf(.070, 1.120) + .028)), (sd * .066, 1.070, zf(.066, 1.070) + .026), (sd * .065, 1.030, zf(.065, 1.030) + .022)], 56); w = tulang_rantai(f"kepang_{n}", P_, [0, 18, 36, 55], "kepala", kaku=(48, 40, 34), batas=("badan", .0, 1)); p, tg, sm, o = kepang("kepang_depan", P_, 17, .330, .235, w, lambda p, sd=sd: nrm(A(sd * .35, .1, .95)), inti=(.0082, .0056)); R = np.stack([sm, -tg, np.cross(sm, -tg)], 1)
        jaring("ikat_perak", putar_jaring([(.003, .0062), (.0082, .0056), (.0088, 0), (.0082, -.0056), (.003, -.0062)], p, 14, R), w, "perak", 50, garis=.0009); ujung_rambut(p, tg, sm, o, .062, w, 8, .50, 5 + sd)
        P2 = np.array([bl(sd * az, el, .0225) for az, el in zip(np.interp(np.linspace(0, 1, 40), [0, 1], [80, 176]), np.interp(np.linspace(0, 1, 40), [0, .3, .7, 1], [25, 22, 9, -3]))]); kepang("kepang_mahkota", P2, 15, .330, .315, kep, lambda p: luar(p), inti=(.0090, .0086))
        c = bl(sd * 77, 27, .0290); o = luar(c); R = bingkai(o); jaring("jepit_bulan", gabung(sabit_hias(c, R @ rz(60 if sd > 0 else 120), .0205, .0078), elip_jaring(c + R @ A(0, -.0205, .004), (.0046, .0046, .0036), None, 6, 9)), "kepala", "perak", 50, garis=.0010)
    P_ = kurva([bl(180, -5, .026), (0, 1.262, -.152), (0, 1.205, -.160), (0, 1.140, -.166)], 44); w = tulang_rantai("kepang_belakang", P_, [0, 21, 43], "kepala", kaku=(46, 38), batas=("badan", .0, -1)); p, tg, sm, o = kepang("kepang_belakang", P_, 12, .380, .270, w, lambda p: A(0, .1, -1), inti=(.0094, .0066)); R = np.stack([sm, -tg, np.cross(sm, -tg)], 1); jaring("ikat_perak", putar_jaring([(.003, .0066), (.0092, .0060), (.0098, 0), (.0092, -.0060), (.003, -.0066)], p, 14, R), w, "perak", 50, garis=.0009); ujung_rambut(p, tg, sm, o, .080, w, 9, .56, 11)

# ================================================================= gaun berkerah tinggi, selempang pinggang, sabuk
FG = dada_(True, .0040); OB = [(1.00, .121, .108, .013), (.955, .1220, .1100, .012), (.905, .1190, .1070, .010), (.862, .1235, .1090, .008), (.82, .133, .118, .006), (.76, .150, .136, .003)]; FO = kerucut(OB)
def gaun():
    atasan("gaun", perempuan=True, longgar=.0040, lengan=0, leher="bulat", y_bawah=.845, y_leher=1.160); TK.B[-1]["nama"] = "gaun"; TK.B[-1]["rapat"] = 1.9
    def kr(u, v): bk = .05 + .06 * (1 - v); t2 = np.sign(u) * (bk + (math.pi - bk) * abs(u)); y = 1.206 - .066 * v - .008 * cos(t2) * (1 - v); a = .0490 + .0060 * v + .0050 * v ** 2; return A(a * sin(t2), y, -.008 + a * 1.05 * cos(t2) + .006 * v * max(0, cos(t2))), nrm(A(sin(t2), .1, cos(t2)))
    for sd in (-1, 1): papan("kerah", lambda u, v, sd=sd: kr(sd * max(1e-6, .5 + .5 * u), v), 23, 8, .0040, lambda V: campur(BADAN(V), satu(len(V), "kepala"), .14 * sst(V[:, 1], 1.14, 1.19)), "kerah", 50, garis=.0011, uk=(.075, .064), sisi=sd, rapat=1.4)
    zf = lambda x, y, g: A(x, y, permukaan_z(FG, x, y) + g); q = A(0, 1.142, .066); jaring("kancing", gabung(elip_jaring(q, (.0055, .0055, .0045), None, 6, 10), *[sabit_hias(q + A(s * .013, .001, -.0010), ry(s * 24) @ rz(180 if s > 0 else 0), .0074, .0024, 30, 330) for s in (-1, 1)]), "badan", "perak", 50, garis=.0008)
def pinggang_():
    lilit("selempang", FO, .8660, .0880, lambda t: .0024 + .0010 * sin(3 * t + 1), .0062, "selempang", WB, 80, rapat=1.6); lilit("selempang", FO, lambda t: .8470 - .006 * cos(t), .0440, .0052, .0046, "selempang", WB, 80, rapat=1.6); lilit("sabuk_biru", FO, .8720, .0360, .0088, .0052, "sabuk_biru", WB, 80, rapat=1.9)
    p, o = titik_lilit(FO, 0, .8720, .0185); jaring("gesper_bulan", sabit_hias(p, np.eye(3) @ rz(28), .0205, .0074), WB, "perak", 50, garis=.0011)
    F2 = kerucut([(y, a + .010, b + .010, z) for y, a, b, z in OB]); Y1 = lambda t: .8080 - .020 * sin(t - .2) + .004 * cos(2 * t); lilit("sabuk_abu", F2, Y1, .0165, .0040, .0046, "kulit_abu", WP, 84, rapat=1.5); lilit("sabuk_abu", F2, lambda t: .7900 + .046 * float(sst(t, -.75, .05)), .0165, .0094, .0046, "kulit_abu", WP, 30, dari=(-1.9, .12), rapat=1.5)
    t = -.46; y = .7900 + .046 * float(sst(t, -.75, .05)); p, o = titik_lilit(F2, t, y, .0165); gesper_di(p, o, .0125, .0125, WP, "besi", .0024, 22)
    for t in (2.55, -2.72): p, o = titik_lilit(F2, t, Y1(t), .0105); jaring("tali_gantung", gabung(helai([p + A(0, .010, 0) - o * .003, p + A(0, -.010, 0) + o * .003, p + A(0, -.075, 0) + o * .012, p + A(0, -.100, 0) + o * .014], [.0058] * 4, [.0022] * 4, lambda _, o=o: o, 9, 6, 1.0)), WP, "kulit_abu", 60, garis=.0009); jaring("cincin", gabung(cin(p + A(0, -.030, 0) + o * .010, .0085, bingkai(o), .0021)), WP, "besi", garis=.0008)
    # bintang gantung di pinggul kiri
    a = .80; p, o = titik_lilit(F2, a, Y1(a) - .006, .0120); s = nrm(np.cross(A(0, 1, 0), o)); t = tulang("bintang_gantung", "pinggul", p, (0, -.10, .012), 22, 2.8, 1.2, 50, batas=("pinggul", .0, 1), tegak=False); TK.KAKU.add(t); R = bingkai(o); q = p + A(0, -.062, 0) + o * .016; J = [cin(p + A(0, -.012, 0) + o * .004, .0105, R, .0024, 20)]
    jaring("cincin", gabung(*J, pipa([p + A(0, -.022, 0) + o * .006, q + A(0, .024, 0)], .0015, 4, 5, halus=False)), t, "perak", garis=.0008); jaring("bintang", gabung(elip_jaring(q, (.0075, .0075, .0058), R, 7, 10), *[helai([q, q + R @ A(cos(b), sin(b), 0) * L_ * .45, q + R @ A(cos(b), sin(b), 0) * L_], [.0050, .0044 if L_ > .02 else .0036, .0005], [.0048, .0036, .0005], lambda _: o, 7, 6, .8) for b, L_ in zip(np.arange(8) * TAU / 8 + TAU / 4, (.030, .0175) * 4)]), t, "bintang_biru", 50, garis=.0009)

# ================================================================= rok jubah panjang terbelah, panel depan lancip
PR_ = [(.90, .118, .104, .010), (.84, .133, .119, .007), (.76, .158, .144, .003), (.68, .184, .170, .001), (.60, .206, .192, 0), (.50, .232, .216, 0), (.40, .256, .240, 0), (.30, .278, .260, 0), (.20, .296, .276, 0)]
def pada(th, y, g=0.0):
    Y = [p[0] for p in PR_][::-1]; a, b, z = (float(np.interp(y, Y, [p[i] for p in PR_][::-1])) for i in (1, 2, 3)); n = nrm(A(sin(th) / a, 0, cos(th) / b)); return A(a * sin(th), y, z + b * cos(th)) + n * g, n
WS = lambda V: w_rok_baju(V, .82, .66, .95, WB)
def hem(u): return float(np.interp(u, [0, .10, .28, .55, .80, .93, 1.0], [.236, .268, .306, .312, .286, .258, .240]))
def rok_():
    for sd in (-1, 1):
        nu, nv = 48, 19; G = np.zeros((nv, nu, 3))
        for i in range(nu):
            u = i / (nu - 1); h = hem(u)
            for j in range(nv): v = j / (nv - 1); y = .868 + (h - .868) * v; a0 = .44 + .36 * float(sst(-y, -.86, -.30)); a1 = math.pi - .004 - .13 * float(sst(-y, -.52, -.24)); th = sd * (a0 + (a1 - a0) * u); g = .0010 + (.0024 if sd > 0 else 0) * (y > .52) + .0085 * v * sin(u * 17 + 1) + .010 * v ** 2 * sin(u * 7 + .5); G[j, i] = pada(th, y, g)[0]
        nk = np.cross(G[8, 24] - G[8, 23], G[9, 23] - G[8, 23]) @ (G[8, 23] * [1, 0, 1]); lembar("jubah", G if nk > 0 else G[:, ::-1], .0050, WS, "jubah", 80, garis=.0017, rapat=2.2, balik=nk <= 0, sd=sd)
    nu, nv = 25, 15; G = np.zeros((nv, nu, 3))
    for i in range(nu):
        u = 2 * i / (nu - 1) - 1; h = .528 + .058 * abs(u)
        for j in range(nv): v = j / (nv - 1); y = .868 + (h - .868) * v; G[j, i] = pada(u * (.50 - .10 * v), y, .0075 + .004 * v * cos(u * 6))[0]
    nk = np.cross(G[7, 12] - G[7, 11], G[8, 11] - G[7, 11]); lembar("panel_depan", G if nk[2] > 0 else G[:, ::-1], .0048, WS, "panel_depan", 80, garis=.0016, rapat=2.2, balik=nk[2] <= 0)

# ================================================================= selendang putih, bros bulan, jubah tipis
FS_ = dada_(True, .0065).atau(kapsul((-.105, 1.108, -.004), (.105, 1.108, -.004), .054), .02).atau(kapsul(SENDI["kanan"][0], SENDI["kanan"][0] + ARAH["kanan"] * .24, .0470, .0440), .045).atau(kapsul(SENDI["kiri"][0], SENDI["kiri"][0] + ARAH["kiri"] * .24, .0470, .0440), .045)
def w_selendang(V):
    W = BADAN(V)
    for n, sd in SISI: k = sst(sd * V[:, 0], .070, .125); W = campur(W, satu(len(V), f"bahu_{n}"), .7 * k * sst(V[:, 1], 1.02, 1.10)); W = campur(W, satu(len(V), f"lengan_atas_{n}"), .85 * sst(sd * V[:, 0], .125, .205))
    return W
def selendang():
    from scipy.interpolate import PchipInterpolator as Pc
    T_ = [(.096, 1.146, .060), (.026, 1.104, .092), (-.052, 1.080, .094), (-.130, 1.090, .056), (-.206, 1.072, .0), (-.150, 1.082, -.062), (-.070, 1.122, -.100), (.0, 1.142, -.100), (.066, 1.160, -.080), (.092, 1.170, -.010), (.102, 1.164, .034), (.100, 1.148, .058)]; B_ = [(.080, 1.094, .090), (.010, 1.036, .118), (-.064, 1.004, .108), (-.146, .982, .064), (-.268, .992, .0), (-.168, .986, -.066), (-.080, 1.026, -.118), (.0, 1.058, -.124), (.096, 1.070, -.100), (.226, 1.040, -.004), (.160, 1.052, .066), (.094, 1.090, .086)]
    K_ = np.linspace(0, 1, len(T_)); ft, fb = Pc(K_, np.array(T_)), Pc(K_, np.array(B_)); n, m = 13, 84; G = np.zeros((n, m, 3))
    for i in range(m):
        u = i / (m - 1); a, b = ft(u), fb(u)
        for j in range(n): v = j / (n - 1); lp = .0040 * sin(v * 14 + 5 * u) + .0026 * sin(v * 25 - 9 * u); e = min(1, u / .05, (1 - u) / .05); G[j, i] = tempelkan(a * (1 - v) + b * v, FS_, .0085 + lp * e + .004 * sin(math.pi * v))
    for _ in range(2): G[:, 1:-1] = (G[:, :-2] + 2 * G[:, 1:-1] + G[:, 2:]) / 4
    nk = np.cross(G[6, 8] - G[6, 7], G[7, 7] - G[6, 7]); lembar("selendang", G if nk[2] > 0 else G[:, ::-1], .0050, w_selendang, "selendang", 80, garis=.0016, rapat=1.5)
    c = A(.098, 1.122, permukaan_z(FS_, .098, 1.122) + .0270); jaring("bros", gabung(sabit_hias(c, ry(24) @ rz(20), .0215, .0086), elip_jaring(c + A(-.002, 0, -.006), (.0130, .0130, .0090), None, 8, 12)), "badan", "perak", 50, garis=.0011)
    t = tulang("ujung_selendang", "badan", c + A(0, -.014, .002), (0, -.08, .01), 26, 3.0, .9, 40, batas=("badan", .0, 1)); jaring("ujung_selendang", gabung(*[helai([c + A(0, -.010, -.004), c + A(x * .5, -.034, .004), c + A(x, -.066 - y, .002)], [.0060, .0125, .0010], [.0040, .0046, .0010], lambda _: Z_, 10, 7, 1.0) for x, y in ((-.012, .010), (.012, 0))]), t, "selendang_polos", 60, garis=.0012)
def jubah_tipis():
    L_ = lambda *Q: (lambda u: A(*[np.interp(u, np.linspace(0, 1, len(Q)), [q[i] for q in Q]) for i in range(3)])); i0 = len(TK.B); G = jubah_bahu("jubah_tipis", L_((.010, 1.125, -.108), (.085, 1.135, -.100), (.155, 1.105, -.070), (.205, 1.050, -.040)), L_((.030, .500, -.262), (.150, .425, -.310), (.260, .455, -.262), (.380, .400, -.236), (.500, .470, -.120)), "kain_bulan", nu=27, nv=31, tebal=.0036, lipat=2.6, dalam=(.004, .030), punggung=.006, kaku=(26, 22, 20), garis=0, baris=[(.20, L_((.012, .975, -.122), (.095, .975, -.120), (.180, .965, -.100), (.232, .940, -.070))), (.52, L_((.020, .760, -.170), (.120, .750, -.172), (.235, .740, -.145), (.330, .730, -.090)))], rapat=1.2); b0 = TK.B[i0]
    from scipy.spatial import cKDTree; kd = cKDTree(b0["V"]); w = lambda V: b0["W"][kd.query(V)[1]]; P_ = np.concatenate([G[1:, 0], G[-1, 1:], G[-2:0:-1, -1]]); jaring("pinggir_tipis", pipa(P_, .0024, len(P_), 5, halus=False, acuan=lambda _: A(0, 0, -1), pipih=.8), w, "selendang_polos", garis=0)

# ================================================================= tungkai: celana ketat, ikat paha, bot zirah
def kaki_():
    kaki("ketat", y_bawah=.10, warna_pinggul="ketat"); i0 = len(TK.B); sepatu(.325, "bot", "sol", None, longgar=.004)
    for b in TK.B[i0:]:                                                     # ujung bot meruncing
        V = b["V"]; xc = np.where(V[:, 0] < 0, -LP, LP); k = sst(V[:, 2], .055, .120) * (1 - sst(V[:, 1], .07, .11)); b["V"] = np.column_stack([xc + (V[:, 0] - xc) * (1 - .42 * k), V[:, 1] - .004 * k * (V[:, 1] > .03), V[:, 2] + .016 * k])
        if b["nama"] == "sol": V = b["V"]; b["V"] = np.column_stack([xc + (V[:, 0] - xc) * .90, np.maximum(V[:, 1], .0165 * np.exp(-((V[:, 2] - .008) / .026) ** 2)), V[:, 2] * .965])          # lengkung sol di depan hak
    for n, sd in SISI:
        X = titik_kaki(sd); w = lambda V, sd=sd: w_kaki(V, sd); c = (sd * LP, -.004); fk = bentuk_kaki(sd); lilit("ikat_paha", fk, .612, .0165, .0010, .0040, "ikat_paha", w, 44, c=(sd * LP, .003), rapat=1.8); f = bentuk_bot(sd, .325, .004)
        def pl(u, v, sd=sd, f=f): top = .352 - .040 * (1 - min(1, abs(u) / .42)) ** 1.2 + .010 * abs(u); y = top + (.112 - top) * v; a = u * (2.05 - .55 * v); d = A(sin(a), 0, cos(a)); C = A(sd * LP + .001, float(np.clip(y, .150, .335)), -.007); r = cari_luar(f, C, d) + .0036 + .0050 * float(sst(v, .90, 1.0)) + .0045 * float(sst(1 - v, .82, 1.0)) + .0030 * (1 - min(1, abs(u) / .5)) ; return C * A(1, 0, 1) + A(0, y, 0) + d * r, nrm(d + A(0, .1, 0))
        papan("tulang_kering", pl, 31, 17, .0056, w, "pelat_bot", 60, uk=(.095, .240), garis=.0016, rapat=1.9)
        jaring("hak_", helai([X(0, .036, -.040), X(0, .018, -.043), X(0, .0005, -.042)], [.0280, .0265, .0245], [.0230, .0215, .0205], lambda _: Z_, 6, 10, .55), w, "hak", 40, garis=.0012)

# ================================================================= lengan: gelang lengan kiri, pelindung perak, sarung tangan tanpa jari
def lengan_():
    lengan_kulit(dari=.0); pr = lambda s: float(np.interp(s, [.05, .10, .13, .16, .20, .24, .30, .34, .375, .39], [.0425, .0410, .0405, .0398, .0388, .0378, .0338, .0306, .0282, .0280]))
    n = "kiri"; gelang(n, .150, .174, (pr(.15) + .0012, pr(.174) + .0012), "gelang_perak", .0044, .010, rapat=1.6); p, o = di_lengan(n, .162, .25, pr(.162) + .0062); R = bingkai(o); jaring("medali", gabung(elip_jaring(p, (.0165, .0165, .0044), R, 7, 16), cin(p + o * .002, .0158, R, .0026, 24), sabit_hias(p + o * .0050, R @ rz(35), .0074, .0032)), wl(n), "perak", 50, garis=.0010)
    for n, _ in SISI:
        tabung_lengan(n, [(.236, pr(.236) + .0034), (.26, pr(.26) + .0036), (.31, pr(.31) + .0036), (.36, pr(.36) + .0036), (.392, pr(.392) + .0038)], "kain_gelap"); pelat_lengan("pelindung", n, .222, .386, lambda s: pr(max(.21, s)) + .0070, (1.36, 1.16), "pelindung", atas=.0062, bawah=.0030, cekung=.020, ujung=.012, uk=(.050, .164), rapat=1.9)
        for s_ in (.268, .352): jaring("tali_lengan", pipa([di_lengan(n, s_, t_, pr(s_) + .0056 + .0066 * float(sst(cos(t_), -.05, .25)))[0] for t_ in np.linspace(0, TAU, 28, endpoint=False)], .0052, m=7, acuan=lambda p, n=n: ARAH[n], tutup=True, pipih=.45), wl(n), "kulit_cokelat" if n == "kiri" else "kulit_abu", garis=.0009)
        pelat_tangan(n, "kain_gelap", .036, .84, .30)

# ================================================================= tempat panah perak dan busur
QA, QB = A(-.172, .842, -.112), A(.070, .628, -.262); QN = nrm(QA - QB)
def tempat_panah():
    t = tulang("tempat_panah", "pinggul", (QA + QB) / 2); TK.KAKU.add(t); o = nrm(A(-.1, .1, -1) - QN * (A(-.1, .1, -1) @ QN)); R = np.stack([np.cross(QN, o), QN, o], 1); L_ = float(np.linalg.norm(QA - QB)); jaring("tabung_panah", putar_jaring([(0, .002), (.0290, .000), (.0350, .006), (.0362, .030), (.0385, L_ * .5), (.0410, L_ - .010), (.0425, L_), (.0385, L_ + .001), (.0370, L_ - .040), (0, L_ - .042)], QB, 30, R), t, "tabung_panah", 60, garis=.0014, lokal=(R, QB), rapat=1.8)
    jaring("cincin", gabung(*[putar_jaring([(r - .003, h - .005), (r + .0030, h - .004), (r + .0036, h), (r + .0030, h + .004), (r - .003, h + .005)], QB, 28, R) for r, h in ((.0412, L_ - .006), (.0402, L_ - .060), (.0360, .034))]), t, "perak", 50, garis=.0010); g = np.random.default_rng(4)
    for i in range(6): a = TAU * i / 6; q = QB + R @ A(cos(a) * .0195, 0, sin(a) * .0175); e = nrm(QN + R @ A(cos(a) * .16, 0, sin(a) * .13) + g.uniform(-.03, .03, 3)); pj = L_ + .105 + .022 * g.uniform(-1, 1); E_ = q + e * pj; Rp = np.stack([nrm(np.cross(A(0, 1, 0), -e)), np.cross(-e, nrm(np.cross(A(0, 1, 0), -e))), -e], 1) @ rz(40 * i); [jaring(nm, (J[0] @ Rp.T + E_, J[1], J[2]), t, nm, 60, garis=.0008) for nm, J in panah_jaring(.20) if nm != "mata_panah"]
def busur():
    yn, zn = BUSUR["nok"]; Y = [.050, .085, .135, .200, .290, .370, .430, .462, .500, .530]; Zq = [.004, .012, .010, -.012, -.050, -.088, -.110, -.112, -.096, -.066]; D = []; H = []
    for s in (-1, 1):
        D.append(helai([(0, s * y, z) for y, z in zip(Y, Zq)], [.0100, .0100, .0092, .0085, .0078, .0070, .0062, .0056, .0050, .0010], [.0120, .0150, .0135, .0118, .0100, .0085, .0070, .0062, .0052, .0012], lambda _: A(0, 0, 1), 34, 10, .75))
        for q0, q1, q2, lb in (((.058, -.006), (.094, -.020), (.128, -.044), .0085), ((.060, .012), (.098, .032), (.140, .038), .0085)): H.append(helai([(0, s * q0[0], q0[1]), (0, s * q1[0], q1[1]), (0, s * q2[0], q2[1])], [.0085, .0068, .0006], [lb, lb * .8, .0006], lambda _: A(0, 0, 1), 11, 8, .8))
        H.append((lambda J: J)(putar_jaring([(.006, s * .046 - .006), (.0170, s * .046 - .005), (.0182, s * .046), (.0170, s * .046 + .005), (.006, s * .046 + .006)], (0, 0, 0), 18)))
    gg = (lambda J: (J[0] * A(.88, 1, 1.10), J[1], J[2]))(pipa([(0, y, 0) for y in np.linspace(-.050, .050, 11)], [.0132 + .0016 * cos(y * 40) for y in np.linspace(-.050, .050, 11)], 11, 14, halus=False, acuan=lambda _: Z_)); busur_panah([("gagang_busur", gg, "gagang_busur"), ("hias_busur", gabung(*H), "perak")], [("dahan_busur", D[0], "dahan_busur"), ("dahan_busur", D[1], "dahan_busur")], "tali_busur")

# ================================================================= warna
def warna():
    lukis.acak(149)
    def tanda(K): t = np.radians(np.linspace(-42, 222, 24)); c = (0, 1.3865); r = .0088; K.bidang([(c[0] + cos(q) * r * -1, c[1] - sin(q) * r) for q in t] + [(c[0] + cos(q) * r * .74 * -1, c[1] + .0030 - sin(q) * r * .74) for q in t[::-1]], "#8d86a6", .85, False)
    wajah(kulit=KULIT, iris="#6f68b0", iris_bawah="#cbc3f2", mata="anggun", bentuk="hati", pola=None, sorot="ganda", iris_besar=1.08, tinggi_mata=.93, alis="#7d7592", alis_gaya="lembut", alis_tebal=1.15, hidung="mancung", mulut="senyum", rona_pipi=.20, garis_mata="#3a3550", tanda=tanda)
    warna_rambut("#cfcbdc", ujung="#bcb6d4", y_ujung=1.02, lembut=.10, kilau="#fbfaff", y_bawah=.86, sorot="#dcd9e6", serat=.45)
    cat_polos(perak="#999cab", besi="#7a7c88", sol="#6b6e80", hak="#4e5061", kain_gelap="#23263a", selendang_polos="#cfcfdc", tali_busur="#8f90a4", kulit_cokelat="#54392f", bintang_biru="#8fa9d6", batang_panah="#7c7e8b", mata_panah="#a7aab8", kain_bulan_dalam="#d5d6e6"); bahan("licin", "perak", "pelat_bot", "pelindung", "tabung_panah", "dahan_busur", "gelang_perak", "bintang_biru", "bot"); bahan("tipis", "kain_bulan"); g = g_; NV = rgb("#343a58"); NT = rgb("#1b2036"); PK = rgb("#a0a3b4"); PT = rgb("#5d6178"); DD, SU, PN = LK.dada(), LK.sudut(), LK.panel()
    def tepi(c, d, w=.0095): c = np.where((d < w)[:, None], PK, c); return lerp(c, PT, .8 * g(d - w - .0003, .0010))
    def gaun_c(P, N, b):
        x, y, z = P.T; dp = N[:, 2] > -.1; c = np.where(dp[:, None], DD.contoh(x, y), NV); c = lerp(c, NT, .8 * g(x, .0010) * (z < 0)); dh, pj = kulit_rata(KULIT); ax = np.abs(x); kb = np.maximum(1.066 - y, ax - 1.05 * np.clip(1.134 - y, 0, 1)) * (z > 0) + 9 * (z <= 0); m = kb < 0; c = np.where(((kb >= 0) & (kb < .0048))[:, None], PK, c); c = lerp(c, PT, .8 * g(kb - .0052, .0010)); c = np.where(m[:, None], dh * (1 - .10 * sst(kb, -.010, 0))[:, None], c); return c, np.where(m[:, None], pj, 0)
    def kerah_c(P, N, b): u, v = b["uvp"].T; v = v % 2; hw, hh = b["uk"]; d = np.minimum(v * hh, (1 + u * -b["sisi"] * -1) * hw if b["sisi"] < 0 else (1 + u) * hw); c = np.tile(NV * 1.05, (len(P), 1)) * (1.06 - .16 * v)[:, None]; return tepi(c, d, .0052)
    def sel(P, N, b): x, y, z = P.T; th = np.arctan2(x, z); f = np.sin(y * 170 + 2.6 * np.sin(th * 2 + 1) + 1.2 * np.sin(th * 5)); c = np.tile(rgb("#858cb2"), (len(P), 1)); c = lerp(c, rgb("#636a90"), .55 * sst(f, .3, .9)); return lerp(c, rgb("#a0a6c8"), .45 * sst(-f, .5, .95))
    def sab(P, N, b): t, v = b["uvp"].T; th = t * TAU; c = np.tile(rgb("#3b4366"), (len(P), 1)) * (1.05 - .10 * v)[:, None]; k = ((th / .30) % 1 - .5) * .30 * .118; y = v * .018; r = np.hypot(k, y); r2 = np.hypot(k - .0030, y); bl_ = (r < .0074) & (r2 > .0060); c = np.where((bl_ & (np.abs(((th + math.pi) % TAU) - math.pi) > .24))[:, None], PK, c); c = np.where((np.abs(v) > .84)[:, None], rgb("#6b749e"), c); return lerp(c, NT, .8 * g(np.abs(v) - .82, .05))
    def jub(P, N, b):
        u, v = b["uvp"].T; dlm = v > 1.5; v = v % 2; uu = 1 - u if b["balik"] else u; uu = uu if b["sd"] * 0 == 0 else uu; h = np.interp(uu, np.linspace(0, 1, 300), [hem(q) for q in np.linspace(0, 1, 300)]); y = P[:, 1]; dh = (1 - v) * (.868 - h); lebar = np.interp(y, [.24, .50, .87], [.60, .54, .31]); d0, d1 = uu * lebar, (1 - uu) * lebar + 9 * (y > .515); c = np.tile(NV, (len(P), 1)); f = np.sin(uu * 30 + 1.6 * np.sin(v * 4 + uu * 7)); c = lerp(c, NT * 1.25, .5 * sst(f, .4, .95) * sst(v, .05, .4)); c = lerp(c, NV * 1.28, .4 * sst(-f, .55, .95))
        for d in (uu * lebar, (1 - uu) * lebar): m = SU.contoh(np.clip(d - .006, 0, .149), np.clip(dh - .006, 0, .199))[:, 0] * (d < .150) * (dh < .200); c = lerp(c, PK * .92, .95 * m)
        c = tepi(c, np.minimum(dh * .92, np.minimum(d0, d1)), .0110); dd = np.tile(rgb("#4a5a84"), (len(P), 1)) * (1 + .08 * np.sin(uu * 34))[:, None]; dd = tepi(dd, np.minimum(dh * .92, np.minimum(d0, d1)), .0080); return np.where(dlm[:, None], dd, c)
    def pan(P, N, b):
        u, v = b["uvp"].T; dlm = v > 1.5; v = v % 2; x = P[:, 0]; h = .528 + .058 * np.abs(2 * u - 1); y = .868 - (.868 - h) * v; lb = np.interp(y, [.53, .87], [.082, .062]); d = np.minimum((1 - np.abs(2 * u - 1)) * lb, (y - h) * .80); c = np.tile(NV * 1.04, (len(P), 1)) * (1 + .05 * np.sin(u * 14))[:, None]; m = PN.contoh((2 * u - 1) * lb * 1.02, np.clip(y - .528, 0, .359))[:, 0]; c = lerp(c, PK * .92, .95 * m); c = tepi(c, d, .0085); return np.where(dlm[:, None], rgb("#4a5a84"), c)
    def sld(P, N, b): u, v = b["uvp"].T; v = v % 2; f = np.sin(v * 26 + 5 * np.sin(u * 14) + u * 6); c = np.tile(rgb("#cccdd9"), (len(P), 1)); c = lerp(c, rgb("#a2a4bd"), .55 * sst(f, .35, .95)); c = lerp(c, rgb("#dcdce6"), .5 * sst(-f, .4, .95)); return lerp(c, rgb("#8f91ad"), .7 * g(np.minimum(v, 1 - v) - .035, .008))
    def tps(P, N, b): u, v = b["uvp"].T; v = v % 2; f = np.sin(u * 22 + 1.5 * np.sin(v * 5)); c = np.tile(rgb("#d4d7ea"), (len(P), 1)); c = lerp(c, rgb("#b3b9d8"), .5 * sst(f, .3, .95)); q = np.sin(P @ A(910, 1330, 700)) * np.sin(P @ A(-1210, 830, 990)); return lerp(c, rgb("#ffffff"), .9 * (q > .955) * sst(v, .3, .9))
    def ket(P, N, b): x, y, z = P.T; u = np.abs(x) - LP; c = np.tile(rgb("#8f95bd"), (len(P), 1)); a = np.arctan2(u, z); f = np.sin(70 * y + 3 * a) * np.exp(-((y - .385) / .035) ** 2); c = lerp(c, rgb("#6d739f"), .45 * sst(f, .3, .9)); c = lerp(c, rgb("#a9aed0"), .5 * np.exp(-((a - .1) / .5) ** 2) * (z > 0)); return lerp(c, rgb("#6d739f"), .55 * g(np.abs(a) - 1.62, .02))
    def ikp(P, N, b): t, v = b["uvp"].T; k = np.abs(((t * 22) % 1) - .5) * 2; c = np.tile(rgb("#8a8d9e"), (len(P), 1)); c = lerp(c, rgb("#5d6076"), .8 * g(np.abs(v) * .9 - k, .16)); return lerp(c, rgb("#5d6076"), .8 * g(np.abs(v) - .86, .06))
    def bot_(P, N, b): x, y, z = P.T; sd = sd_kaki(P); u = (x - sd * LP) * sd; c = ramp(np.clip(y / .33, 0, 1), [(0, "#6b6e80"), (.4, "#777a8c"), (1, "#7f8294")]); tm = z - .062 - .10 * np.clip(.055 - y, 0, 1) + 9 * u * u; c = np.where((tm > 0)[:, None], c * 1.16, c); c = lerp(c, rgb("#444758"), .85 * g(tm, .0013) * (y < .10)); c = lerp(c, rgb("#444758"), .7 * g(np.abs(u) - .0005, .0011) * (z > 0) * (y > .062) * (tm < 0)); return lerp(c, rgb("#444758"), .8 * g(u, .0011) * (z < -.01))
    def pbot(c, u, v, X_, Y_, d): V_ = np.abs(np.abs(X_) * 1.9 - (.052 - Y_ * .62)); m = np.clip(1.5 - V_ / .0024, 0, 1) * (Y_ < .080) * (Y_ > .012); c = lerp(c, rgb("#4d5064"), .8 * m); dm = np.abs(np.abs(X_) * 1.5 + np.abs(Y_ - .098) * .75 - .0125); c = lerp(c, rgb("#4d5064"), .8 * np.clip(1.5 - dm / .0014, 0, 1)); c = lerp(c, rgb("#a9acba"), .55 * np.exp(-(X_ / .0045) ** 2) * (Y_ > .115)); return lerp(c, rgb("#4d5064"), .7 * g(np.abs(X_) - .0105, .0011) * (Y_ > .115))
    def ukir(c, u, v, X_, Y_, d): q = Y_ / .164; gl = np.minimum(np.abs(X_ - .014 * np.sin(q * 9) * (1 - .3 * q)), np.abs(X_ + .014 * np.sin(q * 9) * (1 - .3 * q))); c = lerp(c, rgb("#4f5266"), .75 * np.clip(1.5 - gl / .0013, 0, 1) * (d > .008)); return lerp(c, rgb("#b0b3c0"), .35 * np.exp(-((X_ - .012) / .010) ** 2))
    def tbg(P, N, b): q = lokal_(b, P); a = np.arctan2(q[:, 0], q[:, 2]); y = q[:, 1]; L_ = float(np.linalg.norm(QA - QB)); c = np.tile(rgb("#838695"), (len(P), 1)) * (1.02 + .14 * np.cos(a * 2 + .6))[:, None]; X_, Y_ = a * .038, y - L_ * .56; r = np.hypot(X_, Y_); r2 = np.hypot(X_ + .012, Y_ - .010); m = (r < .036) & (r2 > .030); c = np.where(m[:, None], rgb("#a9acba"), c); c = lerp(c, rgb("#51546a"), .85 * np.clip(1.5 - np.abs(r - .036) / .0013, 0, 1) * (r2 > .030) + .85 * np.clip(1.5 - np.abs(r2 - .030) / .0013, 0, 1) * (r < .036)); w1 = np.abs(X_ - .016 * np.sin(y * 62)); c = lerp(c, rgb("#51546a"), .7 * np.clip(1.5 - w1 / .0012, 0, 1) * ((y > L_ * .80) | (y < L_ * .28)) * (y > .04) * (y < L_ - .065) * 1.0); ins = np.linalg.norm(q[:, [0, 2]], axis=1) < .0378; return np.where((ins & (y > L_ - .045))[:, None], rgb("#2c2e3c"), c)
    def dhn(P, N, b): q = lokal_(b, P); y = np.abs(q[:, 1]); n = N @ b["lokal"][0]; c = np.tile(rgb("#8b8fa3"), (len(P), 1)); zc = np.interp(y, [.050, .085, .135, .200, .290, .370, .430, .462, .500, .530], [.004, .012, .010, -.012, -.050, -.088, -.110, -.112, -.096, -.066]); s = q[:, 2] - zc; sm = np.abs(n[:, 0]) > .5; c = np.where((sm & (np.abs(s - .001) < .0042) & (y > .10) & (y < .42))[:, None], rgb("#5f7096"), c); c = lerp(c, rgb("#4f5266"), .8 * np.clip(1.4 - np.abs(np.abs(s - .001) - .0044) / .0011, 0, 1) * sm * (y > .10) * (y < .42)); return lerp(c, rgb("#b9bcc9"), .4 * sst(n[:, 2], .4, .9))
    def glg(P, N, b): q = P - SENDI["kiri"][0]; s = q @ ARAH["kiri"]; a = np.arctan2(q[:, 2], q @ NORM["kiri"]); c = np.tile(rgb("#848795"), (len(P), 1)); k = np.abs(((a / TAU * 13) % 1) - .5) * 2; m = np.abs((s - .162) / .012) + k * .9; c = lerp(c, rgb("#51546a"), .8 * g(m - .72, .12)); return lerp(c, rgb("#51546a"), .8 * g(np.abs(s - .162) - .0092, .0010))
    BL = lambda P, N, b: np.tile(rgb("#b9bfd2"), (len(P), 1)) * (1 + .10 * np.sin(P @ A(700, 500, 900)))[:, None]
    for n, f in dict(gaun=gaun_c, kerah=kerah_c, selempang=sel, sabuk_biru=sab, kulit_abu=cat_kulit("#5a5c68", "#33343f"), jubah=jub, panel_depan=pan, selendang=sld, kain_bulan=tps, ketat=ket, ikat_paha=ikp, bot=bot_, pelat_bot=cat_pelat("#7d8092", "#a0a3b2", None, .0050, .45, pbot), pelindung=cat_pelat("#838696", "#a6a9b7", None, .0050, .45, ukir), tabung_panah=tbg, dahan_busur=dhn, gelang_perak=glg, gagang_busur=cat_lilit("#36436f", "#1a2140", .0085), bulu_panah=BL, tangan=cat_tangan(KULIT, .44, "#23263a")).items(): cat_fungsi(n, f)

def bentuk():
    warna(); kulit(); rambut_selene(); gaun(); pinggang_(); rok_(); selendang(); jubah_tipis(); kaki_(); lengan_(); tangan(warna="tangan"); tempat_panah(); busur()

try: from jurus import gerak, EFEK_SENDIRI
except ImportError:
    def gerak(): from gerak_busur import siap_busur, jinjing; siap_busur((QA + QN * .10 - (QA + QB) / 2, QN)); klip_siap("Diam", "Jalan"); jinjing("Diam", "Jalan")
