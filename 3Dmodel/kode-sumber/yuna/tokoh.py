# Yuna - penjaga lentera: kimono merah putih dengan satu lengan lepas, hakama gembung, jimat kertas, lonceng, lentera kertas. Dibuat dari gambar turnaround (depan, samping, belakang).
from bagian_siap import *; import lukisan as LK
NAMA = "Yuna"; VERSI = "1.0"
UKURAN = dict(tinggi=1.60, kepala=.89, kaki=1.10, badan=1.05, lengan=1.09, bahu=.99, pinggul=1.0)
EFEK = dict(utama="#ff6a5a", terang="#fff2e6", kedua="#ffb870", percik="#ffe0a0", inti="#ffffff")
KULIT = "#fdece3"; WB = lambda V: w_batang(V, .84, .905)

# ================================================================= rambut hitam lurus: poni rata, dua helai pipi, setengah diikat dengan sanggul kecil
T0 = A(0, 1.402, -.140)
def helai_rata(nama, P_, w, tebal=.0060, W=kep, n=20, **x):
    """helai panjang berujung rata"""
    k = len(P_); rambut(nama, P_, list(np.interp(np.linspace(0, 1, k), [0, .25, .6, 1], [w * .45, w * 1.02, w * 1.08, w * .84])), list(np.interp(np.linspace(0, 1, k), [0, .3, .8, 1], [tebal * .5, tebal * 1.35, tebal, tebal * .55])), n, bobot_=W, **x)
def rambut_yuna():
    rambut_dasar(); lukis.acak(43); rambut_belakang(1.020, 19, 82, 278, .15, .005)
    sisir_semua(T0, ((0, 56), (40, 48), (62, 20), (110, 10), (178, 4)), 14, .0215, 37)
    poni_rata(1.3290, 9, .076, .0155, .0022, turun_tepi=.006)
    for sd in (-1, 1):
        for a0, a1, x, y, z, w, up in ((46, 60, .0930, 1.258, .066, .0150, .005), (58, 72, .1030, 1.252, .046, .0145, .002)): helai_rata("poni", [bl(sd * a0 * .5, 85, .0095), bl(sd * a0 * .8, 72, up + .0065), bl(sd * a0, 54, up + .0085), bl(sd * (a0 + a1) / 2, 32, up + .0100), bl(sd * a1, 10, up + .0085), (sd * (x + .006), 1.296, z + .005), (sd * x, y, z)], w)
        n = "kanan" if sd < 0 else "kiri"; Pm = kurva([(sd * .112, 1.300, .020), (sd * .114, 1.230, .036), (sd * .108, 1.165, .066), (sd * .100, 1.110, .094), (sd * .096, 1.066, .104)], 40); w_ = tulang_rantai(f"helai_{n}", Pm, [0, 13, 26, 39], "kepala", kaku=(44, 36, 30), batas=("badan", .0, 1))
        for dx, dz, dy, w in ((-.010, .006, .004, .0135), (.006, -.006, .000, .0135), (-.002, .010, -.004, .0120)): helai_rata("rambut_smp", [bl(sd * 74, 40, .012), bl(sd * 80, 16, .013)] + [q + A(sd * dx, dy * (i > 3), dz) for i, q in enumerate(Pm[[2, 10, 18, 26, 33, 39]])], w, .0056, lambda V, w_=w_, sd=sd: campur(kep(V), w_(V), sst(-V[:, 1], -1.32, -1.25)), 24, acuan=lambda p, sd=sd: nrm(A(sd * .55, .05, .85) if p[1] < 1.25 else luar(p)))
    c = T0 + A(0, .000, -.014)                                                # sanggul kecil
    for i in range(7): a = TAU * i / 7; R = ry(math.degrees(a)) @ rz(28); V, T, _ = elip_jaring(c, (.0150, .0310, .0285), rz(math.degrees(a) * .5) @ rx(20), 11, 14); Vn, Tn, N, _ = normal_halus(V, T); bagian("sanggul", Vn, Tn, N, kep(Vn), "rambut", uv=np.column_stack([np.clip(.5 + (Vn[:, 0] - c[0]) / .07 * cos(a) + (Vn[:, 1] - c[1]) / .07 * sin(a), .05, .95), Vn[:, 1]]), tex="rambut", garis=.0013)
    # pita merah putih, ekor pita, butir giok
    p = T0 + A(0, -.026, -.030); o = nrm(A(0, .05, -1)); t = tulang("pita_rambut", "kepala", p, (0, -.12, -.01), 26, 3.0, .9, 50, batas=("kepala", -.02, -1)); jaring("pita_garis", pita_tali(p, o, A(0, 1, 0), .92, (), .0044, (.040, -.030)), "kepala", "pita_garis", garis=.0009, rapat=1.6)
    for s in (-1, 1):
        q = [p + A(s * .010, .040, .004), p + A(s * .020, .058, .000), p + A(s * .030, .082, .002)]; jaring("pita_garis", helai(q, [.0052, .0066, .0070], [.0028] * 3, lambda _: o, 8, 6, 1.0), "kepala", "pita_garis", garis=.0009, rapat=1.6)
        q = [p + A(s * .004, -.004, -.002), p + A(s * .014, -.040, -.008), p + A(s * .022, -.072, -.006), p + A(s * .020, -.100, -.004)]; jaring("pita_garis", helai(q, [.0040, .0066, .0070, .0052], [.0028] * 4, lambda _: o, 11, 6, 1.0), t, "pita_garis", garis=.0009, rapat=1.6); e = q[-1]; jaring("giok", gabung(elip_jaring(e + A(0, -.007, 0), (.0056, .0056, .0056), None, 7, 10), putar_jaring([(0, .002), (.0026, 0), (.0062, -.018), (.0046, -.026), (0, -.029)], e + A(0, -.014, 0), 11)), t, "giok", garis=.0008)

# ================================================================= obi dan bagian bawah kimono
OB = [(1.00, .121, .108, .013), (.955, .1235, .1115, .012), (.905, .1225, .1120, .010), (.862, .1270, .1130, .008), (.82, .134, .119, .006), (.76, .150, .135, .003)]; FO = kerucut(OB); FOL = FO.tebal(.0075)
PB_ = [(.90, .120, .106, .010), (.82, .134, .120, .007), (.76, .154, .140, .004), (.70, .176, .160, .002), (.60, .196, .128, 0), (.46, .206, .120, 0), (.36, .150, .090, 0)]
def kimono_():
    kimono("kimono", "kerah", "juban", lengan=(.012, .050)); [b.update(rapat=1.8) for b in TK.B if b["nama"] == "kimono_atas"]
    kain_bawah("bawahan", lambda t: .702 - .010 * cos(t) - .010 * float(sst(t % TAU, .05, .10) * (1 - sst(t % TAU, .10, 1.2))), y_atas=.872, prof=[(.88, .117, .102, .010), (.82, .132, .117, .007), (.76, .154, .139, .004), (.70, .177, .160, .002), (.62, .196, .180, .001)], gelombang=.0035); TK.B[-1]["rapat"] = 1.6
    tabung_lengan("kiri", [(.004, .0455), (.03, .0460), (.08, .0450), (.135, .0425), (.170, .0400)], "dalam_hitam", "lengan_hitam", rapat=1.0)
def tali_pinggang():
    lilit("obi", FO, .902, .094, .0010, .0065, "obi", WB, 72, rapat=1.5)
    for y, l in ((.955, .016), (.851, .014)): lilit("lis_obi", FO, y, l, .0052, .0036, "lis_obi", WB, 72, rapat=1.2)
    y0 = .909; th = np.linspace(0, TAU, 80, endpoint=False); jaring("tali_merah", kepang_tali(np.array([titik_lilit(FOL, t, y0, .0060)[0] for t in th]), .0068, keluar, 62, 6, True), WB, "tali_merah", garis=.0010)
    a = .52; p, o = titik_lilit(FOL, a, y0, .0125); jaring("tali_merah", pita_tali(p, o, A(0, 1, 0), 1.0, (), .0052, (.040, .018)), di(WB, p), "tali_merah", garis=.0010); t = tulang("rumbai_obi", "pinggul", p, (0, -.14, .01), 24, 3.0, 1.0, 50, batas=("pinggul", .0, 1), tegak=False); s_ = nrm(np.cross(A(0, 1, 0), o))
    for dx, l in ((-.008, .086), (.012, .094)): q = [p + o * .002, p + s_ * dx + A(0, -l * .5, 0) + o * .012, p + s_ * dx * 1.2 + A(0, -l, 0) + o * .016]; jaring("tali_merah", kepang_tali(kurva(q, 18), .0046, lambda _: o, 80, 5), t, "tali_merah", garis=.0009); jaring("rumbai_merah", rumbai(q[-1], .044, .0068), t, "rumbai_merah", 55, garis=.0009, pusat=q[-1])
    # simpul segitiga di punggung
    p, o = titik_lilit(FOL, math.pi, y0 - .002, .0130); jaring("simpul_blk", gabung(pipa([p + A(-.026, .012, 0), p + A(.026, .012, 0), p + A(0, -.018, .000)], .0062, m=7, acuan=lambda _: A(0, 0, -1), tutup=True, halus=False)), WB, "tali_merah", garis=.0010)
    # tongkat kayu kecil (suling) terselip miring dan ikat kulit pembawa lentera
    pt = lambda t, y, g: titik_lilit(FO, t, y, g)[0]; q = [pt(-1.02, .806, .020), pt(-.62, .842, .0200), pt(-.18, .884, .0180), pt(.10, .908, .0175)]; jaring("suling", pipa(kurva(q, 18), [.0118, .0112, .0106, .0100], 18, 12, halus=False), di(WB, A(0, .86, .1)), "kayu", garis=.0012, rapat=1.4); jaring("lis_suling", gabung(*[pipa([kurva(q, 18)[k] + (lambda R: R @ A(cos(b) * .0122, 0, sin(b) * .0122))(arah(kurva(q, 18)[k + 1] - kurva(q, 18)[k])) for b in np.linspace(0, TAU, 16, endpoint=False)], .0018, m=5, acuan=lambda _: nrm(kurva(q, 18)[9] - kurva(q, 18)[8]), tutup=True) for k in (1, 15)]), di(WB, A(0, .86, .1)), "lis_obi", garis=.0007)
    q = [pt(-.10, .872, .0160), pt(.30, .842, .0190), pt(.62, .822, .0230), pt(.88, .810, .0300), pt(1.02, .806, .0380)]; jaring("ikat_lentera", pipa(kurva(q, 22), [.0070, .0082, .0082, .0090], 22, 9, halus=False), "pinggul", "kulit_lilit", garis=.0011, jalur=kurva(q, 22), rapat=1.3); return q[-1]
def jimat_kertas():
    """dua lembar jimat dan lonceng tergantung dari tali obi"""
    for i, (a, y, mr) in enumerate(((-.42, .866, 1), (math.pi + .46, .866, -1))):
        p, o = titik_lilit(FOL, a, y, .0165); t = tulang(f"jimat_{i + 1}", "pinggul", p + A(0, .032, 0), (0, -.14, 0), 26, 3.2, .8, 40, batas=("pinggul", .0, 1 if i == 0 else -1), tegak=False); s_ = nrm(np.cross(A(0, 1, 0), o)); d = nrm(A(0, -1, 0) + s_ * -.10 * mr + o * .10); sm = nrm(np.cross(d, o)) * -1; G = np.array([[p + d * (.104 * v) + sm * (.0205 * u) + o * (.004 * sin(v * 3)) for u in np.linspace(-1, 1, 7)] for v in np.linspace(0, 1, 9)]); nk = np.cross(G[4, 4] - G[4, 3], G[5, 3] - G[4, 3]) @ o; lembar("jimat", G if nk > 0 else G[:, ::-1], .0024, t, "jimat", 60, garis=.0010, rapat=2.2); jaring("tali_coklat", gabung(*[pipa(kurva([p + d * .010 + o * .003 + sm * x * .3, p + A(0, .016, 0) + sm * x + o * .006, p + A(0, .040, 0) + o * .004], 9), .0016, 9, 5, halus=False) for x in (-.006, .006)]), t, "kayu_tua", garis=.0006)
    p, o = titik_lilit(FOL, math.pi - .62, .826, .0310); q, _ = titik_lilit(FOL, math.pi - .62, .892, .0080); t = tulang("lonceng", "pinggul", q, (0, -.08, 0), 24, 2.8, 1.2, 44, batas=("pinggul", .0, -1), tegak=False); TK.KAKU.add(t); jaring("lonceng", lonceng(p, .0270), t, "lonceng", garis=.0011, pusat=p, jari_=.0270); jaring("tali_coklat", gabung(*[pipa(kurva([p + A(0, .034, 0), (p + q) / 2 + A(x, .014, 0) + o * .004, q], 9), .0022, 9, 5, halus=False) for x in (-.006, .006)]), t, "kayu_tua", garis=.0007)
def lentera_(c, uk, t):
    """lentera kertas bulat telur: c = titik gantung"""
    q = lambda y: c + A(0, y * uk, 0); L = lambda pr, seg=26: putar_jaring([(r * uk, y * uk) for r, y in pr], c, seg); Y0, Y1 = -.046, -.158; n = 25; ys = np.linspace(Y1, Y0, n); u = (ys - Y1) / (Y0 - Y1) * 2 - 1; rr = .0520 * (1 - np.abs(u) ** 3.2 * .42) - .0011 * np.abs(np.sin(np.arange(n) * math.pi / 2)); jaring("kertas_lentera", L([(0.010, Y1)] + list(zip(rr, ys)) + [(.010, Y0)]), t, "kertas_lentera", garis=.0014, pusat=q((Y0 + Y1) / 2), uk=uk, rapat=2.0)
    jaring("bingkai_lentera", gabung(L([(.012, Y0 - .003), (.0300, Y0 - .004), (.0322, Y0 + .001), (.0318, Y0 + .012), (.0285, Y0 + .015), (0, Y0 + .015)], 20), L([(0, Y1 - .013), (.0270, Y1 - .012), (.0305, Y1 - .008), (.0305, Y1 + .001), (.0285, Y1 + .005), (.012, Y1 + .004)], 20), pipa(kurva([q(Y0 + .010) + A(-.0240, 0, 0) * uk, q(Y0 + .030) + A(-.0215, 0, 0) * uk, q(-.002) + A(-.0100, 0, 0) * uk, q(.002), q(-.002) + A(.0100, 0, 0) * uk, q(Y0 + .030) + A(.0215, 0, 0) * uk, q(Y0 + .010) + A(.0240, 0, 0) * uk], 22), .0032 * uk, 22, 6, halus=False)), t, "bingkai", 50, garis=.0011)
    e = q(Y1 - .034); jaring("giok", elip_jaring(e, (.0105 * uk,) * 3, None, 8, 12), t, "giok", garis=.0009); jaring("tali_coklat", pipa([q(Y1 - .012), e + A(0, .008, 0)], .0018, 3, 5, halus=False), t, "kayu_tua", garis=.0006); f = e + A(0, -.014, 0); jaring("rumbai_lentera", rumbai(f, .070 * uk, .0074 * uk, 15), t, "rumbai_lentera", 55, garis=.0010, pusat=f, gantung=True)
def lentera(q):
    c = q + A(.012, -.012, .000); t = tulang("lentera", "pinggul", c, (0, -.15, 0), 20, 2.6, 1.3, 60, tegak=False); TK.KAKU.add(t); TK.SKALA["lentera"] = lambda h: h < .5; lentera_(c, 1.0, t); jaring("cincin", cin(c + A(0, .002, 0), .0075, ry(70), .0022), "pinggul", "kayu_tua", garis=.0008)
    from gerak_alat import rangka_lokal; Rt, ct = rangka_lokal("kanan", 0); ct = ct + SENDI["kanan"][2]; th = tulang("lentera_tangan", "tangan_kanan", ct, (0, -.15, 0), 24, 2.8, 1.4, 120, tegak=False); TK.KAKU.add(th); TK.SKALA["lentera_tangan"] = lambda h: h >= .5; lentera_(ct + A(0, -.004, 0), 1.05, th)

# ================================================================= lengan lebar: kiri lepas, kanan bersambung dan terbelah di siku
def garis_dalam(sd, a, b):
    """jarak dari garis a-b, + di sisi badan (|x| kecil)"""
    a, b = A(*a), A(*b); u = (a - b) / np.linalg.norm(a - b); m = A(-u[1], u[0]); m = m if m[0] < 0 else -m; return lambda P: (sd * P[..., 0] - a[0]) * m[0] + (P[..., 1] - a[1]) * m[1]
CUFF = {"kiri": garis_dalam(1, (.366, .880), (.276, .612)), "kanan": garis_dalam(-1, (.348, .912), (.276, .612))}; BELAH = garis_dalam(-1, (.226, .985), (.268, .620)); s_l = lambda P, n: (P - SENDI[n][0]) @ ARAH[n]; FS = {}
def lengan_():
    KI = [(.210, 1.076), (.226, 1.060), (.300, .966), (.366, .880), (.366, .880), (.276, .612), (.276, .612), (.205, .648), (.180, .760), (.158, .880), (.138, 1.000), (.138, 1.000)]; KA = [(.060, 1.164), (.118, 1.166), (.160, 1.146), (.262, 1.020), (.348, .912), (.348, .912), (.276, .612), (.276, .612), (.205, .648), (.180, .760), (.158, .880), (.112, .985), (.060, 1.020)]
    FS["kiri"] = lengan_lebar("lengan_kiri", "kiri", KI, [lambda P: s_l(P, "kiri") - .112, lambda P: CUFF["kiri"](P) - .010], "lengan_kiri", "lapis_merah"); FS["kanan"] = lengan_lebar("lengan_kanan", "kanan", KA, [lambda P: -P[..., 0] - .080, lambda P: CUFF["kanan"](P) - .010, lambda P: mx(BELAH(P), -(P[..., 2] + .006), .196 - s_l(P, "kanan"))], "lengan_kanan", "lapis_merah"); buang_ketiak(FS["kanan"][2][1], .085)
    for n, sd in SISI:                                                      # tali kecil dan rumbai di sudut bawah lengan
        t = f"lengan_baju_{n}"; p = A(sd * .268, .630, .004); e = tulang(f"rumbai_lengan_{n}", t, p, (0, -.10, 0), 22, 2.8, 1.0, 80, tegak=False); jaring("tali_merah", pita_tali(p + A(0, -.006, 0), A(0, 0, 1), A(0, 1, 0), .62, (), .0050, (.036, .026)), e, "tali_merah", garis=.0008)
        for dx, l in ((-.008, .034), (.009, .038)): q = p + A(dx, -l, .002); jaring("tali_merah", tali_pilin(kurva([p + A(0, -.006, .002), p + A(dx * 1.3, -l * .6, .003), q], 8), .0027), e, "tali_merah", garis=.0007); jaring("rumbai_merah", rumbai(q, .036, .0058, 11), e, "rumbai_merah", 55, garis=.0008, pusat=q)
        pr = lambda s: float(np.interp(s, [.12, .20, .24, .30, .34, .375, .39], [.0400, .0375, .0365, .0330, .0300, .0278, .0278])); tabung_lengan(n, [(.236, pr(.236) + .0030), (.27, pr(.27) + .0030), (.31, pr(.31) + .0030), (.35, pr(.35) + .0032), (.388, pr(.388) + .0036)], "balut_hitam", rapat=1.5); jaring("ikat_lengan", gabung(*[pipa([di_lengan(n, s + am * sin(a + fs), a, pr(s) + .0044)[0] for a in np.linspace(0, TAU, 26, endpoint=False)], .0030, m=6, acuan=lambda p, n=n: ARAH[n], tutup=True, pipih=.5) for s, am, fs in ((.244, .000, 0), (.276, .016, 0), (.276, .016, math.pi), (.322, .016, 0), (.322, .016, math.pi), (.360, .000, 0))]), wl(n), "tali_hitam", garis=.0007); pelat_tangan(n, "balut_hitam_rata", .056, .80, .52)
    lengan_kulit(dari=.10, sisi=("kanan",)); lengan_kulit(dari=.150, sisi=("kiri",)); b, d = SENDI["kanan"][0], ARAH["kanan"]; p = A(-.228, .966, .046); jaring("bros", gabung(elip_jaring(p, (.0072, .0072, .0050), None, 7, 12), *[elip_jaring(p + A(cos(a) * .0072, sin(a) * .0072, .001), (.0032,) * 3, None, 5, 7) for a in np.arange(6) * TAU / 6]), FS["kanan"][1], "lonceng_emas", garis=.0008)
    jaring("tali_coklat", gabung(*[pipa(kurva([p, p + A(dx * .5, -.020, .004), p + A(dx, -.044, .003)], 7), .0016, 7, 5, halus=False) for dx in (-.004, .005)]), FS["kanan"][1], "kayu_tua", garis=.0006)

# ================================================================= hakama gembung, kaki, pita putih, sepatu tabi
CL = bentuk_celana([(.000, .73, 0, .0690), (.010, .665, .001, .0735), (.019, .60, .003, .0830), (.026, .48, .004, .0900), (.024, .420, .002, .0890), (.012, .372, -.002, .0730), (.003, .340, -.004, .0540)], gabung_=.006, kerut=((.372, .030, .0036, 120),))
def bawahan():
    pasang_celana(CL, .326, "hakama", rapat=1.35); kaki("ketat", y_bawah=.13, warna_pinggul="ketat"); TK.B.pop()
    sepatu(.172, "bot", "sol", None, longgar=.003)
    for n, sd in SISI:
        f = bentuk_kaki(sd).tebal(.0010); pita_silang_betis(sd, f, [(.292, .020)], "pita_putih", .0105, .0034, (.322,), .316, .86); fb = bentuk_bot(sd, .172, .003); w = lambda V, sd=sd: w_kaki(V, sd); X = titik_kaki(sd); zf = lambda x, y, z: X(x, y, z)
        for Q in ([X(-.040, .030, .020), X(-.030, .050, .060), X(-.004, .052, .098), X(.032, .048, .062), X(.042, .030, .020)], [X(-.004, .062, .080), X(-.020, .086, .046), X(-.004, .108, .036), X(.018, .084, .046), X(-.004, .062, .080)][:3], [X(-.004, .108, .036), X(.030, .080, .010), X(.036, .040, -.030)], [X(-.004, .108, .036), X(-.030, .080, .010), X(-.036, .040, -.030)]): tali_jalur("tali_bot", fb, Q, .0068, .0032, "tali_bot", w, g=.0006, n=18, garis=.0007, tempel=True)
        q = X(-.002, .108, 0); q = q + Z_ * (cari_luar(fb, q, Z_) + .004); jaring("tali_bot", gabung(elip_jaring(q, (.0060, .0052, .0045), None, 6, 9), pita_tali(q, Z_, A(0, 1, 0), .30, ((-.030, -.030), (.030, -.030)), .0060)), w, "tali_bot", garis=.0007)
def tutupi():
    """bagian dalam yang tertutup obi dan lengan dibuang supaya tidak menembus"""
    for b in TK.B:
        c = b["V"][b["T"]].mean(1)
        if b["nama"] in ("kulit", "kulit_blk"): buang(b, (c[:, 1] < 1.135) & ((np.abs(c[:, 0]) > .050) | (c[:, 2] < .0)))
        if b["nama"] == "kimono_atas": buang(b, (c[:, 0] < -.120) & (np.linalg.norm(np.cross(c - SENDI["kanan"][0], ARAH["kanan"]), axis=1) < .052) & (s_l(c, "kanan") > .010))

# ================================================================= warna
def warna():
    lukis.acak(91); wajah(kulit=KULIT, iris="#8a6bbf", iris_bawah="#d9c6f2", mata="sayu", bentuk="oval", pola="kelopak", sorot="lonjong", alis="#2c2930", alis_gaya="lurus", alis_tebal=.80, alis_miring=.03, hidung="kecil", mulut="datar", rona_pipi=.16, garis_mata="#2a2230", tinggi_mata=1.0)
    warna_rambut("#3d3b46", ujung="#312f38", y_ujung=1.10, lembut=.08, kilau="#a6a5ba", y_bawah=.99, sorot="#484653", serat=.7)
    cat_polos(juban="#dcd7d4", lis_obi="#7d6548", kayu_tua="#4e4036", bingkai="#3a312c", dalam_hitam="#383230", tali_hitam="#5d5046", ketat="#383230", pita_putih="#d2ccca", tali_bot="#8a7458", sol="#6d5843", balut_hitam_rata="#332d2b", lonceng_emas="#a88e50"); bahan("kilap", "giok", "lonceng", "lonceng_emas"); TK.POLOS["giok"] = "#5da588"; bahan("licin", "suling")
    g = g_; MRH, MR2 = rgb("#7c3430"), rgb("#4c1f1f"); PT, PT2 = rgb("#d9d4d0"), rgb("#8d8492"); LD, LB_, LL, LM = LK.merah_depan(), LK.merah_blk(), {n: LK.lengan(n) for n in ("kiri", "kanan")}, {n: LK.lengan_blk(n) for n in ("kiri", "kanan")}; LW = LK.bawahan_depan(); OBG = rgb("#3b3635")
    def lipatan(P): x, y, z = P.T; return np.sin(x * 60 + 3 * np.sin(y * 30)) * np.exp(-((y - .985) / .03) ** 2)
    def kimono_c(P, N, b):
        x, y, z = P.T; dp = z > 0; put = np.tile(PT, (len(P), 1)); put = lerp(put, PT2, .28 * sst(lipatan(P), .3, .9)); mer = np.where(dp[:, None], LD.contoh(x, y), LB_.contoh(-x, y)); m = np.where(dp, d_ats(P) > .0, x > 0); m = m & (x > -.13); c = np.where(m[:, None], mer, put); c = lerp(c, MR2, .8 * g(x, .0012) * ~dp); s = s_l(P, "kiri"); c = np.where(((s > -.012) & (x > .10) & (y > 1.03))[:, None], MRH * 1.10, c); return lerp(c, rgb("#cf9184"), .8 * g(s + .012, .0011) * (x > .10) * (y > 1.03))
    def kerah_c(P, N, b): x, y, z = P.T; d = b["sisi"](P) + b["ins"]; c = np.tile(PT, (len(P), 1)) * (1 - .05 * sst(d, .02, .036))[:, None]; m = ((d < .0072) & (z > -.03)) | ((z <= -.03) & (y > tinggi_kerah(P, 1.170) - .010)); c = np.where(m[:, None], MRH, c); return lerp(c, MR2, .8 * g(d - .0072, .0009) * (z > -.03))
    def bawahan_c(P, N, b): x, y, z = P.T; dp = z > -.02; u, v = b["uvp"].T; c = np.where(dp[:, None], LW.contoh(x, y), np.where((x > 0)[:, None], LB_.contoh(-x, y), PT)); mr = dp & (x < -.004) & (x > -.044 - .10 * np.clip(.86 - y, 0, 1)) & (z > 0); c = np.where(mr[:, None], MRH, c); c = lerp(c, rgb("#6c6070"), .8 * (g(x + .004, .0014) + g(x + .044 + .10 * np.clip(.86 - y, 0, 1), .0012)) * (z > 0)); c = lerp(c, MR2, .8 * g(x, .0012) * (z < -.02)); c = lerp(c, PT2, .6 * g((1 - v % 2) * .165 - .0105, .0010) * ~mr); return np.where((v > 1.5)[:, None], MRH * .9, c)
    def lengan_c(n):
        sd = -1 if n == "kanan" else 1
        def f(P, N, b):
            x, y, z = P.T; c = lerp(LM[n].contoh(sd * x, y), LL[n].contoh(sd * x, y), sst(N[:, 2], -.3, .3)); q = CUFF[n](P) - .010; a = (y - .612)
            if n == "kanan": q = np.where((z > -.012) & (s_l(P, n) > .175), BELAH(P), q)
            tb = q < .040; ds = np.sin(y * 150 + 1.0) > -.45; c = np.where((np.abs(q - .0200) < .0036)[:, None] & ds[:, None] & (y < 1.0)[:, None], MRH, c); c = lerp(c, PT2, .55 * (g(q - .0062, .0010)) * tb); s = s_l(P, n); return c if n == "kanan" else lerp(np.where((s < .122)[:, None], PT * .96, c), PT2, .7 * g(s - .122, .0010))
        return f
    def obi_c(P, N, b): t, v = b["uvp"].T; c = np.tile(OBG, (len(P), 1)) * (1 + .05 * np.sin(t * 700) * np.sin(v * 60))[:, None]; return lerp(c, OBG * .55, .6 * g(np.abs(v) - .52, .03))
    def merah_tali(P, N, b): return np.tile(rgb("#7e302d"), (len(P), 1)) * (1 + .15 * np.sin(P @ A(700, 900, 600)) + .10 * N[:, 1])[:, None]
    def garis_pita(P, N, b): q = np.sin(P @ A(260, 330, 120)); return np.where((q > .1)[:, None], rgb("#dcd4cf"), rgb("#a2453f"))
    def kayu_c(P, N, b): return np.tile(rgb("#7e6342"), (len(P), 1)) * (1 + .12 * np.sin(P @ A(420, 60, 200) + 3 * np.sin(P @ A(60, 90, 40))))[:, None]
    def lilit_c(P, N, b): Q = b["jalur"]; k = np.argmin(np.linalg.norm(P[:, None] - Q[None], axis=2), 1); s = np.linalg.norm(Q[1] - Q[0]) * k + ((P - Q[k]) @ nrm(Q[-1] - Q[0])); f_ = (s / .013 + .4 * np.sin(P @ A(90, 200, 90))) % 1; c = np.tile(rgb("#6a5239"), (len(P), 1)) * (1.12 - .25 * f_)[:, None]; return lerp(c, rgb("#33271d"), .85 * g(np.minimum(f_, 1 - f_) * .013, .0012))
    def jimat_c(P, N, b):
        u, v = b["uvp"].T; v = v % 2; X_, Y_ = (u - .5) * .041, v * .104; c = np.tile(rgb("#c9ab84"), (len(P), 1)) * (1 + .05 * np.sin(X_ * 900) * np.sin(Y_ * 500))[:, None]; d = np.minimum(.0205 - np.abs(X_), np.minimum(Y_, .104 - Y_)); T_ = rgb("#9a4a35"); c = lerp(c, T_, .8 * g(d - .0036, .0008)); c = np.where((np.hypot(X_, Y_ - .009) < .0026)[:, None], rgb("#5a4030"), c); k = np.zeros(len(P))
        for i, (l0, l1, l2, vt) in enumerate(((.0095, .0060, .0100, 1), (.0060, .0095, .0045, 0), (.0100, .0050, .0085, 1), (.0050, .0090, .0065, 1))):
            y0 = .024 + i * .0190
            for q, l in ((0, l0), (.0048, l1), (.0096, l2)): k = np.maximum(k, np.clip(1.5 - np.abs(Y_ - y0 - q - .0010 * np.sin(X_ * 260 + i + q * 900)) / .00085, 0, 1) * (np.abs(X_) < l))
            k = np.maximum(k, np.clip(1.5 - np.abs(X_ - (0 if vt else .0045)) / .00085, 0, 1) * (Y_ > y0 - .002) * (Y_ < y0 + .0125)); k = np.maximum(k, np.clip(1.5 - np.abs(np.abs(X_) - .0040 - (Y_ - y0 - .0096) * .9) / .0008, 0, 1) * (Y_ > y0 + .0100) * (Y_ < y0 + .0150) * (1 - vt * .0))
        return lerp(c, T_, .9 * k)
    def lonceng_c(P, N, b): c0, r = b["pusat"], b["jari_"]; y = (P[:, 1] - c0[1]) / r; c = ramp(np.clip(y * .5 + .5, 0, 1), [(0, "#6f5f33"), (.45, "#9c874b"), (.75, "#bfaa6a"), (1, "#a08b50")]); a = np.arctan2(P[:, 0] - c0[0], -(P[:, 2] - c0[2])); c = np.where(((np.abs(a) < .13) & (y < -.18))[:, None] | (np.hypot(a, (y + .22) * 1.0) < .20)[:, None], rgb("#2a2114"), c); return lerp(c, rgb("#4e4226"), .7 * g((np.abs(y) - .10) * r, .0008))
    def kertas(P, N, b):
        c0, uk = b["pusat"], b["uk"]; q = (P - c0) / uk; y = q[:, 1]; a = np.arctan2(q[:, 0], q[:, 2]); c = ramp(np.clip(np.abs(y) / .056, 0, 1), [(0, "#f6e6cf"), (.6, "#ecd5c2"), (1, "#cfab9c")]); c = lerp(c, rgb("#b98d7e"), .5 * np.clip(1.5 - np.abs(((y / .0093) % 1) - .5) * .0093 / .0008, 0, 1)); e = 0
        for a0 in (.35, .35 + math.pi): da = (a - a0 + math.pi) % TAU - math.pi; X_, Y_ = da * .050, y; d = np.abs(X_) * 1.10 + np.abs(Y_) - .0270; m = (np.abs(da) < 1.3); k = np.clip(1.5 - np.abs(d) / .0016, 0, 1) * m; r_ = np.hypot(X_, Y_); th = np.arctan2(Y_, X_); k = np.maximum(k, ((r_ < .0135 * (.62 + .38 * np.abs(np.cos(2 * th)))) & (r_ > .0034) & (np.abs(np.sin(4 * th)) > .28)) * m); c = lerp(c, rgb("#97392f"), .92 * k); e = np.maximum(e, k)
        return c, (rgb("#ffcf94") * (.34 - .16 * np.clip(np.abs(y) / .056, 0, 1))[:, None]) * (1 - .8 * np.asarray(e))[:, None]
    def hakama_c(P, N, b):
        x, y, z = P.T; sd = np.sign(x); u = np.abs(x) - LP - .018; a = np.arctan2(u, z); c = ramp(np.clip((y - .33) / .5, 0, 1), [(0, "#4a2f2d"), (.18, "#443231"), (.4, "#3b3433"), (1, "#3d3736")]); D_ = rgb("#1f1a1b"); lb = np.interp(y, [.345, .40, .50, .70, .86], [.004, .034, .030, .018, .010]); wj = u * np.interp(y, [.4, .8], [1, 1.0]); m = (np.abs(wj + .004) < lb) & (z > 0) & (y > .345); c = np.where(m[:, None], ramp(np.clip((y - .35) / .5, 0, 1), [(0, "#7e3530"), (1, "#6a2b29")]), c); c = lerp(c, D_, .9 * g(np.abs(wj + .004) - lb, .0013) * (z > 0) * (y > .345)); c = lerp(c, MR2, .6 * g(wj + .004 + lb * .30, .0012) * m)
        for q in (.062, -.052): c = lerp(c, D_, .55 * g(u - q, .0011) * (z > 0) * (y > .42))
        c = lerp(c, D_, .6 * g(u + .004, .0011) * (z < 0)); f = np.sin(a * 6 + 2 * np.sin(y * 22)) * sst(-y, -.62, -.40); c = lerp(c, D_, .35 * sst(f, .4, .95) * ~m); aw = 0
        for a0, y0, r0 in ((.95, .455, .020), (1.25, .430, .024), (1.60, .452, .020), (2.0, .425, .024), (2.5, .446, .022), (-2.2, .432, .022), (-1.0, .440, .018)): q = (a - a0) * .095; r_ = np.hypot(q, y - y0); th = np.arctan2(y - y0, q); aw = np.maximum(aw, np.clip(1.5 - np.abs(((r_ - .0016 * th) / .0068) % 1 - .5) * .0068 / .0010, 0, 1) * (r_ < r0))
        c = lerp(c, rgb("#a2403a"), .55 * aw * ~m); return lerp(c, rgb("#7a2a27"), .35 * sst(-y, -.47, -.37) * ~m * (.5 + .5 * np.sin(P @ A(60, 90, 70))))
    def balut_c(P, N, b): n = "kanan" if P[:, 0].mean() < 0 else "kiri"; s = s_l(P, n); return np.tile(rgb("#37302e"), (len(P), 1)) * (1 + .10 * np.sin(s * 300))[:, None]
    def bot_c(P, N, b): x, y, z = P.T; sd = sd_kaki(P); u = (x - sd * LP) * sd; c = ramp(np.clip(y / .17, 0, 1), [(0, "#322b2a"), (1, "#403836")]); D_ = rgb("#161212"); c = lerp(c, D_, .8 * g(u + .010, .0012) * (z > .070)); f = np.sin(y * 210 + 3 * np.sin(np.arctan2(u, z) * 2)) * np.exp(-((y - .105) / .022) ** 2); c = lerp(c, D_, .45 * sst(f, .2, .8)); return lerp(c, D_, .6 * g(u - .036, .0010) * (y > .05) * (z < .02))
    for n, f in dict(kimono=kimono_c, kerah=kerah_c, bawahan=bawahan_c, lengan_kiri=lengan_c("kiri"), lengan_kanan=lengan_c("kanan"), lapis_merah=lambda P, N, b: np.tile(MRH * .92, (len(P), 1)), obi=obi_c, tali_merah=merah_tali, pita_garis=garis_pita, rumbai_merah=cat_rumbai("#7e302d"), rumbai_lentera=cat_rumbai("#ddd6d0", "#a3362c", .070), kayu=kayu_c, kulit_lilit=lilit_c, jimat=jimat_c, lonceng=lonceng_c, kertas_lentera=kertas, hakama=hakama_c, balut_hitam=balut_c, bot=bot_c).items(): cat_fungsi(n, f)

def bentuk():
    warna(); kulit(); rambut_yuna(); kimono_(); q = tali_pinggang(); jimat_kertas(); lentera(q); bawahan(); lengan_(); tangan(); tutupi()

from jurus import gerak, EFEK_SENDIRI
