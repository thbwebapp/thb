# Ren (蓮, teratai) - penemu muda: rambut ikal cokelat tua dengan pensil di telinga, kulit sawo matang berbintik, mata hijau toska, syal kuning kunyit, rompi hijau tua bersulam teratai, kemeja tergulung, celana kembung selutut, kaus kaki bergaris, bot bertali, jam saku, kunci inggris, dan ransel teratai kuningan yang kelopaknya membuka. Rancangan sendiri, tanpa gambar acuan.
from baju_tempur import *; from functools import partial; from teratai import buka, putar_roda, kelopak_, gigi, NL_, ND_
NAMA = "Ren"; VERSI = "1.0"
UKURAN = dict(tinggi=1.60, kepala=.900, kaki=1.10, badan=1.00, lengan=1.06, bahu=1.02, pinggul=1.00)
EFEK = dict(utama="#ffc24a", terang="#fff3cf", kedua="#3fd6b4", percik="#ffe08a", inti="#ffffff")
KULIT = "#d8a27a"; rad = math.radians

# ================================================================= rambut ikal: tiap gumpalan mengikuti kepala lalu melingkar di ujungnya
def ikal(az, el0, el1, r=.019, arah_=1, w=.0205, up=.016, sudut=235, amp=7, turun=.004, nama="rambut_ats", ruas=26, sisir=0.0, angkat=.55):
    """gumpalan ikal: bergelombang mengikuti kepala dari elevasi el0 ke el1, lalu ujung lancipnya melingkar seperti kait ke samping dan ke luar"""
    Q = []
    for k in range(6): f = k / 5; Q.append(bl(az - sisir * (1 - f) + amp * arah_ * sin(TAU * .80 * f + .4) * f ** .6, el0 + (el1 - el0) * f, .005 + up * (.35 + .65 * f) if k else .006))
    p = Q[-1]; o = luar(p); t = nrm(Q[-1] - Q[-2]); t = nrm(t - o * (t @ o) * .8); s = nrm(np.cross(o, t)) * arah_; e = nrm(s * (1 - angkat * .45) + o * angkat); c = p + e * r
    for k in range(1, 8): f = k / 7; q = rad(sudut) * f; rr = r * (1 - .42 * f); Q.append(c + (-e * cos(q) + t * sin(q)) * rr + A(0, -turun * f, 0))
    lb = w * np.array([.30, .72, 1.0, 1.14, 1.16, 1.08, .98, .86, .72, .56, .38, .18, .03]); tb = np.maximum(.0006, lb * np.array([.4, .5, .55, .6, .62, .62, .62, .62, .62, .62, .62, .62, .6])); rambut(nama, Q, list(lb), list(tb), ruas, 7, bobot_=kep, lipat=.55)
def rambut_ren():
    rambut_dasar((24, 20, 2, -18, -40, -48)); g = np.random.default_rng(23); j = lambda k=1.0: g.uniform(-1, 1) * k; ar = lambda i: 1 if (i + int(g.random() < .3)) % 2 else -1
    for i, az in enumerate(np.linspace(108, 252, 8)): ikal(az + j(3), 14, -34 + j(5), .0165, ar(i), .0195, .0070, 200)
    for i, az in enumerate(np.linspace(84, 276, 10)): ikal(az + j(4), 40, -12 + j(6), .0190, ar(i), .0225, .0150)
    for i, az in enumerate(np.linspace(66, 294, 10)): ikal(az + j(5), 66, 12 + j(6), .0200, ar(i), .0240, .0220, 245)
    for i, az in enumerate(np.linspace(40, 320, 9)): ikal(az + j(6), 84, 36 + j(6), .0205, ar(i), .0240, .0260, 250)
    for i, az in enumerate((20, 75, 130, 185, 240, 300)): ikal(az + j(8), 88, 60 + j(5), .0200, ar(i), .0230, .0280, 240, angkat=.75)
    # poni: gumpalan ikal besar jatuh di dahi, menyapu dari belahan di kiri
    for az, e1, r, a_, w, up, sd_ in ((-62, 4, .0170, 1, .0190, .0100, 215), (-46, 9, .0180, 1, .0205, .0115, 220), (-29, 12, .0185, 1, .0210, .0135, 225), (-11, 8, .0185, 1, .0200, .0120, 220), (10, 16, .0175, -1, .0195, .0135, 225), (28, 10, .0180, -1, .0205, .0120, 220), (46, 6, .0175, -1, .0200, .0110, 215), (62, 2, .0165, -1, .0185, .0095, 210)): ikal(az, 74, e1, r, a_, w, up, sd_, 5, .004, "poni", 28, -12 * a_, .30)
    for az, e1, a_ in ((-36, 40, -1), (-10, 44, 1), (18, 42, -1), (40, 38, 1)): ikal(az, 86, e1, .0190, a_, .0220, .0250, 240)
    for sd in (-1, 1):
        for az, el, r in ((76, -14, .0140), (88, -24, .0140)): ikal(sd * az, 30, el, r, sd, .0150, .0085, 205, nama="rambut_smp", angkat=.35)
def pensil():
    a, b = A(-.1300, 1.3080, -.0640), A(-.1215, 1.3520, .0560); d = nrm(b - a); R = arah(d); L_ = np.linalg.norm(b - a)
    jaring("pensil", putar_jaring([(0, 0), (.0046, 0), (.0046, L_ * .86), (.0030, L_ * .92)], a, 6, R), "kepala", "pensil", 30, garis=.0008); jaring("pensil", putar_jaring([(.0032, L_ * .90), (.0036, L_ * .87), (.0010, L_), (0, L_)], a, 8, R), "kepala", "kayu_pensil", 40, garis=.0007); jaring("pensil", putar_jaring([(.0048, -.008), (.0050, .002), (.0048, .010)], a, 10, R), "kepala", "kuningan", 40, garis=.0007); jaring("pensil", putar_jaring([(0, -.018), (.0036, -.017), (.0046, -.013), (.0046, -.006)], a, 10, R), "kepala", "penghapus", garis=.0007)

# ================================================================= kemeja, rompi, syal
FB = dada_(False, .0070); WL = lambda V: BADAN(V)
def kemeja():
    atasan("kemeja", perempuan=False, longgar=.0070, lengan=.205, r0=.0570, r1=.0560, leher="v", y_bawah=.80, pinggang=.010); lengan_kulit(.165)
    for n, sd in SISI: tabung_lengan(n, [(.178, .0520), (.181, .0575), (.192, .0600), (.204, .0592), (.214, .0560), (.216, .0480)], "gulungan", "gulungan", .0014, 30, rapat=1.6); tabung_lengan(n, [(.200, .0480), (.204, .0560), (.216, .0565), (.226, .0530), (.228, .0450)], "gulungan", "gulungan", .0013, 30, rapat=1.6)
    for sd in (-1, 1):                                                      # kerah kemeja terlipat di luar rompi
        def kr(u, v, sd=sd): t = sd * (.10 + (math.pi - .10) * (1 - u) / 2); ft = .5 + .5 * cos(t); y = 1.196 - .030 * ft - (.036 + .020 * ft ** 3) * v; r = .0560 + .0110 * v + .004 * ft * v; return A(r * 1.10 * sin(t), y, -.008 + r * 1.08 * cos(t) + .010 * ft * v), nrm(A(sin(t), .5, cos(t)))
        papan("kerah_kemeja", kr, 25, 7, .0050, lambda V: campur(BADAN(V), satu(len(V), "kepala"), .20 * sst(V[:, 1], 1.15, 1.20)), "kerah_kemeja", 60, garis=.0013, uk=(.09, .045), rapat=1.5)
def rompi():
    jaket("rompi", "rompi_dalam", y_bawah=.795, lengan=0, buka=(.034, .0006), longgar=.0120, leher=.070); sembunyikan(TK.jaket, TK.jaket_buka, ("atasan",)); f = TK.jaket
    xb = lambda y: float(np.interp(y, [.795, .95, 1.12], [.0006, .0173, .034]))
    for i, y in enumerate((.985, .942, .899, .856)): x = xb(y) + .0140; z = permukaan_z(f, x, y); jaring("kancing", putar_jaring([(0, -.003), (.0082, -.003), (.0086, .0008), (.0070, .0026), (.0040, .0014), (0, .0022)], A(x, y, z + .0022), 16, arah(nrm(A(.1, .05, 1)))), BADAN, "kuningan", 45, garis=.0009)
    for sd in (-1, 1): x = sd * .066; z = permukaan_z(f, x, .905); balok(A(x, .907, z + .0010), tegak_(A(sd * .50, .05, 1)) @ rz(-sd * 5), (.0250, .0052, .0030), BADAN, "rompi_lis", .002, "saku_rompi", 260)
    return f
def jam_saku(f):
    """rantai jam dari kancing ke saku rompi, jam terbuka bergantung di pinggul kiri"""
    a = A(.031, .942, permukaan_z(f, .031, .942) + .004); b = A(.062, .912, permukaan_z(f, .062, .912) + .004); P = kurva([a, (a + b) / 2 + A(0, -.022, .006), b], 26); J = [cin(P[i], .0034, tegak_(A(.3, 0, 1)) if i % 2 else tegak_(A(.3, 0, 1)) @ ry(70), .0011, 10) for i in range(0, 26, 1)]; jaring("rantai", gabung(*J), BADAN, "kuningan", garis=.0006)
    p0 = titik_lilit(f, .74, .828, .016)[0]; q = A(p0[0] + .004, .752, p0[2] + .018); t = tulang("jam_saku", "pinggul", p0, (.006, -.085, .010), 20, 3.0, .9, 50, batas=("badan", -.02, 1)); K = kurva([p0, (p0 + q) / 2 + A(.003, 0, .004), q + A(0, .024, 0)], 12); jaring("rantai", gabung(*[cin(K[i], .0040, ry(70 * (i % 2) + 20), .0012, 10) for i in range(12)]), t, "kuningan", garis=.0006); R = arah(nrm(A(.42, .06, 1)))
    jaring("jam", putar_jaring([(0, -.0060), (.0180, -.0055), (.0225, -.0020), (.0232, .0015), (.0220, .0048), (.0192, .0052), (.0188, .0034), (0, .0034)], q, 30, R), t, "kuningan", 40, garis=.0012, gantung=True); V, T, u = putar_jaring([(0, .0038), (.0186, .0038), (.0186, .0030)], q, 30, R); jaring("muka_jam", (V, T, u), t, "muka_jam", garis=0, lokal=(R, q), rapat=2.6, gantung=True); jaring("jam", gabung(cin(q + A(0, .0265, 0), .0052, ry(20), .0016, 12), putar_jaring([(.0040, -.003), (.0046, 0), (.0040, .003)], q + A(0, .0228, 0), 10)), t, "kuningan", garis=.0008)
def syal_():
    """syal dua lilit; dua ekor jatuh di dada kiri"""
    syal("syal", r=.030, y=1.150, ekor=()); [b.update(rapat=1.5) for b in TK.B if b["nama"] == "syal"]; f = TK.jaket; F = lambda x, y, g: A(x, y, permukaan_z(f, x, y) + g)
    for k, (x0, x1, yb, g, lb) in enumerate(((.040, .100, .905, .0200, .0250), (.052, .066, .965, .0120, .0220))): strip_kain("syal_ekor", [A(x0, 1.166, .066), A(x0 + .010, 1.128, .094), F(x0 + (x1 - x0) * .35, 1.085, g), F(x0 + (x1 - x0) * .65, 1.030, g), F(x1 * .96, (yb + 1.03) / 2, g), F(x1, yb, g)], [lb * .62, lb * .80, lb, lb * 1.08, lb * 1.15, lb * 1.22], .0070, lambda p: nrm(A(.35, .10, 1)), "badan", "syal_ekor", (f"syal_{k + 1}", (5, 15, 26), (36, 28)), ujung="lurus", batas=("badan", .0, 1), rapat=1.5)
# ================================================================= ransel teratai
SUMBU = nrm(A(0, .74, -.67)); PUSAT = [None]
def taruh(J, p, R): return J[0] @ R.T + p, J[1], J[2]
def ransel(f):
    zb = min(-.1262, float(titik_lilit(f, math.pi, 1.050, .0)[0][2])); C = A(0, 1.030, zb + .004); W = BADAN
    def bd(u, v): k = abs(u); w_ = np.interp(v, [0, .12, .75, 1], [.056, .070, .066, .050]); return C + A(-u * w_, .078 - .176 * v, -.014 - .030 * (1 - k ** 3) * sin(math.pi * min(1, .12 + v * .88)) ** .5), nrm(A(-u * .6, .3 * (1 - 2 * v), -1))
    papan("ransel", bd, 21, 17, .0420, W, "ransel", 45, uk=(.066, .176), garis=.0018, rapat=2.0)
    def tt(u, v): p, n_ = bd(u, .40 + .40 * v); return p + n_ * (.0050 + .0040 * sin(math.pi * v)), n_
    papan("saku_ransel", lambda u, v: tt(u * .74, v), 15, 9, .0100, W, "saku_ransel", 45, uk=(.050, .070), garis=.0014, rapat=1.8); p, o = tt(0, .55); jaring("kancing", putar_jaring([(0, 0), (.0070, 0), (.0072, .0035), (.0040, .0052), (0, .0052)], p + o * .004, 14, arah(o)), W, "kuningan", 45, garis=.0008)
    # dudukan: cincin kuningan, roda gigi, mangkuk
    Q = C + A(0, .066, -.046); PUSAT[0] = Q; R = arah(SUMBU); jaring("dudukan", putar_jaring([(.020, -.034), (.0420, -.030), (.0470, -.016), (.0560, -.008), (.0580, .000), (.0540, .006), (.0400, .007), (.0380, .002), (0, .002)], Q, 32, R), W, "kuningan", 42, garis=.0015)
    for i in range(12): a = TAU * i / 12; d = R @ A(cos(a), 0, sin(a)); jaring("paku", elip_jaring(Q + d * .0560 - SUMBU * .003, (.0036,) * 3, None, 5, 8), W, "kuningan_tua", garis=.0006)
    RG = np.stack([R[:, 0], R[:, 2] * -1, SUMBU], 1); RG = RG if np.linalg.det(RG) > 0 else np.stack([R[:, 0], R[:, 2], SUMBU], 1)
    tg = tulang("roda_teratai", "badan", Q); TK.KAKU.add(tg); TK.PUTAR[tg] = (SUMBU, putar_roda); jaring("roda_gigi", taruh(gigi(.0330, 12, .0080, .0045), Q + SUMBU * .012, RG), tg, "tembaga", 30, garis=.0010)
    # inti menyala dan empat benang sari
    jaring("inti", elip_jaring(Q + SUMBU * .040, (.0200, .0200, .0200), None, 12, 16), tg, "inti_nyala", garis=.0011); jaring("dudukan", putar_jaring([(.0170, .012), (.0215, .020), (.0225, .030), (.0205, .034), (.0195, .028)], Q, 24, R), tg, "kuningan", 42, garis=.0009)
    for i in range(6): a = TAU * i / 6 + .2; d = R @ A(cos(a), 0, sin(a)); e = Q + d * .0330 + SUMBU * (.070 + .010 * (i % 2)); jaring("benang", gabung(pipa([Q + d * .0235 + SUMBU * .010, Q + d * .0330 + SUMBU * .040, e], .0024, 10, 6), elip_jaring(e, (.0050, .0050, .0050), None, 6, 9)), tg, "kuningan", garis=.0007)
    # kelopak bertulang: luar delapan, dalam enam
    for lapis, (m, pj, lb, sd0, r0, warna_) in enumerate(((NL_, .208, .0560, 47, .0500, "kelopak_luar"), (ND_, .150, .0420, 22, .0340, "kelopak_dalam"))):
        for i in range(m):
            a = TAU * i / m + (0 if lapis == 0 else .5); d = nrm(R @ A(0, 0, 1) * 0 + (A(0, .67, .74) * cos(a) + A(1, 0, 0) * sin(a))); d = nrm(d - SUMBU * (d @ SUMBU)); en = nrm(np.cross(SUMBU, d)); m_ = .80 * max(0, cos(a)) ** 1.2; s0 = rad(sd0 * (1 - .42 * m_)); y = SUMBU * cos(s0) + d * sin(s0); z = nrm(d * cos(s0) - SUMBU * sin(s0)); Rk = np.stack([np.cross(y, z), y, z], 1); p = Q + d * r0 + SUMBU * .004; n_ = f"kelopak_{'luar' if lapis == 0 else 'dalam'}_{i + 1}"; tl = tulang(n_, "badan", p); TK.KAKU.add(tl); TK.PUTAR[tl] = (en, partial(buka, i, lapis)); h = kelopak_(pj * (1 - .12 * m_), lb)
            papan("kelopak", lambda u, v, h=h, p=p, Rk=Rk: (lambda q: (p + Rk @ q[0], Rk @ q[1]))(h(u, v)), 13, 19, .0052, tl, warna_, 60, uk=(lb, pj), garis=.0015, rapat=1.7); jaring("engsel", pipa([p - en * lb * .34, p + en * lb * .34], .0062, 6, 10, halus=False), W, "kuningan_tua", garis=.0009)
    # tabung peta dan dua gulungan cetak biru di bawah ransel
    yt, zt = .922, zb - .030
    for (y, z, r, L_, w_, u_) in ((yt, zt - .010, .0270, .128, "tabung_kulit", None), (yt + .030, zt - .040, .0165, .112, "kertas", "tepi_kertas"), (yt - .010, zt - .052, .0150, .104, "kertas", "tepi_kertas")):
        jaring("gulungan_peta", putar_jaring([(0, -L_), (r, -L_), (r, L_), (0, L_)], A(0, y, z), 22, arah(A(1, 0, 0))), WP, w_, 40, garis=.0014, rapat=1.6)
        for s_ in (-1, 1):
            if u_ is None: jaring("tutup_tabung", putar_jaring([(r + .0006, -.016), (r + .0030, -.016), (r + .0032, .004), (r * .80, .010), (r * .30, .012), (0, .012)], A(s_ * L_, y, z), 22, arah(A(s_, 0, 0))), WP, "kuningan", 40, garis=.0012)
            else: q = np.linspace(0, TAU * 2.2, 34); rr = r * (1 - .80 * q / q[-1]); jaring("ulir", pipa(np.stack([0 * q + s_ * (L_ + .0006), y + np.sin(q) * rr * .92, z + np.cos(q) * rr * .92], 1), .0011, 34, 5, halus=False), WP, "tepi_kertas", garis=0)
    for x in (-.060, .060): th = np.linspace(0, TAU, 40, endpoint=False); cy, cz = yt + .006, zt - .030; jaring("tali_gulungan", pipa(np.stack([0 * th + x, cy + np.sin(th) * .0490, cz + np.cos(th) * .0480], 1), .0085, 40, 8, acuan=lambda p, cy=cy, cz=cz: nrm(A(0, p[1] - cy, p[2] - cz)), tutup=True, halus=False, pipih=.42), WP, "tali", garis=.0011); balok(A(x, cy + .002, cz - .0510), ry(180), (.0110, .0095, .0026), WP, "kuningan", .002, "gesper", 160)
def tali_ransel(f):
    F = lambda x, y, g=.003: (x, y, permukaan_z(f, x, y) + g)
    for sd in (-1, 1):
        tali_jalur("tali_bahu", f, [(sd * .066, 1.085, -.13), (sd * .080, 1.130, -.085), (sd * .090, 1.156, -.040), (sd * .092, 1.160, .010), (sd * .092, 1.140, .056), F(sd * .096, 1.085), F(sd * .104, 1.020), F(sd * .116, .965), (sd * .138, .935, .030), (sd * .140, .925, -.030), (sd * .110, .930, -.100)], .0270, .0064, "tali", lambda V: campur(WP(V), BADAN(V), sst(V[:, 1], .93, 1.0)), g=.0030, n=66, rapat=1.6, tempel=True)
        p = A(*F(sd * .099, 1.055, .0125)); jaring("gesper", gesper_(p, tegak_(A(sd * .45, .15, 1)) @ rz(sd * 6), .0165, .0120, .0026), BADAN, "kuningan", 50, garis=.0009); p = A(*F(sd * .110, .992, .0110)); balok(p, tegak_(A(sd * .55, .05, 1)) @ rz(sd * 10), (.0160, .0052, .0028), BADAN, "tali_tua", .002, "simpai", 160)

# ================================================================= celana kembung, sabuk, kaus kaki, bot
CL = bentuk_celana([(.002, .73, 0, .0770), (.013, .60, .002, .0790), (.021, .49, .004, .0815), (.019, .420, .002, .0790), (.006, .366, -.003, .0560), (.004, .340, -.004, .0530)], pinggang=((.682, .086, .064, -.002), (.712, .122, .103, .000), (.76, .134, .116, .003), (.82, .1280, .1110, .006), (.86, .1215, .1060, .008), (.895, .118, .103, .009)), gabung_=.018, kerut=((.385, .026, .0052, 120), (.455, .045, .0034, 84), (.655, .05, .0022, 68))); KK = {sd: satu_kaki(CL, sd) for sd in (-1, 1)}
def bawah_():
    kaki("kaus_kaki", y_bawah=.170); TK.B.pop(); TK.B[-1]["rapat"] = 1.5; [buang(c_, c_["V"][c_["T"]].mean(1)[:, 1] > .395) for c_ in TK.B if c_["warna"] == "kaus_kaki"]; pasang_celana(CL, .338, "celana", geser=.005, lubang=(.049, .045), rapat=1.5); sepatu(.200, "bot", "sol", None, longgar=.0050)
    for n, sd in SISI:
        w = lambda V, sd=sd: w_kaki(V, sd); f = bentuk_bot(sd, .200, .0050); lilit("manset_celana", KK[sd], .352, .0300, .0006, .0054, "manset_celana", w, 40, c=(sd * LP, -.004), rapat=1.3); q, o = titik_lilit(KK[sd], sd * 1.30, .352, .0080, (sd * LP, -.004)); jaring("kancing", putar_jaring([(0, -.003), (.0064, -.003), (.0066, .0010), (0, .0026)], q, 12, arah(o)), w, "kuningan", 45, garis=.0008)
        tali_silang_bot(f, sd, "tali_bot", y0=.070, y1=.186, k=6); lilit("lipatan_bot", f, .194, .0260, .0006, .0062, "lipatan_bot", w, 32, c=(sd * LP, -.007), rapat=1.3); pelat_ujung(sd, f, "kuningan_pelat", .066, 60, 100, .0030, .0052, rapat=1.6); pelat_tumit(sd, f, "bot_tua", .084, 60, .0026, .0048)
def sabuk_(f):
    Y1 = lambda t: .822; lilit("sabuk", f, Y1, .0340, .0030, .0062, "sabuk", WP, 84, rapat=1.6); p, o = titik_lilit(f, 0, .822, .0120); R = tegak_(o); jaring("gesper", gabung(putar_jaring([(.0130, -.003), (.0215, -.003), (.0222, .0015), (.0200, .0046), (.0150, .0046), (.0130, .0015)], p, 26, arah(o))), WP, "kuningan", 42, garis=.0012)
    for i in range(5): a = rad(-60 + 30 * i); d = R @ A(sin(a), cos(a), 0); J = helai([p - R @ A(0, .0070, 0) + o * .004, p - R @ A(0, .0070, 0) + d * .0100 + o * .0062, p - R @ A(0, .0070, 0) + d * .0215 + o * .0045], [.0026, .0056, .0006], [.0024, .0034, .0008], lambda _: o, 8, 7, .8); jaring("gesper", J, WP, "inti_nyala" if i == 2 else "tembaga", garis=.0007)          # gesper berbentuk teratai
    sabuk_kantong(f, Y1, [(-.86, -.018, (.0250, .0330, .0165)), (-1.34, -.020, (.0210, .0300, .0145)), (1.42, -.018, (.0230, .0320, .0155))], WP, warna="kantong", g=.0110, kancing="kuningan")
    for t in (-.42, .42, 2.2, -2.2): p, o = titik_lilit(f, t, .822, .0095); balok(p, tegak_(o), (.0060, .0215, .0026), WP, "tali_tua", .002, "simpai", 200)
def kunci_inggris(f):
    """kunci inggris kuningan bergantung di pinggul kanan belakang"""
    p, o = titik_lilit(f, -2.02, .806, .0230); t = tulang("kunci_inggris", "pinggul", p, (-.010, -.150, -.006), 16, 3.0, 1.1, 44, batas=("badan", -.03, -1)); R = tegak_(o) @ rz(8)
    L2 = [(-.0085, .010), (.0085, .010), (.0070, -.100), (.0200, -.112), (.0250, -.134), (.0190, -.156), (.0095, -.150), (.0100, -.134), (.0000, -.126), (-.0100, -.134), (-.0095, -.150), (-.0190, -.156), (-.0250, -.134), (-.0200, -.112), (-.0070, -.100)]; b = lempeng(L2, 0.0, .0095, .0025, 1); V, T, N = sdf(b, .0026, 1500); jaring("kunci_inggris", (V @ R.T + p, T, np.zeros((len(V), 2))), t, "baja_kunci", 50, garis=.0012, gantung=True, rapat=1.6); jaring("cincin_kunci", cin(p + R @ A(0, .006, 0), .0105, R @ ry(80), .0022, 16), "pinggul", "kuningan", garis=.0008)
def tangan_ren():
    tangan(warna="tangan")
    for n, sd in SISI:
        gelang(n, .346, .384, (.0355, .0338), "tali", .0056, .010, "gelang_kulit", rapat=1.4); w = kaku(n); d = ARAH[n]; p, o = di_lengan(n, .365, .10, .0385)
        if n == "kiri": R = arah(o); jaring("pengukur", putar_jaring([(0, -.004), (.0190, -.004), (.0200, .0010), (.0190, .0064), (.0160, .0068), (.0156, .0050), (0, .0050)], p, 26, R), w, "kuningan", 42, garis=.0011); jaring("muka_jam", putar_jaring([(0, .0054), (.0155, .0054), (.0155, .0046)], p, 26, R), w, "muka_ukur", garis=0, lokal=(R, p), rapat=2.4)
        else: balok(p + o * .002, np.stack([nrm(np.cross(d, o)), d, o], 1), (.0090, .0130, .0030), w, "kuningan", .002, "gesper", 200)

# ================================================================= warna
def teratai_cat(c, x, y, cx, cy, r, w, w2, al=.95):
    """lambang teratai lima kelopak yang dilukis pada kain"""
    u, v = (x - cx) / r, (y - cy) / r
    for a, L_, lb in ((-72, .86, .24), (72, .86, .24), (-38, 1.0, .27), (38, 1.0, .27), (0, 1.10, .30)):
        s, k = sin(rad(a)), cos(rad(a)); t = (u * s + v * k) / L_; n_ = u * k - v * s; lebar = lb * np.sqrt(np.clip(np.sin(math.pi * np.clip(t, 0, 1) ** .85), 0, 1)) * (1 - .35 * np.clip(t, 0, 1)); d = (np.abs(n_) - lebar) * r; isi = (t > 0) & (t < 1); c = lerp(c, rgb(w2), al * .85 * isi * sst(-d, -.0002, .0008)); c = lerp(c, rgb(w), al * isi * g_(d, .0012))
    return c
g_ = garis_tipis
def warna():
    lukis.acak(317); g = g_
    def bintik(K):
        q = np.random.default_rng(8)
        for sd in (-1, 1):
            for _ in range(9): x, y = sd * (.030 + .034 * q.random()), 1.2830 + .0130 * (q.random() - .5) + .002; K.bidang([(x + .0011 * cos(t) * (1 + .4 * q.random()), y + .0010 * sin(t)) for t in np.linspace(0, TAU, 9)[:-1]], "#a86a44", .45, False)
        for x, y in ((-.010, 1.2905), (.008, 1.2920), (.000, 1.2860)): K.bidang([(x + .0010 * cos(t), y + .0009 * sin(t)) for t in np.linspace(0, TAU, 9)[:-1]], "#a86a44", .40, False)
    wajah(kulit=KULIT, iris="#2f9c86", iris_bawah="#a6ecc8", mata="bulat", bentuk=(.0880, 2.75, .76, 1.2050), pola="kelopak", sorot="jendela", alis="#3a241c", alis_gaya="lurus", alis_tebal=1.55, alis_miring=.10, hidung="bulat", mulut="senyum", rona_pipi=.22, garis_mata="#2a1a16", tinggi_mata=1.02, tanda=bintik)
    warna_rambut("#4b3026", ujung="#6a4432", y_ujung=1.34, lembut=.10, kilau="#a57a55", y_bawah=1.20, sorot="#5f3d2e", serat=.8)
    cat_polos(kuningan="#b98a3c", kuningan_tua="#8a6228", tembaga="#b06a44", inti_nyala="#49d6b2", pensil="#e0a93a", kayu_pensil="#e6cba0", penghapus="#d98a86", baja_kunci="#8d8f95", kertas="#e9dfc6", tepi_kertas="#4a78a8", tali_bot="#d8c49a", kerah_kemeja="#efe6d2", bot_tua="#3c271c", tali_tua="#4a3022"); bahan("kilap", "kuningan", "kuningan_tua", "tembaga", "baja_kunci", "kelopak_luar", "kelopak_dalam", "kuningan_pelat"); pijar(inti_nyala=("#49d6b2", .75))
    KR, RM, RM2, CN, TT = rgb("#efe6d2"), rgb("#2f4f4e"), rgb("#223b3c"), rgb("#7d5a3f"), rgb("#20160f"); EM = "#c9973f"
    def kemeja_c(P, N, b):
        x, y, z = P.T; f = np.sin(7 * np.arctan2(np.abs(x), z) + 26 * y + 1.6 * np.sin(28 * y)); c = lipat_kain(np.tile(KR, (len(P), 1)), f, .86, 1.03, .7)
        for n, s, a, j, il in ruas_lengan(P): c = np.where((il & (s > .02))[:, None], lipat_kain(np.tile(KR, (len(P), 1)), np.sin(a * 3 + s * 52 + 1.5 * np.sin(s * 44)), .84, 1.03, .8), c)
        return c
    def gulungan_c(P, N, b): n = "kanan" if P[:, 0].mean() < 0 else "kiri"; s = (P - SENDI[n][0]) @ ARAH[n]; return lipat_kain(np.tile(KR, (len(P), 1)) * .97, np.sin(s * 420), .84, 1.03, .8)
    def rompi_c(P, N, b):
        x, y, z = P.T; th = np.arctan2(x, z); f = np.sin(6 * np.abs(th) + 20 * y + 1.3 * np.sin(24 * y)); c = lipat_kain(np.tile(RM, (len(P), 1)), f, .80, 1.14); c = c * (1 - .13 * (np.abs(((th * .125) / .0115) % 1 - .5) < .10))[:, None]; dp = z > -.01; c = garis_j(c, np.where(dp, np.abs(x) - np.interp(y, [.795, .95, 1.12], [.0006, .0173, .034]) - .0060, 9.0), .0022); c = garis_j(c, y - .8045, .0022); c = garis_j(c, np.where(y > 1.0, np.hypot(x / 1.1, z + .012) - .078, 9.0), .0020); bt = np.abs(x) > .100; c = garis_j(c, np.where(bt & (y > 1.03), np.abs(x) - .1180, 9.0), .0018); return np.where((dp & (x < 0))[:, None], teratai_cat(c, x, y, -.066, .985, .0270, EM, "#e8a79a"), c)
    def garis_j(c, d, w_=.0026): return garis_cat(c, d, w_, EM, "#16201f")
    def celana_c(P, N, b):
        x, y, z = P.T; u = np.abs(x) - LP; a = np.arctan2(u, z); f = np.sin(6 * a + 18 * y + 1.2 * np.sin(20 * y)); c = lipat_kain(np.tile(CN, (len(P), 1)), f, .76, 1.14); m = .0250; gx, gy = (a * .078) / m, y / m; c = c * (1 - .10 * (np.abs(gx % 1 - .5) < .12) - .10 * (np.abs(gy % 1 - .5) < .12))[:, None]; c = lerp(c, rgb("#a9805a"), .28 * (np.abs(gx % 1 - .18) < .035) + .28 * (np.abs(gy % 1 - .18) < .035)); c = lerp(c, TT, .7 * g(u - .002, .0011) * 0 + .6 * g(x, .0011) * (y > .70))
        q = (x < 0) & (z > 0); dx, dy = (x + LP + .008) / .030, (y - .455) / .030; d = np.maximum(np.abs(dx), np.abs(dy)) - 1; c = np.where((q & (d < 0))[:, None], RM * 1.10, c); c = lerp(c, rgb("#e6d3a0"), .9 * (q & (np.abs(d + .16) < .045) & ((np.floor((x + y) / .0055) % 2) < 1))); c = lerp(c, TT, .7 * q * g(d * .030, .0011)); return c
    def kaus_c(P, N, b): y = P[:, 1]; k = np.floor(y / .0165) % 2; c = np.where((k < 1)[:, None], KR * .96, RM * 1.12); return c * (1 - .10 * (np.sin(y * 1500) > .4))[:, None]
    def syal_c(P, N, b): x, y, z = P.T; f = np.sin(9 * np.arctan2(x, z) + 30 * y); c = lipat_kain(np.tile(rgb("#d8943a"), (len(P), 1)), f, .78, 1.12); k = np.sin((x * .8 + y + z * .5) * 620); return c * (1 - .06 * (k > .3))[:, None]
    def ekor_c(P, N, b): y = P[:, 1]; c = syal_c(P, N, b); e = y - y.min(); c = np.where(((e > .020) & (e < .028) | (e > .036) & (e < .044))[:, None], RM * 1.15, c); return np.where((e < .012)[:, None], rgb("#efe0b8"), c)
    def jam_c(P, N, b):
        R, q = b["lokal"]; L_ = (P - q) @ R; x, y = L_[:, 0], L_[:, 2]; r = np.hypot(x, y); t = np.arctan2(x, y); c = np.tile(rgb("#f6eeda"), (len(P), 1)); k = np.abs(((t / TAU * 12) + .5) % 1 - .5) * TAU / 12 * r; c = lerp(c, rgb("#3a2a20"), .95 * (r > .0135) * (r < .0170) * sst(-k, -.0011, -.0006))
        for a, L2, w_ in ((rad(62), .0092, .0011), (rad(-58), .0130, .0008)): d = np.abs(x * cos(a) - y * sin(a)); s = x * sin(a) + y * cos(a); c = lerp(c, rgb("#8a2e22") if L2 > .01 else rgb("#2a1c16"), .95 * (s > -.002) * (s < L2) * sst(-d, -w_ - .0005, -w_))
        return lerp(c, rgb("#b98a3c"), .9 * sst(r, .0172, .0178))
    def ukur_c(P, N, b): R, q = b["lokal"]; L_ = (P - q) @ R; x, y = L_[:, 0], L_[:, 2]; r = np.hypot(x, y); t = np.arctan2(x, y); c = np.tile(rgb("#123a38"), (len(P), 1)); k = np.abs(((t / TAU * 16) + .5) % 1 - .5) * TAU / 16 * r; h = .9 * (r > .0108) * (r < .0140) * sst(-k, -.0010, -.0005) * (np.abs(t) < 2.3); d = np.abs(x * cos(.7) - y * sin(.7)); s = x * sin(.7) + y * cos(.7); h = np.maximum(h, (s > -.001) * (s < .0115) * sst(-d, -.0013, -.0008)); return lerp(c, rgb("#7ff0d0"), h), (.55 * h)[:, None] * rgb("#7ff0d0")
    def kelopak_c(w0, w1, isi):
        """muka luar: kuningan berukir urat dan lajur enamel tengah; muka dalam: enamel bergradasi berbingkai"""
        def f(P, N, b):
            u, v = b["uvp"].T; dl = v > 1.001; v = v % 2; hw, hh = b["uk"]; k = np.abs(u); lg = rgb(w0); c = np.tile(lg, (len(P), 1)) * (1.10 - .26 * v + .12 * np.sin(u * 2.2 + 3 * v))[:, None]; d = np.minimum((1 - k) * hw * .9, (1 - v) * hh * .7)
            em = lerp(np.tile(rgb(isi), (len(P), 1)), rgb(w1), .75 * sst(v, .30, .95)); m0 = np.clip(1 - np.abs(v - .50) / .36, 0, 1) ** .6 * .34; lj = (k < m0) & (m0 > .02); md = (d > .0062) & (v > .14) & (v < .94); m = np.where(dl, md, lj); c = np.where(m[:, None], em, c); tp = d - .0062; e = np.where(dl, tp, (k - m0) * hw); c = lerp(c, rgb("#3a2410"), .80 * g(e, .0010) * np.where(dl, v > .13, m0 > .02))
            ur = np.abs(((k - .10 * v) * 6.0 + 2.0 * (1 - v)) % 1 - .5); c = lerp(c, lg * .55, .55 * (~m) * (ur < .055) * (k > .08) * (d > .0055)); c = lerp(c, rgb(w0) * .75, .40 * (m & (np.abs(((k * 5 + 1.6 * v) % 1) - .5) < .05))); return lerp(c, rgb("#ffe2a0"), .40 * sst(-d, -.0030, -.0006))
        return f
    for n_, f in dict(kemeja=kemeja_c, gulungan=gulungan_c, rompi=rompi_c, celana=celana_c, kaus_kaki=kaus_c, syal=syal_c, muka_jam=jam_c, muka_ukur=ukur_c, kelopak_luar=kelopak_c("#b98a3c", "#7fe0c0", "#2c8f80"), kelopak_dalam=kelopak_c("#b06a44", "#ffd9b8", "#d98a72")).items(): cat_fungsi(n_, f)
    cat_polos(rompi_dalam="#1d2c2d", rompi_lis="#c9973f", manset_celana="#5e4230", lipatan_bot="#8a6242", kaus_ekor="#d8943a"); cat_fungsi("tangan", cat_tangan(KULIT, .58, "#6d4a33")); cat_fungsi("kuningan_pelat", cat_baja("#b98a3c", .25, "#8a6228"))
    for n_, w_ in dict(ransel="#7a4f34", saku_ransel="#8a5c3c", tali="#6b4630", sabuk="#5a3a28", kantong="#7a5236", bot="#573827", tabung_kulit="#6b4630").items(): cat_fungsi(n_, cat_kulit(w_))
    for b in TK.B: b
    cat_fungsi("syal_ekor", ekor_c); cat_fungsi("sol", cat_sol("#3a2c26", "#221814"))

def pakaian():
    kemeja(); f = rompi(); bawah_(); sabuk_(f); syal_(); jam_saku(f); kunci_inggris(f); return f
def kepala_(): kulit(); rambut_ren(); pensil()
def bentuk():
    warna(); kepala_(); f = pakaian(); ransel(f); tali_ransel(f); tangan_ren()
try: from jurus import gerak, EFEK_SENDIRI
except ImportError:
    def gerak(): klip_siap("Diam")
