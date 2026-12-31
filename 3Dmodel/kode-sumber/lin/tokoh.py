# Lin - pendekar tongkat bambu giok: baju silang hijau bermotif bambu, celana kulot, balutan betis berpita, liontin giok, tongkat di punggung. Dibuat dari gambar turnaround (depan, samping, belakang).
from bagian_siap import *; import lukisan as LK; from gerak_tongkat import tongkat_kembar
NAMA = "Lin"; VERSI = "1.1"
UKURAN = dict(tinggi=1.64, kepala=.885, kaki=1.13, badan=1.05, lengan=1.10, bahu=1.0, pinggul=1.0)
EFEK = dict(utama="#4fd89a", terang="#e2fff0", kedua="#8fd34a", percik="#ffe59a", inti="#ffffff")
KULIT = "#fbdfcb"; WB = lambda V: w_batang(V, .84, .905); PT_ARAH = (-.545, .835, .060); PT_PUSAT = (.030, .915, -.178); PT_ = .640          # tongkat di punggung: arah, pusat, setengah panjang

# ================================================================= rambut hijau tua, kuncir tinggi, dua kepang kecil
T0 = A(.012, 1.472, -.092)
def rambut_lin():
    rambut_dasar((24, 16, -8, -36, -58, -66)); lukis.acak(57); sisir_semua(T0, ((0, 58), (36, 50), (56, 12), (74, -8), (94, -24), (112, -40), (146, -56), (178, -60)), 18, .0215, 41)
    poni_runcing([(-62, -74, -.1050, 1.262, .0150, -.004, .001), (-50, -64, -.0970, 1.292, .0165, -.012, .005), (-37, -52, -.0800, 1.322, .0170, -.014, .002), (-24, -34, -.0540, 1.334, .0175, -.014, .006), (-11, -17, -.0280, 1.330, .0180, -.012, .001), (2, -2, -.0040, 1.336, .0170, -.010, .005), (28, 40, .0660, 1.336, .0165, .012, .002), (40, 53, .0850, 1.308, .0165, .010, .006), (53, 66, .0995, 1.268, .0155, .004, .001)], pusat=17, pilin=.40)
    for sd in (-1, 1):                                                      # helai pelipis mencuat dan kepang kecil di depan telinga
        for az, el, L_, nk, w in ((70, 4, .072, -.30, .62), (80, -4, .062, -.35, .56)): duri(sd * az, 40, el, L_, nk, w, -.25 * sd, .10, .002, .35)
        n = "kanan" if sd < 0 else "kiri"; P_ = kurva([(sd * .094, 1.262, .040), (sd * .099, 1.222, .064), (sd * .094, 1.170, .092), (sd * .090, 1.118, .108)], 44); w = tulang_rantai(f"kepang_{n}", P_, [0, 15, 29, 43], "kepala", kaku=(46, 38, 32), batas=("badan", .0, 1)); p, tg, sm, o = kepang("kepang_kecil", P_, 16, .225, .180, w, lambda p, sd=sd: nrm(A(sd * .5, .1, .9)), inti=(.0056, .0044)); R = np.stack([sm, -tg, np.cross(sm, -tg)], 1)
        jaring("emas", putar_jaring([(.003, .0060), (.0068, .0055), (.0073, 0), (.0068, -.0055), (.003, -.0060)], p, 14, R), w, "emas", 50, garis=.0008); ujung_rambut(p, tg, sm, o, .050, w, 7, .38, 5 + sd)
    P_ = kurva([T0 + A(0, .006, -.012), (.022, 1.516, -.150), (.056, 1.496, -.212), (.092, 1.396, -.250), (.118, 1.270, -.252), (.138, 1.150, -.232), (.168, 1.075, -.214)], 50); ekor_kuda("kuncir", P_, [0, 13, 25, 37, 49], 15, (.010, .034, .046, .046, .038, .050), 1.18, .70, (44, 32, 26, 22), 3.6, benih=9, gepeng=.8)
    for P2, w in (([T0, (-.004, 1.516, -.090), (-.030, 1.544, -.070), (-.044, 1.530, -.046)], .0115), ([T0, (.016, 1.520, -.096), (.010, 1.550, -.090), (.030, 1.566, -.066)], .0105)): rambut("jambul", P2, [.008, w, w * .85, .0005], [.007, w * .8, w * .6, .0005], 14, bobot_=kep, acuan=lambda p: A(.2, 1, .2))
    o = nrm(P_[5] - T0); c = T0 + o * .008; B_ = bingkai(o); jaring("giok_rambut", pipa([c + o * .006 + B_ @ A(cos(b) * .0235, sin(b) * .0235, 0) for b in np.linspace(0, TAU, 26, endpoint=False)], .0088, m=10, acuan=lambda _: o, tutup=True, pipih=1.25), "kepala", "giok_ukir", garis=.0011, pusat=c, rapat=1.6)
    for i, (Q, lb) in enumerate((([c + A(.020, -.008, -.016), (.082, 1.440, -.150), (.140, 1.398, -.170), (.196, 1.392, -.158), (.232, 1.362, -.140)], .0098), ([c + A(.006, -.018, -.022), (.020, 1.392, -.186), (.016, 1.300, -.206), (.024, 1.210, -.214), (.006, 1.140, -.222)], .0105))): strip_kain(f"pita_kuncir_{i + 1}", Q, [lb * .5, lb, lb, lb * 1.1, lb * 1.2], .0030, (.2, .6, -.8) if i == 0 else (.3, .1, -1), "kepala", "pita_putih", (f"pita_kuncir_{i + 1}", (2, 10, 19, 27), (20, 16, 14)), "lekuk", 28, 7, .0011, .0040, batas=("kepala", .0, -1))

# ================================================================= baju silang hijau, lengan pendek beda warna, kerah putih
OB = [(1.00, .121, .108, .013), (.955, .1235, .1115, .012), (.905, .1215, .1100, .010), (.862, .1260, .1120, .008), (.82, .134, .119, .006), (.76, .150, .135, .003)]; FO = kerucut(OB); FB_ = dada_(True, .0040)
def baju():
    atasan("baju", perempuan=True, longgar=.0040, lengan=.172, r0=.0515, r1=.0590, leher="bulat", y_bawah=.845, y_leher=1.158); TK.B[-1]["nama"] = "baju"; TK.B[-1]["rapat"] = 1.9
    for n, sd in SISI: gelang(n, .156, .174, (.0580, .0594), "emas_kain", .0026, .012, garis=.0010); jaring("lengan_dalam_gelap", putar_jaring([(.0520, .150), (.0540, .168)], SENDI[n][0], 24, arah(ARAH[n])), wl(n), "gelap", garis=0)
    F1 = lambda x, y: (x, y, permukaan_z(FB_, x, y) + .003); Q1 = [(0, 1.166, -.072), (.040, 1.170, -.050), (.056, 1.168, -.004), (.050, 1.150, .036), F1(.030, 1.128), F1(.002, 1.098), F1(-.034, 1.062), F1(-.064, 1.026), F1(-.079, .985), F1(-.082, .940)]; Q2 = [(0, 1.166, -.072), (-.040, 1.170, -.050), (-.056, 1.168, -.004), (-.050, 1.150, .036), F1(-.030, 1.128), F1(-.010, 1.106), F1(.006, 1.090)]
    WK_ = lambda V: campur(WP(V), satu(len(V), "kepala"), .10 * sst(V[:, 1], 1.13, 1.18)); tali_jalur("kerah_silang", FB_, Q2, .034, .0044, "kerah_silang", WK_, g=.0006, n=44, rapat=1.7); tali_jalur("kerah_silang", FB_, Q1, .036, .0048, "kerah_silang", WK_, g=.0040, n=64, rapat=1.7)
    def kr(u, v): bk = .42 + .10 * (1 - v); t2 = np.sign(u) * (bk + (math.pi - bk) * abs(u)); y = 1.196 - .046 * v - .006 * cos(t2) * (1 - v); a = .0500 + .0050 * v; return A(a * sin(t2), y, -.008 + a * 1.05 * cos(t2)), nrm(A(sin(t2), .1, cos(t2)))
    for sd in (-1, 1): papan("kerah_tegak", lambda u, v, sd=sd: kr(sd * max(1e-6, .5 + .5 * u), v), 21, 6, .0040, lambda V: campur(BADAN(V), satu(len(V), "kepala"), .12 * sst(V[:, 1], 1.14, 1.18)), "kerah_tegak", 50, garis=.0011, uk=(.07, .046), sisi=sd, rapat=1.3)
    for x, y in ((-.058, 1.096), (-.092, 1.060)):                            # kancing tali emas
        d = nrm(A(.78, .62, 0)); q = lambda s, g=.009: (lambda p: A(p[0], p[1], permukaan_z(FB_, p[0], p[1]) + g))(A(x, y, 0) + d * s); jaring("emas", gabung(pipa(kurva([q(-.018, .006), q(-.008), q(.004, .0105), q(.016, .010)], 10), .0022, 10, 6, halus=False), elip_jaring(q(-.018, .006), (.0044, .0044, .0030), None, 5, 8), elip_jaring(q(.017, .011), (.0056, .0056, .0044), None, 6, 10), pipa(kurva([q(.010, .010), q(.017, .010) + A(.004, -.005, 0), q(.024, .009), q(.017, .010) + A(-.004, .005, 0), q(.010, .010)], 12), .0014, 12, 5, halus=False)), "badan", "emas", 60, garis=.0008)

# ================================================================= sabuk, liontin, panel bawahan
PB_ = [(.90, .118, .104, .010), (.84, .132, .117, .007), (.76, .158, .143, .003), (.68, .184, .168, .001), (.60, .204, .188, 0), (.50, .222, .200, 0)]
def pada(th, y, g=0.0):
    Y = [p[0] for p in PB_][::-1]; a, b, z = (float(np.interp(y, Y, [p[i] for p in PB_][::-1])) for i in (1, 2, 3)); n = nrm(A(sin(th) / a, 0, cos(th) / b)); return A(a * sin(th), y, z + b * cos(th)) + n * g, n
WPK = lambda V: w_rok_baju(V, .82, .66, .95, WB)
def panel(nama, t0, t1, hem, g, warna, nu=31, nv=13):
    G = np.zeros((nv, nu, 3))
    for i in range(nu):
        u = i / (nu - 1); th = t0 + (t1 - t0) * u; h = hem(u)
        for j in range(nv): v = j / (nv - 1); y = .872 + (h - .872) * v; lp = .0045 * sin(u * 13 + 1) * v; G[j, i] = pada(th + (.04 * (u - .5) * v), y, g + lp)[0]
    nk = np.cross(G[6, nu // 2] - G[6, nu // 2 - 1], G[7, nu // 2 - 1] - G[6, nu // 2 - 1]) @ (G[6, nu // 2] * [1, 0, 1]); lembar(nama, G if nk > 0 else G[:, ::-1], .0044, WPK, warna, 80, garis=.0015, rapat=1.6, balik=nk <= 0, lebar_=abs(t1 - t0) * .172, tinggi_=.20)
def bawahan_baju():
    panel("panel_blk", 1.72, TAU - 1.72, lambda u: .688 - .014 * sin(math.pi * u), .0010, "panel_blk", 37); panel("panel_kanan", -1.62, -.52, lambda u: .716 - .040 * u, .0020, "panel_kanan", 19); panel("panel_depan", -.50, 1.52, lambda u: .664 + .054 * u, .0060, "panel_depan", 31)
def sabuk_():
    lilit("sabuk_hijau", FO, .9000, .1080, .0030, .0070, "sabuk_hijau", WB, 72, rapat=1.7); y0 = .9040; th = np.linspace(0, TAU, 90, endpoint=False); FOL = FO.tebal(.0100)
    for dy, r in ((.0060, .0062), (-.0060, .0062)): jaring("tali_emas", kepang_tali(np.array([titik_lilit(FOL, t, y0 + dy, .0026)[0] for t in th]), r, keluar, 58 if dy > 0 else -58, 5, True) if dy > 0 else kepang_tali(np.array([titik_lilit(FOL, t, y0 + dy, .0026)[0] for t in th[::-1]]), r, keluar, 58, 5, True), WB, "tali_emas", garis=.0009)
    a = .62; p, o = titik_lilit(FOL, a, y0, .0110); s_ = nrm(np.cross(A(0, 1, 0), o)); jaring("emas", helai([p + A(0, .016, 0) - o * .004, p + A(0, .008, 0) + o * .001, p + A(0, -.008, 0) + o * .001, p + A(0, -.016, 0) - o * .004], [.0072] * 4, [.0036] * 4, lambda _: o, 9, 7, 1.0), WB, "emas_kain", garis=.0010); t = tulang("liontin", "pinggul", p, (0, -.20, .01), 22, 2.8, 1.2, 50, batas=("pinggul", .0, 1), tegak=False); TK.KAKU.add(t); D = lambda y, x=0, z=0: p + A(0, y, 0) + s_ * x + o * (.010 + .030 * min(1, -y / .12) + z)
    J = [pipa(kurva([D(-.004, -.006), D(-.030, -.010), D(-.052, 0)], 9), .0020, 9, 5, halus=False), pipa(kurva([D(-.004, .006), D(-.030, .010), D(-.052, 0)], 9), .0020, 9, 5, halus=False), pipa([D(-.050), D(-.250)], .0014, 12, 5)]; jaring("tali_emas", gabung(*J), t, "emas_kain", garis=.0007); R = bingkai(o)
    jaring("giok", gabung(elip_jaring(D(-.066), (.0125,) * 3, None, 9, 14), elip_jaring(D(-.172), (.0108,) * 3, None, 9, 14)), t, "giok", garis=.0010); jaring("giok_ukir", gabung(cin(D(-.118), .0205, R, .0082, 30)), t, "giok_ukir", garis=.0011, pusat=D(-.118), rapat=1.8)
    jaring("manik", gabung(*[elip_jaring(D(y), (.0062, .0050, .0062), None, 6, 9) for y in (-.0835, -.153, -.189, -.198)], elip_jaring(D(-.118), (.0062, .0062, .0050), None, 6, 9)), t, "manik", garis=.0008); q = D(-.206); jaring("rumbai", rumbai(q, .086, .0090, 16), t, "rumbai", 55, garis=.0010, pusat=q)

# ================================================================= celana kulot, kaus kaki, balutan betis, sepatu datar
CL = bentuk_celana([(.000, .73, 0, .0690), (.010, .665, .001, .0760), (.021, .58, .002, .0880), (.029, .51, .002, .0980), (.031, .46, .002, .1010)], gabung_=.006)
def kaki_():
    pasang_celana(CL, .497, "kulot", lubang=(.0960, .0820), geser=.030, dalam_=.060, rapat=1.35); kaki("kaus_putih", y_bawah=.10, warna_pinggul="kulot_gelap"); TK.B.pop()
    sepatu(.098, "sepatu", "sol", None, longgar=.001)
    for n, sd in SISI:
        w = lambda V, sd=sd: w_kaki(V, sd); f = bentuk_kaki(sd).tebal(.0055); padat("balut_betis", f.dan(medan(lambda P: mx(P[..., 1] - .346, .108 - P[..., 1]), (-1, .10, -1), (1, .35, 1))), .0036, 1700, w, "balut_betis", rapat=1.2); pita_silang_betis(sd, f, [(.262, .034), (.178, .034)], "pita_hijau", .0125, .0036, (.316, .134), .312, 1.05)

# ================================================================= lengan: perban, pelindung gelap bertepi emas, tali hijau
def lengan_():
    lengan_kulit(dari=.130)
    for n, sd in SISI:
        pr = lambda s: float(np.interp(s, [.20, .24, .30, .34, .375, .39], [.0385, .0372, .0335, .0305, .0280, .0280])); tabung_lengan(n, [(.226, pr(.226) + .0026), (.26, pr(.26) + .0026), (.31, pr(.31) + .0026), (.36, pr(.36) + .0026), (.392, pr(.392) + .0030)], "perban", "perban_lengan", rapat=1.3); pelat_lengan("pelindung", n, .240, .384, lambda s: pr(max(.21, s)) + .0078, (1.34, 1.10), "pelindung", atas=.0095, bawah=.0030, cekung=.016, ujung=.014, uk=(.048, .150), rapat=1.7)
        for s_ in (.272, .352): jaring("tali_lengan", kepang_tali(np.array([di_lengan(n, s_, t, pr(s_) + .0070 + .0060 * float(sst(cos(t), -.1, .25)))[0] for t in np.linspace(0, TAU, 40, endpoint=False)]), .0050, lambda p, n=n: ARAH[n], 90, 5, True), wl(n), "pita_hijau", garis=.0009)
        pelat_tangan(n, "pelindung", .036, .84, .34)

# ================================================================= tongkat bambu giok
def tongkat_():
    y = np.linspace(-PT_, PT_, 41); r = .0150; J = pipa([(0, v, 0) for v in y], r, 41, 14, halus=False, acuan=lambda _: Z_); C_ = lambda a, b, k=1.0: [(0, a), (r * k, a), (r * k + .0016, a + (b - a) * .12), (r * k + .0004, (a + b) / 2), (r * k + .0016, b - (b - a) * .12), (r * k, b), (0, b)]; E_ = []
    for s in (-1, 1): E_ += [putar_jaring([(0, 0), (.0215, 0), (.0225, .006), (.0195, .012), (.0195, .044), (.0222, .050), (.0218, .057), (.0150, .060), (.012, .060)] if s < 0 else [(.012, -.060), (.0150, -.060), (.0218, -.057), (.0222, -.050), (.0195, -.044), (.0195, -.012), (.0225, -.006), (.0215, 0), (0, 0)], (0, s * (PT_ + .004), 0), 18), putar_jaring([(.013, -.026), (.0190, -.024), (.0196, -.018), (.0172, -.012), (.0172, .012), (.0196, .018), (.0190, .024), (.013, .026)], (0, s * .335, 0), 18)]
    pb = pipa([(0, v, 0) for v in np.linspace(-.095, .095, 14)], r + .0022, 14, 14, halus=False, acuan=lambda _: Z_); tongkat_kembar(J, "tongkat_giok", PT_PUSAT, PT_ARAH, [("tongkat_emas", gabung(*E_), "emas", dict(sudut=50, garis=.0011)), ("tongkat_perban", pb, "tongkat_perban", dict(garis=.0010))])
    from gerak_tongkat import RT, CT
    for nm, t, R, c in (("punggung", "tongkat_punggung", np.stack([np.cross(yy := nrm(A(*PT_ARAH)), zz := nrm(Z_ - yy * yy[2])), yy, zz], 1), A(*PT_PUSAT)), ("tangan", "tongkat_tangan", RT, SENDI["kanan"][2] + CT)):
        p = c + R @ A(0, -.090, 0) + (A(0, 0, -.018) if nm == "punggung" else R @ A(.016, 0, 0)); u = tulang(f"tali_tongkat_{nm}", t, p, (0, -.15, 0), 15, 2.6, 1.0, 110, tegak=False); TK.KAKU.add(u); q = p + A(.004, -.118, 0); jaring("tali_putih", gabung(kepang_tali(kurva([p, p + A(.010, -.050, 0), q], 16), .0032, lambda _: Z_, 90, 5), *[pipa(kurva([p, p + A(s * .016, -.010, 0), p + A(s * .020, -.030, 0), p + A(s * .006, -.024, 0), p], 14), .0024, 14, 5, halus=False) for s in (-1, 1)]), u, "pita_putih", garis=.0008); jaring("rumbai_putih", rumbai(q, .036, .0056, 12), u, "rumbai_putih", 55, garis=.0008, pusat=q)

# ================================================================= warna
def warna():
    lukis.acak(103); wajah(kulit=KULIT, iris="#3fa06a", iris_bawah="#c4f0bf", mata="kucing", bentuk="hati", pola=None, sorot="jendela", alis="#24382f", alis_gaya="tegas", alis_tebal=.85, alis_miring=.10, hidung="mancung", mulut="senyum", rona_pipi=.14, garis_mata="#1f2c27", tinggi_mata=.95)
    warna_rambut("#2f4a41", ujung="#274038", y_ujung=1.12, lembut=.08, kilau="#8bb7a0", y_bawah=1.04, sorot="#38564b", serat=.7)
    cat_polos(emas="#ab9350", emas_kain="#a48d50", pita_putih="#d5d1ca", gelap="#22352d", kulot_gelap="#173b3a", manik="#7e3b2a", sol="#8b7646", giok="#4fa07a"); bahan("kilap", "giok", "giok_ukir", "emas", "manik"); bahan("licin", "tongkat_giok"); g = g_; EM = rgb("#a9914f"); ET = rgb("#4f4322"); PT, PG = rgb("#d6d2cb"), rgb("#a39d9c"); HT = rgb("#1d4334")
    LD, LB, LP_, LQ = LK.dada(), LK.punggung(), LK.panel(), LK.panel_blk(); s_l = lambda P, n: (P - SENDI[n][0]) @ ARAH[n]
    def tepi(c, d, w=.0075): c = np.where((d < w)[:, None], EM, c); return lerp(c, ET, .75 * g(d - w - .0004, .0010))
    def baju_c(P, N, b):
        x, y, z = P.T; dp = sst(N[:, 2], -.25, .25); c = lerp(LB.contoh(-x, y), LD.contoh(x, y), dp); c = lerp(c, HT, .7 * g(x, .0010) * (z < 0))
        for n, sd in SISI:
            q = P - SENDI[n][0]; s = q @ ARAH[n]; a = np.arctan2(q[:, 2], q @ NORM[n]); jh = s + .020 * np.cos(a) - .006; ln = (sd * x > .095) & (jh > 0); f = np.sin(a * 4 + s * 40) * sst(s, .04, .15)
            if n == "kanan": w_ = np.tile(PT, (len(P), 1)); w_ = lerp(w_, PG, .45 * sst(f, .4, .95))
            else: w_ = np.tile(rgb("#4f7c6a"), (len(P), 1)); w_ = lerp(w_, HT, .45 * sst(f, .4, .95)); bl_ = (np.abs(a) < .60); w_ = np.where(((np.abs(np.abs(a) * .056 - .006 - .16 * np.clip(s - .085, 0, 1)) < .0035) & (s > .085))[:, None], EM, w_); w_ = np.where(((np.abs(a) * .056 < .0025 + .16 * np.clip(s - .085, 0, 1)) & (s > .09))[:, None], rgb("#2e493e"), w_); w_ = np.where(((np.hypot(a * .056, (s - .070) * .8) < .0085) & (np.hypot(a * .056, (s - .070) * .8) > .0045))[:, None], EM, w_)
            c = np.where(ln[:, None], w_, c); m = (sd * x > .085); c = np.where(((np.abs(jh + .0045) < .0050) & m)[:, None], EM, c); c = lerp(c, ET, .7 * (g(jh + .0100, .0010) + g(jh - .0008, .0010)) * m)
        return c
    def silang(P, N, b): t, v = b["uvp"].T; c = np.tile(PT, (len(P), 1)) * (1 + .04 * np.sin(t * 60))[:, None]; c = np.where((np.abs(v) > .74)[:, None], EM, c); return lerp(c, ET, .7 * g(np.abs(v) - .72, .035))
    def tegak_(P, N, b): u, v = b["uvp"].T; v = v % 2; hw, hh = b["uk"]; d0 = np.minimum((1 + u) * hw, (1 - u) * hw) + 9 * (P[:, 2] < .01); return tepi(np.tile(PT * .97, (len(P), 1)), np.minimum(d0, v * hh), .0052)
    def panel_c(K, putih=False, polos=False):
        def f(P, N, b):
            u, v = b["uvp"].T; bl_ = v > 1.5; v = v % 2; u = 1 - u if b["balik"] else u; LX, LY = b["lebar_"], b["tinggi_"]; c = K.contoh(u * .30, -v * .20) if not polos else np.tile(rgb("#4d7866"), (len(P), 1)); lp = np.sin(u * 13 + 1) * sst(v, .1, .7); c = lerp(c, HT, .40 * sst(-lp, .3, .95)); X_, X2, Y_ = u * LX, (1 - u) * LX, (1 - v) * LY
            if putih: c = np.where((X_ < .034)[:, None], PT * (1 + .06 * np.sin(v * 9))[:, None], c); c = lerp(c, ET, .7 * g(X_ - .034, .0011)); d = np.minimum(np.minimum(X2, Y_), np.where(X_ < .034, 9, np.minimum(X_ - .034, Y_)) + 0); d = np.where(X_ < .034, 9, d)
            else: d = np.minimum(np.minimum(X_, X2), Y_)
            c = tepi(c, d, .0072); return np.where(bl_[:, None], rgb("#375a4c"), c)
        return f
    def sabuk_c(P, N, b): t, v = b["uvp"].T; c = np.tile(rgb("#29473c"), (len(P), 1)); X_ = t * .74; Y_ = v * .054; zz = np.abs(((X_ / .024) % 1) - .5) * .024; k = np.clip(1.5 - np.abs(((Y_ - zz * .8) / .0085) % 1 - .5) * .0085 / .0009, 0, 1) * (np.abs(v) > .30) * (np.abs(v) < .90); c = lerp(c, rgb("#47705f"), .75 * k); c = lerp(c, rgb("#10291f"), .8 * g(np.abs(v) - .93, .03)); return c
    def kulot(P, N, b):
        x, y, z = P.T; u = np.abs(x) - LP - .026; a = np.arctan2(u, z); c = ramp(np.clip((y - .49) / .36, 0, 1), [(0, "#2f5754"), (.5, "#2b4f4d"), (1, "#254644")]); D_ = rgb("#0f302f")
        for a0, k in ((-.42, 1), (.40, 1), (2.75, 1), (-2.6, .7)): da = (a - a0) * .095; c = lerp(c, D_, .80 * k * g(da, .0013) * (y < .80)); c = lerp(c, D_, .45 * k * np.clip(1 - np.abs(da - .009) / .009, 0, 1) * sst(-y, -.74, -.52)); c = lerp(c, rgb("#42706b"), .35 * k * np.clip(1 - np.abs(da + .010) / .010, 0, 1) * sst(-y, -.74, -.52))
        q = (a - 1.52) * .098; h = y - .497; k = np.clip(1.5 - np.abs(np.abs(q) - .0016 - .16 * np.clip(.060 - h, 0, 1)) / .0022, 0, 1) * (h < .066); c = np.where((np.abs(q) < .0010 + .16 * np.clip(.060 - h, 0, 1))[:, None] & (h < .060)[:, None], D_ * .8, c); c = lerp(c, EM, k); k2 = np.clip(1.4 - np.abs(np.hypot(q, (h - .086) * .55) - .0065) / .0014, 0, 1) + np.clip(1.4 - np.abs(q) / .0013, 0, 1) * (h > .066) * (h < .108); return lerp(c, EM, np.clip(k2, 0, 1) * .95)
    def kaus(P, N, b): x, y, z = P.T; a = np.arctan2(np.abs(x) - LP, z); f = np.sin(70 * y + 3 * np.sin(a * 2)) * np.exp(-((y - .40) / .05) ** 2); return lerp(np.tile(PT, (len(P), 1)), PG, .5 * sst(f, .35, .95))
    def betis_(P, N, b): y = P[:, 1]; a = np.arctan2(P[:, 0] - sd_kaki(P) * LP, P[:, 2]); f_ = ((y + .006 * np.sin(a)) / .040) % 1; c = np.tile(PT * .98, (len(P), 1)) * (1.03 - .08 * f_)[:, None]; return lerp(c, PG * .75, .7 * g(np.minimum(f_, 1 - f_) * .040, .0010))
    def sepatu_c(P, N, b):
        x, y, z = P.T; sd = sd_kaki(P); u = (x - sd * LP) * sd; c = np.tile(rgb("#294a40"), (len(P), 1)) * (1 + .15 * np.clip(N[:, 1], 0, 1))[:, None]; bk = np.abs(u + .002) - .0250 * sst(-z, -.092, -.045) ** .6 - .010 * sst(-z, -.05, .01); ks = np.where((z > -.012) & (y > .046), bk, 9); ks = np.minimum(ks, np.where(z <= -.012, .070 + .10 * (z + .012) * -1 * 0 - y, 9)) if 0 else ks; ks = np.where(z <= -.012, .074 - y, ks) if 0 else ks; c = np.where(((ks < 0) | (y > .086))[:, None], PT * .96, c); d = np.where(ks > 0, ks, 9); d = np.minimum(d, np.where(z < .03, np.abs(.086 - y) + 0 * y, 9)); c = np.where(((d < .0042) & (y < .0885))[:, None], EM, c); c = lerp(c, ET, .7 * g(d - .0046, .0009) * (y < .086)); c = np.where(((np.abs(u) < .0022) & (z > .092))[:, None], EM, c); tm = np.hypot(u * .9, (y - .030) * .9) - .030; m = (z < -.030); c = np.where((m & (tm < 0))[:, None], rgb("#a08a4c"), c); c = lerp(c, ET, .8 * g(tm, .0012) * m); q = np.abs(y - .050 - .006 * np.sin(z * 260)) ; return np.where(((q < .0018) & (np.abs(u) > .024) & (z > -.015) & (z < .035))[:, None], EM, c)
    def perban_t(P, s, zz): n = "kanan" if P[:, 0].mean() < 0 else "kiri"; a = np.arctan2(P[:, 2], (P - SENDI[n][2]) @ NORM[n]); f_ = ((s + .05 * np.sin(a) + .25 * zz) / .135) % 1; c = np.tile(PT * .97, (len(P), 1)) * (1.03 - .10 * f_)[:, None]; return lerp(c, PG * .8, .75 * g(np.minimum(f_, 1 - f_) * .135, .012))
    def pel(c, u, v, X_, Y_, d): c = lerp(c, rgb("#6b5846"), .8 * (g(np.abs(X_) - .0150, .0011) + g(X_, .0010)) * (d > .008)); return lerp(c, EM, .85 * g(np.abs(X_) - .0190, .0012) * (d > .006))
    def tkt(P, N, b): q = lokal_(b, P); y = q[:, 1]; c = np.tile(rgb("#3f9470"), (len(P), 1)) * (1 + .12 * np.sin(y * 30 + 2 * np.sin(y * 9)) + .06 * np.sin(q[:, 0] * 500 + y * 14))[:, None]; c = lerp(c, rgb("#8fd0ae"), .55 * np.clip(1 - np.abs(np.arctan2(q[:, 0], q[:, 2]) - .7) / .28, 0, 1)); r_ = np.min([np.abs(y - y0) for y0 in (-.50, -.21, .21, .50)], 0); return lerp(c, rgb("#1d5a41"), .8 * np.clip(1.4 - r_ / .0016, 0, 1))
    def ukir(P, N, b): q = P - b["pusat"]; return np.tile(rgb("#4c9c78"), (len(P), 1)) * (1 + .22 * np.sin(np.arctan2(q[:, 0] + q[:, 2] * .7, q[:, 1]) * 11 + 40 * np.linalg.norm(q, axis=1)))[:, None]
    def pilin(w, k=.15): return lambda P, N, b: np.tile(rgb(w), (len(P), 1)) * (1 + k * np.sin(P @ A(700, 900, 600)) + .08 * N[:, 1])[:, None]
    for n, f in dict(baju=baju_c, kerah_silang=silang, kerah_tegak=tegak_, panel_depan=panel_c(LP_, True), panel_kanan=panel_c(LP_, polos=True), panel_blk=panel_c(LQ), sabuk_hijau=sabuk_c, tali_emas=pilin("#a48c4c"), giok_ukir=ukir, rumbai=cat_rumbai("#a08a4e"), rumbai_putih=cat_rumbai("#cfcac2"), kulot=kulot, kaus_putih=kaus, balut_betis=betis_, pita_hijau=pilin("#457762", .06), sepatu=sepatu_c, perban=cat_perban_lengan("#d6d2cb", "#8f8a89", .016), pelindung=cat_pelat("#40342b", "#a48c4c", None, .0058, pola=pel), tangan=cat_tangan(KULIT, .60, perban_t, ibu=.36, garis_="#8f8a89"), tongkat_giok=tkt, tongkat_perban=cat_lilit("#cfcac3", "#8d8786", .017)).items(): cat_fungsi(n, f)

def bentuk():
    warna(); kulit(); rambut_lin(); baju(); bawahan_baju(); sabuk_(); kaki_(); lengan_(); tangan(warna="tangan"); tongkat_()

from jurus import gerak, EFEK_SENDIRI
