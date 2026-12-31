# Puspa - pendekar berkepang empat dan berhaori peoni, dibuat dari gambar turnaround (depan, samping, belakang).
from alat import *; from muka import kulit_rata; from tokoh_ukuran import *
NAMA = "Puspa"; VERSI = "1.1"
UKURAN = dict(tinggi=1.62, kepala=.90, kaki=1.06, badan=1.08, lengan=1.12, bahu=1.0, pinggul=1.0)
EFEK = dict(utama="#ff8fb0", terang="#ffe0e6", kedua="#ffb27d", percik="#d8f0b0", inti="#ffffff")
sin, cos, rad = math.sin, math.cos, math.radians
KULIT = "#fde5d8"

# ================================================================= haori (bentuk dulu, dipakai banyak bagian)
HAO = [(1.175, .052, .062, -.018), (1.14, .098, .088, -.016), (1.10, .128, .106, -.012), (1.04, .138, .120, -.010), (.97, .142, .126, -.010), (.90, .146, .130, -.010), (.80, .161, .146, -.009), (.70, .182, .169, -.007), (.60, .214, .200, -.004), (.49, .240, .222, -.002)]
hb = kerucut(HAO).atau(kapsul((-.105, 1.100, -.006), (.105, 1.100, -.006), .064), .05)
LGN = [(.050, 1.168), (.118, 1.166), (.161, 1.146), (.262, 1.020), (.384, .866), (.384, .866), (.276, .756), (.276, .756), (.222, .800), (.205, .850), (.192, .905), (.160, .957), (.100, .985), (.050, 1.03)]
KTG = [(.212, .880), (.250, .846), (.276, .806), (.297, .748), (.297, .748), (.287, .690), (.287, .690), (.238, .694), (.238, .694), (.222, .800)]
def lempeng_l(sd, poli, bag):
    g = poli2(halus2(poli, 2)); c0 = A(.118, 1.112); q_ = np.array(poli)
    def f(P):
        x, y, z = sd * P[..., 0], P[..., 1], P[..., 2] + .002; s = (x - c0[0]) * ARAH["kiri"][0] + (y - c0[1]) * ARAH["kiri"][1]; t = .024 + .024 * sst(y, .71, .83) if bag else .060 - .006 * sst(s, 0, .22); rr = .014 if bag else .030; q = g(x, y) + rr; u = np.abs(z) - (t - rr); return np.minimum(np.maximum(q, u), 0) + np.hypot(np.maximum(q, 0), np.maximum(u, 0)) - rr
    a, b = q_.min(0), q_.max(0); return Bentuk(f, (a[0] if sd > 0 else -b[0], a[1], -.075), (b[0] if sd > 0 else -a[0], b[1], .075))
kantong = {sd: lempeng_l(sd, KTG, True) for sd in (-1, 1)}
def lengan_h(sd): return lempeng_l(sd, LGN, False).atau(kantong[sd], .012)
def lipatan(P): x, y, z = P[..., 0], P[..., 1], P[..., 2]; th = np.arctan2(x, z + .01); u = sst(-y, -.90, -.58); return u * (.0060 * np.sin(7 * th + .6) + .003 * np.sin(12 * th + 2.0)) * (np.abs(x) < .30)
hs = hb.atau(lengan_h(1), .012).atau(lengan_h(-1), .012); hsol = Bentuk(lambda P: hs(P) - lipatan(P), hs.lo - .01, hs.hi + .01)
def xk(y): return np.interp(y, [.60, .75, .86, .97, 1.05, 1.12, 1.17], [.154, .130, .108, .092, .080, .068, .060])
def d_buka(P): return mx(np.abs(P[..., 0]) - xk(P[..., 1]), -P[..., 2])
def bukaan(P): x, y, z = P[..., 0], P[..., 1], P[..., 2]; return smin(d_buka(P), mx(np.hypot(x / 1.12, z + .012) - .066, 1.09 - y), .02)
def hem_haori(P): x, z = P[..., 0], P[..., 2]; return .655 - .036 * np.exp(-((np.abs(x) - .160) / .045) ** 2) * sst(z, .0, .06) - .024 * sst(-z, .04, .18)
CF = {}
def mulut_lengan(sd):
    a, b = A(.350, .904), A(.258, .789); c = (a + b) / 2; u = (a - b) / np.linalg.norm(a - b); m = A(-u[1], u[0]); m = m if m @ ARAH["kiri"][:2] > 0 else -m; L_ = np.linalg.norm(a - b) / 2 - .0070
    def f(P): x, y = sd * P[..., 0] - c[0], P[..., 1] - c[1]; p, q = x * u[0] + y * u[1], x * m[0] + y * m[1]; return mx(-(q + .002), -(p + L_ + .030), .20 - sd * P[..., 0], .0100 - kantong[sd](P))
    CF[sd] = (c, u, m, L_); return f
ml = {sd: mulut_lengan(sd) for sd in (-1, 1)}
def haori():
    luar_, dalam_ = kain_tipis("haori", hsol, [bukaan, lambda P: P[..., 1] - hem_haori(P), ml[1], ml[-1]], lambda V: w_jubah(V, lengan_h, hb, kantong=True), "haori", "dalam", rapat=2.0); buang_ketiak(dalam_)
def zp(x, y): P = np.array([[x, y, -.30]]); [P.__setitem__((0, 2), P[0, 2] + min(.02, float(hsol(P)[0])) * .8) for _ in range(60)]; return P[0, 2]
def zd(x, y):
    b = dada_(True, datar=True); P = np.array([[x, y, .30]])
    for _ in range(70): P[0, 2] -= max(-.01, min(.02, min(float(b(P)[0]) - .006, float(hsol(P)[0]) - .002 if abs(x) > xk(y) - .01 else 9))) * .8
    return P[0, 2]

# ================================================================= rambut: poni tengah, helai samping, empat kepang
def turun(y0, y1, n): return lambda V: -n * sst(-V[:, 1], -y0, -y1)          # ujung poni ikut berwarna jingga
AKAR = {"depan": lambda sd: A(sd * .1030, 1.236, -.026), "blk": lambda sd: A(sd * .0860, 1.226, -.104)}
def jalur_kepang(j, sd):
    if j == "depan": Q = [(.103, 1.236, -.026), (.112, 1.190, .020), (.102, 1.132, .082), (.092, 1.070, 0), (.088, 1.010, 0), (.086, .955, 0), (.084, .905, 0)]; Q = [(x, y, z if z or y > 1.1 else zd(x, y) + .024) for x, y, z in Q]
    else: Q = [(.086, 1.226, -.104), (.094, 1.176, -.146), (.096, 1.110, 0), (.095, 1.040, 0), (.093, .975, 0), (.092, .915, 0), (.094, .860, 0)]; Q = [(x, y, z if z else zp(x, y) - .031 - .010 * (1.11 - y) / .2) for x, y, z in Q]
    return kurva([(sd * x, y, z) for x, y, z in Q], 61)
KP = {}
def kepang(j, sd):
    n = "kanan" if sd < 0 else "kiri"; P_ = jalur_kepang(j, sd); ix = [0, 17, 34, 60]; ib = "kepala"; nm = []; bt = ("badan", .0, 1) if j == "depan" else ("badan", -.010, -1)
    for i in range(3): ib = tulang(f"kepang_{j}_{n}_{i + 1}", ib, P_[ix[i]], P_[ix[i + 1]] - P_[ix[i]], (52, 44, 34)[i], 4.6, .55, (22, 26, 36)[i], batas=bt); nm.append(ib); TK.KAKU.add(ib)
    s_ = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P_, axis=0), axis=1))]
    def w(V):
        k = np.argmin(np.linalg.norm(V[:, None] - P_[None], axis=2), 1); W = satu(len(V), nm[0])
        for i in (1, 2): W = campur(W, satu(len(V), nm[i]), sst(s_[k], s_[ix[i]] - .030, s_[ix[i]] + .030))
        return W
    KP[(j, sd)] = (w, nm); lr = (lambda p: nrm(A(sd * .25, .15, 1))) if j == "depan" else (lambda p: nrm(A(sd * .15, .12, -1)))
    at = lambda s: A(*[np.interp(s, s_, P_[:, q]) for q in range(3)]); L_ = s_[50 if j == "depan" else 47]; K = 12; J = pipa(P_[2:49], np.interp(np.linspace(0, 1, 8), [0, 1], [.0215, .0125]), 24, 9); Vn, Tn, N, _ = normal_halus(J[0], J[1]); bagian("kepang_rambut", Vn, Tn, N, w(Vn), "rambut", uv=np.column_stack([np.full(len(Vn), .08), Vn[:, 1]]), tex="rambut", garis=0, gantung=True)
    for i in range(K):
        t = i / (K - 1); s = L_ * (.03 + .93 * t); p = at(s); tg = nrm(at(s + .008) - at(max(0, s - .008))); f = (.74 if j == "depan" else .80) * (1.06 - .44 * t ** 1.1); k = 1 if i % 2 else -1; o = lr(p); sm = nrm(np.cross(tg, o)); o = np.cross(sm, tg); o = o if o @ lr(p) > 0 else -o; ar = nrm(tg * .87 - sm * k * .50); s2 = nrm(np.cross(ar, o)); R = np.stack([s2, ar, np.cross(s2, ar)], 1)
        V, T, _ = elip_jaring(p + sm * k * .0215 * f + o * .002, (.0345 * f, .0700 * f, .0350 * f), R, 11, 13); Vn, Tn, N, _ = normal_halus(V, T); u = np.clip(.5 + ((Vn - p) @ s2) / (.080 * f), .05, .95); bagian("kepang_rambut", Vn, Tn, N, w(Vn), "rambut", uv=np.column_stack([u, Vn[:, 1]]), tex="rambut", garis=.0013, gantung=True)
    e = at(L_ + .002); tg = nrm(at(L_ + .012) - at(L_ - .008)); f = .66 * .64; o = lr(e); sm = nrm(np.cross(tg, o)); R = np.stack([sm, -tg, np.cross(sm, -tg)], 1)
    if j == "depan":                                                        # pita kupu-kupu kecil
        J = [elip_jaring(e + o * .012, (.0078, .0072, .0060), None, 6, 9)]
        for q in (-1, 1): c = e + o * .012; J.append(helai([c, c + sm * q * .013 + A(0, .003, 0) + o * .003, c + sm * q * .029 + A(0, .003, 0), c + sm * q * .034], [.0045, .0110, .0145, .0120], [.0045, .0062, .0052, .0020], lambda p: o, 8, 7, 1.0))
        jaring("pita_kepang", gabung(putar_jaring([(.004, .010), (.0135, .009), (.0140, 0), (.0135, -.009), (.004, -.010)], e, 12, R), *J), w, "pita_hijau", garis=.0010)
    else: jaring("pita_kepang", putar_jaring([(.004, .0135), (.0150, .0130), (.0162, .0100), (.0150, .0060), (.0162, .0020), (.0150, -.0020), (.0162, -.0060), (.0150, -.0105), (.004, -.0115)], e, 14, R), w, "pita_hijau", garis=.0010)
    g = np.random.default_rng(int(7 + 3 * sd + (0 if j == "depan" else 40)))
    for i in range(9):                                                      # ujung kepang terurai
        a = TAU * i / 9; r_ = g.uniform(-1, 1, 3); d = sm * cos(a) + np.cross(sm, tg) * sin(a) * .8; pj = .100 + .016 * r_[0] if j == "depan" else .118 + .018 * r_[0]; rambut("kepang_ujung", [e + d * .004, e + d * .013 + tg * pj * .22, e + d * .021 + tg * pj * .52, e + d * (.017 + .005 * r_[1]) + tg * pj * .80, e + d * (.022 + .014 * abs(r_[2])) + tg * pj + sm * .006 * r_[1]], [.007, .0115, .0125, .0090, .0006], [.005, .0075, .0075, .0055, .0006], 13, bobot_=w, acuan=lambda p, d=d: d, gantung=True)
def rambut_puspa():
    rambut_dasar((26, 20, 0, -22, -46, -52)); g = np.random.default_rng(6)
    for sd in (-1, 1):
        w1 = {j: (lambda V, b=KP[(j, sd)][1][0]: campur(kep(V), satu(len(V), b), sst(-V[:, 1], -1.275, -1.215))) for j in ("depan", "blk")}
        for i, az in enumerate(np.linspace(66, 177, 14)):                   # dari belahan di ubun-ubun, terkumpul ke pangkal kepang
            j = "depan" if az < 108 else "blk"; ak = AKAR[j](sd) + A(*g.uniform(-.010, .010, 3)) * (1, .6, 1); q = g.uniform(-1, 1, 2); e0 = -8 if az < 150 else 6; p = bl(sd * az, e0, .008); r = (p * .42 + ak * .58) + luar(p) * (.018 if az < 150 else .010); up = .0025 * (i % 2)
            rambut("rambut_ats", [bl(sd * (az * .35 + 8), 86, .009 + up), bl(sd * (az * .72 + 10), 70, .011 + up), bl(sd * (az * .95 + 2), 50, .011 + up), bl(sd * az, 28 + 2 * q[0], .0105 + up), p + luar(p) * up, r, ak + A(0, -.012, 0)], [.005, .015, .022, .0255, .0255, .0205, .0110], [.003, .007, .009, .011, .012, .012, .009], 22, bobot_=w1[j])
        for az in (112, 128, 146, 160, 174):                                          # lapisan dalam menutup tengkuk
            p = bl(sd * az, 0, .001); ak = AKAR["blk"](sd); rambut("rambut_blk", [bl(sd * az, 30, -.002), p, p * .45 + ak * .55 + luar(p) * .006, ak + A(0, -.010, .010)], [.018, .026, .024, .012], [.006, .011, .012, .008], 13, bobot_=w1["blk"])
        # helai lepas melengkung di samping
        rambut("rambut_smp", [bl(sd * 84, 30, .014), bl(sd * 90, 6, .016), (sd * .140, 1.300, .006), (sd * .148, 1.250, .004), (sd * .136, 1.205, .018), (sd * .118, 1.178, .040)], [.009, .011, .0085, .0070, .0060, .0010], [.005, .007, .006, .006, .005, .001], 18, bobot_=w1["depan"])
        # helai panjang pembingkai wajah, ujung jingga
        for (a0, a1, x, y, z, w, up) in ((38, 52, .0900, 1.262, .066, .0150, .004), (48, 62, .1000, 1.248, .050, .0140, .000), (60, 74, .1080, 1.268, .026, .0130, .002)):
            rambut("poni", [bl(sd * a0 * .5, 85, .0095), bl(sd * a0 * .8, 72, up + .0065), bl(sd * a0, 54, up + .0085), bl(sd * (a0 + a1) / 2, 32, up + .0100), bl(sd * a1, 10, up + .0085), (sd * (x + .008), (1.330 + y) / 2, z + .006), (sd * x, y, z)], [.004, w * .6, w * .95, w * 1.15, w * 1.10, w * .78, .0006], [.002, .006, .008, .010, .009, .007, .0006], 21, bobot_=kep, naik_warna=turun(1.405, 1.320, .27))
    for k, (a0, a1, x, y, w) in enumerate(((-37, -43, -.0685, 1.334, .0085), (-14, -20, -.0330, 1.326, .0165), (-5, -7, -.0120, 1.318, .0165), (5, 4, .0070, 1.306, .0175), (15, 15, .0270, 1.324, .0165), (38, 44, .0690, 1.332, .0085))):       # poni tengah
        z = -.010 + .1215 * math.sqrt(max(0, 1 - (x / .1165) ** 2)) * math.sqrt(max(.2, 1 - ((y - 1.366) / .150) ** 2)) + .002; up = .0010 + .0028 * (k % 2)
        rambut("poni", [bl(a0 * .4, 84, .0090), bl(a0 * .7, 72, up + .0060), bl(a0 * .9, 58, up + .0085), bl(a0, 40, up + .0095), bl((a0 + a1) / 2, 19, up + .0070), (x * 1.02, y + .020, z + .004), (x, y, z - .001)], [.004, w * .6, w * .95, w * 1.18, w * 1.14, w * .72, .0006], [.002, .006, .008, .010, .009, .006, .0006], 21, bobot_=kep, naik_warna=turun(1.425, 1.352, .27))
def hiasan_rambut():
    c = bl(86, 22, .020); o = luar(c); R = bingkai(o); L = []; M = []
    for i in range(6): a = TAU * i / 6 + .3; d = R @ A(cos(a), sin(a), 0); Rp = np.stack([R @ A(-sin(a), cos(a), 0), nrm(d * .94 + o * .30), nrm(o * .94 - d * .30)], 1); L.append(elip_jaring(c + d * .0225 + o * (.004 + .002 * (i % 2)), (.0165, .0190, .0068), Rp, 8, 12))
    for i in range(5): a = TAU * i / 5; d = R @ A(cos(a), sin(a), 0); Rp = np.stack([R @ A(-sin(a), cos(a), 0), nrm(d * .75 + o * .65), nrm(o * .75 - d * .65)], 1); L.append(elip_jaring(c + d * .0115 + o * .0115, (.0095, .0110, .0045), Rp, 7, 10))
    jaring("bunga_rambut", gabung(*L), "kepala", "bunga_rambut", garis=.0011); jaring("putik", gabung(elip_jaring(c + o * .0145, (.0075, .0075, .0065), R, 7, 10), *[elip_jaring(c + o * .0175 + R @ A(cos(a), sin(a), 0) * .0068, (.0020,) * 3, None, 4, 6) for a in np.arange(7) * TAU / 7]), "kepala", "putik", garis=.0008)
    for a, w_, pj in ((1.95, "daun_merah", .044), (1.55, "daun_merah", .036), (-.6, "daun_hijau", .034)): d = R @ A(cos(a), sin(a), 0); M = helai([c + d * .018 + o * .001, c + d * (.018 + pj * .45) + o * .005, c + d * (.018 + pj) + o * .001], [.0050, .0115, .0006], [.0025, .0035, .0006], lambda p: o, 9, 7, 1.0); jaring("daun_rambut", M, "kepala", w_, garis=.0010)
    k = c + A(.004, -.026, -.020); J = [elip_jaring(k, (.0058, .0052, .0055), None, 6, 8)]                     # simpul tali hijau berumbai
    for q, (dy, dz) in enumerate(((.016, -.034), (-.006, -.034))): J.append(pipa(kurva([k, k + A(.008, dy * .4 + .010, dz * .55), k + A(.010, dy, dz), k + A(.008, dy - .012, dz * .6), k], 18), .0026, 18, 6, halus=False))
    jaring("tali_rambut", gabung(*J), "kepala", "tali_hijau", garis=.0008); t = tulang("tali_rambut", "kepala", k, (.004, -.070, -.004), 24, 3.0, 1.0, 70); J, U = [], []
    for dz, l_ in ((-.008, .058), (.008, .066)): e = k + A(.010, -l_, dz * 1.6); J.append(pipa(kurva([k, k + A(.008, -l_ * .5, dz), e], 10), .0022, 10, 6, halus=False)); U.append(putar_jaring([(0, .004), (.0040, .002), (.0046, -.006), (.0058, -.024), (0, -.023)], e, 9))
    jaring("tali_rambut", gabung(*J), t, "tali_hijau", garis=.0008); jaring("rumbai_rambut", gabung(*U), t, "emas_kain", 55, garis=.0008)

# ================================================================= obi
OB = [(1.00, .121, .108, .013), (.955, .1235, .1115, .012), (.905, .1225, .1120, .010), (.862, .1270, .1130, .008), (.82, .134, .119, .006)]
def permukaan_obi(th, y, g=0.0): a, b, z = (interp(np.array([y]), [q[0] for q in OB], [q[i] for q in OB])[0] for i in (1, 2, 3)); return A((a + g) * sin(th), y, z + (b + g) * cos(th))
def cincin_obi(ys, gs, nt=60): th = np.linspace(0, TAU, nt, endpoint=False); V = np.array([[permukaan_obi(t, y, g) for t in th] for y, g in zip(ys, gs)]).reshape(-1, 3); T = kisi(len(ys), nt, True); return V, pal(V - A(0, .9, 0), T), np.stack([np.tile(th / TAU, len(ys)), np.repeat(ys, nt)], 1)
WB = lambda V: w_batang(V, .84, .905)
def obi():
    jaring("obi", cincin_obi([.957, .9565, .953, .93, .908, .885, .866, .8635, .863], [-.010, .000, .003, .0035, .004, .0035, .003, .000, -.010]), WB, "obi", 60, rapat=1.7); yg = lambda t: .968 - .010 * math.exp(-(t / .20) ** 2)
    th = np.linspace(-1.35, 1.35, 41); V = np.array([[permukaan_obi(t, yg(t) + dy, g) for t in th] for dy, g in ((.014, -.012), (.013, -.002), (.008, .0058), (-.002, .0070), (-.010, .0050), (-.013, -.006))]).reshape(-1, 3); T = kisi(6, 41); jaring("obiage", (V, pal(V - A(0, .9, 0), T), np.zeros((len(V), 2))), WB, "obiage", garis=.0013)
    y0 = .9085; th = np.linspace(-1.35, 1.35, 37); jaring("tali_obi", pipa([permukaan_obi(t, y0, .0068) for t in th], .0046, m=8, acuan=keluar, halus=False, pipih=.8), WB, "tali_obi", garis=.0010); c = permukaan_obi(0, y0, .0125); J = [elip_jaring(c + A(cos(a) * .0125, sin(a) * .0125, 0), (.0092, .0092, .0052), None, 7, 12) for a in np.arange(5) * TAU / 5 + math.pi / 2] + [elip_jaring(c + A(0, 0, .0045), (.0075, .0075, .0045), None, 7, 12)] + [elip_jaring(c + A(cos(a) * .0145, sin(a) * .0145, .0050), (.0026, .0026, .0020), None, 4, 7) for a in np.arange(5) * TAU / 5 + math.pi / 2]; jaring("bunga_obi", gabung(*J), WB, "emas", garis=.0010)
    # obi di punggung melingkar di luar haori
    ts = np.linspace(-1.20, 1.20, 33)
    def titik(t, y, g): d = A(sin(t), 0, -cos(t)); c = A(0, y, -.008); lo, hi = .06, .22; [None for _ in range(0)]; f = lambda r: float(hsol((c + d * r)[None])[0]);
    def tt(t, y, g):
        d = A(sin(t), 0, -cos(t)); c = A(0, y, -.008); lo, hi = .05, .24
        for _ in range(22): md = (lo + hi) / 2; lo, hi = (md, hi) if f_blk((c + d * md)[None])[0] < 0 else (lo, md)
        return c + d * (lo + g)
    f_blk = Bentuk(lambda P: hb(P) - lipatan(P), hb.lo, hb.hi); V = np.array([[tt(t, y, g - .012 * float(sst(abs(t), 1.02, 1.20))) for t in ts] for y, g in ((.957, -.006), (.955, .0035), (.930, .0050), (.908, .0054), (.886, .0050), (.866, .0035), (.864, -.006))]).reshape(-1, 3); T = kisi(7, 33); f = np.cross(V[T[:, 1]] - V[T[:, 0]], V[T[:, 2]] - V[T[:, 0]]); T = T if (f * V[T[:, 0]] * [1, 0, 1]).sum() > 0 else T[:, ::-1]; jaring("obi_belakang", (V, T, np.zeros((len(V), 2))), WB, "obi_belakang", rapat=1.6)
    jaring("tali_obi", pipa([tt(t, y0, .0085 - .014 * float(sst(abs(t), 1.02, 1.20))) for t in ts], .0046, 33, 8, acuan=keluar, halus=False, pipih=.8), WB, "tali_obi", garis=.0010)

# ================================================================= rok berlipit, kaki, pembalut betis bertali, sandal
PR_ = [(.90, .118, .102, .009), (.84, .130, .114, .007), (.76, .151, .135, .004), (.68, .171, .155, .002), (.60, .190, .174, .001), (.52, .208, .193, 0), (.40, .232, .216, 0)]
def rok_lipit():
    n = 18
    def lp(th, y, v): u = (th / TAU * n + .5) % 1; return .0105 * (.25 + .75 * v) * np.where(u < .84, u / .84 - .5, .5 - (u - .84) / .16)
    V, T, N, U = tabung_kain(.872, lambda t: .533 - .005 * cos(t), PR_, .0038, n * 6, 9, lp, 50); bagian("rok", V, T, N, w_kain(V, .80, .62), "rok", uv2=U, rapat=1.35)
def kaki_puspa():
    kaki("kaki_motif", y_bawah=.24, warna_pinggul="celana_dalam"); [b.update(rapat=1.7) for b in TK.B if b["nama"] == "kaki"]
    for n, sd in SISI: jaring("tepi_kaus", pipa(keliling(bentuk_kaki(sd), .4965, .0008, 26, (sd * LP, .003)), .0026, m=6, acuan=lambda p, sd=sd: nrm(A(p[0] - sd * LP, 0, p[2])), tutup=True), lambda V, sd=sd: w_kaki(V, sd), "kaus_hijau", garis=.0009)
def pembalut():
    for n, sd in SISI:
        x = sd * LP; X = titik_kaki(sd); W = lambda V, sd=sd: w_kaki(V, sd); gt = kapsul(X(0, .40, .000), X(.002, .29, -.009), .0485, .0490).atau(kapsul(X(.002, .29, -.009), X(0, .08, -.003), .0480, .0310), .02)
        padat("pembalut", medan(lambda P, gt=gt: mx(np.abs(gt(P) + .003) - .003, P[..., 1] - .345, .118 + .0025 * np.sin(5 * np.arctan2(P[..., 0] - x, P[..., 2])) - P[..., 1]), gt.lo, gt.hi), .0034, 2000, W, "pembalut", rapat=.9)
        def pk(t, y, g=.0030, gt=gt, X=X):
            d = A(sin(t), 0, cos(t)); c = X(0, y, float(np.interp(y, [.10, .29, .34], [-.003, -.009, -.005]))); lo, hi = .005, .09
            for _ in range(24): md = (lo + hi) / 2; lo, hi = (md, hi) if gt((c + d * md)[None])[0] < 0 else (lo, md)
            return c + d * (lo + g)
        pus = lambda p, x=x: nrm(A(p[0] - x, 0, p[2])); J = []; tt = np.linspace(0, TAU, 30, endpoint=False); pi_ = lambda P, tutup=False: pipa(P, .0033, m=6, acuan=pus, tutup=tutup, halus=False, pipih=.75)
        for y in (.326, .134): J.append(pi_([pk(t, y) for t in tt], True))
        for h in (1, -1):
            for y0, y1 in ((.326, .244), (.216, .134)): u = np.linspace(0, 1, 20); J.append(pi_([pk(h * (math.pi * .5 - math.pi * q), y0 + (y1 - y0) * q, .0030 + (.0030 if h > 0 else 0) * math.exp(-((q - .5) / .14) ** 2)) for q in u]))
            u = np.linspace(0, 1, 14); J.append(pi_([pk(h * (math.pi * .5 + math.pi * .5 * q), .244 - .014 * q, .0030) for q in u])); J.append(pi_([pk(h * math.pi * .5, .244 - .028 * q, .0032) for q in np.linspace(0, 1, 6)]))
        jaring("tali_kaki", gabung(*J), W, "tali_kaki", garis=.0009, rapat=.6); q0 = pk(sd * math.pi * .5, .326, .0055); o = A(sd, 0, 0); J = [elip_jaring(q0, (.0050, .0055, .0060), None, 6, 8)]     # simpul pita di sisi luar
        for s in (-1, 1): J.append(pipa(kurva([q0, q0 + A(sd * .008, .008, s * .012), q0 + A(sd * .010, .002, s * .024), q0 + A(sd * .008, -.008, s * .016), q0], 16), .0024, 16, 6, halus=False)); J.append(pipa(kurva([q0, q0 + A(sd * .009, -.020, s * .006), q0 + A(sd * .008, -.046, s * .011)], 9), .0024, 9, 6, halus=False))
        jaring("tali_kaki", gabung(*J), W, "tali_kaki", garis=.0009)
        f = bentuk_kaki(sd).tebal(.0015); q0 = A(x, .112, cari_luar(f, A(x, .112, 0), A(0, 0, 1)) + .0055); J = [pipa(keliling(f, .112, .0022, 24, (x, -.004)), .0032, m=6, acuan=pus, tutup=True), elip_jaring(q0, (.0056, .0050, .0045), None, 6, 8)]
        for s in (-1, 1): J.append(pipa(kurva([q0, q0 + A(s * .010, .007, .004), q0 + A(s * .021, .002, .001), q0 + A(s * .012, -.006, .003), q0], 14), .0023, 14, 6, halus=False)); J.append(pipa(kurva([q0, q0 + A(s * .008, -.014, .010), q0 + A(s * .017, -.030, .022)], 8), .0023, 8, 6, halus=False))
        jaring("tali_kaki", gabung(*J), W, "tali_kaki", garis=.0009)

# ================================================================= lengan bawah: baju hijau tua, pelindung bermotif, gelang tali
def lengan_bawah():
    for n, sd in SISI:
        b, d, o, z = SENDI[n][0], ARAH[n], NORM[n], A(0, 0, 1); w = lambda V, sd=sd: w_lengan(V, sd); pr = lambda s: float(np.interp(s, [.08, .18, .24, .30, .37, .385], [.0420, .0385, .0380, .0340, .0280, .0282])); jaring("lengan_dalam", putar_jaring([(pr(s) - (.008 if k in (0, 7) else 0), s) for k, s in enumerate((.085, .10, .16, .21, .26, .32, .383, .384))], b, 22, arah(d)), w, "kain_hijau", 40, garis=.0012)
        def f(u, v, b=b, d=d, o=o): s = .232 + .136 * v; a = u * (1.18 - .10 * v); q = o * cos(a) + z * sin(a); return b + d * s + q * (pr(s) + .0040 + .0040 * (1 - v) ** 3), q
        papan("pelindung", f, 13, 8, .0040, w, "pelindung", uk=(.045, .136))
        def g(u, v, n=n, d=d, o=o): p = SENDI[n][2] + d * (-.004 + .046 * v); a = u * (1.05 - .55 * v ** 2); q = o * cos(a) + z * sin(a); return p + o * -.004 + q * (.0268 - .004 * v) + z * .010 * sin(a), q
        papan("pelindung_tangan", g, 13, 7, .0034, f"tangan_{n}", "pelindung", uk=(.028, .046), garis=.0011)
        for s in (.374,): jaring("gelang", pipa([b + d * s + (o * cos(t) + z * sin(t)) * (pr(s) + .0072) for t in np.linspace(0, TAU, 24, endpoint=False)], .0044, m=7, acuan=lambda p, d=d: d, tutup=True), w, "tali_kaki", garis=.0010)

# ================================================================= katana: satu di sarung, satu di tangan (bergantian tampil)
def ramping_(J, tsu, k=.80):                                             # gagang ramping di telapak supaya jari melingkar penuh
    V = np.array(J[0], float); r = np.hypot(V[:, 0], V[:, 2]); q = np.where(V[:, 1] < tsu + .002, k + (1 - k) * sst(r, .0175, .027), 1.0); V[:, 0] *= q; V[:, 2] *= q; return (V, *J[1:])
def rangka_tangan():
    R, c = rangka_genggam("kanan", MIRING, TSU - .042); return R, SENDI["kanan"][2] + c
def bagian_pedang():
    """jaring lokal: titik genggam = 0"""
    k = 20; t = np.linspace(0, 1, k); y = TSU + .010 + BIL * t; zc = lengkung_z(y); L_ = .0165; w = L_ * np.where(t < .92, 1, np.sqrt(np.clip((1 - t) / .08, 0, 1))) + .0004; V = []
    for i in range(k): V += [(0, y[i], zc[i] + w[i]), (.0030, y[i], zc[i] + w[i] * .15), (.0024, y[i], zc[i] - w[i]), (-.0024, y[i], zc[i] - w[i]), (-.0030, y[i], zc[i] + w[i] * .15)]
    V = np.array(V); T = np.concatenate([kisi(k, 5, True), [(0, 2, 1), (0, 3, 2), (0, 4, 3)], [((k - 1) * 5 + a, (k - 1) * 5 + b, (k - 1) * 5 + c) for a, b, c in ((0, 1, 2), (0, 2, 3), (0, 3, 4))]]); bil = (V, pal(V - V.mean(0), T), np.zeros((len(V), 2)))
    E_ = lambda pr, seg: (lambda J: (J[0] * A(.86, 1, 1.12), J[1], J[2]))(putar_jaring(pr, (0, 0, 0), seg)); gag = E_([(0, -.128), (.0135, -.127), (.0132, -.08), (.0122, -.02), (.0130, .04), (.0140, .078), (0, .079)], 16); em = [E_([(0, -.146), (.0110, -.145), (.0155, -.138), (.0160, -.124), (.0140, -.121), (0, -.120)], 12), E_([(.0100, .070), (.0165, .071), (.0165, .082), (.0100, .083)], 14), E_([(.006, TSU + .004), (.0135, TSU + .004), (.0125, TSU + .016), (.004, TSU + .017)], 10)]
    a = np.linspace(0, TAU, 50, endpoint=False); r = .0360 * (.86 + .20 * np.abs(np.cos(2.5 * a)) ** .55); q = np.concatenate([np.stack([np.sin(a) * r * s * .96, np.full(50, h), np.cos(a) * r * s], 1) for s, h in ((.30, TSU - .0035), (.92, TSU - .0035), (1.0, TSU - .0018), (1.0, TSU + .0018), (.92, TSU + .0035), (.30, TSU + .0035))]); T = kisi(6, 50, True); em.append((q, pal(q - q.mean(0), T), np.zeros((len(q), 2)))); em += [elip_jaring((sin(b) * .0205 * .96, TSU + s * .0036, cos(b) * .0205), (.0052, .0018, .0052), None, 5, 8) for b in np.arange(5) * TAU / 5 for s in (-1, 1)]
    return bil, gag, gabung(*em)
def katana():
    R, o = rangka_pedang(), MULUT; tulang("sarung", "pinggul", o); TK.KAKU.add("sarung"); g0 = o - T_SARUNG * TSU; tulang("pedang_sarung", "sarung", g0); TK.KAKU.add("pedang_sarung"); Rt, ct = rangka_tangan(); tulang("pedang_tangan", "tangan_kanan", ct); TK.KAKU.add("pedang_tangan"); TK.SKALA.update(pedang_sarung=lambda h: h < .5, pedang_tangan=lambda h: h >= .5)
    bil, gag, em = bagian_pedang(); gag, em = ramping_(gag, TSU), ramping_(em, TSU); ps = lambda J, R, c: (J[0] @ R.T + c, J[1], J[2])
    for nm, Rr, c, t in (("sarung", R, g0, "pedang_sarung"), ("tangan", Rt, ct, "pedang_tangan")):
        if nm == "tangan": jaring("bilah", ps(bil, Rr, c), t, "bilah", 25, garis=.0011)
        jaring("gagang", ps(gag, Rr, c), t, "gagang", garis=.0011, lokal=(Rr, c), rapat=2.2); jaring("emas_pedang", ps(em, Rr, c), t, "emas", 38, garis=.0009)
        p = c + Rr[:, 1] * -.140; u = tulang(f"gantungan_{nm}", t, p, (0, -.13, 0), 20, 2.6, 1.1, 100, tegak=False); TK.KAKU.add(u); k = p + A(0, -.046, 0); J = [pipa([p, p + A(0, -.018, .002), k + A(0, .012, 0)], .0021, 6, 6)]         # liontin simpul bunga berumbai
        for i in range(5): b = TAU * i / 5 + math.pi / 2; d = A(0, sin(b), cos(b)); s = A(0, cos(b), -sin(b)); J.append(pipa(kurva([k, k + d * .008 + s * .0052, k + d * .0145, k + d * .008 - s * .0052, k], 14), .0019, 14, 5, halus=False))
        J += [elip_jaring(k, (.0036, .0036, .0036), None, 5, 7), pipa([k + A(0, -.012, 0), k + A(0, -.026, 0)], .0020, 3, 6, halus=False)]; jaring("simpul_pedang", gabung(*J), u, "simpul_merah", garis=.0008); e = k + A(0, -.030, 0); jaring("manik_pedang", elip_jaring(e, (.0068, .0070, .0068), None, 7, 10), u, "emas", garis=.0008); jaring("rumbai_pedang", putar_jaring([(0, -.003), (.0060, -.005), (.0076, -.016), (.0120, -.074), (0, -.072)], e, 13), u, "rumbai_pedang", 55, garis=.0010, atas=e[1])
    y = np.linspace(TSU + .006, TSU + .710, 18); rr = np.interp(y, [y[0], y[-1] - .02, y[-1]], [.0200, .0185, .0150]); S_ = lambda a, b, k=1.0, n=10: pipa(np.stack([0 * (q := np.linspace(a, b, n)), q, lengkung_z(q)], 1), np.interp(q, y, rr) * k, n, 14, acuan=lambda p: A(0, 0, 1), halus=False); g = lambda J: ps((J[0] * A(.80, 1, 1), J[1], J[2]), R, g0)
    jaring("sarung_pedang", g(S_(y[0], y[-1], 1, 18)), "sarung", "sarung_putih", 60, garis=.0013, rapat=1.6); jaring("sarung_emas", gabung(*[g(S_(a, b, 1.13, 5)) for a, b in ((y[0] - .001, y[0] + .018), (y[-1] - .062, y[-1] + .003))]), "sarung", "emas", 50, garis=.0010); jaring("sarung_tali", gabung(*[g(S_(a, a + .011, 1.24, 4)) for a in (TSU + .036, TSU + .050, TSU + .064)]), "sarung", "tali_sarung", 60, garis=.0009)
    # tali dari bawah obi ke sarung
    q1 = g0 + R @ A(-.014, TSU + .050, .010); jaring("tali_sarung", pipa(kurva([permukaan_obi(-.16, .876, -.010), permukaan_obi(.0, .864, .001), permukaan_obi(.24, .851, .012), permukaan_obi(.52, .836, .018), q1], 20), .0056, 20, 8, acuan=keluar, halus=False, pipih=.7), lambda V: campur(satu(len(V), "pinggul"), satu(len(V), "sarung"), sst(V[:, 0], .075, .135)), "tali_emas", garis=.0010)
def tutupi():
    """baju dalam di bawah haori: segitiga yang tertutup dibuang, sisanya sedikit masuk"""
    for b in TK.B:
        if b["nama"] in ("kimono_atas", "obi", "kerah_kanan", "kerah_kiri"):
            c = b["V"][b["T"]].mean(1); bk = bukaan(c); mg = np.where(c[:, 2] > .0, .010 + (.030 if b["nama"] == "kimono_atas" else .020) * sst(c[:, 2], .030, .070), .002); buang(b, (hsol(c) < .004) & (bk > mg) & (c[:, 1] > .84))
            d = hsol(b["V"]); t = np.clip(d + .022, 0, .020) * sst(bukaan(b["V"]), -.006, .008) * (b["V"][:, 1] > .84); b["V"] = b["V"] - b["N"] * t[:, None]

# ================================================================= warna
def warna():
    import lukisan as L
    def tahi_lalat(K):
        for x, r in ((-.0500, .0013), (.0500, .0016)): K.bidang(L.lingkup(x, 1.2838, r, 10), "#5a3330", .95)
    lukis.acak(41); wajah(kulit=KULIT, iris="#c4842a", iris_bawah="#f7dc92", mata="bulat", bentuk="hati", pola="kelopak", sorot="lonjong", alis="#5a3338", alis_gaya="lembut", alis_miring=-.04, hidung="kecil", mulut="senyum", rona_pipi=.38, garis_mata="#3a2026", tanda=tahi_lalat)
    warna_rambut("#e98aa5", ujung="#f3b078", y_ujung=1.085, lembut=.050, kilau="#fbd3dc", y_bawah=.80, sorot="#ee97ae")
    cat_polos(juban="#fbf6ee", dalam="#d7768f", obiage="#dd8199", tali_obi="#dda383", emas="#c9a052", emas_kain="#c9b06a", pita_hijau="#8fb878", tali_hijau="#93ab62", bunga_rambut="#fbe6d6", putik="#eda24e", daun_merah="#b63a45", daun_hijau="#8aa56e", kain_hijau="#2f5a4b", celana_dalam="#5a2b3a", kaus_hijau="#a9cfa0", pembalut="#f5ecdf", tali_kaki="#b85a68", tabi="#f6efe4", sandal="#a07a55", bilah="#eef0f8", simpul_merah="#cf7d88", rumbai_pedang="#eec06e", tali_sarung="#a9485a", tali_emas="#cda76c")
    bahan("kilap", "emas", "bilah"); bahan("licin", "sarung_putih"); rona_tegak("dalam", .62, .90, 1.1, 1.05); rona_tegak("pembalut", .12, (.93, .90, .90), .30, 1.0)
    rona("bunga_rambut", lambda V, N: lerp(A(.98, .84, .80), A(1.02, 1.02, 1.02), sst(np.linalg.norm(V - bl(86, 22, .020), axis=1), .010, .034))); rona("kain_hijau", lambda V, N: np.tile((1 + .12 * N[:, 1])[:, None], (1, 3)))
    g = garis_tipis; HB, HD, HS, KS, SR, PL = L.haori_belakang(), L.haori_depan(), L.haori_samping(), L.kaus_kaki(), L.sarung(), L.pelindung(); CK = rgb("#5a4540")
    def haori_(P, N, b):
        x, y, z = P.T; dp = sst(N[:, 2], -.30, .30); c = lerp(HB.contoh(-x, y), HD.contoh(x, y), dp); c = lerp(HS.contoh(z, y), c, sst(np.abs(N[:, 2]), .34, .50)); d = d_buka(P); m = (z > 0) & (np.abs(x) < .24) & (y < 1.13); c = lerp(c, CK, .55 * g(d - .030, .0010) * m); h = y - hem_haori(P); c = lerp(c, CK, .35 * g(h - .010, .0009) * (np.abs(x) < .25)); lk = np.hypot(x / 1.12, z + .012) - .066; return lerp(c, CK, .55 * g(lk - .024, .0010) * (y > 1.10) * (z < .03))
    def kimono_(P, N, b):
        x, y, z = P.T; c = ramp(np.clip((y - .92) / .20, 0, 1), [(0, "#26483f"), (.5, "#2d5447"), (1, "#335e50")]); s = np.abs(x); c = lerp(c, rgb("#17342c"), .5 * g(y - 1.000 + .035 * np.cos((s - .045) * 34) * .55, .0060) * (z > .04)); return lerp(c, rgb("#17342c"), .8 * g((y - .97) - (s - .030) * 1.55, .0012) * (z > .02) * (y < 1.13))
    def kerah_(P, N, b): x, y, z = P.T; d = b["sisi"](P) + b["ins"]; c = np.tile(rgb("#315b4d"), (len(P), 1)) * (1 - .18 * sst(d, .022, .036))[:, None]; m = ((d < .0100) & (z > -.03)) | ((z <= -.03) & (y > tinggi_kerah(P, 1.170) - .010)); c = np.where(m[:, None], rgb("#dd8298"), c); return lerp(c, rgb("#5e2f3b"), .9 * g(d - .0100, .0009) * (z > -.03))
    def papan_catur(P, blk=False):
        x, y, z = P.T; th = np.arctan2(x, z - .010) if not blk else np.arctan2(x, -z); u = th * .124 / .0195 + (.5 if not blk else 0); v = (y - .8630) / .0188; k = (np.floor(u) + np.floor(v)) % 2; c = np.where((k < .5)[:, None], rgb("#9dbd7b"), rgb("#f1f1de")); r = np.sin(P[:, 0] * 900 + 3 * np.sin(P[:, 1] * 700)) * np.sin(P[:, 1] * 1100 + 2 * np.sin(P[:, 0] * 500)); c = c * (1 + .05 * np.sign(r) * (np.abs(r) > .55))[:, None]; e = np.minimum(np.abs(u - np.round(u)) * .0195, np.abs(v - np.round(v)) * .0188); c = lerp(c, rgb("#7f9a68"), .45 * g(e, .0008)); return lerp(c, rgb("#5f7a50"), .8 * g(np.minimum(np.abs(y - .8655), np.abs(y - .9545)), .0011))
    def rok_(P, N, b):
        v = b["uvp"][:, 1]; Y = [p[0] for p in PR_][::-1]; ra, rb_, zc = (np.interp(P[:, 1], Y, [p[i] for p in PR_][::-1]) for i in (1, 2, 3)); th = np.arctan2(P[:, 0] / ra, (P[:, 2] - zc) / rb_) / TAU % 1; l = (th * 18 + .5) % 1; c = ramp(np.clip(v % 2, 0, 1), [(0, "#592838"), (.45, "#6e3342"), (1, "#7a3a48")]); c = c * (1 - .30 * (l > .84) + .09 * sst(l, .45, .80) * (l <= .84) - .12 * (1 - sst(l, .0, .22)) * (l <= .84))[:, None]; c = np.where((v > 1.5)[:, None], rgb("#4e1f2d"), c); return lerp(c, rgb("#4e1f2d"), .7 * g((v - .972) * .33, .0012) * (v < 1.5))
    def kaki_(P, N, b):
        x, y, z = P.T; sd = np.sign(x); a = np.arctan2((x - sd * LP) * sd, z - .002); c = KS.contoh(a * .055, y); c = lerp(c, rgb("#6f9c78"), .38 * np.exp(-(((a - .05) / .55) ** 2 + ((y - .372) / .013) ** 2)) + .25 * np.exp(-(((np.abs(a) - .55) / .12) ** 2 + ((y - .392) / .018) ** 2))); ds, pj = kulit_rata(KULIT); k = y > .4965; ks = ds * lerp(np.ones(3), A(.86, .70, .68), sst(y, .505, .560)); return np.where(k[:, None], ks, c), np.where(k[:, None], pj, 0)
    def pel_(P, N, b): u, v = b["uvp"].T; hw, hh = b["uk"]; d = np.minimum((1 - np.abs(u)) * hw, np.minimum(v, 1 - v) * hh); c = PL.contoh(u * hw, (1 - v) * hh); t = hh < .1; ed = np.where(t, np.minimum((1 - np.abs(u)) * hw, (1 - v) * hh), d); c = np.where((ed < (.0042 if t else .0028))[:, None], rgb("#c9a75a"), c); return lerp(c, rgb("#6b4f2a"), .8 * g(ed - (.0042 if t else .0028), .0007))
    def gagang_(P, N, b):
        R, c0 = b["lokal"]; q = (P - c0) @ R; y, zz = q[:, 1], q[:, 2]; k = (y + .118) / .0232; i = np.round(k); dd = np.abs(zz) / .0085 + np.abs(k - i) * .0232 / .0085; c = np.tile(rgb("#a5385f"), (len(P), 1)); c = lerp(c, rgb("#7d2446"), .8 * np.clip(g(np.abs(zz) / .0085 + np.abs(k - i) * .0232 / .0085 - 1.32, .16), 0, 1)); c = np.where((dd < 1)[:, None], rgb("#e0b957"), c); return lerp(c, rgb("#6e4a1f"), .9 * g(dd - 1, .12))
    def sarung_(P, N, b): R = rangka_pedang(); g0 = MULUT - T_SARUNG * TSU; q = (P - g0) @ R; a = np.arctan2(q[:, 0] / .8, q[:, 2] - lengkung_z(q[:, 1])); return SR.contoh(a * .019, q[:, 1])
    def rum_(P, N, b): t = np.clip((b["atas"] - P[:, 1]) / .074, 0, 1); a = np.arctan2(N[:, 0], N[:, 2]); return ramp(t, [(0, "#f2cf7a"), (.45, "#efb27e"), (1, "#d9668a")]) * (.92 + .14 * np.cos(11 * a))[:, None]
    def pita_(P, N, b): c = np.tile(rgb("#93bb7c"), (len(P), 1)); return lerp(c, rgb("#e6efcf"), .55 * g(np.sin(P[:, 1] * 900), .35))
    def tabi_(P, N, b): y, z = P[:, 1], P[:, 2]; x = (np.abs(P[:, 0]) - LP); c = np.tile(rgb("#f7f0e5"), (len(P), 1)); return lerp(c, rgb("#b8a596"), .8 * g(x + .0125, .0011) * (z > .066) * (y < .056))
    for n, f in dict(haori=haori_, kimono_atas=kimono_, kerah=kerah_, obi=lambda P, N, b: papan_catur(P), obi_belakang=lambda P, N, b: papan_catur(P, True), rok=rok_, kaki_motif=kaki_, pelindung=pel_, gagang=gagang_, sarung_putih=sarung_, rumbai_pedang=rum_, pita_hijau=pita_, tabi=tabi_).items(): cat_fungsi(n, f)

def bentuk():
    warna(); kulit(); [kepang(j, sd) for j in ("depan", "blk") for sd in (-1, 1)]; rambut_puspa(); hiasan_rambut()
    kimono("kimono_atas", "kerah", "juban", lengan=(.03, .03)); lengan_bawah(); rok_lipit(); haori(); obi(); kaki_puspa(); pembalut(); telapak("tabi"); sandal("sandal", "tali_kaki"); tangan(); katana(); tutupi()

from jurus import gerak, EFEK_SENDIRI
