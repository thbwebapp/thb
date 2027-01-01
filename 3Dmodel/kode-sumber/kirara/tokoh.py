# Kirara (雲雀, burung branjangan) - pendekar pedang langit: rambut pendek cokelat abu berlapis seperti bulu dengan jambul dan ujung krem, mata biru langit, kerah bulu, pelindung bahu dari bulu, jubah ekor burung bermotif awan, atasan silang putih, pelindung lengan biru, obi berlambang sayap, hakama panjang bergradasi langit, bot putih, pedang tipis bergagang sayap. Rancangan sendiri, tanpa gambar acuan.
from bagian_siap import *; import tokoh_ukuran as TU_; from tokoh_ukuran import MULUT, T_SARUNG, BIL, TSU
import lukisan as L_; import lukis
NAMA = "Kirara"; VERSI = "1.0"
UKURAN = dict(tinggi=1.60, kepala=.870, kaki=1.12, badan=1.03, lengan=1.07, bahu=1.00, pinggul=1.00)
EFEK = dict(utama="#6cc4ff", terang="#eefaff", kedua="#ffd873", percik="#c6ecff", inti="#ffffff")
KULIT = "#fbe2d0"; sin, cos, rad = math.sin, math.cos, math.radians; g_ = garis_tipis

# ================================================================= rambut pendek seperti bulu, jambul, bulu hias
CR_ = A(0, 1.366, -.010); naik_ = lambda V: -.30 * sst(np.linalg.norm((V - CR_) * A(1, .94, .94), axis=1), .1430, .1760); naik_p = lambda V: -.026 * sst(-V[:, 1], -1.300, -1.262)
def rambut_kirara():
    rambut_dasar((28, 22, 2, -16, -38, -46)); g = np.random.default_rng(61); j = lambda k=1.0: g.uniform(-1, 1) * k
    tengkuk(1.222, 13, 1.02, .008, 23, 84, 276, naik_warna=lambda V: -.03 * sst(-V[:, 1], -1.27, -1.235))
    for i, az in enumerate(np.linspace(88, 272, 11)): duri(az + j(3), 30, -12 + j(4), .060 + j(.006), -.62, 1.02, .22 * j(), 0, .001, .62, naik_warna=naik_)                       # lapis bawah: ujung melentik ke luar
    for i, az in enumerate(np.linspace(72, 288, 11)): duri(az + j(4), 54, 8 + j(4), .064 + j(.008), -.34, 1.10, .26 * j(), 0, .005, .60, naik_warna=naik_)
    for i, az in enumerate(np.linspace(58, 302, 10)): duri(az + j(5), 74, 30 + j(5), .066 + j(.008), -.12, 1.12, .24 * j(), 0, .009, .58, naik_warna=naik_)
    for i, az in enumerate((96, 138, 180, 222, 264)): duri(az + j(6), 88, 54 + j(5), .062 + j(.008), .10, 1.05, .20 * j(), 0, .012, .55, naik_warna=naik_)
    # jambul branjangan: tiga helai tegak melengkung ke belakang
    nj = lambda V: -.34 * sst(-V[:, 2], .030, .085)
    for P_, w in (([bl(0, 72, .006), (.000, 1.510, .020), (-.002, 1.545, -.012), (.000, 1.568, -.056), (.002, 1.574, -.104), (.003, 1.562, -.142)], .0165), ([bl(30, 76, .006), (.020, 1.506, .004), (.034, 1.534, -.024), (.045, 1.550, -.064), (.051, 1.548, -.106), (.053, 1.532, -.134)], .0135), ([bl(-30, 76, .006), (-.020, 1.506, .004), (-.033, 1.532, -.024), (-.044, 1.545, -.062), (-.051, 1.540, -.100), (-.054, 1.522, -.126)], .0135)): rambut("jambul", P_, [.007, w, w * 1.05, w * .92, w * .52, .0004], [.006, w * .46, w * .40, w * .32, w * .20, .0004], 24, bobot_=kep, acuan=lambda p: A(0, .9, .45), naik_warna=nj)
    poni_runcing([(-62, -72, -.1060, 1.256, .0160, -.010, .002), (-51, -60, -.0960, 1.300, .0180, -.014, .005), (-38, -45, -.0760, 1.334, .0185, -.016, .001), (-25, -29, -.0500, 1.346, .0180, -.014, .005), (-12, -14, -.0260, 1.330, .0185, -.010, .001), (1, 2, .0010, 1.348, .0165, .010, .005), (13, 17, .0250, 1.328, .0185, .014, .001), (26, 32, .0520, 1.342, .0180, .016, .005), (39, 47, .0770, 1.326, .0185, .016, .001), (52, 61, .0970, 1.292, .0175, .014, .005), (64, 74, .1060, 1.248, .0155, .010, .002)], pusat=-12, pilin=.55, tipis=.9, naik_warna=naik_p)
    for sd in (-1, 1):                                                      # helai pembingkai wajah sampai dagu
        rambut("rambut_smp", [bl(sd * 66, 34, .010), bl(sd * 72, 14, .0120), (sd * .1170, 1.318, .036), (sd * .1180, 1.266, .038), (sd * .1080, 1.214, .050), (sd * .0980, 1.184, .062)], [.010, .0150, .0150, .0130, .0085, .0006], [.005, .008, .008, .007, .005, .0006], 20, bobot_=kep, naik_warna=lambda V: -.05 * sst(-V[:, 1], -1.290, -1.235))
        duri(sd * 84, 20, -14, .046, -.50, .86, sd * .1, .10, .002, .5, naik_warna=naik_)
def hiasan_kepala():
    """dua bulu langit, cakram matahari, dan manik di telinga kiri; anting kecil di telinga kanan"""
    p = bl(74, 12, .020); o = nrm(luar(p) + A(.2, 0, .2))
    for d, pj, lb, w in ((A(.30, -.62, -.72), .125, .0165, "bulu_biru"), (A(.42, -.20, -.88), .108, .0150, "bulu_putih"), (A(.20, -.92, -.30), .088, .0130, "bulu_putih")): bulu_hias("bulu_hias", p + nrm(d) * .006, nrm(d), o, pj, lb, "kepala", w, .10, .0026)
    R = arah(o); jaring("cakram", putar_jaring([(0, -.003), (.0135, -.003), (.0145, .0005), (.0125, .0030), (.0080, .0032), (.0074, .0018), (0, .0024)], p + o * .0045, 24, R), "kepala", "emas", 42, garis=.0009); jaring("permata", elip_jaring(p + o * .0068, (.0062, .0062, .0040), R[:, [0, 2, 1]], 8, 14), "kepala", "permata", garis=.0007)
    for i in range(8): a = TAU * i / 8; q = R @ A(cos(a), 0, sin(a)); jaring("sinar", helai([p + o * .0040 + q * .0130, p + o * .0036 + q * .0210], [.0034, .0004], [.0024, .0006], lambda _: o, 4, 5, 1.0), "kepala", "emas", garis=.0006)
    jaring("anting", gabung(elip_jaring(A(-.1070, 1.2830, -.0100), (.0036, .0036, .0036), None, 6, 9), putar_jaring([(0, 0), (.0040, -.006), (.0030, -.014), (0, -.019)], A(-.1074, 1.2790, -.0100), 10)), "kepala", "permata", garis=.0006)

# ================================================================= atasan silang, kerah bulu, obi
OB = [(1.00, .121, .108, .013), (.955, .1235, .1115, .012), (.905, .1225, .1120, .010), (.862, .1270, .1130, .008), (.82, .134, .119, .006)]; FO = kerucut(OB); FK = medan(kimono_f, (-.17, .80, -.12), (.17, 1.18, .15))
def baju():
    kimono("atasan", "kerah", "dalam", lengan=(.222, .222)); [b.update(rapat=1.7) for b in TK.B if b["nama"] == "kimono_atas"]; lengan_kulit(.200)
    for n, sd in SISI:                                                      # ujung lengan melebar, lalu pelindung lengan biru
        tabung_lengan(n, [(.150, .0470), (.160, .0510), (.200, .0580), (.238, .0660), (.246, .0665), (.246, .0620), (.205, .0520)], "lengan_lebar", "lengan_lebar", .0015, 34, rapat=1.9)
        prof = [(.234, .0360), (.236, .0418), (.262, .0428), (.300, .0405), (.340, .0362), (.368, .0345), (.374, .0340), (.374, .0290)]; tabung_lengan(n, prof, "pelindung", "pelindung", .0014, 34, rapat=2.0); gelang(n, .236, .250, (.0432, .0436), "emas", .0036, .006, "gelang_emas", .0010); gelang(n, .360, .372, (.0358, .0354), "emas", .0032, .006, "gelang_emas", .0010)
        r = lambda s: float(np.interp(s, [.26, .30, .34, .37], [.0428, .0405, .0362, .0345])); pelat_lengan("lambang_lengan", n, .262, .352, r, (.62, .30), "pelat_sayap", .0044, .0, .0016, .0006, .0080, .0200, rapat=2.2)
def kerah_bulu():
    """kerah dari bulu putih bersusun dua, terbuka di leher depan"""
    W = lambda V: campur(BADAN(V), satu(len(V), "kepala"), .14 * sst(V[:, 1], 1.15, 1.20))
    for baris, (n, y0, r0, pj, lb, mn, w) in enumerate(((17, 1.158, .0760, .070, .0185, .36, "bulu_abu"), (16, 1.176, .0670, .062, .0175, .16, "bulu_putih"))):
        for i in range(n):
            t = math.pi + (i / (n - 1) * 2 - 1) * (math.pi - .42 - .05 * baris); ft = .5 + .5 * cos(t); d = A(sin(t), 0, cos(t)); p = A(r0 * 1.12 * sin(t), y0 - .034 * ft ** 1.5, -.012 + r0 * 1.02 * cos(t) + .012 * ft); e = nrm(d * (.86 - .2 * ft) + A(0, -mn - .50 * ft, 0)); o = nrm(A(0, 1, 0) + d * (.35 + .5 * ft)); Q = keluarkan(p + e * pj, FK.atau(dada_(True, .006), .01), .010); e = nrm(Q - p); bulu_hias("kerah_bulu", p, e, o, np.linalg.norm(Q - p), lb, W, w, .06 * (1 if i % 2 else -1), .0036, .0011)
    p = A(0, 1.0960, permukaan_z(FK, 0, 1.096) + .012); jaring("bros", gabung(putar_jaring([(0, -.003), (.0150, -.003), (.0158, .0008), (.0130, .0034), (.0095, .0030), (0, .0030)], p, 24, arah(A(0, .12, 1)))), BADAN, "emas", 42, garis=.0010); jaring("permata", elip_jaring(p + A(0, .0006, .0040), (.0090, .0090, .0048), None, 9, 16), BADAN, "permata", garis=.0008)
    for s in (-1, 1):
        for k, (a, l) in enumerate(((8, .046), (-12, .040), (-32, .031))): d = A(s * cos(rad(a)), sin(rad(a)), -.10); jaring("bros", helai([p + d * .010, p + d * (l * .6) + A(0, .004, 0), p + d * l], [.0050, .0066, .0006], [.0028, .0030, .0006], lambda _: A(0, 0, 1), 8, 6, .8), BADAN, "emas", garis=.0008)
def obi_():
    W = lambda V: w_batang(V, .84, .905); lilit("obi", FO, .9060, .0860, .0010, .0070, "obi", W, 92, rapat=2.0); lilit("obi_lis", FO, .9530, .0110, .0050, .0060, "emas_kain", W, 84, rapat=1.4); lilit("obi_lis", FO, .8590, .0110, .0046, .0060, "emas_kain", W, 84, rapat=1.4); q = [titik_lilit(FO, t, .9060 + .0016 * sin(6 * t), .0100)[0] for t in np.linspace(0, TAU, 72, endpoint=False)]; jaring("tali_obi", pipa(np.array(q), .0050, m=8, acuan=keluar, tutup=True, halus=False, pipih=.8), W, "tali_putih", garis=.0009)
    p, o = titik_lilit(FO, 0, .9060, .0150); jaring("gesper_sayap", putar_jaring([(0, -.003), (.0140, -.003), (.0150, .0008), (.0125, .0036), (0, .0044)], p, 24, arah(o)), W, "emas", 42, garis=.0010); jaring("permata", elip_jaring(p + o * .0040, (.0072, .0100, .0045), None, 9, 14), W, "permata", garis=.0008)
    for s in (-1, 1):
        for k, (a, l, lb) in enumerate(((22, .066, .0076), (4, .060, .0074), (-14, .050, .0068), (-32, .038, .0060))): d = A(s * cos(rad(a)), sin(rad(a)), -.34); jaring("gesper_sayap", helai([p + d * .008, p + d * l * .6 + A(0, .004, .006), p + d * l + A(0, .002, .006)], [lb * .8, lb, .0006], [.0030, .0034, .0006], lambda _: A(0, 0, 1), 9, 7, .8), W, "emas", garis=.0008)
    # selempang berumbai di pinggul kanan
    a = titik_lilit(FO, -.86, .862, .0090)[0]; b = titik_lilit(FO, -.72, .862, .0120)[0]
    for k, (p0, dx, yb, lb, w) in enumerate(((a, -.040, .560, .0210, "selempang"), (b, -.006, .610, .0190, "selempang_putih"))): strip_kain("selempang", [p0, p0 + A(dx * .2, -.050, .016), p0 + A(dx * .55, (yb - .862) * .5, .034), p0 + A(dx, yb - .862, .050)], [lb * .55, lb * .85, lb, lb * 1.10], .0052, nrm(A(-.7, .1, .9)), "pinggul", w, (f"selempang_{k + 1}", (3, 14, 26), (20, 16)), ujung="runcing", batas=("badan", -.03, 1), rapat=1.6)

# ================================================================= hakama langit, bot
PR_ = [(.90, .118, .102, .009), (.84, .129, .113, .007), (.76, .148, .132, .004), (.68, .163, .147, .002), (.60, .176, .160, .001), (.50, .188, .172, 0), (.35, .210, .192, 0), (.15, .240, .220, 0)]; PB_ = PR_; NL = 14; HEM = .158
def hakama():
    def lp(th, y, v): u = (th / TAU * NL + .5) % 1; return .0130 * (.20 + .80 * v) * np.where(u < .86, u / .86 - .5, .5 - (u - .86) / .14)
    V, T, N, U = tabung_kain(.872, lambda t: HEM - .006 * cos(t), PR_, .0075, NL * 8, 17, lp, 50); bagian("hakama", V, T, N, w_kain_panjang(V, .80, .60), "hakama", uv2=U, rapat=1.5); TK.KAIN[:] = [(k, e, 150, 8.5, q, 40) if k.startswith("kain_") else (k, e, 95, 6.5, q, 48) if k.startswith("kain2_") else (k, e, *r, q_) for k, e, *r, q, q_ in TK.KAIN]; kaki("celana_dalam", y_bawah=.170, warna_pinggul="hakama_dalam")
def bot_():
    sepatu(.200, "bot", "sol", None, longgar=.0035)
    for n, sd in SISI:
        f = bentuk_bot(sd, .200, .0035); w = lambda V, sd=sd: w_kaki(V, sd); lilit("lis_bot", f, .190, .0130, .0006, .0046, "emas", w, 30, c=(sd * LP, -.007), rapat=1.1); lilit("tali_bot", f, .104, .0125, .0006, .0042, "pita_biru", w, 30, c=(sd * LP, -.006), rapat=1.1)
        q, o = titik_lilit(f, sd * 1.5, .108, .0060, (sd * LP, -.006)); [bulu_hias("bulu_bot", q, nrm(A(sd * .25, a, b)), A(sd, 0, 0), l, .0105, w, wr, .1, .0024) for a, b, l, wr in ((.55, -.85, .070, "bulu_biru"), (.10, -1, .060, "bulu_putih"))]

# ================================================================= pelindung bahu bulu dan jubah ekor burung
def bahu_bulu():
    for n, sd in SISI:
        BK, DK, OK_ = SENDI[n][0], ARAH[n], NORM[n]; t = tulang(f"zirah_bahu_{n}", f"bahu_{n}", BK); TK.KAKU.add(t); Z = A(0, 0, 1); FB = FK.atau(kapsul(BK, BK + DK * .16, .0520, .0490), .012)
        W = lambda V, n=n, t=t, BK=BK, DK=DK: campur(satu(len(V), t), satu(len(V), f"lengan_atas_{n}"), .65 * sst((V - BK) @ DK, .00, .10))
        for baris, (m, s0, pj, lb, sp, g, w) in enumerate(((6, .034, .098, .0200, 1.16, .0050, "bulu_biru"), (6, .014, .082, .0195, 1.10, .0095, "bulu_langit"), (5, .006, .062, .0195, 1.04, .0140, "bulu_putih"))):
            for i in range(m):
                a = (i / (m - 1) * 2 - 1) * sp; q = OK_ * cos(a) + Z * sin(a); p = BK + DK * s0 + q * (.0520 + g); d = nrm(DK * .92 + q * (.20 + .05 * baris) + Z * sin(a) * .30); bulu_hias("bulu_bahu", p, d, nrm(q - d * (q @ d)), pj * (1 - .12 * abs(a)), lb, W, w, .05 * np.sign(a) if a else 0, .0040, .0012)
        def cap(u, v, BK=BK, DK=DK, OK_=OK_, FB=FB, sd=sd): a = u * 1.22; k = abs(u); q = OK_ * cos(a) + Z * sin(a); s = (.050 - .012 * k ** 2) * v - .016; e = BK + DK * s + q * (.0745 - .0035 * (1 - v)); pk = A(sd * (.100 + .004 * k), 1.152 - .030 * k ** 1.8, .056 * u - .004); h_ = float(sst(v, 0, .60)); return keluarkan(pk * (1 - h_) + e * h_, FB, .0120), nrm(q * (.4 + .6 * v) + A(0, 1 - v, .2 * u))
        papan("pelat_bahu", cap, 21, 11, .0060, W, "pelat_bahu", 60, garis=.0015, uk=(.066, .066), rapat=2.2); p, o = cap(0, .60); jaring("permata", elip_jaring(p + o * .0040, (.0085, .0085, .0050), bingkai(o), 9, 14), W, "permata", garis=.0008)
def jubah_burung():
    """jubah dari bahu ke bahu; ujungnya bercabang seperti ekor burung"""
    at = lambda u: A(.1120 * (2 * u - 1), 1.1480 - .018 * abs(2 * u - 1) ** 2, -.090 + .046 * abs(2 * u - 1) ** 3)
    def bw(u): k = abs(2 * u - 1); y = float(np.interp(k, [0, .18, .42, .68, .88, 1.0], [.700, .610, .430, .345, .410, .520])); return A(.330 * (2 * u - 1), y, -.330 + .100 * k ** 2)
    jubah_bahu("jubah", at, bw, "jubah", nu=49, nv=33, tebal=.0080, garis=0, kaku=(34, 34, 36), lipat=3.0, dalam=(.0040, .0150), punggung=.026, atas=lambda V: BADAN(V), mulai=((.05, .20), (.30, .48), (.60, .78)), rapat=1.5)
    for sd in (-1, 1): p = A(sd * .104, 1.130, -.060); jaring("kancing_jubah", putar_jaring([(0, -.004), (.0120, -.004), (.0126, .0006), (.0100, .0032), (0, .0036)], keluarkan(p, FK, .0160), 18, arah(nrm(A(sd * .5, .7, -.5)))), BADAN, "emas", 42, garis=.0009)

# ================================================================= pedang Sayap Fajar
def pedang_sayap():
    """bilah lurus tipis bermata dua, pelindung dua sayap tiga bulu, gagang berlilit biru, pommel cincin emas dengan bulu kecil"""
    E_ = lambda pr, seg=16, a=.90, b=1.08: (lambda J: (J[0] * A(a, 1, b), J[1], J[2]))(putar_jaring(pr, (0, 0, 0), seg)); X = lambda p: A(1, 0, 0)
    bil = bilah_([(.006, -.0150, .0150, .0034), (.030, -.0155, .0155, .0034), (BIL * .72, -.0130, .0130, .0030), (BIL * .90, -.0100, .0100, .0024), (BIL, -.0006, .0006, .0004)], TSU, mata=2, k=26); gag = E_([(0, -.122), (.0112, -.121), (.0118, -.08), (.0110, -.02), (.0114, .04), (.0122, .070), (0, .071)])
    em = [E_([(0, -.140), (.0070, -.138), (.0130, -.130), (.0136, -.122), (.0128, -.116), (0, -.115)], 14), E_([(.008, .062), (.0150, .063), (.0160, .074), (.008, .075)], 14), cin(A(0, -.151, 0), .0105, np.stack([A(0, 0, 1), A(0, 1, 0), A(1, 0, 0)], 1), .0026, 16)]
    for s in (-1, 1):
        for k, (a, l, lb) in enumerate(((30, .078, .0100), (6, .070, .0098), (-20, .054, .0088))): d = A(0, sin(rad(a)), s * cos(rad(a))); c = A(0, TSU - .006 - .003 * k, s * .006); em.append(helai([c, c + d * l * .40 + A(0, .003, 0), c + d * l * .75 + A(0, .006, 0), c + d * l + A(0, .014, 0)], [lb * .75, lb, lb * .86, .0006], [.0056, .0060, .0044, .0006], X, 11, 7, .8))
    em.append(helai([A(0, TSU - .026, 0), A(0, TSU - .004, 0), A(0, TSU + .022, 0), A(0, TSU + .040, 0)], [.0090, .0175, .0120, .0006], [.0080, .0090, .0072, .0006], X, 10, 8, 1.0)); gm = gabung(*[elip_jaring(A(s * .0085, TSU - .002, 0), (.0034, .0090, .0070), None, 8, 12) for s in (-1, 1)])
    bl2 = [(nm, helai([A(0, -.158, 0), A(.004 * s, -.190, .006 * s), A(.002 * s, -.232, .016 * s)], [.0070, .0110, .0006], [.0030, .0034, .0006], X, 9, 7, .8), w, 180, True) for nm, s, w in (("bulu_pommel", 1, "pommel_biru"), ("bulu_pommel", -1, "pommel_putih"))]
    ya, yb_ = TSU + .012, TSU + BIL + .044
    def sr(a, b, w0, d0, n=10, k=1.0): q = np.linspace(a, b, n); wd = np.interp(q, [ya, yb_ - .060, yb_ - .020, yb_], [w0, w0 * .86, w0 * .70, .004]) * k; return helai([(0, y, 0) for y in q], list(wd), list(np.interp(q, [ya, yb_ - .020, yb_], [d0, d0 * .85, .004]) * k), X, n, 11, 1.0)
    sg = gabung(sr(ya - .002, ya + .026, .0225, .0118, 5, 1.16), sr(yb_ - .070, yb_ + .002, .0225, .0118, 9, 1.16), sr(ya + .120, ya + .134, .0222, .0116, 4, 1.16)); pasang_pedang(TU_, [("bilah", bil, "bilah", 25, False), ("gagang", gag, "gagang", 60, True), ("emas_pedang", gabung(*em), "emas", 45, True), ("permata", gm, "permata", 40, True)] + bl2, [("sarung_pedang", sr(ya, yb_ - .010, .0225, .0118, 20), "sarung_langit"), ("sarung_emas", sg, "emas")])
    R, o = TU_.rangka_pedang(), MULUT; p = o + T_SARUNG * .115 + R[:, 2] * .016; t = tulang("rumbai_sarung", "sarung", p, (.01, -.12, 0), 16, 2.8, .8, 60, batas=("badan", -.02, 1)); jaring("tali_sarung", gabung(tali_pilin(kurva([p, p + A(.004, -.020, .006), p + A(.004, -.045, .006)], 8), .0034)), t, "tali_putih", garis=.0008); jaring("rumbai", rumbai(p + A(.004, -.045, .006), .060, .0066), t, "rumbai", 55, garis=.0010, pusat=p + A(.004, -.045, .006))

# ================================================================= warna
def warna():
    lukis.acak(523); g = g_
    wajah(kulit=KULIT, iris="#3f93dc", iris_bawah="#c6f0ff", mata="anggun", bentuk=(.0848, 2.52, .76, 1.2035), pola="bintang", sorot="jendela", alis="#6b5749", alis_gaya="tegas", alis_tebal=.95, alis_miring=.16, hidung="kecil", mulut="senyum", rona_pipi=.24, garis_mata="#3a2c2c", tinggi_mata=1.05)
    warna_rambut("#8d7564", ujung="#f1e6d4", y_ujung=1.262, kilau="#d9c3a8", y_bawah=1.16, sorot="#9e8572", serat=.75)
    cat_polos(emas="#c9a04a", emas_kain="#c9a04a", tali_putih="#eef3f8", permata="#58b8f2", hakama_dalam="#1f3f74", dalam="#3f86cc", sol="#5a4638", celana_dalam="#2c5796", pita_biru="#3a78c2", sinar="#c9a04a", pommel_biru="#5a9cd8", pommel_putih="#f3f8fc"); bahan("kilap", "emas", "permata", "bilah", "pelat_bahu", "pelat_sayap"); bahan("licin", "bot", "sarung_langit"); pijar(permata=("#58b8f2", .25))
    PT, BR, LG, EM = rgb("#f3f6fa"), rgb("#2f66ae"), rgb("#8fc8ee"), rgb("#c9a04a"); TT = rgb("#1b3358"); KJ, KH, KS = L_.jubah(), L_.hakama(), L_.sarung()
    for n_, w0, w1, pt in (("bulu_biru", "#2f6ab4", "#8fd0f4", (.55,)), ("bulu_langit", "#6fb2e4", "#e6f5fd", (.50,)), ("bulu_putih", "#ffffff", "#c9dff0", ()), ("bulu_abu", "#dfe9f2", "#9fc0dc", ())): cat_fungsi(n_, cat_bulu(w0, w1, pt or None, "#c9a04a" if n_ != "bulu_putih" else "#a9bccd", .66, .35))
    def atasan_c(P, N, b):
        x, y, z = P.T; f = np.sin(7 * np.arctan2(np.abs(x), z) + 24 * y + 1.4 * np.sin(26 * y)); c = np.tile(PT, (len(P), 1)) * (1 - .15 * sst(f, .35, .95))[:, None] + .0; c = lerp(c, rgb("#a9c4e2"), .35 * sst(f, .5, 1))
        q = (np.abs(x) * 1.0) / .030; r = (y * 1.0) / .024; k = np.floor(r) % 2; u = (q + .5 * k) % 1 - .5; v = r % 1; d = np.abs(np.hypot(u, v * .9 - .05) - .46); return lerp(c, rgb("#bcd6ee"), .40 * np.clip(1 - d / .045, 0, 1) * (v < .55))
    def lebar_c(P, N, b): n = "kanan" if P[:, 0].mean() < 0 else "kiri"; q = P - SENDI[n][0]; s = q @ ARAH[n]; a = np.arctan2(q[:, 2], q @ NORM[n]); c = np.tile(PT, (len(P), 1)) * (1 - .12 * sst(np.sin(a * 5 + s * 20), .4, 1))[:, None]; c = np.where((s > .222)[:, None], BR * 1.05, c); c = np.where(((s > .214) & (s < .222))[:, None], EM, c); return lerp(c, TT, .6 * g(s - .214, .0009) + .6 * g(s - .222, .0009))
    def pelindung_c(P, N, b): n = "kanan" if P[:, 0].mean() < 0 else "kiri"; q = P - SENDI[n][0]; s = q @ ARAH[n]; a = np.arctan2(q[:, 2], q @ NORM[n]); c = np.tile(BR, (len(P), 1)) * (1.05 - .18 * sst(s, .24, .37))[:, None]; u = a / TAU * 9; h = ((s / .030) % 1); d = np.abs(h - .5 - .38 * (1 - np.abs((u % 1) - .5) * 2) ** 2 + .1); c = lerp(c, LG, .55 * np.clip(1 - d / .07, 0, 1)); return lerp(c, TT, .55 * (np.abs(a) > 2.75) * g(np.sin(s * 260) * .01, .0035))
    def pelat_c(P, N, b): u, v = b["uvp"].T; v = v % 2; hw, hh = b["uk"] if b.get("uk") is not None else (.03, .09); c = np.tile(rgb("#eef2f7"), (len(P), 1)) * (1.05 - .18 * v)[:, None]; d = np.minimum((1 - np.abs(u)) * hw, np.minimum(v, 1 - v) * hh); c = np.where((d < .0042)[:, None], EM, c); c = lerp(c, rgb("#5a4420"), .75 * g(d - .0042, .0009)); k = np.abs(u); w_ = np.abs(v - .30 - .55 * k ** 1.3) * hh; s_ = np.abs(v - .55 - .38 * k ** 1.3) * hh; return lerp(c, rgb("#3a78c2"), .9 * (k < .78) * (np.clip(1.5 - w_ / .0016, 0, 1) + np.clip(1.5 - s_ / .0014, 0, 1)).clip(0, 1))
    def kerah_c(P, N, b): d = np.abs(b["sisi"](P) - b["ins"]); c = np.where((d < .0062)[:, None], EM, np.tile(BR * 1.0, (len(P), 1))); c = np.where((d < .0030)[:, None], rgb("#eef3f8"), c); return lerp(c, TT, .6 * g(d - .0062, .0009))
    def obi_c(P, N, b): a, v = b["uvp"].T; v = v % 2 if np.max(v) > 1.5 else v; x = (a * TAU) * .124; y = v * .043; c = np.tile(rgb("#234a8a"), (len(P), 1)) * (1.06 - .16 * np.abs(v))[:, None]; T_ = .046; u = (x / T_) % 1 - .5; w = y / .043; d1 = np.abs(np.hypot(u * 1.0, (w + .2) * .62) - .30); d2 = np.abs(np.hypot(u * 1.0, (w + .2) * .62) - .18); d3 = np.abs(np.hypot((u + 1) % 1 - .5, (w - .45) * .62) - .26); k = np.clip(1 - d1 / .035, 0, 1) + np.clip(1 - d2 / .030, 0, 1) + np.clip(1 - d3 / .030, 0, 1); return lerp(c, EM * 1.05, .75 * np.clip(k, 0, 1))
    def hakama_c(P, N, b):
        v = b["uvp"][:, 1]; Y = [p[0] for p in PR_][::-1]; ra, rb_, zc = (np.interp(P[:, 1], Y, [p[i] for p in PR_][::-1]) for i in (1, 2, 3)); a = np.arctan2(P[:, 0] / ra, (P[:, 2] - zc) / rb_); l = (a / TAU % 1 * NL + .5) % 1; c = KH.contoh(a * .20, P[:, 1]); c = c * (1.03 - .30 * (l > .86) + .08 * sst(l, .45, .80) * (l <= .86) - .13 * (1 - sst(l, .0, .22)) * (l <= .86))[:, None]; c = np.where((v > 1.5)[:, None], rgb("#8fb8dc"), c); e = (1 - v) * .72; c = np.where(((e > 0) & (e < .010) & (v < 1.5))[:, None], EM, c); return lerp(c, TT, .6 * g(e - .010, .0011) * (v < 1.5))
    def jubah_c(P, N, b): u, v = b["uvp"].T; bk = v < 1.001; v = v % 2; u = 1 - u; c = KJ.contoh(np.clip(u, 0, 1) * L_.LB, 1 - v); lp = np.sin(u * TAU * 3.0 + .6 + .7 * v); c = c * (1 + .07 * lp - .05 * (lp < -.6))[:, None]; dl = lerp(np.tile(rgb("#dfeefa"), (len(P), 1)), rgb("#f4c85e"), .55 * (1 - v)); c = np.where(bk[:, None], dl * (.94 + .06 * lp)[:, None], c); e = np.minimum(np.minimum(u, 1 - u) * .60, (1 - v) * .75); c = np.where((e < .0062)[:, None], EM, c); return lerp(c, TT, .6 * g(e - .0062, .0010))
    def sarung_c(P, N, b): q = lokal_(b, P); a = np.arctan2(q[:, 0], q[:, 2]) / TAU % 1; return KS.contoh(a * .12, q[:, 1] - .10)
    def bilah_c(P, N, b): q = lokal_(b, P); zz, y = np.abs(q[:, 2]), q[:, 1]; c = np.tile(rgb("#dcecf8"), (len(P), 1)); c = np.where((zz < .0032)[:, None], rgb("#7fb6e0"), c); c = np.where((zz > .0095)[:, None], rgb("#ffffff"), c); return lerp(c, rgb("#9fd4f6"), .45 * sst(y, .30, .66))
    def gagang_c(P, N, b): q = lokal_(b, P); return cat_lilit("#2f66ae", "#173462", .0115)(P, N, b)
    def bot_c(P, N, b): y = P[:, 1]; c = np.tile(rgb("#eef2f6"), (len(P), 1)) * (.90 + .12 * sst(y, .03, .12))[:, None]; sd = np.sign(P[:, 0].mean()); u = P[:, 0] - sd * LP; c = lerp(c, rgb("#9fb4c8"), .6 * g(np.abs(u) - .003, .0009) * (P[:, 2] > 0)); tp = P[:, 2] - .074; return np.where(((tp > 0) & (y < .075))[:, None], BR * 1.1, lerp(c, TT, .6 * g(tp, .0011) * (y < .075)))
    def selem(w0, w1):
        def f(P, N, b): u, v = b["uvp"].T; c = lerp(np.tile(rgb(w0), (len(P), 1)), rgb(w1), sst(v, .3, 1.0)); k = np.abs(u); c = np.where((k > .80)[:, None], EM, c); return lerp(c, TT, .5 * g((k - .80) * .02, .0009))
        return f
    for n_, f in dict(atasan=atasan_c, lengan_lebar=lebar_c, pelindung=pelindung_c, pelat_sayap=pelat_c, pelat_bahu=pelat_c, kerah=kerah_c, obi=obi_c, hakama=hakama_c, jubah=jubah_c, sarung_langit=sarung_c, bilah=bilah_c, gagang=gagang_c, bot=bot_c, selempang=selem("#2f66ae", "#8fc8ee"), selempang_putih=selem("#ffffff", "#cfe4f4"), rumbai=cat_rumbai("#3a78c2", "#a6d6f2", .060)).items(): cat_fungsi(n_, f)

def kepala_(): kulit(); rambut_kirara(); hiasan_kepala()
def bentuk(): warna(); kepala_(); baju(); kerah_bulu(); obi_(); hakama(); bot_(); bahu_bulu(); jubah_burung(); pedang_sayap(); tangan()
try: from jurus import gerak, EFEK_SENDIRI
except ImportError:
    def gerak(): klip_siap("Diam")
