# Rei - pahlawan angin: rambut toska berantakan, kacamata pilot di dahi, baju tempur biru tua-putih berlis jingga, tali dada berkantong, turbin di bahu dan betis, sarung lengan bersirip, ransel jet. Dibuat dari gambar turnaround (depan, samping, belakang).
from baju_tempur import *
NAMA = "Rei"; VERSI = "1.1"
UKURAN = dict(tinggi=1.68, kepala=.880, kaki=1.15, badan=1.03, lengan=1.08, bahu=1.05, pinggul=1.03)
EFEK = dict(utama="#7fe3e6", terang="#eaffff", kedua="#ffb25a", percik="#c8fbff", inti="#ffffff")
KULIT = "#f7d3b8"; rad = math.radians

# ================================================================= rambut toska berantakan, kacamata pilot, alat dengar
def rambut_rei():
    rambut_dasar((28, 22, 0, -20, -42, -50)); g = np.random.default_rng(52)
    for az in np.linspace(84, 276, 15): k = g.uniform(-1, 1, 3); duri(az + 3 * k[0], 22, -30 + 4 * k[1], .056 + .010 * k[2], -.50, .86, .30 * k[0], 0, -.003, .46)
    for az in np.linspace(78, 282, 13): k = g.uniform(-1, 1, 3); duri(az + 4 * k[0], 44, -10 + 4 * k[1], .064 + .010 * k[2], -.22, .92, .35 * k[1], 0, .001, .56)
    rambut_landak(34, lambda az, el: .108 + .020 * max(0, sin(rad(el))), .0375, .40, (.10, 0, -.30), .16, (176, 60), ((0, 56), (40, 48), (70, 26), (100, 12), (180, 6)), 19, .26, ruas=15)
    for P_, w in (([bl(-20, 84, .006), (-.022, 1.516, .004), (-.040, 1.548, .000), (-.058, 1.582, -.016), (-.054, 1.606, -.034)], .0170), ([bl(40, 80, .006), (.034, 1.512, .000), (.050, 1.538, -.010), (.052, 1.562, -.030)], .0140), ([bl(-70, 74, .006), (-.062, 1.500, .000), (-.086, 1.520, -.012), (-.112, 1.528, -.034)], .0145)): rambut("jambul", P_, [.010, w, w * .9, w * .55, .0005][:len(P_)] if len(P_) == 5 else [.010, w, w * .7, .0005], [.008, w * .75, w * .6, w * .4, .0005][:len(P_)] if len(P_) == 5 else [.008, w * .7, w * .5, .0005], 16, bobot_=kep, acuan=lambda p: A(.15, 1, .35))
    poni_runcing([(-64, -74, -.1050, 1.262, .0155, -.012, .002), (-53, -62, -.0970, 1.312, .0175, -.016, .005), (-41, -48, -.0780, 1.340, .0180, -.016, .001), (-28, -33, -.0540, 1.352, .0180, -.016, .005), (-15, -18, -.0300, 1.340, .0180, -.012, .001), (-2, -2, -.0040, 1.354, .0170, .010, .005), (11, 14, .0230, 1.336, .0185, .014, .001), (25, 31, .0520, 1.350, .0180, .016, .005), (39, 47, .0770, 1.336, .0180, .016, .001), (52, 62, .0960, 1.306, .0170, .014, .005), (64, 75, .1050, 1.258, .0150, .010, .002)], pusat=-6, pilin=.70, tipis=.9)
def kacamata():
    for sd in (-1, 1):
        o = nrm(A(sd * .30, .52, 1)); c = A(sd * .0425, 1.4270, .1290); R = np.stack([nrm(np.cross(A(0, 1, 0), o)), nrm(np.cross(o, np.cross(A(0, 1, 0), o))), o], 1); th = np.linspace(0, TAU, 40, endpoint=False); q = np.stack([np.sign(np.cos(th)) * np.abs(np.cos(th)) ** .82 * .0385, np.sign(np.sin(th)) * np.abs(np.sin(th)) ** .82 * .0300, 0 * th], 1); rg = c + q @ R.T
        for off, r_, w_ in ((.0080, .0056, "bingkai"), (.0000, .0070, "bingkai"), (-.0090, .0080, "bingkai")): jaring("kacamata", pipa(rg + o * off, r_, 40, 8, acuan=lambda _, o=o: o, tutup=True, halus=False), "kepala", w_, garis=.0011 if off > 0 else 0)
        n = 8; V = [c + o * .0110] + [c + (q[j] * k) @ R.T + o * (.0110 - .0035 * k ** 2) for k in np.linspace(1 / n, .97, n) for j in range(40)]; T = [(0, 1 + j, 1 + (j + 1) % 40) for j in range(40)] + [t for i in range(n - 1) for j in range(40) for a, b, d, e in [(1 + i * 40 + j, 1 + i * 40 + (j + 1) % 40, 1 + (i + 1) * 40 + j, 1 + (i + 1) * 40 + (j + 1) % 40)] for t in ((a, d, b), (b, d, e))]; jaring("lensa", (np.array(V), np.array(T), np.zeros((len(V), 2))), "kepala", "lensa", garis=0, lokal=(R, c), rapat=1.6)
        balok(c + R @ A(sd * .0400, -.002, -.010), R @ ry(sd * 24), (.0085, .0120, .0055), "kepala", "bingkai", .003, "kacamata", 240)
        E = [(az, np.interp(az, [30, 48, 70, 96, 122], [24, 20, 10, -6, -14])) for az in np.linspace(32, 122, 22)]; P_ = [bl(sd * a, e, .0320 - .024 * float(sst(a, 84, 108))) for a, e in E]; jaring("tali_kacamata", helai(P_, [.0105] * 22, [.0036] * 22, luar, 34, 7, .0), "kepala", "tali_kacamata", garis=.0011)
        jaring("alat_dengar", gabung(elip_jaring(A(sd * .1190, 1.2960, .0040), (.0080, .0130, .0110), None, 8, 12), pipa([(sd * .121, 1.288, .008), (sd * .118, 1.272, .022), (sd * .112, 1.262, .036)], [.0040, .0034, .0030], 10, 7)), "kepala", "bingkai", garis=.0009)
    jaring("kacamata", pipa([(-.0130, 1.4290, .1400), (0, 1.4310, .1440), (.0130, 1.4290, .1400)], .0062, 8, 8), "kepala", "bingkai", garis=.0010)

# ================================================================= baju tempur, kerah, tali dada berkantong
FB = dada_(True, .0022); OB = [(1.00, .118, .106, .012), (.955, .1185, .1070, .011), (.905, .1165, .1050, .009), (.862, .1215, .1080, .007), (.82, .1290, .1140, .006), (.76, .1320, .1150, .004)]; FO = kerucut(OB)
def baju():
    atasan("baju", perempuan=True, longgar=.0022, lengan=.375, r0=.0465, r1=.0345, leher="bulat", y_bawah=.836, y_leher=1.158); TK.B[-1]["nama"] = "baju"; TK.B[-1]["rapat"] = 1.9; celana_ketat("celana", .290, .0016, pinggul_=(.121, .132, .127), paha=.0670)
    WK = lambda k: (lambda V: campur(BADAN(V), satu(len(V), "kepala"), k * sst(V[:, 1], 1.14, 1.20))); lh = lambda u, v: (lambda t2, a: (A(a * sin(t2), 1.194 - .056 * v - .016 * max(0, 1 - abs(t2) / .32) * (1 - v), -.008 + a * 1.05 * cos(t2)), nrm(A(sin(t2), .1, cos(t2)))))(math.pi * u, .0485 + .0050 * v); papan("kerah_dalam", lh, 45, 7, .0040, WK(.22), "kerah_dalam", 60, garis=.0010, uk=(.15, .056), rapat=1.2)
    def kr(u, v): t2 = math.pi + u * (math.pi - .34 - .30 * (1 - v)); bk = .5 - .5 * cos(t2); y = (1.222 + .006 * bk) * (1 - v) + (1.118 + .030 * bk) * v; a = .0860 - .0120 * v + .012 * (1 - bk) * (1 - v); return A(a * 1.03 * sin(t2), y, -.010 + a * .98 * cos(t2) + .016 * (1 - bk) * v), nrm(A(sin(t2), .15, cos(t2)))
    papan("kerah", kr, 49, 10, .0065, WK(.10), "kerah", 60, uk=(.225, .096), garis=.0015, rapat=1.8)
    zf = lambda y, g=0: A(0, y, permukaan_z(FB, 0, y) + g); jaring("ritsleting", pipa([zf(y, .0006) for y in np.linspace(1.085, .880, 22)], .0018, 24, 6, halus=False, pipih=.6), BADAN, "logam_tua", garis=.0006)
def tali_():
    F1 = lambda x, y, g=.003: (x, y, permukaan_z(FB, x, y) + g); bk = lambda x, y: (x, y, -.13)
    for sd in (-1, 1):
        tali_jalur("tali_dada", FB, [F1(sd * .086, 1.092), (sd * .088, 1.130, .054), (sd * .089, 1.156, .014), (sd * .088, 1.152, -.040), (sd * .080, 1.128, -.082), bk(sd * .066, 1.092)], .0270, .0050, "kulit", BADAN, g=.0014, n=36, rapat=1.4, tempel=True); tali_jalur("tali_dada", FB, [F1(sd * .086, 1.116), F1(sd * .100, 1.076), F1(sd * .112, 1.034), (sd * .126, 1.000, .040), (sd * .130, .992, -.010), (sd * .110, .996, -.070), bk(sd * .070, 1.010)], .0230, .0046, "kulit", BADAN, g=.0020, n=40, rapat=1.4, tempel=True)
        p = A(*F1(sd * .088, 1.104, .0105)); jaring("gesper", gesper_(p, tegak_(A(sd * .45, .25, 1)), .0150, .0165, .0028), BADAN, "logam", 50, garis=.0009)
    tali_jalur("tali_dada", FB, [F1(x, 1.106 - .004 * cos(x * 18)) for x in np.linspace(-.088, .088, 9)], .0220, .0046, "kulit", BADAN, g=.0030, n=40, rapat=1.4, tempel=True)
    for x in (-.034, .030): p = A(*F1(x, 1.104, .0085)); balok(p, tegak_(A(x * 3, .1, 1)), (.0052, .0140, .0026), BADAN, "kulit_tua", .002, "simpai", 200)
    yd = .975; lilit("tali_dada", FB, lambda t: yd, .0260, .0012, .0052, "kulit", WP, 76, rapat=1.4); p, o = titik_lilit(FB, 0, yd, .0085); klip_plastik(p, o, (.0180, .0150, .0050), WP); sabuk_kantong(FB, lambda t: yd, [(.62, -.004, (.0165, .0230, .0110)), (.95, -.004, (.0150, .0225, .0105)), (-.62, -.004, (.0165, .0230, .0110)), (-.95, -.004, (.0150, .0225, .0105))], WP, g=.0080)
def sabuk_():
    Y1 = lambda t: .853; lilit("sabuk", FO, Y1, .0400, .0040, .0060, "kulit", WP, 80, rapat=1.5); p, o = titik_lilit(FO, 0, .853, .0145); klip_plastik(p, o, (.0250, .0200, .0056), WP)
    for t in (-.42, .42, 2.45, -2.45): p, o = titik_lilit(FO, t, Y1(t), .0110); balok(p, tegak_(o), (.0060, .0230, .0028), WP, "kulit_tua", .002, "simpai", 240)
    sabuk_kantong(FO, Y1, [(.98, -.008, (.0230, .0330, .0150)), (-1.05, -.008, (.0225, .0310, .0145)), (math.pi, -.004, (.0350, .0255, .0145)), (math.pi - .86, -.006, (.0200, .0290, .0140)), (math.pi + .86, -.006, (.0200, .0290, .0140))], WP, g=.0120)

# ================================================================= turbin bahu, ransel jet, sarung lengan bersirip
JT = dict(ring="jingga", dalam_="jingga_dalam", bilah="bilah", pusat="logam")
def bahu():
    for n, sd in SISI:
        BK, DK, OK_ = SENDI[n][0], ARAH[n], NORM[n]; t = tulang(f"zirah_bahu_{n}", f"bahu_{n}", BK); TK.KAKU.add(t); W = lambda V, n=n, t=t, BK=BK, DK=DK: campur(satu(len(V), t), satu(len(V), f"lengan_atas_{n}"), .60 * sst((V - BK) @ DK, .02, .12)); FBH = FB.atau(kapsul(BK, BK + DK * .14, .0480, .0460), .012)
        def cap(u, v, sd=sd, BK=BK, DK=DK, OK_=OK_, FBH=FBH): k = abs(u); a = u * 1.24; q = OK_ * cos(a) + Z_ * sin(a); s = (.098 - .026 * k ** 2) * v - .010; e = BK + DK * s + q * (.0640 + .0030 * v ** 2 - .002 * k); pk = A(sd * (.110 + .004 * k), 1.150 - .034 * k ** 1.8, .058 * u - .004); h_ = float(sst(v, 0, .50)); p = keluarkan(pk * (1 - h_) + e * h_, FBH, .0085); return p, nrm(q * (.4 + .6 * v) + A(0, 1 - v, .2 * u))
        papan("pelat_bahu", cap, 21, 12, .0080, W, "baja_terang", 60, garis=.0016, uk=(.074, .100), rapat=1.6); paku_di(cap, [(-.74, .62), (.74, .62)], W, tebal=.0060, r=.0042); p, o = cap(0, .50); o = nrm(o * A(1, .55, 1) + A(sd * .25, 0, 0)); jaring("dudukan", putar_jaring([(.022, -.014), (.0380, -.012), (.0370, .002), (.0330, .008), (.022, .008)], p + o * .004, 28, arah(o)), W, "baja_terang", 45, garis=.0013); turbin(p + o * .0130, o, .0290, t, putar=f"turbin_bahu_{n}", nama="turbin_bahu", n=11, **JT)
def ransel():
    zb = float(titik_lilit(FB, math.pi, 1.055, .0)[0][2]); C = A(0, 1.060, zb - .0060); Wb = BADAN; balok(C + A(0, -.002, -.010), ry(180), (.0500, .0520, .0220), Wb, "logam_tua", .008, "ransel_dalam", 700)
    def bd(u, v): k = abs(u); w_ = np.interp(v, [0, .18, .62, 1], [.046, .064, .058, .030]); y = .062 - .128 * v; z = .030 - .010 * k ** 3 + .010 * math.sin(math.pi * min(1, v * 1.1)) - (.012 * max(0, .16 - v) / .16) ; return C + A(-u * w_, y, -z), nrm(A(-u * .55, .35 * (1 - 2 * v), -1))
    papan("ransel", bd, 21, 15, .0340, Wb, "ransel", 45, uk=(.060, .128), garis=.0018, rapat=2.0)
    for sd in (-1, 1):
        o = nrm(A(sd * .42, -.62, -.80)); p = C + A(sd * .0370, -.034, -.0330); R = arah(o); jaring("nosel", putar_jaring([(.012, -.020), (.0250, -.018), (.0260, .010), (.0282, .012), (.0290, .034), (.0282, .038), (.0235, .038), (.0230, .012)], p, 28, R), Wb, "baja_terang", 45, garis=.0015); turbin(p + o * .0300, o, .0212, "badan", putar="turbin_ransel_" + ("kanan" if sd < 0 else "kiri"), nama="turbin_ransel", n=9, **{**JT, "ring": "jingga"}); balok(C + A(sd * .0465, .008, -.0350), ry(180 + sd * -26) @ rz(sd * 20), (.0120, .0085, .0040), Wb, "lubang_udara", .003, "lubang_udara", 240)
        for y, dx in ((.040, .052), (-.050, .048)): balok(C + A(sd * dx, y, .004), ry(180) @ rz(-sd * 30 * np.sign(y)), (.0110, .0150, .0080), Wb, "kulit", .003, "simpai", 240)
def sarung():
    for n, sd in SISI:
        w = kaku(n); d = ARAH[n]; selubung_lengan("cincin_siku", n, [(.222, .0480, .0475), (.228, .0515, .0505), (.254, .0505, .0495), (.262, .0470, .0460)], "baja_terang", 3.2, rapat=1.4); selubung_lengan("cincin_tangan", n, [(.346, .0420, .0430), (.352, .0455, .0465), (.374, .0445, .0455), (.382, .0405, .0415)], "baja_terang", 3.2, rapat=1.4)
        def rk(u, v, n=n): k = abs(2 * v - 1); a = .05 + u * (.92 - .20 * (1 - k)); return di_lengan(n, .204 + .176 * v, a, .0555 - .0080 * v + .0050 * (1 - u * u) * (1 - .4 * v))
        papan("rangka_lengan", rk, 17, 15, .0085, w, "rangka_sirip", 60, uk=(.048, .176), garis=.0016, rapat=2.0); paku_di(rk, [(-.70, .12), (.70, .12), (-.70, .90), (.70, .90)], w, tebal=.0060, r=.0040)
        for s, l_, h_ in ((.236, .104, .0190), (.276, .092, .0175), (.314, .074, .0155)):
            p, o = di_lengan(n, s, -.62, .0540); e = nrm(-d * .80 + o * .62); sm = nrm(np.cross(e, np.cross(o, d))); q = nrm(o - e * (o @ e)); f = lambda u, v, p=p, e=e, q=q, l_=l_, h_=h_: (p + e * (l_ * v - .012) + q * (u * h_ * (1 - .30 * v) - .004 + .010 * v * (u > 0) * 0) + e * (u * h_ * .9 * v), np.cross(e, q)); papan("sirip", f, 7, 9, .0052, w, "sirip", 40, uk=(h_, l_), garis=.0013, rapat=1.3)
        def sk(u, v, n=n): s = .170 + .056 * v; k = 1 - .42 * abs(2 * v - 1); return di_lengan(n, s, -1.35 + u * .46 * k, .0440 + .0060 * (1 - u * u) * (1 - (2 * v - 1) ** 2))
        papan("siku", sk, 11, 9, .0060, lambda V, n=n: campur(satu(len(V), f"lengan_atas_{n}"), satu(len(V), f"lengan_bawah_{n}"), np.full(len(V), .45)), "baja_terang", 45, uk=(.020, .056), garis=.0013, rapat=1.3); pelat_tangan(n, "baja_terang", .036, .70, .20); buku_jari(n, "logam", (.0054, .0048, .0044), .058, .0178, .0112)

# ================================================================= lutut, bot berturbin
KK = {sd: bentuk_kaki(sd).tebal(.0028) for sd in (-1, 1)}
def kaki_():
    sepatu(.300, "bot", "sol", None, longgar=.0055)
    for n, sd in SISI:
        f = bentuk_bot(sd, .300, .0055); w = lambda V, sd=sd: w_kaki(V, sd); pelat_lutut(n, sd, KK[sd], "baja_terang", "kain_lutut", .428, (.70, .054), .0070, .0110, .0085, .36, .050, "logam_tua"); B = f"betis_{n}"; C0 = lambda y, sd=sd: A(sd * LP + .001, float(np.clip(y, .15, .30)), -.007); lr = lambda y, a, g, f=f: (lambda C, d: (C * A(1, 0, 1) + A(0, y, 0) + d * (cari_luar(f, C, d) + g), d))(C0(y), A(sin(a), 0, cos(a)))
        def ct(u, v): a = u * (math.pi - .015); lk = max(0, 1 - abs(a) / .72); top = .346 - .070 * lk ** .9; y = top - (.026 + .020 * lk) * v; p, d = lr(y, a, .0075 + .0030 * (1 - v)); return p, d
        papan("lis_bot", ct, 45, 7, .0058, w, "jingga", 70, uk=(.16, .036), garis=.0015, rapat=1.3)
        def cg(u, v): a = math.pi + u * (2.42 - .30 * v); y = .318 - .216 * v; bg = .0130 * math.exp(-((y - .272) / .040) ** 2); p, d = lr(y, a, .0060 + bg); return p, d
        papan("cangkang_betis", cg, 33, 17, .0075, w, "baja_terang", 60, uk=(.110, .216), garis=.0017, rapat=1.8)
        for nm, a in (("luar", sd * rad(96)), ("blk", math.pi)):
            p, o = lr(.274 if nm == "luar" else .262, a, .0200); o = nrm(o + A(0, .06 if nm == "luar" else -.10, 0)); jaring("dudukan", putar_jaring([(.020, -.018), (.0400, -.016), (.0375, .000), (.0325, .0065), (.020, .0065)], p, 26, arah(o)), w, "baja_terang", 45, garis=.0013); turbin(p + o * .0090, o, .0270, B, putar=f"turbin_{nm}_{n}", nama="turbin_betis", n=11, **JT)
        for s_ in (-1, 1): p, o = lr(.116, s_ * rad(94), .0035); jaring("engsel", putar_jaring([(0, -.004), (.0175, -.004), (.0180, .002), (.0150, .0065), (.0100, .0065), (.0095, .0040), (.0060, .0040), (.0055, .0078), (0, .0082)], p, 20, arah(o)), w, "baja_terang", 45, garis=.0011)
        lilit("manset", f, .150, .0300, .0014, .0056, "manset", w, 26, c=(sd * LP, -.007), dari=(-1.15, 1.15), rapat=1.2); pelat_punggung_kaki(sd, f, -.002, .020, "baja_terang", 74, .0045, .0068); pelat_ujung(sd, f, "baja_terang", .068, 58, 98, .0034, .0054, rapat=1.5); pelat_tumit(sd, f, "baja_terang", .092, 62, .0034, .0052)

# ================================================================= warna
def warna():
    lukis.acak(211); wajah(kulit=KULIT, iris="#b8742c", iris_bawah="#f2cf7e", mata="kucing", bentuk=(.0845, 2.42, .74, 1.2045), pola="cincin", sorot="bulat", alis="#2f7f84", alis_gaya="tegas", alis_tebal=1.15, alis_miring=.34, hidung="kecil", mulut="senyum", rona_pipi=.10, garis_mata="#1c3038", tinggi_mata=1.0)
    warna_rambut("#86cbca", ujung="#6cb6b8", y_ujung=1.28, lembut=.08, kilau="#d0f0ec", y_bawah=1.20, sorot="#98d6d4", serat=.45)
    cat_polos(bingkai="#33415a", tali_kacamata="#3b485e", logam="#8f939c", logam_tua="#555962", bilah="#33363f", jingga_dalam="#a8642a", lubang_udara="#2c3038", kain_lutut="#2f323b"); bahan("licin", "logam", "klip", "baja_terang", "rangka_sirip", "sirip", "ransel", "lensa"); bahan("kilap", "lensa"); g = g_
    NV, NV2, PT, PT2, JG = rgb("#3a4a64"), rgb("#26334a"), rgb("#c8cad3"), rgb("#9a9eb0"), "#bd7a34"; TT = rgb("#141b28"); JR = rgb(JG)
    def garis_j(c, d, w_=.0030): return garis_cat(c, d, w_, JG, "#1a1c26")
    def baju_c(P, N, b):
        x, y, z = P.T; ax = np.abs(x); th = np.arctan2(x, z); at = np.abs(th); dp = N[:, 2] > -.02; f = np.sin(7 * at + 24 * y + 1.5 * np.sin(30 * y)); nv = lipat_kain(np.tile(NV, (len(P), 1)), f, .72, 1.2); pt = lipat_kain(np.tile(PT, (len(P), 1)), f, .84, 1.03, .7); q = np.where(dp, ax, .236 - ax); w_ = np.interp(y, [.80, .90, 1.018, 1.034, 1.060, 1.100, 1.110], [.044, .044, .046, .070, .084, .080, .078]); top = y < 1.098; m = dp & (ax < w_) & top; c = np.where(m[:, None], pt, nv); c = garis_j(c, np.where(dp & top, ax - w_, np.where(dp, 9.0, 9.0)), .0027); c = garis_j(c, np.where(dp & (ax < .080), y - 1.098, 9.0), .0020)
        qs = at; sm = (qs > 1.02) & (qs < 2.20) & (y < .985); c = np.where(sm[:, None], pt, c); c = garis_j(c, np.where(y < .985, (qs - 2.20) * .115, 9.0), .0026); c = lerp(c, TT, .8 * g((qs - 1.02) * .115, .0012) * (y < .985)); c = lerp(c, TT, .6 * g(np.abs(ax) - .0045, .0010) * (z > 0) * (y < 1.09)); c = lerp(c, PT2, .45 * sst(-y, -.955, -.93) * m)
        for n, s, a, j, il in ruas_lengan(P):
            fa = np.sin(a * 4 + s * 44 + 1.4 * np.sin(s * 60)); wn = lipat_kain(np.tile(NV, (len(P), 1)), fa, .72, 1.2); sb = .112 + .018 * np.cos(a * 1.0 - .3) - .012 * np.abs(np.sin(a * 1.5)); m2 = (s < sb) & (s > .02); wn = np.where(m2[:, None], pt, wn); wn = garis_j(wn, s - sb, .0028); c = np.where((il & (s > .012))[:, None], wn, c)
        return c
    def celana_c(P, N, b):
        x, y, z = P.T; u = np.abs(x) - LP; a = np.arctan2(u, z); f = np.sin(5 * a + 16 * y); nv = lipat_kain(np.tile(NV, (len(P), 1)), f, .74, 1.18); pt = lipat_kain(np.tile(PT, (len(P), 1)), f, .84, 1.03, .7); c = nv; am = np.where(a > 0, a, 0); r = .066
        a0 = np.interp(y, [.66, .74, .80, .87], [.66, .60, .50, .40]); a1 = math.pi - np.interp(y, [.66, .74, .80, .87], [.60, .56, .50, .44]); yb = .712 + .030 * (a - 1.57); m = (a > a0) & (a < a1) & (y > yb); c = np.where(m[:, None], pt, c); c = lerp(c, TT, .85 * g(np.where((a > a0) & (a < a1), y - yb, 9.0), .0013)); k = np.abs(a - 1.62); y0, y1 = .575 + .085 * k, .690 + .030 * (a - 1.57); m = (k < .56) & (y > y0) & (y < y1); c = np.where(m[:, None], pt, c); e = np.maximum(np.maximum((k - .56) * r, y0 - y), y - y1); c = lerp(c, TT, .85 * g(e, .0013))
        vd = np.where(y > .664, 0, 1); d0 = np.where(y > .664, (a - a0) * r, 9.0); d1 = np.where(y > .664, (a - a1) * r, 9.0); yd = .664 - .046 * np.clip((.66 - a) / 1.3, 0, 2); dd0 = np.where((a < .66) & (a > -1.2), (y - yd) * .85, 9.0); a2 = np.where(a < 0, a + TAU, a); yd2 = .664 - .046 * np.clip((a2 - 2.54) / 1.3, 0, 2); dd1 = np.where((a2 > 2.54) & (a2 < 4.4), (y - yd2) * .85, 9.0); d = np.stack([d0, d1, dd0, dd1]); d = np.take_along_axis(d, np.argmin(np.abs(d), 0)[None], 0)[0]; c = garis_j(c, np.where(y < .845, d, 9.0), .0030)
        c = lerp(c, TT, .7 * g(x, .0011) * (y > .70)); return np.where((np.abs(y - .425) < .030)[:, None], rgb("#30333c"), c)
    def kerah_c(P, N, b): u, v = b["uvp"].T; v = v % 2; hw, hh = b["uk"]; d = np.minimum((1 - np.abs(u)) * hw, v * hh); c = np.tile(NV, (len(P), 1)) * (1.12 - .22 * v)[:, None]; c = np.where((d < .0070)[:, None], JR, c); return lerp(c, TT, .85 * g(d - .0074, .0011))
    def kerah_d(P, N, b): u, v = b["uvp"].T; v = v % 2; c = np.tile(NV2, (len(P), 1)) * (1.16 - .2 * v)[:, None]; return lerp(c, TT, .7 * g(np.abs(u) * .15 - .0, .0011) + .6 * g(v * .056 - .012, .0009))
    def baja_t(P, N, b): c = cat_baja("#9da1ab", .32, None, .0042)(P, N, b); return c
    def rangka(c, u, v, X_, Y_, d): k = np.maximum(np.abs(X_ - .004) - .0072, np.abs(Y_ - .092) - .0330); c = np.where((k < 0)[:, None], rgb("#4a4e58"), c); m = (k < -.0016) & (np.sin(Y_ * 900) > .1); c = np.where(m[:, None], rgb("#24272f"), c); return lerp(c, rgb("#33363f"), .85 * g(k, .0011))
    def ransel_c(c, u, v, X_, Y_, d):
        c = lerp(c, c * .72, .8 * (np.abs(X_) < .018) * (Y_ > .080)); c = lerp(c, rgb("#4a4e58"), .75 * g(np.abs(X_) - .018 - .16 * np.clip(.078 - Y_, 0, .06), .0012) * (Y_ > .022)); c = lerp(c, rgb("#4a4e58"), .75 * g(Y_ - .024 - .10 * np.abs(X_), .0012)); 
        for x0 in (-.024, .024): k = np.maximum(np.abs((X_ - x0) - .35 * np.sign(x0) * (Y_ - .013)) - .0022, np.abs(Y_ - .013) - .0070); c = np.where((k < 0)[:, None], rgb("#5a5e68"), c)
        return c
    def lensa(P, N, b): R, c0 = b["lokal"]; q = (P - c0) @ R; X_, Y_ = q[:, 0], q[:, 1]; c = ramp(np.clip((Y_ + .026) / .052, 0, 1), [(0, "#3f6f9e"), (.5, "#5e97c4"), (1, "#8fc0de")]); s_ = X_ * .80 - Y_ * .60; c = np.where(((s_ > -.016) & (s_ < -.006))[:, None], rgb("#c4e2f0"), c); c = np.where(((s_ > -.003) & (s_ < .000))[:, None], rgb("#aed4e8"), c); r = np.hypot(X_ / .0385, Y_ / .0300); return lerp(c, rgb("#23364e"), .7 * sst(r, .78, .96))
    def bot_(P, N, b): x, y, z = P.T; sd = sd_kaki(P); u = x - sd * LP; c = lipat_kain(np.tile(NV, (len(P), 1)), np.sin(y * 150 + 30 * z) * np.exp(-((y - .12) / .03) ** 2), .72, 1.2); k = np.maximum(np.abs(u) - .021, np.abs(z - .048) - .012); return lerp(c, TT, .7 * g(k, .0011) * (y < .11))
    def jingga(P, N, b): c = np.tile(JR, (len(P), 1)); return lipat_kain(c, np.sin(P @ A(90, 160, 120)), .82, 1.10, .5)
    for n, f in dict(baju=baju_c, celana=celana_c, kerah=kerah_c, kerah_dalam=kerah_d, baja_terang=baja_t, rangka_sirip=cat_pelat("#9da1ab", None, None, .0048, .46, rangka), sirip=cat_pelat("#a6aab4", None, None, .0034, .40), ransel=cat_pelat("#9da1ab", None, None, .0048, .46, ransel_c), lensa=lensa, bot=bot_, jingga=jingga, sol=cat_sol("#b87430", "#5a3a1c"), manset=cat_kulit("#3a4a64"), kulit=cat_kulit("#5f4c39"), kulit_tua=cat_kulit("#4a3a2b"), kulit_kantong=cat_kulit("#64503b"), klip=cat_klip("#a0a3ac"), tangan=cat_tangan(KULIT, .48, "#33425a")).items(): cat_fungsi(n, f)

def bentuk():
    warna(); kulit(); rambut_rei(); kacamata(); baju(); tali_(); sabuk_(); bahu(); ransel(); sarung(); kaki_(); tangan(warna="tangan")

try: from jurus import gerak, EFEK_SENDIRI
except ImportError:
    def gerak(): klip_siap("Diam", "Jalan")
