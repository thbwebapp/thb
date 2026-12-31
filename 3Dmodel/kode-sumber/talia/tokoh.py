# Talia - ksatria berperisai dan berjubah ungu, dibuat dari gambar turnaround (depan, samping, belakang).
from perlengkapan import *; from tokoh_ukuran import *; from muka import kulit_rata
NAMA = "Talia"; VERSI = "1.1"
UKURAN = dict(tinggi=1.68, kepala=.90, kaki=1.20, badan=1.03, lengan=1.10, bahu=1.03, pinggul=1.0)
EFEK = dict(utama="#6f8cff", terang="#dfe6ff", kedua="#9a7cf0", percik="#cfe0ff", inti="#ffffff")
KULIT = "#fde6d9"; BADAN = lambda V: satu(len(V), "badan")

# ================================================================= rambut sebahu, kepang samping berjepit
def rambut_talia():
    rambut_dasar((26, 20, 2, -20, -44, -50)); g = np.random.default_rng(14)
    for i, az in enumerate(np.linspace(62, 298, 17)):
        s = 1 if az < 180 else -1; a_ = az if az < 180 else 360 - az; j = g.uniform(-1, 1, 2); rambut("rambut_ats", [bl(s * (a_ * .34 + 8), 86, .0100), bl(s * (a_ * .66 + 14), 72, .0110), bl(s * (a_ * .90 + 7), 54, .0105), bl(s * a_, 33, .0095), bl(s * a_, 12, .0080), bl(s * (a_ + 3 * j[1]), -6 + 6 * j[0], .0040)], [.005, .015, .023, .028, .028, .017], [.003, .007, .009, .011, .010, .002], 19, bobot_=kep)
    for i, az in enumerate(np.linspace(78, 282, 18)):                       # rambut belakang bergelombang, ujung mencuat
        j = g.uniform(-1, 1, 4); a = rad(az); b = rad(az + 8 * j[0]); r = lambda y, k, a=a: A(sin(a) * .1165 * k, y, -.010 + cos(a) * .124 * k); ye = 1.158 + .020 * j[1] + .022 * sst(-cos(a), .3, .8); lk = .16 + .10 * abs(j[2]) + .10 * abs(sin(a)) + .10 * sst(-cos(a), .3, .8); rambut("rambut_blk", [bl(az, 26, -.002), bl(az, 2, .003), r(1.292, 1.05), r(1.248, 1.12 + .03 * j[3], b), r(1.212, 1.05 - .05 * j[3], b), r(1.182, 1.03, b), r(ye, 1.03 + lk, b)], [.016, .026, .029, .028, .025, .018, .0007], [.006, .011, .013, .013, .012, .009, .0007], 20)
    c = 16                                                                 # belahan di sisi kiri tokoh, sapuan besar ke kanan
    for a0, a1, x, y, w, up, tw in ((-47, -62, -.0960, 1.262, .0195, .001, -.004), (-34, -48, -.0800, 1.300, .0225, .005, -.012), (-21, -36, -.0560, 1.330, .0235, .002, -.016), (-9, -22, -.0330, 1.322, .0215, .006, -.014), (3, -8, -.0080, 1.316, .0190, .003, -.012), (25, 40, .0650, 1.336, .0180, .003, .012), (35, 53, .0900, 1.280, .0190, .005, .006)):
        zf = lambda x, y: -.010 + .1215 * math.sqrt(max(0, 1 - (x / .1165) ** 2)) * math.sqrt(max(.2, 1 - ((y - 1.366) / .150) ** 2)) + .004; rambut("poni", [bl(c + (a0 - c) * .22, 83, .0080), bl(c + (a0 - c) * .55, 71, up + .0070), bl(c + (a0 - c) * .86, 56, up + .0090), bl(a0, 38, up + .0100), (x * .92 - tw * .9, y + .050, zf(x * .92 - tw * .9, y + .050) + .005 + up * .5), (x - tw * .30, y + .022, zf(x, y + .022) + .003), (x + tw * .4, y, zf(x, y))], [.004, w * .62, w, w * 1.22, w * 1.05, w * .50, .0005], [.002, .006, .009, .011, .0090, .005, .0005], 23, bobot_=kep)
    for sd in (-1, 1):
        rambut("rambut_smp", [bl(sd * 44, 70, .009), bl(sd * 58, 46, .015), bl(sd * 64, 18, .015), (sd * .1100, 1.318, .052), (sd * .1090, 1.258, .056), (sd * .1000, 1.210, .066), (sd * .0980, 1.168, .078), (sd * .1070, 1.138, .080)], [.006, .017, .021, .0185, .0170, .0145, .0100, .0006], [.003, .009, .011, .010, .009, .008, .006, .0006], 26)
        rambut("rambut_smp", [bl(sd * 72, 36, .011), bl(sd * 78, 12, .013), (sd * .1220, 1.298, .022), (sd * .1280, 1.246, .018), (sd * .1220, 1.206, .022), (sd * .1440, 1.176, .022)], [.012, .017, .0165, .0150, .0110, .0006], [.006, .009, .010, .009, .007, .0006], 19)
        rambut("rambut_smp", [bl(sd * 84, 30, .012), bl(sd * 92, 6, .015), (sd * .1360, 1.282, -.018), (sd * .1420, 1.232, -.022), (sd * .1660, 1.205, -.020)], [.010, .014, .0135, .0105, .0006], [.005, .008, .008, .006, .0006], 16)
    rambut_kepang(ekor=False); c = A(0, 1.338, -.1560); o = A(0, .05, -1); R = bingkai(nrm(o)); jaring("jepit", gabung(putar_jaring([(0, -.0060), (.0255, -.0050), (.0275, 0), (.0180, .0060), (0, .0070)], c, 4, R @ rx(90)), *[elip_jaring(c + R @ A(cos(a) * .0165, sin(a) * .0165, .003), (.0030,) * 3, None, 5, 7) for a in np.arange(4) * TAU / 4]), "kepala", "perak", 40, garis=.0011); jaring("permata", putar_jaring([(0, -.0080), (.0060, 0), (0, .0080)], c + A(0, 0, -.0060), 4), "kepala", "permata", 25, garis=.0006)
    rambut("rambut_blk", [c + A(0, .004, .006), c + A(.004, -.030, -.004), c + A(-.008, -.070, -.004), c + A(.002, -.110, .002), c + A(-.012, -.140, .000)], [.010, .016, .016, .012, .0006], [.006, .009, .009, .007, .0006], 16)

# ================================================================= baju dalam biru, korset putih, zirah dada
PERUT = kerucut([(1.00, .117, .103, .013), (.93, .1150, .1015, .011), (.88, .1175, .1030, .009), (.83, .1280, .1130, .006), (.77, .1420, .1270, .004), (.70, .158, .144, .002)])
ZD = dada_(True, .0125).atau(elips((0, 1.028, .066), (.080, .052, .046)), .04)
def yb(P): x, z = np.abs(P[..., 0]), P[..., 2]; d = np.where(z > 0, .932 + .034 * np.clip(x / .058, 0, 1) - .012 * np.clip((x - .058) / .05, 0, 1), .962 - .012 * np.clip(1 - x / .1, 0, 1)); return d
def lubang_lengan(P, sd): n = "kanan" if sd < 0 else "kiri"; b, d = SENDI[n][0], ARAH[n]; return kapsul(b - A(sd * .012, .010, 0) + d * -.004, b + d * .22, .0610, .0560)(P)
def zirah_dada():
    pt = [lambda P: P[..., 1] - yb(P), lambda P: mx(np.hypot(P[..., 0] / 1.1, P[..., 2] + .008) - .080, 1.08 - P[..., 1]), lambda P: lubang_lengan(P, -1), lambda P: lubang_lengan(P, 1), lambda P: 1.158 - P[..., 1]]
    kain_tipis("zirah_dada", ZD, pt, BADAN, "zirah_dada", "zirah_dalam", h=.0105, tebal=.0070, rapat=1.7, garis=.0016); 
    f = lambda x, y, g: A(x, y, permukaan_z(ZD, x, y) + g)
    def pl(u, v): yt = 1.146 - .004 * abs(u); yb_2 = 1.100 - .030 * (1 - abs(u)); y = yt + (yb_2 - yt) * v; x = (.082 + .010 * v) * u; p = f(x, y, .0055 + .0020 * v); return p, nrm(A(x * 5.5, .25 - .3 * v, .6))
    papan("pelat_leher", pl, 21, 7, .0052, "badan", "pelat_leher", 50, uk=(.092, .062), garis=.0014, rapat=1.6); ring = lambda p, a, b: pipa([p + A(cos(q) * a, sin(q) * b, .0004) for q in np.arange(4) * TAU / 4], .0017, m=6, acuan=lambda _: Z_, tutup=True, halus=False)
    for y, h, z2 in ((1.108, .0135, .0085), (1.040, .0125, .0025)): p = f(0, y, z2); jaring("permata", putar_jaring([(0, -h), (h * .52, .001), (0, h)], p, 4, None, 0), "badan", "permata", 25, garis=.0008); jaring("perak_dada", ring(p, h * .70, h * 1.35), "badan", "perak", garis=.0007)
    P_ = [keluarkan(A(x, float(yb(A(x, 0, 1.0 if z > 0 else -1.0))) + .0035, z), ZD, .0030) for x, z in [(sin(t) * .13, cos(t) * .12) for t in np.linspace(0, TAU, 60, endpoint=False)]]; jaring("perak_dada", pipa(P_, .0042, m=7, acuan=keluar, tutup=True, pipih=.7), "badan", "tepi_besi", garis=.0010)
def kerah_besi():
    def f(u, v): bk = .34 + .16 * (1 - v) ** 1.3; t2 = np.sign(u) * (bk + (math.pi - bk) * abs(u)); y = 1.200 - .076 * v - .010 * cos(t2) * v; a = .0570 + .0060 * v + .0260 * v ** 2.2; return A(a * sin(t2), y, -.008 + a * 1.04 * cos(t2) + .010 * v ** 2 * max(0, cos(t2))), nrm(A(sin(t2), .25 + .5 * v, cos(t2)))
    for sd in (-1, 1): papan("kerah_besi", lambda u, v, sd=sd: f(sd * max(1e-6, .5 + .5 * u), v), 27, 9, .0052, lambda V: campur(BADAN(V), satu(len(V), "kepala"), .06 * sst(V[:, 1], 1.14, 1.18)), "kerah_besi", 45, garis=.0014, uk=(.11, .076), rapat=1.3)

# ================================================================= pelindung bahu bersayap, siku, lengan, tangan
def bahu_besi():
    for n, sd in SISI:
        b, d, o = SENDI[n][0], ARAH[n], NORM[n]; t = tulang(f"zirah_bahu_{n}", f"bahu_{n}", b); TK.KAKU.add(t); L_ = nrm(d * .96 - o * .26); O = nrm(o - L_ * (o @ L_))
        def ktb(prof, lb, sd=sd, b=b, L_=L_, O=O):
            S_, R_ = zip(*prof)
            def f(u, v): s, r = np.interp(v, np.linspace(0, 1, len(S_)), S_), np.interp(v, np.linspace(0, 1, len(R_)), R_); a = u * lb; q = O * cos(a) + Z_ * sin(a); s2 = s + .012 * (1 - abs(u)) * v * (v > .5); k = np.gradient(np.array(R_)) ; return b + L_ * s2 + q * r - O * .002, nrm(q + L_ * .25 * (.5 - v))
            return f
        if n == "kiri":                                                     # pelindung bahu besar hanya di sisi perisai
            papan("bahu_besi", ktb(((-.056, .058), (-.034, .0780), (.000, .0890), (.034, .0920), (.062, .0935), (.078, .1000)), 1.42), 23, 13, .0058, t, "bahu_besi", 50, uk=(.120, .134), garis=.0016, rapat=1.7)
            papan("bahu_besi", ktb(((.058, .0830), (.082, .0860), (.108, .0870)), 1.14), 17, 5, .0045, t, "bilah_bahu", 50, uk=(.092, .050), garis=.0014); papan("bahu_besi", ktb(((.098, .0770), (.122, .0795), (.144, .0800)), 1.04), 17, 5, .0045, t, "bilah_bahu", 50, uk=(.080, .046), garis=.0014)
            def sirip(u, v, b=b, L_=L_, O=O, sd=sd): a = (.10 + 1.02 * u); q = O * cos(a) + Z_ * sin(a); h = .012 + .050 * max(0, 1 - abs(u + .15) ** 1.6); return b + L_ * (-.046 - .006 * v) + q * (.064 + h * .82 * v) + A(-sd * .16, .55, 0) * h * v, nrm(A(sd * .9, .35, .25 * sin(a)))
            papan("sirip_bahu", sirip, 19, 7, .0062, t, "sirip", 60, uk=(.080, .055), garis=.0014)
        for s_, r_ in ((.166, .0480),): jaring("tali_kulit", pipa([b + d * s_ + (o * cos(a) + Z_ * sin(a)) * r_ for a in np.linspace(0, TAU, 24, endpoint=False)], .0085, m=8, acuan=lambda p, d=d: d, tutup=True, pipih=.55), lambda V, sd=sd: w_lengan(V, sd), "kulit_coklat", garis=.0010)
        # siku
        c = SENDI[n][1]; R2 = np.stack([o, d, np.cross(o, d)], 1); s_ = elips(c + o * .010, (.0530, .0500, .0540), None); f0 = Bentuk(lambda P, c=c, o=o, d=d: (lambda q: np.maximum(np.sqrt(((q @ o - .010) / .0580) ** 2 + ((q @ d) / .0600) ** 2 + (q[..., 2] / .0600) ** 2) - 1, -1) * .055 - .0060 * np.exp(-((q @ d) / .007) ** 2) * sst(q @ o, .0, .03))(P - c), c - .075, c + .075); padat("siku", f0.dan(medan(lambda P, c=c, o=o: -((P - c) @ o) - .006 + .10 * np.clip(np.abs(P[..., 2]) - .030, 0, 1), c - .1, c + .1)), .0034, 1700, lambda V, n=n: campur(satu(len(V), f"lengan_atas_{n}"), satu(len(V), f"lengan_bawah_{n}"), np.full(len(V), .5)), "siku", garis=.0014, pusat=c, sumbu=(o, d), rapat=1.3)
        # lengan bawah
        w = lambda V, sd=sd: w_lengan(V, sd); pr = lambda s: float(np.interp(s, [.23, .27, .32, .375, .39], [.0430, .0410, .0365, .0310, .0315])); jaring("tabung_lengan", putar_jaring([(pr(s) - (.008 if k in (0, 6) else 0), s) for k, s in enumerate((.238, .239, .27, .31, .35, .384, .385))], b, 24, arah(d)), w, "tabung_besi", 40, garis=.0012)
        for s_ in (.268, .352): jaring("tali_kulit", pipa([b + d * s_ + (o * cos(a) + Z_ * sin(a)) * (pr(s_) + .0010) for a in np.linspace(0, TAU, 24, endpoint=False)], .0066, m=8, acuan=lambda p, d=d: d, tutup=True, pipih=.55), w, "kulit_coklat", garis=.0009)
        def g(u, v, b=b, d=d, o=o): s = .236 - .030 * (1 - abs(u)) * (1 - v) + (.388 - .236) * v; a = u * (1.30 - .18 * v); q = o * cos(a) + Z_ * sin(a); return b + d * s + q * (pr(max(.23, s)) + .0052 + .0150 * (1 - v) ** 2.5 + .0050 * v ** 6), q
        papan("pelat_lengan", g, 17, 10, .0046, w, "pelat_lengan", 50, uk=(.050, .150), garis=.0014, rapat=1.5)
        def h(u, v, n=n, d=d, o=o): p = SENDI[n][2] + d * (.002 + .050 * v); a = u * (1.05 - .30 * v); q = o * cos(a) + Z_ * sin(a); return p + o * -.005 + q * (.0275 - .0045 * v) + Z_ * .011 * sin(a), q
        papan("pelat_tangan", h, 13, 6, .0036, f"tangan_{n}", "pelat_tangan", 50, uk=(.030, .050), garis=.0011)

# ================================================================= pinggang ke bawah
PB_ = [(.90, .120, .106, .010), (.84, .131, .117, .006), (.78, .146, .132, .003), (.70, .167, .153, .001), (.60, .190, .176, 0), (.52, .208, .194, 0), (.40, .232, .218, -.002)]
PL_ = PB_
def pada(prof, th, y, g=0.0):
    Y = [p[0] for p in prof][::-1]; a, b, z = (float(np.interp(y, Y, [p[i] for p in prof][::-1])) for i in (1, 2, 3)); n = nrm(A(sin(th) / a, 0, cos(th) / b)); return A(a * sin(th), y, z + b * cos(th)) + n * g, n
WK = lambda V: w_kain(V, .78, .62); NL = 20; HEM = .520
def rok_():
    def lp(th, y, v): u = (th / TAU * NL + .5) % 1; return .0105 * (.25 + .75 * v) * np.where(u < .84, u / .84 - .5, .5 - (u - .84) / .16)
    V, T, N, U = tabung_kain(.845, lambda t: HEM - .005 * cos(t), PB_, .0038, NL * 6, 9, lp, 50); bagian("rok", V, T, N, WK(V), "rok", uv2=U, rapat=1.3)
    def tab(u, v): y = .842 - (.196 + .066 * (1 - abs(u))) * v; x = (.060 + .016 * v) * u; Y = [p[0] for p in PB_][::-1]; a = float(np.interp(y, Y, [p[1] for p in PB_][::-1])); return pada(PB_, math.asin(x / a), y, .0130)
    papan("celemek", tab, 15, 13, .0048, WK, "celemek", 60, uk=(.076, .262), garis=.0015, rapat=1.5)
def pinggang_besi():
    def f(u, v): y = .850 - (.060 + .042 * (1 - abs(u))) * v; return pada(PB_, math.pi + u * .80, y, .0165 + .0045 * v)
    papan("pelat_pinggang", f, 19, 6, .0050, lambda V: w_kain(V, .74, .60, .8), "pelat_pinggang", 50, uk=(.105, .102), garis=.0014)
    for n, sd in SISI:
        for i in (2, 1, 0):
            y0 = .852 - i * .062; lb = .50 + .030 * i; c0 = 1.16
            def f(u, v, y0=y0, lb=lb, i=i, sd=sd): y = y0 - (.084 + .012 * (i == 2) * (1 - abs(u))) * v + .010 * u * sd * -1 * v; return pada(PB_, sd * c0 + u * lb, y, .0170 + .0050 * (2 - i) + .0085 * v)
            papan("pelat_pinggul", f, 15, 7, .0052, lambda V: w_kain(V, .80, .60, .9), "pelat_pinggul_" + str(i), 50, uk=(.080 + .008 * i, .084), garis=.0015, sisi=sd, rapat=1.2)
Y2 = lambda t: .834 - .036 * sin(t - .10)
def sabuk2():
    PR2 = [(1.0, .119, .105, .013)] + PB_; fk = kerucut(PR2); WP = lambda V: w_batang(V, .80, .90); lilit("sabuk", fk, .872, .032, .0030, .0056, "kulit", WP, 72, rapat=1.5); g2 = lambda t: .0080 + .0205 * float(sst(-Y2(t), -.862, -.838)); lilit("sabuk", fk, Y2, .028, g2, .0052, "kulit", WP, 72, rapat=1.5)
    for t, y, g, a, b in ((.10, .872, .0098, .0165, .0190), (.52, Y2(.52), .0290, .0150, .0175)):
        p, n_ = pada(PR2, t, y, g); R = bingkai(n_); jaring("gesper", gabung(gesper_(p, R, a, b, .0030), pipa([p + R @ A(-a, 0, .001), p + R @ A(a * .4, 0, .004)], .0020, 3, 6, halus=False)), lambda V, p=p: WP(np.tile(p, (len(V), 1))), "perak", 50, garis=.0008)
    p, n_ = pada(PR2, -.86, .806, .012); kantong_kulit(p, n_, (.024, .036, .0140), "pinggul", "kulit_kantong", None, "perak")

# ================================================================= kaki
def kaki_besi():
    kaki("ketat", y_bawah=.30, warna_pinggul="ketat_gelap"); [b.update(rapat=1.2) for b in TK.B if b["nama"] == "kaki"]
    for n, sd in SISI:
        X = titik_kaki(sd); W = lambda V, sd=sd: w_kaki(V, sd); g0 = kapsul(X(0, .40, 0), X(.002, .29, -.009), .0500, .0505).atau(kapsul(X(.002, .29, -.009), X(0, .10, -.004), .0495, .0350), .02); g = Bentuk(lambda P, g0=g0, x=sd * LP: g0(P) - .0050 * np.exp(-(np.arctan2(P[..., 0] - x, P[..., 2] + .004) / .16) ** 2) * (P[..., 2] > 0), g0.lo - .01, g0.hi + .01)
        padat("pelindung_kering", medan(lambda P, g=g: mx(np.abs(g(P) + .003) - .003, P[..., 1] - .352, .128 + .012 * np.clip(P[..., 2] / .04, -1, 1) - P[..., 1]), g.lo, g.hi), .0034, 2600, W, "pelindung_kering", rapat=1.3, sd=sd, garis=.0014)
        LW = lambda V, n=n: campur(satu(len(V), f"betis_{n}"), satu(len(V), f"paha_{n}"), sst(V[:, 1], .37, .50) * .45)
        def lt(u, v, sd=sd): hw = float(np.interp(v, [0, .12, .30, .60, 1.0], [.10, .55, .95, 1.0, .92])); y = .487 - (.108 + .018 * (1 - abs(u))) * v; a = u * hw * 1.18; r = .0640 + .0080 * cos((v - .45) * math.pi) + .0050 * (1 - abs(u)) ** 2; n_ = nrm(A(sin(a), .20 * (.45 - v), cos(a))); return A(sd * LP + sin(a) * r, y, .008 + cos(a) * r), n_
        papan("lutut", lt, 17, 13, .0058, LW, "lutut", 50, uk=(.075, .120), garis=.0015, rapat=1.4)
        def lb(u, v, sd=sd): y = .394 - (.044 + .022 * (1 - abs(u))) * v; a = u * 1.10; r = .0610 + .0050 * (1 - abs(u)) ** 2 - .003 * v; n_ = A(sin(a), 0, cos(a)); return A(sd * LP + sin(a) * r, y, .002 + cos(a) * r), n_
        papan("lutut_bawah", lb, 15, 5, .0048, f"betis_{n}", "lutut_bawah", 50, uk=(.068, .055), garis=.0014)
        for s in (-1, 1):                                                   # sayap samping lutut
            def ls(u, v, s=s, sd=sd): a = s * (1.42 + .34 * u); y = .440 - .064 * v + .012 * (1 - u * s * s) * 0; r = .0670 + .0035 * sin(math.pi * v); n_ = A(sin(a), 0, cos(a)); k = math.sqrt(max(0, 1 - (2 * v - 1) ** 2 * .75)); a = s * (1.42 + .36 * u * k); return A(sd * LP + sin(a) * r, y, .004 + cos(a) * r), A(sin(a), 0, cos(a))
            papan("lutut_samping", ls, 9, 7, .0045, LW, "besi_polos", 50, garis=.0012)
        x = sd * LP; tk = kapsul(X(0, .15, -.004), X(0, .080, -.006), .0370, .0335).atau(elips(X(0, .034, -.028), (.0315, .035, .034)), .02).atau(elips(X(0, .036, .030), (.0360, .035, .062), (13, 0, 0)), .025).atau(kapsul(X(0, .028, .060), X(-.002, .015, .150), .0330, .0050), .020); tk = Bentuk(lambda P, tk=tk, x=x: tk(P) - .0040 * np.exp(-((P[..., 0] - x) / .007) ** 2) * sst(P[..., 2], .0, .04) * (P[..., 1] > .02), tk.lo - .006, tk.hi + .006)
        padat("sepatu_besi", tk.dan(medan(lambda P: mx(P[..., 1] - .135, .0 - P[..., 1]), (-1, -.001, -1), (1, .14, 1))), .0036, 3000, W, "sepatu_besi", rapat=1.3, sd=sd, garis=.0014)
        for y0, r0, y1 in ((.150, .0425, .104), (.118, .0400, .070)):
            def ak(u, v, y0=y0, r0=r0, y1=y1, sd=sd): y = y0 + .014 * (1 - abs(u)) + (y1 - y0) * v - .010 * (1 - abs(u)) * v; a = u * 1.35; r = r0 + (.0135 * v if y1 < .08 else .0055 * v) * max(0, cos(a)) + .003 * (1 - abs(u)) ** 2; n_ = nrm(A(sin(a), .35 * v * cos(a), cos(a))); return A(sd * LP + sin(a) * r, y, -.004 + cos(a) * r), n_
            papan("pergelangan", ak, 15, 5, .0046, lambda V, n=n, y0=y0: satu(len(V), f"betis_{n}" if y0 > .13 else f"kaki_{n}"), "pergelangan", 50, uk=(.055, .048), garis=.0013)

# ================================================================= perisai, jubah dan tudung dari bahu kanan
def perisai():
    b3 = SENDI["kiri"][2]; c0, R = perisai_lokal(); c = b3 + c0; r = R_PERISAI; t = "lengan_bawah_kiri"; Rp = np.stack([R[:, 0], R[:, 2], -R[:, 1]], 1)             # sumbu putar = arah luar
    z = lambda q: .034 * (1 - q * q); pr = [(0, z(0) + .000), (r * .20, z(.20)), (r * .45, z(.45)), (r * .70, z(.70)), (r * .885, z(.885))]; jaring("perisai", putar_jaring([(r * .90, .0010)] + [(0, -.0050)][:0] + pr[::-1], c, 56, Rp), t, "perisai", 60, garis=0, rapat=3.2, lokal=(R, c), gantung=True)
    kb = putar_jaring([(0, .0200), (r * .5, z(.5) * .72 - .0060), (r * .90, -.0040)], c - R[:, 2] * .004, 40, Rp); nk = np.cross(kb[0][kb[1][:, 1]] - kb[0][kb[1][:, 0]], kb[0][kb[1][:, 2]] - kb[0][kb[1][:, 0]]).sum(0) @ R[:, 2]; kb = kb if nk < 0 else (kb[0], kb[1][:, ::-1], kb[2])
    jaring("perisai_dalam", kb, t, "kayu", 60, garis=0, rapat=1.6, lokal=(R, c), gantung=True)
    jaring("perisai_tepi", putar_jaring([(r * .870, z(.87) - .001), (r * .885, z(.885) + .0060), (r * .945, .0095), (r * .995, .0040), (r, -.0020), (r * .97, -.0080), (r * .88, -.0080), (r * .870, -.0040)], c, 60, Rp), t, "tepi_besi", 60, garis=.0020, rapat=1.0, gantung=True)
    jaring("perisai_puncak", putar_jaring([(r * .285, z(.285) - .002), (r * .285, z(.285) + .0055), (r * .235, z(.235) + .0085), (r * .215, z(.215) + .0050), (r * .11, z(.1) + .0140), (0, z(0) + .0190)], c, 32, Rp), t, "puncak", 50, garis=.0014, rapat=2.4, lokal=(R, c), gantung=True)
    J = [elip_jaring(c + R @ A(cos(a) * r * .938, sin(a) * r * .938, .0095), (.0052, .0052, .0040), R, 5, 8) for a in np.arange(10) * TAU / 10 + .3]; jaring("paku", gabung(*J), t, "perak", garis=.0008, gantung=True)
    d, o = ARAH["kiri"], NORM["kiri"]
    for s_ in (-.105, .012): jaring("tali_perisai", pipa([b3 + d * s_ + (o * cos(a) * 1.18 + Z_ * sin(a)) * (.0400 if s_ < 0 else .0350) + o * .004 for a in np.linspace(0, TAU, 22, endpoint=False)], .0075, m=8, acuan=lambda p: d, tutup=True, pipih=.5), t, "kulit_coklat", garis=.0010)
def mantel():
    f = dada_(True, .0200).atau(bahu_(.066, .100, 1.092), .03); G = []; n, m = 15, 41                       # lipatan tudung di punggung, bertemu bros di bahu kanan
    for j in range(n):
        v = j / (n - 1); B_ = []
        for i in range(m):
            u = 2 * i / (m - 1) - 1; a = abs(u); s = np.sign(u); yt = np.interp(a, [0, .35, .62, .80, 1], [1.166, 1.168, 1.176, 1.166, 1.128]); yl = np.interp(a, [0, .30, .55, .72, .88, 1], [1.018, 1.040, 1.086, 1.126, 1.118, 1.100]); x = np.interp(a, [0, .35, .62, .80, 1], [0, .060, .096, .100, .092]) * (1 + .10 * v * (a < .7)); z = np.interp(a, [0, .35, .62, .80, 1], [-.135, -.125, -.062, .030, .086]); y = yt + (yl - yt) * v; lp = .0070 * sin(v * 15.5 + 1.2 * a) * sst(1 - a, .0, .35); B_.append(keluarkan((s * x, y, z), f, .0050 + .0065 * (1 - a) + lp))
        G.append(B_)
    G = np.array(G); G[1:-1] = (G[:-2] + 2 * G[1:-1] + G[2:]) / 4; G[:, 1:-1] = (G[:, :-2] + 2 * G[:, 1:-1] + G[:, 2:]) / 4; lembar("tudung", G[:, ::-1], .0050, BADAN, "tudung", garis=.0014)
    tb = "zirah_bahu_kanan"; wa = lambda V: campur(BADAN(V), satu(len(V), tb), sst(-V[:, 0], .060, .130) * .85); P3 = lambda *Q: (lambda u: A(*[np.interp(u, [0, .30, .55, .80, 1], [q[i] for q in Q]) for i in range(3)]))
    jubah_bahu("jubah", P3((-.010, 1.128, -.112), (-.060, 1.158, -.082), (-.092, 1.176, -.020), (-.092, 1.164, .040), (-.082, 1.122, .096)), P3((.030, .470, -.250), (-.110, .430, -.300), (-.245, .405, -.290), (-.360, .400, -.225), (-.455, .392, -.140)), "jubah", nu=37, nv=39, lipat=3.2, dalam=(.0050, .0170), punggung=.012, atas=wa, mulai=((.10, .26), (.34, .52), (.62, .80)),
        baris=[(.10, P3((-.020, 1.068, -.134), (-.092, 1.100, -.112), (-.160, 1.128, -.040), (-.184, 1.118, .034), (-.150, 1.082, .086))), (.24, P3((-.022, .955, -.160), (-.112, .975, -.156), (-.202, .998, -.110), (-.246, 1.004, -.040), (-.244, .990, .020))), (.50, P3((-.010, .800, -.200), (-.116, .780, -.215), (-.222, .770, -.190), (-.300, .775, -.135), (-.338, .770, -.070)))], rapat=1.2)
    p = A(-.086, 1.118, .108); nd = nrm(A(-.30, .10, 1)); R = np.stack([nrm(np.cross(A(0, 1, 0), nd)), nd, nrm(np.cross(nrm(np.cross(A(0, 1, 0), nd)), nd))], 1); jaring("lencana", putar_jaring([(0, -.006), (.0250, -.006), (.0275, -.002), (.0255, .0050), (.0205, .0056), (.0190, .0034), (0, .0066)], p, 6, R, TAU / 12), "badan", "lencana", 40, garis=.0014, pusat=p, rangka=R)
    # tali kulit kecil penahan zirah di bahu kiri
    tali_jalur("tali_bahu", ZD.tebal(.004), [(.064, 1.152, .02), (.082, 1.108, .092), (.116, 1.045, .072)], .024, .0050, "kulit", BADAN, g=.0062, n=22)

# ================================================================= pedang panjang: satu di sarung, satu di tangan (bergantian tampil)
def ramping_(J, tsu, k=.80):                                             # gagang ramping di telapak supaya jari melingkar penuh
    V = np.array(J[0], float); r = np.hypot(V[:, 0], V[:, 2]); V[:, 1] = np.where(V[:, 1] < 0, V[:, 1] * .52, V[:, 1]); q = np.where(V[:, 1] < tsu + .002, k + (1 - k) * sst(r, .0175, .027), 1.0); V[:, 0] *= q; V[:, 2] *= q; return (V, *J[1:])
def rangka_tangan():
    R, c = rangka_genggam("kanan", MIRING, TSU - .042); return R, SENDI["kanan"][2] + c
def bagian_pedang():
    """jaring lokal: titik genggam = 0"""
    k = 20; t = np.linspace(0, 1, k); y = TSU + .010 + BIL * t; L_ = .0215; w = L_ * np.interp(t, [0, .82, .94, 1], [1, .84, .52, .02]); V = []
    for i in range(k): V += [(0, y[i], w[i]), (.0034, y[i], w[i] * .30), (.0022, y[i], 0), (.0034, y[i], -w[i] * .30), (0, y[i], -w[i]), (-.0034, y[i], -w[i] * .30), (-.0022, y[i], 0), (-.0034, y[i], w[i] * .30)]
    V = np.array(V); T = np.concatenate([kisi(k, 8, True), [(0, a, a + 1) for a in range(1, 7)], [((k - 1) * 8, (k - 1) * 8 + a + 1, (k - 1) * 8 + a) for a in range(1, 7)]]); bil = (V, pal(V - V.mean(0), T), np.zeros((len(V), 2)))
    E_ = lambda pr, seg, a=.90, b=1.08: (lambda J: (J[0] * A(a, 1, b), J[1], J[2]))(putar_jaring(pr, (0, 0, 0), seg)); gag = E_([(0, -.124), (.0118, -.123), (.0126, -.08), (.0116, -.02), (.0122, .04), (.0132, .074), (0, .075)], 16)
    em = [E_([(0, -.168), (.0060, -.166), (.0175, -.148), (.0120, -.130), (.0135, -.124), (.0130, -.119), (0, -.118)], 8, .72, 1.05), E_([(.008, .066), (.0160, .067), (.0170, .080), (.008, .081)], 14)]
    for s in (-1, 1): em.append(helai([A(0, TSU - .002, 0), A(0, TSU - .002, s * .030), A(0, TSU + .002, s * .056), A(0, TSU + .012, s * .076)], [.0090, .0078, .0080, .0105], [.0066, .0058, .0052, .0044], lambda p: A(1, 0, 0), 12, 8, 1.0))
    em.append(helai([A(0, TSU - .016, 0), A(0, TSU + .002, 0), A(0, TSU + .022, 0), A(0, TSU + .034, 0)], [.0080, .0150, .0100, .0006], [.0085, .0092, .0070, .0006], lambda p: A(1, 0, 0), 10, 8, 1.0)); gm = []
    return bil, gag, gabung(*em), None
def pedang_panjang():
    R, o = rangka_pedang(), MULUT; tulang("sarung", "pinggul", o); TK.KAKU.add("sarung"); g0 = o - T_SARUNG * TSU; tulang("pedang_sarung", "sarung", g0); TK.KAKU.add("pedang_sarung"); Rt, ct = rangka_tangan(); tulang("pedang_tangan", "tangan_kanan", ct); TK.KAKU.add("pedang_tangan"); TK.SKALA.update(pedang_sarung=lambda h: h < .5, pedang_tangan=lambda h: h >= .5)
    bil, gag, em, gm = bagian_pedang(); gag, em = ramping_(gag, TSU), ramping_(em, TSU); ps = lambda J, R, c: (J[0] @ R.T + c, J[1], J[2])
    for nm, Rr, c, t in (("sarung", R, g0, "pedang_sarung"), ("tangan", Rt, ct, "pedang_tangan")):
        if nm == "tangan": jaring("bilah", ps(bil, Rr, c), t, "bilah", 25, garis=.0011, lokal=(Rr, c))
        jaring("gagang", ps(gag, Rr, c), t, "gagang", garis=.0011, lokal=(Rr, c)); jaring("emas_pedang", ps(em, Rr, c), t, "perak", 45, garis=.0010)
    ya, yb_ = TSU + .012, TSU + .012 + BIL + .034; n_ = 22
    def sr(a, b, w0, d0, n=10, k=1.0): q = np.linspace(a, b, n); wd = np.interp(q, [ya, yb_ - .075, yb_ - .035, yb_], [w0, w0 * .84, w0 * .66, .002]) * k; return helai([(0, y, 0) for y in q], list(wd), list(np.interp(q, [ya, yb_ - .035, yb_], [d0, d0 * .85, .002]) * k), lambda p: A(1, 0, 0), n, 10, 1.0)
    jaring("sarung_pedang", ps(sr(ya, yb_ - .040, .0270, .0125, 18), R, g0), "sarung", "sarung_kayu", 60, garis=.0013, rapat=1.7); jaring("sarung_emas", gabung(ps(sr(ya - .002, ya + .020, .0270, .0125, 5, 1.14), R, g0), ps(sr(yb_ - .078, yb_ + .002, .0270, .0125, 10, 1.14), R, g0)), "sarung", "perak", 50, garis=.0010)

# ================================================================= warna
BESI = [(0, "#565869"), (.16, "#797b8b"), (.29, "#9a9caa"), (.40, "#d3d5de"), (.50, "#999ba9"), (.72, "#717384"), (.90, "#5d5f70"), (1, "#777989")]
def besi(t): return ramp(np.clip(t, 0, 1), BESI)
def warna():
    lukis.acak(61); wajah(kulit=KULIT, iris="#4579c4", iris_bawah="#b9d8f6", mata="tajam", bentuk=(.084, 2.35, .73, 1.2045), pola=None, sorot="jendela", alis="#8d7f6e", alis_gaya="tegas", alis_tebal=.95, alis_miring=.12, hidung="mancung", mulut="datar", rona_pipi=.12, garis_mata="#2f2a38")
    warna_rambut("#d6cdc1", ujung="#b7aa9d", y_ujung=1.215, lembut=.045, kilau="#fbf7ee", y_bawah=1.13, sorot="#e2dacd")
    cat_polos(perak="#a9acb9", tepi_besi="#8e919f", permata="#2f62c8", zirah_dalam="#454754", kulit_coklat="#4b3831", besi_polos="#8b8e9d", ketat_gelap="#22243a", gagang="#2e2729")
    bahan("kilap", "permata", "bilah", "perak", "lencana"); bahan("licin", "zirah_dada", "kerah_besi", "pelat_leher", "bahu_besi", "bilah_bahu", "siku", "pelat_lengan", "pelat_tangan", "pelat_pinggang", "pelat_pinggul_0", "pelat_pinggul_1", "pelat_pinggul_2", "lutut", "lutut_bawah", "besi_polos", "pelindung_kering", "pergelangan", "sepatu_besi", "tepi_besi", "puncak", "perisai"); pijar(permata=("#173f9a", .30)); TK.POLOS.update(tepi_emas="#000000"); TK.POLOS.pop("tepi_emas")
    rona("permata", lambda V, N: lerp(A(.45, .60, .80), A(1.9, 1.7, 1.35), sst(N @ nrm(A(.2, .75, .55)), -.6, .9)))
    g = garis_tipis; EM, EM2, TU = rgb("#c9ccd8"), rgb("#565969"), rgb("#2c2e3d"); BR, BR2 = rgb("#3f4460"), rgb("#282c44"); UN, UN2 = rgb("#48426a"), rgb("#2c284a"); KLT, KLT2 = rgb("#5e4336"), rgb("#33231d")
    def tepi(c, d, w, warna_=EM): c = np.where((d < w)[:, None], warna_, c); return lerp(c, EM2 * .7, .8 * g(d - w, .0008))
    def kv(x0, x1, y0, y1, ppm, gb): K = Kanvas(x0, x1, y0, y1, ppm); K.dasar([(y1, "#000000"), (y0, "#000000")]); gb(K); return K.beku()
    W1 = "#ffffff"
    def ukir_dada(K):                                                       # sayap terukir di kiri dan kanan permata bawah
        for s in (-1, 1):
            for k, (a0, L_, y0) in enumerate(((62, .066, 1.046), (46, .064, 1.040), (31, .058, 1.033), (16, .050, 1.027), (2, .040, 1.022))):
                a = math.radians(a0); d, n = A(cos(a), sin(a)), A(-sin(a), cos(a)); p = A(.012, y0); P1 = [p, p + d * L_ * .5 + n * .003, p + d * L_ + n * .010]; P2 = [p + d * L_ + n * .010, p + d * L_ * .62 - n * .010, p + d * L_ * .10 - n * .006]; [K.garis([(s * q[0], q[1]) for q in P_], [.0008, .0022, .0008], W1, 1) for P_ in (P1, P2)]
            for P in ([(.000, .940), (.010, .972), (.030, .998), (.062, 1.012), (.090, 1.030)], [(.004, 1.010), (.008, .985), (.002, .955)]): K.garis([(s * x, y) for x, y in P], [.0010, .0026, .0022, .0008], W1, 1)
    KD = kv(-.13, .13, .92, 1.16, 2600, ukir_dada)
    def dada_z(P, N, b):
        x, y, z = P.T; dp = z > 0; t = np.where(dp, .5 - x / .27 - .10 * (y - 1.03) / .1, .5 + x / .27); c = besi(.18 + .62 * np.clip(t, 0, 1)); c = lerp(c, rgb("#8f92a5"), .55 * sst(-(y - 1.018 + .010 * np.cos(x * 45)), -.002, .012) * sst(-y, -1.01, -.985) * dp); c = lerp(c, rgb("#ffffff"), .75 * np.exp(-((y - 1.040 - .010 * np.cos(x * 40)) / .0065) ** 2) * np.exp(-((np.abs(x) - .046) / .030) ** 2) * dp); k = KD.contoh(x, y)[:, 0] * dp; kb = KD.contoh(x, y - .0016)[:, 0] * dp; c = lerp(c, rgb("#4d5060"), .85 * np.clip(k * 1.1, 0, 1)); c = lerp(c, rgb("#f2f4fa"), .6 * np.clip(kb - k, 0, 1))
        c = lerp(c, TU, .55 * g(np.abs(x) - .070 - .30 * np.clip(1.0 - y, 0, 1) * -1, .0010) * dp * (y < 1.01)); c = lerp(c, TU, .6 * g(x, .0010) * ~dp); d = np.minimum(lubang_lengan(P, -1), lubang_lengan(P, 1)); return tepi(c, d, .0052, rgb("#a6a9b7"))
    def kerah_b(P, N, b): u, v = b["uvp"].T; hw, hh = b["uk"]; c = besi(.20 + .50 * (.5 + .5 * u) + .10 * v); d = np.minimum((1 - np.abs(u)) * hw, v * hh); return tepi(c, d, .0048)
    def pleher(P, N, b): u, v = b["uvp"].T; hw, hh = b["uk"]; c = besi(.14 + .60 * (.5 + .5 * u) + .10 * v); d = np.minimum((1 - np.abs(u)) * hw, np.minimum(v, 1 - v) * hh); X_, Y_ = np.abs(u) * hw, (v - .5) * hh; k = np.clip(g(np.hypot(X_ - .030, Y_ + .002) - .0075, .0012) * (X_ > .026) + g(Y_ - .010 + .35 * (X_ - .02), .0012) * (X_ > .018) * (X_ < .055), 0, 1); c = lerp(c, rgb("#4d5060"), .8 * k); return tepi(c, d, .0056)
    def tunik_(P, N, b):
        x, y, z = P.T; s = np.maximum(*[(P - SENDI[n][0]) @ ARAH[n] for n in ARAH]); ln = (np.abs(x) > .125) & (y > .80); kr = y > 1.150; c = np.tile(rgb("#e9e4dc"), (len(P), 1)); c = c * (1 - .10 * np.clip(np.sin(80 * y + 9 * np.sin(x * 25)) - .4, 0, 1) * (y < .95))[:, None]
        lg = np.where((s < .168)[:, None], BR * .95, rgb("#e4ddd1")); lg = np.where((s > .222)[:, None], BR * .9, lg); lg = lerp(lg, rgb("#8d857b"), .55 * np.clip(np.sin(110 * s + 3 * np.sin(z * 45)) - .35, 0, 1) * ((s > .168) & (s < .222))); lg = lerp(lg, BR2, .6 * np.clip(np.sin(95 * s + 3 * np.sin(z * 40)) - .35, 0, 1) * (s <= .168)); c = np.where((ln | (y > 1.0))[:, None], lg, c); c = np.where(kr[:, None], BR * .92, c)
        dp = z > 0; m = (y < .985) & ~ln; c = lerp(c, BR, .92 * np.clip(1.5 - np.abs(np.abs(x) - .054) / .0022, 0, 1) * m * dp); c = lerp(c, BR, .8 * g(np.abs(x) - .062, .0012) * m * dp); c = lerp(c, rgb("#a9a29a"), .7 * g(np.abs(x) - .030 - .10 * (y - .90), .0011) * m * dp); return np.where((kr & (y > 1.1885))[:, None], rgb("#b9bcc9"), c)
    def ukir_bahu(K):
        G_ = lambda P, r: [K.garis([(s * x, y) for x, y in P], r, W1, 1) for s in (-1, 1)]
        G_([(0, .052), (.008, .034), (.0075, .016), (0, .006)], [.0006, .0024, .0016]); G_([(.004, .004), (.018, .016), (.027, .034), (.019, .042), (.013, .034), (.019, .030)], [.0010, .0028, .0016, .0008]); G_([(.002, -.010), (.026, -.014), (.050, .000), (.060, .022), (.048, .034), (.040, .022), (.048, .016)], [.0010, .0030, .0022, .0012, .0008]); G_([(.032, -.018), (.056, -.026), (.078, -.012), (.084, .010), (.076, .018)], [.0008, .0026, .0010]); G_([(0, -.002), (.005, -.012), (0, -.030)], [.0008, .0022, .0006])
    KB = kv(-.125, .125, -.07, .07, 2600, ukir_bahu)
    def bahu_(P, N, b): u, v = b["uvp"].T; hw, hh = b["uk"]; X_, Y_ = u * hw, (.52 - v) * hh; c = besi(.30 + .46 * (.5 + .5 * np.cos(u * 2.6 + .4)) - .10 * v); k, kb = KB.contoh(X_, Y_)[:, 0], KB.contoh(X_, Y_ - .0016)[:, 0]; c = lerp(c, rgb("#4d5060"), .85 * np.clip(k * 1.1, 0, 1)); c = lerp(c, rgb("#f2f4fa"), .6 * np.clip(kb - k, 0, 1)); c = tepi(c, (1 - v) * hh, .0130); return tepi(c, (1 - np.abs(u)) * hw, .0052)
    def pelat(emas=True, w=.0050, bk=1.0, paku=()):
        def f(P, N, b):
            u, v = b["uvp"].T; hw, hh = b["uk"]; t = .5 + .5 * u; c = besi(.10 + .75 * t * bk + .08 * v); c = lerp(c, rgb("#8c8fa2"), .40 * sst(-v, -.16, .0)); d = np.minimum((1 - np.abs(u)) * hw, (1 - v) * hh); c = tepi(c, d, w) if emas else lerp(c, TU, .50 * g(d - .0056, .0017))
            for pu, pv in paku: r = np.hypot((u - pu) * hw, (v - pv) * hh); c = np.where((r < .0042)[:, None], rgb("#d5d8e2") * (1.05 - .4 * sst(r, .0, .0042))[:, None], c); c = lerp(c, TU, .7 * g(r - .0044, .0008))
            return c
        return f
    def lengan_p(P, N, b): u, v = b["uvp"].T; hw, hh = b["uk"]; c = besi(.12 + .70 * (.5 + .5 * u)); d = np.minimum((1 - np.abs(u)) * hw, np.minimum(v, 1 - v) * hh); X_, Y_ = np.abs(u) * hw, v * hh; k = np.clip(g(X_ - .004 - .10 * np.clip(Y_ - .02, 0, .06), .0014) * (Y_ < .085) * (Y_ > .015) + g(np.hypot(X_ - .016, Y_ - .048) - .010, .0013) * (X_ > .010) + g(np.hypot(X_ - .010, Y_ - .080) - .007, .0012), 0, 1); c = lerp(c, rgb("#4d5060"), .75 * k); return tepi(c, d, .0056)
    def siku_(P, N, b): o, d = b["sumbu"]; q = P - b["pusat"]; a, s, z = q @ o, q @ d, q[:, 2]; c = besi(.5 - 6.5 * z + 2.2 * s); c = lerp(c, rgb("#ffffff"), .6 * g(s, .0050)); c = lerp(c, rgb("#7f8295"), .45 * sst(s, .003, .012) * (1 - sst(s, .02, .05))); return tepi(c, a - (-.006 + .10 * np.clip(np.abs(z) - .030, 0, 1)), .0085)
    def tabung_(P, N, b): c = np.tile(rgb("#4a362e"), (len(P), 1)) * (1 + .12 * N[:, 2])[:, None]; return c
    def tangan_(P, N, b):
        n = "kanan" if P[:, 0].mean() < 0 else "kiri"; b3 = SENDI[n][2]; d, pn = ARAH[n], JARI[n]["pn"]; q = (P - b3) / TG; s, zz = q @ d, q[:, 2]; bk = N @ -pn; ib = (zz > .20) & (s < .62); m = (bk > .12) & (s > .44) & ~ib | ib & (s > .26) & (N[:, 2] > -.2); c = np.tile(rgb("#4a362e"), (len(P), 1)); st = besi(.30 + .35 * np.clip(bk, 0, 1) + .20 * np.sin(zz * 40)); ln = np.zeros(len(P))
        for h in (.47, .60, .70, .80): ln = np.maximum(ln, g(s - h - .02 * np.cos(zz * 9), .010) * ~ib)
        for h in (.34, .46): ln = np.maximum(ln, g(s - h, .010) * ib)
        c = np.where(m[:, None], st, c); return lerp(c, rgb("#22242f"), .85 * ln * m)
    def kulit_(P, N, b):
        c = np.tile(KLT, (len(P), 1)) * (1 + .10 * np.sin(P[:, 0] * 160 + P[:, 1] * 90) * np.sin(P[:, 1] * 210 + P[:, 2] * 130))[:, None]
        if b.get("uvp") is None: return c
        t, v = b["uvp"].T; return lerp(c, KLT2, .75 * g(np.abs(v) - .66, .07))
    def kantong_(P, N, b): c = np.tile(rgb("#6a4b3b"), (len(P), 1)) * (1 + .08 * np.sin(P[:, 0] * 150) * np.sin(P[:, 1] * 170))[:, None]; return c * (1 + .10 * N[:, 1])[:, None]
    def rok_c(P, N, b):
        v = b["uvp"][:, 1]; Y = [p[0] for p in PB_][::-1]; ra, rb_, zc = (np.interp(P[:, 1], Y, [p[i] for p in PB_][::-1]) for i in (1, 2, 3)); l = (np.arctan2(P[:, 0] / ra, (P[:, 2] - zc) / rb_) / TAU % 1 * NL + .5) % 1; c = np.tile(BR * 1.06, (len(P), 1)) * (1 - .34 * (l > .84) + .10 * sst(l, .45, .80) * (l <= .84) - .14 * (1 - sst(l, .0, .22)) * (l <= .84))[:, None]; c = np.where((v > 1.5)[:, None], BR2 * .8, c); return lerp(c, rgb("#c9cbe0"), .95 * np.clip(1.5 - np.abs(P[:, 1] - HEM - .020) / .0022, 0, 1) * (v < 1.5))
    def cel(P, N, b): u, v = b["uvp"].T; hw, hh = b["uk"]; c = np.tile(rgb("#f1ede6"), (len(P), 1)) * (1.02 - .12 * np.abs(np.sin(u * 5 + v)) * sst(v, .1, .6))[:, None]; d = np.minimum((1 - np.abs(u)) * hw * .95, (1 - v) * hh * .90); c = lerp(c, BR * 1.15, np.clip(1.6 - np.abs(d - .0060) / .0024, 0, 1)); c = lerp(c, BR * 1.3, .9 * g(d - .0135, .0012)); X_, Y_ = (1 - np.abs(u)) * hw, (1 - v) * hh; k = np.clip(g(np.hypot(X_ - .024, Y_ - .062) - .0062, .0012) + g(np.hypot(X_ - .024, Y_ - .076) - .0050, .0011) + g(X_ - .024, .0012) * (Y_ > .050) * (Y_ < .092), 0, 1); return lerp(c, BR * 1.2, .9 * k)
    def ketat_(P, N, b): x, y, z = P.T; c = np.tile(rgb("#2b2a35"), (len(P), 1)); ds, pj = kulit_rata(KULIT); k = y > .4860; ks = ds * lerp(np.ones(3), A(.86, .70, .68), sst(y, .495, .550)); c = lerp(c, rgb("#15151d"), .8 * g(y - .4800, .0014)); return np.where(k[:, None], ks, c), np.where(k[:, None], pj, 0)
    def lutut_(P, N, b): u, v = b["uvp"].T; hw = np.interp(v, [0, .12, .30, .60, 1.0], [.10, .55, .95, 1.0, .92]) * .075; hh = .120; t = .5 - .5 * u; c = besi(.10 + .62 * t); c = lerp(c, rgb("#83869a"), .55 * sst(v, .56, .60)); c = lerp(c, rgb("#ffffff"), .7 * g((v - .555) * hh, .0030)); d = np.minimum((1 - np.abs(u)) * hw, np.minimum(v * 1.5, 1 - v) * hh); c = lerp(c, TU, .6 * g(v - .33 - .05 * np.abs(u), .012)); return tepi(c, d, .0058)
    def kering(P, N, b):
        x, y, z = P.T; a = np.arctan2((x - b["sd"] * LP) * b["sd"], z + .005); c = besi(.44 - .22 * a); c = lerp(c, rgb("#ffffff"), .55 * np.exp(-((a + .42) / .10) ** 2)); r = .045; X_ = np.abs(a * r); pt = np.interp(y, [.225, .285, .335, .352], [0, .010, .030, .040]); c = lerp(c, rgb("#f4f5fa"), .5 * g(X_, .0030)); c = lerp(c, TU, .6 * g(np.abs(a) - 1.75, .025)); lo = .128 + .012 * np.clip(z / .04, -1, 1); return lerp(c, TU, .6 * g(y - lo - .010, .0011))
    def sep(P, N, b):
        x, y, z = P.T; u = (x - b["sd"] * LP) * b["sd"]; c = besi(.46 - 7.5 * u); c = lerp(c, rgb("#ffffff"), .35 * g(u, .0040) * (z > .02)); k = 0
        for h in (.020, .052, .084): k = np.maximum(k, g(z - h - 2.0 * np.abs(u) * .35, .0012) * (y < .075))
        tm = z < -.018 - .25 * np.clip(y - .05, 0, 1); c = np.where((~tm & (y > .062) & (z < .02))[:, None], rgb("#2c2f3f"), c); c = lerp(c, TU, .75 * k); c = lerp(c, TU, .75 * g(z + .018 + .25 * np.clip(y - .05, 0, 1), .0012)); return lerp(c, TU, .7 * g(y - .013, .0011))
    def tudung_(P, N, b): u, v = b["uvp"].T; bl_ = v < 1.5; v = v % 2; c = np.tile(UN * 1.05, (len(P), 1)); k = np.sin(v * 15.5 + 1.2 * np.abs(2 * u - 1)); c = lerp(c, UN2, .70 * sst(-k, .05, 1.0)); return np.where(bl_[:, None], UN2, c)
    def jubah_(P, N, b):
        u, v = b["uvp"].T; bl_ = v < 1.5; v = v % 2; lp = np.sin(u * TAU * 3.2 + .6 + .7 * v); c = lerp(np.tile(UN * 1.06, (len(P), 1)), UN2, .72 * sst(lp, .05, 1.0) * sst(v, .02, .25)); c = lerp(c, UN * 1.45, .30 * sst(-lp, .55, 1.0) * sst(v, .1, .4)); w_ = .14 + .30 * v; X_, Y_ = (1 - u) * w_ * 1.25, (1 - v) * .78; X2 = u * w_ * 1.25; d = np.minimum(np.minimum(X_, X2), Y_); c = lerp(c, rgb("#a9a4cf"), .85 * np.clip(1.5 - np.abs(d - .014) / .0017, 0, 1) * (v > .10)); k = np.zeros(len(P))
        for a0, r0, w0 in ((.45, .062, .0080), (.80, .084, .0110), (1.15, .062, .0080)): dx, dy = cos(a0), sin(a0); s_ = (X_ - .022) * dx + (Y_ - .022) * dy; t_ = -(X_ - .022) * dy + (Y_ - .022) * dx + (a0 - .8) * 2.4 * np.clip(s_, 0, 1) ** 2 * 6; lb = w0 * np.interp(s_ / r0, [0, .25, .55, 1.0], [.10, .35, 1, 0]); k = np.maximum(k, np.clip(1.2 - np.abs(np.abs(t_) - lb) / .0013, 0, 1) * (s_ > .004) * (s_ < r0))
        c = lerp(c, rgb("#a9a4cf"), .9 * k); return np.where(bl_[:, None], rgb("#3c4666") * (1 + .16 * lp)[:, None], c)
    def lenc(P, N, b): q = (P - b["pusat"]) @ b["rangka"]; r, a = np.hypot(q[:, 0], q[:, 2]), np.arctan2(q[:, 0], q[:, 2]); c = np.tile(rgb("#a3adc0"), (len(P), 1)); k = np.clip((np.cos(4 * a) * .0055 + .0085 - r) / .0010, 0, 1) + g(r - .0170, .0011) + g(r - .0215, .0009) + g(np.sin(8 * a), .20) * (r > .010) * (r < .0165); return lerp(c, rgb("#3f4a63"), .75 * np.clip(k, 0, 1))
    def bilah_(P, N, b): R, c0 = b["lokal"]; q = (P - c0) @ R; zz, y = q[:, 2], q[:, 1]; c = np.where((np.abs(zz) < .0066)[:, None], rgb("#aab4cf"), rgb("#eef1fa")); c = np.where((zz < 0)[:, None], c * .93, c); k = (np.abs(zz) < .0062) & (y < .36) & (y > .12); return lerp(c, rgb("#7f8bb0"), .7 * np.clip(g(np.abs(zz) - .0030 * np.abs(np.sin((y - .12) * 65)), .0011), 0, 1) * k)
    def sarung_(P, N, b): R = rangka_pedang(); g0 = MULUT - T_SARUNG * TSU; q = (P - g0) @ R; zz, y = q[:, 2], q[:, 1]; c = np.tile(rgb("#4a3a34"), (len(P), 1)) * (1 + .12 * np.sin(zz * 420 + 3 * np.sin(y * 22)))[:, None]; return lerp(c, rgb("#2a1f1c"), .7 * g(np.abs(zz) - .013 - .002 * np.sin(y * 9), .0010))
    def perisai_(P, N, b):
        R, c0 = b["lokal"]; q = (P - c0) @ R; r = np.hypot(q[:, 0], q[:, 1]) / R_PERISAI; a = np.arctan2(q[:, 0], q[:, 1]); af = (a + math.pi / 4) % (math.pi / 2) - math.pi / 4; c = np.tile(rgb("#33364a"), (len(P), 1)) * (1.06 - .24 * r + .10 * np.sin(q[:, 0] * 60 + q[:, 1] * 45))[:, None]; X_, Y_ = np.abs(r * np.sin(af)), r * np.cos(af); BS = besi(.24 + .30 * (q[:, 1] / R_PERISAI) + .22 * (q[:, 0] / R_PERISAI) + .10)
        lb = np.interp(Y_, [.26, .40, .62, .70, .80, .88], [.030, .046, .026, .070, .034, .0]); k = np.clip((lb - X_) / .008 + .5, 0, 1); ph2 = np.abs(af) - math.pi / 4; X2, Y2_ = np.abs(r * np.sin(ph2)), r * np.cos(ph2)
        for cx, cy, rr, w_ in ((.150, .520, .105, .020), (.205, .735, .080, .017), (.090, .70, .060, .014)): dd = np.hypot(X_ - cx, Y_ - cy); k = np.maximum(k, np.clip((w_ * (1.25 - .9 * np.clip((X_ - cx + .4 * (Y_ - cy)) / rr, -1, 1) * .5) - np.abs(dd - rr)) / .008 + .5, 0, 1) * ((X_ - cx) * .8 + (Y_ - cy) * -.6 > -rr * .75))
        lb2 = np.interp(Y2_, [.28, .40, .56, .62, .78], [.0, .018, .012, .045, .0]); k = np.maximum(k, np.clip((lb2 - X2) / .008 + .5, 0, 1)); k = np.maximum(k, np.clip((.020 - np.abs(r - .455)) / .008 + .5, 0, 1) * (np.abs(af) > .28)); k = np.maximum(k, np.clip((r - .845) / .008 + .5, 0, 1)); c = lerp(c, rgb("#14151f"), .75 * np.clip(1 - np.abs(k - .5) * 2.2, 0, 1)); return lerp(c, BS, k) * (1 - .35 * np.clip(1 - np.abs(k - .35) * 4, 0, 1))[:, None]
    def puncak_(P, N, b): R, c0 = b["lokal"]; q = (P - c0) @ R; r, a = np.hypot(q[:, 0], q[:, 1]) / R_PERISAI, np.arctan2(q[:, 0], q[:, 1]); c = besi(.36 + 1.4 * q[:, 1] / R_PERISAI + .9 * q[:, 0] / R_PERISAI); st = .215 * (.42 + .58 * np.abs(((a / (TAU / 5)) % 1) * 2 - 1) ** 1.4); f = np.where(((a / (TAU / 10)) % 1 < .5), 1.12, .80); c = np.where((r < st)[:, None], np.clip(c * f[:, None], 0, 1), c * .86); return lerp(c, rgb("#33364a"), .85 * g(r - st, .010))
    def kayu_(P, N, b): R, c0 = b["lokal"]; q = (P - c0) @ R; c = np.tile(rgb("#5b4335"), (len(P), 1)) * (1 + .13 * np.sin(q[:, 0] * 300 + 4 * np.sin(q[:, 1] * 18)))[:, None]; return lerp(c, rgb("#2c1f18"), .8 * g((q[:, 0] / .052 + .5) % 1 - .5, .030))
    ph = pelat(True, .0052, 1, ((-.62, .30), (.62, .30))); pn = pelat(True, .0050, 1, ((-.66, .34), (.66, .34)))
    for n, f in dict(zirah_dada=dada_z, kerah_besi=kerah_b, pelat_leher=pleher, tunik=tunik_, bahu_besi=bahu_, bilah_bahu=pelat(True, .0050, 1, ((-.72, .5), (.72, .5))), siku=siku_, tabung_besi=tabung_, pelat_lengan=lengan_p, pelat_tangan=pelat(False), tangan=tangan_, kulit=kulit_, kulit_kantong=kantong_, rok=rok_c, celemek=cel, pelat_pinggang=pelat(True, .0050), pelat_pinggul_0=pn, pelat_pinggul_1=pn, pelat_pinggul_2=ph, ketat=ketat_, lutut=lutut_, lutut_bawah=pelat(True, .0050), pelindung_kering=kering, sepatu_besi=sep, sirip=lambda P, N, b: (lambda u, v: tepi(besi(.25 + .3 * v + .12 * u), (1 - v) * .060, .012))(*b["uvp"].T), pergelangan=pelat(True, .0046), tudung=tudung_, jubah=jubah_, lencana=lenc, bilah=bilah_, sarung_kayu=sarung_, perisai=perisai_, puncak=puncak_, kayu=kayu_).items(): cat_fungsi(n, f)

def bentuk():
    warna(); kulit(); rambut_talia(); atasan("tunik", perempuan=True, longgar=.0025, lengan=.300, r0=.0475, r1=.0350, y_bawah=.835, y_leher=1.202, leher="tegak"); t = TK.B[-1]; t["rapat"] = 1.5; c = t["V"][t["T"]].mean(1); buang(t, (ZD(c) < -.004) & (c[:, 1] > yb(c) + .014) & (c[:, 1] < 1.135) & (np.minimum(lubang_lengan(c, -1), lubang_lengan(c, 1)) > .006))          # badan di bawah zirah dibuang
    zirah_dada(); kerah_besi(); bahu_besi(); mantel(); sabuk2(); rok_(); pinggang_besi(); kaki_besi(); tangan(warna="tangan"); pedang_panjang(); perisai()

from jurus import gerak, EFEK_SENDIRI
