# Kaien - pendekar katana lahar: kimono hitam hangus, pelindung bahu baja, selempang jingga, jubah berujung bara, labu, pelindung kaki kulit. Dibuat dari gambar turnaround (depan, samping, belakang).
from bagian_siap import *; import tokoh_ukuran as TU
NAMA = "Kaien"; VERSI = "1.0"
UKURAN = dict(tinggi=1.80, kepala=.835, kaki=1.16, badan=1.10, lengan=1.13, bahu=1.10, pinggul=1.0)
EFEK = dict(utama="#ff7a2a", terang="#ffe9b8", kedua="#d8321e", percik="#ffc14a", inti="#fffbe6")
KULIT = "#f8d2b2"

# ================================================================= rambut merah marun, kuncir pendek jabrik terikat tali jerami
T0 = A(.006, 1.440, -.104); DK_ = nrm(A(.02, .52, -.85))
def rambut_kaien():
    rambut_dasar((26, 20, -4, -26, -40, -46)); lukis.acak(61); g = np.random.default_rng(14); tengkuk(1.226, 13, 1.16, .015, 8, 106, 254)
    sisir_semua(T0, ((0, 62), (36, 54), (60, 26), (84, 6), (112, -6), (150, -18), (178, -22)), 15, .0230, 43, bengkak=.007)
    for az in np.linspace(118, 242, 9): k = g.uniform(-1, 1, 3); duri(az + 5 * k[0], 6, -30 + 5 * k[1], .052 + .012 * k[2], -.40, .62, .45 * k[0], 0, .002, .50)          # ujung runcing di tengkuk
    for az in np.linspace(126, 234, 7): k = g.uniform(-1, 1, 3); duri(az + 5 * k[0], 30, -8 + 5 * k[1], .046 + .012 * k[2], -.25, .56, .45 * k[0], 0, .004, .60)
    for sd in (-1, 1):                                                      # helai pendek yang lolos dari sisiran di atas telinga
        for az, e0, e1, L_, nk, sm, w_ in ((60, 58, 26, .056, -.30, -.30, .60), (74, 50, 20, .052, -.18, -.10, .58), (90, 44, 17, .046, -.05, .10, .50)): duri(sd * az, e0, e1, L_, nk, w_, sm * sd, .12, .004, .62)
    poni_runcing([(-10, -18, -.0310, 1.356, .0135, -.016, .002), (-22, -34, -.0560, 1.334, .0150, -.020, .005), (-36, -50, -.0820, 1.300, .0150, -.022, .002), (-50, -63, -.0975, 1.262, .0135, -.014, .005), (-62, -74, -.1060, 1.228, .0125, -.012, .001), (12, 21, .0350, 1.360, .0135, .018, .003), (25, 36, .0600, 1.338, .0150, .020, .001), (38, 52, .0850, 1.304, .0150, .022, .005), (52, 65, .0990, 1.266, .0135, .014, .002), (64, 75, .1065, 1.232, .0125, .012, .005)], pusat=3, pilin=.42)
    rambut("jambul", [bl(-20, 74, .008), bl(-14, 74, .030), (-.040, 1.528, .070), (-.052, 1.548, .098), (-.046, 1.544, .120)], [.005, .0068, .0060, .0038, .0005], [.004, .0056, .0050, .0034, .0005], 16, bobot_=kep, acuan=lambda p: A(.6, .8, .2))
    # kuncir: gumpalan helai runcing memancar dari ikatan
    B_ = bingkai(DK_); w = tulang_rantai("kuncir", np.array([T0 + DK_ * s for s in np.linspace(.004, .150, 20)]), [0, 9, 19], "kepala", kaku=(58, 46), redam=3.6, batas=("kepala", .0, -1)); P0 = T0 + DK_ * .012
    for lapis, (n, sb, pj, lb) in enumerate(((9, .92, .146, .0225), (7, .58, .172, .0225), (4, .25, .180, .0210))):
        for i in range(n):
            a = TAU * (i + .5 * lapis) / n + .2; k = g.uniform(-1, 1, 3); d = B_ @ A(cos(a), sin(a), 0); m = nrm(DK_ + d * sb); L_ = pj * (1 + .14 * k[0]) * (1.0 + .10 * d[1]); lk = A(0, -.034, 0) * (1 if d[1] < .3 else -.6) + np.cross(DK_, d) * .034 * k[1]
            rambut("kuncir", [P0 + d * .006 - DK_ * .010, P0 + d * .012 + DK_ * .010, P0 + m * L_ * .34 + d * .010, P0 + m * L_ * .68 + lk * .3 + d * .006, P0 + m * L_ + lk], [.008, .0125, lb, lb * .74, .0005], [.007, .0100, .0150, .0105, .0005], 16, bobot_=w, acuan=lambda p, d=d: d, gantung=True)
    ikat_kuncir(T0 - DK_ * .002, DK_, "tali_jerami", (.000, .0085, .0170), .0215, .0052)
    p = T0 + DK_ * .010 + A(.020, -.010, .0); o = nrm(A(.75, -.1, -.66)); jaring("tali_jerami", elip_jaring(p, (.0105, .0100, .0095), bingkai(o), 8, 11), "kepala", "tali_jerami", garis=.0009)
    for i, (Q, ks) in enumerate((([p, (.052, 1.408, -.150), (.088, 1.362, -.168), (.122, 1.318, -.166), (.150, 1.300, -.150)], (26, 20)), ([p + A(-.004, -.006, -.004), (.030, 1.390, -.172), (.036, 1.330, -.180), (.052, 1.272, -.184), (.050, 1.224, -.190)], (24, 18)))):
        P_ = kurva(Q, 30); wt = tulang_rantai(f"tali_rambut_{i + 1}", P_, [0, 14, 29], "kepala", kaku=ks, redam=3.2, batas=("kepala", .0, -1)); jaring("tali_jerami", kepang_tali(P_[:27], .0062, lambda _: nrm(A(.2, .1, -1)), 60, 5), wt, "tali_jerami", garis=.0009); e = P_[26]; d = nrm(P_[29] - P_[25]); Rb = np.stack([nrm(np.cross(-d, A(0, 0, 1))), -d, np.cross(nrm(np.cross(-d, A(0, 0, 1))), -d)], 1)
        jaring("rumbai_jerami", putar_jaring([(0, .006), (.0066, .003), (.0060, -.003), (.0088, -.014), (.0128, -.034), (0, -.031)], e, 11, Rb), wt, "tali_jerami", 50, garis=.0009)

# ================================================================= dada terbuka, kerah berlapis, kimono hitam tanpa lengan kanan
FB = dada_(False, .0030); FL_ = dada_(False, .0085)
lj = lambda sd: kapsul(SENDI["kiri" if sd > 0 else "kanan"][0] - ARAH["kiri" if sd > 0 else "kanan"] * .02, SENDI["kiri" if sd > 0 else "kanan"][0] + ARAH["kiri" if sd > 0 else "kanan"] * .13, .0570, .0610).atau(kapsul(SENDI["kiri" if sd > 0 else "kanan"][0] + ARAH["kiri" if sd > 0 else "kanan"] * .13, SENDI["kiri" if sd > 0 else "kanan"][0] + ARAH["kiri" if sd > 0 else "kanan"] * .29, .0620, .0830), .02)
HB = FL_.atau(kerucut([(1.0, .1310, .1165, .012), (.93, .1290, .1145, .010), (.885, .1270, .1125, .009), (.84, .1285, .1140, .008)]), .02); FK = HB.atau(lj(1), .012).atau(kapsul(SENDI["kanan"][0] - ARAH["kanan"] * .02, SENDI["kanan"][0] + ARAH["kanan"] * .09, .0560, .0600), .012)
def sobek(a, k=1.0, b=0.0):
    """tepi sobek: gerigi tak beraturan (m) menurut parameter a (radian atau panjang)"""
    s = lambda q: 2 * np.abs((q / TAU) % 1 - .5); return k * (.55 * s(5 * a + b) * (1 + .7 * np.sin(1.7 * a + b)) + .30 * s(11 * a + 2 * b) + .16 * s(19 * a + b)) - .35 * k
XL = lambda y: np.interp(y, [.90, .985, 1.060, 1.120, 1.165, 1.20], [-.050, -.018, .016, .040, .053, .062]); XR = lambda y: np.interp(y, [.90, .99, 1.060, 1.165, 1.20], [-.074, -.050, -.040, -.053, -.062])
def buka(P): x, y, z = P[..., 0], P[..., 1], P[..., 2]; return smin(mx(x - XL(y), XR(y) - x, -z), mx(np.hypot(x / 1.10, z + .012) - .064, 1.10 - y), .015)
def ketiak_k(P):
    q = P - (SENDI["kanan"][0] - ARAH["kanan"] * .004); s = q @ ARAH["kanan"]; o = q - s[..., None] * ARAH["kanan"]; a = np.arctan2(o[..., 2], o @ NORM["kanan"]); return np.where(P[..., 0] < -.05, np.maximum(.004 + .014 * np.cos(a) + sobek(a, .030) - s, np.linalg.norm(o, axis=-1) - .078), .05)
def ujung_lengan(P): q = P - SENDI["kiri"][0]; s = q @ ARAH["kiri"]; a = np.arctan2(q[..., 2], q @ NORM["kiri"]); return (.232 - .026 * np.cos(a) + sobek(a, .046, 1.0) - s) + 9 * (P[..., 0] < .1)
def baju():
    wj = lambda V: campur(WP(V), satu(len(V), "kepala"), .10 * sst(V[:, 1], 1.13, 1.18))
    dk = dada_(False, -.0010).dan(medan(lambda P: mx(1.015 - P[..., 1], P[..., 1] - 1.162, -.02 - P[..., 2], np.abs(P[..., 0]) - .088), (-.09, 1.01, -.03), (.09, 1.17, .2))); padat("dada_kulit", dk, .0056, 1500, "badan", "dada_kulit", .02, garis=0, rapat=1.6)
    padat("baju_dalam", dada_(False, .0010).dan(medan(lambda P: mx(.838 - P[..., 1], P[..., 1] - 1.045 - .050 * sst(np.abs(P[..., 0]), .070, .100)), (-1, .83, -1), (1, 1.11, 1))), .0070, 1500, WP, "merah_dalam", .03, garis=0)
    F1 = lambda x, y: (x, y, permukaan_z(FB, x, y) + .002); L1 = [(0, 1.176, -.074), (.036, 1.180, -.056), (.052, 1.176, -.012), (.046, 1.156, .030)]; R1 = [(-x, y, z) for x, y, z in L1]
    tali_jalur("kerah_putih", FB, R1 + [F1(-.032, 1.134), F1(-.016, 1.098), F1(.002, 1.062), F1(.016, 1.036)], .024, .0040, "kerah_putih", wj, g=.0004, n=40, rapat=1.4, tempel=False); tali_jalur("kerah_putih", FB, L1 + [F1(.032, 1.134), F1(.016, 1.098), F1(-.004, 1.060), F1(-.022, 1.026)], .024, .0040, "kerah_putih", wj, g=.0026, n=40, rapat=1.4)
    R2 = [(x * 1.12, y - .002 - .012 * (z < -.02), z * 1.05 - .002) for x, y, z in R1]; L2 = [(x * 1.12, y - .002 - .012 * (z < -.02), z * 1.05 - .002) for x, y, z in L1]
    tali_jalur("kerah_merah", FB, R2 + [F1(-.048, 1.132), F1(-.036, 1.096), F1(-.022, 1.060), F1(-.006, 1.024), F1(.006, .996)], .036, .0046, "kerah_merah", wj, g=.0036, n=44, rapat=1.6); tali_jalur("kerah_merah", FB, L2 + [F1(.048, 1.132), F1(.034, 1.096), F1(.014, 1.056), F1(-.010, 1.012), F1(-.034, .966), F1(-.054, .920), F1(-.064, .880)], .043, .0050, "kerah_merah", wj, g=.0066, n=60, rapat=1.6)
    kain_tipis("kimono", FK, [buka, ketiak_k, ujung_lengan, lambda P: P[..., 1] - .846], lambda V: campur(w_jubah(V, lj, HB, y=(.70, .60), ketiak=.03), satu(len(V), "kepala"), .08 * sst(V[:, 1], 1.14, 1.19)), "kimono", "kimono_dalam", rapat=2.0, halus_bobot=8)
    def kr(u, v): bk = .62 + .12 * (1 - v); t2 = np.sign(u) * (bk + (math.pi - bk) * abs(u)); y = 1.198 - .058 * v - .010 * cos(t2) * (1 - v); a = .0575 + .0110 * v + .010 * v ** 2; return A(a * sin(t2), y, -.012 + a * 1.06 * cos(t2)), nrm(A(sin(t2), .25, cos(t2)))
    for sd in (-1, 1): papan("kerah_tegak", lambda u, v, sd=sd: kr(sd * max(1e-6, .5 + .5 * u), v), 21, 8, .0048, wj, "kerah_tegak", 50, garis=.0014, uk=(.08, .06), sisi=sd, rapat=1.3)
def tali_dada():
    F = HB.atau(dada_(False, .0125), .001); F1 = lambda x, y: (x, y, permukaan_z(F, x, y) + .004); bk = lambda x, y: (x, y, -.14)
    Q = [F1(.074, 1.104), F1(.036, 1.070), F1(-.008, 1.036), F1(-.056, 1.004), F1(-.100, .978), (-.134, .962, .012), (-.114, .964, -.072), bk(-.050, .982), bk(.030, 1.040), bk(.080, 1.110), (.094, 1.150, -.060), (.092, 1.158, .010), (.086, 1.134, .060), F1(.074, 1.104)]; tali_jalur("tali_dada", F, Q, .0300, .0056, "kulit_tua", WP, g=.0060, n=92, rapat=1.5, tempel=True)
    Q2 = [bk(-.060, 1.060), bk(-.074, 1.110), (-.084, 1.152, -.050), (-.084, 1.156, .010), (-.082, 1.136, .056), F1(-.078, 1.100), F1(-.068, 1.056), F1(-.056, 1.012)]; tali_jalur("tali_dada", F, Q2, .0290, .0052, "kulit_tua", WP, g=.0020, n=44, rapat=1.5, tempel=True)
    zf = lambda x, y, g: A(x, y, permukaan_z(F, x, y) + g); d = nrm(A(.13, -.99, 0)); s = A(-d[1], d[0], 0); jaring("gesper", gabung(gesper_(zf(-.078, 1.092, .0130), np.stack([s, -d, Z_], 1), .0200, .0165, .0032), pipa([zf(-.078, 1.110, .0130), zf(-.076, 1.086, .0160)], .0022, 3, 6, halus=False)), "badan", "besi_tua", 50, garis=.0010)
    jaring("tali_ujung", helai([zf(-.050, .998, .0170), zf(-.044, .972, .0165), zf(-.040, .944, .0140)], [.0145, .0150, .0110], [.0040] * 3, lambda _: Z_, 9, 6, .8), WP, "kulit_tua", 60, garis=.0012)
    jaring("paku", gabung(*[elip_jaring(zf(x, y, .0135), (.0036, .0036, .0022), None, 5, 8) for x, y in ((-.066, 1.050), (.022, 1.058), (-.084, .988))]), WP, "besi_tua", garis=.0006)

# ================================================================= pelindung bahu baja tiga lapis
BK, DK, OK = SENDI["kiri"][0], ARAH["kiri"], NORM["kiri"]
FBH = HB.atau(lj(1), .01)
def pelindung_bahu():
    t = tulang("zirah_bahu_kiri", "bahu_kiri", BK); TK.KAKU.add(t); W = lambda V: campur(campur(BADAN(V), satu(len(V), t), sst(V[:, 0], .060, .115)), satu(len(V), "lengan_atas_kiri"), .80 * sst((V - BK) @ DK, .05, .17))
    def topi(u, v):
        k = abs(u); a = u * (1.42 - .10 * v); q = OK * cos(a) + Z_ * sin(a); s = .098 * v - .006 + .012 * k * v; e = BK + DK * s + q * (.0720 + .0085 * v ** 2 - .004 * k); pk = A(.072 + .012 * k, 1.180 - .052 * k ** 1.8, .098 * u - .006); h_ = float(sst(v, 0, .62)); p = pk * (1 - h_) + e * h_ + A(0, .006 * sin(math.pi * v), 0); p = keluarkan(p, FBH, .0075); return p, nrm(q * (.35 + .65 * v) + A(0, 1 - v, .2 * u))
    papan("pelat_bahu", topi, 23, 11, .0062, W, "pelat_bahu", 60, garis=.0016, uk=(.100, .110), rapat=1.8)
    def leher(u, v): p, n = topi(u * .82, .035); d = nrm(A(-.34, .94, 0)); return p + d * .030 * (1 - v) * (1 - .45 * u * u) - A(.002, .004, 0), nrm(A(-.94, -.2, .15 * u))
    papan("pelat_tegak", leher, 19, 5, .0056, W, "pelat_tepi", 60, garis=.0014, uk=(.080, .032), rapat=1.4)
    for i, (s0, s1, r0, r1, bk_) in enumerate(((.066, .142, .0700, .0790, 1.24), (.118, .196, .0690, .0770, 1.08))):
        def f(u, v, s0=s0, s1=s1, r0=r0, r1=r1, bk_=bk_): a = u * bk_ * (1 - .05 * v); q = OK * cos(a) + Z_ * sin(a); return BK + DK * (s0 + (s1 - s0) * v + .006 * (1 - u * u) * v) + q * (r0 + (r1 - r0) * v ** 1.5), q
        papan("pelat_bahu", f, 21, 8, .0054, W, "pelat_bahu", 60, garis=.0015, uk=(.082, .078), rapat=1.7)
    P_ = [topi(-.92, .75), topi(.92, .75), topi(0, .62), topi(-.55, .30), topi(.55, .30)]; jaring("paku", gabung(*[elip_jaring(p + n * .0050, (.0052, .0052, .0036), bingkai(n), 6, 9) for p, n in P_]), W, "besi_tua", garis=.0008)

# ================================================================= lengan: perban di kanan, pelindung baja di kiri
def lengan_():
    lengan_kulit(dari=.000); n = "kanan"; pr = lambda s: float(np.interp(s, [.05, .10, .16, .20, .24, .30, .34, .375, .39], [.0440, .0420, .0400, .0390, .0385, .0345, .0310, .0286, .0284]))
    tabung_lengan(n, [(.108, pr(.108) + .0026), (.112, pr(.112) + .0036), (.140, pr(.140) + .0036), (.166, pr(.166) + .0036), (.170, pr(.170) + .0026)], "perban", "perban_lengan", rapat=1.4); tabung_lengan(n, [(.258, pr(.258) + .0026), (.264, pr(.264) + .0036), (.30, pr(.30) + .0038), (.352, pr(.352) + .0038)], "perban", "perban_lengan", rapat=1.4); tabung_lengan(n, [(.346, pr(.346) + .0052), (.352, pr(.352) + .0060), (.384, pr(.384) + .0060), (.392, pr(.392) + .0050)], "kulit_gelap", "gelang_kulit")
    p, o = di_lengan(n, .300, .1, pr(.300) + .004); t = [tulang("ujung_perban", "lengan_bawah_kanan", p, (0, -.10, 0), 20, 2.8, .9, 90, tegak=False)]; TK.KAKU.add(t[0])
    for x, l_ in ((-.016, .088), (.006, .070)): jaring("perban_ujung", helai([p, p + A(x * .4 - .006, -l_ * .35, .010), p + A(x - .010, -l_ * .72, .008), p + A(x * 1.2 - .012, -l_, .004)], [.0050, .0092, .0105, .0070], [.0022, .0026, .0022, .0010], lambda _: nrm(A(-.6, 0, .8)), 11, 6, 1.0), t[0], "perban_polos", 60, garis=.0010)
    n = "kiri"; tabung_lengan(n, [(.200, pr(.20) + .0040), (.26, pr(.26) + .0045), (.32, pr(.32) + .0045), (.390, pr(.390) + .0045)], "kain_gelap"); pelat_lengan("pelindung", n, .222, .384, lambda s: pr(max(.21, s)) + .0095, (1.42, 1.20), "pelindung", atas=.0110, bawah=.0045, cekung=-.010, ujung=.006, uk=(.052, .162), rapat=1.8)
    for s_ in (.268, .358): jaring("tali_merah", gabung(*[pipa([di_lengan(n, s_ + d, t_, pr(s_) + .0060 + .0085 * float(sst(cos(t_), -.05, .25)))[0] for t_ in np.linspace(0, TAU, 28, endpoint=False)], .0026, m=6, acuan=lambda p: ARAH["kiri"], tutup=True) for d in (0, .0065)]), wl(n), "tali_merah", garis=.0008)
    P_ = [di_lengan(n, s, a, pr(max(.21, s)) + .0160 + .005 * (s < .25)) for s, a in ((.240, -.95), (.240, .95), (.300, -1.0), (.300, 1.0), (.372, -.85), (.372, .85))]; jaring("paku", gabung(*[elip_jaring(p, (.0044, .0044, .0032), bingkai(o), 6, 9) for p, o in P_]), wl(n), "besi_tua", garis=.0007)
    pelat_tangan(n, "pelindung_tangan", .040, .92, .26)

# ================================================================= celana kembung, pelindung kaki kulit bertali jerami, tabi dan sandal
CL = bentuk_celana([(.000, .73, 0, .0740), (.013, .60, .003, .0745), (.021, .48, .004, .0790), (.016, .410, .002, .0760), (.005, .352, -.003, .0560)], gabung_=.005, kerut=((.385, .030, .0050, 118), (.460, .045, .0032, 86), (.640, .05, .0022, 66)))
def bawahan():
    pasang_celana(CL, .338, "celana", geser=.006, lubang=(.050, .046), rapat=1.35); sepatu(.100, "tabi", "sandal", None, longgar=.001)
    for n, sd in SISI:
        X = titik_kaki(sd); w = lambda V, sd=sd: w_kaki(V, sd); c = (sd * LP, -.006); f = kapsul(X(0, .36, -.002), X(.002, .28, -.009), .0520, .0520).atau(kapsul(X(.002, .28, -.009), X(0, .10, -.004), .0520, .0370), .02)
        fb = bentuk_bot(sd, .100, .001); mk = lambda z, phi, g=.0030: (lambda C, d: C + d * (cari_luar(fb, C, d) + g))(X(0, .032, z), A(sin(rad(phi)), cos(rad(phi)), 0)); J = [pipa(kurva([mk(.074, -sd * 14, .0040)] + [mk(.070 - .078 * q, -sd * 14 + s_ * (16 + 72 * q ** .8)) for q in (.12, .35, .6, .85, 1.0)], 22), .0042, 22, 7, halus=False) for s_ in (-1, 1)]
        J.append(pipa(np.array([titik_lilit(fb, t, .072 - .020 * cos(t), .0026, c)[0] for t in np.linspace(0, TAU, 30, endpoint=False)]), .0040, m=7, acuan=lambda p, sd=sd: nrm(A(p[0] - sd * LP, 0, p[2])), tutup=True)); jaring("tali_jerami", gabung(*J), w, "tali_jerami", garis=.0009)
        padat("betis_kulit", f.dan(medan(lambda P: mx(P[..., 1] - .350, .098 - P[..., 1]), (-1, .09, -1), (1, .36, 1))), .0044, 1500, w, "kulit_kaki", rapat=1.3)
        def pl(u, v, sd=sd, f=f): y = .352 - .246 * v - .012 * (1 - u * u) * (v - .5) * 2 + .010 * (1 - v) ** 3 * (1 - u * u); a = u * (1.34 - .10 * v) + sd * .10; d = A(sin(a), 0, cos(a)); C = A(sd * LP, float(np.clip(y, .11, .345)), -.008); r = cari_luar(f, C, d) + .0036 + .0100 * float(sst(v, .84, 1.0)) + .0050 * float(sst(1 - v, .86, 1.0)) + .0020 * (1 - u * u); return C * A(1, 0, 1) + A(0, y, 0) + d * r, nrm(d + A(0, .1, 0))
        papan("tulang_kering", pl, 21, 17, .0058, w, "kulit_kering", 60, uk=(.066, .246), garis=.0016, rapat=1.7); FT = f.tebal(.0075)
        for y0 in (.296, .286, .140, .131): P_ = np.array([titik_lilit(FT, t, y0 + .004 * sin(t * sd + 1), .0052 + (.0022 if y0 in (.286, .131) else 0), c)[0] for t in np.linspace(0, TAU, 46, endpoint=False)]); jaring("tali_jerami", kepang_tali(P_, .0050, lambda p, sd=sd: nrm(A(p[0] - sd * LP, 0, p[2] + .006)), 64, 5, True), w, "tali_jerami", garis=.0009)
        a = sd * 1.35; d = A(sin(a), 0, cos(a)); C = A(c[0], .291, c[1]); p = C + d * (cari_luar(FT, C, d) + .0120); s = nrm(np.cross(A(0, 1, 0), d)); jaring("tali_jerami", gabung(elip_jaring(p, (.0085, .0080, .0075), bingkai(d), 7, 10), *[tali_pilin(kurva([p, p + s * x * .6 + d * .010 + A(0, y * .35, 0), p + s * x + d * .012 + A(0, y, 0)], 9), .0034) for x, y in ((-.014, -.034), (.010, -.040), (.020, .010))]), w, "tali_jerami", garis=.0009)

# ================================================================= selempang jingga, tali jerami, labu, kantong daun
OB = [(1.00, .131, .117, .013), (.955, .1300, .1155, .012), (.905, .1290, .1145, .010), (.862, .1300, .1150, .008), (.82, .138, .122, .006), (.76, .152, .137, .003)]; FO = kerucut(OB)
PR_ = [(.90, .126, .112, .009), (.84, .140, .125, .007), (.76, .166, .150, .004), (.68, .194, .178, .002), (.60, .222, .206, .001), (.50, .254, .236, 0), (.38, .286, .264, 0)]
def pada(th, y, g=0.0):
    Y = [p[0] for p in PR_][::-1]; a, b, z = (float(np.interp(y, Y, [p[i] for p in PR_][::-1])) for i in (1, 2, 3)); n = nrm(A(sin(th) / a, 0, cos(th) / b)); return A(a * sin(th), y, z + b * cos(th)) + n * g, n
WS = lambda V: w_rok_baju(V, .82, .66, .95)
def selempang():
    lilit("selempang", FO, .8640, .0820, lambda t: .0026 + .0012 * sin(3 * t + 1), .0062, "selempang", WP, 80, rapat=1.7); lilit("selempang", FO, lambda t: .8700 + .010 * sin(t + .6), .0400, lambda t: .0072 + .0010 * sin(4 * t), .0052, "selempang", WP, 80, rapat=1.7); lilit("sabuk_merah", FO, .8140, .0200, .0030, .0040, "merah_kulit", WP, 60, rapat=1.2)
    FS = FO.tebal(.0130)
    for k, (yf, r) in enumerate(((lambda t: .8560 + .020 * sin(t - 1.2) * float(sst(-cos(t), -.2, .5)), .0072), (lambda t: .8440 - .016 * sin(t - 1.2) * float(sst(-cos(t), -.2, .5)), .0066))): th = np.linspace(.30, TAU - .30, 74); jaring("tali_jerami", kepang_tali(np.array([titik_lilit(FS, t, yf(t), .0035 + .003 * k)[0] for t in th]), r, keluar, 44, 6), WP, "tali_jerami", garis=.0010)
    p, o = titik_lilit(FO, -.05, .862, .0200); J = [elip_jaring(p + o * .004, (.0230, .0250, .0170), None, 10, 14)] + [helai([p + A(q * .040, y0, -.010), p + A(q * .022, y0 * .6, .010), p + A(0, 0, .018)], [.0220, .0170, .0100], [.0060, .0085, .0080], lambda _: Z_, 9, 7, 1.0) for q, y0 in ((-1, .006), (1, .004))] + [helai([p + A(-.012, .026, .004), p + A(-.002, .010, .020), p + A(.008, -.012, .021), p + A(.012, -.030, .010)], [.0090, .0140, .0135, .0090], [.0050, .0066, .0062, .0050], lambda _: Z_, 11, 7, 1.0)]; jaring("simpul", gabung(*J), WP, "selempang_polos", 60, garis=.0015, rapat=1.4)
    for i, (Q, lb) in enumerate((([p + A(-.004, -.016, .008), p + A(-.018, -.070, .034), p + A(-.030, -.150, .048), p + A(-.036, -.225, .052), p + A(-.050, -.285, .050)], (.0150, .0215, .0235, .0245, .0200)), ([p + A(.008, -.016, .010), p + A(.024, -.080, .040), p + A(.044, -.170, .056), p + A(.066, -.250, .060), p + A(.096, -.320, .056)], (.0150, .0220, .0240, .0250, .0200)))): strip_kain(f"ekor_selempang_{i + 1}", Q, lb, .0050, (.1 * (-1 if i == 0 else 1), .15, 1), "pinggul", "ekor_selempang", (f"ekor_selempang_{i + 1}", (2, 11, 20, 29), (24, 18, 15)), "sobek", 30, 11, .0015, .0070, batas=("pinggul", .0, 1), rapat=1.8)
    # labu bertali merah di pinggul kiri depan
    q, o = pada(.92, .826, .010); t = tulang("labu", "pinggul", q, (0, -.13, .02), 24, 3.0, 1.2, 46, tegak=False); TK.KAKU.add(t); c = q + o * .034 + A(0, -.118, 0); R = np.stack([nrm(np.cross(A(0, 1, 0), o)), A(0, 1, 0), o], 1) @ rz(-7); L_ = lambda x, y, z: c + R @ A(x, y, z); jaring("labu", putar_jaring([(0, .0920), (.0060, .0915), (.0072, .0870), (.0080, .0820), (.0190, .0740), (.0262, .0580), (.0250, .0420), (.0170, .0300), (.0165, .0240), (.0290, .0140), (.0420, -.0060), (.0445, -.0240), (.0380, -.0420), (.0220, -.0520), (0, -.0550)], c, 26, R), t, "labu", 70, garis=.0014, lokal=(R, c), rapat=1.8)
    jaring("tali_merah", gabung(pipa([L_(cos(a) * .0190, .0270, sin(a) * .0190) for a in np.linspace(0, TAU, 20, endpoint=False)], .0034, m=6, acuan=lambda _: A(0, 1, 0), tutup=True), pita_tali(L_(0, .0270, .0205), o, A(0, 1, 0), .62, ((-.022, -.074), (.018, -.086)), .0040, (.036, .012))), t, "tali_merah", garis=.0009); jaring("sumbat", gabung(putar_jaring([(0, .104), (.0062, .103), (.0070, .097), (.0056, .088), (0, .087)], c, 12, R), pipa(kurva([L_(0, .088, 0), q + o * .012 + A(0, -.010, 0), q + A(0, .012, 0)], 9), .0028, 9, 6, halus=False)), t, "tali_jerami", garis=.0009)
    # gulungan tali di pinggul kanan
    q, o = pada(-1.02, .800, .012); s = nrm(np.cross(A(0, 1, 0), o)); t = tulang("gulung_tali", "pinggul", q + A(0, .020, 0), (0, -.10, 0), 40, 3.4, 1.0, 30, tegak=False); TK.KAKU.add(t); J = []
    for k in range(3): J.append(kepang_tali(np.array([q + s * cos(a) * (.036 - .003 * k) + A(0, sin(a) * (.022 - .002 * k) - .007 * k, 0) + o * (.006 + .008 * k + .003 * sin(a)) for a in np.linspace(0, TAU, 34, endpoint=False)]), .0066, lambda p, o=o: o, 60, 6, True))
    J.append(kepang_tali(kurva([q + s * .030 + o * .020 + A(0, -.010, 0), q + s * .050 + o * .022 + A(0, -.030, 0), q + s * .046 + o * .022 + A(0, -.062, 0)], 14), .0060, lambda p, o=o: o, 60, 5)); jaring("tali_jerami", gabung(*J), t, "tali_jerami", garis=.0010)
    # kantong daun di punggung kanan
    q, o = pada(math.pi + .52, .836, .012); s = nrm(np.cross(A(0, 1, 0), o)); t = tulang("kantong_daun", "pinggul", q, (0, -.10, 0), 26, 3.0, 1.0, 44, tegak=False); TK.KAKU.add(t); jaring("kantong_daun", helai([q + A(0, -.022, 0) + o * .008, q + A(0, -.044, 0) + o * .016, q + A(0, -.078, 0) + o * .020, q + A(0, -.112, 0) + o * .014], [.0050, .0200, .0215, .0010], [.0050, .0110, .0120, .0010], lambda _: o, 13, 10, .95), t, "kantong_daun", 60, garis=.0012, rapat=1.4); jaring("tali_jerami", gabung(elip_jaring(q + A(0, -.022, 0) + o * .008, (.0075, .0060, .0070), None, 6, 9), *[tali_pilin(kurva([q + A(0, .014, 0), q + s * x + o * .010 + A(0, -.004, 0), q + A(0, -.022, 0) + o * .008], 8), .0026) for x in (-.007, .007)]), t, "tali_jerami", garis=.0008)

# ================================================================= jubah bawah hangus: dua sayap terbelah di depan dan belakang
def hem(sd, u):
    """tinggi ujung jubah; u 0 = tepi depan, 1 = tengah belakang"""
    d = .335 if sd < 0 else .385; return float(np.interp(u, [0, .07, .18, .30, .62, .90, 1.0], [d, d + .045, .455, .440, .425, .420, .432])) + float(sobek(np.array(u * 7.3 + (3.1 if sd > 0 else 0)), .078, .4 * sd)) + .020 * sin(u * 15 + 2 * sd) + .012 * sin(u * 31 + sd)
def jubah():
    for sd in (-1, 1):
        nu, nv = 54, 17; G = np.zeros((nv, nu, 3)); th0 = (.56, .86) if sd < 0 else (.60, .70)
        for i in range(nu):
            u = i / (nu - 1); h = hem(sd, u)
            for j in range(nv): v = j / (nv - 1); y = .868 + (h - .868) * v; a0 = th0[0] + (th0[1] - th0[0]) * v ** .8; a1 = math.pi - .012 - .075 * float(sst(-y, -.52, -.40)) + .10 * (1 - float(sst(-y, -.86, -.70))) * (sd < 0); th = sd * (a0 + (a1 - a0) * u); g = .0010 + (.0028 if sd < 0 else 0) + .0075 * v * sin(u * 21 + sd) + .012 * v ** 2 * sin(u * 8 + 1); G[j, i] = pada(th, y, g)[0]
        nk = np.cross(G[8, 27] - G[8, 26], G[9, 26] - G[8, 26]) @ (G[8, 26] * [1, 0, 1]); lembar("jubah", G if nk > 0 else G[:, ::-1], .0052, WS, "jubah", 80, garis=.0017, rapat=2.2, balik=nk <= 0, sd=sd)

# ================================================================= katana lahar
def katana():
    T = TU.TSU; B_ = TU.BIL; zc = TU.lengkung_z; bil = bilah_([(.008, -.0165, .0165, .0034), (B_ * .5, -.0160, .0160, .0032), (B_ * .90, -.0140, .0140, .0028), (B_ * .965, -.0110, .0075, .0020), (B_, -.0090, -.0080, .0005)], T, zc); E_ = lambda pr, seg=16: (lambda J: (J[0] * A(.86, 1, 1.12), J[1], J[2]))(putar_jaring(pr, (0, 0, 0), seg))
    gag = E_([(0, -.136), (.0138, -.135), (.0134, -.08), (.0124, -.02), (.0132, .04), (.0144, .080), (0, .081)]); em = [E_([(0, -.160), (.0110, -.159), (.0156, -.152), (.0164, -.134), (.0146, -.130), (0, -.129)], 14), E_([(.0100, .072), (.0170, .073), (.0170, .084), (.0100, .085)], 14), E_([(.006, T + .004), (.0138, T + .004), (.0128, T + .018), (.004, T + .019)], 10)]
    n = 60; a = np.linspace(0, TAU, n, endpoint=False); lidah = np.abs(np.sin(3.5 * a + .5 * np.sin(2 * a))) ** .6; r = .0300 + .0125 * lidah; tw = .16 * lidah; q = np.concatenate([np.stack([np.sin(a + tw * s) * r * s * .96, np.full(n, h), np.cos(a + tw * s) * r * s], 1) for s, h in ((.30, T - .0045), (.88, T - .0045), (1.0, T - .0020), (1.0, T + .0020), (.88, T + .0045), (.30, T + .0045))]); T_ = kisi(6, n, True); pel = (q, pal(q - q.mean(0), T_), np.zeros((len(q), 2)))
    y = np.linspace(T + .006, T + .720, 18); rr = np.interp(y, [y[0], y[-1] - .02, y[-1]], [.0215, .0200, .0165]); S_ = lambda a, b, k=1.0, n=10: (lambda J: (J[0] * A(.80, 1, 1), J[1], J[2]))(pipa(np.stack([0 * (q := np.linspace(a, b, n)), q, zc(q)], 1), np.interp(q, y, rr) * k, n, 14, acuan=lambda p: Z_, halus=False))
    lil = lambda a, b, m: gabung(*[S_(a + (b - a) * i / m, a + (b - a) * (i + .86) / m, 1.20 + .05 * (i % 2), 4) for i in range(m)])
    R, g0, f = pasang_pedang(TU, [("bilah", bil, "bilah", 25, False), ("gagang", gag, "gagang", 180, True), ("emas", gabung(*em), "emas_tua", 45, True), ("pelindung_api", pel, "pelindung_api", 40, True)], [("sarung_pedang", S_(y[0], y[-1] - .055, 1, 26), "sarung_lahar"), ("emas_tua", gabung(S_(y[0] - .001, y[0] + .016, 1.12, 4), S_(y[-1] - .066, y[-1] + .003, 1.12, 6)), "emas_tua"), ("tali_jerami", gabung(lil(T + .030, T + .072, 5), lil(T + .110, T + .150, 5)), "tali_jerami")])
    q1 = f((-.016, T + .050, .012)); P_ = kurva([titik_lilit(FO, t, y_, g)[0] for t, y_, g in ((.10, .858, .016), (.34, .852, .021), (.58, .846, .024))] + [q1], 26); jaring("tali_jerami", kepang_tali(P_, .0060, keluar, 60, 6), lambda V: campur(satu(len(V), "pinggul"), satu(len(V), "sarung"), sst(V[:, 0], .085, .140)), "tali_jerami", garis=.0009)

# ================================================================= warna
HANGUS = rgb("#383435")
def bakar(c, d, a, b=0.0, k=1.0, titik=None):
    """warna bara: c = warna kain, d = jarak dari ujung sobek (m), a, b = koordinat melintang untuk lidah api"""
    n = .020 * np.sin(a * 46 + 1.8 * np.sin(a * 21 + b)) + .012 * np.sin(a * 97 + 2.2 * np.sin(d * 60 + a * 30)) + .008 * np.sin(a * 171 + d * 90); q = (d + n * np.clip(d / .05, .25, 1)) / k
    c = lerp(c, rgb("#4d2725"), .85 * (1 - sst(q, .060, .125))); c = lerp(c, rgb("#6c3127"), .92 * (1 - sst(q, .040, .064))); c = lerp(c, rgb("#8d4c2c"), .95 * (1 - sst(q, .022, .034))); c = lerp(c, rgb("#ad713c"), .95 * (1 - sst(q, .008, .014))); return lerp(c, rgb("#2a1513"), .75 * garis_tipis(d - .0004, .0016))
def bara(c, P, k=1.0):
    """bercak bara kecil yang tersebar di kain"""
    q = np.sin(P @ A(41, 63, 29) + 2.2 * np.sin(P @ A(27, -38, 22))) * np.sin(P @ A(-57, 35, 48) + 1.7 * np.sin(P @ A(33, 41, -29))); m = sst(q, .90, .965) * k; return lerp(lerp(c, rgb("#7a3322"), .85 * m), rgb("#c47a3a"), .8 * sst(q, .965, .99) * k)
def warna():
    lukis.acak(131); wajah(kulit=KULIT, iris="#9a4f26", iris_bawah="#eab070", mata="tajam", bentuk=(.0832, 2.75, .77, 1.2000), pola=None, sorot="bulat", alis="#4a1f22", alis_gaya="tegas", alis_tebal=2.0, alis_miring=.30, hidung="tegas", mulut="miring", rona_pipi=.05, garis_mata="#2a1a1a", tinggi_mata=.79)
    warna_rambut("#6e2f37", ujung="#56232b", y_ujung=1.250, lembut=.06, kilau="#b77a7c", y_bawah=1.16, sorot="#7f3b42", serat=.7)
    cat_polos(merah_dalam="#5c2422", kimono_dalam="#5a2a24", kerah_putih="#cfc4b4", perban_polos="#c9bfad", kain_gelap="#2d2928", besi_tua="#55504d", emas_tua="#93793f", tali_merah="#6e2a27", merah_kulit="#5e2424", sandal="#5f4c3a", tabi_="#2c2a2c"); bahan("kilap", "besi_tua", "bilah"); bahan("licin", "emas_tua", "labu", "sarung_lahar", "pelindung_api"); g = g_; TM = rgb("#1a1717"); JR = rgb("#8c7d5e")
    def kulit_d(P, N, b):
        ds, pj = kulit_rata(KULIT); x, y, z = P.T; ax = np.abs(x); dp = z > .02; m = np.maximum(.75 * g(x, .0022) * sst(-y, -1.105, -1.07), .65 * g(y - 1.128 - .16 * ax, .0022) * (ax > .012) * (ax < .075)); m = np.maximum(m, .5 * g(y - 1.040 - .9 * np.clip(.030 - ax, 0, 1) ** 1.2, .0026)) * dp; k = lerp(np.ones((len(P), 3)), np.tile(A(.80, .66, .60), (len(P), 1)), m); return ds * k, pj * k
    def kimono(P, N, b):
        x, y, z = P.T; c = np.tile(HANGUS, (len(P), 1)); f = np.sin(9 * np.arctan2(x, z) + 26 * y + 2 * np.sin(18 * y + 4 * x)) * .5 + .5 * np.sin(34 * y + 7 * x * np.sign(z) + 2.2 * np.sin(12 * x)); c = lerp(c, HANGUS * .66, .55 * sst(f, .35, .85)); c = lerp(c, HANGUS * 1.35, .35 * sst(-f, .55, .95)); c = bara(c, P, .8); c = lerp(c, TM, .8 * g(x, .0010) * (z < 0) * (y < 1.14))
        dL = np.abs(XL(y) - x) + 9 * (z < 0) + 9 * (y > 1.13); c = lerp(c, rgb("#7a4326"), .85 * np.clip(1.5 - dL / .0028, 0, 1)); q = P - SENDI["kiri"][0]; s = q @ ARAH["kiri"]; a = np.arctan2(q[:, 2], q @ NORM["kiri"]); jl = np.linalg.norm(q - s[:, None] * ARAH["kiri"], axis=1); ln = (x > .12) & (jl < .11); d = -ujung_lengan(P) * -1; d = np.where(ln, np.abs(ujung_lengan(P)), 9.0); fl = np.sin(a * 5 + s * 46) * sst(s, .05, .16); c = np.where(ln[:, None], lerp(np.tile(HANGUS, (len(P), 1)), HANGUS * .62, .6 * sst(fl, .3, .9)), c); c = np.where(ln[:, None], bakar(c, d, a * .065, 1.0, .82), c)
        dk_ = np.where(x < -.05, np.abs(ketiak_k(P)), 9.0); c = lerp(c, rgb("#6a2826"), .95 * (1 - sst(dk_ + .010 * np.sin(y * 90 + z * 60), .022, .030))); return lerp(c, rgb("#2a1213"), .8 * g(dk_ - .0008, .0014))
    def krm(P, N, b): v = b["uvp"][:, 1] if b.get("uvp") is not None else 0 * P[:, 0]; c = np.tile(rgb("#6f2b29"), (len(P), 1)) * (1 + .10 * np.sin(P[:, 1] * 120 + P[:, 0] * 60))[:, None]; return lerp(c, rgb("#3c1614"), .75 * g(np.abs(v) - .80, .05))
    def krt(P, N, b): u, v = b["uvp"].T; v = v % 2; return lerp(np.tile(HANGUS * 1.08, (len(P), 1)) * (1.06 - .20 * v)[:, None], TM, .8 * g(v * .06 - .007, .0011))
    def pelat(c, u, v, X_, Y_, d): q = np.sin(X_ * 95 + 2 * np.sin(Y_ * 70)) * np.sin(Y_ * 110 + 2 * np.sin(X_ * 60)); c = lerp(c, rgb("#4a4543"), .25 * sst(q, .30, .9)); c = lerp(c, rgb("#5d4a42"), .30 * sst(-q, .60, .95)); gr = np.minimum(np.abs(X_ - .018 - .35 * (Y_ - .05)), np.abs(X_ + .034 + .22 * (Y_ - .04))); return lerp(c, rgb("#2e2a2a"), .7 * np.clip(1.5 - gr / .0011, 0, 1) * (np.abs(Y_ - .045) < .020))
    def sel(P, N, b):
        x, y, z = P.T; th = np.arctan2(x, z); f = np.sin(y * 190 + 3.2 * np.sin(th * 2.3 + 1) + 1.4 * np.sin(th * 7)); c = np.tile(rgb("#7b4e33"), (len(P), 1)); c = lerp(c, rgb("#52321f"), .60 * sst(f, .25, .85)); c = lerp(c, rgb("#8f6345"), .40 * sst(-f, .55, .95)); return lerp(c, rgb("#5c3a26"), .5 * usang(P))
    def ekor(P, N, b): x, v = b["uvp"].T; c = np.tile(rgb("#7e4f32"), (len(P), 1)) * (1.05 - .10 * v)[:, None]; f = np.sin(x * 7 + v * 5); c = lerp(c, rgb("#573520"), .55 * sst(f, .4, .95)); c = lerp(c, rgb("#5c3a26"), .6 * usang(P)); return lerp(c, rgb("#40251a"), .7 * g((1 - np.abs(x)) - .10, .05) + .6 * sst(v, .93, 1.0))
    def jub(P, N, b):
        u, v = b["uvp"].T; dlm = v > 1.5; v = v % 2; sd = b["sd"]; uu = 1 - u if b["balik"] else u; h = np.array([hem(sd, q) for q in np.linspace(0, 1, 400)]); ht = np.interp(uu, np.linspace(0, 1, 400), h); y = P[:, 1]; d = (1 - v) * (.868 - ht); c = np.tile(HANGUS, (len(P), 1)); f = np.sin(uu * 38 + 2.2 * np.sin(v * 5 + uu * 9)); c = lerp(c, HANGUS * .64, .50 * sst(f, .4, .95) * sst(v, .05, .4)); c = lerp(c, HANGUS * 1.32, .30 * sst(-f, .6, .95)); c = bara(c, P, .7 * sst(v, .3, .6)); tp = uu * .62 * .9; c = bakar(c, np.minimum(d, tp * 1.5 + .28 * (1 - v) + .010), uu * .62 + sd * .7, sd, 1.15); lb = np.minimum(np.hypot((uu - .66) * .60, (d - .095) * .42), np.hypot((uu - .40) * .62, (d - .070) * .5)); c = lerp(c, rgb("#b8662c"), .9 * (lb < .0125)); c = np.where((lb < .0085)[:, None], rgb("#171213"), c); dd = lerp(np.tile(rgb("#4f2a27"), (len(P), 1)), rgb("#8a4328"), .8 * (1 - sst(d, .01, .05))) * (1 + .10 * np.sin(uu * 40))[:, None]; return np.where(dlm[:, None], dd, c)
    def kaki_k(P, N, b): x, y, z = P.T; c = np.tile(rgb("#4a372e"), (len(P), 1)) * (1 + .10 * np.sin(y * 70 + 3 * np.sin(x * 60)) + .05 * np.sin(z * 200))[:, None]; return lerp(c, rgb("#2b1f1a"), .5 * usang(P))
    def kering(c, u, v, X_, Y_, d): c = lerp(c, rgb("#3b2a23"), .55 * sst(np.sin(Y_ * 60 + 3 * np.sin(X_ * 70)), .4, .95)); c = lerp(c, rgb("#7a5a48"), .45 * np.exp(-(X_ / .012) ** 2) * (v > .12) * (v < .85)); return lerp(c, rgb("#7a3c28"), .5 * sst(np.sin(X_ * 160 + Y_ * 70) * np.sin(Y_ * 110 - X_ * 60), .82, .97))
    def cel(P, N, b): x, y, z = P.T; u = np.abs(x) - LP; a = np.arctan2(u, z); c = np.tile(rgb("#424142"), (len(P), 1)); f = np.sin(96 * y + 3 * np.sin(a * 3)) * np.exp(-((y - .395) / .04) ** 2) + .9 * np.sin(5 * a + 13 * y + 1) * sst(y, .42, .54) * (1 - sst(y, .60, .68)); c = lerp(c, rgb("#2a292b"), .65 * sst(f, .25, .85)); c = lerp(c, rgb("#555354"), .45 * sst(-f, .4, .9)); c = lerp(c, rgb("#5a3a2c"), .35 * usang(P) * (y < .5)); return lerp(c, rgb("#1d1b1d"), .7 * g(u * 1.0 - .012 - .10 * np.clip(.6 - y, 0, 1) * 0, .0011) * (z > 0) * (y > .42))
    def jerami(P, N, b): return np.tile(JR, (len(P), 1)) * (1 + .20 * np.sin(P @ A(620, 940, 520)) + .08 * N[:, 1])[:, None]
    def tabi_(P, N, b): x, y, z = P.T; u = np.abs(x) - LP; c = np.tile(rgb("#343133"), (len(P), 1)) * (1 + .10 * np.sin(z * 90 + 3 * np.sin(u * 60)))[:, None]; return lerp(c, rgb("#171516"), .85 * g(u + .0125, .0012) * (z > .064))
    def labu_(P, N, b):
        q = lokal_(b, P); c = ramp(np.clip((q[:, 1] + .055) / .15, 0, 1), [(0, "#7e6a42"), (.35, "#a08a5a"), (.7, "#94804f"), (1, "#74603a")]); c = c * (1 + .05 * np.sin(q[:, 1] * 120 + q[:, 0] * 60))[:, None]; X_, Y_ = q[:, 0] - .004, q[:, 1] + .020; r = np.hypot(X_, Y_); a = np.arctan2(X_, Y_); api = r - .0150 * (.62 + .38 * np.abs(np.cos(1.5 * a)) ** .7); return lerp(c, rgb("#5b3a22"), .85 * np.clip(1.5 - np.abs(api) / .0014, 0, 1) * (q[:, 2] > 0) + .85 * (r < .0042) * (q[:, 2] > 0))
    def gagang(P, N, b): q = lokal_(b, P); a = np.arctan2(q[:, 0], q[:, 2]); k = np.abs(((q[:, 1] / .0260) % 1) - .5) * 2; bl_ = np.minimum(np.abs(a), math.pi - np.abs(a)) * 0 + np.abs(np.abs(a) - math.pi / 2); m = k * .85 + bl_ / (math.pi / 2) * 1.15; c = np.tile(rgb("#6b2426"), (len(P), 1)) * (1 + .12 * np.sin(q[:, 1] * 900 + a * 4))[:, None]; c = np.where((m < .52)[:, None], rgb("#a08a66"), c); return lerp(c, rgb("#2d0f10"), .85 * g(m - .56, .07))
    def pel_api(P, N, b): q = lokal_(b, P); r = np.hypot(q[:, 0], q[:, 2]); a = np.arctan2(q[:, 0], q[:, 2]); c = ramp(np.clip((r - .012) / .030, 0, 1), [(0, "#5a2a18"), (.35, "#8a4020"), (.7, "#a87a34"), (1, "#c09a4a")]); f = np.sin(a * 7 + r * 260); return lerp(c, rgb("#c05a24"), .7 * sst(f, .35, .85) * (r > .018))
    def lahar(P, N, b):
        q = lokal_(b, P); y = q[:, 1] - TU.TSU; a = np.arctan2(q[:, 0], q[:, 2]); c = np.tile(rgb("#232125"), (len(P), 1)) * (1 + .25 * np.clip(np.cos(a * 2), 0, 1))[:, None]; w1 = y * 26 + 1.2 * np.sin(a * 2 + y * 11) + .8 * np.sin(y * 47 + a); r = np.minimum(np.abs(np.sin(a * 1.0 + 1.6 * np.sin(w1 * .55) + .5)), 1); r2 = np.abs(np.sin(w1 * .8 + 2.2 * np.sin(a * 1.5))); kuat = sst(y, .18, .52) * (1 - .4 * sst(np.sin(y * 31 + 1), .3, .9)); m = np.minimum(r / .11, (r2 + .25 * np.abs(np.sin(a + y * 9))) / .10); c = lerp(c, rgb("#7a2a1a"), .85 * np.clip(2.1 - m, 0, 1) * kuat); return lerp(c, rgb("#e07a34"), .95 * np.clip(1.15 - m, 0, 1) * kuat)
    def bilah_c(P, N, b): q = lokal_(b, P); y = q[:, 1] - TU.TSU; zc = q[:, 2] - TU.lengkung_z(q[:, 1]); c = np.tile(rgb("#8f9098"), (len(P), 1)); hm = zc - .0015 - .0038 * np.sin(y * 95 + 1.6 * np.sin(y * 41)) - .0016 * np.sin(y * 210); c = np.where((hm > 0)[:, None], rgb("#cfd0d8"), c); c = lerp(c, rgb("#b0502a"), .75 * g(hm, .0016)); return lerp(c, rgb("#62636c"), .6 * g(zc + .0085, .0014))
    TPK = ((-.86, .012), (.86, .012), (-.86, -.012), (.86, -.012)); BJ = "#6a6766"
    for n, f in dict(dada_kulit=kulit_d, kimono=kimono, kerah_merah=krm, kerah_tegak=krt, kulit_tua=cat_kulit("#4f3527"), kulit_gelap=cat_kulit("#332a26"), pelat_bahu=cat_pelat(BJ, "#827f7c", TPK, .0042, .42, pelat), pelat_tepi=cat_pelat("#625f5e", "#827f7c", None, .0040, .42), pelindung=cat_pelat("#565354", "#76736f", None, .0045, .42, pelat), pelindung_tangan=cat_pelat("#4d4a4b", "#6e6b68", None, .0034, .42), perban=cat_perban_lengan("#c9bfad", "#8a7c68", .0165), selempang=sel, selempang_polos=lambda P, N, b: sel(P, N, b) * 1.05, ekor_selempang=ekor, jubah=jub, celana=cel, kulit_kaki=kaki_k, kulit_kering=cat_pelat("#5a4234", "#4a352a", None, .0060, .45, kering), tali_jerami=jerami, tabi=tabi_, labu=labu_, kantong_daun=lambda P, N, b: np.tile(rgb("#7d6f4c"), (len(P), 1)) * (1 + .10 * np.sin(P[:, 1] * 260))[:, None], gagang=gagang, pelindung_api=pel_api, sarung_lahar=lahar, bilah=bilah_c, tangan=cat_tangan(KULIT, dict(kanan=-1, kiri=.44), "#2b2625")).items(): cat_fungsi(n, f)

def bentuk():
    warna(); kulit(); rambut_kaien(); baju(); tali_dada(); bawahan(); jubah(); selempang(); lengan_(); pelindung_bahu(); tangan(warna="tangan"); katana()

try: from jurus import gerak, EFEK_SENDIRI
except ImportError:
    def gerak(): klip_siap("Diam", "Jalan")
