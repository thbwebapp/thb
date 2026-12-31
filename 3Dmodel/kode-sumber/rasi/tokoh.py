# Rasi - tokoh berambut perak berkacamata bulat dan berjubah rasi bintang, dibuat dari gambar turnaround (depan, samping, belakang).
from alat import *; from muka import kulit_rata
NAMA = "Rasi"; VERSI = "1.0"
UKURAN = dict(tinggi=1.74, kepala=.86, kaki=1.17, badan=1.07, lengan=1.13, bahu=1.03, pinggul=.97)
EFEK = dict(utama="#7a5cf0", terang="#d6ccff", kedua="#38b8e8", percik="#a8f4ff", inti="#ffffff")
sin, cos, rad = math.sin, math.cos, math.radians
KULIT, PERAK = "#fbe8e0", "#a9afc6"

# ================================================================= kepala
def rambut_rasi():
    rambut_dasar(); rng_ = np.random.default_rng(12); rambut_belakang(1.238, 16, 80, 280, 2.0, .016)
    for i, az in enumerate(np.linspace(58, 302, 16)):                       # lapisan atas berujung lancip, tidak rata
        j = rng_.uniform(-1, 1, 3); e = (-22, -40, -30)[i % 3] + 4 * j[1]; rambut("rambut_ats", [bl(az * .9 + 18, 87, .0110), bl(az + 6, 76, .0115), bl(az + 3 * j[0], 60, .0105), bl(az, 37, .0095), bl(az, 12, .0085), bl(az + 2 * j[2], (12 + e) / 2 - 2, .0085), bl(az + 5 * j[2], e, .0090)], [.004, .013, .023, .029, .030, .022, .0006], [.002, .006, .008, .010, .009, .007, .0006], 20, bobot_=kep)
    for k, (a0, a1, x, y, w) in enumerate(((-47, -56, -.0900, 1.300, .0165), (-31, -36, -.0660, 1.329, .0195), (-14, -22, -.0360, 1.315, .0190), (2, -4, -.0040, 1.294, .0190), (17, 14, .0290, 1.330, .0195), (32, 36, .0640, 1.326, .0190), (47, 54, .0900, 1.298, .0160))):
        z = -.010 + .1215 * math.sqrt(max(0, 1 - (x / .1165) ** 2)) * math.sqrt(max(.2, 1 - ((y - 1.366) / .150) ** 2)) + .002; up = .0005 + .0030 * (k % 2)
        rambut("poni", [bl(a0 * .5, 86, .0095), bl(a0 * .75, 74, up + .0055), bl(a0 * .9, 60, up + .0055), bl(a0, 40, up + .007), bl((a0 + a1) / 2, 18, up + .006), (x * 1.02, y + .020, z + .004), (x, y, z - .001)], [.004, w * .6, w * .95, w * 1.18, w * 1.15, w * .70, .0006], [.002, .006, .008, .010, .009, .006, .0006], 20, bobot_=kep)
    rambut_samping(y=1.206, tebal=.86)
    for sd in (-1, 1):                                                      # ujung-ujung yang mencuat ke samping
        for az, el, (x, y, z), w in ((80, 40, (.172, 1.402, .004), .019), (74, 26, (.166, 1.342, .020), .018), (100, 24, (.160, 1.318, -.050), .019), (112, 34, (.158, 1.372, -.072), .019), (90, 10, (.150, 1.288, -.012), .016), (138, 28, (.118, 1.352, -.160), .019)):
            j = rng_.uniform(-1, 1, 3); p, q = bl(sd * az, el, .013), bl(sd * (az + 3), el - 16, .015); e = A(sd * x, y + .006 * j[0], z); rambut("rambut_ats", [bl(sd * az, el + 30, .008), bl(sd * az, el + 14, .013), p, q, q * .45 + e * .55 + A(0, -.012, 0), e], [.005, w * .75, w, w * .95, w * .55, .0006], [.004, .009, .011, .011, .008, .0006], 16, bobot_=kep)
    rambut("jambul", [bl(150, 86, .000), (.004, 1.512, -.016), (-.010, 1.534, -.004), (-.038, 1.541, .012), (-.066, 1.530, .024)], [.005, .0075, .0078, .0055, .0005], [.004, .0060, .0060, .0045, .0005], 15, bobot_=kep, acuan=lambda p: A(.2, 1, 0)); rambut("jambul", [bl(150, 86, .002), (.010, 1.508, -.020), (.006, 1.524, -.010), (-.014, 1.527, .006)], [.004, .006, .0055, .0005], [.004, .005, .0045, .0005], 11, bobot_=kep, acuan=lambda p: A(.2, 1, 0))
def ikat_kepala():
    n = 60; V = []; az = np.linspace(0, 360, n, endpoint=False); a_ = np.abs((az + 180) % 360 - 180); el = interp(a_, [0, 30, 60, 90, 120, 150, 180], [46, 42, 28, 12, -6, -20, -26]); of = interp(a_, [0, 28, 50, 80, 120, 146, 180], [.000, .006, .0215, .0262, .0245, .010, .000]); lb = interp(a_, [0, 40, 80, 180], [7.5, 8, 7.5, 6])
    for s, o in ((1, -.010), (1, 0), (.55, .0022), (-.55, .0022), (-1, 0), (-1, -.010)): V.append([bl(a, e + s * w, f + o) for a, e, f, w in zip(az, el, of, lb)])
    V = np.array(V).reshape(-1, 3); T = kisi(6, n, True); f = np.cross(V[T[:, 1]] - V[T[:, 0]], V[T[:, 2]] - V[T[:, 0]]); g = V[T].mean(1) - CR; T = T if (f * g)[n * 4:n * 6].sum() > 0 else T[:, ::-1]; jaring("ikat_kepala", (V, T, np.zeros((len(V), 2))), "kepala", "ikat_kepala", garis=.0011)
    for sd in (-1, 1):                                                      # helai yang menimpa ikat kepala
        for (a0, a1, a2, y, w) in ((30, 41, 49, 1.312, .0185), (134, 142, 147, 1.262, .021), (150, 158, 163, 1.256, .021)): p = bl(sd * a2, -6, .018); rambut("rambut_ats", [bl(sd * a0, 72, .012), bl(sd * (a0 + a1) / 2, 54, .023), bl(sd * a1, 34, .0275), bl(sd * a2, 12, .025), (p[0] * .5 + sin(rad(sd * a2)) * .068, (p[1] + y) / 2 + .010, p[2] * .5 - .005 + cos(rad(a2)) * .066), (sin(rad(sd * (a2 + 6))) * .136, y, -.010 + cos(rad(a2 + 6)) * .140)], [.006, w * .85, w, w * .95, w * .6, .0006], [.004, .007, .008, .008, .006, .0006], 17, bobot_=kep)
KC = [(sd * .0430, 1.2745, .1185) for sd in (-1, 1)]
def kacamata():
    R = rx(-9); r = .0250; J, K = [], []; tulang("kacamata", "kepala", (0, 1.2745, .118))
    for sd, c in zip((-1, 1), KC):
        c = A(*c); Rm = ry(sd * 13) @ R; K.append(elip_jaring(c, (r, r, .0036), Rm, 8, 22)); a = np.linspace(0, TAU, 28, endpoint=False); J.append(pipa([c + Rm @ A(cos(t) * r, sin(t) * r, 0) for t in a], .0017, m=6, acuan=lambda p, Rm=Rm: Rm[:, 2], tutup=True))
        e = c + Rm @ A(sd * r, .006, 0); J.append(pipa([e, e + A(sd * .008, .004, -.010), (sd * .094, 1.300, .066), (sd * .1035, 1.311, .010), (sd * .1055, 1.309, -.022)], .0014, 14, 6)); J.append(elip_jaring(e, (.0030, .0036, .0026), None, 5, 7))
    a, b = (A(*c) + ry(s * 13) @ R @ A(-s * r, .007, 0) for s, c in zip((-1, 1), KC)); J.append(pipa([a, a * .6 + b * .4 + A(0, .0050, .0050), a * .4 + b * .6 + A(0, .0050, .0050), b], .0016, 10, 6)); jaring("kaca", gabung(*K), "kacamata", "kaca", garis=0); jaring("bingkai", gabung(*J), lambda V: campur(kep(V), satu(len(V), "kacamata"), sst(V[:, 2], .0, .095)), "emas", garis=.0006)

# ================================================================= jubah
YH = lambda th: np.interp(np.abs(th), [0, .55, .95, 1.6, 2.4, 3.15], [.292, .288, .300, .345, .372, .380])
def sudut(P): return np.arctan2(P[..., 0], P[..., 2] + .004)
def hem_j(P): return YH(sudut(P))
def xb(y): return np.interp(y, [.285, .40, .55, .70, .84, .91, 1.05, 1.12], [.205, .182, .160, .142, .116, .104, .090, .076])           # setengah lebar bukaan depan
def lk(y): return np.interp(y, [.895, .95, 1.02, 1.086, 1.0885], [0, .024, .050, .070, 0])                                              # lebar kelepak
def d_buka(P): return mx(np.abs(P[..., 0]) - xb(P[..., 1]), -P[..., 2])
def d_belah(P): return mx(np.abs(P[..., 0]) - np.interp(P[..., 1], [.37, .60], [.024, -.002]), P[..., 2], P[..., 1] - .600)            # belahan punggung
prJ = [(1.175, .052, .062, -.014), (1.14, .094, .086, -.010), (1.10, .124, .104, -.004), (1.04, .132, .114, .004), (.97, .126, .110, .006), (.90, .124, .108, .006), (.80, .140, .122, .002), (.70, .164, .146, 0), (.60, .190, .172, -.002), (.45, .232, .214, -.006), (.28, .280, .264, -.010), (.20, .300, .284, -.012)]
LJ = .340
bdJ = kerucut([(y, a + .016, b + .016, z) for y, a, b, z in prJ]).atau(dada_(False, .016), .02).atau(kapsul((0, 1.120, -.006), (-.110, 1.092, -.004), .060), .03).atau(kapsul((0, 1.120, -.006), (.110, 1.092, -.004), .060), .03)
lgJ = lambda sd: lengan_bentuk(sd, LJ + .06, .0595, .0610, .022)
def gel(P): th = sudut(P); y = P[..., 1]; return .0075 * sst(-y, -.78, -.40) * (np.sin(7 * th + 1.1) + .45 * np.sin(12 * th)) * (np.abs(P[..., 0]) < .34)
f0J = bdJ.atau(lgJ(1), .015).atau(lgJ(-1), .015)
JB = Bentuk(lambda P: f0J(P) - gel(P) - .0040 * sst(lk(P[..., 1]) - (np.abs(P[..., 0]) - xb(P[..., 1])), 0, .004) * (P[..., 2] > .02) * sst(P[..., 1], .895, .915), f0J.lo - .012, f0J.hi + .012)
def s_lengan(P, n): return (P - SENDI[n][0]) @ ARAH[n]
def jr_lengan(P, n): return np.linalg.norm(np.cross(P - SENDI[n][0], ARAH[n]), axis=-1)
def jubah():
    pt = [d_buka, lambda P: P[..., 1] - hem_j(P), d_belah, lambda P: mx(np.hypot(P[..., 0] / 1.1, P[..., 2] + .012) - .066, 1.09 - P[..., 1]), lambda P: 1.150 + .022 * sst(-P[..., 2], -.02, .05) + .10 * sst(np.abs(P[..., 0]), .072, .095) - P[..., 1]] + [lambda P, n=n: mx(LJ - s_lengan(P, n), jr_lengan(P, n) - .092) for n, sd in SISI]
    r = kain_tipis("jubah", JB, pt, lambda V: w_jubah(V, lgJ, bdJ), "jubah", "dalam_jubah"); buang_ketiak(r[1], .104); sembunyikan(JB, d_buka, ("kaos",))
def kerah_tegak():
    a0 = math.pi - .56
    def f(u, v): e = 1e-3; n = lambda u, v: nrm(np.cross(titik(u, v + e) - titik(u, v - e), titik(u + e, v) - titik(u - e, v))); return titik(u, v), n(u, v) * (1 if n(0, .5)[2] < 0 else -1)
    def titik(u, v):
        t = math.pi + u * a0; k = abs(u); dp = sst(k, .62, 1.0); c = .5 + .5 * cos(t); rx_, rz_ = .079 + .010 * v, .078 + .006 * v; rx_ += v * .024; rz_ += v * .028; y = 1.138 - .022 * c ** 2 + max(v, 0) * (.086 + .012 * dp - .022 * sst(k, .86, 1)); return A(rx_ * sin(t) + np.sign(sin(t)) * .058 * dp * max(v, 0) ** 1.2, y, -.010 + rz_ * cos(t) - .026 * dp * v)
    w = lambda V: campur(satu(len(V), "badan"), satu(len(V), "kepala"), .30 * sst(V[:, 1], 1.15, 1.23)); papan("kerah_jubah", f, 45, 9, .0062, w, "kerah_jubah", 55, garis=.0016, uk=(.24, .10))
    for sd in (-1, 1): p, n = f(sd * .86, .52); n = nrm(n); jaring("kancing", gabung(elip_jaring(p + n * .0040, (.0068, .0068, .0024), bingkai(n), 6, 12)), w, "perak", garis=.0008)

# ================================================================= syal
def keluarkan(p, f, g, n=40):
    p = A(*p); E_ = np.eye(3) * 1e-3
    for _ in range(n):
        d = g - float(f(p[None])[0])
        if d <= 1e-4: break
        G = nrm(np.array([float(f((p + e)[None])[0] - f((p - e)[None])[0]) for e in E_])); p = p + G * min(d, .006)
    return p
def syal_rasi():
    J = []; a = np.linspace(0, TAU, 56, endpoint=False)
    for q, (dy, dr, r, fs) in enumerate(((0, 0, .0215, 0), (-.022, .009, .0195, .5))):
        P_ = np.array([keluarkan((sin(t) * (.112 + dr), 1.158 + dy - .040 * sst(cos(t), .1, 1) * (1 + .35 * q) + .006 * sin(t + fs), -.008 + cos(t) * (.106 + dr)), JB, .012) for t in a])
        for _ in range(2): P_ = (np.roll(P_, 1, 0) + P_ * 2 + np.roll(P_, -1, 0)) / 4
        J.append(pipa(P_, r * (1 + .09 * np.sin(5 * a + q) + .06 * np.sin(9 * a)), m=11, acuan=lambda p: A(p[0] * 1.5, .06, p[2] * 1.5), tutup=True, pipih=.54))
    G = gabung(*J); jaring("syal", G, lambda V: campur(w_batang(V), satu(len(V), "kepala"), .10 * sst(V[:, 1], 1.13, 1.19)), "syal", garis=.0015, uv2=np.stack([G[2][:, 0] + 10, G[2][:, 1]], 1))
    for nm, q, lb, t_, ix, ks, ac in (("syal_panjang", [(-.070, 1.150, -.098), (-.112, 1.128, -.128), (-.160, 1.030, -.172), (-.222, .935, -.214), (-.296, .850, -.250), (-.360, .765, -.276), (-.398, .672, -.290)], [.018, .029, .033, .035, .040, .046, .050], .0050, (3, 11, 18, 27), (22, 18, 15), A(-.62, .55, -.55)), ("syal_pendek", [(-.052, 1.145, -.112), (-.066, 1.100, -.146), (-.090, 1.000, -.172), (-.110, .900, -.196), (-.118, .800, -.222)], [.016, .026, .030, .032, .036], .0050, (3, 13, 27), (26, 20), A(-.25, .20, -1))):
        n = 28; P_ = kurva(q, n); ib = "badan"; sb = []
        for i in range(len(ix) - 1): a_, b_ = P_[ix[i]], P_[ix[i + 1]]; ib = tulang(f"{nm}_{i + 1}", ib, a_, b_ - a_, ks[i], 3.2, .55, 58 - 6 * i, batas=("badan", -.015, -1) if i == 0 else None); TK.KAKU.add(ib); sb.append(ib)
        def ws(V, P_=P_, sb=sb, ix=ix):
            k = np.argmin(np.linalg.norm(V[:, None] - P_[None], axis=2), 1).astype(float); W = satu(len(V), "badan")
            for i, b in enumerate(sb): W = campur(W, satu(len(V), b), sst(k, ix[i] - 2.5, ix[i] + 2.5))
            return W
        # kain pipih dengan ujung berlekuk V
        s = nrm(ac); m = 9; u = np.linspace(-1, 1, m); W_ = np.interp(np.linspace(0, 1, n), np.linspace(0, 1, len(lb)), lb); tg, sm, o = rangka(P_, s); V = []; UV = []
        for sg in (1, -1):
            for i in range(n):
                for x in u: g = max(0, i - (n - 5)) / 4; V.append(P_[i] + sm[i] * x * W_[i] + tg[i] * (g * (.030 * (abs(x) - .35) + .012 * x)) + o[i] * (sg * t_ / 2 * (1 - .75 * abs(x) ** 4) + .0055 * sin(x * 2.4 + i * .45))); UV.append((x, i / (n - 1)))
        V = np.array(V); T = kisi(n, m); N0 = n * m; f = np.cross(V[T[:, 1]] - V[T[:, 0]], V[T[:, 2]] - V[T[:, 0]]); T = T if (f * o[np.minimum(T[:, 0] // m, n - 1)]).sum() > 0 else T[:, ::-1]; E1 = np.concatenate([T[:, [0, 1]], T[:, [1, 2]], T[:, [2, 0]]]); q_ = np.sort(E1, 1); _, iv, ct = np.unique(q_, axis=0, return_inverse=True, return_counts=True); e = E1[ct[iv.ravel()] == 1]
        T = np.concatenate([T, T[:, ::-1] + N0, np.stack([e[:, 1], e[:, 0], e[:, 0] + N0], 1), np.stack([e[:, 1], e[:, 0] + N0, e[:, 1] + N0], 1)]); jaring("syal_ekor", (V, T, np.zeros((len(V), 2))), ws, "syal", 70, garis=.0014, uv2=np.array(UV))

# ================================================================= atasan, kalung, celana, sabuk
WP = lambda V: w_batang(V, .815, .955)
def kaku(p): return lambda V: WP(np.tile(A(*p), (len(V), 1)))
def kaos():
    atasan("kaos", perempuan=False, longgar=.0015, lengan=0, leher="tegak", y_bawah=.900); B_ = TK.B[-1]; B_["nama"] = "kaos"; f = dada_(False, .0015); V, T, u = cincin(f, [.914, .914, .911, .899, .896, .896], [-.008, .0012, .0026, .0026, .0012, -.008], 60); jaring("kaos_lis", (V, T, u), WP, "kaos_lis", 60, garis=.0012)
    padat("perut", kerucut([(.955, .102, .087, .011), (.925, .107, .092, .0105), (.900, .1105, .0955, .010), (.886, .1105, .0955, .009), (.868, .104, .087, .008), (.83, .102, .085, .007)]).dan(medan(lambda P: mx(P[..., 1] - .930, .842 - P[..., 1]), (-1, .84, -1), (1, .93, 1))), .0042, 1500, WP, "perut", maks=.022, garis=.0010)
def kalung():
    d = dada_(False, .0015); lh = d.atau(kapsul((0, 1.12, -.006), (0, 1.190, -.010), .058, .054), .02); zf = lambda x, y, g=.0030: A(x, y, permukaan_z(lh, x, y) + g); K = zf(0, 1.046, .0065); J = []; ab = lambda p: A(0, 0, 1)
    for sd in (-1, 1): J.append(kepang_tali(kurva([zf(sd * .050, 1.150), zf(sd * .036, 1.112), zf(sd * .016, 1.072), K + A(sd * .002, .006, 0)], 18), .0022, ab, 150, 4))
    jaring("tali_kalung", gabung(*J), "badan", "perak", garis=.0008, rapat=.6); jaring("simpul_kalung", gabung(*[elip_jaring(K + A(0, h, 0), (r, .0052, r * .85), None, 6, 10) for h, r in ((.0060, .0070), (0, .0086), (-.0060, .0070))]), "badan", "perak", garis=.0008)
    t = tulang("kalung", "badan", K + A(0, -.008, .002), (0, -.10, 0), 26, 3.0, 1.0, 40, batas=("badan", .0, 1)); J = []
    for x, y1 in ((-.0052, .958), (.0070, .950)): e = zf(x * 1.3, y1, .0060); J += [kepang_tali(kurva([K + A(x * .5, -.008, 0), (K + e) / 2 + A(x * .2, 0, .004), e], 14), .0018, ab, 150, 4), putar_jaring([(0, .006), (.0030, .005), (.0032, -.008), (0, -.010)], e, 8)]
    jaring("tali_kalung", gabung(*J), t, "perak", garis=.0007, rapat=.6)
def bentuk_celana():
    b = kerucut([(.665, .090, .064, -.002), (.70, .118, .098, .000), (.76, .128, .111, .003), (.82, .1215, .1045, .006), (.86, .1180, .1015, .008), (.895, .1180, .1015, .009)])
    for n, sd in SISI: X = titik_kaki(sd); b = b.atau(kapsul(X(-.001, .73, 0), X(.002, .54, .003), .0730, .0675).atau(kapsul(X(.002, .54, .003), X(.003, .385, .006), .0675, .0600), .03).atau(kapsul(X(.003, .385, .006), X(.003, .262, -.002), .0600, .0650), .03).atau(kapsul(X(.003, .262, -.002), X(.001, .205, -.004), .0650, .0500), .02), .022)
    kr = lambda P: .0040 * np.exp(-((P[..., 1] - .245) / .035) ** 2) * np.sin(130 * P[..., 1] + 3 * np.sin(6 * P[..., 0] * 9 + P[..., 2] * 30)) + .0022 * np.exp(-((P[..., 1] - .400) / .04) ** 2) * np.sin(95 * P[..., 1] + 40 * P[..., 2]); c = b; return Bentuk(lambda P: c(P) - kr(P), c.lo - .005, c.hi + .005)
CL = bentuk_celana()
def permukaan(t, y, g=0.0, f=None): d = A(sin(t), 0, cos(t)); return A(0, y, 0) + d * (cari_luar(f or CL, A(0, y, 0), d) + g)
Y2 = lambda t: .800 + .030 * sin(t - .15)
def celana_kargo():
    b = CL.dan(medan(lambda P: mx(.186 - P[..., 1], P[..., 1] - (.876 - .020 * np.clip(1 - np.abs(P[..., 0]) / .020, 0, 1) * (P[..., 2] > 0))), (-1, .186, -1), (1, .88, 1)))
    for n, sd in SISI: b = b.kurang(kapsul(titik_kaki(sd)(0, .150, -.004), titik_kaki(sd)(0, .197, -.004), .046, .040))
    V, T, N = sdf(b, .0048, 6400, .023); W = np.where((V[:, 0] <= 0)[:, None], w_kaki(V, -1), w_kaki(V, 1)); W = campur(satu(len(V), "pinggul"), W, np.where(V[:, 1] > .62, sst(np.abs(V[:, 0]), 0, .03), 1)); W = campur(W, WP(V), sst(V[:, 1], .78, .81)); bagian("celana", V, T, N, rapikan(W, T, 6), "celana", rapat=1.1)
    for n, sd in SISI:                                                      # saku kargo
        c = A(sd * (LP + .004), 0, .004)
        def fk(u, v, sd=sd, c=c): a = sd * (rad(62) + u * rad(33)); y = .582 - .128 * v; r = .0690 - .006 * v + .0100 * (1 - .55 * abs(u) ** 3) * (1 - .45 * abs(2 * v - 1) ** 4); n_ = A(sin(a), 0, cos(a)); return c + A(0, y, 0) + n_ * r, n_
        def fl(u, v, sd=sd, c=c): a = sd * (rad(62) + u * rad(35)); y = .590 - (.036 + .010 * (1 - abs(u))) * v; r = .0805 + .0015 * v; n_ = A(sin(a), 0, cos(a)); return c + A(0, y, 0) + n_ * r, n_
        w = lambda V, sd=sd: w_kaki(V, sd); papan("saku", fk, 13, 11, .010, w, "saku", 60, uk=(.042, .128)); papan("tutup_saku", fl, 11, 4, .0055, w, "tutup_saku", 50, uk=(.044, .040)); p, q = fl(0, .72); jaring("kancing", elip_jaring(p + q * .0035, (.0048, .0048, .0022), bingkai(q), 5, 9), w, "perak", garis=.0007)
def pita_lingkar(nama, yf, lebar, g, tebal, warna, nt=64, w=None):
    """sabuk mengelilingi celana pada tinggi yf(sudut)"""
    th = np.linspace(0, TAU, nt, endpoint=False); V = np.array([[permukaan(t, yf(t) + dy, g + o) for t in th] for dy, o in ((lebar / 2, -.010), (lebar / 2, tebal * .7), (lebar / 2 - .003, tebal), (-lebar / 2 + .003, tebal), (-lebar / 2, tebal * .7), (-lebar / 2, -.010))]).reshape(-1, 3); T = kisi(6, nt, True); jaring(nama, (V, pal(V - V.mean(0), T), np.zeros((len(V), 2))), w or WP, warna, 60, garis=.0013, uv2=np.stack([np.tile(th, 6), np.repeat([1, 1, .8, -.8, -1, -1], nt)], 1))
def gesper_(p, R, a, b, r=.0030, m=6): return pipa([p + R @ A(*q, 0) for q in ((-a, -b), (0, -b), (a, -b), (a, 0), (a, b), (0, b), (-a, b), (-a, 0))], r, m=m, acuan=lambda _: R[:, 2], tutup=True, halus=False)
def sabuk_sabuk():
    pita_lingkar("sabuk", lambda t: .838, .040, .0005, .0058, "sabuk"); pita_lingkar("sabuk_miring", Y2, .030, .0025, .0052, "sabuk", w="pinggul"); p = permukaan(0, .838, .0085); R = np.eye(3); wp = kaku(p)
    jaring("gesper", gabung(gesper_(p, R, .0235, .0225, .0040), pipa([p + A(-.0235, 0, .0010), p + A(.004, 0, .0050)], .0024, 3, 6, halus=False)), wp, "perak", 50, garis=.0009); padat("pelat", kotak(p + A(0, 0, -.0010), (.0200, .0188, .0020), .0015), .0022, 200, wp, "pelat", garis=0)
    for t in (-.62, .62, 1.7, -1.7, math.pi): q = permukaan(t, .838, .0085); n_ = A(sin(t), 0, cos(t)); padat("tali_celana", kotak(q, (.0060, .0255, .0024), .002, (0, math.degrees(t), 0)), .0022, 260, kaku(q), "celana_gelap", garis=.0009)
    # sabuk miring: gesper dan juntaian di pinggul kanan
    t0 = -.70; q = permukaan(t0, Y2(t0), .0095); Rb = ry(math.degrees(t0)); jaring("gesper", gabung(gesper_(q, Rb, .0170, .0185, .0028), gesper_(permukaan(t0 + .20, Y2(t0 + .20), .0088), ry(math.degrees(t0 + .20)), .0040, .0175, .0022)), "pinggul", "perak", 50, garis=.0008)
    p0 = q + A(0, -.010, .002); t = tulang("juntai_sabuk", "pinggul", p0, (0, -.17, .004), 24, 3.0, 1.0, 55, batas=("pinggul", .0, 1)); P_ = [p0, p0 + A(0, -.05, .006), p0 + A(-.002, -.11, .010), p0 + A(-.004, -.165, .010)]; o = Rb[:, 2]; w = lambda V, p0=p0: campur(satu(len(V), "pinggul"), satu(len(V), t), sst(-V[:, 1], -p0[1] - .004, -p0[1] + .016)); jaring("juntai", helai(P_, [.0125] * 4, [.0030] * 4, lambda p: o, 9, 6, 1.0), w, "sabuk", 60, garis=.0012); e = A(*P_[-1]); padat("ujung_sabuk", kotak(e + A(0, .002, 0), (.0132, .0085, .0040), .002, (0, math.degrees(t0), 0)), .0022, 260, t, "perak_muda", garis=.0009)
    # cincin dan rantai kecil di kanan, liontin kompas berumbai di kiri
    def cin(c, r, R, w_=.0022): return pipa([c + R @ A(cos(a) * r, sin(a) * r, 0) for a in np.linspace(0, TAU, 16, endpoint=False)], w_, m=6, acuan=lambda _: R[:, 2], tutup=True)
    ta = -.98; qa = permukaan(ta, .806, .0120); Ra = ry(math.degrees(ta)); jaring("cincin", gabung(cin(qa, .0095, Ra), cin(qa + A(0, -.015, .001), .0062, Ra @ ry(80), .0018)), "pinggul", "perak", garis=.0008)
    tb = .60; qb = permukaan(tb, .790, .0120); Rb = ry(math.degrees(tb)); padat("tali_celana", kotak(permukaan(tb, .815, .0100), (.0068, .0240, .0022), .002, (0, math.degrees(tb), 0)), .0022, 260, "pinggul", "celana_gelap", garis=.0009)
    jm = tulang("jimat", "pinggul", qb, (0, -.12, .004), 22, 2.8, 1.0, 60, batas=("pinggul", .0, 1)); c = qb + A(0, -.050, .006); J = [cin(qb, .0110, Rb, .0024)] + [cin(qb + A(0, -.0145 - .0068 * i, .001 + .001 * i), .0034, Rb @ ry(90 * (i % 2)), .0013) for i in range(3)] + [cin(c, .0170, Rb, .0024), cin(c, .0100, Rb, .0016), elip_jaring(c, (.0046, .0046, .0030), Rb, 5, 8)]
    for i in range(8): a = TAU * i / 8; r0, r1 = .0046, (.0245 if i % 2 == 0 else .0170); J.append(pipa([c + Rb @ A(cos(a) * r0, sin(a) * r0, 0), c + Rb @ A(cos(a) * r1, sin(a) * r1, 0)], .0014 if i % 2 else .0019, 3, 5, halus=False))
    J += [elip_jaring(c + A(0, -.029 - .0075 * i, 0), (.0034, .0034, .0034), None, 5, 7) for i in range(2)]; jaring("jimat", gabung(*J), jm, "perak", 50, garis=.0008); e = c + A(0, -.044, 0); jaring("rumbai", gabung(elip_jaring(e, (.0056, .0056, .0056), None, 6, 9), putar_jaring([(0, -.002), (.0050, -.004), (.0060, -.012), (.0095, -.060), (0, -.058)], e, 12)), jm, "rumbai", 55, garis=.0010)

# ================================================================= bot
def bot():
    sepatu(.176, "bot", "sol", None, longgar=.006)
    for n, sd in SISI:
        X = titik_kaki(sd); g = .006; y0 = .024; w = lambda V, sd=sd: w_kaki(V, sd)
        f = kapsul(X(0, .14, -.004), X(0, .080, -.010), .0290 + g, .0300 + g).atau(elips(X(0, y0 + .028, -.030), (.0300 + g, .032, .036)), .02).atau(elips(X(0, y0 + .026, .025), (.0330 + g, .030, .062), (12, 0, 0)), .03).atau(elips(X(.001, y0 + .018, .070), (.0390 + g, .0230, .040)), .025).atau(kapsul(X(0, .12, -.004), X(.002, .206, -.006), .0300 + g, .0393 + g), .025)
        def tali(yf, lb, z0=-.004, tb=.0055, nt=34, f=f, sd=sd):
            th = np.linspace(0, TAU, nt, endpoint=False); V = []
            for dy, o in ((lb / 2, -.008), (lb / 2, tb * .7), (lb / 2 - .003, tb), (-lb / 2 + .003, tb), (-lb / 2, tb * .7), (-lb / 2, -.008)):
                for t in th: c = A(sd * LP, yf(t) + dy, z0); d = A(sin(t), 0, cos(t)); V.append(c + d * (cari_luar(f, c, d) + o))
            V = np.array(V); T = kisi(6, nt, True); return V, pal(V - V.mean(0), T), np.zeros((len(V), 2))
        jaring("tali_bot", tali(lambda t: .152, .021), w, "perak_muda", 60, garis=.0011); jaring("tali_bot", tali(lambda t: .094 - .010 * cos(t), .017, z0=-.006), w, "perak_muda", 60, garis=.0011)
        q = A(sd * LP, .152, -.004); d = A(sd * sin(1.0), 0, cos(1.0)); p = q + d * (cari_luar(f, q, d) + .0070); jaring("gesper", gesper_(p, ry(sd * 57.3), .0085, .0115, .0020), w, "perak", 50, garis=.0007)

# ================================================================= warna
def garis_putih(x0, x1, y0, y1, ppm, gb):
    K = Kanvas(x0, x1, y0, y1, ppm); K.dasar([(y1, "#000000"), (y0, "#000000")]); gb(K); return K.beku()
def bintang_(K, x, y, r, w="#ffffff"): K.garis([(x - r, y), (x, y), (x + r, y)], [.0002, r * .32, .0002], w, 1, False); K.garis([(x, y - r), (x, y), (x, y + r)], [.0002, r * .32, .0002], w, 1, False)
def lingkar(K, x, y, r, t=.0013, a0=0, a1=TAU, a=1.0): K.garis([(x + cos(b) * r, y + sin(b) * r) for b in np.linspace(a0, a1, 40)], t, "#ffffff", a, False)
def rasi(K, P, E_, r=.0042):
    for i, j in E_: K.garis([P[i], P[j]], .0012, "#ffffff", .85, False)
    for k, (x, y) in enumerate(P): K.bidang([(x + cos(b) * r * (1.25 if k % 3 == 0 else .9), y + sin(b) * r * (1.25 if k % 3 == 0 else .9)) for b in np.linspace(0, TAU, 14, endpoint=False)], "#ffffff", 1, False)
def ukel(K, x, y, s, r=.030, putaran=1.6, a0=0): t = np.linspace(0, TAU * putaran, 50); K.garis([(x + s * r * (1 - q / t[-1] * .85) * cos(q + a0), y + r * (1 - q / t[-1] * .85) * sin(q + a0)) for q in t], .0014, "#ffffff", .9, False)
def pola_hem(K):
    """u = sudut * .27 m (0 = depan, +-.85 = punggung), y = tinggi"""
    for s in (-1, 1):
        X = lambda *P: [(s * x, y) for x, y in P]
        # medali dan sulur di sudut depan
        cx, cy = s * .305, .352; lingkar(K, cx, cy, .036, .0018); lingkar(K, cx, cy, .029); lingkar(K, cx, cy, .012); [K.garis([(cx + cos(b) * .012, cy + sin(b) * .012), (cx + cos(b) * .029, cy + sin(b) * .029)], .0013, "#ffffff", .9, False) for b in np.arange(8) * TAU / 8]
        ukel(K, s * .372, .366, s, .022, 1.5, 2.6); ukel(K, s * .298, .420, s, .024, 1.5, -1.2); ukel(K, s * .345, .432, s, .015, 1.3, 1.0); lingkar(K, s * .286, .462, .010); lingkar(K, s * .400, .352, .008)
        for P in (X((.262, .400), (.268, .430), (.262, .470), (.270, .500)), X((.336, .330), (.380, .326), (.430, .334), (.470, .330)), X((.392, .386), (.420, .392), (.446, .380))): K.garis(P, [.0002, .0016, .0016, .0002], "#ffffff", .9)
        # rasi bintang di sisi dan punggung
        rasi(K, X((.345, .520), (.372, .492), (.408, .470), (.452, .478), (.470, .512), (.440, .548), (.500, .566)), ((0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (4, 6))); rasi(K, X((.520, .430), (.556, .462), (.598, .444), (.632, .478), (.676, .470), (.600, .404)), ((0, 1), (1, 2), (2, 3), (3, 4), (2, 5))); rasi(K, X((.700, .520), (.735, .548), (.770, .516), (.752, .480), (.715, .444), (.765, .428)), ((0, 1), (1, 2), (2, 3), (3, 0), (3, 4), (4, 5))); rasi(K, X((.560, .530), (.602, .552), (.640, .530)), ((0, 1), (1, 2)))
        for x, y, r in ((.52, .505, .010), (.66, .420, .009), (.585, .492, .006), (.80, .470, .008), (.43, .430, .007), (.705, .482, .006), (.36, .570, .007), (.80, .560, .006)): bintang_(K, s * x, y, r)
    g = np.random.default_rng(5)
    for _ in range(240): x, y = g.uniform(-.85, .85), .33 + abs(g.normal()) * .07; K.bidang([(x + cos(b) * .0011, y + sin(b) * .0011) for b in np.linspace(0, TAU, 6, endpoint=False)], "#ffffff", g.uniform(.3, .8), False)
def lipat_(K, L):
    for P, w in L: K.garis(P, [0, w, w * .8, 0], "#ffffff", .75, blur=.0016); K.garis(P, [0, w * .35, w * .25, 0], "#ffffff", .8, blur=.0004)
def lip_depan(K):
    for s in (-1, 1): lipat_(K, [([(s * .140, 1.030), (s * .128, .985), (s * .122, .930)], .006), ([(s * .128, .900), (s * .150, .800), (s * .178, .660), (s * .190, .540)], .018), ([(s * .150, .860), (s * .180, .760), (s * .215, .640)], .014), ([(s * .118, .870), (s * .140, .760), (s * .160, .640)], .010), ([(s * .225, .600), (s * .245, .480), (s * .262, .380)], .014)])
def lip_belakang(K):
    lipat_(K, [([(-.060, 1.080), (-.078, .990), (-.066, .900)], .020), ([(.066, 1.070), (.082, .985), (.070, .890)], .018), ([(-.112, 1.030), (-.100, .960), (-.112, .880)], .016), ([(.114, 1.040), (.100, .950), (.108, .870)], .018), ([(-.030, .880), (-.052, .780), (-.060, .640), (-.075, .520)], .020), ([(.040, .890), (.056, .770), (.082, .620), (.090, .500)], .022), ([(-.100, .880), (-.122, .760), (-.160, .600), (-.180, .470)], .022), ([(.104, .860), (.140, .730), (.165, .580)], .020), ([(.012, .840), (.018, .760), (.012, .660)], .010), ([(-.190, .680), (-.225, .540), (-.240, .420)], .016), ([(.180, .700), (.215, .560), (.235, .430)], .016)])
def pola_manset(K):
    """u = sudut keliling lengan * .058 (0 = sisi luar), y = jarak dari bahu"""
    for y, t in ((.262, .0016), (.2675, .0010), (.3255, .0010), (.331, .0016)): K.garis([(-.19, y), (0, y), (.19, y)], t, "#ffffff", 1, False)
    lingkar(K, 0, .2965, .030, .0020); lingkar(K, 0, .2965, .025); lingkar(K, 0, .2965, .0085)
    for b in np.arange(6) * TAU / 6: d = A(cos(b), sin(b)); c = A(0, .2965); K.garis([c + d * .004, c + d * .0225], .0014, "#ffffff", 1, False); [K.garis([c + d * .014, c + d * .014 + .0070 * A(cos(b + e), sin(b + e))], .0011, "#ffffff", 1, False) for e in (.8, -.8)]
    for s in (-1, 1):
        ukel(K, s * .062, .2965, s, .017, 1.5, 0); ukel(K, s * .112, .2965, -s, .017, 1.5, 0); K.garis([(s * .034, .284), (s * .050, .274), (s * .086, .276), (s * .130, .284)], [.0002, .0014, .0014, .0002], "#ffffff", .9); K.garis([(s * .034, .309), (s * .050, .319), (s * .086, .317), (s * .130, .309)], [.0002, .0014, .0014, .0002], "#ffffff", .9); bintang_(K, s * .152, .2965, .013); bintang_(K, s * .087, .2965, .009)
    K.garis([(-.004, .262), (-.012, .244), (-.002, .222), (-.008, .206)], [.0016, .0016, .0012, .0002], "#ffffff", .9); K.garis([(.006, .262), (.016, .250), (.014, .234)], [.0014, .0014, .0002], "#ffffff", .9)
def warna():
    lukis.acak(31); wajah(kulit=KULIT, iris="#36a6c8", iris_bawah="#b6f1fb", mata="tajam", bentuk=(.0850, 2.45, .76, 1.2055), pola="bintang", sorot="bulat", alis="#8d86ad", alis_gaya="lurus", alis_tebal=.80, alis_miring=.08, hidung="mancung", mulut="senyum", rona_pipi=.12, garis_mata="#2b2a40", tinggi_mata=1.02)
    warna_rambut("#d6d3e9", ujung="#b3abd4", y_ujung=1.275, lembut=.045, kilau="#f1eefb", sorot="#e4e1f1")
    cat_polos(ikat_kepala="#2a2a42", kaca="#1d1c24", emas="#c9a45e", perak="#b9bccb", perak_muda="#c6c8d2", dalam_jubah="#5f4383", saku="#33333c", tutup_saku="#3a3a44", celana_gelap="#2c2c35", pelat="#5d606d", kaos_lis="#24242c", sabuk="#25252b", sol="#b2b4c0", rumbai="#8f7cc4", kerah_jubah="#383a48")
    bahan("kilap", "emas", "perak", "pelat"); bahan("licin", "kaca", "bot", "sabuk"); rona_tegak("dalam_jubah", .30, (1.18, 1.14, 1.20), 1.05, (.86, .84, .90)); rona("rumbai", lambda V, N: np.tile((.90 + .16 * np.cos(9 * np.arctan2(N[:, 0], N[:, 2])))[:, None], (1, 3))); rona("ikat_kepala", lambda V, N: np.tile((1 + .22 * N[:, 1])[:, None], (1, 3)))
    g = garis_tipis; TU = rgb("#14141f"); PR = rgb(PERAK); KH = garis_putih(-.86, .86, .26, .64, 1500, pola_hem); KL = [garis_putih(-.34, .34, .26, 1.18, 700, p) for p in (lip_depan, lip_belakang)]; KM = garis_putih(-.19, .19, .18, .36, 2600, pola_manset)
    def kacaf(P, N, b): x, y = P[:, 0], P[:, 1]; k = np.abs(np.abs(x) - .043); c = lerp(np.tile(rgb("#17161d"), (len(P), 1)), rgb("#56525f"), sst(-y, -1.294, -1.254) * .85); s = (np.abs(x) - .043) * 1.0 + (y - 1.2745) * .9; return lerp(c, rgb("#a9a6b8"), .55 * np.clip(1 - np.abs(s - .013) / .0040, 0, 1) + .35 * np.clip(1 - np.abs(s - .0055) / .0018, 0, 1))
    def lengan_uv(P, n): q = P - SENDI[n][0]; s = q @ ARAH[n]; a = np.arctan2(q[:, 2], q @ NORM[n]); return s, a
    def jubah_(P, N, b):
        x, y, z = P.T; th = sudut(P); c = ramp(np.clip((y - .28) / .87, 0, 1), [(0, "#3b3d50"), (.35, "#3d3f4f"), (.75, "#434553"), (1, "#494b58")]); sL, aL = lengan_uv(P, "kiri"); sR, aR = lengan_uv(P, "kanan"); kiri = x > 0; s = np.where(kiri, sL, sR); a = np.where(kiri, aL, aR); jr = np.where(kiri, jr_lengan(P, "kiri"), jr_lengan(P, "kanan")); ln = (s > .10) & (jr < .085) & (np.abs(x) > .135 + .0 * y)
        bw = ~ln; lp = np.sin(7 * th + 1.1) + .45 * np.sin(12 * th); u = sst(-y, -.86, -.50) * bw; c = c * (1 + u * (.13 * lp - .04))[:, None]                                 # lipatan kain besar
        c = lerp(c, TU, .34 * np.clip(-lp - .55, 0, 1) * u); fl = np.sin(38 * s + 2.2 * np.sin(a + .8) * 2) * np.exp(-((s - .20) / .07) ** 2); c = np.where(ln[:, None], c * (1 + .13 * fl)[:, None], c); c = np.where(ln[:, None], lerp(c, TU, .35 * np.clip(fl - .55, 0, 1) * 1.6), c)
        lp2 = np.where(z > 0, KL[0].contoh(x, y)[:, 0], KL[1].contoh(-x, y)[:, 0]) * bw; c = lerp(c, rgb("#20212e"), .62 * np.clip(lp2, 0, 1)); hl = np.where(z > 0, KL[0].contoh(x - .012, y)[:, 0], KL[1].contoh(-x - .012, y)[:, 0]) * bw; c = c * (1 + .16 * np.clip(hl - lp2, 0, 1))[:, None]
        q = np.abs(x) - xb(y); lw = lk(y); m = (q < lw) & (z > .02) & (y > .895) & bw; ung = ramp(sst(y, .90, 1.09), [(0, "#443163"), (1, "#694e88")]); c = np.where(m[:, None], ung, c); tp = np.minimum(np.abs(q - lw), np.where(y > 1.08, np.abs(1.0875 - y) * .9, 9)); c = np.where(((tp < .0062) & (q < lw + .0062) & (z > .02) & (y > .90) & bw & (y < 1.094))[:, None], rgb("#262632"), c); c = lerp(c, TU, .9 * g(q - lw - .0062, .0009) * (z > .02) * (y > .90) * (y < 1.09) * bw)
        c = lerp(c, TU, .85 * g(x, .0009) * (z < 0) * (y > .60) * (y < 1.14) * bw); c = lerp(c, TU, .75 * g(s - .012 - .010 * np.cos(a), .0010) * (jr < .085) * (y > 1.00) * (np.abs(x) > .10))                     # jahitan punggung dan bahu
        dt = np.minimum(np.minimum(y - hem_j(P), np.where(z > 0, q, 9)), np.where((z < 0) & (y < .60), np.abs(x) - np.interp(y, [.37, .60], [.024, -.002]), 9)); lb = bw & (y < .66); t = sst(-y, -.66, -.60); c = lerp(c, PR, .95 * g(dt - .0165, .0014) * lb * t); c = lerp(c, PR, .55 * g(dt - .0120, .0008) * lb * t)
        k = KH.contoh(th * .27, y)[:, 0] * lb * (dt > .019); c = lerp(c, PR, .92 * np.clip(k, 0, 1)); r = KM.contoh(a * .058, s)[:, 0] * ln * (s > .185); c = lerp(c, PR, .95 * np.clip(r, 0, 1))
        e1 = np.hypot(s - .085, (a - .35) * .055); o = (x > 0) & (jr < .085) & (s > .03) & (s < .16); c = lerp(c, PR, .60 * (g(e1 - .020, .0011) * (a > -.6) + g(e1 - .0155, .0008) + g(np.hypot(s - .112, (a - .55) * .055) - .008, .0008)) * o)                              # lambang samar di lengan kiri atas
        d2 = (y - .705 - .30 * (np.abs(x) - .17)); c = lerp(c, TU, .8 * g(d2, .0010) * (np.abs(np.abs(x) - .172) < .020) * (z > .02) * bw); return c, np.zeros((len(P), 3)) + PR * (.10 * np.clip(k + r, 0, 1))[:, None]
    def kerah_(P, N, b):
        u, v = b["uvp"].T; dl = (N * np.stack([P[:, 0], 0 * u, P[:, 2] + .01], 1)).sum(1) < 0; c = ramp(np.clip(v, 0, 1), [(0, "#2e303c"), (1, "#3f4150")]); c = np.where(dl[:, None], ramp(np.clip(v, 0, 1), [(0, "#3f2d5c"), (1, "#674c86")]), c); d = np.minimum((1 - np.abs(u)) * .24, (1 - v) * .10); c = np.where((dl & (d < .0055))[:, None], rgb("#262632"), c); return lerp(c, TU, .7 * g(d - .0055, .0009))
    def syal_(P, N, b):
        x, y, z = P.T; q = np.stack([x, y, z], 1); v1 = np.sin(q @ A(330, 150, 90)) + np.sin(q @ A(-130, 370, 170) + 1.3) + np.sin(q @ A(90, -190, 380) + .4); v2 = np.sin(q @ A(520, 310, -170)) * np.sin(q @ A(-300, 410, 270)); c = np.tile(rgb("#6b5583"), (len(P), 1)) * (1 + .14 * np.sin(q @ A(30, 60, 25)))[:, None]; c = lerp(c, rgb("#a797bb"), .55 * g(v1, .16)); c = lerp(c, rgb("#b5a6c8"), .50 * np.clip((v2 - .70) * 5, 0, 1))
        if b["nama"] == "syal":                                             # kerutan kain yang menyusuri lilitan
            u, v = b["uvp"].T; a = np.arctan2(z + .01, x); e = N[:, 1]; k = np.zeros(len(P))
            for h, w_, f_ in ((.62, .10, 1.0), (.10, .12, 1.7), (-.40, .10, 2.3)): k = np.maximum(k, g(e - h - .16 * np.sin(3 * a * f_ + h * 9), w_) * (.45 + .55 * np.sin(2 * a * f_ + h * 5) ** 2))
            return lerp(c, rgb("#3e2d52"), .62 * k)
        if b.get("uvp") is not None: u, v = b["uvp"].T; c = lerp(c, rgb("#544069"), .55 * sst(v, .30, .75)); c = lerp(c, rgb("#a893c8"), .8 * g(np.abs(u) - .86, .035)); c = lerp(c, rgb("#a893c8"), .7 * g(np.hypot(u, (v - .84) * 6) - .5, .06)); c = lerp(c, rgb("#a893c8"), .7 * g(np.hypot(u, (v - .84) * 6) - .30, .05))
        return c
    def kaos_(P, N, b):
        x, y, z = P.T; c = np.tile(rgb("#202027"), (len(P), 1)); c = c * (1 + .28 * sst(y, .96, 1.07) * sst(z, .0, .06))[:, None]; c = lerp(c, rgb("#0f0f14"), .6 * np.exp(-((y - 1.000 - .010 * np.cos(x * 40)) / .012) ** 2) * (z > .03) * (np.abs(x) < .085)); k = np.zeros(len(P))
        for h in (1.132, 1.152, 1.171): c = lerp(c, rgb("#0c0c11"), .75 * g(y - h - .006 * np.sin(x * 60 + h * 90), .0014))
        for i in range(6): yy = .912 + i * .0105; k = np.maximum(k, g((y - yy) - (x + .078) * (.6 if i % 2 else -.6), .0011) * (np.abs(x + .078) < .0052)); k = np.maximum(k, g(x + .078 + .001 * np.sin(y * 300), .0008) * (y > .908) * (y < .972) * .8)
        return lerp(lerp(c, rgb("#0a0a0f"), .8 * g(y - .908, .0010)), rgb("#e8e8f0"), k * (z > 0))
    def perut_(P, N, b):
        ds, pj = kulit_rata(KULIT); x, y, z = P.T; c = np.tile(ds, (len(P), 1)); gl = lerp(np.ones(3), A(.80, .62, .60), np.clip(.75 * np.exp(-(((x) / .0034) ** 2 + ((y - .872) / .0055) ** 2)) + .25 * g(x, .0016) * (y > .876) * (z > 0) + .55 * sst(y, .893, .902), 0, 1) * (z > -9)); return c * gl, np.tile(pj, (len(P), 1)) * gl
    def celana_(P, N, b):
        x, y, z = P.T; sd = np.sign(x); a = np.arctan2((np.abs(x) - LP), z); c = ramp(np.clip((y - .18) / .70, 0, 1), [(0, "#33333c"), (.35, "#3b3b46"), (.8, "#41414c"), (1, "#373741")]); f = .5 * np.sin(8 * (y * 5 + a * .8)) * np.exp(-((y - .66) / .10) ** 2) + np.sin(60 * y + 4 * np.sin(a * 2)) * np.exp(-((y - .40) / .05) ** 2) * .7 + np.sin(110 * y + 3 * np.sin(a * 3)) * np.exp(-((y - .255) / .035) ** 2); c = c * (1 + .13 * f)[:, None]; c = lerp(c, TU, .45 * np.clip(f - .45, 0, 1) * 1.4)
        c = lerp(c, TU, .8 * g(x, .0011) * (y > .70) * (y < .82) * (z > 0)); c = lerp(c, TU, .75 * g(np.abs(x) - LP * (1 - .02) - .016, .0009) * (z > .02) * (y < .74) * (y > .30) * .55); c = lerp(c, TU, .8 * g(np.abs(x) - .062 - (.80 - y) * .55, .0010) * (z > .02) * (y > .70) * (y < .80)); c = lerp(c, TU, .8 * g(y - .866 + .020 * np.clip(1 - np.abs(x) / .020, 0, 1) * (z > 0), .0010)); return lerp(c, TU, .8 * g(y - .205, .0014))
    def saku_(P, N, b): u, v = b["uvp"].T; hw, hh = b["uk"]; d = np.minimum((1 - np.abs(u)) * hw, np.minimum(v, 1 - v) * hh); c = np.tile(rgb("#41414c"), (len(P), 1)) * (1.08 - .18 * v)[:, None]; c = lerp(c, TU, .8 * g(d - .0060, .0009)); return lerp(c, TU, .6 * g(u * hw, .0009) * (hh > .1))
    def sabuk_(P, N, b):
        if b.get("uvp") is None: return np.tile(rgb("#2a2a31"), (len(P), 1))
        t, v = b["uvp"].T; c = np.tile(rgb("#292930"), (len(P), 1)); c = lerp(c, rgb("#4a4a55"), .8 * g(np.abs(v) - .66, .06)); return c
    def tangan_(P, N, b):
        n = "kanan" if P[:, 0].mean() < 0 else "kiri"; b3 = SENDI[n][2]; d, pn = ARAH[n], JARI[n]["pn"]; q = (P - b3) / TG; s = q @ d; zz = q[:, 2]; bk = -(q @ pn); ds, pj = kulit_rata(KULIT); ib = sst(zz, .19, .23) * (s < .62); bt = np.where(ib > .5, .40, .605 + .02 * np.cos(zz * 18)); sr = s < bt; hit = np.tile(rgb("#25252c"), (len(P), 1)); hit = lerp(hit, rgb("#0f0f15"), .8 * g(s - bt + .035, .010)); hit = lerp(hit, rgb("#0f0f15"), .8 * g(s - .02, .010)); r = np.hypot(s - .30, zz * 1.0); at = np.arctan2(zz, s - .30); m = (bk > -.02) * (N @ -pn > .2); k = np.clip(g(r - .125, .012) + g(r - .075, .010) + g(r - .028 - .008 * at, .009) * (r < .07) + g(np.sin(at * 6), .22) * (r > .13) * (r < .175), 0, 1); hit = lerp(hit, rgb("#8f93a8"), .9 * k * m); c = np.where(sr[:, None], hit, ds); return c, np.where(sr[:, None], 0, pj)
    def bot_(P, N, b):
        x, y, z = P.T; sd = np.sign(x.mean()); u = (x - sd * LP) * sd; c = ramp(np.clip(y / .17, 0, 1), [(0, "#1c1c22"), (1, "#2d2d35")]); c = lerp(c, rgb("#5d5d6a"), .45 * np.exp(-(((u + .010) / .010) ** 2 + ((z - .085) / .022) ** 2)) * (y > .04)); tm = (z < -.044 - .10 * np.clip(y - .060, 0, 1)) & (y < .082 + .3 * np.clip(-z - .05, 0, .02)); c = np.where(tm[:, None], rgb("#bfc1cc"), c); tp = np.abs(z - .060 - .4 * np.abs(u)); c = lerp(c, rgb("#c9cad4"), .9 * g(u + .001, .0013) * (z > .0) * (y > .105) * (y < .140)); c = lerp(c, rgb("#c9cad4"), .9 * g(np.abs(u) - .016 - .10 * np.clip(.055 - z, 0, .1), .0012) * (z > .034) * (z < .092) * (y > .035)); c = lerp(c, TU, .8 * g(tp, .0010) * (y < .07) * (z > .03)); return lerp(c, TU, .8 * g(y - .168, .0010))
    for n, f in dict(kaca=kacaf, jubah=jubah_, kerah_jubah=kerah_, syal=syal_, kaos=kaos_, perut=perut_, celana=celana_, saku=saku_, tutup_saku=saku_, sabuk=sabuk_, tangan=tangan_, bot=bot_).items(): cat_fungsi(n, f)
    cat_polos(tangan=KULIT)

def bentuk():
    warna(); kulit(); rambut_rasi(); ikat_kepala(); kacamata(); kaos(); kalung(); celana_kargo(); sabuk_sabuk(); jubah(); kerah_tegak(); syal_rasi(); tangan(warna="tangan"); bot()

from jurus import gerak, EFEK_SENDIRI
