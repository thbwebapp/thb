# jurus.py - gerakan Rei: Terbang (melayang dengan semburan jet, berulang), Dorongan Angin (dua telapak mendorong pusaran angin ke depan), Tendangan Badai (lompat berputar menendang di dalam puting beliung)
from gerak_alat import *; import gerak_alat as GA, efek_jurus as EJ, baju_tempur as BT
from efek_kartun import *; from efek_jurus import PUTIH, bintang, percikan, percik_sekali, kejut, taburan, cincin, hujan, pusaran
EFEK_SENDIRI = {}; TS, TM, PT_, JG = lin("#34bccb"), lin("#a4eef4"), lin("#ffffff"), lin("#ffb25a"); NJ, NG = 3, 7; sin, cos, rad = math.sin, math.cos, math.radians
BT.CEPAT_TURBIN.update(Terbang=5, Dorongan_Angin=5, Tendangan_Badai=5, Lari=3)
def gores(c):
    """guratan angin pendek melengkung"""
    R = EJ.Racak(); l_ = EJ._r.uniform(.05, .13); t = np.linspace(-1, 1, 9); P_ = np.stack([t * l_, .22 * l_ * (1 - t * t), 0 * t], 1) @ R.T + A(*c); return EK.pita_efek(P_, lambda p: R[:, 2], .0085 * (1 - t * t) + .0006, PT_, TS, .95 * (1 - t * t) ** .5, 1)
hias = lambda c: gores(c) if EJ._r.uniform() < .7 else bintang(c, EJ._r.uniform(.012, .028), TM if EJ._r.uniform() < .7 else JG, 1.0)
def semburan(benih_):
    """semburan jet sepanjang -Y: inti putih, tepi toska, panjang 1 m"""
    g = np.random.default_rng(benih_); L_ = []; u = np.linspace(0, 1, 22)
    for a in (0, 60, 120):
        ac = ry(a) @ A(0, 0, 1)
        for w0, c0, c1, al, pj in ((.150, TS, TS, .42, 1.0), (.090, TM, TS, .80, .80), (.045, PT_, TM, 1.0, .55)): q = w0 * (.55 + 1.1 * u ** .6) * (1 - u) ** .75 * (1 + .14 * np.sin(16 * u + g.uniform(0, 6))) + .002; L_.append(EK.pita_efek(np.stack([.012 * np.sin(12 * u + g.uniform(0, 6)), -pj * u, 0 * u], 1), lambda p, ac=ac: ac, q, c0, c1, al * (1 - u) ** .8, 1, 0))
    return EK.gab(L_)
def gelang_angin(r=1.0, n=60):
    th = np.linspace(0, TAU, n + 1); L_ = []
    for rr, lw, w, al, z in ((r, .060, TS, .80, 0), (r * .90, .024, PT_, .95, .03), (r * 1.10, .018, TM, .7, -.04)): q = rr * (1 + .03 * np.sin(5 * th)); L_.append(EK.pita_efek(np.stack([np.cos(th) * q, np.sin(th) * q, 0 * th + z], 1), lambda p: A(0, 0, 1), np.full(n + 1, lw) * (.55 + .45 * np.sin(2.5 * th) ** 2), w, w, np.full(n + 1, al), 1)); L_.append(EK.pita_efek(np.stack([np.cos(th) * q, np.sin(th) * q, 0 * th + z], 1), lambda p: nrm(A(p[0], p[1], 0)), np.full(n + 1, lw * .6), w, w, np.full(n + 1, al * .7), 1))
    return EK.gab(L_)
def bangun_efek():
    EJ.benih(631); E_ = EFEK_SENDIRI
    for i in range(3): E_[f"efek_percik_{i + 1}"] = percikan(hias, 14, (.04, .28), TS, .12)
    E_["efek_pusar"] = pusaran((TS, TM, PT_), hias, 2.4, .13, .78, 2.7, 110, 16); E_["efek_pusar_b"] = pusaran((TM, PT_, TS), None, 3.0, .07, .52, 2.5, 110); E_["efek_badai"] = pusaran((TS, TM, PT_), hias, 2.6, .46, 1.05, 2.3, 120, 20); E_["efek_badai_b"] = pusaran((PT_, TS, TM), hias, 3.2, .30, .72, 2.1, 120, 12)
    for i in range(NJ):
        for k in range(4): E_[f"efek_jet_{k + 1}_{i + 1}"] = semburan(50 + i)
    G_ = gelang_angin()
    for i in range(NG): E_[f"efek_gelang_{i + 1}"] = G_
    E_["efek_kejut"] = kejut(TS, TM, hias, 26)
    for i in (1, 2): E_[f"efek_hujan_{i}"] = taburan(hias, 36, 1.1, (.1, 2.0), (-.7, 1.4))
bangun_efek()
TB_, GN = (.03, .06, .02), (.95, 1, .92); SB = ("turbin_ransel_kanan", "turbin_ransel_kiri", "turbin_blk_kanan", "turbin_blk_kiri"); IK_ = ("badan", "badan", "betis_kanan", "betis_kiri")
def L(n, a, b, c, s, j=TB_): return {f"lengan_{n}": (a, b, c), f"siku_{n}": s, f"jari_{n}": j}
ka = lambda *a, **x: L("kanan", *a, **x); ki = lambda *a, **x: L("kiri", *a, **x); dua = lambda *a: {**L("kanan", *a), **L("kiri", *a)}
def jet(kuat_):
    """semburan di ransel dan betis; kuat_(t) -> 0-1"""
    D = {}
    for k, (n, ind) in enumerate(zip(SB, IK_)):
        o = nrm(A(.42 * (-1 if "kanan" in n else 1), -.70, -.72)) if k < 2 else nrm(A(0, -.80, -.62)); s0 = 1.0 if k < 2 else .72
        for i in range(NJ):
            def f(t, W, n=n, ind=ind, o=o, i=i, s0=s0, k=k):
                q = kuat_(t)
                if q < .04 or int(t * 24 + k) % NJ != i: return NOL
                d = W[ind][:3, :3] @ o; s = s0 * (.75 + .25 * q) * .62; return W[n][:3, 3] + d * .012, rangka_y(-d, (1, 0, .2)), A(s, s * q * (1 + .16 * sin(31 * t + k)), s)
            D[f"efek_jet_{k + 1}_{i + 1}"] = f
    return D
def terbang():
    T = 3.2
    def f(t):
        q = TAU * t / T; b, c = sin(q), sin(q + 1.2); return P(geser=(.012 * c, .400 + .034 * b, .010 * sin(2 * q)), pinggul=(9 + 1.5 * c, 0, 1.5 * b), badan=(5 - 1.5 * c, 0, -1.2 * b), pandang=(1, 0, 2 + 1.5 * b), ayun_kanan=(7, -14 + 3 * c, 0, 24 + 5 * b, 1), ayun_kiri=(7, 18 + 4 * b, 0, 58 - 6 * c, 1), kedip=kedipkan(t, (1.2,)), **ka(-6 + 3 * b, 44 + 3 * c, 0, 30 + 4 * c), **ki(-6 + 3 * c, 44 + 3 * b, 0, 30 + 4 * b))
    gl = lambda i: (lambda t, W: (lambda q: (A(0, .03 + .20 * (1 - q), .0), rx(-90), A(.34 + .62 * q, .34 + .62 * q, .5) * (sin(math.pi * q) ** .4 if 0 < q < 1 else .01)))((t / T * 4 + i / 3) % 1))
    klip("Terbang", T, f, True, efek_sendiri={**jet(lambda t: .82 + .12 * sin(TAU * t / T * 5)), **{f"efek_gelang_{i + 1}": gl(i) for i in range(3)}})
def dorongan_angin():
    """kedua telapak ditarik ke pinggang kanan, didorong ke depan; pusaran angin memanjang dari telapak"""
    tr = lambda dz=0, dy=0: T_((-.012, -.090 + dy, -.050 + dz), (4, -28, 0), (8, -30, 0), kn=KN(-.170, toleh=-32, jin=0), kr=KR(.120), pd=(1, 0, 2), **ka(-6, 26, 4, 98, (.35, .45, .3)), **ki(46, -22, 30, 84, (.35, .45, .3))); dg = lambda dz=0, dy=0, bb=12: T_((0, -.140 + dy, .110 + dz), (8, 0, 0), (bb, 0, 0), kn=KN(-.220, toleh=-28, jin=34), kr=KR(.260), pd=(1, 0, 0), rahang=8, **dua(86, 2, 10, 12), tangan_kanan=(-27, 0, 0), tangan_kiri=(-27, 0, 0))
    K = [(0, D0), (.40, tr()), (.66, tr(-.014, -.010)), (.84, dg()), (.94, dg(-.036, .006, 6)), (1.20, dg(-.020, 0, 9)), (1.50, dg(-.026, .004, 8)), (1.80, dg(-.010, 0, 10)), (2.25, T_((0, -.045, .030), (3, 0, 0), (4, 0, 0), kn=KN(-.110, toleh=-20, jin=10), kr=KR(.140, y=.012), **dua(30, 26, 6, 44))), (2.7, D0)]
    tl = lambda W: (W["tangan_kanan"][:3, 3] + W["tangan_kiri"][:3, 3]) / 2 * A(0, 1, 1) + A(0, .01, .10)
    def ps(s0, arah_, t0):
        def f(t, W): p = naik_(t, t0, t0 + .30); q = hidup(t, t0, t0 + .10, 1.72, 2.05); g_ = 1.4 * naik_(t, 1.70, 2.05); return (tl(W) + A(0, 0, g_), rx(90) @ ry(arah_ * t), A(q * s0, max(.02, p * (1 + .1 * naik_(t, 1.7, 2.05))), q * s0)) if q > .02 else NOL
        return f
    gl = lambda i: (lambda t, W: (lambda q: NOL if q < 0 or q > 1 else (A(0, 1.08, .75 + 2.7 * q), rz(200 * q), A(.14 + .74 * q, .14 + .74 * q, .8) * max(.01, min(1, q / .1) * (1 - naik_(q, .75, 1)))))((t - .84 - .15 * i) / .62))
    TK.FPS["Dorongan_Angin"] = 60; klip("Dorongan_Angin", 2.7, Kurva(K, 2.7), efek_sendiri={"efek_pusar": ps(1.0, 900, .82), "efek_pusar_b": ps(1.0, 1300, .80), **{f"efek_gelang_{i + 1}": gl(i) for i in range(NG)}, **jet(lambda t: hidup(t, .78, .90, 1.70, 2.0)), "efek_kejut": cincin([(.44, .05, .7), (.84, .30, 1.3), (1.15, .30, 1.0)], .5), **percik_sekali(lambda W: tl(W), [(.84, 2.2, 1.8), (1.30, 1.8, 1.5)], jatuh=.05), **hujan(1.0, 2.3, 1.0)})
def tendangan_badai():
    """ancang-ancang, meloncat berputar dua kali dengan kaki kanan terentang di dalam puting beliung, mendarat rendah"""
    TT = 2.7; dk, dl = D0["tapak_kanan"], D0["tapak_kiri"]; P0 = D0["pinggul"]; Y = 720
    jt = Jalur(TT,
        geser=[(0, D0["geser"]), (.28, (-.010, -.130, -.010)), (.42, (.0, -.020, .010)), (.54, (0, .22, .02)), (.86, (0, .44, .03)), (1.10, (0, .40, .03)), (1.32, (0, .15, .02)), (1.40, (0, .02, .01)), (1.46, (0, -.080, .01)), (1.58, (0, -.190, .0)), (1.95, (0, -.150, .0)), (2.40, (0, -.050, 0)), (TT, D0["geser"])],
        pinggul=[(0, P0), (.28, (8, -44, 0)), (.42, (4, 10, 0)), (.60, (0, 190, -6)), (.90, (0, 430, -10)), (1.20, (2, 640, -6)), (1.42, (8, Y + 6, 0)), (1.60, (12, Y + 14, 0)), (2.0, (10, Y + 8, 0)), (TT, (P0[0], P0[1] + Y, P0[2]))],
        badan=[(0, D0["badan"]), (.28, (16, -30, 0)), (.42, (2, -8, 0)), (.60, (-2, 14, 8)), (.90, (0, 14, 12)), (1.20, (4, 8, 6)), (1.42, (14, 0, 0)), (1.60, (20, -4, 0)), (2.0, (14, -2, 0)), (TT, D0["badan"])],
        pandang=[(0, (0, 0, 0)), (.16, (.9, 0, 2)), (.34, (.9, 0, 0)), (.44, (0, 0, 0)), (1.30, (0, 0, 0)), (1.50, (.9, 0, -4)), (2.3, (.9, 0, 0)), (TT, (0, 0, 0))],
        ayun_kanan=[(0, (6, -10, 0, 30, 0)), (.42, (6, -14, 0, 30, 0)), (.52, (30, 6, 0, 60, 1)), (.64, (70, 22, 8, 14, 1)), (.76, (80, 20, 8, 3, 1)), (1.12, (78, 18, 6, 4, 1)), (1.26, (36, 20, 4, 40, 1)), (1.35, (14, 14, 0, 36, .4)), (1.40, (8, 10, 0, 40, 0)), (TT, (6, -10, 0, 30, 0))],
        ayun_kiri=[(0, (4, 10, 0, 20, 0)), (.46, (4, -6, 0, 10, 0)), (.56, (4, 6, 0, 30, 1)), (.70, (6, 34, 0, 78, 1)), (1.12, (6, 36, 0, 80, 1)), (1.28, (8, 26, 0, 46, 1)), (1.35, (10, 16, 0, 34, .4)), (1.40, (8, 10, 0, 30, 0)), (TT, (4, 10, 0, 20, 0))],
        tapak_kanan=[(0, dk), (.28, (-.040, 0, -.150, -40, 0, 20, 0)), (.42, (-.040, .01, -.120, -10, 0, 48, .2)), (.52, (-.03, .20, -.05, 0, 0, 20, 1)), (1.26, (-.08, .14, -.05, -20, 0, 10, 1)), (1.42, (-.105, 0, -.080, -26, 0, 14, 0)), (2.0, (-.105, 0, -.080, -26, 0, 10, 0)), (2.20, (-.060, .035, -.060, -20, 0, 20, .2)), (2.40, dk), (TT, dk)],
        tapak_kiri=[(0, dl), (.28, (.030, 0, .110, 14, 0, 0, 0)), (.44, (.030, .02, .110, 40, 0, 46, .1)), (.56, (.03, .20, .06, 60, 0, 20, 1)), (1.26, (.09, .14, .09, 24, 0, 8, 1)), (1.42, (.100, 0, .110, 22, 0, 0, 0)), (2.10, (.100, 0, .110, 22, 0, 0, 0)), (2.36, (.050, .030, .080, 14, 0, 10, .1)), (2.55, dl), (TT, dl)],
        lengan_kanan=[(0, D0["lengan_kanan"]), (.28, (-20, 56, 0)), (.46, (60, 30, 10)), (.64, (20, 78, 0)), (1.10, (18, 82, 0)), (1.42, (-24, 60, 0)), (1.95, (-28, 56, 0)), (TT, D0["lengan_kanan"])], siku_kanan=[(0, 20), (.28, 50), (.46, 84), (.64, 24), (1.10, 20), (1.42, 28), (1.95, 30), (TT, 20)],
        lengan_kiri=[(0, D0["lengan_kiri"]), (.28, (52, -10, 20)), (.46, (40, 40, 0)), (.64, (30, 62, 0)), (1.10, (30, 64, 0)), (1.42, (56, 30, 10)), (1.95, (60, 26, 14)), (TT, D0["lengan_kiri"])], siku_kiri=[(0, 20), (.28, 80), (.46, 70), (.64, 60), (1.10, 58), (1.42, 60), (1.95, 74), (TT, 20)],
        jari_kanan=[(0, D0["jari_kanan"]), (.28, GN), (1.8, GN), (TT, D0["jari_kanan"])], jari_kiri=[(0, D0["jari_kiri"]), (.28, GN), (1.8, GN), (TT, D0["jari_kiri"])])
    bd = lambda s0, arah_, t0: (lambda t, W: (lambda q, p: (A(0, 0, 0), ry(arah_ * t), A(s0 * (.45 + .55 * p) * (.3 + .7 * q), max(.02, q * (.5 + .5 * p)), s0 * (.45 + .55 * p) * (.3 + .7 * q))) if q > .02 else NOL)(hidup(t, t0, t0 + .20, 1.50, 1.90), naik_(t, t0, t0 + .55)))
    uj = lambda W: W["kaki_kanan"][:3, 3]
    TK.FPS["Tendangan_Badai"] = 60; klip("Tendangan_Badai", TT, jt, tebasan=(.58, .80, 1.22), efek_sendiri={"efek_badai": bd(1.0, 700, .44), "efek_badai_b": bd(1.0, 1100, .40), **jet(lambda t: hidup(t, .38, .48, 1.05, 1.34)), "efek_kejut": cincin([(.42, 0, 1.0), (.90, 0, 1.4), (1.42, 0, 1.7)], .65), **percik_sekali(uj, [(.70, 1.8, 1.5), (.95, 2.0, 1.6), (1.15, 2.0, 1.6)], jatuh=.05), **hujan(.6, 2.1, .0)})
def gerak():
    from tokoh import UKURAN
    TK.PANDANG.update(Terbang=(0, 1.18), Dorongan_Angin=(.95, 1.65), Tendangan_Badai=(0, 1.45)); klip_siap("Diam", "Jalan", "Lari", "Lompat"); lari_biasa(38, 80, 20); terbang(); dorongan_angin(); tendangan_badai()
