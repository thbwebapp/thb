# Aurelia - ksatria berzirah perak bersayap dan berjubah putih, dibuat dari gambar turnaround (depan, samping, belakang).
from alat import *; from tokoh_ukuran import *
NAMA = "Aurelia"; VERSI = "1.1"
UKURAN = dict(tinggi=1.72, kepala=.875, kaki=1.18, badan=1.05, lengan=1.11, bahu=1.03, pinggul=1.0)
EFEK = dict(utama="#ffc94f", terang="#fff2c4", kedua="#6fb6ff", percik="#ffffff", inti="#ffffff")
sin, cos, rad = math.sin, math.cos, math.radians
Z_ = A(0, 0, 1); BADAN = lambda V: satu(len(V), "badan")

# ================================================================= rambut
def rambut_aurelia():
    rambut_dasar((30, 22, 4, -20, -44, -50)); g = np.random.default_rng(9); wl = w_rambut_panjang
    for i, az in enumerate(np.linspace(70, 290, 17)):                       # lapisan atas disisir ke belakang
        s = 1 if az < 180 else -1; a_ = az if az < 180 else 360 - az; j = g.uniform(-1, 1, 2); e = -6 + 6 * j[0]; rambut("rambut_ats", [bl(s * (a_ * .30 + 6), 86, .0100), bl(s * (a_ * .62 + 14), 72, .0110), bl(s * (a_ * .88 + 8), 54, .0105), bl(s * a_, 33, .0095), bl(s * a_, 12, .0080), bl(s * (a_ + 3 * j[1]), e, .0040)], [.005, .015, .023, .028, .028, .017], [.003, .007, .009, .011, .010, .002], 19, bobot_=kep)
    for i, az in enumerate(np.linspace(80, 280, 19)):                       # rambut panjang bergelombang di punggung
        j = g.uniform(-1, 1, 4); a = rad(az); b = rad(az + 6 * j[0]); sx, cz = sin(b), cos(a); r = lambda y, k: A(sin(a) * .1165 * k, y, -.010 + cos(a) * .124 * k); ye = .955 + .030 * j[1] + .05 * abs(sx); pt = [bl(az, 26, -.002), bl(az, 2, .003), r(1.288, 1.04), A(sx * .118, 1.215, -.060 - .062 * abs(cz))]; fz = g.uniform(0, TAU)
        for t in (.22, .42, .62, .80, .93, 1.0): y = 1.215 + (ye - 1.215) * t; q = .016 * sin(fz + 7.5 * t) * t ** .5; pt.append(A(sx * (.116 + .050 * t) + q * .9, y, -.132 - .034 * t - .018 * abs(cz) - q * .6 - (.012 * j[2] if t > .9 else 0)))
        rambut("rambut_blk", pt, [.016, .026, .028, .028, .026, .025, .023, .019, .012, .0007], [.006, .011, .013, .013, .012, .011, .010, .008, .006, .0007], 27, bobot_=wl)
    for sd in (-1, 1):
        for (a0, a1, x, y, w, up) in ((9, 20, .0360, 1.330, .0110, .002), (16, 31, .0550, 1.322, .0150, .004), (25, 43, .0740, 1.302, .0160, .002), (34, 55, .0890, 1.272, .0160, .005)):          # belah tengah
            z = -.010 + .1215 * math.sqrt(max(0, 1 - (x / .1165) ** 2)) * math.sqrt(max(.2, 1 - ((y - 1.366) / .150) ** 2)) + .004; rambut("poni", [bl(sd * a0 * .25, 80, .0085), bl(sd * a0 * .60, 67, up + .0065), bl(sd * (a0 * .95), 54, up + .0085), bl(sd * (a0 * .45 + a1 * .55), 38, up + .0100), bl(sd * a1, 19, up + .0080), (sd * x * 1.04, y + .024, z + .005), (sd * x, y, z - .001)], [.004, w * .6, w * .95, w * 1.16, w * 1.12, w * .74, .0006], [.002, .006, .008, .010, .009, .006, .0006], 21, bobot_=kep)
        t = "juntai_kanan" if sd < 0 else "juntai_kiri"; tulang(t, "kepala", (sd * .100, 1.240, .058), (-sd * .02, -.15, .05), 58, 5.0, .7, 28); TK.KAKU.add(t); ws = lambda V, t=t: campur(kep(V), satu(len(V), t), sst(-V[:, 1], -1.25, -1.15))
        rambut("rambut_smp", [bl(sd * 34, 74, .008), bl(sd * 50, 52, .014), bl(sd * 60, 22, .015), (sd * .1080, 1.325, .058), (sd * .1080, 1.262, .064), (sd * .0980, 1.205, .080), (sd * .0900, 1.160, .108), (sd * .0980, 1.122, .124), (sd * .0900, 1.090, .132), (sd * .0720, 1.072, .136), (sd * .0660, 1.050, .138)], [.005, .016, .021, .0190, .0175, .0160, .0150, .0130, .0105, .0070, .0006], [.003, .009, .011, .010, .009, .008, .008, .007, .006, .004, .0006], 34, bobot_=ws)
        rambut("rambut_smp", [bl(sd * 66, 40, .010), bl(sd * 74, 14, .013), (sd * .1200, 1.300, .034), (sd * .1220, 1.240, .032), (sd * .1180, 1.190, .044), (sd * .1240, 1.150, .052), (sd * .1160, 1.118, .062)], [.012, .017, .0160, .0140, .0115, .0080, .0006], [.006, .009, .009, .008, .007, .005, .0006], 22, bobot_=ws)
        rambut("rambut_smp", [bl(sd * 80, 34, .012), bl(sd * 86, 10, .015), (sd * .1420, 1.300, .000), (sd * .1480, 1.250, .004), (sd * .1420, 1.205, .010)], [.007, .0095, .0075, .0060, .0006], [.005, .006, .005, .005, .0006], 14, bobot_=kep)
    rambut_kepang(ekor=False)
    c = A(0, 1.352, -.158); V, T, _ = elip_jaring(c, (.044, .044, .030), None, 10, 16); V, T, N, _ = normal_halus(V, T); bagian("sanggul", V, T, N, kep(V), "rambut", uv=np.column_stack([np.full(len(V), .5), V[:, 1]]), tex="rambut", garis=.0013)
    for r_, n_, sz, dz, of in ((.041, 11, 1.0, 0, 0), (.0195, 7, .78, -.019, .3)):       # sanggul berkepang: dua lingkaran untaian
        for i in range(n_ * 2):
            a = TAU * i / (n_ * 2) + of; k = 1 if i % 2 else -1; d = A(cos(a), sin(a), 0); tg = A(-sin(a), cos(a), 0); p = c + d * (r_ + k * .0058 * sz) + A(0, 0, dz - .014); o = nrm(d * .45 + A(0, 0, -1)); ar = nrm(tg * .86 + d * k * .50); s2 = nrm(np.cross(ar, o)); R = np.stack([s2, ar, np.cross(s2, ar)], 1); V, T, _ = elip_jaring(p, (.0105 * sz, .0190 * sz, .0120 * sz), R, 7, 9); V, T, N, _ = normal_halus(V, T); bagian("sanggul", V, T, N, kep(V), "rambut", uv=np.column_stack([np.clip(.5 + (V - p) @ s2 / (.024 * sz), .05, .95), V[:, 1]]), tex="rambut", garis=.0011)
def sayap(nama, p0, d0, d1, n_, pj, lb, W, warna, tebal=.0060, mulai=.18, garis=.0011, lengkung_=.16, m=13, luar_=None):
    """kipas bulu: dari arah d0 (bulu terpanjang) ke d1 (terpendek); pj = (panjang awal, akhir), lb = setengah lebar"""
    d0, d1 = nrm(A(*d0)), nrm(A(*d1)); nn = nrm(np.cross(d1, d0)); nn = nn if nn[2] + .3 * abs(nn[0]) > 0 else -nn
    for i in range(n_):
        t = i / max(1, n_ - 1); d = nrm(d0 * (1 - t) + d1 * t); s = nrm(np.cross(nn, d)); s = s if s @ d0 > 0 else -s; L_ = pj[0] + (pj[1] - pj[0]) * t; a = p0 + d * L_ * mulai * (.4 + .6 * t) + nn * (.0030 * (n_ - i) / n_); P_ = [a, a + d * L_ * .30 + s * L_ * -.02, a + d * L_ * .62 + s * L_ * lengkung_ * .30, a + d * L_ + s * L_ * lengkung_]; w = lb * (1 - .22 * t); P_ = P_ if luar_ is None else [keluarkan(p, luar_, .0075 + .0030 * (n_ - i) / n_) for p in P_]; jaring(nama, helai(P_, [w * .50, w * .95, w * 1.08, w * 1.10, w * 1.0, w * .72, .0010], [tebal * .6, tebal, tebal, tebal * .9, tebal * .7, tebal * .5, .0008], lambda p: nn, m, 7, .8), W, warna, garis=garis)
    return nn
def hiasan_kepala():
    f = lambda x, y: permukaan_z(muka_, x, y); J = []                       # mahkota tipis di dahi
    def pita(u, v): x = .074 * u; y = 1.3815 + .004 * abs(u) - (.0105 - .003 * abs(u)) * v; z = f(x, y); return A(x, y, z + .0022), nrm(A(x * .9, .05, z + .02))
    papan("mahkota", pita, 25, 3, .0032, "kepala", "perak", garis=.0008)
    def hias(u, v): h = .0200 * (1 - abs(u)) ** .8 + .0045; yt = 1.3880 + .0065 * (1 - abs(u)) * (1 - abs(u)); y = yt - h * v; x = .0235 * u; return A(x, y, f(x, y) + .0058 + .0018 * (1 - abs(u))), nrm(A(x * .9, .05, .12))
    papan("mahkota", hias, 15, 5, .0036, "kepala", "perak", garis=.0009); p = hias(0, .42)[0] + A(0, 0, .0030); jaring("permata", putar_jaring([(0, -.0072), (.0042, 0), (0, .0058)], p, 4, None, 0), "kepala", "permata", 25, garis=.0007)
    for sd in (-1, 1):                                                      # sayap kecil di belakang kepala
        p0 = bl(sd * 132, 17, .016); sayap("sayap_kepala", p0, (sd * .30, .84, -.42), (sd * .55, .10, -.80), 5, (.158, .090), .0150, "kepala", "bulu_putih", .0056); sayap("sayap_kepala", p0 + A(sd * .006, .000, .010), (sd * .32, .80, -.42), (sd * .55, .10, -.80), 4, (.090, .056), .0140, "kepala", "bulu_biru", .0060)

# ================================================================= baju dalam biru, korset putih, zirah dada
PERUT = kerucut([(1.00, .117, .103, .013), (.93, .1150, .1015, .011), (.88, .1175, .1030, .009), (.83, .1280, .1130, .006), (.77, .1420, .1270, .004), (.70, .158, .144, .002)])
ZD = dada_(True, .0125).atau(elips((0, 1.028, .066), (.080, .052, .046)), .04)
def yb(P): x, z = np.abs(P[..., 0]), P[..., 2]; d = np.where(z > 0, .938 + .040 * np.clip(x / .100, 0, 1) ** .8, .962 - .012 * np.clip(1 - x / .1, 0, 1)); return d
def lubang_lengan(P, sd): n = "kanan" if sd < 0 else "kiri"; b, d = SENDI[n][0], ARAH[n]; return kapsul(b - A(sd * .012, .010, 0) + d * -.004, b + d * .22, .0610, .0560)(P)
def zirah_dada():
    pt = [lambda P: P[..., 1] - yb(P), lambda P: mx(np.hypot(P[..., 0] / 1.1, P[..., 2] + .008) - .080, 1.08 - P[..., 1]), lambda P: lubang_lengan(P, -1), lambda P: lubang_lengan(P, 1), lambda P: 1.158 - P[..., 1]]
    kain_tipis("zirah_dada", ZD, pt, BADAN, "zirah_dada", "zirah_dalam", h=.0105, tebal=.0070, rapat=1.7, garis=.0016); z = permukaan_z(ZD, 0, 1.058); p = A(0, 1.058, z + .0025)
    jaring("permata", putar_jaring([(0, -.0165), (.0088, .001), (0, .0165)], p, 4, None, 0), "badan", "permata", 25, garis=.0008); jaring("emas_dada", pipa([p + A(cos(a) * .0122, sin(a) * .0225, .0004) for a in (math.pi / 2, math.pi / 4 * 3.2, math.pi, math.pi * 1.3, math.pi * 1.5, math.pi * 1.7, 0, math.pi * .2)], .0018, m=6, acuan=lambda p: Z_, tutup=True, halus=False), "badan", "emas", garis=.0007)
    P_ = [keluarkan(A(x, float(yb(A(x, 0, 1.0 if z > 0 else -1.0))) + .0035, z), ZD, .0035) for x, z in [(sin(t) * .13, cos(t) * .12) for t in np.linspace(0, TAU, 60, endpoint=False)]]; jaring("emas_dada", pipa(P_, .0050, m=7, acuan=keluar, tutup=True, pipih=.7), "badan", "emas", garis=.0010)
def kerah_besi():
    th = np.linspace(0, TAU, 56, endpoint=False); fr = np.exp(-(((th + math.pi) % TAU - math.pi) / .55) ** 2); V = []
    for y, a, b, dz in ((1.176, .0610, .0610, 0), (1.179, .0645, .0645, 0), (1.160, .0700, .0710, .010), (1.142, .0830, .0830, .018), (1.127, .1000, .0970, .028), (1.121, .0990, .0960, .029), (1.130, .0840, .0820, .022)): V.append(np.stack([a * np.sin(th), y - dz * fr * .9, -.008 + b * np.cos(th) + fr * dz * .55], 1))
    V = np.concatenate(V); T = kisi(7, 56, True); T = pal(V - A(0, 1.15, -.008), T); jaring("kerah_besi", (V, T, np.zeros((len(V), 2))), lambda V: campur(BADAN(V), satu(len(V), "kepala"), .06 * sst(V[:, 1], 1.14, 1.18)), "kerah_besi", 45, garis=.0014, rapat=1.4)

# ================================================================= pelindung bahu bersayap, siku, lengan, tangan
def bahu_besi():
    for n, sd in SISI:
        b, d, o = SENDI[n][0], ARAH[n], NORM[n]; t = tulang(f"zirah_bahu_{n}", f"bahu_{n}", b); TK.KAKU.add(t); L_ = nrm(d * .96 - o * .26); O = nrm(o - L_ * (o @ L_))
        def ktb(prof, lb, sd=sd, b=b, L_=L_, O=O):
            S_, R_ = zip(*prof)
            def f(u, v): s, r = np.interp(v, np.linspace(0, 1, len(S_)), S_), np.interp(v, np.linspace(0, 1, len(R_)), R_); a = u * lb; q = O * cos(a) + Z_ * sin(a); s2 = s + .012 * (1 - abs(u)) * v * (v > .5); k = np.gradient(np.array(R_)) ; return b + L_ * s2 + q * r - O * .002, nrm(q + L_ * .25 * (.5 - v))
            return f
        papan("bahu_besi", ktb(((-.052, .056), (-.030, .0745), (.000, .0845), (.032, .0880), (.058, .0900), (.074, .0985)), 1.38), 21, 13, .0055, t, "bahu_besi", 50, uk=(.115, .126), garis=.0016, rapat=1.6)
        papan("bahu_besi", ktb(((.056, .0800), (.080, .0825), (.106, .0835)), 1.12), 17, 5, .0045, t, "bilah_bahu", 50, uk=(.090, .050), garis=.0014); papan("bahu_besi", ktb(((.094, .0740), (.118, .0765), (.140, .0775)), 1.02), 17, 5, .0045, t, "bilah_bahu", 50, uk=(.078, .046), garis=.0014)
        sf = ktb(((-.034, .0640), (-.050, .0860), (-.060, .1060), (-.060, .1200)), .92); e_ = 1e-3; papan("sirip_bahu", lambda u, v, sf=lambda u, v, q=sf: q((-.36 + .60 * u) / .92, v), L_=L_: (sf(u, v)[0], (lambda q: q if q @ L_ < 0 else -q)(nrm(np.cross(sf(u + e_, min(1, v + e_))[0] - sf(u - e_, min(1, v + e_))[0], sf(u, min(1, v + 2 * e_))[0] - sf(u, max(0, min(1, v + 2 * e_) - 4 * e_))[0])))), 17, 7, .0060, t, "sirip", 60, uk=(.090, .060), garis=.0014)      # sirip emas pelindung leher
        p0 = A(sd * .1180, 1.0980, .0920); dome = kapsul(b - L_ * .035, b + L_ * .055, .0860, .0930); dome2 = dome.tebal(.0095); nw = sayap("sayap_bahu", p0 + A(sd * .004, .002, -.004), (sd * .44, .82, -.42), (sd * .88, .02, -.34), 6, (.235, .120), .0195, t, "bulu_putih", .0070, luar_=dome); sayap("sayap_bahu", p0 + A(0, 0, .010), (sd * .52, .76, -.36), (sd * .92, -.04, -.24), 5, (.135, .078), .0170, t, "bulu_emas", .0074, luar_=dome2)
        nd = nrm(A(sd * .22, .08, 1)); R = np.stack([nrm(np.cross(nd, A(0, 0, 1) if abs(nd[2]) < .9 else A(0, 1, 0))), nd, nrm(np.cross(nrm(np.cross(nd, A(0, 1, 0))), nd))], 1); pm = p0 + nd * .004
        jaring("lencana", putar_jaring([(0, -.006), (.0270, -.006), (.0292, -.002), (.0275, .0045), (.0235, .0050), (.0225, .0030), (.0120, .0062), (0, .0072)], pm, 28, R), t, "lencana", 40, garis=.0013, pusat=pm, rangka=R)
        for s_, r_ in ((.166, .0480),): jaring("tali_kulit", pipa([b + d * s_ + (o * cos(a) + Z_ * sin(a)) * r_ for a in np.linspace(0, TAU, 24, endpoint=False)], .0085, m=8, acuan=lambda p, d=d: d, tutup=True, pipih=.55), lambda V, sd=sd: w_lengan(V, sd), "kulit_coklat", garis=.0010)
        # siku
        c = SENDI[n][1]; R2 = np.stack([o, d, np.cross(o, d)], 1); s_ = elips(c + o * .010, (.0530, .0500, .0540), None); f0 = Bentuk(lambda P, c=c, o=o, d=d: (lambda q: np.maximum(np.sqrt(((q @ o - .008) / .0515) ** 2 + ((q @ d) / .0560) ** 2 + (q[..., 2] / .0545) ** 2) - 1, -1) * .050 - .0060 * np.exp(-((q @ d) / .007) ** 2) * sst(q @ o, .0, .03))(P - c), c - .075, c + .075); padat("siku", f0.dan(medan(lambda P, c=c, o=o: -((P - c) @ o) - .006 + .10 * np.clip(np.abs(P[..., 2]) - .030, 0, 1), c - .1, c + .1)), .0034, 1700, lambda V, n=n: campur(satu(len(V), f"lengan_atas_{n}"), satu(len(V), f"lengan_bawah_{n}"), np.full(len(V), .5)), "siku", garis=.0014, pusat=c, sumbu=(o, d), rapat=1.3)
        # lengan bawah
        w = lambda V, sd=sd: w_lengan(V, sd); pr = lambda s: float(np.interp(s, [.23, .27, .32, .375, .39], [.0430, .0410, .0365, .0310, .0315])); jaring("tabung_lengan", putar_jaring([(pr(s) - (.008 if k in (0, 6) else 0), s) for k, s in enumerate((.238, .239, .27, .31, .35, .384, .385))], b, 24, arah(d)), w, "tabung_besi", 40, garis=.0012)
        for s_ in (.268, .352): jaring("tali_kulit", pipa([b + d * s_ + (o * cos(a) + Z_ * sin(a)) * (pr(s_) + .0010) for a in np.linspace(0, TAU, 24, endpoint=False)], .0066, m=8, acuan=lambda p, d=d: d, tutup=True, pipih=.55), w, "kulit_coklat", garis=.0009)
        def g(u, v, b=b, d=d, o=o): s = .236 - .030 * (1 - abs(u)) * (1 - v) + (.388 - .236) * v; a = u * (1.30 - .18 * v); q = o * cos(a) + Z_ * sin(a); return b + d * s + q * (pr(max(.23, s)) + .0052 + .0150 * (1 - v) ** 2.5 + .0050 * v ** 6), q
        papan("pelat_lengan", g, 17, 10, .0046, w, "pelat_lengan", 50, uk=(.050, .150), garis=.0014, rapat=1.5)
        def h(u, v, n=n, d=d, o=o): p = SENDI[n][2] + d * (.002 + .050 * v); a = u * (1.05 - .30 * v); q = o * cos(a) + Z_ * sin(a); return p + o * -.005 + q * (.0275 - .0045 * v) + Z_ * .011 * sin(a), q
        papan("pelat_tangan", h, 13, 6, .0036, f"tangan_{n}", "pelat_tangan", 50, uk=(.030, .050), garis=.0011)

# ================================================================= pinggang ke bawah
PB_ = [(.90, .120, .106, .010), (.84, .133, .119, .006), (.78, .147, .133, .003), (.70, .168, .155, .001), (.60, .200, .187, -.002), (.50, .238, .224, -.006), (.40, .272, .258, -.010), (.30, .300, .285, -.012)]
PL_ = PB_
def pada(prof, th, y, g=0.0):
    Y = [p[0] for p in prof][::-1]; a, b, z = (float(np.interp(y, Y, [p[i] for p in prof][::-1])) for i in (1, 2, 3)); n = nrm(A(sin(th) / a, 0, cos(th) / b)); return A(a * sin(th), y, z + b * cos(th)) + n * g, n
def xb(y): return np.interp(y, [.44, .55, .70, .84], [.172, .145, .108, .080])       # setengah bukaan depan rok biru
def d_buka(P): return mx(np.abs(P[..., 0]) - xb(P[..., 1]), -P[..., 2])
def d_belah(P): return mx(np.abs(P[..., 0]) - np.interp(P[..., 1], [.44, .650], [.034, -.002]), P[..., 2], P[..., 1] - .650)
def hem_b(P): th = np.abs(np.arctan2(P[..., 0], P[..., 2])); return np.interp(th, [0, .55, .85, 1.45, 2.2, 2.9, 3.15], [.470, .468, .480, .520, .505, .462, .455])
WK = lambda V: w_kain(V, .78, .62)
def rok_():
    n = 26
    def lp(th, y, v): u = (th / TAU * n + .5) % 1; return -.0045 + .0100 * v * np.where(u < .5, u * 2 - .5, 1.5 - u * 2)
    hw = lambda t: float(np.interp(abs((t + math.pi) % TAU - math.pi), [0, .45, .62, .85, 1.45, 2.2, 2.9, 3.15], [.556, .556, .440, .450, .488, .473, .430, .424])); V, T, N, U = tabung_kain(.845, hw, PB_, .0034, n * 6, 10, lp, 60); bagian("rok_putih", V, T, N, WK(V), "rok_putih", uv2=U, rapat=.9)
    lpb = lambda P: .0045 * sst(-P[..., 1], -.74, -.48) * np.sin(9 * np.arctan2(P[..., 0], P[..., 2]) + .5); f0 = kerucut(PB_).tebal(.0085); f = Bentuk(lambda P: f0(P) - lpb(P), f0.lo - .02, f0.hi + .02); kain_tipis("rok_biru", f, [d_buka, d_belah, lambda P: P[..., 1] - hem_b(P), lambda P: .845 - P[..., 1]], WK, "rok_biru", "rok_biru_dalam", h=.0120, tebal=.0055, rapat=1.3, garis=.0016)
    def tab(u, v): y = .836 - (.206 + .044 * (1 - abs(u))) * v; x = (.062 + .018 * v) * u; Y = [p[0] for p in PB_][::-1]; a, b, zc = (float(np.interp(y, Y, [p[i] for p in PB_][::-1])) for i in (1, 2, 3)); th = math.asin(x / a); return pada(PB_, th, y, .0120)
    papan("celemek", tab, 15, 13, .0048, WK, "celemek", 60, uk=(.080, .250), garis=.0015, rapat=1.4)
    def tabb(u, v): y = .800 - (.082 + .038 * (1 - abs(u))) * v; x = (.076 + .004 * v) * u; Y = [p[0] for p in PB_][::-1]; a = float(np.interp(y, Y, [p[1] for p in PB_][::-1])); return pada(PB_, math.pi - math.asin(x / a), y, .0150)
    papan("celemek", tabb, 15, 8, .0048, WK, "celemek_blk", 60, uk=(.080, .120), garis=.0015)
def pinggang_besi():
    for blk in (0, 1):                                                      # pelat depan dan belakang berujung lancip
        def f(u, v, blk=blk): y = .850 - (.050 + .036 * (1 - abs(u))) * v; return pada(PB_, math.pi * blk + u * .66, y, .0165 + .0045 * v)
        papan("pelat_pinggang", f, 17, 6, .0050, lambda V: w_kain(V, .74, .60, .8), "pelat_pinggang", 50, uk=(.090, .086), garis=.0014)
    for n, sd in SISI:                                                      # tiga pelat pinggul bertumpuk
        for i in (2, 1, 0):
            y0 = .856 - i * .070; lb = .46 + .035 * i; c0 = 1.12
            def f(u, v, y0=y0, lb=lb, i=i, sd=sd): y = y0 - (.092 + .012 * (i == 2) * (1 - abs(u))) * v + .010 * u * sd * -1 * v; return pada(PB_, sd * c0 + u * lb, y, .0190 + .0050 * (2 - i) + .0085 * v)
            papan("pelat_pinggul", f, 15, 7, .0052, lambda V: w_kain(V, .80, .60, .9), "pelat_pinggul_" + str(i), 50, uk=(.075 + .008 * i, .092), garis=.0015, sisi=sd, rapat=1.2)
def pita_lingkar(nama, yf, lebar, g, tebal, warna, nt=72):
    fb = kerucut(PB_ + [(1.00, .118, .104, .013)]); th = np.linspace(0, TAU, nt, endpoint=False); V = np.array([[pada([(1.0, .119, .105, .013)] + PB_, t, yf(t) + dy, g(t) + o)[0] for t in th] for dy, o in ((lebar / 2, -.012), (lebar / 2, tebal * .7), (lebar / 2 - .003, tebal), (-lebar / 2 + .003, tebal), (-lebar / 2, tebal * .7), (-lebar / 2, -.012))]).reshape(-1, 3); T = kisi(6, nt, True); jaring(nama, (V, pal(V - V.mean(0), T), np.zeros((len(V), 2))), lambda V: w_batang(V, .80, .90), warna, 60, garis=.0013, uv2=np.stack([np.tile(th / TAU, 6), np.repeat([1, 1, .8, -.8, -1, -1], nt)], 1), rapat=1.8)
Y2 = lambda t: .836 - .040 * sin(t - .10)
def sabuk2():
    pita_lingkar("sabuk", lambda t: .874, .030, lambda t: .0030, .0055, "sabuk"); g2 = lambda t: .0080 + .0195 * float(sst(-Y2(t), -.862, -.838)); pita_lingkar("sabuk", Y2, .028, g2, .0052, "sabuk"); PR2 = [(1.0, .119, .105, .013)] + PB_
    for t, y, g, r_ in ((-.50, Y2(-.50), .016, .0165), (.72, Y2(.72), .037, .0125), (math.pi + .45, .874, .012, .0130), (math.pi - .42, Y2(math.pi - .42), .036, .0150)):
        p, n_ = pada(PR2, t, y, g); R = bingkai(n_); jaring("gesper", gabung(pipa([p + R @ A(cos(a) * r_, sin(a) * r_, 0) for a in np.linspace(0, TAU, 20, endpoint=False)], .0028, m=6, acuan=lambda _p, n_=n_: n_, tutup=True), elip_jaring(p, (r_ * .55, r_ * .55, .0040), R, 6, 10), *[elip_jaring(p + R @ A(cos(a) * r_, sin(a) * r_, .001), (.0036, .0036, .0034), R, 5, 7) for a in np.arange(4) * TAU / 4 + .4]), lambda V, p=p: w_batang(np.tile(p, (len(V), 1)), .80, .90), "emas", garis=.0008)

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

# ================================================================= tudung punggung dan jubah dari bahu kiri
def jubah():
    f = dada_(True, .0200).atau(bahu_(.066, .100, 1.092), .03); G = []; n, m = 15, 41
    for j in range(n):
        v = j / (n - 1); B_ = []
        for i in range(m):
            u = 2 * i / (m - 1) - 1; a = abs(u); s = np.sign(u); yt = np.interp(a, [0, .35, .62, .80, 1], [1.158, 1.160, 1.170, 1.160, 1.118]); yl = np.interp(a, [0, .30, .55, .72, .88, 1], [1.030, 1.050, 1.092, 1.128, 1.118, 1.092]); x = np.interp(a, [0, .35, .62, .80, 1], [0, .060, .100, .108, .112 - .012 * v]) * (1 + .10 * v * (a < .7)); z = np.interp(a, [0, .35, .62, .80, 1], [-.135, -.125, -.062, .030, .082]); y = yt + (yl - yt) * v; lp = .0065 * sin(v * 15.5 + 1.2 * a) * sst(1 - a, .0, .35); B_.append(keluarkan((s * x, y, z), f, .0050 + .0065 * (1 - a) + lp))
        G.append(B_)
    G = np.array(G); G[1:-1] = (G[:-2] + 2 * G[1:-1] + G[2:]) / 4; G[:, 1:-1] = (G[:, :-2] + 2 * G[:, 1:-1] + G[:, 2:]) / 4; lembar("tudung", G[:, ::-1], .0050, BADAN, "tudung", garis=.0014)
    nu, nv = 29, 33; at = lambda u: A(.070 + .106 * u, 1.142 - .036 * u, -.092 + .066 * u); bw = lambda u: A(.120 + .290 * u, .520 + .030 * sin(math.pi * u) + .045 * u ** 3, -.345 + .070 * u); G = np.zeros((nv, nu, 3))
    for j in range(nv):
        v = j / (nv - 1)
        for i in range(nu): u = i / (nu - 1); p = at(u) * (1 - v) + bw(u) * v; p = p + A(.020 * sin(math.pi * v) * u, 0, -.030 * sin(math.pi * v ** .8)); lp = sin(u * TAU * 2.6 + .6 + .7 * v) * (.0085 + .0165 * v) + .006 * sin(u * TAU * 5.1 + 2 * v) * v; p = p + nrm(A(.25, .1, -1)) * lp + A(.030, 0, .050) * u ** 4 * v ** 2; G[j, i] = p
    B1 = [G[int(k * (nv - 1)), nu // 4] for k in (0, .34, .67, 1)]; B2 = [G[int(k * (nv - 1)), nu * 3 // 4] for k in (0, .34, .67, 1)]; ib = ["zirah_bahu_kiri"] * 0 + ["badan", "badan"]
    for k in range(3):
        for q, B_ in enumerate((B1, B2)): ib[q] = tulang(f"jubah_{'dalam' if q == 0 else 'luar'}_{k + 1}", ib[q], B_[k] if k else B_[0] + A(0, -.03, 0), B_[k + 1] - B_[k], (24, 19, 15)[k], 3.6, .75, (42, 44, 46)[k], batas=("badan", -.03, -1) if k < 2 else None); TK.KAKU.add(ib[q])
    uv = lambda V: np.array([np.unravel_index(np.argmin(((G - p) ** 2).sum(2)), (nv, nu)) for p in V], float) / [nv - 1, nu - 1]
    def w(V):
        q = uv(V); v, u = q[:, 0], q[:, 1]; s = sst(u, .20, .80); W = BADAN(V)
        for k in range(3): W = campur(W, campur(satu(len(V), f"jubah_dalam_{k + 1}"), satu(len(V), f"jubah_luar_{k + 1}"), s), sst(v, (.02, .26, .58)[k], (.16, .44, .76)[k]))
        return W
    lembar("jubah", G, .0052, w, "jubah", garis=.0017, rapat=1.1)

# ================================================================= pedang panjang: satu di sarung, satu di tangan (bergantian tampil)
def ramping_(J, tsu, k=.80):                                             # gagang ramping di telapak supaya jari melingkar penuh
    V = np.array(J[0], float); r = np.hypot(V[:, 0], V[:, 2]); q = np.where(V[:, 1] < tsu + .002, k + (1 - k) * sst(r, .0175, .027), 1.0); V[:, 0] *= q; V[:, 2] *= q; return (V, *J[1:])
def rangka_tangan():
    R, c = rangka_genggam("kanan", MIRING, TSU - .042); return R, SENDI["kanan"][2] + c
def bagian_pedang():
    """jaring lokal: titik genggam = 0"""
    k = 20; t = np.linspace(0, 1, k); y = TSU + .010 + BIL * t; L_ = .0215; w = L_ * np.interp(t, [0, .82, .94, 1], [1, .84, .52, .02]); V = []
    for i in range(k): V += [(0, y[i], w[i]), (.0034, y[i], w[i] * .30), (.0022, y[i], 0), (.0034, y[i], -w[i] * .30), (0, y[i], -w[i]), (-.0034, y[i], -w[i] * .30), (-.0022, y[i], 0), (-.0034, y[i], w[i] * .30)]
    V = np.array(V); T = np.concatenate([kisi(k, 8, True), [(0, a, a + 1) for a in range(1, 7)], [((k - 1) * 8, (k - 1) * 8 + a + 1, (k - 1) * 8 + a) for a in range(1, 7)]]); bil = (V, pal(V - V.mean(0), T), np.zeros((len(V), 2)))
    E_ = lambda pr, seg, a=.90, b=1.08: (lambda J: (J[0] * A(a, 1, b), J[1], J[2]))(putar_jaring(pr, (0, 0, 0), seg)); gag = E_([(0, -.124), (.0118, -.123), (.0126, -.08), (.0116, -.02), (.0122, .04), (.0132, .074), (0, .075)], 16)
    em = [E_([(0, -.168), (.0060, -.166), (.0175, -.148), (.0120, -.130), (.0135, -.124), (.0130, -.119), (0, -.118)], 8, .72, 1.05), E_([(.008, .066), (.0160, .067), (.0170, .080), (.008, .081)], 14)]
    for s in (-1, 1):                                                       # palang bersayap
        P_ = [A(0, TSU - .004, 0), A(0, TSU - .008, s * .030), A(0, TSU - .004, s * .058), A(0, TSU + .012, s * .084)]; em.append(helai(P_, [.0165, .0110, .0105, .0135], [.0070, .0060, .0052, .0040], lambda p: A(1, 0, 0), 12, 8, 1.0)); em.append(helai([A(0, TSU + .006, s * .012), A(0, TSU + .022, s * .030), A(0, TSU + .034, s * .040)], [.0070, .0065, .0006], [.0050, .0042, .0006], lambda p: A(1, 0, 0), 8, 7, 1.0))
    em.append(helai([A(0, TSU - .022, 0), A(0, TSU, 0), A(0, TSU + .030, 0), A(0, TSU + .056, 0)], [.0080, .0190, .0140, .0006], [.0085, .0095, .0078, .0006], lambda p: A(1, 0, 0), 10, 8, 1.0)); gm = [putar_jaring([(0, -.0105), (.0062, 0), (0, .0105)], (s * .0078, TSU + .004, 0), 4) for s in (-1, 1)] + [putar_jaring([(0, -.0085), (.0050, 0), (0, .0085)], (s * .0100, -.148, 0), 4) for s in (-1, 1)]
    return bil, gag, gabung(*em), gabung(*gm)
def pedang_panjang():
    R, o = rangka_pedang(), MULUT; tulang("sarung", "pinggul", o); TK.KAKU.add("sarung"); g0 = o - T_SARUNG * TSU; tulang("pedang_sarung", "sarung", g0); TK.KAKU.add("pedang_sarung"); Rt, ct = rangka_tangan(); tulang("pedang_tangan", "tangan_kanan", ct); TK.KAKU.add("pedang_tangan"); TK.SKALA.update(pedang_sarung=lambda h: h < .5, pedang_tangan=lambda h: h >= .5)
    bil, gag, em, gm = bagian_pedang(); gag, em = ramping_(gag, TSU), ramping_(em, TSU); ps = lambda J, R, c: (J[0] @ R.T + c, J[1], J[2])
    for nm, Rr, c, t in (("sarung", R, g0, "pedang_sarung"), ("tangan", Rt, ct, "pedang_tangan")):
        if nm == "tangan": jaring("bilah", ps(bil, Rr, c), t, "bilah", 25, garis=.0011, lokal=(Rr, c))
        jaring("gagang", ps(gag, Rr, c), t, "gagang", garis=.0011, lokal=(Rr, c)); jaring("emas_pedang", ps(em, Rr, c), t, "emas", 45, garis=.0010); jaring("permata", ps(gm, Rr, c), t, "permata", 25, garis=.0006)
    ya, yb_ = TSU + .012, TSU + .012 + BIL + .034; n_ = 22
    def sr(a, b, w0, d0, n=10, k=1.0): q = np.linspace(a, b, n); wd = np.interp(q, [ya, yb_ - .075, yb_ - .035, yb_], [w0, w0 * .84, w0 * .66, .002]) * k; return helai([(0, y, 0) for y in q], list(wd), list(np.interp(q, [ya, yb_ - .035, yb_], [d0, d0 * .85, .002]) * k), lambda p: A(1, 0, 0), n, 10, 1.0)
    jaring("sarung_pedang", ps(sr(ya, yb_ - .040, .0270, .0125, 18), R, g0), "sarung", "sarung_putih", 60, garis=.0013, rapat=1.7); jaring("sarung_emas", gabung(ps(sr(ya - .002, ya + .020, .0270, .0125, 5, 1.14), R, g0), ps(sr(yb_ - .078, yb_ + .002, .0270, .0125, 10, 1.14), R, g0)), "sarung", "emas", 50, garis=.0010); jaring("permata", ps(gabung(*[putar_jaring([(0, -.0120), (.0065, 0), (0, .0120)], (s * .0115, y, 0), 4) for s in (-1, 1) for y in (ya + .075, yb_ - .045)]), R, g0), "sarung", "permata", 25, garis=.0006)

# ================================================================= warna
BESI = [(0, "#6b6d80"), (.16, "#9092a2"), (.29, "#b3b5c2"), (.40, "#e4e5ec"), (.50, "#b2b4c1"), (.72, "#888a9b"), (.90, "#717386"), (1, "#8e90a1")]
def besi(t): return ramp(np.clip(t, 0, 1), BESI)
def warna():
    lukis.acak(51); wajah(kulit="#fdeadd", iris="#2f88cf", iris_bawah="#b5ecfb", mata="tegas", bentuk=(.0850, 2.5, .74, 1.2050), pola="cincin", sorot="ganda", alis="#8a6636", alis_gaya="tegas", alis_tebal=.95, alis_miring=.14, hidung="mancung", mulut="datar", rona_pipi=.12, garis_mata="#3a3040")
    warna_rambut("#e6c88c", ujung="#cfa765", y_ujung=1.02, lembut=.10, kilau="#fdf3d9", y_bawah=.90, sorot="#ecd29c")
    cat_polos(perak="#b7bac6", emas="#bd9552", permata="#2f7fe0", bulu_putih="#dfe1e9", bulu_emas="#c9a364", bulu_biru="#46619a", zirah_dalam="#4c4e5b", kulit_coklat="#54403a", besi_polos="#999bab", ketat_gelap="#23263a", rok_biru_dalam="#2a4270", gagang="#333f73")
    bahan("kilap", "emas", "permata", "bilah", "perak", "lencana"); bahan("licin", "zirah_dada", "kerah_besi", "bahu_besi", "bilah_bahu", "siku", "tabung_besi", "pelat_lengan", "pelat_tangan", "pelat_pinggang", "pelat_pinggul_0", "pelat_pinggul_1", "pelat_pinggul_2", "lutut", "lutut_bawah", "besi_polos", "pelindung_kering", "pergelangan", "sepatu_besi", "sarung_putih"); pijar(permata=("#1c56c8", .35))
    rona("permata", lambda V, N: lerp(A(.45, .60, .80), A(1.9, 1.7, 1.35), sst(N @ nrm(A(.2, .75, .55)), -.6, .9))); rona("bulu_putih", lambda V, N: np.tile((.86 + .16 * sst(N[:, 1] + .4 * N[:, 2], -.6, .8))[:, None], (1, 3)) * A(.97, .98, 1.02))
    g = garis_tipis; EM, EM2, TU = rgb("#bb9250"), rgb("#7d5c2c"), rgb("#33364a"); BR, BR2 = rgb("#38578f"), rgb("#253c69")
    def tepi(c, d, w, warna_=EM): c = np.where((d < w)[:, None], warna_, c); return lerp(c, EM2 * .7, .8 * g(d - w, .0008))
    def kv(x0, x1, y0, y1, ppm, gb): K = Kanvas(x0, x1, y0, y1, ppm); K.dasar([(y1, "#000000"), (y0, "#000000")]); gb(K); return K.beku()
    W1 = "#ffffff"
    def ukir_dada(K):                                                       # sulur emas di zirah dada
        for s in (-1, 1):
            X = lambda *P: [(s * x, y) for x, y in P]
            for P, r in ((X((.000, .945), (.006, .975), (.018, 1.000), (.034, 1.020), (.060, 1.030), (.072, 1.046), (.062, 1.056)), (.0002, .0060, .0050, .0036, .0030, .0020, .0002)), (X((.010, .985), (.024, .978), (.034, .986), (.030, .998), (.020, .996)), (.0060, .0050, .0036, .0024, .0002)), (X((.030, 1.018), (.040, 1.040), (.054, 1.054), (.052, 1.070)), (.0040, .0034, .0024, .0002)), (X((.048, 1.026), (.066, 1.022), (.080, 1.030)), (.0034, .0026, .0002)), (X((.004, 1.015), (.012, 1.030), (.020, 1.050), (.016, 1.078), (.026, 1.092)), (.0050, .0030, .0024, .0020, .0002)), (X((.020, 1.050), (.030, 1.066), (.028, 1.082)), (.0026, .0022, .0002)), (X((.056, 1.030), (.050, 1.016), (.060, 1.008)), (.0024, .0020, .0002))): K.garis(P, tuple(q * 1.35 for q in r), W1, 1)
        K.bidang([(0, .935), (.009, .955), (.006, .985), (0, 1.030), (-.006, .985), (-.009, .955)], W1, 1); K.garis([(0, 1.082), (0, 1.108)], [.0050, .0002], W1, 1)
    KD = kv(-.13, .13, .92, 1.16, 2600, ukir_dada)
    def dada_z(P, N, b):
        x, y, z = P.T; dp = z > 0; t = np.where(dp, .5 - x / .27 - .10 * (y - 1.03) / .1, .5 + x / .27); c = besi(.18 + .62 * np.clip(t, 0, 1)); c = lerp(c, rgb("#8f92a5"), .55 * sst(-(y - 1.018 + .010 * np.cos(x * 45)), -.002, .012) * sst(-y, -1.01, -.985) * dp); c = lerp(c, rgb("#ffffff"), .75 * np.exp(-((y - 1.040 - .010 * np.cos(x * 40)) / .0065) ** 2) * np.exp(-((np.abs(x) - .046) / .030) ** 2) * dp); k = KD.contoh(x, y)[:, 0] * dp; c = lerp(c, EM, np.clip(k * 1.1, 0, 1)); c = lerp(c, EM2, .55 * np.clip(1 - np.abs(k - .5) / .30, 0, 1) * dp)
        c = lerp(c, TU, .55 * g(np.abs(x) - .070 - .30 * np.clip(1.0 - y, 0, 1) * -1, .0010) * dp * (y < 1.01)); c = lerp(c, TU, .6 * g(x, .0010) * ~dp); d = np.minimum(lubang_lengan(P, -1), lubang_lengan(P, 1)); return tepi(c, d, .0052, rgb("#c3c6d3"))
    def kerah_b(P, N, b): x, y, z = P.T; a = np.arctan2(x, z + .008); c = besi(.30 + .30 * np.cos(a * 2.2 + .5) * .5 + .10 * (y - 1.15) / .03); k = g(np.abs(x) - (.034 - (1.166 - y) * .62), .0013) * (z > 0) * (y > 1.115) + g(np.hypot(x, (y - 1.148) * 1.0) - .006, .0011) * (z > 0) + g(np.hypot(x, (y - 1.134)) - .005, .0010) * (z > 0); c = lerp(c, EM, np.clip(k, 0, 1) * .9); return np.where((y > 1.1745)[:, None], EM, c)
    def tunik_(P, N, b):
        x, y, z = P.T; c = np.tile(BR, (len(P), 1)) * (1 + .10 * np.sin(70 * y + 20 * x))[:, None]; c = lerp(c, BR2, .55 * np.clip(np.sin(85 * y + 9 * np.sin(x * 25)) - .55, 0, 1) * (y < .97)); s = np.maximum(*[(P - SENDI[n][0]) @ ARAH[n] for n in ARAH]); ln = np.abs(x) > .135; c = np.where(ln[:, None], lerp(c, BR2, .5 * np.clip(np.sin(95 * s + 3 * np.sin(z * 40)) - .35, 0, 1)), c)
        dp = z > .0; m = dp & (np.abs(x) < .060) & (y < .985); wt = ramp(sst(np.abs(x), 0, .06), [(0, "#fbfaf6"), (1, "#e6e3e4")]); c = np.where(m[:, None], wt, c); c = lerp(c, rgb("#b9b2b4"), .6 * g(np.abs(y - .905 - .004 * np.cos(x * 60)), .0012) * m); c = np.where((dp & (np.abs(np.abs(x) - .060) < .0036) & (y < .985))[:, None], EM, c); c = np.where((dp & (np.abs(x) < .0022) & (y < .985))[:, None], EM, c); c = lerp(c, EM, .9 * g(np.abs(np.abs(x) - .040), .0014) * m); c = np.where((~dp & (np.abs(np.abs(x) - .052) < .0028) & (y < .985))[:, None], EM, c)
        kr = y > 1.150; c = np.where((kr & (y > 1.1885))[:, None], EM, c); c = np.where((kr & dp & (np.abs(np.abs(x) - .0058) < .0024))[:, None], EM, c); return lerp(c, rgb("#e2c98a"), .85 * (g(np.hypot(np.abs(x) - .019, y - 1.178) - .0050, .0011) + g(np.hypot(np.abs(x) - .029, y - 1.182) - .0036, .0010)) * kr * dp)
    def bahu_(P, N, b):
        u, v = b["uvp"].T; hw, hh = b["uk"]; c = besi(.16 + .62 * v - .10 * u * b.get("s", 1)); c = lerp(c, rgb("#ffffff"), .5 * np.exp(-((v - .42) / .05) ** 2) * np.exp(-((u + .1) / .5) ** 2)); X_, Y_ = u * hw, (v - .56) * hh; q = np.minimum(np.abs(X_) * 3.2 + np.abs(Y_), np.abs(X_) + np.abs(Y_) * 3.2); k = np.clip((.030 - q) / .0016, 0, 1); k = np.maximum(k, np.clip(g(np.hypot(np.abs(X_) - .030, Y_ - .004) - .0085, .0016) * (Y_ < .008) + g(np.hypot(np.abs(X_) - .050, Y_ + .003) - .0070, .0014), 0, 1)); c = lerp(c, EM, k); c = lerp(c, EM2, .6 * np.clip(1 - np.abs(q - .030) / .0012, 0, 1)); d = np.minimum((1 - v) * hh, (1 - np.abs(u)) * hw * .8); c = tepi(c, (1 - v) * hh, .0165); return tepi(c, (1 - np.abs(u)) * hw, .0050)
    def pelat(emas=True, w=.0050, bk=1.0, paku=()):
        def f(P, N, b):
            u, v = b["uvp"].T; hw, hh = b["uk"]; t = .5 + .5 * u; c = besi(.10 + .75 * t * bk + .08 * v); c = lerp(c, rgb("#8c8fa2"), .40 * sst(-v, -.16, .0)); d = np.minimum((1 - np.abs(u)) * hw, (1 - v) * hh); c = tepi(c, d, w) if emas else lerp(c, TU, .50 * g(d - .0056, .0017))
            for pu, pv in paku: r = np.hypot((u - pu) * hw, (v - pv) * hh); c = np.where((r < .0042)[:, None], rgb("#e3c078") * (1.05 - .4 * sst(r, .0, .0042))[:, None], c); c = lerp(c, TU, .7 * g(r - .0044, .0008))
            return c
        return f
    def lengan_p(P, N, b): u, v = b["uvp"].T; hw, hh = b["uk"]; c = besi(.12 + .70 * (.5 + .5 * u)); d = np.minimum((1 - np.abs(u)) * hw, np.minimum(v, 1 - v) * hh); X_, Y_ = np.abs(u) * hw, v * hh; k = np.clip(g(X_ - .004 - .10 * np.clip(Y_ - .02, 0, .06), .0014) * (Y_ < .085) * (Y_ > .015) + g(np.hypot(X_ - .016, Y_ - .048) - .010, .0013) * (X_ > .010) + g(np.hypot(X_ - .010, Y_ - .080) - .007, .0012), 0, 1); c = lerp(c, EM, .95 * k); return tepi(c, d, .0056)
    def siku_(P, N, b): o, d = b["sumbu"]; q = P - b["pusat"]; a, s, z = q @ o, q @ d, q[:, 2]; c = besi(.5 - 6.5 * z + 2.2 * s); c = lerp(c, rgb("#ffffff"), .6 * g(s, .0050)); c = lerp(c, rgb("#7f8295"), .45 * sst(s, .003, .012) * (1 - sst(s, .02, .05))); return tepi(c, a - (-.006 + .10 * np.clip(np.abs(z) - .030, 0, 1)), .0085)
    def tabung_(P, N, b): n = np.where(P[:, 0] > 0, 0, 1); nn = np.where((P[:, 0] > 0)[:, None], N @ NORM["kiri"][:, None], N @ NORM["kanan"][:, None])[:, 0]; return besi(.5 + .35 * N[:, 2] + .15 * nn)
    def tangan_(P, N, b):
        n = "kanan" if P[:, 0].mean() < 0 else "kiri"; b3 = SENDI[n][2]; d, pn = ARAH[n], JARI[n]["pn"]; q = (P - b3) / TG; s, zz = q @ d, q[:, 2]; bk = N @ -pn; ib = (zz > .20) & (s < .62); m = (bk > .12) & (s > .44) & ~ib | ib & (s > .26) & (N[:, 2] > -.2); c = np.tile(rgb("#2f3140"), (len(P), 1)); st = besi(.30 + .35 * np.clip(bk, 0, 1) + .20 * np.sin(zz * 40)); ln = np.zeros(len(P))
        for h in (.47, .60, .70, .80): ln = np.maximum(ln, g(s - h - .02 * np.cos(zz * 9), .010) * ~ib)
        for h in (.34, .46): ln = np.maximum(ln, g(s - h, .010) * ib)
        c = np.where(m[:, None], st, c); return lerp(c, rgb("#22242f"), .85 * ln * m)
    def sabuk_(P, N, b): t, v = b["uvp"].T; s = t * 34; k = np.clip(g(v - .42 * np.sin(s * TAU * .5), .15) + g(np.hypot(((s * .5) % 1 - .5) * 2.6, v) - .42, .13), 0, 1); c = lerp(np.tile(rgb("#f1e9d8"), (len(P), 1)), rgb("#c3a266"), .8 * k); return np.where((np.abs(v) > .74)[:, None], rgb("#d9c08a"), c)
    def rokb(P, N, b):
        x, y, z = P.T; th = np.arctan2(x, z); lp = np.sin(9 * th + .5); u = sst(-y, -.78, -.50); c = np.tile(BR, (len(P), 1)) * (1 + .16 * lp * u + .05)[:, None]; c = lerp(c, BR2, .55 * np.clip(-lp - .35, 0, 1) * u); q = np.abs(x) - xb(y); bl_ = np.abs(x) - np.interp(y, [.44, .650], [.034, -.002]); dp = z > 0; h = y - hem_b(P); e = np.where(dp, q, np.where(y < .655, bl_, 9)); d = np.minimum(h, e); X_, Y_ = np.where(dp, q, bl_), h; k = np.zeros(len(P)); sm = (X_ < .11) & (Y_ < .11)
        for a0, r0, w0 in ((.35, .050, .0065), (.80, .062, .0085), (1.25, .050, .0065)): dx, dy = cos(a0), sin(a0); s_ = (X_ - .014) * dx + (Y_ - .014) * dy; t_ = -(X_ - .014) * dy + (Y_ - .014) * dx + 1.6 * np.clip(s_, 0, 1) ** 2 * (a0 - .8) * 4; lb = w0 * np.interp(s_ / r0, [0, .30, .62, .80, 1.0], [.10, .12, .20, 1, 0]); k = np.maximum(k, np.clip((lb - np.abs(t_)) / .0012 + .5, 0, 1) * (s_ > 0) * (s_ < r0))
        c = lerp(c, rgb("#e0bd6c"), k * sm); return tepi(c, d, .0105)
    def cel(pj):
        def f(P, N, b): u, v = b["uvp"].T; hw, hh = b["uk"]; c = np.tile(BR, (len(P), 1)) * (1.08 - .16 * np.abs(u) ** 1.5 + .06 * np.cos(u * 9))[:, None]; pt = hh * (1 - .20 * np.abs(u)); d = np.minimum((1 - np.abs(u)) * hw * .95, (1 - v) * hh * .92); X_, Y_ = (1 - np.abs(u)) * hw, (1 - v) * hh; k = np.clip(g(np.hypot(X_ - .018, Y_ - .028) - .009, .0012) * (X_ < .024) + g(X_ - .020 - .4 * (Y_ - .018), .0014) * (Y_ > .014) * (Y_ < .052) + g(X_ - .034 + .5 * (Y_ - .018), .0012) * (Y_ > .016) * (Y_ < .036), 0, 1); c = lerp(c, rgb("#e0bd6c"), .95 * k * (Y_ < .06)); c = lerp(c, BR2, .5 * sst(-v, -.16, 0)); return tepi(c, d, .0085)
        return f
    def rokp(P, N, b): v = b["uvp"][:, 1]; x, y, z = P.T; Y = [p[0] for p in PB_][::-1]; ra, rb_, zc = (np.interp(y, Y, [p[i] for p in PB_][::-1]) for i in (1, 2, 3)); l = (np.arctan2(x / ra, (z - zc) / rb_) / TAU % 1 * 26 + .5) % 1; c = np.tile(rgb("#f6f5f3"), (len(P), 1)) * (1 - .17 * np.exp(-((np.minimum(l, 1 - l)) / .13) ** 2))[:, None]; return np.where((v > 1.5)[:, None], rgb("#c9c8d4"), c)
    def ketat_(P, N, b): x, y, z = P.T; a = np.arctan2(np.abs(x) - LP, z); c = np.tile(rgb("#2f3450"), (len(P), 1)); dp = np.abs(a) < 1.35; q = y - .515 + .055 * np.abs(a) / 1.35; q2 = q - .034; c = np.where((dp & (q < 0))[:, None], rgb("#3a4163"), c); c = lerp(c, rgb("#5a6390"), .5 * np.exp(-(a / .10) ** 2) * dp * (q2 < 0)); return lerp(c, rgb("#1a1d30"), .85 * np.clip(g(q, .0013) + g(q2, .0012), 0, 1) * dp)
    def lutut_(P, N, b): u, v = b["uvp"].T; hw = np.interp(v, [0, .12, .30, .60, 1.0], [.10, .55, .95, 1.0, .92]) * .075; hh = .120; t = .5 - .5 * u; c = besi(.10 + .62 * t); c = lerp(c, rgb("#83869a"), .55 * sst(v, .56, .60)); c = lerp(c, rgb("#ffffff"), .7 * g((v - .555) * hh, .0030)); d = np.minimum((1 - np.abs(u)) * hw, np.minimum(v * 1.5, 1 - v) * hh); c = lerp(c, EM, .9 * np.clip(g(u * hw, .0030) * (v < .36) + g(np.abs(u * hw) - .010 - .06 * np.clip(.30 - v, 0, 1), .0012) * (v < .30), 0, 1)); return tepi(c, d, .0062)
    def kering(P, N, b):
        x, y, z = P.T; a = np.arctan2((x - b["sd"] * LP) * b["sd"], z + .005); c = besi(.44 - .22 * a); c = lerp(c, rgb("#ffffff"), .55 * np.exp(-((a + .42) / .10) ** 2)); r = .045; X_ = np.abs(a * r); pt = np.interp(y, [.225, .285, .335, .352], [0, .010, .030, .040]); m = (X_ < pt) & (np.abs(a) < 1.4); c = np.where(m[:, None], rgb("#bd9755") * (1.0 - .10 * np.sin(X_ * 700) * (X_ > .004))[:, None], c); c = lerp(c, EM2, .8 * g(X_ - pt, .0011) * (y > .222)); c = lerp(c, TU, .6 * g(np.abs(a) - 1.75, .025)); lo = .128 + .012 * np.clip(z / .04, -1, 1); return lerp(c, TU, .6 * g(y - lo - .010, .0011))
    def sep(P, N, b):
        x, y, z = P.T; u = (x - b["sd"] * LP) * b["sd"]; c = besi(.46 - 7.5 * u); c = lerp(c, rgb("#ffffff"), .35 * g(u, .0040) * (z > .02)); k = 0
        for h in (.020, .052, .084): k = np.maximum(k, g(z - h - 2.0 * np.abs(u) * .35, .0012) * (y < .075))
        tm = z < -.018 - .25 * np.clip(y - .05, 0, 1); c = np.where((~tm & (y > .062) & (z < .02))[:, None], rgb("#2c2f3f"), c); c = lerp(c, TU, .75 * k); c = lerp(c, TU, .75 * g(z + .018 + .25 * np.clip(y - .05, 0, 1), .0012)); return lerp(c, TU, .7 * g(y - .013, .0011))
    def tudung_(P, N, b): u, v = b["uvp"].T; bl_ = v > 1.5; v = v % 2; c = np.tile(rgb("#f7f5f4"), (len(P), 1)); k = np.sin(v * 15.5 + 1.2 * np.abs(2 * u - 1)); c = lerp(c, rgb("#bdb9c9"), .62 * sst(-k, .05, 1.0)); return np.where(bl_[:, None], rgb("#a9a6b8"), c)
    def jubah_(P, N, b):
        u, v = b["uvp"].T; bl_ = v > 1.5; v = v % 2; lp = np.sin(u * TAU * 2.6 + .6 + .7 * v); c = lerp(np.tile(rgb("#faf8f6"), (len(P), 1)), rgb("#c4c0cf"), .55 * sst(lp * (1 if 1 else -1), .15, 1.0) * sst(v, .02, .30)); w_ = .12 + .20 * v; X_, Y_ = u * w_ * 1.3, (1 - v) * .62; d = np.minimum(X_, Y_); c = lerp(c, EM, .95 * np.clip(1.6 - np.abs(d - .022) / .0016, 0, 1) * (v > .30)); k = np.zeros(len(P))
        for a0, r0, w0 in ((.35, .066, .0085), (.80, .084, .0110), (1.25, .066, .0085)): dx, dy = cos(a0), sin(a0); s_ = (X_ - .028) * dx + (Y_ - .028) * dy; t_ = -(X_ - .028) * dy + (Y_ - .028) * dx; lb = w0 * np.interp(s_ / r0, [0, .25, .55, 1.0], [.10, .35, 1, 0]); k = np.maximum(k, np.clip(1.2 - np.abs(np.abs(t_) - lb) / .0012, 0, 1) * (s_ > .004) * (s_ < r0))
        c = lerp(c, EM, k); return np.where(bl_[:, None], ramp(np.clip(v, 0, 1), [(0, "#8f8ca0"), (1, "#b5b2c4")]) * (1 + .10 * lp)[:, None], c)
    def lenc(P, N, b): q = (P - b["pusat"]) @ b["rangka"]; r, a = np.hypot(q[:, 0], q[:, 2]), np.arctan2(q[:, 0], q[:, 2]); c = np.tile(rgb("#c39c57"), (len(P), 1)); k = np.clip((np.cos(4 * a) * .0055 + .0085 - r) / .0010, 0, 1) + g(r - .0170, .0011) + g(r - .0215, .0009) + g(np.sin(8 * a), .20) * (r > .010) * (r < .0165); return lerp(c, rgb("#8a5f22"), .75 * np.clip(k, 0, 1))
    def bilah_(P, N, b): R, c0 = b["lokal"]; q = (P - c0) @ R; zz, y = q[:, 2], q[:, 1]; c = np.where((np.abs(zz) < .0066)[:, None], rgb("#aab4cf"), rgb("#eef1fa")); c = np.where((zz < 0)[:, None], c * .93, c); k = (np.abs(zz) < .0062) & (y < .36) & (y > .12); return lerp(c, EM, .9 * np.clip(g(np.abs(zz) - .0030 * np.abs(np.sin((y - .12) * 65)), .0011), 0, 1) * k)
    def sarung_(P, N, b):
        R = rangka_pedang(); g0 = MULUT - T_SARUNG * TSU; q = (P - g0) @ R; zz, y = q[:, 2], q[:, 1] - TSU; c = ramp(sst(zz, -.026, .026), [(0, "#c9ccdb"), (.45, "#f7f8fc"), (.55, "#e6e8f2"), (1, "#d5d8e6")]); a = np.abs(zz); k = np.clip((np.interp(y, [.03, .06, .10, .15, .19], [.026, .012, .021, .008, 0]) - a) / .0010, 0, 1) * (y < .19); c = lerp(c, rgb("#bd9755"), k); c = lerp(c, EM2, .7 * g(np.interp(y, [.03, .06, .10, .15, .19], [.026, .012, .021, .008, 0]) - a, .0010) * (y < .19)); k2 = np.clip(g(a - .0075 * np.abs(np.sin((y - .19) * 48)) * np.interp(y, [.19, .29], [1, .3]), .0011) * (y > .19) * (y < .29) + g(a - .0080 * np.sin(np.clip((y - .505) / .050, 0, 1) * math.pi), .0011) * (y > .505) * (y < .555), 0, 1); return lerp(c, rgb("#c99a42"), .95 * k2)
    ph = pelat(True, .0052, 1, ((-.62, .30), (.62, .30))); pn = pelat(False, 0, 1, ((-.66, .34), (.66, .34)))
    for n, f in dict(zirah_dada=dada_z, kerah_besi=kerah_b, tunik=tunik_, bahu_besi=bahu_, bilah_bahu=pelat(False, 0, 1, ((-.72, .5), (.72, .5))), siku=siku_, tabung_besi=tabung_, pelat_lengan=lengan_p, pelat_tangan=pelat(False), tangan=tangan_, sabuk=sabuk_, rok_biru=rokb, celemek=cel(1), celemek_blk=cel(0), rok_putih=rokp, pelat_pinggang=pelat(False), pelat_pinggul_0=pn, pelat_pinggul_1=pn, pelat_pinggul_2=ph, ketat=ketat_, lutut=lutut_, lutut_bawah=pelat(True, .0050), pelindung_kering=kering, sepatu_besi=sep, sirip=lambda P, N, b: (lambda u, v: tepi(besi(.25 + .3 * v + .12 * u), (1 - v) * .060, .030))(*b["uvp"].T), pergelangan=pelat(True, .0046), tudung=tudung_, jubah=jubah_, lencana=lenc, bilah=bilah_, sarung_putih=sarung_).items(): cat_fungsi(n, f)

def bentuk():
    warna(); kulit(); rambut_aurelia(); hiasan_kepala(); atasan("tunik", perempuan=True, longgar=.0025, lengan=.300, r0=.0475, r1=.0350, y_bawah=.835, y_leher=1.196, leher="tegak"); t = TK.B[-1]; t["rapat"] = 1.5; c = t["V"][t["T"]].mean(1); buang(t, (ZD(c) < -.004) & (c[:, 1] > yb(c) + .014) & (c[:, 1] < 1.135) & (np.minimum(lubang_lengan(c, -1), lubang_lengan(c, 1)) > .006))          # badan di bawah zirah dibuang
    zirah_dada(); kerah_besi(); jubah_urut(); sabuk2(); rok_(); pinggang_besi(); kaki_besi(); tangan(warna="tangan"); pedang_panjang()
def jubah_urut(): bahu_besi(); jubah()

from jurus import gerak, EFEK_SENDIRI
