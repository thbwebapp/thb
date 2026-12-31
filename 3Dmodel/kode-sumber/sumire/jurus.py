# jurus.py - gerakan Sumire: Cambuk Sulur (sulur berduri keluar dari pelindung lengan, dua lecutan), Perisai Daun (lima daun raksasa membuka di depan), Taman Mekar (telapak ke tanah, akar menjalar, bunga raksasa mekar)
from gerak_alat import *; import gerak_alat as GT, efek_jurus as EJ
from efek_kartun import *; from efek_jurus import PUTIH, bintang, percikan, percik_sekali, kejut, taburan, cincin, hujan, tahan
EFEK_SENDIRI = {}; HJ, HM, UN, KN_ = lin("#6fd048"), lin("#c6f07a"), lin("#b07ae6"), lin("#fff0a0"); NS, NA, NK, NP = 16, 13, 4, 5
DN = [(0, -1.0), (.24, -.55), (.36, 0), (.24, .55), (0, 1.0), (-.24, .55), (-.36, 0), (-.24, -.55)]
hias = lambda lo=.018, hi=.040: (lambda c: EJ.lembaran(EJ._r.uniform(lo, hi), EJ.Racak(), c, DN, HM, HJ, .96) if EJ._r.uniform() < .62 else EJ.lembaran(EJ._r.uniform(lo, hi) * .8, EJ.Racak(), c, DN, lin("#e6ccff"), UN, .96) if EJ._r.uniform() < .7 else bintang(c, EJ._r.uniform(.012, .026), KN_, 1.0))
def bangun_efek():
    EJ.benih(233); E_ = EFEK_SENDIRI
    for i in range(3): E_[f"efek_percik_{i + 1}"] = percikan(hias(.022, .046), 13, (.03, .24), HJ, .11)
    for i in (1, 2): E_[f"efek_hujan_{i}"] = taburan(hias(.014, .032), 34, 1.1, (.1, 2.0), (-.7, 1.5))
    E_["efek_kejut"] = kejut(HJ, UN, hias(.024, .046), 22); R_ = [ruas_sulur(.0190), ruas_sulur(.0190, "#456e36", "#8dbb60", False)]; D_ = daun_padat(.15, .050)
    for i in range(NS): E_[f"efek_padat_cambuk_{i + 1}"] = R_[i % 2]
    for i in range(4): E_[f"efek_padat_daun_{i + 1}"] = D_
    Pd = daun_padat(.80, .25, ("#4f8340", "#98c46a"), .16)
    for i in range(NP): E_[f"efek_padat_perisai_{i + 1}"] = Pd
    A_ = [ruas_sulur(.027, "#4a5f34", "#7c9a52"), ruas_sulur(.027, "#56653a", "#8a9a58", False)]
    for k in range(NK):
        for i in range(NA): E_[f"efek_padat_akar_{k + 1}_{i + 1}"] = A_[(i + k) % 2]
    for i in range(6): E_[f"efek_padat_batang_{i + 1}"] = A_[1]
    K1, K2 = kelopak_padat(.58, .20, ("#6d42a6", "#c49cee")), kelopak_padat(.58, .20, ("#8a56c4", "#ecd2ff"))
    for i in range(18): E_[f"efek_padat_kelopak_{i + 1}"] = K1 if i < 7 else K2
    a = elip_jaring((0, .03, 0), (.115, .070, .115), None, 9, 16); L_ = [(a[0], a[1], campur_w("#c98a2a", "#ffe27a", np.clip(a[0][:, 1] / .10, 0, 1)))] + [(b[0], b[1], "#fff2b0") for q in np.arange(9) * TAU / 9 for b in (elip_jaring((math.cos(q) * .085, .090, math.sin(q) * .085), (.018, .022, .018), None, 5, 7),)]; E_["efek_padat_putik"] = padatkan(L_, .0060, "#5a3410", kuat_=.24); E_["efek_cahaya"] = EK.gab([EK.halo(A(0, 0, 0), .95, UN, .34, 8, 22), EK.halo(A(0, 0, 0), .45, KN_, .5, 8, 18)])
bangun_efek()
LS, KP, BK_ = (.22, .30, .18), (.95, 1, .92), (.0, .06, .02)
def L(n, a, b, c, s, j=LS): return {f"lengan_{n}": (a, b, c), f"siku_{n}": s, f"jari_{n}": j}
ka = lambda *a, **x: L("kanan", *a, **x); ki = lambda *a, **x: L("kiri", *a, **x)
def cambuk_sulur():
    """ancang-ancang ke belakang, lecutan dari atas, putar badan, lecutan mendatar"""
    K = [(0, D0), (.34, T_((-.010, -.070, -.040), (3, -24, 0), (4, -26, -4), kn=KN(-.150, toleh=-34), kr=KR(.100), **ka(-24, 42, 10, 96, KP), **ki(52, 16, 20, 60))), (.62, T_((-.012, -.090, -.050), (4, -30, 0), (2, -34, -6), kn=KN(-.150, toleh=-36), kr=KR(.110, naik=6), **ka(130, 44, 0, 100, KP), **ki(70, 12, 16, 40))), (.78, T_((.004, -.070, .050), (6, -4, 0), (10, -4, 2), kn=KN(-.150, toleh=-30, jin=26), kr=KR(.250), **ka(138, 18, 6, 34, KP), **ki(30, 24, 10, 60))), (.90, T_((.008, -.130, .110), (10, 16, 0), (18, 18, 2), kn=KN(-.150, toleh=-24, jin=34), kr=KR(.260), **ka(66, 6, 10, 12, KP), **ki(-18, 34, 0, 50))), (1.12, T_((.008, -.140, .114), (10, 20, 0), (19, 22, 2), kn=KN(-.150, toleh=-24, jin=36), kr=KR(.260), **ka(52, 4, 10, 14, KP), **ki(-24, 36, 0, 48))),
         (1.42, T_((.004, -.100, .070), (6, 26, 0), (8, 34, 0), kn=KN(-.150, toleh=-26, jin=26), kr=KR(.250), **ka(62, -26, 40, 66, KP), **ki(10, 40, 0, 60))), (1.62, T_((.0, -.100, .070), (6, 6, 0), (8, 4, 0), kn=KN(-.150, toleh=-28, jin=26), kr=KR(.250), **ka(80, 26, 10, 24, KP), **ki(-6, 40, 0, 60))), (1.76, T_((-.008, -.110, .070), (6, -20, 0), (7, -26, 0), kn=KN(-.150, toleh=-30, jin=22), kr=KR(.250), **ka(70, 74, -10, 12, KP), **ki(30, 26, 10, 70))), (2.02, T_((-.008, -.104, .064), (5, -22, 0), (6, -28, 0), kn=KN(-.150, toleh=-30, jin=20), kr=KR(.250), **ka(58, 82, -10, 14, KP), **ki(34, 26, 10, 72))), (2.40, T_((0, -.050, .020), (3, -4, 0), (4, -8, 0), kn=KN(-.110, toleh=-22, jin=8), kr=KR(.120, y=.016), **ka(20, 40, 4, 40), **ki(16, 24, 6, 40))), (2.8, D0)]
    pj = kunci([(0, 0), (.24, .02), (.62, 1.15), (.90, 1.95), (1.20, 1.85), (1.45, 1.35), (1.76, 1.95), (2.05, 1.7), (2.36, .02), (2.8, 0)]); ar = kunci([(.20, (-.4, -.5, -.8)), (.55, (-.35, .10, -1)), (.72, (-.10, 1.0, -.30)), (.82, (.0, .75, .75)), (.92, (.02, -.10, 1)), (1.05, (.02, -.30, .95)), (1.25, (.35, -.35, .85)), (1.45, (.95, .05, .30)), (1.60, (.45, .06, .90)), (1.70, (-.45, .02, .90)), (1.80, (-1, .0, .25)), (1.95, (-.95, -.10, -.30)), (2.4, (-.5, -.8, -.2))])
    pg = lambda W: W["tangan_kanan"][:3, 3] + W["tangan_kanan"][:3, :3] @ (ARAH["kanan"] * -.030 + NORM["kanan"] * .020); kv = cambuk(pg, ar, pj, .150, 24); S_ = {}
    def uj(W, t0): return None
    def dn(i):
        def f(t, W):
            P_ = kv(t, W)
            if P_ is None or pj(t) < .3: return NOL
            k = 6 + 5 * i; k = min(k, 23); d = nrm(P_[k + 1] - P_[k]); s = nrm(np.cross(d, A(.2, 1, .1))) * (1 if i % 2 else -1); return P_[k] + s * .015, rangka_y(s + d * .7, d), .62 + .10 * i
        return f
    ujung = lambda t0: (lambda W: S_.setdefault(t0, kv(t0, W)[-1]))
    susun_klip = {**gerak_rantai("efek_padat_cambuk_", NS, kv, lambda t, u: (1.15 - .62 * u) * (1 if pj(t) > .06 else 0)), **{f"efek_padat_daun_{i + 1}": dn(i) for i in range(4)}, **percik_sekali(lambda W: kv(.96, W)[-1], [(.95, 1.6, 1.5), (1.76, 2.3, 1.4)], jatuh=.12), "efek_kejut": cincin([(.95, 1.55, .85)], .6)}
    TK.FPS["Cambuk_Sulur"] = 60; klip("Cambuk_Sulur", 2.8, Kurva(K, 2.8), efek_sendiri=susun_klip)
def perisai_daun():
    """kedua lengan menyilang lalu mendorong; lima daun raksasa membuka berlapis di depan, menahan benturan, lalu pecah menjadi helai daun"""
    sl = T_((0, -.060, -.020), (3, 0, 0), (8, 0, 0), kn=KN(-.090, toleh=-22), kr=KR(.090), **ka(62, -26, 40, 96, KP), **ki(62, -26, 40, 96, KP)); dr = lambda dz=0, dy=0: T_((0, -.120 + dy, .060 + dz), (8, 0, 0), (10, 0, 0), kn=KN(-.170, toleh=-30, jin=20), kr=KR(.230), **ka(82, 6, 14, 18, BK_), **ki(82, 6, 14, 18, BK_), tangan_kanan=(-28, 0, 0), tangan_kiri=(-28, 0, 0))
    K = [(0, D0), (.36, sl), (.52, sl), (.74, dr()), (1.38, dr(-.004, .004)), (1.46, dr(-.060, -.016)), (1.66, dr(-.020, -.004)), (2.10, dr(.0, .0)), (2.24, dr(.050, -.006)), (2.60, T_((0, -.050, .020), (3, 0, 0), (4, 0, 0), kn=KN(-.090, toleh=-20, jin=6), kr=KR(.110, y=.012), **ka(34, 28, 8, 40), **ki(34, 28, 8, 40))), (3.0, D0)]
    c0 = A(0, .665, .64); SD = (180, 106, -106, 38, -38)
    def pr(i):
        def f(t, W):
            t0 = .58 + .05 * i; b = naik_(t, t0, t0 + .26); q = b * (1 + .16 * math.sin(math.pi * min(1, max(0, (t - t0) / .34)))); g = .05 * math.exp(-9 * max(0, t - 1.42)) * math.sin(46 * max(0, t - 1.42)) if t > 1.42 else 0; h = 1 - naik_(t, 2.22, 2.40)
            if q * h < .02: return NOL
            m = .20 * naik_(t, 2.18, 2.36); a = SD[i] * (.25 + .75 * b); return c0 + A(0, 0, .035 * (i % 3) + m) + rz(-a) @ A(0, .02, 0), rz(-a) @ rx(10 + 8 * math.sin(2.2 * t + i) * .2 + 60 * g), A(q, q, 1) * .75 * (.86 + .14 * h) * max(.02, h)
        return f
    klip("Perisai_Daun", 3.0, Kurva(K, 3.0), efek_sendiri={**{f"efek_padat_perisai_{i + 1}": pr(i) for i in range(NP)}, "efek_kejut": cincin([(.70, .55, .80), (1.42, .72, 1.05), (2.24, .8, 1.3)], .65), **percik_sekali(lambda W: c0 + A(0, .05, .12), [(.72, 1.3, 1.1), (1.42, 2.0, 1.7), (2.26, 2.9, 2.4)], jatuh=.18), **hujan(2.2, 3.0, .4)})
def taman_mekar():
    """berlutut, telapak kanan menyentuh tanah, akar menjalar keluar, bunga raksasa tumbuh dan mekar"""
    be = T_((0, -.020, 0), (0, 0, 0), (-6, 0, 0), kn=KN(-.070, toleh=-18), kr=KR(.070), pd=(1, 0, -8), **ka(150, 24, 0, 30, BK_), **ki(150, 24, 0, 30, BK_)); lt = lambda dy=0, bd=34: T_((-.010, -.375 + dy, .040), (16, -10, 0), (bd, -12, 0), kn=KN(-.230, -.020, toleh=-14, jin=52), kr=KR(.130, .030, toleh=8), pd=(1, 0, 8), **ka(52, 4, 6, 10, BK_), **ki(20, 40, 10, 86), tangan_kanan=(-28, 0, 0))
    K = [(0, D0), (.42, be), (.62, be), (.92, lt()), (2.05, lt(.006, 32)), (2.45, T_((0, -.130, .030), (6, -4, 0), (8, -4, 0), kn=KN(-.200, toleh=-20, jin=30), kr=KR(.130, .024), pd=(1, 0, -6), **ka(60, 34, 0, 40, BK_), **ki(50, 34, 0, 40, BK_))), (2.80, T_((0, -.014, 0), (0, 0, 0), (-5, 0, 0), kn=KN(-.130, toleh=-20, jin=12), kr=KR(.090, .020), pd=(1, 0, -8), **ka(84, 66, 0, 20, BK_), **ki(84, 66, 0, 20, BK_))), (3.75, T_((0, -.012, 0), (0, 0, 0), (-4, 0, 0), kn=KN(-.110, toleh=-20, jin=6), kr=KR(.080, .018), pd=(1, 0, -6), **ka(78, 62, 0, 24, BK_), **ki(78, 62, 0, 24, BK_))), (4.4, D0)]
    tk, C = .92, A(0, 0, 1.22); g = np.random.default_rng(7); AK = [(-150, .95), (150, .9), (-62, 1.0), (62, 1.0)]
    def akar(k):
        a, rr = AK[k]; kk = math.radians(a); d = A(math.sin(kk), 0, math.cos(kk)); s = A(d[2], 0, -d[0]) * (1 if k % 2 else -1); u = np.linspace(0, 1, 30); H = [.46, .46, .80, .74][k]; Q = np.array([C * (.55 if k < 2 else 1) + d * (rr * (.10 + .62 * q)) + s * .20 * math.sin(6 * q) + A(0, -.05 + H * math.sin(math.pi * min(1, q * 1.12)) ** 1.0 * q ** .4 + .06 * math.sin(9 * q), 0) for q in u])
        def f(t, W):
            q = naik_(t, tk + .04 + .07 * k, tk + .75 + .07 * k) * (1 - naik_(t, 3.45, 3.95))
            if q < .04: return None
            m = max(2, int(q * 29)); return Q[:m + 1] + A(0, .012, 0) * np.sin(5 * t + 6 * u[:m + 1])[:, None]
        return f
    tb = lambda t: naik_(t, 1.25, 1.95) * (1 - naik_(t, 3.62, 4.02)); HB = 1.02
    def btg(t, W):
        q = tb(t)
        if q < .03: return None
        u = np.linspace(0, 1, 16); return np.array([C + A(.07 * math.sin(3.2 * x) * x, -.04 + HB * q * x, .10 * math.sin(2.4 * x) - .02 * x) for x in u])
    def letak(t, W): q = tb(t); return C + A(.07 * math.sin(3.2), -.04 + HB * q, .10 * math.sin(2.4) - .02), rx(24 + 3 * math.sin(2 * t)) @ rz(-4 * math.sin(1.6 * t)) @ ry(14 * (t - 2))
    buka = lambda t: naik_(t, 2.00, 2.72) + .05 * math.exp(-5 * max(0, t - 2.7)) * math.sin(12 * max(0, t - 2.7)); sk = lambda t: (.20 + .80 * naik_(t, 1.6, 2.15)) * naik_(t, 1.30, 1.5) * (1 - naik_(t, 3.62, 3.98)) * 1.02
    H = gerak_bunga("efek_padat_kelopak_", [(7, 84, 1.0, 0), (6, 58, .86, 26), (5, 34, .66, 10)], letak, buka, sk)
    def ptk(t, W): z = sk(t) * (.4 + .6 * naik_(t, 2.0, 2.5)); c, R = letak(t, W); return (c + R @ A(0, .02, 0), R, z) if z > .03 else NOL
    def chy(t, W): z = hidup(t, 2.15, 2.7, 3.4, 3.9); c, R = letak(t, W); return (c + R @ A(0, .18, 0), np.eye(3), .4 + .75 * z) if z > .02 else NOL
    ef = {"efek_padat_putik": ptk, "efek_cahaya": chy, **H, **gerak_rantai("efek_padat_batang_", 6, btg, lambda t, u: 1.25 - .45 * u), "efek_kejut": cincin([(tk, .42, .80), (tk + .16, .9, 1.35), (2.45, 1.2, 1.3)], .8), **percik_sekali(lambda W: A(0, 1.05, 1.35), [(1.3, 2.0, .9), (2.35, 3.2, 2.4), (2.55, 3.4, 2.0)], jatuh=.16), **hujan(1.9, 4.2, .6, turun=.22)}
    for k in range(NK): ef.update(gerak_rantai(f"efek_padat_akar_{k + 1}_", NA, akar(k), lambda t, u: 1.15 - .75 * u))
    klip("Taman_Mekar", 4.4, Kurva(K, 4.4), efek_sendiri=ef)
def gerak():
    from tokoh import UKURAN
    TK.PANDANG.update(Cambuk_Sulur=(.55, 1.50), Perisai_Daun=(.25, 1.22), Taman_Mekar=(.60, 1.50)); klip_siap("Diam", "Jalan", "Lari", "Lompat"); lari_biasa(36, 76, 20); cambuk_sulur(); perisai_daun(); taman_mekar()
