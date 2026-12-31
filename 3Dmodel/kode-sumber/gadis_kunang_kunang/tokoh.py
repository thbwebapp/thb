# Gadis Kunang-kunang - contoh lengkap dari gambar turnaround (depan, samping, belakang).
# Yang khusus tokoh ini: topeng oni yang rahangnya membuka, hiasan rambut, haori kunang-kunang, obi bertali, pita besar, lentera, tali pelindung kaki.
# Sisanya memakai fungsi siap pakai. Lukisan kain ada di lukisan.py.
from alat import *
NAMA = "Gadis Kunang-kunang"; VERSI = "1.3"
UKURAN = dict(tinggi=1.507)
EFEK = dict(utama="#2fd0c8", terang="#8ff5ea", kedua="#4aa8f0", percik="#f4ff8a", inti="#fbffe0", cahaya="#ffe08a")
R2 = lambda rx, ry: ((rx / 5 - 107) * PX, (678 - ry / 5) * PX)          # piksel potongan gambar acuan -> meter (lihat references/bentuk.md)

# ================================================================= topeng
def cermin2(L): return L + [(-x, y) for x, y in reversed(L)]
MULUT_DLM = [R2(*p) for p in ((455, 655), (468, 634), (492, 634), (530, 643), (580, 633), (596, 633), (610, 655), (596, 672), (565, 668), (530, 662), (497, 668), (468, 674))]
MULUT_DLM = [((x + (-1 if x < 0 else 1) * abs(xm)) / 2 if 0 else x, y) for (x, y), xm in zip(MULUT_DLM, [0] * 12)]
mulut2 = poli2(MULUT_DLM); LIP = .0048
def rahang_y(x): return 1.2385 + .030 * sst(np.abs(x), .030, .082)       # garis belah rahang
def atas_topeng(x): x = np.abs(x); return 1.3005 - .0165 * sst(x, .002, .034) + .004 * sst(x, .045, .078)
dasar_t = tengkorak.tebal(.0085).atau(kapsul((0, 1.300, .096), (0, 1.276, .123), .010, .0125), .022).atau(elips((0, 1.252, .098), (.040, .010, .012)), .02).atau(elips((0, 1.208, .078), (.026, .016, .018)), .018).atau(elips((-.050, 1.268, .068), (.018, .012, .016)), .02).atau(elips((.050, 1.268, .068), (.018, .012, .016)), .02)
for sd in (-1, 1): dasar_t = dasar_t.kurang(elips((sd * .0125, 1.272, .124), (.0055, .0035, .008)))
def bibir_f(P): return np.abs(mulut2(P[..., 0], P[..., 1]) - LIP / 2) - LIP / 2
def topeng_f(P):
    x, y, z = P[..., 0], P[..., 1], P[..., 2]; d = dasar_t(P); b = bibir_f(P); d = smin(d, mx(d - .0030, b), .002); lub = mx(-mulut2(x, y), -(z - .02)) * -1; lub = mx(mulut2(x, y), .03 - z); return mx(d, -lub, .012 - z - .10 * (np.abs(x) - .03), -(dasar_t(P) + .0075))
tl, th = A(-.11, 1.18, -.0), A(.11, 1.315, .15)
atas = medan(lambda P: mx(topeng_f(P), P[..., 1] - atas_topeng(P[..., 0]), rahang_y(P[..., 0]) + .0004 - P[..., 1]), tl, th)
bawah = medan(lambda P: mx(topeng_f(P), P[..., 1] - rahang_y(P[..., 0]) + .0004), tl, th)
def topeng():
    tk = lambda n: (lambda V: satu(len(V), n))
    V, T, N = sdf(atas, .0021, 4600); bagian("topeng", V, T, N, satu(len(V), "kepala"), "topeng", garis=.0012, rapat=3.0)
    V, T, N = sdf(bawah, .0021, 3400); bagian("topeng_rahang", V, T, N, satu(len(V), "rahang"), "topeng", garis=.0012, rapat=3.0)
    # gigi runcing, taring di sudut
    for atas_, t_ in ((True, "kepala"), (False, "rahang")):
        J = []
        for i, x in enumerate(np.linspace(-.0300, .0300, 9)):
            tar = i in (1, 7); y0 = 1.2385 + (.0085 if atas_ else -.0085); pj = .0105 if tar else .0078; y1 = y0 - pj if atas_ else y0 + pj; za, zb = permukaan_z(dasar_t, x, 1.2525 if atas_ else 1.2255) - .0105, permukaan_z(dasar_t, x, y1) - .0062; ar = A(x * .5, 0, 1); ar /= np.linalg.norm(ar); r = .0044; x_ = x + (0 if atas_ else .0018 * np.sign(x))
            J.append(helai([(x_, y0 + (.006 if atas_ else -.006), za), (x_, (y0 + y1) / 2, (za + zb * 2) / 3), (x_ * .985, y1, zb)], [r * .95, r, r * .75, .0004], [.0026, .0030, .0022, .0004], np.tile(ar, (5, 1)), 5, 5, 1.0))
        V, T, _ = gabung(*J); V, T, N, _ = normal_halus(V, T); bagian("gigi_" + t_, V, T, N, satu(len(V), t_), "gigi", garis=0, rapat=1.0)
    # tali topeng ke telinga
    for n, sd in SISI:
        V, T, u = pipa([(sd * .078, 1.262, .016), (sd * .092, 1.270, -.010), (sd * .101, 1.292, -.036), (sd * .097, 1.318, -.046)], .0022, 9, 6); V, T, N, _ = normal_halus(V, T); bagian("tali_topeng", V, T, N, satu(len(V), "kepala"), "hitam", garis=0, rapat=.4)

# ================================================================= hiasan rambut (sisi kiri tokoh)
def hiasan_rambut():
    jc = bl(118, 11, .014); o = luar(jc)
    Rj = bingkai(o); V, T, u = elip_jaring(jc, (.0135, .0175, .0075), Rj, 7, 10); V, T, N, _ = normal_halus(V, T, 30); bagian("permata", V, T, N, kep(V), "permata", garis=.0011, rapat=1.5)
    KR = [(jc + A(.030, .040, -.012), A(.45, .85, -.28)), (jc + A(.040, -.004, -.022), A(.92, .05, -.40))]
    J, K2 = [], []
    for c, a_ in KR:
        a_ = a_ / np.linalg.norm(a_); J.append(putar_jaring([(0, -.0190), (.0085, -.003), (.0070, .006), (0, .0220)], c, 6, arah(a_))); m0 = jc + o * .004 + (c - jc) * .15; e = c - a_ * .018
        for t in (.12, .42, .72, 1.0): K2.append(elip_jaring(m0 + (e - m0) * t, (.0032,) * 3, None, 5, 7))
        K2.append(pipa([m0, (m0 + e) / 2, e], .0012, 3, 5))
    V, T, u = gabung(*J); V, T, N, _ = normal_halus(V, T, 25); bagian("permata", V, T, N, kep(V), "permata", garis=.0011, rapat=1.5)
    V, T, u = gabung(*K2); V, T, N, _ = normal_halus(V, T); bagian("manik", V, T, N, kep(V), "emas_tua", garis=.0007, rapat=.8)
    g0 = jc + A(.010, -.018, .002); tulang("jepit", "kepala", g0, (0, -.05, 0), 22, 2.6, 1.0, 75); J = []
    for i in range(5): J.append(elip_jaring(g0 + A(0, -.0065 * i, 0), (.0030, .0034, .0030), None, 5, 7))
    V, T, u = gabung(*J); V, T, N, _ = normal_halus(V, T); bagian("manik", V, T, N, satu(len(V), "jepit"), "emas_tua", garis=.0007, rapat=.8)
    V, T, u = putar_jaring([(0, .014), (.0020, .010), (.0058, -.003), (.0062, -.008), (.0040, -.0135), (0, -.0155)], g0 + A(0, -.046, 0), 8); V, T, N, _ = normal_halus(V, T, 40); bagian("permata", V, T, N, satu(len(V), "jepit"), "permata", garis=.0010, rapat=1.5)

# ================================================================= haori: bahu kiri melorot, kantong lengan lebar
_hx, _hy = zip(*[(-.20, .585), (-.155, .580), (-.120, .592), (-.085, .618), (-.050, .655), (-.044, .660), (-.030, .640), (.010, .606), (.060, .578), (.110, .560), (.155, .553), (.20, .553)])
def hem_kimono(t): x = .178 * math.sin(t); f = sst(math.cos(t), -.2, .25); return float(np.interp(x, _hx, _hy) * f + .560 * (1 - f))
HAO = [(1.175, .052, .062, -.018), (1.14, .098, .088, -.016), (1.10, .130, .108, -.012), (1.04, .142, .122, -.010), (.97, .148, .132, -.010), (.90, .152, .136, -.010), (.80, .168, .150, -.010), (.70, .190, .172, -.008), (.60, .212, .190, -.004), (.49, .232, .206, -.002)]
hb = kerucut(HAO).atau(kapsul((-.105, 1.100, -.006), (.105, 1.100, -.006), .064), .05)
LGN = [(.050, 1.168), (.118, 1.166), (.161, 1.146), (.266, 1.018), (.404, .846), (.404, .846), (.256, .766), (.256, .766), (.214, .790), (.205, .840), (.192, .900), (.160, .955), (.100, .985), (.050, 1.03)]
KTG = [(.205, .870), (.250, .836), (.272, .802), (.297, .742), (.297, .742), (.281, .668), (.281, .668), (.226, .678), (.226, .678), (.212, .790)]
def lempeng_l(sd, poli, bag):
    g = poli2(halus2(poli, 2)); c0 = A(.118, 1.112); q_ = np.array(poli)
    def f(P):
        x, y, z = sd * P[..., 0], P[..., 1], P[..., 2] + .002; s = (x - c0[0]) * ARAH["kiri"][0] + (y - c0[1]) * ARAH["kiri"][1]; t = .024 + .022 * sst(y, .70, .82) if bag else .060 - .010 * sst(s, 0, .22); rr = .014 if bag else .030; q = g(x, y) + rr; u = np.abs(z) - (t - rr); return np.minimum(np.maximum(q, u), 0) + np.hypot(np.maximum(q, 0), np.maximum(u, 0)) - rr
    a, b = q_.min(0), q_.max(0); return Bentuk(f, (a[0] if sd > 0 else -b[0], a[1], -.075), (b[0] if sd > 0 else -a[0], b[1], .075))
kantong = {sd: lempeng_l(sd, KTG, True) for sd in (-1, 1)}
def lengan_h(sd): return lempeng_l(sd, LGN, False).atau(kantong[sd], .012)
def lipatan(P):                                                          # gelombang kain makin ke bawah makin dalam
    x, y, z = P[..., 0], P[..., 1], P[..., 2]; th = np.arctan2(x, z + .01); u = sst(-y, -.98, -.52); return u * (.0065 * np.sin(8 * th + .6) + .003 * np.sin(13 * th + 2.0)) * (np.abs(x) < .30)
hs = hb.atau(lengan_h(1), .012).atau(lengan_h(-1), .012)
hsol = Bentuk(lambda P: hs(P) - lipatan(P), hs.lo - .01, hs.hi + .01)
def xk(y): return np.interp(y, [.49, .60, .75, .90, .97, 1.03, 1.08], [.138, .130, .118, .104, .108, .124, .150])
def bukaan(P):
    """< 0 = daerah yang dibuang (bukaan depan, leher, bahu kiri melorot)"""
    x, y, z = P[..., 0], P[..., 1], P[..., 2]; kn = mx(-(x + np.interp(y, [.49, .75, .97, 1.08, 1.17], [.112, .108, .104, .098, .074])), .0 - z)                     # kanan tokoh: x > -.10 di depan
    kr = mx(x - xk(y), -.0 - z); ye = np.interp(z, [-.115, -.075, -.03, .02, .06, .12], [1.200, 1.178, 1.138, 1.085, 1.055, 1.03]); bh = mx(ye - y, -x - 0.02 + .06 * sst(-z, .02, .07)); dep = mx(kn, kr); lh = np.hypot(x / 1.12, z + .012) - .0660; lh = mx(lh, 1.09 - y); return smin(smin(dep, bh, .03), lh, .02)
def hem_haori(P): x, z = P[..., 0], P[..., 2]; return .512 + .040 * sst(np.abs(x), .13, .235) * sst(z, -.10, .03) + .004 * np.cos(3 * np.arctan2(x, z)) - .006 * sst(-z, .02, .15)
CF = {}
def mulut_lengan(sd):                                                     # lubang di ujung lengan
    a, b = A(.374, .878), A(.250, .809); c = (a + b) / 2; u = (a - b) / np.linalg.norm(a - b); m = A(-u[1], u[0]); m = m if m @ ARAH["kiri"][:2] > 0 else -m; L_ = np.linalg.norm(a - b) / 2 - .0070
    def f(P): x, y = sd * P[..., 0] - c[0], P[..., 1] - c[1]; p, q = x * u[0] + y * u[1], x * m[0] + y * m[1]; return mx(-(q + .002), -(p + L_ + .030), .20 - sd * P[..., 0], .0100 - kantong[sd](P))
    CF[sd] = (c, u, m, L_); return f
ml = {sd: mulut_lengan(sd) for sd in (-1, 1)}
def haori():
    potong = [bukaan, lambda P: P[..., 1] - hem_haori(P), ml[1], ml[-1]]
    luar_, dalam_ = kain_tipis("haori", hsol, potong, lambda V: w_jubah(V, lengan_h, hb, kantong=True), "haori", "dalam"); buang_ketiak(dalam_)
    # manset putih kimono dalam di ujung lengan haori
    for n, sd in SISI:
        c, u, m, L_ = CF[sd]
        def f(P, c=c, u=u, m=m, L_=L_, sd=sd): x, y = sd * P[..., 0] - c[0], P[..., 1] - c[1]; p, q = x * u[0] + y * u[1], x * m[0] + y * m[1]; e = np.hypot(np.maximum(np.abs(p) - (L_ - .034), 0), np.maximum(np.abs(P[..., 2] + .002) - .006, 0)) - .0335; return mx(np.abs(e) - .0026, q - .0125, -q - .030)
        ct = A(sd * c[0], c[1], 0); V, T, N = sdf(medan(f, ct - .10, ct + .10), .0022, 1100); W = campur(satu(len(V), f"lengan_bawah_{n}"), satu(len(V), f"lengan_baju_{n}"), sst(-(V - SENDI[n][0]) @ NORM[n], .052, .135) * .92); bagian("manset", V, T, N, W, "putih", rapat=.6, garis=.0013)

# ================================================================= obi, tali simpul bunga, rumbai
OB = [(1.00, .118, .105, .013), (.968, .1215, .109, .012), (.905, .1205, .110, .010), (.842, .1235, .109, .008), (.80, .130, .115, .006)]
def permukaan_obi(th, y, g=0.0): a, b, z = (interp(np.array([y]), [q[0] for q in OB], [q[i] for q in OB])[0] for i in (1, 2, 3)); return A((a + g) * math.sin(th), y, z + (b + g) * math.cos(th))
def cincin_obi(ys, gs, nt=56): th = np.linspace(0, TAU, nt, endpoint=False); V = np.array([[permukaan_obi(t, y, g) for t in th] for y, g in zip(ys, gs)]).reshape(-1, 3); T = kisi(len(ys), nt, True); return V, pal(V - A(0, .9, 0), T), np.stack([np.tile(th / TAU, len(ys)), np.repeat(ys, nt)], 1)
def obi():
    V, T, u = cincin_obi([.970, .9695, .966, .94, .905, .87, .845, .8415, .841], [-.010, .000, .003, .0035, .004, .0035, .003, .000, -.010]); V, T, N, _ = normal_halus(V, T, 60); bagian("obi", V, T, N, w_batang(V, .84, .905), "obi", rapat=1.5)
    V, T, u = cincin_obi([.991, .990, .983, .974, .967, .9655], [-.012, -.003, .0055, .0065, .002, -.008]); V, T, N, _ = normal_halus(V, T); bagian("obiage", V, T, N, w_batang(V, .84, .905), "obiage", garis=.0013)
    th = np.linspace(0, TAU, 90, endpoint=False); J = [kepang_tali([permukaan_obi(t, .906 + dy, .0070) for t in th], .0036, keluar, 50, 5, True) for dy in (0,)]
    xs, ys = .078, .906; ths = math.asin(xs / .1245); ct = permukaan_obi(ths, ys, .0105); os_ = keluar(ct); ss_ = np.cross((0, 1, 0), os_)
    def lok(a, b, g=0.0): p = ct + ss_ * a + A(0, b, 0); r = np.hypot(p[0] / .1245, (p[2] - .010) / .114); return A(p[0] / r, p[1], .010 + (p[2] - .010) / r) + os_ * (.0065 + g)
    for a0, l_ in ((38, .034), (142, .034), (-40, .026), (220, .026)):
        a = np.linspace(-1, 1, 15); q = []
        for t in a: r = l_ * (1 - t * t) ** .55 if abs(t) < 1 else 0; ph = math.radians(a0 + 32 * t * (1 if a0 < 90 else 1)); q.append(lok(r * math.cos(ph), r * math.sin(ph), .002))
        J.append(kepang_tali(q, .0026, keluar, 90, 4))
    V, T, u = gabung(*J); V, T, N, _ = normal_halus(V, T); bagian("tali_obi", V, T, N, w_batang(V, .84, .905), "tali_obi", garis=.0010, rapat=.8)
    V, T, u = elip_jaring(lok(0, 0, .003), (.0075, .0085, .0060), None, 7, 9); V, T, N, _ = normal_halus(V, T); bagian("simpul", V, T, N, w_batang(V, .84, .905), "tali_obi", garis=.0010)
    tulang("rumbai", "badan", lok(0, -.004, .003), (0, -.10, .012), 26, 3.0, 1.0, 70, batas=("pinggul", -.02, 1)); J, K2 = [], []
    for a_, ye in ((-.0085, .812), (.0085, .806)):
        q = [lok(a_ * .2, -.004, .004)] + [A(*(lok(a_ * (.6 + .4 * t), 0, .006 + .012 * t)[[0]]), ys + (ye - ys) * t, lok(a_, 0, .006 + .012 * t)[2]) for t in (.35, .7, 1)]; J.append(kepang_tali(kurva(q, 14), .0024, keluar, 90, 4)); e = q[-1]
        K2 += [elip_jaring(e, (.0052, .0050, .0052), None, 6, 8), putar_jaring([(0, .001), (.0048, -.002), (.0062, -.012), (.0080, -.034), (.0070, -.036), (0, -.034)], e + A(0, -.002, 0), 10)]
    V, T, u = gabung(*J); V, T, N, _ = normal_halus(V, T); Wr = lambda V: campur(w_batang(V, .84, .905), satu(len(V), "rumbai"), sst(-V[:, 1], -.902, -.880)); bagian("tali_obi", V, T, N, Wr(V), "tali_obi", garis=.0010, rapat=.8)
    V, T, u = gabung(*K2); V, T, N, _ = normal_halus(V, T, 60); bagian("rumbai", V, T, N, Wr(V), "rumbai", garis=.0011)

# ================================================================= pita besar di punggung + lentera
def zp(x, y): P = np.array([[x, y, -.30]]); [P.__setitem__((0, 2), P[0, 2] + min(.02, float(hsol(P)[0])) * .8) for _ in range(60)]; return P[0, 2]      # permukaan belakang haori
def pita_punggung():
    global ZB
    ZB = zp(0, .905); F2 = lambda rx, ry: ((466 - rx) / 4 * PX, (678 - ry / 4) * PX)          # potongan belakang: +x = kiri tokoh
    for n, sd in SISI: tulang(f"pita_{n}", "badan", (sd * .030, .925, ZB - .024), (sd * .11, -.02, 0), 190, 6, .25, 26)
    simpul = kotak((0, .925, ZB - .024), (.037, .047, .025), .018)
    def sayap(sd):
        P_ = [(.016, .950), (.050, .972), (.110, .985), (.153, .976), (.150, .950), (.128, .858), (.118, .845), (.070, .872), (.016, .902)]; g = poli2(halus2(P_, 2))
        def f(P):
            x, y = sd * P[..., 0], P[..., 1]; zc = ZB - .020 + .040 * sst(x, .05, .16) - .006; t = .0100 + .016 * sst(x, .02, .10); q = g(x, y) + .012; u = np.abs(P[..., 2] - zc) - (t - .010) + .0028 * np.sin(150 * (y - .92) / (.55 + 6 * np.abs(x))) * sst(x, .02, .05); return np.minimum(np.maximum(q, u), 0) + np.hypot(np.maximum(q, 0), np.maximum(u, 0)) - .012
        return Bentuk(f, (.0, .83, ZB - .07) if sd > 0 else (-.17, .83, ZB - .07), (.17, 1.0, ZB + .06) if sd > 0 else (-.0, 1.0, ZB + .06))
    def ekor_(sd):
        g = poli2([(.006, .905), (.040, .905), (.142, .832), (.112, .772), (.064, .800), (.012, .860)])
        def f(P):
            x, y = sd * P[..., 0], P[..., 1]; zc = ZB - .010 - .10 * sst(.90 - y, 0, .20) * .25 + .035 * sst(x, .07, .16); q = g(x, y) + .004; u = np.abs(P[..., 2] - zc) - .0008 - .0; return np.minimum(np.maximum(q, u), 0) + np.hypot(np.maximum(q, 0), np.maximum(u, 0)) - .0045
        return Bentuk(f, (.0, .765, ZB - .07) if sd > 0 else (-.15, .765, ZB - .07), (.15, .91, ZB + .05) if sd > 0 else (0, .91, ZB + .05))
    for n, sd in SISI:
        V, T, N = sdf(sayap(sd), .0034, 1900); bagian("pita_sayap", V, T, N, campur(satu(len(V), "badan"), satu(len(V), f"pita_{n}"), sst(sd * V[:, 0], .02, .08)), "pita", rapat=1.2)
        V, T, N = sdf(ekor_(sd), .0032, 1300); bagian("pita_ekor", V, T, N, campur(satu(len(V), "badan"), satu(len(V), f"pita_{n}"), sst(.90 - V[:, 1], 0, .06) * .8), "pita", rapat=1.2)
    V, T, N = sdf(simpul, .0036, 1200); bagian("pita_simpul", V, T, N, satu(len(V), "badan"), "pita", rapat=1.2)
    th = np.linspace(math.pi - 1.0, math.pi + 1.0, 21)                         # sabuk obi yang tampak di bawah pita
    q = [[A(x, y, zp(x, y) - g) for x in np.linspace(-.098, .098, 21)] for y, g in ((.948, -.004), (.946, .003), (.905, .005), (.852, .003), (.850, -.004))]; V = np.array(q).reshape(-1, 3); T = kisi(5, 21); f = np.cross(V[T[:, 1]] - V[T[:, 0]], V[T[:, 2]] - V[T[:, 0]]); T = T if f[:, 2].sum() < 0 else T[:, ::-1]; V, T, N, _ = normal_halus(V, T); bagian("obi_belakang", V, T, N, w_batang(V, .84, .905), "pita", rapat=1.2)
def lentera():
    xl = .088; zt = ZB - .060; yl0 = .762; zl = min(zp(xl, .66), zp(xl, .62)) - .060; p1, p2 = A(xl * .95, .972, zt + .010), A(xl, yl0, zl); tulang("lentera_1", "badan", p1, p2 - p1, 9, 2.6, 1.0, 48, batas=("badan", -.03, -1)); tulang("lentera_2", "lentera_1", p2, (0, -.12, 0), 14, 2.6, 1.0, 42, batas=("badan", -.10, -1))
    blk = lambda p: A(0, 0, -1); J = [kepang_tali(kurva([(xl * .55, .930, ZB - .046), (xl * .62, .962, zt), (xl * .95, .978, zt - .006), (xl * 1.18, .950, zt - .004), (xl * .98, .915, zt - .004), (xl * .62, .905, ZB - .044)], 26), .0040, blk, 60, 5)]
    V, T, u = gabung(*J); V, T, N, _ = normal_halus(V, T); bagian("tali_lentera", V, T, N, satu(len(V), "badan"), "tali_lentera", garis=.0011, rapat=.8)
    V, T, u = kepang_tali(kurva([(xl * .95, .975, zt - .004), (xl * .98, .92, zt - .010), (xl, .85, (zt + zl) / 2 - .008), (xl, yl0 + .004, zl)], 26), .0040, blk, 60, 5); V, T, N, _ = normal_halus(V, T); bagian("tali_lentera", V, T, N, satu(len(V), "lentera_1"), "tali_lentera", garis=.0011, rapat=.8)
    def lt(y): return A(xl, yl0 - y, zl)
    a = np.linspace(0, TAU, 14, endpoint=False); J = [pipa([lt(.006) + A(math.cos(t) * .0080, math.sin(t) * .0080, 0) for t in a], .0022, m=6, acuan=blk, tutup=True)]
    J.append(putar_jaring([(0, -.013), (.0055, -.014), (.0060, -.021), (.010, -.024), (.041, -.038), (.0425, -.042), (.034, -.0445), (0, -.0445)], lt(0), 6, None, TAU / 12))       # atap
    J.append(putar_jaring([(0, -.092), (.034, -.092), (.0400, -.095), (.0390, -.099), (.020, -.110), (.0070, -.114), (.0050, -.120), (0, -.121)], lt(0), 6, None, TAU / 12))      # alas
    for k in range(6):
        a0 = TAU * (k + .5) / 6; r_ = .0310; p = lambda y: lt(0) + A(math.sin(a0) * r_, -y, math.cos(a0) * r_); J.append(pipa([p(.043), p(.068), p(.094)], .0028, 3, 6))
        a1 = TAU * k / 6; m_ = .0282; nr = A(math.sin(a1), 0, math.cos(a1)); tr = A(math.cos(a1), 0, -math.sin(a1)); q = [lt(0) + nr * m_ + tr * (math.cos(t) * .0088) + A(0, -.068 + math.sin(t) * .0185, 0) for t in np.linspace(0, TAU, 14, endpoint=False)]; J.append(pipa(q, .0013, m=5, acuan=lambda _p, nr=nr: nr, tutup=True))
    V, T, u = gabung(*J); V, T, N, _ = normal_halus(V, T, 35); bagian("lentera", V, T, N, satu(len(V), "lentera_2"), "emas", garis=.0011)
    V, T, u = putar_jaring([(0, -.0440), (.0285, -.0442), (.0285, -.0935), (0, -.0937)], lt(0), 6, None, TAU / 12); V, T, N, _ = normal_halus(V, T, 35); bagian("cahaya", V, T, N, satu(len(V), "lentera_2"), "cahaya", garis=0)
    J = [elip_jaring(lt(.127), (.0062, .0060, .0062), None, 6, 8), putar_jaring([(0, .002), (.0045, 0), (.0058, -.010), (.0095, -.048), (.0080, -.051), (0, -.049)], lt(.131), 10)]; V, T, u = gabung(*J); V, T, N, _ = normal_halus(V, T, 60); bagian("rumbai_lentera", V, T, N, satu(len(V), "lentera_2"), "rumbai_emas", garis=.0011)
def pelindung_bertali():
    for n, sd in SISI:
        x = sd * LP; X = titik_kaki(sd)
        def bg(P, x=x): t = np.arctan2(P[..., 0] - x, P[..., 2]); return .336 + .006 * np.abs(np.sin(1.5 * t)) - .012 * np.exp(-(t / .35) ** 2)
        gt = kapsul(X(0, .40, .000), X(.002, .29, -.009), .0485, .0490).atau(kapsul(X(.002, .29, -.009), X(0, .08, -.003), .0480, .0300), .02); GT = gt
        V, T, N = sdf(medan(lambda P, gt=gt, bg=bg: mx(np.abs(gt(P) + .003) - .003, P[..., 1] - bg(P), .110 + .0025 * np.sin(5 * np.arctan2(P[..., 0] - x, P[..., 2])) - P[..., 1]), gt.lo, gt.hi), .0034, 2000); bagian("pelindung", V, T, N, w_kaki(V, sd), "pelindung", rapat=.9)
        def pk(t, y, g=.0030, gt=gt, X=X):
            d = A(math.sin(t), 0, math.cos(t)); c = X(0, y, float(np.interp(y, [.10, .29, .34], [-.003, -.009, -.005]))); lo, hi = .005, .09
            for _ in range(24): md = (lo + hi) / 2; lo, hi = (md, hi) if gt((c + d * md)[None])[0] < 0 else (lo, md)
            return c + d * (lo + g)
        pus = lambda p, X=X: (lambda v: v / np.linalg.norm(v))(A(p[0] - x, 0, p[2])); J = []; tt = np.linspace(0, TAU, 30, endpoint=False)
        for y in (.322, .128): J.append(kepang_tali([pk(t, y) for t in tt], .0033, pus, 46, 4, True))
        for h in (1, -1):
            for a0, y0, y1 in ((0, .322, .225), (0, .225, .128)): t = np.linspace(0, 1, 20); J.append(kepang_tali([pk(h * (math.pi * .5 - math.pi * u * 1.0) + 0, y0 + (y1 - y0) * u, .0030 + (.0032 if h > 0 else 0) * math.exp(-((u - .5) / .14) ** 2)) for u in t], .0030, pus, 46, 4))
            for y in (.225,): t = np.linspace(0, 1, 12); J.append(kepang_tali([pk(h * math.pi * .5 + h * math.pi * .5 * u, y, .0030) for u in t], .0030, pus, 46, 4))
        V, T, u = gabung(*J); V, T, N, _ = normal_halus(V, T); bagian("tali_kaki", V, T, N, w_kaki(V, sd), "tali_kaki", garis=.0009, rapat=.6)
def tutupi():
    """baju dalam di bawah haori: segitiga yang tertutup dibuang, sisanya sedikit masuk"""
    for b in TK.B:
        if b["nama"] in ("kimono_atas", "obi", "obiage", "tali_obi"):
            c = b["V"][b["T"]].mean(1); bk = bukaan(c); mg = np.where(c[:, 0] > 0, .012, .006) if b["nama"] == "kimono_atas" else .002; buang(b, (hsol(c) < .004) & (bk > mg) & (c[:, 1] > .84))
            d = hsol(b["V"]); t = np.clip(d + .022, 0, .020) * sst(bukaan(b["V"]), -.006, .008) * (b["V"][:, 1] > .84); b["V"] = b["V"] - b["N"] * t[:, None]            # di bawah haori: sedikit masuk

# ================================================================= warna
def warna():
    import lukisan as L
    lukis.acak(11); wajah(kulit="#fdeadf", iris="#2b9fa0", mata="kucing", pupil="celah", pola="cincin", alis_gaya="lurus", mulut=None, tanda=L.sisik); warna_rambut("#2c3a66", ujung="#3bc6cd", kilau="#7f9dcc")
    cat_polos(rongga="#12070d", gigi="#62c9bd", hitam="#1b1c22", emas_tua="#7d5f3e", juban="#f1f1f6", rok="#3a3f4b", dalam="#1c4a55", putih="#ecedf4", obiage="#5fb3a2", tali_obi="#69a892", rumbai="#3f938a", tali_lentera="#9c927a", emas="#a98848", cahaya="#fff0b0", rumbai_emas="#a89058", ketat="#2a8078", pelindung="#22626c", tali_kaki="#a0937b", sandal="#4a362d", tali_sandal="#349289", kuku="#20707a", permata="#46cfd0")
    pijar(cahaya=("#ffcc5c", 1), gigi=("#0a332e", 1), permata=("#051a1a", 1)); bahan("kilap", "permata", "emas", "emas_tua", "kuku"); bahan("licin", "topeng", "gigi"); bahan("cahaya", "cahaya")
    # bermotif
    KD, KB, KA, KK, KO, KP, KT = L.haori_depan(), L.haori_belakang(), L.kimono_a(), L.kimono_b(), L.obi_(), L.pita_(), L.topeng_(); g = garis_tipis; tua = rgb("#0b2733")
    def haori_(P, N, b):
        x, y, z = P.T; dp = sst(N[:, 2], -.30, .30); c = lerp(KB.contoh(-x, y), KD.contoh(x, y), dp); e = lerp(KB.contoh(-x, y, 1), KD.contoh(x, y, 1), dp); d = bukaan(P); m = (d < .030) & (np.abs(x) < .20); c = np.where(m[:, None], c * 1.10 + .012, c); c = lerp(c, tua, .85 * g(d - .030, .0010)); c = lerp(c, tua, .35 * g(d - .0155, .0009)); return lerp(c, tua, .5 * g(y - hem_haori(P) - .010, .0009) * (np.abs(x) < .24)), e
    def kimono_(P, N, b): x = np.where(P[:, 2] > 0, P[:, 0], -.2); return KA.contoh(x, P[:, 1]), KA.contoh(x, P[:, 1], 1)
    def kerah_(P, N, b): x, y, z = P.T; d = b["sisi"](P) + b["ins"]; c = np.tile(rgb("#38336f"), (len(P), 1)) * (1 - .25 * sst(d, .024, .036))[:, None]; c[(d < .0052) & (z > -.03)] = rgb("#58b3a4"); c[(z <= -.03) & (y > tinggi_kerah(P, 1.170) - .0045)] = rgb("#58b3a4"); return lerp(c, rgb("#15132f"), .9 * g(d - .0052, .0008) * (z > -.03))
    def bawah_(P, N, b):
        x, y, z = P.T; th = np.arctan2(x, z - .002); u = th * .17; c, e = KK.contoh(u, y), KK.contoh(u, y, 1); f = sst(np.cos(th), -.2, .25); h = y - (np.interp(.178 * np.sin(th), _hx, _hy) * f + .560 * (1 - f)); luar_ = (N[:, 0] * x + N[:, 2] * z > 0)[:, None]; c = lerp(c, rgb("#9cc2ae"), sst(-h, -.075, -.004) * .465); c = np.where((h < .0085)[:, None], c * .55 + rgb("#b9d3b4") * .45, c); c = lerp(c, rgb("#1a2440"), .9 * g(h - .0090, .0009)); return np.where(luar_, c, rgb("#26284f")), e * luar_
    def topeng_(P, N, b):
        x, y, z = P.T; u = np.arctan2(x, z) * .098; c, e = KT.contoh(u, y), KT.contoh(u, y, 1); d = mulut2(x, y); fr = z > .05; q = (d > .0002) & (d < LIP) & fr; c[q] = lerp(rgb("#c9a257"), rgb("#8d6a33"), sst(np.abs(d[q] / LIP - .45), 0, .6)); c = lerp(c, rgb("#0a0a0d"), .9 * g(d - LIP - .0004, .0007) * fr); c[(d <= .0002) & fr] = rgb("#0d1a1e"); e[q | (d < .001) & fr] = 0; return c, e
    cat_fungsi("haori", haori_); cat_fungsi("kimono_atas", kimono_); cat_fungsi("kerah", kerah_); cat_fungsi("kimono_bawah", bawah_); cat_fungsi("topeng", topeng_); cat_fungsi("obi", lambda P, N, b: KO.contoh(np.where(P[:, 2] > 0, P[:, 0], -P[:, 0]), P[:, 1])); cat_fungsi("pita", lambda P, N, b: KP.contoh(-P[:, 0], P[:, 1]))
    # rona per titik
    rona_tegak("pelindung", .11, (.72, .82, .90), .33, (1.18, 1.12, 1.08)); rona_tegak("rok", .45, (1.15, 1.18, 1.24), .62, (.72, .72, .80)); rona("ketat", lambda V, N: lerp(lerp(A(.95, 1, 1), A(.62, .72, .78), sst(V[:, 1], .42, .50)), A(1.0, .15, .27), sst(V[:, 1], .485, .515)))          # celana pendek gelap di balik rok
    rona("kulit_tubuh", lambda V, N: np.where((V[:, 1] > .3)[:, None], lerp(np.ones(3), A(1, .86, .82), sst(np.max([(V - SENDI[k][2]) @ ARAH[k] for k in ARAH], 0), .07, .115)), lerp(A(1, .90, .87), np.ones(3), sst(V[:, 1], .035, .065)))); rona("sandal", lambda V, N: np.where((V[:, 1] > .0275)[:, None], A(1.45, 1.35, 1.25), A(.85, .82, .82))); rona("permata", lambda V, N: lerp(A(.35, .72, .80), A(1.5, 1.25, 1.2), sst(N @ A(.2, .75, .55), -.7, .9)))
    for n in ("rumbai", "rumbai_emas"): rona(n, lambda V, N: np.tile((.88 + .16 * np.cos(9 * np.arctan2(N[:, 0], N[:, 2])))[:, None], (1, 3)))

def bentuk():
    warna(); kulit(topeng=True); topeng()
    rambut_dasar(); rambut_belakang(1.196); rambut_atas(); poni("samping"); rambut_samping(); rambut_ikal(); rambut_kepang(); hiasan_rambut()
    kimono(); kain_bawah("kimono_bawah", hem_kimono, nama="kimono_bawah"); rok("rok", lipit=20); haori(); obi(); pita_punggung(); lentera()
    kaki("ketat"); pelindung_bertali(); telapak(); sandal(); tangan("kuku", kuku_panjang=True); tutupi()

def gerak(): klip_siap("Diam", "Jalan", "Lari", "Pukul", "Tendang", "Lompat", "Gigit", "Jurus")
