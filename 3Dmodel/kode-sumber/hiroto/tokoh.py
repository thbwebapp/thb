# Hiroto - petarung baja: rambut perak cepak, pelat dada dan punggung, pelindung leher, pelindung bahu kiri, sarung lengan berpiston, celana kargo, bot berlapis baja. Dibuat dari gambar turnaround (depan, samping, belakang).
from baju_tempur import *
NAMA = "Hiroto"; VERSI = "1.0"
UKURAN = dict(tinggi=1.86, kepala=.805, kaki=1.14, badan=1.13, lengan=1.13, bahu=1.27, pinggul=1.06, tebal=1.13)
EFEK = dict(utama="#ffb04a", terang="#fff0d0", kedua="#9aa6bd", percik="#ffd27a", inti="#ffffff")
KULIT = "#f3cbab"

# ================================================================= rambut perak cepak runcing
def rambut_hiroto():
    rambut_dasar((30, 27, 14, -8, -40, -48)); g = np.random.default_rng(33)
    for az in np.linspace(98, 262, 11): k = g.uniform(-1, 1, 3); duri(az + 3 * k[0], 20, -34 + 3 * k[1], .020, -.35, .74, .12 * k[0], 0, -.010, .06)      # tengkuk cepak
    rambut_landak(54, .090, .0290, .50, (.45, 0, .15), .24, (195, 72), ((0, 42), (50, 30), (80, 20), (130, 2), (180, -6)), 8)
    poni_runcing([(-60, -70, -.1020, 1.338, .0165, -.012, .002), (-46, -56, -.0900, 1.366, .0180, -.016, .005), (-32, -44, -.0720, 1.350, .0190, -.018, .001), (-20, -28, -.0480, 1.384, .0180, -.018, .006), (-8, -14, -.0260, 1.358, .0190, -.014, .002), (6, 4, .0060, 1.382, .0170, -.014, .006), (18, 20, .0360, 1.356, .0190, .016, .002), (32, 38, .0620, 1.376, .0180, .016, .006), (45, 54, .0860, 1.350, .0180, .016, .001), (60, 70, .1020, 1.340, .0160, .012, .004)], pusat=8, pilin=.85, tipis=.9)

# ================================================================= kaus hitam, kulit, pelat dada dan punggung
FB = dada_(False, .0060); OB = [(1.00, .127, .114, .012), (.955, .1255, .1125, .011), (.905, .1240, .1105, .009), (.862, .1260, .1115, .008), (.82, .1330, .1180, .006), (.76, .1400, .1240, .004)]; FO = kerucut(OB); WR_ = lambda V: campur(WP(V), BADAN(V), .0)
def ketiak_r(P):
    q = P - SENDI["kanan"][0]; s = q @ ARAH["kanan"]; o = q - s[..., None] * ARAH["kanan"]; a = np.arctan2(o[..., 2], o @ NORM["kanan"]); return np.where(P[..., 0] < -.05, np.maximum(-.026 + .012 * np.cos(a) - s, np.linalg.norm(o, axis=-1) - .088), .05)
def badan_():
    lj = lambda sd: kapsul(SENDI["kiri" if sd > 0 else "kanan"][0], SENDI["kiri" if sd > 0 else "kanan"][0] + ARAH["kiri" if sd > 0 else "kanan"] * .18, .0630, .0640); HB = FB.atau(kerucut([(1.0, .127, .114, .012), (.93, .1255, .1115, .010), (.86, .1265, .1120, .008), (.80, .1340, .1190, .006)]), .02); FK = HB.atau(lj(1), .015)
    kain_tipis("kaus", FK, [ketiak_r, lambda P: P[..., 1] - .818, lambda P: mx(np.hypot(P[..., 0] / 1.05, P[..., 2] + .010) - .050, 1.10 - P[..., 1]), lambda P: np.where(P[..., 0] > .10, .134 - (P - SENDI["kiri"][0]) @ ARAH["kiri"], .05)], lambda V: campur(w_jubah(V, lj, HB, y=(.70, .60), ketiak=.03), satu(len(V), "kepala"), .08 * sst(V[:, 1], 1.14, 1.19)), "kaus", "kaus_dalam", rapat=2.0, halus_bobot=8)
    lengan_otot(("kanan",), k=1.13); lengan_otot(("kiri",), .122, 1.10)
    def lh(u, v): t2 = math.pi * u; y = 1.196 - .056 * v; a = .0490 + .0040 * v; return A(a * sin(t2), y, -.008 + a * 1.05 * cos(t2)), nrm(A(sin(t2), .1, cos(t2)))
    papan("kerah_hitam", lh, 33, 6, .0040, lambda V: campur(BADAN(V), satu(len(V), "kepala"), .30 * sst(V[:, 1], 1.14, 1.19)), "kerah_hitam", 60, garis=.0010, uk=(.15, .056), rapat=1.2)
    TPK = ((-.80, .12), (.80, .12), (-.70, .85), (.62, .88))
    def dada_pelat(sd, y0, y1):                                             # pelat bersudut: muka datar, tepi bawah dan atas miring ke dalam
        bev = lambda v: .0150 * max(0, (v - .60) / .40) ** 1.1 + .0090 * max(0, (.22 - v) / .22)
        def h(u, v): t = sd * (.035 + 1.125 * (u * sd * .5 + .5)); y = y0(u) + (y1(u) - y0(u)) * v; p, o = titik_lilit(FB, t, 1.046, .0175 - bev(v) - .006 * max(0, (.16 - (u * sd * .5 + .5)) / .16)); return A(p[0], y, p[2]), nrm(o + A(0, .55 * (v < .18) - .60 * (v > .64), 0))
        papan("pelat_dada", h, 21, 15, .0095, BADAN, "pelat_dada", 40, uk=(.066, .110), garis=.0016, rapat=1.7); return h
    for sd in (-1, 1):
        q = lambda a, b: (a, b) if sd > 0 else (-b, -a); y0 = lambda u, sd=sd: 1.118 - .014 * max(0, u * sd - .25) - .012 * max(0, -u * sd - .55); y1 = lambda u, sd=sd: 1.000 + .046 * max(0, u * sd - .1) ** 1.3 + .014 * max(0, -u * sd - .2); h = dada_pelat(sd, y0, y1); paku_di(h, [(sd * -.72, .10), (sd * .62, .14), (sd * .78, .70), (sd * -.80, .86)], BADAN, r=.0046, tebal=.0060)
        h = pelat_badan("pelat_punggung", FB, *((math.pi - 1.12, math.pi - .28) if sd > 0 else (math.pi + .28, math.pi + 1.12)), lambda u: 1.100 - .012 * abs(u), lambda u, sd=sd: .990 + .030 * max(0, -u * sd) ** 1.5, "pelat_dada", .0090, .0090, .0080, BADAN, 13, 11); paku_di(h, [(-.7, .12), (.7, .12), (0, .86)], BADAN, tebal=.0055)
    h = pelat_badan("pelat_perut", FB, -.98, .98, lambda u: 1.000 - .012 * abs(u) - .010 * max(0, 1 - abs(u) / .18), lambda u: .946 + .036 * abs(u) ** 1.4, "pelat_dada", .0092, .0060, .0080, WP, 25, 8); paku_di(h, [(-.62, .30), (.62, .30), (-.84, .50), (.84, .50)], WP, tebal=.0055)
    h = pelat_badan("pelat_tulang", FB, math.pi - .34, math.pi + .34, lambda u: 1.112 - .010 * abs(u), lambda u: .944 + .006 * abs(u), "pelat_dada", .0175, .0100, .0095, BADAN, 13, 15); paku_di(h, [(-.68, .07), (.68, .07), (-.74, .46), (.74, .46), (-.62, .93), (.62, .93)], BADAN, tebal=.0065)
    # pelindung leher: cincin terbuka di depan dan pelat dagu berlubang
    def lr(u, v): t2 = math.pi + u * (math.pi - .60); bk = .5 - .5 * cos(t2); y = (1.206 + .026 * bk) * (1 - v) + (1.118 + .022 * bk) * v; a = .0900 + .0040 * v - .0040 * (1 - v) * bk; return A(a * 1.02 * sin(t2), y, -.008 + a * cos(t2) + .010 * v * (1 - bk)), nrm(A(sin(t2), .10, cos(t2)))
    papan("pelindung_leher", lr, 41, 8, .0080, BADAN, "pelat_leher", 60, garis=.0016, uk=(.20, .090), rapat=1.7); paku_di(lr, [(-.90, .5), (.90, .5), (-.42, .5), (.42, .5)], BADAN, tebal=.0055)
    def dg(u, v): t2 = u * (.66 - .16 * v); y = 1.150 - .012 * abs(u) - .052 * v; a = .0980 + .0050 * v + .0040 * (1 - u * u); return A(a * sin(t2), y, -.004 + a * cos(t2)), nrm(A(sin(t2), .15, cos(t2)))
    papan("pelat_dagu", dg, 17, 8, .0080, BADAN, "pelat_dagu", 60, garis=.0015, uk=(.060, .052), rapat=1.9)
def tali_():
    for sd in (-1, 1):
        bk = lambda x, y: (sd * x, y, -.13); F1 = lambda x, y, g=.004: (sd * x, y, permukaan_z(FB, sd * x, y) + g); Q = [F1(.074, 1.084), (sd * .080, 1.128, .070), (sd * .084, 1.158, .034), (sd * .086, 1.166, -.014), (sd * .084, 1.146, -.070), bk(.078, 1.100), bk(.074, 1.070)]; tali_jalur("tali_jingga", FB, Q, .0380, .0072, "jingga", BADAN, g=.0100, n=44, rapat=1.4, tempel=True, garis=.0014)
        p = A(sd * .076, 1.112, permukaan_z(FB, sd * .076, 1.112) + .0240); balok(p, tegak_(A(sd * .35, .45, 1)) @ rz(-sd * 6), (.0185, .0110, .0056), BADAN, "klip", .003, "klip")
        lilit("tali_jingga", FB, lambda t: .980 - .020 * abs(math.pi / 2 - abs(t)) + .010 * sst(abs(t), 1.6, 2.4), .0300, .0050, .0062, "jingga", WP, 24, dari=(sd * .80, sd * 2.62), rapat=1.4, garis=.0013)
        for t in (sd * .92, sd * 2.44): p, o = titik_lilit(FB, t, .980 - .020 * abs(math.pi / 2 - abs(t)) + .010 * float(sst(abs(t), 1.6, 2.4)), .0150); balok(p, tegak_(o) @ rz(-sd * 14 * (1 if abs(t) < 1.5 else -1)), (.0110, .0170, .0044), WP, "klip", .003, "klip", 260)

# ================================================================= pelindung bahu kiri dan sarung lengan
BK, DK, OK_ = SENDI["kiri"][0], ARAH["kiri"], NORM["kiri"]; FBH = FB.atau(kapsul(BK, BK + DK * .16, .0640, .0645), .015)
def bahu():
    t = tulang("zirah_bahu_kiri", "bahu_kiri", BK); TK.KAKU.add(t); W = lambda V: campur(campur(BADAN(V), satu(len(V), t), sst(V[:, 0], .070, .120)), satu(len(V), "lengan_atas_kiri"), .75 * sst((V - BK) @ DK, .04, .15))
    def cap(u, v): k = abs(u); a = u * 1.36; q = OK_ * cos(a) + Z_ * sin(a); s = .128 * v - .004 - .016 * k ** 2 * v; e = BK + DK * s + q * (.0860 + .0080 * v ** 2 - .002 * k); pk = A(.104 + .006 * k, 1.158 - .040 * k ** 1.8, .078 * u - .004); h_ = float(sst(v, 0, .50)); p = keluarkan(pk * (1 - h_) + e * h_, FBH, .0080); return p, nrm(q * (.4 + .6 * v) + A(0, 1 - v, .2 * u))
    papan("pelat_bahu", cap, 23, 13, .0085, W, "pelat_bahu", 60, garis=.0017, uk=(.105, .125), rapat=1.8); paku_di(cap, [(-.66, .34), (.66, .34), (-.50, .80), (.50, .80)], W, tebal=.0060, r=.0050)
    def bb(u, v): a = u * 1.10 * (1 - .10 * v); q = OK_ * cos(a) + Z_ * sin(a); s = .104 + .034 * v; return BK + DK * (s - .010 * abs(u)) + q * (.0850 + .0120 * v), q
    papan("pelat_bahu", bb, 21, 5, .0070, W, "pelat_tepi", 60, garis=.0015, uk=(.080, .034), rapat=1.5)
def sarung():
    pr = lambda s: float(np.interp(s, [.20, .24, .30, .34, .375, .39], [.0480, .0470, .0420, .0370, .0320, .0300]))
    for n, sd in SISI:
        w = kaku(n); d, o, b = ARAH[n], NORM[n], SENDI[n][0]; tabung_lengan(n, [(.206, pr(.206) + .0060), (.24, pr(.24) + .0070), (.27, pr(.27) + .0055), (.30, pr(.30) + .0045), (.34, pr(.34) + .0045), (.390, pr(.39) + .0045)], "lilit_kulit", rapat=1.4)
        selubung_lengan("cincin_siku", n, [(.206, .0610, .0600), (.213, .0650, .0635), (.252, .0640, .0620), (.262, .0600, .0580)], "baja", 3.2, rapat=1.5); selubung_lengan("cincin_tangan", n, [(.340, .0520, .0530), (.347, .0555, .0570), (.376, .0550, .0565), (.384, .0515, .0530)], "baja", 3.4, rapat=1.5)
        def rk(u, v, n=n): a = u * .62; p, q = di_lengan(n, .236 + .134 * v, a, .0630 - .0080 * v); return p, q
        papan("rangka_lengan", rk, 13, 11, .0070, w, "rangka_lengan", 60, uk=(.034, .134), garis=.0015, rapat=1.9); J, K_ = [], []
        for a in (-.30, .0, .30): P_ = [di_lengan(n, s, a, r + .0110)[0] for s, r in ((.252, .0630), (.300, .0600), (.350, .0565))]; J.append(pipa([P_[0], P_[1]], .0062, 3, 9, halus=False)); K_.append(pipa([P_[1], P_[2]], .0040, 3, 8, halus=False))
        jaring("piston", gabung(*J), w, "piston", garis=.0009); jaring("piston_batang", gabung(*K_), w, "krom", garis=.0008); jaring("paku", gabung(*[elip_jaring(p + q * .001, (.0052, .0052, .0036), bingkai(q), 6, 9) for p, q in [di_lengan(n, s, a, r) for s, a, r in ((.234, 1.15, .0655), (.234, -1.15, .0655), (.364, 1.1, .0580), (.364, -1.1, .0580), (.232, .0, .0668))]]), w, "logam_tua", garis=.0007)
        def pt(u, v, n=n): p = SENDI[n][2] + d * (.006 + .046 * v) + Z_ * (u * .0250 + .002) + o * (.0265 - .0030 * u * u); return p, nrm(o + Z_ * u * .15)
        papan("pelat_tangan", pt, 9, 7, .0085, f"tangan_{n}", "baja_pelat", 50, uk=(.025, .046), garis=.0013, rapat=1.5); buku_jari(n, "krom", (.0078, .0070, .0066), .064, .0215, .0125)

# ================================================================= celana kargo, tali paha, sabuk, karabiner, lutut, bot
CL = bentuk_celana([(.002, .73, 0, .0770), (.013, .60, .002, .0780), (.019, .48, .003, .0760), (.016, .405, .001, .0700), (.012, .355, -.002, .0720), (.004, .312, -.005, .0540)], pinggang=((.665, .094, .070, -.002), (.70, .125, .108, .000), (.76, .136, .118, .003), (.82, .1300, .1130, .006), (.86, .1240, .1090, .008), (.895, .1220, .1075, .009)), gabung_=.006, kerut=((.340, .026, .0052, 122), (.470, .05, .0030, 84), (.655, .05, .0024, 68)))
KK = {sd: satu_kaki(CL, sd) for sd in (-1, 1)}
def bawahan():
    pasang_celana(CL, .300, "celana", rapat=1.35); Y1 = lambda t: .860; lilit("sabuk", FO, Y1, .0420, .0040, .0066, "sabuk", WP, 80, rapat=1.6); p, o = titik_lilit(FO, 0, .860, .0150); klip_plastik(p, o, (.0265, .0215, .0060), WP)
    sabuk_kantong(FO, Y1, [(1.08, -.006, (.0225, .0310, .0150)), (-1.08, -.006, (.0225, .0310, .0150)), (1.72, -.004, (.0170, .0260, .0125)), (math.pi - .05, -.004, (.0320, .0240, .0135)), (math.pi - .74, -.004, (.0210, .0260, .0135)), (math.pi + .74, -.004, (.0210, .0260, .0135)), (-1.72, -.004, (.0170, .0260, .0125))], WP, g=.0140)
    for sd in (-1, 1):
        c = (sd * (LP + .010), .002); w = lambda V, sd=sd: w_kaki(V, sd); p0, o0 = titik_lilit(FO, sd * .44, .846, .0130); balok(titik_lilit(FO, sd * .44, .860, .0120)[0], tegak_(o0), (.0100, .0260, .0034), WP, "kulit_tua", .002, "simpai", 240); q = p0 + A(0, -.040, .004); R = tegak_(o0); jaring("karabiner", pipa([q + R @ A(x, y, 0) for x, y in ((-.0060, .017), (.0060, .017), (.0120, -.010), (.0095, -.020), (-.0095, -.020), (-.0120, -.010))], .0026, m=7, acuan=lambda _: Z_, tutup=True, halus=False), WP, "krom", garis=.0008)
        F1 = lambda y, a, g=.001, sd=sd, c=c: (lambda C, d: C + d * (cari_luar(KK[sd], C, d) + g))(A(c[0], y, c[1]), A(sin(a), 0, cos(a))); wt = lambda V, sd=sd, p0=p0: campur(di(WP, p0)(V), w_kaki(V, sd), sst(-V[:, 1], -.800, -.700)); tali_jalur("tali_paha", KK[sd].atau(CL, .001), [q + A(0, -.020, -.002), F1(.755, sd * .10), F1(.700, -sd * .02), F1(.650, -sd * .06), F1(.612, -sd * .08)], .0215, .0044, "kulit", wt, g=.0012, n=26, rapat=1.4)
        lilit("tali_paha", KK[sd], .598, .0260, .0012, .0050, "kulit", w, 44, c=c, rapat=1.4); C = A(c[0], .598, c[1]); d = A(sin(-sd * .10), 0, cos(-sd * .10)); jaring("gesper", gesper_(C + d * (cari_luar(KK[sd], C, d) + .0085), tegak_(d), .0155, .0175, .0028), w, "krom", 50, garis=.0009)
        tali_jalur("tali_paha", CL, [q + A(sd * .006, -.018, -.002)] + [titik_lilit(CL, sd * t, y, .002)[0] for t, y in ((.72, .776), (1.05, .758), (1.45, .752), (1.85, .762), (2.25, .790), (2.55, .826))], .0200, .0042, "kulit", "pinggul", g=.0014, n=34, rapat=1.4)
        saku_kargo(sd, KK[sd], "saku", 88, 27, .672, .528, .0160, c=(c[0], 0, c[1])); f, wl_ = pelat_lutut("kanan" if sd < 0 else "kiri", sd, KK[sd], "baja_lutut", "kulit", .418, (.74, .062), .0050, .0130, .0090, .36, .038, "logam_tua")
    p, o = titik_lilit(FO, math.pi - .42, .850, .0170); t = tulang("karabiner_1", "pinggul", p, (0, -.10, -.008), 18, 2.6, 1.2, 50, batas=("pinggul", .0, -1), tegak=False); TK.KAKU.add(t); s = nrm(np.cross(A(0, 1, 0), o)); lk = lambda c, a, b, ph=0: pipa([c + (s * cos(ph) + o * sin(ph)) * x + A(0, y, 0) for x, y in kurva([(-a, b * .55, 0), (-a * .6, b, 0), (a * .6, b, 0), (a, b * .55, 0), (a * .85, -b * .70, 0), (0, -b, 0), (-a * .85, -b * .70, 0), (-a, b * .30, 0)], 26)[:, :2]], .0038, m=8, acuan=lambda _: o, tutup=True, halus=False); c1 = p + A(0, -.034, 0) + o * .006; jaring("karabiner", gabung(lk(c1, .0150, .0400), pipa([c1 + s * -.0150 + A(0, y, 0) for y in (-.014, .010)], .0056, 2, 8, halus=False)), t, "krom", garis=.0010); t2 = tulang("karabiner_2", t, c1 + A(0, -.036, 0), (0, -.09, 0), 14, 2.4, 1.2, 60, tegak=False); TK.KAKU.add(t2); c2 = c1 + A(0, -.070, 0) + o * .004; jaring("karabiner", gabung(lk(c2, .0150, .0400, .5), pipa([c2 + (s * cos(.5) + o * sin(.5)) * .0150 + A(0, y, 0) for y in (-.016, .008)], .0056, 2, 8, halus=False)), t2, "krom", garis=.0010)
def bot():
    sepatu(.300, "bot", "sol", None, longgar=.0110)
    for n, sd in SISI:
        f = bentuk_bot(sd, .300, .0110); w = lambda V, sd=sd: w_kaki(V, sd); c = (sd * LP, -.007); lilit("manset_bot", f, .286, .0300, .0014, .0062, "baja", w, 44, c=c, rapat=1.4)
        def pl(u, v, sd=sd, f=f): y = .292 - .168 * v + .014 * u * u * v; a = u * (.92 - .22 * abs(2 * v - .9) ** 2); d = A(sin(a), 0, cos(a)); C = A(c[0] + .001, float(np.clip(y, .14, .33)), -.007); return C * A(1, 0, 1) + A(0, y, 0) + d * (cari_luar(f, C, d) + .0075 + .0060 * (1 - u * u)), nrm(d)
        papan("tulang_kering", pl, 17, 13, .0080, w, "baja_kering", 60, uk=(.050, .168), garis=.0016, rapat=1.8); paku_di(pl, [(-.70, .10), (.70, .10), (-.66, .90), (.66, .90)], w, tebal=.0055, r=.0044)
        def bl_(u, v, sd=sd, f=f): y = .292 - .150 * v; a = math.pi + u * .95; d = A(sin(a), 0, cos(a)); C = A(c[0] + .001, float(np.clip(y, .15, .33)), -.007); return C * A(1, 0, 1) + A(0, y, 0) + d * (cari_luar(f, C, d) + .0060), d
        papan("pelat_betis", bl_, 17, 9, .0066, w, "baja_kering", 60, uk=(.050, .150), garis=.0014, rapat=1.6)
        for s_ in (-1, 1): d = nrm(A(s_, 0, -.12)); C = A(c[0], .118, -.012); p = C + d * (cari_luar(f, C, d) + .0030); jaring("engsel", gabung(putar_jaring([(0, -.004), (.0170, -.004), (.0175, .002), (.0150, .0060), (.0100, .0060), (.0095, .0036), (.0060, .0036), (.0055, .0070), (0, .0074)], p, 20, arah(d))), w, "baja", 45, garis=.0011)
        pelat_punggung_kaki(sd, f, -.004, .034, "baja_pelat", 74, .0050, .0085); pelat_ujung(sd, f, "baja_ujung", .066, 64, 104, .0040, .0066, rapat=1.6); pelat_tumit(sd, f, "baja_ujung", .086, 66, .0034, .0056)

# ================================================================= warna
def warna():
    lukis.acak(181)
    def gores(K): [K.garis([(x, y), (x + .012, y - .0045)], [.0002, .0010, .0002], "#a8705c", .85, False) for x, y in ((.0520, 1.2790), (.0535, 1.2725), (.0560, 1.2850))]
    wajah(kulit=KULIT, iris="#6f747e", iris_bawah="#c4cad4", mata="tegas", bentuk=(.0850, 2.85, .80, 1.2010), pola=None, sorot="bulat", alis="#5a5c64", alis_gaya="lurus", alis_tebal=2.8, alis_miring=.42, hidung="tegas", mulut="datar", rona_pipi=0, garis_mata="#26262c", tinggi_mata=.66, tanda=gores)
    warna_rambut("#a6a9b2", ujung="#9497a0", y_ujung=1.29, lembut=.06, kilau="#c4c8d0", y_bawah=1.24, sorot="#b3b6be", serat=.32)
    cat_polos(kaus_dalam="#1d232b", kerah_hitam="#262c35", logam_tua="#50535b", krom="#9a9da6", piston="#6c7078", klip="#7f838c"); bahan("kilap", "krom", "piston"); bahan("licin", "pelat_dada", "pelat_bahu", "pelat_tepi", "pelat_leher", "pelat_dagu", "baja", "baja_pelat", "baja_lutut", "baja_kering", "baja_ujung", "rangka_lengan", "klip"); g = g_; KS, KT = rgb("#2f3742"), rgb("#191e26"); JG = "#b8823a"; TT = rgb("#12161c"); DN_ = rgb("#3a434e"); W0 = "#666971"
    def kaus(P, N, b):
        x, y, z = P.T; th = np.arctan2(x, z); ax = np.abs(x); c = np.tile(KS, (len(P), 1)); f = np.sin(6 * np.abs(th) + 22 * y + 1.6 * np.sin(26 * y)); c = lipat_kain(c, f, .70, 1.20); ot = np.minimum(np.abs(ax - .001) + 9 * (y > .955), np.minimum(np.abs(y - .925 - .10 * ax) + 9 * (ax > .045), np.abs(y - .888 - .06 * ax) + 9 * (ax > .042))); c = lerp(c, KT, .65 * g(ot, .0030) * (z > 0) * (y > .84)); c = lerp(c, KT, .6 * g(ax - .050 - .02 * np.sin(18 * y), .0026) * (z > 0) * (y < .95))
        xs = .070 - .012 * sst(y, .86, .95); c = np.where((y < .965)[:, None], garis_cat(c, np.where(z > 0, ax - xs, ax - .052), .0030, JG, "#1a1c22"), c); xt = .098 + .16 * np.clip(.930 - y, 0, .1); return lerp(c, KT, .8 * g(ax - xt, .0014) * (z > 0) * (y < .945) + .8 * g(x, .0011) * (z < 0))
    def kulit_l(P, N, b):
        ds, pj = kulit_rata(KULIT); n = "kanan" if P[:, 0].mean() < 0 else "kiri"; q = P - SENDI[n][0]; s = q @ ARAH[n]; a = np.arctan2(q[:, 2], q @ NORM[n]); gb = .55 * g(np.abs(a - .55 + 1.6 * np.clip(s - .06, 0, .1)) * .05, .0035) * (s > .045) * (s < .15); gb = np.maximum(gb, .50 * g(np.abs(a + .70) * .05 - .002, .0032) * (s > .05) * (s < .16)); gb = np.maximum(gb, .45 * g(s - .072 - .012 * np.cos(a * 2), .0032)); k = lerp(np.ones((len(P), 3)), np.tile(A(.80, .66, .60), (len(P), 1)), gb)
        if n == "kanan":                                                   # bekas luka bercabang seperti retakan
            X_, Y_ = a * .050, s; m = np.zeros(len(P))
            for P0 in ([(-.040, .012), (-.020, .030), (.000, .040), (.024, .058)], [(.000, .040), (-.006, .062), (-.024, .080), (-.030, .110)], [(-.020, .030), (-.034, .048), (-.052, .056)], [(.024, .058), (.034, .086), (.022, .112), (.030, .140)], [(.034, .086), (.054, .094)], [(-.024, .080), (-.010, .098), (-.012, .124)]):
                for (x0, y0), (x1, y1) in zip(P0[:-1], P0[1:]): dx, dy = x1 - x0, y1 - y0; t = np.clip(((X_ - x0) * dx + (Y_ - y0) * dy) / (dx * dx + dy * dy), 0, 1); m = np.maximum(m, np.clip(1.6 - np.hypot(X_ - x0 - t * dx, Y_ - y0 - t * dy) / .0011, 0, 1))
            k = lerp(k, np.tile(A(.74, .58, .54), (len(P), 1)), .75 * m)
        return ds * k, pj * k
    def cel(P, N, b): x, y, z = P.T; u = np.abs(x) - LP - .008; a = np.arctan2(u, z); c = np.tile(DN_, (len(P), 1)); f = np.sin(94 * y + 3 * np.sin(a * 3)) * np.exp(-((y - .350) / .035) ** 2) + .9 * np.sin(6 * a + 26 * y + 1) * sst(y, .44, .56) + .8 * np.sin(70 * y + 5 * a) * np.exp(-((y - .47) / .04) ** 2); c = lipat_kain(c, f, .66, 1.18, .62); c = lerp(c, TT, .8 * g(np.abs(a) - 1.66, .018) * (y < .80) + .8 * g(x, .0011) * (y > .68)); fl = (z > 0) * (x > -.002) * (y > .70); return lerp(c, TT, .75 * g(np.hypot(np.maximum(x, 0) - .0, np.minimum(y - .735, 0)) - .018, .0010) * fl)
    def sab(P, N, b): v = b["uvp"][:, 1]; c = np.tile(rgb("#57463a"), (len(P), 1)) * (1 + .14 * np.sign(np.sin(v * 13)))[:, None]; return lerp(c, rgb("#2c221c"), .7 * g(np.abs(v) - .92, .06))
    def jgg(P, N, b): v = b["uvp"][:, 1]; c = np.tile(rgb(JG), (len(P), 1)) * (1 + .07 * np.sin(P @ A(300, 420, 260)))[:, None]; c = np.where((np.abs(v) > .74)[:, None], rgb("#8c5f28"), c); return lerp(c, rgb("#4a3014"), .7 * g(np.abs(v) - .72, .05))
    def dagu(c, u, v, X_, Y_, d):
        for x0 in (-.026, -.038, .026, .038):
            for y0 in (.016, .030): q = np.hypot((X_ - x0 - (Y_ - y0) * .35 * np.sign(x0)) / .0042, (Y_ - y0) / .0062); c = np.where((q < 1)[:, None], rgb("#1e2026"), c); c = lerp(c, rgb("#1e2026"), .6 * g(q - 1.08, .10))
        return lerp(c, rgb("#3a3d45"), .8 * g(np.abs(X_) - .013 - .10 * Y_, .0011))
    def rangka_l(c, u, v, X_, Y_, d): m = (np.abs(X_) < .0215) & (Y_ > .020) & (Y_ < .114); c = np.where(m[:, None], rgb("#33363e"), c); return lerp(c, rgb("#24262c"), .8 * g(np.minimum(np.abs(np.abs(X_) - .0215) + 9 * ((Y_ < .02) | (Y_ > .114)), np.minimum(np.abs(Y_ - .020), np.abs(Y_ - .114)) + 9 * (np.abs(X_) > .0215)), .0012))
    def lilk(P, N, b): n = "kanan" if P[:, 0].mean() < 0 else "kiri"; q = P - SENDI[n][0]; s = q @ ARAH[n]; a = np.arctan2(q[:, 2], q @ NORM[n]); f_ = ((s + .010 * a / math.pi) / .0185) % 1; c = np.tile(rgb("#4f3b31"), (len(P), 1)) * (1.10 - .26 * f_)[:, None]; return lerp(c, rgb("#241915"), .85 * g(np.minimum(f_, 1 - f_) * .0185, .0012))
    def bot_(P, N, b): x, y, z = P.T; c = np.tile(rgb("#4d3c33"), (len(P), 1)) * (1 + .10 * np.sin(y * 90 + 3 * np.sin(z * 60)))[:, None]; return lerp(lipat_kain(c, np.sin(y * 170 + 30 * z) * np.exp(-((y - .10) / .03) ** 2)), rgb("#261b16"), .5 * usang(P))
    saku_c = cat_pelat("#3a434e", None, None, .0035, .45)
    for n, f in dict(kaus=kaus, kulit_lengan=kulit_l, celana=cel, saku=saku_c, sabuk=sab, jingga=jgg, kulit=cat_kulit("#55443a"), kulit_tua=cat_kulit("#443429"), kulit_kantong=cat_kulit("#54433a"), klip=cat_klip("#7d8088"), pelat_dada=cat_baja(W0, .6, "#7d8088", .0055), pelat_bahu=cat_baja("#656870", .7, "#7d8088", .0060), pelat_tepi=cat_baja("#5e6169", .4, None, .0045), pelat_leher=cat_baja("#60636b", .5, "#787b83", .0050), baja=cat_baja("#666971", .4), baja_pelat=cat_baja("#6a6d75", .5, None, .0045, ((-.7, .009), (.7, .009), (-.7, -.009), (.7, -.009))), baja_lutut=cat_baja("#666971", .6, "#7d8088", .0050), baja_kering=cat_baja("#666971", .5, "#7b7e86", .0050), baja_ujung=cat_baja("#666971", .5, None, .0040), lilit_kulit=lilk, bot=bot_, sol=cat_sol("#45413f", "#262322"), tangan=cat_tangan(KULIT, .50, "#3d2f29")).items(): cat_fungsi(n, f)
    cat_fungsi("pelat_dagu", cat_pelat("#666971", "#7d8088", None, .0045, .44, dagu)); cat_fungsi("rangka_lengan", cat_pelat("#666971", None, ((-.80, .010), (.80, .010), (-.80, -.010), (.80, -.010)), .0050, .44, rangka_l))

def bentuk():
    warna(); kulit(); rambut_hiroto(); badan_(); tali_(); bahu(); sarung(); bawahan(); bot(); tangan(warna="tangan")

try: from jurus import gerak, EFEK_SENDIRI
except ImportError:
    def gerak(): klip_siap("Diam", "Jalan")
