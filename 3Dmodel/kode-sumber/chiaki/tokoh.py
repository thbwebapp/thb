# Chiaki - agen siber: bob biru toska miring dengan pelipis cepak berimplan logam, kerah tinggi berlapis toska, jaket pendek setengah badan di sisi kanan, baju tempur nila, tali silang, zirah bahu dan sarung lengan putih berlayar hologram, punggung berzirah beruas, sabuk berkantong, sarung paha, pelindung lutut dan betis, bot. Dibuat dari gambar turnaround (depan, samping, belakang).
from baju_tempur import *
NAMA = "Chiaki"; VERSI = "1.0"
UKURAN = dict(tinggi=1.72, kepala=.800, kaki=1.27, badan=1.05, lengan=1.13, bahu=1.03, pinggul=1.00, tebal=.97)
EFEK = dict(utama="#3fd6de", terang="#e6ffff", kedua="#7f8cff", percik="#a8f4f4", inti="#ffffff")
KULIT = "#f8d8c2"; rad = math.radians

# ================================================================= rambut: belahan di kiri, poni panjang menyapu ke kanan, pelipis kiri cepak berimplan
BLH = 27                                                                   # azimut belahan
def rambut_chiaki():
    rambut_dasar((34, 13, -5, -10, -34, -50)); lukis.acak(83); g = np.random.default_rng(31); c = lambda az, k, y: A(sin(rad(az)) * .1165 * k, y, -.010 + cos(rad(az)) * .124 * k)
    tengkuk(1.232, 12, .96, .008, 23, 122, 262)                            # lapisan bawah menutup tengkuk
    for az, y, k1, w in ((122, 1.276, 1.06, .0185), (138, 1.266, 1.03, .0200), (154, 1.258, 1.00, .0205), (171, 1.252, .98, .0205), (188, 1.252, .98, .0205), (205, 1.258, 1.00, .0205), (221, 1.264, 1.04, .0205), (236, 1.270, 1.12, .0200)): j = g.uniform(-1, 1, 3); y += .007 * j[0]; rambut("rambut_blk", [bl(az, 52, .004), bl(az, 32, .0110), bl(az + 3 * j[1], 10, .0165), bl(az, -8, .0185), c(az, 1.10, y + .024), c(az, k1, y)], [.010, .022, .0275, w * 1.25, w * .85, .0005], [.005, .010, .013, .012, .008, .0005], 20, bobot_=kep)
    # lapisan atas: dari belahan ke kanan, ke belakang, dan ke kiri belakang; panjang helai berselang-seling
    for i, (az, el1, w) in enumerate(((-40, 8, .0235), (-58, 4, .0240), (-76, 2, .0245), (-94, 0, .0245), (-112, 3, .0245), (-130, -3, .0245), (-148, 4, .0245), (-166, -2, .0245), (176, 5, .0245), (158, -2, .0245), (141, 5, .0240), (126, 6, .0225))): j = g.uniform(-1, 1, 3); rambut("rambut_ats", [bl(az * .55 + BLH * .45 if az < 0 else az * .8 + 12, 84, .0145), bl(az + (8 if az < 0 else -4), 70, .0205), bl(az + 3 * j[0], 50, .0235 + .002 * (i % 2)), bl(az + 2 * j[2], 28, .0235 + .002 * (i % 2)), *((bl(az, el1 + 6, .0205), bl(az + 6 * j[1], el1 - 10, .0190)) if abs(az) < 90 else (bl(az, 2, .0225), c(az, 1.15, 1.322), c(az + 5 * j[1], 1.10 + .03 * (i % 2), 1.276 + .012 * (i % 2) + .006 * j[2])))], [.007, .0165, w, w * 1.10] + ([w * .84, .0005] if abs(az) < 90 else [w * 1.08, w * .80, .0005]), [.004, .009, .012, .012] + ([.009, .0005] if abs(az) < 90 else [.012, .009, .0005]), 22, bobot_=kep)
    # ujung mencuat: dua di kanan, dua di kiri belakang
    for az, e0, e1, L_, nk, ss, w in ((-80, 42, 16, .092, .42, -.10, .80), (-90, 22, -8, .080, -.02, .0, .76), (-112, 22, -10, .046, -.30, .0, .72), (116, 40, 12, .074, .16, .10, .76), (124, 20, -8, .056, -.30, .0, .72)): duri(az, e0, e1, L_, nk, w, ss, 0, .005, .62)
    # poni: semua helai berakar di belahan lalu menyapu ke kanan tokoh
    def sapu(P_, w, d=1.0, up=0.0, n=24, W=kep, **x): rambut("poni", [bl(BLH + 10, 80, .012 + up)] + P_, [.007] + w, [.004] + [min(.012, max(.0005, q * .52)) * d for q in w[:-1]] + [.0005], n, bobot_=W, **x)
    z = lambda x, y, o=.010: z_poni(x, y) + o
    t_ = tulang("untai_panjang", "kepala", A(-.097, 1.318, .066), A(.030, -.135, .014), 60, 4.2, .6, 24, batas=("kepala", .0, 1)); Wp = lambda V: campur(kep(V), satu(len(V), t_), sst(-V[:, 1], -1.322, -1.215) * .95)
    sapu([bl(14, 64, .0215), bl(-2, 47, .0240), (-.0220, 1.394, z(-.022, 1.394, .0165)), (-.0290, 1.350, z(-.029, 1.350, .0110)), (-.0140, 1.2910, z(-.014, 1.291, .0085))], [.0150, .0195, .0172, .0110, .0005], up=.004)
    sapu([bl(18, 62, .0185), bl(8, 46, .0200), (.0110, 1.388, z(.011, 1.388, .0120)), (.0030, 1.3360, z(.003, 1.336, .0075))], [.0140, .0170, .0118, .0005])
    sapu([bl(4, 64, .0210), bl(-18, 47, .0240), (-.0500, 1.386, z(-.050, 1.386, .0145)), (-.0510, 1.3300, z(-.051, 1.330, .0105))], [.0150, .0205, .0150, .0005], up=.001)
    sapu([bl(-8, 64, .0220), bl(-32, 47, .0250), (-.0800, 1.380, .0790), (-.0900, 1.344, .0740), (-.0780, 1.3080, .0860), (-.0690, 1.2800, .0900)], [.0155, .0220, .0200, .0140, .0072, .0005], up=.003)
    sapu([bl(-20, 62, .0215), bl(-44, 44, .0240), (-.0980, 1.366, .0600), (-.1030, 1.318, .0580), (-.0950, 1.272, .0700), (-.0800, 1.2240, .0850), (-.0640, 1.1740, .0960)], [.0155, .0225, .0225, .0190, .0160, .0100, .0005], up=.002, n=30, W=Wp)     # helai panjang sampai kerah
    sapu([bl(-34, 60, .0195), bl(-60, 40, .0220), (-.1150, 1.350, .0250), (-.1190, 1.312, .0230), (-.1160, 1.278, .0290), (-.1060, 1.2480, .0380)], [.0150, .0225, .0225, .0190, .0125, .0005], n=26, W=Wp)
    rambut("untai", [bl(-4, 72, .0235), bl(-28, 54, .0285), (-.0740, 1.400, .0950), (-.0900, 1.352, .0860), (-.0870, 1.302, .0880), (-.0770, 1.2540, .0960), (-.0650, 1.2120, .1020)], [.004, .0085, .0100, .0098, .0086, .0060, .0005], [.003, .006, .007, .007, .006, .004, .0005], 28, bobot_=Wp); TK.B[-1].update(warna="untai_toska", tex="kain", uv=None)     # untai toska
    rambut("untai", [(-.1000, 1.300, .0480), (-.0920, 1.262, .0600), (-.0780, 1.2260, .0740), (-.0620, 1.1840, .0870)], [.0110, .0150, .0110, .0005], [.004, .006, .005, .0005], 16, bobot_=Wp); TK.B[-1].update(warna="untai_toska", tex="kain", uv=None)      # lapisan dalam toska
    # sisi kiri: disisir ke belakang, menyisakan pelipis
    for e0, az1, w, y1 in ((68, 62, .0195, 48), (61, 78, .0205, 40), (55, 92, .0205, 33)): rambut("rambut_ats", [bl(BLH + 4, e0 + 8, .010), bl(BLH + 16, e0, .0190), bl(az1 * .72 + 8, (e0 + y1) / 2 + 6, .0235), bl(az1 + 8, y1 + 4, .0225), bl(az1 + 28, y1 - 8, .0215), bl(az1 + 46, y1 - 24, .0180)], [.008, .0165, w, w * 1.02, w * .78, .0005], [.004, .008, .010, .010, .008, .0005], 20, bobot_=kep)
    for P_, w in (([bl(BLH + 3, 62, .010), bl(30, 46, .0130), bl(33, 30, .0125), bl(37, 15, .0090), bl(40, 3, .0060)], (.0110, .0125, .0105, .0068, .0005)), ([bl(BLH + 6, 62, .010), bl(36, 44, .0140), bl(42, 26, .0130), bl(47, 8, .0100), bl(50, -6, .0060)], (.0130, .0150, .0135, .0095, .0005)), ([bl(BLH + 12, 64, .010), bl(50, 44, .0130), bl(57, 27, .0100), bl(62, 10, .0070), bl(64, -2, .0040)], (.0130, .0160, .0140, .0095, .0005))): rambut("rambut_smp", P_, list(w), [.005, .008, .007, .005, .0005], 20, bobot_=kep)
    for az, el, y1, w in ((66, 16, 1.330, .0075), (74, 12, 1.318, .0070)): rambut("rambut_smp", [bl(az - 6, el + 14, .003), bl(az, el, .0045), (sin(rad(az)) * .1140, (1.366 + y1) / 2 + .002, cos(rad(az)) * .118 - .010), (sin(rad(az)) * .1085, y1, cos(rad(az)) * .112 - .008)], [.005, w, w * .8, .0005], [.002, .004, .004, .0005], 12, bobot_=kep)
def implan():
    """tiga jepit logam dan jalur rangkaian di pelipis kiri, anting, colokan di belakang telinga"""
    def jl(Q, w, d, warna="logam_implan", g_s=.0010): jaring("implan", helai([bl(a, e, o) for a, e, o in Q], w, d, luar, 22, 7, .1), "kepala", warna, garis=g_s)
    jl([(57, 27, .0075), (64, 29, .0120), (74, 24, .0130), (88, 27, .0135), (106, 29, .0120), (114, 28, .0090)], [.0098, .0118, .0064, .0058, .0074, .0040], [.0060, .0084, .0068, .0068, .0070, .0036])
    jl([(66, 6, .0070), (72, 9, .0120), (80, 15, .0130), (92, 16, .0135), (108, 13, .0120), (117, 11, .0080)], [.0070, .0094, .0062, .0056, .0070, .0040], [.0060, .0084, .0068, .0068, .0070, .0036])
    jl([(70, 20, .0060), (82, 20.5, .0070), (98, 21.5, .0070), (110, 20, .0060)], [.0120, .0135, .0130, .0100], [.0030, .0036, .0036, .0024], "rangkaian", .0009)
    for a, e in ((61, 27.5), (69, 8)): p = bl(a, e, .0155); o = luar(p); jaring("implan", putar_jaring([(0, -.003), (.0052, -.003), (.0054, .0010), (.0040, .0022), (.0022, .0010), (0, .0012)], p, 14, arah(o)), "kepala", "logam_tua", 45, garis=.0007)
    jaring("anting", gabung(elip_jaring(A(.1060, 1.2860, -.0120), (.0040, .0040, .0040), None, 7, 10), pipa([(.1060, 1.283, -.012), (.1066, 1.274, -.012), (.1060, 1.266, -.011)], [.0018, .0022, .0006], 8, 6)), "kepala", "toska_nyala", garis=.0006)

# ================================================================= baju tempur dan pelatnya
FB = dada_(True, .0022); OB = [(.90, .1165, .1045, .009), (.86, .1215, .1080, .007), (.82, .1270, .1120, .006), (.785, .1310, .1145, .004), (.74, .1335, .1150, .003), (.70, .1310, .1100, .001)]; FO = kerucut(OB); CK = bentuk_ketat(.0020); KK = {sd: satu_kaki(CK, sd) for sd in (-1, 1)}
FJ = dada_(True, .0120).atau(kerucut([(1.06, .131, .115, .007), (1.00, .1430, .1290, .011), (.95, .1450, .1310, .012), (.90, .1460, .1310, .012), (.855, .1480, .1320, .012)]), .02); LG = lambda sd: lengan_bentuk(sd, .30, .0600, .0690, -.02); FJL = FJ.atau(LG(-1), .02)
YX = ([.855, .90, .98, 1.05, 1.10, 1.13, 1.17], [-.0900, -.0860, -.0740, -.0560, -.0440, -.0420, -.0460], [-.0180, -.0190, -.0210, -.0235, -.0260, -.0440, -.0620])            # tepi jaket: y, x depan, x belakang
def tepi_jaket(P): y = P[..., 1]; return lerp1(np.interp(y, YX[0], YX[2]), np.interp(y, YX[0], YX[1]), sst(P[..., 2], -.035, .035))
def lerp1(a, b, t): return a * (1 - t) + b * t
FH = FB.atau(FJL.dan(medan(lambda P: P[..., 0] - tepi_jaket(P) - .002, (-.4, .80, -.3), (.1, 1.3, .3))), .012)                                                           # badan + jaket: alas tali dada
FHB = FB.tebal(.0170).atau(FJL.dan(medan(lambda P: P[..., 0] - tepi_jaket(P) - .004, (-.4, .80, -.3), (.1, 1.3, .3))), .030)                                            # alas tali punggung: di atas pelat belikat
Wl = lambda V: campur(BADAN(V), satu(len(V), "kepala"), .55 * sst(V[:, 1], 1.13, 1.20))
def depan_(x, y, g=0.0, f=FB): return A(x, y, permukaan_z(f, x, y) + g)
def blk_(x, y, g=0.0, f=FB): t = math.pi - math.atan2(x, .100); return titik_lilit(f, t, y, g)
def pg_(x, y, f=None): C = A(x, y, 0); d = A(0, 0, -1); return C + d * cari_luar(f or FHB, C, d)          # titik punggung pada x, y
def baju():
    atasan("baju", perempuan=True, longgar=.0022, lengan=.375, r0=.0455, r1=.0290, leher="bulat", y_bawah=.768, y_leher=1.158); TK.B[-1]["nama"] = "baju"; TK.B[-1]["rapat"] = 2.1; celana_ketat("celana", .145, .0020, y1=.800, rapat=1.9)
    lh = lambda u, v: (lambda t2, a: (A(a * sin(t2), 1.208 - .072 * v - .012 * max(0, 1 - abs(t2) / .5) * (1 - v), -.008 + a * 1.05 * cos(t2)), nrm(A(sin(t2), .1, cos(t2)))))(math.pi * u, .0480 + .0060 * v); papan("leher_baju", lh, 61, 11, .0042, Wl, "leher_baju", 60, garis=.0011, uk=(.15, .072), rapat=3.0)
    # pelat kerah dada: V perak, sayap naik ke bahu
    def pk(u, v): k = abs(u); x = u * .068; yt = 1.124 + .012 * k ** 2 - .010 * float(sst(.26 - k, 0, .08)); yb = 1.091 + .020 * float(sst(k, .30, .46)) + .008 * k; y = yt + (yb - yt) * v; p = depan_(x, y, .0062 + .0030 * (1 - (2 * v - 1) ** 2)); return p, nrm(A(x * 5, .55 - .5 * v, 1))
    papan("pelat_kerah", pk, 25, 8, .0070, BADAN, "putih_kerah", 50, uk=(.066, .032), garis=.0014, rapat=1.9)
    # pelat bawah dada: tengah trapesium, dua sisi menyudut
    pelat_badan("pelat_perut", FB, -.215, .215, lambda u: .990 - .002 * abs(u), lambda u: .968 + .006 * max(0, abs(u) - .55) / .45, "putih_kecil", g=.0045, tonjol=.0040, tebal=.0070, nu=13, nv=7, rapat=1.6)
    pelat_badan("pelat_perut2", FB, -.150, .150, lambda u: .966, lambda u: .936 + .014 * abs(u) ** 2, "nila_pelat", g=.0020, tonjol=.0030, tebal=.0050, nu=11, nv=7, rapat=1.4)
    for sd in (-1, 1): a, b = (.52, .93) if sd > 0 else (-.93, -.52); pelat_badan("pelat_rusuk", FB, a, b, lambda u, sd=sd: .982 + .010 * sd * u, lambda u, sd=sd: .936 + .024 * (1 - sd * u) / 2 * .4 + .010 * abs(u), "putih_kecil", g=.0050, tonjol=.0050, tebal=.0075, nu=13, nv=9, rapat=1.6)
    p, o = titik_lilit(FB, .76, .954, .0140); a, oa = p, o; wadah_selang(a, o, .0080, WP, "logam"); b, ob = titik_lilit(FB, 2.30, .952, .0120); wadah_selang(b, ob, .0080, WP, "logam"); m1, o1 = titik_lilit(FB, 1.06, .898, .0300); m2, o2 = titik_lilit(FB, 1.66, .892, .0300); selang("selang", [a + oa * .010, a + oa * .026 + A(.004, -.010, -.006), m1, m2, b + ob * .022 + A(0, -.014, .006), b + ob * .008], .0072, WP, WP, "selang", 46, ruas=20)
    p, o = titik_lilit(FB, 1.34, .990, .0050); jaring("cakram", putar_jaring([(0, -.004), (.0180, -.004), (.0185, .0030), (.0150, .0060), (.0110, .0060), (.0100, .0040), (.0060, .0040), (.0050, .0068), (0, .0070)], p, 24, arah(o)), WP, "logam_tua", 45, garis=.0011)
def zirah_punggung():
    """pelat punggung atas, tulang belikat kiri, pelat tengah bercelah toska, empat ruas tulang punggung"""
    PI = math.pi
    pelat_badan("punggung_atas", FB, PI - .46, PI + .40, lambda u: 1.140 - .012 * abs(u) ** 1.5, lambda u: 1.066 + .034 * abs(u) ** 1.3, "putih_atas", g=.0075, tonjol=.0060, tebal=.0080, W=BADAN, nu=19, nv=11, rapat=2.0)
    pelat_badan("belikat", FB, PI - 1.22, PI - .10, lambda u: 1.106 - .030 * max(0, -u) ** 1.5 + .004 * u, lambda u: .962 + .040 * max(0, -u) ** 1.6 + .012 * max(0, u), "putih_belikat", g=.0060, tonjol=.0120, tebal=.0080, W=BADAN, nu=21, nv=15, rapat=2.0)
    pelat_badan("punggung_tengah", FB, PI - .22, PI + .22, lambda u: 1.050 - .010 * abs(u), lambda u: .972 + .010 * abs(u) ** 2, "putih_tengah", g=.0110, tonjol=.0040, tebal=.0080, W=BADAN, nu=13, nv=11, rapat=2.0)
    for i, y in enumerate((.944, .906, .868, .831)):
        k = 1 - .05 * i; z = float(titik_lilit(FB, PI, y, 0)[0][2]); Q = [(-.0330 * k, .0120), (-.0165 * k, .0240), (.0165 * k, .0240), (.0330 * k, .0120), (.0235 * k, -.0020), (.0165 * k, -.0225), (-.0165 * k, -.0225), (-.0235 * k, -.0020)]; padat("ruas_punggung", lempeng([(a, y + b) for a, b in Q], z - .0060 - .0012 * i, .0190, .0035, 1), .0026, 620, WP, "ruas", garis=.0014, rapat=1.6); balok(A(0, y + .002, z - .0165 - .0012 * i), ry(180), (.0100 * k, .0150, .0042), WP, "ruas_tengah", .003, "ruas_punggung", 220)

# ================================================================= jaket setengah badan di kanan, kerah tinggi
def jaket_():
    a, d = kain_tipis("jaket", FJL, [lambda P: P[..., 1] - np.where(P[..., 2] > 0, .866, .878), lambda P: tepi_jaket(P) - P[..., 0], lambda P: mx(np.hypot(P[..., 0] / 1.05, P[..., 2] + .006) - .060, 1.10 - P[..., 1]), lambda P: np.where(P[..., 0] < -.10, .196 - (P - SENDI["kanan"][0]) @ ARAH["kanan"], .05)], lambda V: w_jubah(V, LG, FJ, y=(.80, .74), ketiak=.03), "jaket", "jaket_dalam", rapat=2.2, tebal=.0070, halus_bobot=8)
    xf = lambda y: float(np.interp(y, YX[0], YX[1])); Q = [A(xf(y) + .0010, y, permukaan_z(FJ, xf(y) - .001, y) - .0020) for y in np.linspace(1.128, .868, 30)]; jaring("ritsleting", pipa(Q, .0038, 56, 7, halus=False), WP, "ritsleting", garis=.0009, jalur=np.array(Q)); balok(Q[-1] + A(.0005, -.008, .002), np.eye(3), (.0050, .0075, .0036), WP, "logam", .002, "ritsleting", 160); balok(Q[-1] + A(.0005, -.027, .003), np.eye(3), (.0036, .0130, .0024), WP, "logam_tua", .002, "ritsleting", 160)
    # saku lengan: badan saku dan dua penutup
    n = "kanan"; r_ = lambda s: .0615 + .030 * s + .0060
    for s0, s1, a0, a1, e, w in ((.072, .150, -.10, .78, .0070, "saku_jaket"), (.066, .094, -.14, .82, .0125, "tutup_saku"), (.040, .062, .02, .70, .0060, "tutup_saku")):
        def sk(u, v, s0=s0, s1=s1, a0=a0, a1=a1, e=e): s = s0 + (s1 - s0) * v; a = (a0 + a1) / 2 + u * (a1 - a0) / 2; return di_lengan(n, s, a, r_(s) + e * (1 - .35 * abs(u) ** 4))
        papan("saku", sk, 11, 7, .0060, wl(n), w, 50, uk=((a1 - a0) / 2 * .066, s1 - s0), garis=.0013, rapat=1.8)
    # kerah: melingkari leher, dua ujung depan melebar; luar gelap, dalam toska
    def kr(u, v):
        k = abs(u); gp = 1.16 - .58 * v ** .8; t2 = math.pi + u * (math.pi - gp); bk = .5 - .5 * cos(t2); ft = 1 - bk; yt = 1.240 - .030 * ft ** 1.1 - .016 * max(0, k - .86) / .14; yb = 1.150 - .046 * ft ** 1.6; w = (1 - v) ** 1.25
        ax = .0760 + .0330 * w + .0120 * ft * w; az = .0720 + .0130 * w + .0260 * ft * w; return A(ax * sin(t2), yt + (yb - yt) * v, -.008 + az * cos(t2) + .010 * ft * v), nrm(A(sin(t2), -.35 * w, cos(t2)))
    papan("kerah", kr, 61, 13, .0070, lambda V: campur(BADAN(V), satu(len(V), "kepala"), .10 * sst(V[:, 1], 1.15, 1.21)), "kerah", 60, uk=(.235, .098), garis=.0017, rapat=2.0)
    p, o = kr(.90, .52); jaring("kancing_kerah", putar_jaring([(0, -.003), (.0086, -.003), (.0090, .0010), (.0070, .0030), (.0045, .0020), (0, .0030)], p + o * .0046, 18, arah(o)), BADAN, "logam", 45, garis=.0008)

# ================================================================= tali silang, bantalan bahu, gesper
def tali_():
    bk = lambda x, y: (x, y, -.15); tl = dict(g=.0032, rapat=1.5, tempel=True)
    F = lambda x, y, g=.004: (x, y, permukaan_z(FH, x, y) + g)
    # tali besar: bahu kanan -> dada miring -> rusuk kiri -> punggung miring -> bahu kanan
    tali_jalur("tali_dada", FH, [(-.080, 1.158, .000), (-.084, 1.146, .050), F(-.082, 1.112), F(-.072, 1.080), F(-.030, 1.069), F(.020, 1.056), F(.066, 1.036), F(.100, 1.000), (.128, .968, .030), (.126, .950, -.030)], .0250, .0054, "tali", lambda V: WP(V), n=64, **tl)
    tali_jalur("tali_dada", FHB, [(.130, .950, -.020), pg_(.110, .966), pg_(.076, .990), pg_(.030, 1.020), pg_(-.020, 1.053), pg_(-.056, 1.084), pg_(-.076, 1.116), (-.081, 1.146, -.050), (-.081, 1.158, -.004)], .0250, .0054, "tali", lambda V: WP(V), n=56, **{**tl, "g": .0020})
    # tali bahu kiri: depan turun ke rusuk, belakang turun ke rusuk
    tali_jalur("tali_dada", FH, [(.084, 1.158, .000), (.088, 1.146, .050), F(.090, 1.108), F(.104, 1.062), F(.118, 1.020), (.132, .984, .035), (.134, .964, -.010)], .0230, .0050, "tali", lambda V: WP(V), n=44, **{**tl, "g": .0018})
    tali_jalur("tali_dada", FHB, [(.085, 1.158, -.004), (.086, 1.146, -.050), pg_(.090, 1.108), pg_(.098, 1.060), pg_(.110, 1.015), (.136, .982, -.050), (.139, .962, -.008)], .0230, .0050, "tali", lambda V: WP(V), n=40, **{**tl, "g": .0015})
    lilit("tali_rusuk", FB, lambda t: .986 - .010 * cos(t), .0220, .0030, .0046, "tali", WP, 40, dari=(.95, 2.35), rapat=1.3)
    for sd, f in ((1, FH), (-1, FH)):
        for z0, y0, h in ((.040, 1.150, .0240), (-.052, 1.146, .0230)): f = FHB if z0 < 0 else f; q = tempelkan(A(sd * .091, y0 - .005, z0 - .002), f, .0120); e = nrm(np.array([float(f((q + d)[None])[0] - f((q - d)[None])[0]) for d in np.eye(3) * 1e-3])); balok(q, tegak_(e), (.0165, h, .0075), BADAN, "bantalan", .004, "bantalan", 360); balok(q + e * .0080 - A(0, h * .62, 0), tegak_(e), (.0140, .0062, .0030), BADAN, "logam", .002, "bantalan", 200)
    q = A(*F(.040, 1.050, .0140)); klip_plastik(q, A(.28, .18, 1), (.0230, .0150, .0056), BADAN, miring=-14)
    q, e = blk_(.046, 1.008, .0115, FHB); klip_plastik(q, e, (.0210, .0150, .0056), BADAN, miring=-32)
    q = A(*F(-.077, 1.096, .0110)); jaring("gesper", gesper_(q, tegak_(A(-.4, .2, 1)), .0160, .0110, .0026), BADAN, "logam", 50, garis=.0009)

# ================================================================= lengan: zirah bahu kiri, pelat siku, sarung lengan putih
def bahu_():
    n, sd = "kiri", 1; BK, DK, OK_ = SENDI[n][0], ARAH[n], NORM[n]; t = tulang(f"zirah_bahu_{n}", f"bahu_{n}", BK); TK.KAKU.add(t); W = lambda V: campur(satu(len(V), t), satu(len(V), f"lengan_atas_{n}"), .90 * sst((V - BK) @ DK, .00, .10)); FBH = FB.atau(kapsul(BK, BK + DK * .16, .0500, .0480), .012)
    def cap(u, v): k = abs(u); a = u * 1.66; q = OK_ * cos(a) + Z_ * sin(a); s = (.128 - .044 * k ** 2.2) * v - .012; e = BK + DK * s + q * (.0625 + .0060 * sin(math.pi * min(1, v * 1.1)) - .0120 * v ** 3); pk_ = A(.112 + .004 * k, 1.158 - .030 * k ** 1.8, .062 * u - .004); h_ = float(sst(v, 0, .52)); p = keluarkan(pk_ * (1 - h_) + e * h_, FBH, .0100); return p, nrm(q * (.4 + .6 * v) + A(0, 1 - v, .2 * u))
    papan("zirah_bahu", cap, 27, 17, .0090, W, "putih_bahu", 60, garis=.0018, uk=(.088, .124), rapat=2.4)
    def pl(u, v): s = .108 + .070 * v; a = .04 + u * (.86 - .30 * v ** 2) * (1 - .16 * max(0, .25 - v) / .25); return di_lengan(n, s, a, .0515 + .0035 * (1 - u * u) - .005 * v)
    papan("zirah_lengan", pl, 17, 11, .0085, lambda V: satu(len(V), f"lengan_atas_{n}"), "putih_lengan", 55, garis=.0016, uk=(.044, .070), rapat=2.0); gelang(n, .132, .152, (.0490, .0480), "tali", .0048, .010, "tali_lengan", rapat=1.3)
def siku_():
    for n, sd in SISI:
        # bantalan siku belakang bersegi enam, lipatan karet di depan siku
        def sk(u, v, n=n): s = .158 + .074 * v; k = 1 - .46 * abs(2 * v - 1) ** 1.4; return di_lengan(n, s, -1.62 + u * .62 * k, .0420 + .0060 * (1 - u * u) * (1 - (2 * v - 1) ** 2))
        papan("siku", sk, 13, 11, .0070, lambda V, n=n: campur(satu(len(V), f"lengan_atas_{n}"), satu(len(V), f"lengan_bawah_{n}"), np.full(len(V), .45)), "pelat_siku", 45, uk=(.030, .074), garis=.0014, rapat=1.6)
def sarung_(k_=1.0):
    """sarung lengan, layar, gelang, pelat tangan; k_ = pengali jari-jari supaya muat di atas lengan baju kostum"""
    for n, sd in SISI:
        w = kaku(n); d = ARAH[n]
        # selubung atas (menutup seluruh lengan bawah dekat siku), cangkang luar meruncing ke atas di sisi luar, gelang pergelangan
        def sa(u, v, n=n): k = abs(u); s0 = .218; s1 = .256 + .040 * k ** 1.6; return di_lengan(n, s0 + (s1 - s0) * v, math.pi + .10 + u * 2.15, k_ * (.0438 - .0040 * v + .0015 * sin(math.pi * v)))
        papan("sarung_atas", sa, 31, 9, .0075, w, "putih_dalam", 60, uk=(.090, .052), garis=.0015, rapat=1.7)
        def ck(u, v, n=n): k = abs(u); s0 = .196 + .034 * k ** 1.3; s = s0 + (.356 - s0) * v; a = .10 + u * (1.28 - .30 * v); pr = .0505 + .0050 * sin(math.pi * min(1, v * 1.5)) * (v < .67) - .0115 * v; f_ = (abs(cos(a * 1.0)) ** 3.4 + abs(sin(a * 1.0)) ** 3.4) ** (-1 / 3.4); return di_lengan(n, s, a, k_ * pr * (1 + .45 * (f_ - 1)))
        papan("cangkang_lengan", ck, 25, 21, .0085, w, f"layar_{n}", 60, uk=(.058, .150), garis=.0017, rapat=3.0)
        selubung_lengan("gelang_tangan", n, [(s, a * k_, c * k_) for s, a, c in ((.350, .0345, .0350), (.354, .0380, .0385), (.376, .0375, .0380), (.381, .0335, .0340))], "putih_sarung", 3.4, rapat=1.5)
        p, o = di_lengan(n, .3655, .05, .0395 * k_); balok(p, np.stack([nrm(np.cross(d, o)), d, o], 1), (.0100, .0055, .0030), w, "toska_nyala" if n == "kiri" else "logam", .002, "lampu_gelang", 200)
        papan("pelat_tangan", lambda u, v, n=n, d=d: (SENDI[n][2] + d * (.012 + .037 * v) + NORM[n] * (.0150 - .0045 * u * u - .0010 * v) + Z_ * (u * (.0195 - .0035 * abs(2 * v - 1)) + .002), nrm(NORM[n] + Z_ * u * .45)), 11, 7, .0060, f"tangan_{n}", "putih_tangan", 50, uk=(.0195, .040), garis=.0012, rapat=1.6); buku_jari(n, "logam", (.0060, .0054, .0050), .0605, .0100, .0112)

# ================================================================= sabuk, kantong, tali pinggul, sarung paha
def sabuk_():
    Y1 = lambda t: .786 - .004 * cos(t); lilit("sabuk", FO, Y1, .0360, .0040, .0062, "sabuk", WP, 84, rapat=1.5); p, o = titik_lilit(FO, 0, Y1(0), .0150); klip_plastik(p, o, (.0270, .0205, .0060), WP)
    for t in (-.46, .46, -2.55, 2.55): p, o = titik_lilit(FO, t, Y1(t), .0110); balok(p, tegak_(o), (.0066, .0225, .0030), WP, "tali", .002, "simpai", 240)
    sabuk_kantong(FO, Y1, [(.90, -.010, (.0250, .0350, .0155)), (1.36, -.012, (.0230, .0340, .0150)), (-1.02, -.010, (.0235, .0345, .0155)), (-1.46, -.012, (.0210, .0330, .0140)), (math.pi - .66, -.008, (.0235, .0320, .0150)), (math.pi - 1.12, -.012, (.0230, .0340, .0150)), (math.pi + .66, -.008, (.0235, .0320, .0150)), (math.pi + 1.12, -.012, (.0230, .0340, .0150))], WP, g=.0130, kancing="logam")
    p, o = titik_lilit(FO, .90, Y1(.9) - .016, .0460); jaring("lampu_kantong", elip_jaring(p, (.0044, .0044, .0026), bingkai(o), 6, 12), di(WP, p), "toska_nyala", garis=.0007); balok(titik_lilit(FO, math.pi, .786, .0125)[0], ry(180), (.0330, .0155, .0036), WP, "sabuk_pelat", .003, "sabuk_pelat", 260)
def paha_():
    for n, sd in SISI:
        c = A(sd * (LP + .004), 0, .004); w = lambda V, sd=sd: w_kaki(V, sd); T_l = (.624, .562) if sd < 0 else (.618,)
        def fk(a, y, g, sd=sd, c=c): q = A(sin(sd * a), 0, cos(sd * a)); C = c + A(0, y, 0); return C + q * (cari_luar(KK[sd], C, q) + g), q
        def pl(u, v): k = 1 - .34 * max(0, v - .55) / .45 - .30 * max(0, .22 - v) / .22; y = .712 - .172 * v; return fk(rad(86) + u * rad(41) * k, y, .0050 + .0030 * (1 - u * u))
        papan("pelat_paha", pl, 19, 13, .0065, w, "pelat_paha", 55, uk=(.050, .172), garis=.0015, rapat=1.7)
        y0, h = (.628, (.0200, .0760, .0165)) if sd < 0 else (.622, (.0270, .0720, .0160)); p, o = fk(rad(92 if sd > 0 else 96), y0, .0270); Wp = di(w, p); R = tegak_(o); balok(p, R, h, Wp, "sarung_senjata", .006, "sarung_senjata", 760, .0034, garis=.0016, rapat=1.4); balok(p + A(0, h[1] * .66, 0) + o * .0026, R, (h[0] * 1.06, h[1] * .36, h[2] * 1.05), Wp, "sarung_senjata", .005, "sarung_senjata", 460, .0032, garis=.0014, rapat=1.4)
        balok(p + A(0, h[1] * .60, 0) + o * (h[2] + .0045), R, (h[0] * .44, .0100, .0026), Wp, "logam_tua", .002, "kancing_sarung", 200); balok(p + A(0, h[1] * .60, 0) + o * (h[2] + .0072), R, (h[0] * .28, .0040, .0016), Wp, "toska_nyala" if sd < 0 else "logam", .001, "kancing_sarung", 120)
        if sd < 0: balok(p + A(0, h[1] + .010, 0) - R[:, 0] * .002, R @ rz(8), (.0110, .0160, .0100), Wp, "logam_tua", .004, "gagang_alat", 260)
        for y in T_l:
            lilit("tali_paha", KK[sd], y, .0225, .0060, .0046, "tali", w, 54, c=(c[0], c[2]), rapat=1.4); q, oq = fk(-.05, y, .0150); klip_plastik(q, oq, (.0165, .0125, .0044), di(w, q)); q, oq = fk(-.62, y, .0128); balok(q, tegak_(oq), (.0042, .0135, .0026), di(w, q), "tali", .0015, "simpai", 160)
        # tali penahan dari sabuk ke sarung paha: depan dan belakang
        for a0, a1, a2 in ((.50, .88, 1.28), (math.pi - .58, math.pi - .98, math.pi - 1.36)):
            pt = [titik_lilit(FO, sd * a0, .768, .004)[0], titik_lilit(CK, sd * (a0 * .5 + a1 * .5), .745, .003)[0], titik_lilit(CK, sd * a1, .722, .003)[0], titik_lilit(CK, sd * a2, .690, .005)[0]]; tali_jalur("tali_pinggul", CK, pt, .0200, .0046, "tali", lambda V, sd=sd: campur(satu(len(V), "pinggul"), w_kaki(V, sd), .9 * sst(-V[:, 1], -.755, -.70)), g=.0040, n=26, rapat=1.4, tempel=True); q = pt[0] + A(0, -.010, 0); oq = nrm(A(sin(sd * a0), .05, cos(a0))); jaring("gesper", gesper_(q + oq * .0085, tegak_(oq) @ rz(-sd * 45 * np.sign(cos(a0))), .0080, .0130, .0026), "pinggul", "logam", 50, garis=.0009)

# ================================================================= lutut, zirah betis, bot
def kaki_():
    sepatu(.168, "bot", "sol", None, longgar=.0075)
    for n, sd in SISI:
        w = lambda V, sd=sd: w_kaki(V, sd); ck = A(sd * LP, 0, .002); lr = lambda y, a, g, f=KK[sd], ck=ck: (lambda C, d: (C + d * (cari_luar(f, C, d) + g), d))(ck * A(1, 0, 1) + A(0, y, 0), A(sin(a), 0, cos(a)))
        pelat_lutut(n, sd, KK[sd], "lutut", None, .414, (.56, .055), .0105, .0095, .0095, .50, .040, None); wl_ = lambda V, n=n: campur(satu(len(V), f"paha_{n}"), satu(len(V), f"betis_{n}"), np.full(len(V), .52))
        for y0, y1, a_, gg, wb in ((.487, .476, .34, .0060, f"paha_{n}"), (.351, .337, .30, .0200, f"betis_{n}")):
            papan("lampu_lutut", lambda u, v: lr(y0 + (y1 - y0) * v - .006 * u * u * (1 if y0 > .4 else -1.4), sd * .05 + u * a_, gg), 11, 4, .0050, wb, "toska_nyala", 60, uk=(.020, .012), garis=.0011)
        p, o = lr(.408, sd * 1.72, .0070); jaring("engsel", putar_jaring([(0, -.004), (.0150, -.004), (.0155, .0020), (.0125, .0050), (.0080, .0050), (.0070, .0030), (0, .0034)], p, 8, arah(o)), wl_, "logam_tua", 45, garis=.0011)
        # zirah betis satu keliling: turun di depan dan belakang, naik di kedua sisi
        def zb(u, v):
            a = u * math.pi; k = abs(a); dp = float(sst(.95 - k, 0, .62)); bl_ = float(sst(k, 2.35, 2.85)); top = .378 - .050 * dp - .030 * bl_; y = top + (.172 - top) * v; g = .0085 + .0075 * math.exp(-((y - .285) / .060) ** 2) * (1 + .25 * cos(a * 2)) + .0045 * (1 - v) ** 3; p, d = lr(y, a, g); return p, d
        papan("zirah_betis", zb, 53, 21, .0070, w, "zirah_betis", 60, uk=(.150, .205), garis=.0017, rapat=2.6)
        f = bentuk_bot(sd, .168, .0075); c = (sd * LP, -.007)
        lilit("manset_bot", f, .150, .0420, .0016, .0078, "manset_bot", w, 48, c=c, rapat=1.5)
        q = lambda a, y, g, f=f, c=c: (lambda C, d: (C + d * (cari_luar(f, C, d) + g), d))(A(c[0], y, c[1]), A(sin(a), 0, cos(a)))
        p, o = q(sd * .10, .151, .0115); balok(p, tegak_(o), (.0200, .0235, .0050), di(w, p), "manset_bot", .004, "blok_bot", 300); p, o = q(sd * 1.62, .150, .0120); balok(p, tegak_(o), (.0190, .0180, .0056), di(w, p), "manset_bot", .004, "blok_bot", 300); balok(p + o * .0058, tegak_(o), (.0060, .0100, .0016), di(w, p), "logam_tua", .002, "blok_bot", 120); p, o = q(math.pi, .172, .0070); balok(p, tegak_(o), (.0125, .0052, .0030), di(w, p), "toska_nyala", .002, "lampu_bot", 160)
        pelat_punggung_kaki(sd, f, .047, .070, "tali_bot", 86, .0038, .0062); mk = muka_bot(sd, f); p, o = mk(.058, 62, .0090); balok(p, np.stack([A(0, 0, 1), nrm(np.cross(o, A(0, 0, 1))), o], 1), (.0115, .0052, .0022), di(w, p), "toska_nyala", .002, "lampu_bot", 140)
        pelat_ujung(sd, f, "ujung_bot", .070, 24, 96, .0026, .0044, rapat=1.5); pelat_tumit(sd, f, "ujung_bot", .104, 66, .0030, .0052)

# ================================================================= warna
def warna():
    lukis.acak(83)
    def luka(K): [K.garis([(x, y), (x - .0052, y - .0125)], [.0002, .0009, .0002], "#a8604c", .75) for x, y in ((.0690, 1.2990), (.0740, 1.2940), (.0655, 1.2900))]
    wajah(kulit=KULIT, iris="#7d4690", iris_bawah="#d79be0", mata="tajam", bentuk=(.0828, 2.30, .80, 1.2005), pola="cincin", sorot="lonjong", alis="#1d2f3e", alis_gaya="tegas", alis_tebal=1.45, alis_miring=.38, hidung="mancung", mulut="datar", rona_pipi=.05, garis_mata="#1a2030", tinggi_mata=.87, lebar_mata=.98, bulu_mata=1.15, bibir="#b87a70", tanda=luka)
    warna_rambut("#2f5870", ujung="#274a62", y_ujung=1.29, lembut=.07, kilau="#78aebb", y_bawah=1.17, sorot="#44788c", serat=.50)
    cat_polos(logam="#7b828c", logam_tua="#4d5058", logam_implan="#8b929e", jaket_dalam="#2f8288", ruas_tengah="#868d97", selang="#4e565f"); bahan("licin", "logam", "logam_implan", "klip", "putih_kerah", "putih_kecil", "putih_atas", "putih_belikat", "putih_tengah", "putih_bahu", "putih_lengan", "putih_sarung", "putih_dalam", "layar_kanan", "layar_kiri", "putih_tangan", "lutut", "zirah_betis", "ruas", "pelat_siku", "selang"); g = g_
    TT = rgb("#12161c"); TS = rgb("#45cdd4"); DK, NL, NT, PR = rgb("#3a3f49"), rgb("#454e62"), rgb("#58637a"), rgb("#31353d"); JK, JT, JG = rgb("#2c3f4e"), rgb("#3c6473"), rgb("#22303c"); PT, PB = "#a9adb6", rgb("#7d8390")
    H = lambda X, Y, a, b_, r: np.hypot(np.maximum(np.abs(X) - a + r, 0), np.maximum(np.abs(Y) - b_ + r, 0)) + np.minimum(np.maximum(np.abs(X) - a + r, np.abs(Y) - b_ + r), 0) - r
    def nyala(c, pj, d, w_, k=.55):                                       # pita toska menyala selebar 2w di sekitar d = 0
        m = np.clip((w_ + .0006 - np.abs(d)) / .0009, 0, 1); hl = np.exp(-(np.abs(d) / (w_ * 3.0)) ** 2); c = lerp(c, TS, m); c = lerp(c, rgb("#2a7a84"), .30 * hl * (1 - m)); return lerp(c, TT, .75 * g(np.abs(d) - w_ - .0009, .0009) * (1 - m)), pj + (m * k + hl * .07 * (1 - m))[:, None] * TS
    def nyala_isi(c, pj, k, kk=.55): m = np.clip(-k / .0008, 0, 1); c = lerp(c, TS, m); return lerp(c, TT, .85 * g(k - .0008, .0010)), pj + (m * kk)[:, None] * TS
    def toska(P, N, b): c = np.tile(TS, (len(P), 1)); return c, c * .55
    def baju_c(P, N, b):
        x, y, z = P.T; ax = np.abs(x); th = np.arctan2(x, z); at = np.abs(th); dp = z > 0; f = np.sin(5 * at + 22 * y + 1.5 * np.sin(26 * y)); tl = lambda w, a=.5: lipat_kain(np.tile(w, (len(P), 1)), f, .78, 1.16, a); c = tl(DK); pj = np.zeros_like(c)
        # depan: dada nila, sisi dada gelap, lekuk V, perut hitam
        xs = np.interp(y, [.960, .985, 1.030, 1.070, 1.100], [.060, .074, .072, .064, .060]); m = dp & (ax < xs) & (y > .966) & (y < 1.112); c = np.where(m[:, None], tl(NL), c); hl = np.exp(-(((ax - .040) / .020) ** 2 + ((y - 1.046) / .010) ** 2)); c = lerp(c, NT * 1.12, .55 * hl * m); c = lerp(c, NL * .72, .6 * sst(-y, -1.008, -.975) * m); c = lerp(c, TT, .85 * g(ax - xs, .0012) * dp * (y > .966) * (y < 1.112)); kv = np.maximum(ax * .86 + (1.064 - y) * .5, y - 1.094) - .0012; kv = np.where(dp, kv, 9.0); c = np.where((kv < 0)[:, None], rgb("#8d8078"), c); c = lerp(c, TT, .85 * g(kv, .0012))
        pr = (y < .966) & (y > .70); c = np.where(pr[:, None], tl(PR, .35), c); c = lerp(c, TT, .8 * g(y - .9665, .0012)); c = lerp(c, TT, .65 * g(ax - .0045, .0009) * dp * (y < .945))
        # pinggang samping: busur nila berlapis
        xw = np.where(dp, np.interp(y, [.76, .80, .84, .880, .905], [.046, .056, .078, .104, .150]), np.interp(y, [.76, .80, .84, .880, .905], [.060, .068, .084, .108, .150])); q = ax - xw; sm = (q > 0) & (y < .905); c = np.where(sm[:, None], tl(NL * .96), c); c = lerp(c, TT, .8 * g(q, .0012) * (y < .905)); c = lerp(c, NT, .55 * g(q - .0060, .0022) * (y < .90)); c = lerp(c, TT, .6 * g(q - .0150, .0010) * (y < .895))
        # garis toska: tebasan di bawah rusuk lalu turun ke sabuk
        X_, Y_ = ax - .0665, y - .9130; u = nrm(A(.62, .78, 0)); s_ = X_ * u[0] + Y_ * u[1]; r = np.abs(X_ * u[1] - Y_ * u[0]); k = np.where(dp, np.maximum(np.abs(s_) - .0200, r - .0046 + .10 * np.maximum(0, np.abs(s_) - .010)), 9.0); c, pj = nyala_isi(c, pj, k); xl = np.interp(y, [.77, .830, .868, .897], [.0330, .0400, .0480, .0535]); c, pj = nyala(c, pj, np.where(dp & (y < .898) & (y > .70), (ax - xl) * .96, 9.0), .0016, .5)
        # punggung: panel gelap bersegi di kiri kanan ruas
        q = np.where(~dp, ax, 9.0); c = lerp(c, TT, .7 * g(q - np.interp(y, [.77, .84, .87, .90, .93, .96], [.050, .046, .034, .046, .034, .046]), .0011) * (y < .965) * (y > .775))
        for n, s, a, j, il in ruas_lengan(P):
            fa = np.sin(a * 3 + s * 44 + 1.4 * np.sin(s * 60)); wn = lipat_kain(np.tile(NL * .80, (len(P), 1)), fa, .76, 1.18); aa = np.abs(a + .15); dk = (aa > 1.25) | (s < .045) | (s > .168); wn = np.where(dk[:, None], lipat_kain(np.tile(DK * .96, (len(P), 1)), fa, .76, 1.15), wn); wn = lerp(wn, TT, .8 * g(np.where((s > .045) & (s < .168), (aa - 1.25) * .046, 9), .0011)); wn = lerp(wn, TT, .8 * g(np.where(aa < 1.25, np.minimum(np.abs(s - .045), np.abs(s - .168)), 9), .0012)); rs = (s > .172) & (s < .232); k2 = ((s - .172) / .0100) % 1; wn = lerp(wn, TT, .75 * g(np.minimum(k2, 1 - k2) * .0100, .0011) * rs * (np.cos(a - 1.5) > -.1)); wn = np.where(((s > .285) & (np.abs(a) > 1.0))[:, None], lipat_kain(np.tile(NL * .78, (len(P), 1)), fa, .80, 1.14), wn); c = np.where((il & (s > .006))[:, None], wn, c); pj = np.where((il & (s > .006))[:, None], 0, pj)
        return c, pj
    def leher_c(P, N, b): u, v = b["uvp"].T; v = v % 2; c = np.tile(PR * .92, (len(P), 1)) * (1.12 - .2 * v)[:, None]; pj = np.zeros_like(c); a = np.abs(u) * math.pi; X_ = (a - .52 - .30 * (1 - v)) * .050; c = lerp(c, TT, .8 * g((a - .52 - .30 * (1 - v)) * .050 + .008, .0010)); return nyala(c, pj, np.where((v > .06) & (v < .98), X_, 9.0), .0021, .42)
    def celana_c(P, N, b):
        x, y, z = P.T; sd = np.sign(x); u = np.abs(x) - LP; a = np.arctan2(u, z); f = np.sin(4 * a + 15 * y + 1.2 * np.sin(20 * y)); tl = lambda w, k=.5: lipat_kain(np.tile(w, (len(P), 1)), f, .78, 1.16, k); c = tl(DK * .90); a2 = np.where(a < -2.0, a + TAU, a)
        a0 = np.interp(y, [.470, .497, .530, .560, .600, .700, .800], [-1.60, -.95, -.25, .18, .34, .40, .46]); a1 = math.pi - np.interp(y, [.470, .497, .530, .560, .600, .700, .800], [-1.60, -.95, -.25, .18, .34, .46, .52]); m = ((a2 > a0) & (a2 < a1) & (y > .455)); c = np.where(m[:, None], tl(NL), c); kl = np.exp(-(((a2 - 1.0) / .22) ** 2)) * m * (y < .60); c = lerp(c, NT * 1.05, .5 * kl); d = np.minimum(np.abs(a2 - a0), np.abs(a2 - a1)) * .060; c = lerp(c, TT, .85 * g(np.where(y > .492, d, 9), .0013)); c = lerp(c, TT, .6 * g(np.where(y > .600, np.abs(a2 - 1.02) * .066, 9), .0010))
        # lutut hitam berlipit dengan panel belakang, garis batas
        yb = .470 - .018 * np.cos(a * 2); kn = (y < yb) & (y > .340); c = np.where(kn[:, None], tl(rgb("#23262d"), .4), c); c = lerp(c, TT, .9 * g(y - yb, .0014)); ab = np.abs(np.abs(a) - math.pi) * .050; kp = H(ab, y - .405, .0270, .0420, .010); c = lerp(c, rgb("#0c0e12"), .8 * g(kp, .0013)); q = ((y + .06 * ab) / .0150) % 1; c = lerp(c, rgb("#0e1014"), .6 * g(np.minimum(q, 1 - q) * .015, .0016) * (kp < -.006))
        c = lerp(c, TT, .8 * g(x, .0011) * (y > .655)); c = lerp(c, TT, .50 * g(y - (.690 + .62 * (np.abs(x) - .018)), .0011) * (z > 0) * (np.abs(x) > .018) * (np.abs(x) < .086)); fl = (z > 0) & (y > .700); c = lerp(c, TT, .75 * g(H(x, y - .760, .0090, .0420, .009), .0010) * fl); pt = (z < 0) & (y > .700); c = np.where((pt & (H(x, y - .775, .050 - .9 * np.clip(.775 - y, 0, .04), .038, .012) < 0))[:, None], tl(NL), c); return c
    def jaket_c(P, N, b):
        x, y, z = P.T; th = np.arctan2(x, z); c = lipat_kain(np.tile(JK, (len(P), 1)), np.sin(6 * th + 30 * y + 1.7 * np.sin(28 * y)), .74, 1.20); pj = np.zeros_like(c); e = tepi_jaket(P) - x; dp = z > 0; yh = np.where(dp, .866, .878); c = np.where((y < yh + .024)[:, None], lerp(c, JT, .30), c); c = lerp(c, TT, .8 * g(y - yh - .024, .0011)); c = lerp(c, TT, .55 * g(e - .013, .0010)); ys = np.where(dp, 1.076 + .25 * (x + .08), 1.084 + .10 * (x + .05)); c = lerp(c, TT, .7 * g(y - ys, .0011) * (x < -.03) * (x > -.118)); c = lerp(c, JG * .7, .45 * sst(-e, -.030, -.004))
        k = H((x + .0960) * .98 - .16 * (y - 1.014), (y - 1.018) + .10 * (x + .096), .0105, .0042, .002); k = np.where(dp, k, 9.0); c = np.where((k < 0)[:, None], rgb("#4f98a0"), c); c = lerp(c, TT, .8 * g(k, .0011)); X_, Y_ = x + .1140, y - .938; u_ = nrm(A(.60, .80, 0)); s_ = X_ * u_[0] + Y_ * u_[1]; r = np.abs(X_ * u_[1] - Y_ * u_[0]); k = np.where(dp, np.maximum(np.abs(s_) - .0185, r - .0026), 9.0); c = np.where((k < 0)[:, None], JT * 1.05, c); c = lerp(c, TT, .8 * g(k, .0011))
        k = np.where(~dp, H(x + .042, y - .890, .0110, .0068, .002), 9.0); c = np.where((k < 0)[:, None], rgb("#3f8a92"), c); c = lerp(c, TT, .8 * g(k, .0011)); k = np.where(~dp, np.abs(x + .082 - .10 * np.sin((y - 1.02) * 70) * .05) + 9 * (np.abs(y - 1.018) > .018), 9.0); c = lerp(c, JT * 1.25, .7 * g(k, .0016))
        n, s, a, j, il = ruas_lengan(P, .100)[0]; wn = lipat_kain(np.tile(JK, (len(P), 1)), np.sin(a * 3 + s * 52 + 1.6 * np.sin(s * 50)), .72, 1.20); wn = np.where((s > .172)[:, None], JT, wn); wn = lerp(wn, TT, .85 * g(s - .172, .0013)); wn = lerp(wn, TT, .7 * g(s - .030 - .006 * np.cos(a), .0011)); wn = lerp(wn, TT, .45 * g(np.abs(np.abs(a) - math.pi) * .06, .0010)); return np.where((il & (s > .026))[:, None], wn, c), pj
    def kerah_c(P, N, b):
        u, v = b["uvp"].T; v = v % 2; hw, hh = b["uk"]; t = math.pi + u * (math.pi - 1.16 + .58 * v ** .8); dl = (N[:, 0] * np.sin(t) + N[:, 2] * np.cos(t)) < 0; d = np.minimum((1 - np.abs(u)) * hw, np.minimum(v, 1.2 - v) * hh); lr_ = np.tile(JK * .96, (len(P), 1)) * (1.14 - .22 * v)[:, None]; lr_ = lerp(lr_, JT, .45 * np.exp(-((u * 3.1) / .9) ** 2 - ((v - .22) / .16) ** 2)); lr_ = lerp(lr_, TT, .7 * g(d - .0070, .0011)); lr_ = lerp(lr_, TT, .6 * g(v * hh - .058, .0011) * (np.abs(u) < .8)); dm = ramp(np.clip(v, 0, 1), [(0, "#3fa3a8"), (.55, "#2f858c"), (1, "#235f68")]); dm = lerp(dm, rgb("#55c0c2"), .35 * sst(np.sin(u * 30 + v * 6), .6, 1)); dm = lerp(dm, TT, .7 * g(d - .0060, .0011)); return np.where(dl[:, None], dm, lr_), np.where(dl[:, None], dm * .20, 0)
    def putih(pola=None, tepi=.0042, w=PT): return cat_pelat(w, None, None, tepi, .50, pola)
    def lampu(*L_):                                                       # jendela toska pada pelat: (x, y dari atas, setengah lebar, setengah tinggi, putar derajat)
        def f(c, u, v, X_, Y_, d):
            for x0, y0, a_, b_, r in L_: A_, B_ = X_ - x0, Y_ - y0; cr, sr = cos(rad(r)), sin(rad(r)); k = H(A_ * cr + B_ * sr, -A_ * sr + B_ * cr, a_, b_, min(a_, b_) * .45); c = np.where((k < 0)[:, None], TS, c); c = lerp(c, TT, .85 * g(k - .0006, .0011)); f.m.append(k)
            return c
        f.m = []; return f
    def pelat_lampu(L_, lagi=None, w=PT, tepi=.0042):
        def f(P, N, b):
            q = lampu(*L_); pj = np.zeros((len(P), 3)); pt = (lambda c, u, v, X_, Y_, d: q(lagi(c, u, v, X_, Y_, d) if lagi else c, u, v, X_, Y_, d)); c = putih(pt, tepi, w)(P, N, b)
            if q.m: pj = np.clip(-np.min(q.m, 0) / .0008, 0, 1)[:, None] * TS * .55
            return c, pj
        return f
    def bahu_p(c, u, v, X_, Y_, d): c = lerp(c, PB * 1.02, .75 * sst(Y_ - .070 - .30 * np.abs(X_), 0, .004) * (np.abs(X_) < .060)); c = lerp(c, TT, .6 * g(Y_ - .070 - .30 * np.abs(X_), .0010)); c = lerp(c, TT, .55 * g(Y_ - .036, .0009) * (np.abs(X_) < .030)); return lerp(c, PB, .5 * sst(np.abs(u), .72, 1.0))
    def lengan_p(c, u, v, X_, Y_, d): c = lerp(c, PB, .7 * sst(np.abs(X_) - .020 - .1 * Y_, 0, .003)); return lerp(c, TT, .55 * g(np.abs(X_) - .0205 - .1 * Y_, .0010))
    def layar(isi):
        def f(P, N, b):
            u, v = b["uvp"].T; v = v % 2; hw, hh = b["uk"]; X_, Y_ = u * hw, v * hh; c = putih(None, .0044)(P, N, b); pj = np.zeros_like(c); X2 = X_ + .004; c = lerp(c, PB * 1.02, .75 * sst(np.abs(X_) - .036 + .10 * Y_, 0, .003)); c = lerp(c, TT, .6 * g(np.abs(X_) - .036 + .10 * Y_, .0010)); k0 = H(X2, Y_ - .0240, .0068, .0078, .003); c = np.where((k0 < .0030)[:, None], PB * .9, c); c = lerp(c, TT, .8 * g(k0 - .0030, .0010)); c, pj = nyala_isi(c, pj, k0)
            if not isi:
                k = H(X2, Y_ - .090, .0026, .0440, .002); c, pj = nyala_isi(c, pj, k); kb = np.hypot(X2 + .0200, Y_ - .046) - .0044; c = lerp(c, TT, .85 * g(kb, .0011)); c = lerp(c, TT, .8 * g(np.hypot(X2 + .0200, Y_ - .046) - .0016, .0009)); return c, pj
            w_ = np.interp(Y_, [.046, .054, .066, .126, .136], [.0080, .0135, .0150, .0120, .0070]); k = np.maximum(np.abs(X2) - w_, np.abs(Y_ - .0910) - .0450); c = np.where((k < .0034)[:, None], PB * .78, c); c = lerp(c, TT, .8 * g(k - .0034, .0010)); m = k < 0; sc = ramp(np.clip((Y_ - .046) / .09, 0, 1), [(0, "#3fb6c6"), (.5, "#57cfdb"), (1, "#3aa6b8")]); c = np.where(m[:, None], sc, c); pj = np.where(m[:, None], sc * .42, pj); WT = rgb("#d8fbff")
            def putihkan(q, r=.0009, kk=.8): nonlocal c, pj; t = np.clip(1.4 - np.abs(q) / r, 0, 1) * m * kk; c = lerp(c, WT, t); pj = pj + (t * .35)[:, None] * WT
            for y0 in (.0730, .1020): putihkan(H(X2, Y_ - y0, .0060, .0060, .002)); putihkan(np.where(H(X2, Y_ - y0, .0024, .0024, .001) < 0, 0, 9))
            putihkan(np.where(np.abs(X2) < .0070, Y_ - .0875, 9)); putihkan(np.where((np.abs(X2 + .002) < .0055) & (np.abs(Y_ - .1180) < .006), ((Y_ / .0034) % 1 - .5) * .0034, 9), .0006); putihkan(np.where(np.abs(X2) < .0055, Y_ - .0590, 9), .0008); c = lerp(c, TT, .8 * g(k, .0010)); return c, pj
        return f
    def untai_c(P, N, b): c = ramp(np.clip((P[:, 1] - 1.19) / .25, 0, 1), [(0, "#3a9ba4"), (.45, "#2f8692"), (1, "#2c6a7e")]); c = lerp(c, rgb("#5cc0c6"), .40 * np.exp(-((P[:, 1] - 1.400) / .018) ** 2)); return lerp(c, c * .72, .35 * sst(np.sin(P[:, 0] * 900 + P[:, 1] * 60), .3, .9))
    def kerah_p(c, u, v, X_, Y_, d): return lerp(c, TT, .5 * g(np.abs(X_) - .030 - .3 * Y_, .0010))
    def belikat_p(c, u, v, X_, Y_, d): e = Y_ - .066 - .018 * np.sin(u * 2.6); c = lerp(c, PB, .85 * sst(e, 0, .004)); c = lerp(c, TT, .65 * g(e, .0011)); e2 = X_ - .010 - .4 * (Y_ - .04); c = lerp(c, TT, .5 * g(np.where(Y_ < .066, e2, 9), .0010)); return lerp(c, rgb(PT) * 1.10, .5 * np.exp(-(((X_ + .012) / .018) ** 2 + ((Y_ - .038) / .016) ** 2)))
    def lutut_p(c, u, v, X_, Y_, d): e = np.abs(u) - .42 - .20 * np.abs(2 * v - 1); c = lerp(c, PB, .80 * sst(e, 0, .06)); c = lerp(c, TT, .5 * g(e * .05, .0010)); k = H(X_, Y_ - .094, .0100, .0090, .002); c = np.where(((k < 0) & (Y_ < .1035))[:, None], PB * 1.06, c); c = lerp(c, TT, .7 * g(k, .0010) * (Y_ < .1035)); k = H(X_, Y_ - .0060, .0110, .0050, .002); c = lerp(c, TT, .7 * g(k, .0010)); kb = np.hypot(X_ - .0300, Y_ - .058) - .0042; return lerp(c, TT, .8 * g(kb, .0010))
    def betis(P, N, b):
        u, v = b["uvp"].T; v = v % 2; sd = sd_kaki(P); x, y, z = P.T; a = u * math.pi; k = np.abs(a); SL = rgb("#4a5260"); c = np.tile(SL, (len(P), 1)) * (1.10 - .16 * v + .06 * np.cos(a * 3))[:, None]; pj = np.zeros_like(c); bw = k > 1.95
        yb = .262 + .016 * np.abs(np.sin(k * 3)); c = np.where(((y < yb) & bw)[:, None], rgb("#343a45") * 1.0, c); c = lerp(c, TT, .8 * g(np.where(bw, y - yb, 9), .0013)); kp = H((math.pi - k) * .060, y - .246, .0150, .0080, .002); c = lerp(c, TT, .8 * g(np.where(bw, kp, 9), .0011)); c = lerp(c, TT, .8 * g((k - 1.95) * .058 - .10 * np.maximum(0, .30 - y), .0012))
        e = (k - .42 - 2.2 * np.maximum(0, y - .270)) * .058; c = lerp(c, SL * 1.18, .6 * sst(e, 0, .003) * (k < 1.95) * (y > .215)); c = lerp(c, TT, .75 * g(np.where(k < 1.95, e, 9), .0011)); lk = np.maximum(np.abs((k - .62) * .058 - .30 * (y - .262)) - .0022, np.abs(y - .262) - .0160); c, pj = nyala_isi(c, pj, lk); kb = np.hypot((k - 1.05) * .058, (y - .322) * .7) - .0042; c = np.where((kb < 0)[:, None], rgb("#20242b"), c); c = lerp(c, TT, .8 * g(kb, .0010)); d = np.minimum(v, 1 - v) * .2; c = lerp(c, rgb("#6a7382"), .55 * g(d - .0020, .0024)); return lerp(c, TT, .6 * g(d - .0052, .0010)), pj
    def bot_(P, N, b): x, y, z = P.T; sd = sd_kaki(P); u = x - sd * LP; c = lipat_kain(np.tile(rgb("#383f49"), (len(P), 1)), np.sin(y * 140 + 30 * z) * np.exp(-((y - .110) / .03) ** 2), .70, 1.25); k = np.maximum(np.abs(u) - .021, np.abs(z - .052) - .013); c = lerp(c, TT, .75 * g(k, .0011) * (y < .11)); return lerp(c, TT, .7 * g(z + .030 - .25 * (y - .05), .0012) * (y < .12))
    def sarung_s(P, N, b): R, c0 = b["lokal"]; q = (P - c0) @ R; a_, h, _ = b["uk"]; c = np.tile(rgb("#45474a"), (len(P), 1)) * (1.0 + .14 * q[:, 1] / h + .05 * np.sin(P @ A(120, 90, 140)))[:, None]; d = np.minimum(a_ - np.abs(q[:, 0]), h - np.abs(q[:, 1])); return lerp(c, rgb("#22242a"), .7 * g(d - .0060, .0011))
    def bantal(P, N, b): R, c0 = b["lokal"]; q = (P - c0) @ R; c = np.tile(rgb("#4a4c4d"), (len(P), 1)) * (1.05 + 3 * q[:, 1])[:, None]; f = (q[:, 1] / .0125) % 1; return lerp(c, rgb("#26282c"), .75 * g(np.minimum(f, 1 - f) * .0125, .0012) * (np.abs(q[:, 0]) < .0125))
    def rits(P, N, b): f = (P[:, 1] / .0052) % 1; return np.where((f < .5)[:, None], rgb("#9aa0a8"), rgb("#4c525b"))
    def rangk(P, N, b): c = np.tile(rgb("#22333f"), (len(P), 1)); d = P - CR; az = np.arctan2(d[:, 0], d[:, 2]); q = np.sin(az * 46) * .0024; m = np.abs(d[:, 1] - .040 - q * np.sign(np.sin(az * 23))) < .0016; c = np.where(m[:, None], TS * .9, c); return c, np.where(m[:, None], TS * .4, 0 * c)
    def saku_j(c, u, v, X_, Y_, d): k = np.abs(X_ + .004 - .006 * np.sin(Y_ * 160)) + 9 * (np.abs(Y_ - .052) > .012); c = np.where((k < .0030)[:, None], rgb("#4f98a0"), c); return lerp(c, TT, .7 * g(k - .0032, .0009))
    for n, f in dict(baju=baju_c, leher_baju=leher_c, celana=celana_c, jaket=jaket_c, kerah=kerah_c, toska_nyala=toska, untai_toska=untai_c, putih_kerah=putih(kerah_p), putih_kecil=putih(None, .0036), nila_pelat=cat_pelat("#414a61", None, None, .0032, .5), putih_atas=pelat_lampu([(0, .030, .0105, .0120, 0), (.0300, .0300, .0034, .0085, -28)]), putih_belikat=putih(belikat_p), putih_tengah=pelat_lampu([(0, .058, .0155, .0052, 0)]), putih_bahu=pelat_lampu([(-.0300, .0300, .0050, .0100, 24), (.0330, .0330, .0044, .0088, -20), (.0560, .0480, .0036, .0060, 10), (0, .1060, .0190, .0110, 0)], bahu_p), putih_lengan=putih(lengan_p), putih_sarung=cat_baja(PT, .12), putih_dalam=putih(lambda c, u, v, X_, Y_, d: lerp(lerp(c, PB, .55 * (np.abs(u) < .45)), TT, .55 * g((np.abs(u) - .45) * .09, .0010))), layar_kiri=layar(True), layar_kanan=layar(False), putih_tangan=putih(None, .0040, "#a9adb5"), pelat_siku=cat_pelat("#7f8690", None, None, .0070, .5), ruas=cat_baja("#727983", .2), lutut=cat_pelat("#9a9fa8", None, None, .0038, .5, lutut_p), zirah_betis=betis, bot=bot_, sol=cat_sol("#3f444b", "#1e2126"), manset_bot=cat_kulit("#4a515d"), tali_bot=cat_kulit("#4d5561"), ujung_bot=cat_pelat("#3b5a68", None, None, .0036, .5), tali=cat_kulit("#484a4c"), sabuk=cat_kulit("#525350"), sabuk_pelat=cat_kulit("#4c4e4d"), kulit_kantong=cat_kulit("#4c4e4f"), klip=cat_klip("#656d78", "#3a3f48"), bantalan=bantal, pelat_paha=cat_pelat("#4b4f54", None, None, .0060, .5), sarung_senjata=sarung_s, ritsleting=rits, rangkaian=rangk, saku_jaket=cat_pelat("#2c3f4e", None, None, .0042, .5, saku_j), tutup_saku=cat_pelat("#2f4453", None, None, .0042, .5), tangan=cat_tangan(KULIT, .48, "#2e323b")).items(): cat_fungsi(n, f)

def pinggang_ramping(k=.13, yc=.888, l=.062):
    """pinggang dikecilkan sesudah semua lapisan dan benda di sabuk terpasang, jadi tidak ada yang melayang"""
    ib = [IX["badan"], IX["pinggul"]]
    for b in TK.B:
        V, W = b["V"], lebarkan(b["W"]); w = W[:, ib].sum(1) * (np.abs(V[:, 0]) < .22); e = np.exp(-((V[:, 1] - yc) / l) ** 2) * w; V = V.copy(); V[:, 0] *= 1 - k * e; V[:, 2] = .006 + (V[:, 2] - .006) * (1 - k * .62 * e); b["V"] = V
def bentuk():
    warna(); kulit(); rambut_chiaki(); implan(); baju(); zirah_punggung(); jaket_(); tali_(); bahu_(); siku_(); sarung_(); sabuk_(); paha_(); kaki_(); tangan(warna="tangan"); pinggang_ramping()

try: from jurus import gerak, EFEK_SENDIRI
except ImportError:
    def gerak(): klip_siap("Diam", "Jalan")
