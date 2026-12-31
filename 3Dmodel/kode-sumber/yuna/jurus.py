# jurus.py - gerakan Yuna: salam hormat, lempar tiga jimat, Lentera Penjaga (kubah cahaya), Seribu Bangau (origami bangau keluar dari lengan baju)
from gerak_alat import *; import efek_jurus as EJ; from efek_jurus import lin, PUTIH, bintang, lingkaran, garis3, kejut, percikan, percik_kilau, percik_sekali, taburan, cincin, hujan, tahan
from burung import *
EFEK_SENDIRI = {}; MB, JG, KN_, KR_ = lin("#ff4a3a"), lin("#ff9a4a"), lin("#ffd98a"), lin("#fff2de"); XY = ((A(1, 0, 0), A(0, 1, 0)),); Z__ = A(0, 0, 1); NB = 9
bunga = lambda lo=.012, hi=.026: (lambda c: bintang(c, EJ._r.uniform(lo, hi), KN_ if EJ._r.uniform() < .6 else MB, 1.0, .22))
def segel_():
    """lingkaran segel menghadap depan: cincin, belah ketupat bersarang, coretan huruf jimat"""
    tg = lambda J: (J[0] @ rx(90).T, J[1], J[2]); L_ = [tg(lingkaran(r, w, c, a, 0, 73)) for r, w, c, a in ((1.0, .040, MB, .95), (.93, .012, KN_, .95), (.62, .020, MB, .9))]; q = lambda P, w, c, a: L_.append(EK.pita_efek(np.array([(*p, 0) for p in P], float), lambda p: Z__, np.full(len(P), w), c, c, np.full(len(P), a), 1))
    for r in (.60, .40, .20): P = [(0, r), (r, 0), (0, -r), (-r, 0), (0, r)]; [q(np.linspace(a, b, 5), .016, MB if r != .40 else KN_, .95) for a, b in zip(P[:-1], P[1:])]
    for k in range(8):
        b = TAU * k / 8; e, s = A(math.cos(b), math.sin(b))[:2], A(-math.sin(b), math.cos(b))[:2]
        for d, l in ((.70, .055), (.77, .038), (.84, .060)): q([e * d - s * l, e * d, e * d + s * l], .013, MB, .9)
        q([e * .68, e * .76, e * .86], .011, MB, .9)
    return EK.gab(L_)
def bangun_efek():
    EJ.benih(131)
    for i in range(3): EFEK_SENDIRI[f"efek_percik_{i + 1}"] = percikan(bunga(.014, .032), 11, (.03, .20), JG, .10)
    for i in (1, 2): EFEK_SENDIRI[f"efek_hujan_{i}"] = taburan(bunga(.008, .018), 34, 1.0, (.0, 1.8), (-.8, 1.0))
    EFEK_SENDIRI["efek_kejut"] = kejut(MB, JG, bunga(.016, .032), 20); EFEK_SENDIRI["efek_segel"] = segel_(); J = segel_(); EFEK_SENDIRI["efek_segel_tanah"] = (J[0] @ rx(-90).T, J[1], J[2])
    # jimat kertas: lembar dan coretan di kedua sisi
    L_ = [(*lipat_kertas([(-.030, -.075, 0), (.030, -.075, 0), (.030, .075, 0), (-.030, .075, 0)], .0024), "#ead0a6")]
    for z in (-.0022, .0022):
        for y, w in ((.048, .019), (.034, .011), (.020, .020), (.000, .013), (-.014, .020), (-.028, .010), (-.044, .018)): L_.append((*lipat_kertas([(-w, y - .0028, z), (w, y - .0028, z), (w, y + .0028, z), (-w, y + .0028, z)], .0012), "#b8382c"))
        for y0, y1, x in ((.018, .052, 0), (-.030, .002, .004)): L_.append((*lipat_kertas([(x - .0026, y0, z), (x + .0026, y0, z), (x + .0026, y1, z), (x - .0026, y1, z)], .0012), "#b8382c"))
    V, T, C_ = [], [], []; J = padatkan(L_[:1], .0022, "#6a3a2a"); J2 = padatkan(L_[1:], 0); JM = EK.gab([J, J2])
    for i in range(3): EFEK_SENDIRI[f"efek_padat_jimat_{i + 1}"] = JM
    u = np.linspace(0, 1, 9); JK_ = EK.gab([EK.pita_efek(np.stack([0 * u, 0 * u, -.06 - .60 * u], 1), lambda p, o=o: o, .030 * (1 - u) + .001, KN_, MB, .75 * (1 - u), 1) for o in (A(1, 0, 0), A(0, 1, 0))])
    for i in range(3): EFEK_SENDIRI[f"efek_jejak_jimat_{i + 1}"] = JK_
    bangun_bangau(EFEK_SENDIRI, "bangau"); bangun_bangau(EFEK_SENDIRI, "bangau_merah", "#c04438", "#efe6da", "#a5372e"); salin_bangau(EFEK_SENDIRI, NB, "bangau", "bangau_merah"); [EFEK_SENDIRI.pop(f"efek_padat_{n}{k}") for n in ("bangau", "bangau_merah") for k in ("", "_kanan", "_kiri")]
    # kubah lentera dan api arwah
    L_ = []; t = np.linspace(0, math.pi / 2, 22)
    for k in range(12): b = TAU * k / 12; P_ = np.stack([np.cos(t) * math.cos(b), np.sin(t), np.cos(t) * math.sin(b)], 1); L_.append(EK.pita_efek(P_, lambda p: nrm(p), .012 * np.cos(t * .9) + .002, KN_, KR_, .60 * np.cos(t * .85), 1))
    for h in (0, 24, 46, 66): r = math.cos(math.radians(h)); L_.append(lingkaran(r, .010 if h else .026, KN_ if h else MB, .75, math.sin(math.radians(h))))
    for k in range(6): b = TAU * (k + .5) / 6; c = A(math.cos(b) * .80, .60, math.sin(b) * .80); s_ = nrm(np.cross(A(0, 1, 0), c)); o = nrm(c); y_ = np.cross(o, s_); L_ += [EK.pita_efek(np.array([c + (s_ * x + y_ * y) * .12 for x, y in ((0, 1), (1, 0), (0, -1), (-1, 0), (0, 1))]), lambda p, o=o: o, np.full(5, .009), MB, MB, np.full(5, .85), 1), bintang(c, .05, KN_, .9, .2)]
    EFEK_SENDIRI["efek_kubah"] = EK.gab(L_); EFEK_SENDIRI["efek_cahaya_lentera"] = EK.gab([EK.halo(A(0, 0, 0), 1.0, lin("#ffae5a"), .50, 9, 20), EK.halo(A(0, 0, 0), .40, KR_, .75, 7, 16)])
    api = EK.gab([EJ.lidah((0, 0, 0), .22, .050, KR_, MB, .95, (.02, .02)), EJ.lidah((.01, .0, .0), .15, .040, KN_, JG, .9, (-.03, .01)), EK.halo(A(0, .05, 0), .11, JG, .6, 6, 14)])
    for i in range(5): EFEK_SENDIRI[f"efek_arwah_{i + 1}"] = api
bangun_efek(); LB = (.10, .30, .10); TJ_ = (.02, .95, .80); JP = (.55, .75, .75)
def z_(g, pg, bd, kn, kr, ka=None, ki=None, **x):
    """ka, ki = (angkat, buka, putar, siku[, jari[, puntir]]) lengan kanan dan kiri"""
    for n, q in (("kanan", ka), ("kiri", ki)):
        if q: x[f"lengan_{n}"] = q[:3]; x[f"siku_{n}"] = q[3]; x[f"jari_{n}"] = q[4] if len(q) > 4 else LB; x[f"puntir_{n}"] = q[5] if len(q) > 5 else 0
    return T_(g, pg, bd, kn=kn, kr=kr, **x)
def salam():
    """dua tangan bertemu di depan, membungkuk dalam, tegak kembali"""
    s = lambda **x: GR.satukan(P(**{**dict(geser=(0, -.020, 0), pinggul=(0, 0, 0), badan=(3, 0, 0), kepala=(4, 0, 0), lengan_kanan=(44, 6, 40), siku_kanan=74, lengan_kiri=(44, 6, 40), siku_kiri=74, jari_kanan=(.05, .08, .05), jari_kiri=(.05, .08, .05), tapak_kanan=(.020, 0, 0, -6, 0, 0, 0), tapak_kiri=(-.020, 0, 0, 6, 0, 0, 0)), **x}), .024)
    k0 = dict(tapak_kanan=(.004, .016, -.012, -8, 0, 8, 0)); K = [(0, D0), (.30, P(geser=(0, -.018, 0), badan=(2, 0, 0), lengan_kanan=(24, 16, 24), siku_kanan=50, lengan_kiri=(24, 16, 24), siku_kiri=50, tapak_kanan=(.004, .016, -.014, -10, 0, 8, 0), tapak_kiri=(.004, 0, .020, 8, 0, 0, 0))), (.60, s()), (.85, s()), (1.35, s(geser=(0, -.030, -.060), pinggul=(20, 0, 0), badan=(20, 0, 0), kepala=(14, 0, 0))), (1.95, s(geser=(0, -.030, -.062), pinggul=(21, 0, 0), badan=(21, 0, 0), kepala=(14, 0, 0))), (2.50, s(badan=(2, 0, 0), kepala=(-2, 0, 0))), (2.75, s(badan=(2, 0, 0), kepala=(-2, 0, 0))), (3.2, D0)]; f = Kurva(K, 3.2)
    def g(t): k = f(t); k["kedip"] = float(sst(t, 1.05, 1.25) * (1 - sst(t, 2.0, 2.2))); return k
    klip("Salam_Hormat", 3.2, g, efek_sendiri=percik_kilau(lambda W: W["lonceng"][:3, 3] + W["lonceng"][:3, :3] @ A(0, -.07, -.03), [(1.20, 1.45, .35), (2.25, 2.50, .35)]))
def jimat():
    """mengambil tiga jimat dari lengan baju kiri, mengangkatnya di depan wajah, lalu melemparnya; jimat membuka segel di udara"""
    k1, k2 = KN(-.150, -.026, toleh=-28), KR(.080); PG = lambda W: W["lengan_baju_kiri"][:3, 3] + W["lengan_baju_kiri"][:3, :3] @ A(.02, -.05, .05)
    K = [(0, D0), (.40, z_((.004, -.040, 0), (3, 10, 0), (7, 16, 0), KN(-.060, toleh=-20), KR(.080), None, (46, 10, 34, 74), pd=(.9, 12, 10))), (.58, z_((.004, -.042, 0), (3, 10, 0), (7, 18, 0), KN(-.060, toleh=-20), KR(.080), None, (46, 10, 34, 76), pd=(.9, 12, 10))), (.92, z_((0, -.050, -.010), (2, -10, 0), (2, -14, 0), k1, k2, None, (30, 24, 16, 60), pd=(1, 0, 2))), (1.40, z_((0, -.056, -.016), (2, -12, 0), (3, -16, 0), k1, k2, None, (26, 26, 14, 60), pd=(1, 0, 3))), (1.62, z_((-.004, -.080, -.036), (4, -26, 0), (5, -34, -2), KN(-.150, -.026, toleh=-30), KR(.060, naik=6), None, (64, 10, 20, 50), pd=(1, 0, 2))),
         (1.78, z_((.002, -.110, .110), (8, 14, 0), (15, 18, 2), KN(-.150, -.026, toleh=-22, jin=36), KR(.270), None, (4, 40, 4, 58), pd=(1, 0, 0))), (1.95, z_((.002, -.114, .118), (8, 20, 0), (16, 26, 2), KN(-.150, -.026, toleh=-22, jin=38), KR(.270), None, (-10, 44, 0, 54), pd=(1, 0, 0))), (2.60, z_((.002, -.104, .112), (6, 16, 0), (11, 18, 0), KN(-.150, -.026, toleh=-22, jin=34), KR(.270), None, (-4, 40, 4, 56), pd=(1, 0, -4))), (2.95, z_((0, -.050, .040), (3, 8, 0), (5, 6, 0), KN(-.090, toleh=-20, jin=12), KR(.180, y=.014, naik=4), None, (6, 26, 8, 36), pd=(.8, 0, -2))), (3.4, D0)]
    muka = lambda W: di_kepala(W, (-.088, 1.205, .170)); L_ = [G(0, (-.19, -.34, .10), (0, -.9, .3), (0, 0, -1), 0), G(.42, PG, (.80, -.30, .30), (0, .2, -1)), G(.58, PG, (.80, -.30, .30), (0, .2, -1)), G(.76, (-.06, -.02, .40), (.45, .80, .20), (0, 0, -1)), G(.94, muka, (.10, .97, .10), (0, .1, -1)), G(1.40, muka, (.10, .97, .10), (0, .1, -1)), G(1.62, (-.36, .16, .02), (-.35, .92, -.10), (.4, 0, -.9)), G(1.72, (-.26, .10, .36), (-.10, .66, .74), (.2, -.74, .66)), G(1.80, (-.03, -.03, .53), (.20, .05, .98), (0, -1, .05)), G(1.98, (.13, -.12, .45), (.60, -.08, .80), (-.1, -1, 0)), G(2.60, (.10, -.10, .46), (.52, .02, .85), (-.1, -1, 0)), G(3.4, (-.19, -.34, .10), (0, -.9, .3), (0, 0, -1), 0)]
    t0, t1 = 1.775, 2.12; sim = {}; TJ3 = (A(-.40, 1.30, 1.10), A(.0, .86, 1.16), A(.40, 1.30, 1.10))
    def dtg(W, i): M = W["tangan_kanan"][:3, :3]; d_, pn_ = M @ ARAH["kanan"], M @ JARI["kanan"]["pn"]; z__ = M @ A(0, 0, 1); a = math.radians((i - 1) * 20); y = d_ * math.cos(a) + z__ * math.sin(a); x = nrm(np.cross(y, pn_)); return GR.ujung_tangan(W, "kanan", .088, .012) + y * .062 + pn_ * (i - 1) * .003, np.stack([x, y, np.cross(x, y)], 1)
    def lembar_(i):
        def f(t, W):
            if t < .62 or t > 2.92: return NOL
            if t < t0: p, R = dtg(W, i); return p, R, .85 * float(sst(t, .62, .84))
            if i not in sim: sim[i] = dtg(W, i)
            u = min(1, (t - t0) / (t1 - t0)); q = 1 - (1 - u) ** 1.8; p = sim[i][0] * (1 - q) + TJ3[i] * q + A(0, .10 * math.sin(math.pi * u), 0); R = GR.campur_putar(sim[i][1], rz((1 - i) * 18), float(sst(u, .55, 1))) @ rz(720 * (1 - u) ** 1.5 * (1 if i != 1 else -1)); s = .85 + .5 * u; return p + A(0, .012 * math.sin(5 * t + i), 0), R, s * (1 if t < 2.70 else max(.001, (2.92 - t) / .22))
        return f
    def jejak(i):
        def f(t, W):
            if not t0 + .02 < t < t1 + .10 or i not in sim: return NOL
            u = (t - t0) / (t1 - t0); q = 1 - (1 - min(u, 1)) ** 1.8; p = sim[i][0] * (1 - q) + TJ3[i] * q + A(0, .10 * math.sin(math.pi * min(u, 1)), 0); d = nrm(TJ3[i] - sim[i][0]); x = nrm(np.cross(A(0, 1, 0), d)); return p, np.stack([x, np.cross(d, x), d], 1), max(.01, 1 - max(0, u - .7) / .6)
        return f
    sg = lambda t, W: (A(0, 1.14, 1.12), rz(70 * (t - 2.1)), .62 * float(sst(t, 2.08, 2.30)) * (1 + .03 * math.sin(22 * t)) * float(1 - sst(t, 2.66, 2.92)) + .001) if 2.08 < t < 2.92 else NOL
    susun_alat("Lempar_Jimat", 3.4, K, {"kanan": L_}, jari=("kanan",), jari_kunci={"kanan": [(0, (.14, .2, .1)), (.40, LB), (.60, JP), (1.76, JP), (1.84, (0, .1, 0)), (2.6, (0, .1, 0)), (3.4, (.14, .2, .1))]}, efek_sendiri={**{f"efek_padat_jimat_{i + 1}": lembar_(i) for i in range(3)}, **{f"efek_jejak_jimat_{i + 1}": jejak(i) for i in range(3)}, "efek_segel": sg, "efek_kejut": cincin([(2.12, 1.0, .9)], .6), **percik_sekali(lambda W: A(0, 1.12, 1.14), [(2.12, 2.9, 2.0), (2.68, 3.3, 1.8)], jatuh=.35)})
def penjaga():
    """lentera diambil dari pinggul, diangkat; kubah cahaya melindungi, api arwah mengitari"""
    GG = (.95, 1, .9); ki = lambda a, b, c, s: (a, b, c, s)
    K = [(0, D0), (.45, z_((.006, -.050, 0), (4, 14, 1), (9, 22, 4), KN(-.050), KR(.060), None, (8, 34, 8, 34), pd=(.8, 24, 20))), (.62, z_((.006, -.052, 0), (4, 14, 1), (9, 22, 4), KN(-.050), KR(.060), None, (8, 34, 8, 34), pd=(.8, 22, 20))), (1.10, z_((0, -.026, .010), (1, 0, 0), (-3, -4, 0), KN(-.080, jin=8), KR(.080), None, (60, 14, 30, 88, TJ_), pd=(1, 0, -10))), (1.45, z_((0, -.012, .012), (0, 0, 0), (-6, -4, 0), KN(-.080, jin=12), KR(.080), None, (66, 12, 34, 92, TJ_), pd=(1, 0, -14))), (2.30, z_((0, -.018, .010), (0, 0, 0), (-5, -3, 0), KN(-.080, jin=10), KR(.080), None, (64, 12, 34, 92, TJ_), pd=(1, 0, -10))), (2.95, z_((0, -.012, .012), (0, 0, 0), (-6, -4, 0), KN(-.080, jin=12), KR(.080), None, (66, 12, 34, 92, TJ_), pd=(1, 0, -12))), (3.45, z_((.006, -.052, 0), (4, 14, 1), (9, 22, 4), KN(-.050), KR(.060), None, (8, 34, 8, 34), pd=(.8, 24, 20))), (4.1, D0)]
    pg_ = lambda W: W["lentera"][:3, 3] + A(-.01, .015, .01); Y0, N0 = (.55, -.80, .20), (.2, -.1, -1)
    L_ = [G(0, (-.20, -.36, .08), (0, -.9, .3), (0, 0, -1), 0), G(.42, pg_, Y0, N0), G(.62, pg_, Y0, N0), G(.85, (-.06, -.14, .40), (.10, -.10, .98), (.3, -.95, -.1)), G(1.20, (-.17, .20, .36), (-.06, .42, .90), (.1, -.90, .42)), G(1.45, (-.17, .27, .32), (-.06, .56, .83), (.1, -.83, .56)), G(2.95, (-.17, .27, .32), (-.06, .56, .83), (.1, -.83, .56)), G(3.20, (-.06, -.10, .40), (.10, -.10, .98), (.3, -.95, -.1)), G(3.42, pg_, Y0, N0), G(3.58, pg_, Y0, N0), G(4.1, (-.20, -.36, .08), (0, -.9, .3), (0, 0, -1), 0)]
    api = lambda W: W["lentera_tangan"][:3, 3] + W["lentera_tangan"][:3, :3] @ A(0, -.106, 0); q = lambda t: float(sst(t, .90, 1.45) * (1 - sst(t, 2.85, 3.20)))
    def kubah(t, W): u = float(sst(t, 1.45, 1.80)); v = float(1 - sst(t, 2.80, 3.10)); return (A(0, .01, .05), ry(26 * (t - 1.4)), A(1.02, 1.06, 1.02) * (.25 + .75 * u) * (1.6 * v if v < .6 else 1) * (1 + .012 * math.sin(9 * t)) + .001) if 1.45 < t < 3.08 and v > .02 else NOL
    def arwah(i):
        def f(t, W): a = 1.9 * (t - 1.2) + TAU * i / 5; r = .66 + .05 * math.sin(3 * t + i); s = float(sst(t, 1.15 + .08 * i, 1.55 + .08 * i) * (1 - sst(t, 2.80, 3.10))); return (A(r * math.sin(a), .98 + .16 * math.sin(2.1 * t + 1.7 * i), r * math.cos(a)), rx(0), A(1, 1 + .15 * math.sin(17 * t + i), 1) * s) if s > .02 else NOL
        return f
    susun_alat("Lentera_Penjaga", 4.1, K, {"kanan": L_}, jari=("kanan",), jari_kunci={"kanan": [(0, (.14, .2, .1)), (.40, (.3, .4, .2)), (.56, GG), (3.48, GG), (3.66, (.3, .4, .2)), (4.1, (.14, .2, .1))]}, tampak={"hunus": [(.56, 3.50)]}, efek_sendiri={"efek_cahaya_lentera": lambda t, W: (api(W), np.eye(3), .40 * q(t) * (1 + .05 * math.sin(17 * t))) if q(t) > .01 else NOL, "efek_kubah": kubah, "efek_segel_tanah": tahan(1.30, 1.70, 2.75, 3.10, lambda W, t: A(0, .014, .05), lambda t: ry(-40 * (t - 1.3)), 1.0), "efek_kejut": cincin([(1.50, .05, 1.0)], .7), **{f"efek_arwah_{i + 1}": arwah(i) for i in range(5)}, **hujan(1.3, 3.3, .05, turun=-.16)})
def bangau_():
    """lengan baju disilangkan, dibuka sambil berputar; origami bangau berhamburan keluar, mengitari Yuna, lalu melesat ke depan mengikuti telunjuknya"""
    k1, k2 = KN(-.070, toleh=-18), KR(.070)
    K = [(0, D0), (.45, z_((0, -.070, 0), (4, -10, 0), (12, -12, 0), k1, k2, (62, 4, 62, 78), (56, 4, 62, 82), kepala=(8, 0, 0))), (.72, z_((0, -.080, 0), (5, -14, 0), (14, -16, 0), k1, k2, (64, 2, 66, 78), (58, 2, 66, 82), kepala=(10, 0, 0))), (.98, z_((0, -.026, .010), (0, 0, 0), (-2, 0, 0), KN(-.050, .010, y=.020, toleh=0, jin=20, gt=.3), KR(.020, -.010, toleh=0, jin=26), (66, 74, 0, 22), (66, 74, 0, 22), pd=(.7, 0, -4))), (1.30, z_((0, .000, .006), (-1, 0, 0), (-6, 0, 0), KN(.060, .020, y=.050, toleh=0, jin=24, gt=.6), KR(.0, -.030, toleh=0, jin=32), (84, 82, 0, 12), (84, 82, 0, 12), pd=(.7, 0, -8))), (1.60, z_((0, -.020, .006), (0, 0, 0), (-5, 0, 0), KN(-.040, toleh=-10), KR(.060, toleh=8, jin=6), (92, 76, 0, 16), (92, 76, 0, 16), pd=(.8, 0, -12))),
         (2.20, z_((0, -.018, .004), (0, 0, 0), (-7, 0, 0), KN(-.050), KR(.060), (112, 62, 0, 20), (112, 62, 0, 20), pd=(.9, 0, -18))), (2.55, z_((0, -.050, -.030), (3, -20, 0), (3, -26, 0), KN(-.140, -.026, toleh=-28), KR(.070), (110, 30, 0, 70), (50, 40, 10, 56), pd=(1, 0, -6))), (2.74, z_((.002, -.108, .112), (8, 12, 0), (14, 20, 0), KN(-.140, -.026, toleh=-20, jin=36), KR(.260), (88, 10, 0, 10, TJ_), (-12, 42, 0, 48), pd=(1, 0, 0))), (3.45, z_((.002, -.104, .110), (7, 11, 0), (12, 18, 0), KN(-.140, -.026, toleh=-20, jin=34), KR(.260), (90, 10, 0, 10, TJ_), (-10, 40, 0, 50), pd=(1, 0, -4))), (3.90, z_((0, -.050, .044), (3, 6, 0), (5, 4, 0), KN(-.080, jin=12), KR(.180, y=.012, naik=4), (30, 20, 8, 36), (6, 24, 8, 34), pd=(.8, 0, -2))), (4.4, D0)]
    g = np.random.default_rng(17); D_ = [(g.uniform(0, .45), g.uniform(-.10, .14), g.uniform(-1, 1), g.uniform(.85, 1.25)) for _ in range(NB)]; from scipy.interpolate import PchipInterpolator as Pc
    def ekor(i):
        dt, r_, j, s0 = D_[i]; sd = 1 if i % 2 else -1; t0 = .96 + dt; T = [t0]; Q = [(sd * .52, 1.10, .16 * j + .10)]
        a0 = sd * 75 + 20 * j; n = 7
        for k in range(1, n): T.append(t0 + (2.62 - t0) * k / (n - 1)); a = math.radians(a0 + 62 * k + 8 * j); rr = .62 + r_ + .10 * math.sin(k); Q.append((rr * math.sin(a), .75 + 1.05 * k / (n - 1) + .16 * j + .20 * (i / NB), rr * math.cos(a)))
        ti = 2.66 + .055 * i; T += [ti + .16, ti + .42, ti + .75, ti + 1.05]; x = ((i % 3) - 1) * .34 + .05 * j; y = 1.05 + ((i // 3) - 1) * .26; Q += [(x * .8, y + .22, .70), (x, y, 1.45), (x * 1.5, y + .02, 2.5), (x * 2.2, y + .30, 3.6)]; f = Pc(T, np.array(Q)); fv = f.derivative(); te = T[-1]
        def h(t, W):
            if not t0 < t < te: return None
            d = nrm(fv(t) + 1e-6); up = A(0, 1, 0); x_ = nrm(np.cross(up, d)); R = np.stack([x_, np.cross(d, x_), d], 1); c = float(sst(t, 2.6, 2.9)); return dict(p=f(t), R=R @ rz(18 * math.sin(2 * t + i) * (1 - c)), kepak=16 + 34 * math.sin(TAU * (3.0 + .25 * j) * t + 1.3 * i) * (1 - .45 * c), s=s0 * 1.15 * float(sst(t, t0, t0 + .30) * (1 - sst(t, te - .22, te))) + .001)
        return gerak_bangau(h, "bangau", i + 1)
    ef = {}; [ef.update(ekor(i)) for i in range(NB)]
    susun_alat("Seribu_Bangau", 4.4, K, {}, arah=[(.78, 0), (1.62, 360), (4.4, 360)], efek_sendiri={**ef, "efek_segel_tanah": tahan(.80, 1.30, 2.60, 2.95, lambda W, t: A(0, .014, .02), lambda t: ry(60 * t), .95), "efek_kejut": cincin([(.96, .0, .85), (2.74, .30, .95)], .65), **hujan(.95, 3.7, .1, turun=-.10), **percik_sekali(lambda W: A(0, 1.05, .10), [(.95, 1.6, 1.8)], jatuh=.2), **percik_kilau(lambda W: GR.ujung_tangan(W, "kanan", .12), [(2.70, 3.05, 1.0)], nama="efek_percik_")})
def gerak():
    from tokoh import PB_, UKURAN
    KEPALA[0] = UKURAN["kepala"]; luar_rok(PB_, UKURAN["kaki"], UKURAN["badan"], lengan_baju_kiri=.050, lengan_baju_kanan=.050, lentera=.050); klip_siap("Diam", "Jalan", "Lari", "Lompat"); lari_biasa(26, 62, 24)
    def rendah(t, k, l):
        for n in ("kanan", "kiri"): q = np.array(k[f"lengan_{n}"], float); k[f"lengan_{n}"] = (min(q[0], 0) + max(q[0], 0) * .45, 20 + q[1] * .5, q[2])
    def lebar(t, k, l):
        for n in ("kanan", "kiri"): q = np.array(k[f"lengan_{n}"], float); k[f"lengan_{n}"] = (q[0], q[1] + 7, q[2])
    ubah_klip("Lompat", rendah); [ubah_klip(n, lebar) for n in ("Diam", "Jalan")]; salam(); jimat(); penjaga(); bangau_()
    U_ = ("Diam", "Jalan", "Lari", "Lompat"); TK.KLIP.sort(key=lambda k: U_.index(k[0]) if k[0] in U_ else 9)          # Diam di urutan pertama
