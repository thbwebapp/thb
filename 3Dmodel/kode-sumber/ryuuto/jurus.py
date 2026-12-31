# jurus.py - gerakan Ryuuto: Tinju Petir (petir berkumpul di tangan kanan, maju meninju, kilat menyambar lurus ke depan), Raungan Naga (naga petir keluar dari belakang, melilit naik, mengaum, lalu menerjang ke depan)
from gerak_alat import *; import gerak_alat as GA, efek_jurus as EJ
from efek_kartun import *; from efek_jurus import PUTIH, bintang, percikan, percik_sekali, kejut, taburan, cincin, hujan
from klip import KEPAL, jaga, pukul_kanan
EFEK_SENDIRI = {}; KU, KT, JG, PT_ = lin("#ffc62e"), lin("#fff3b8"), lin("#ff8a3c"), lin("#ffffff"); NR, NK, NB = 22, 4, 4; sin, cos, rad = math.sin, math.cos, math.radians
hias = lambda lo=.014, hi=.032: (lambda c: bintang(c, EJ._r.uniform(lo, hi) * 1.4, [KU, KT, JG][int(EJ._r.integers(3))], 1.0, sudut=4))
def bangun_efek():
    EJ.benih(523); E_ = EFEK_SENDIRI
    for i in range(3): E_[f"efek_percik_{i + 1}"] = percikan(hias(), 15, (.03, .26), KU, .13)
    for i in range(NB): E_[f"efek_sambar_{i + 1}"] = petir_((0, 0, 0), (0, 0, 2.7), 40 + i, 13, .055, .080, cabang=5)
    for i in range(NK): E_[f"efek_kilat_{i + 1}"] = petir_((0, -.20, 0), (0, .20, 0), 60 + i, 7, .20, .0085, cabang=2); E_[f"efek_kilat_b_{i + 1}"] = petir_((0, -.42, 0), (0, .42, 0), 80 + i, 9, .16, .0150, cabang=3)
    E_["efek_kejut"] = kejut(KU, JG, hias(.018, .036), 26); E_["efek_cahaya"] = EK.gab([EK.halo(A(0, 0, 0), .95, KU, .42, 8, 22), EK.halo(A(0, 0, 0), .42, KT, .7, 8, 18)]); E_["efek_padat_naga_kepala"] = kepala_naga(); R_ = ruas_naga(.112)
    for i in range(NR): E_[f"efek_padat_naga_{i + 1}"] = R_
    for i in (1, 2): E_[f"efek_hujan_{i}"] = taburan(hias(.012, .028), 32, 1.1, (.1, 2.0), (-.7, 1.4))
bangun_efek()
def L(n, a, b, c, s, j=KEPAL): return {f"lengan_{n}": (a, b, c), f"siku_{n}": s, f"jari_{n}": j}
ka = lambda *a, **x: L("kanan", *a, **x); ki = lambda *a, **x: L("kiri", *a, **x); dua = lambda *a: {**L("kanan", *a), **L("kiri", *a)}
def putar_acak(t, k, cepat=22.0): g = np.random.default_rng(int(t * cepat) * 31 + k); return rz(g.uniform(0, 360)) @ rx(g.uniform(-50, 50)) @ ry(g.uniform(0, 360))
def tinju_petir():
    """kuda-kuda menyamping, kepalan ditarik sambil petir berkumpul, melesat maju meninju, kilat menyambar"""
    kd = lambda dz=0, dy=0: jaga(geser=(-.016, -.120 + dy, -.050 + dz), pinggul=(4, -34, 0), badan=(9, -36, 0), kepala=(-6, 62, 0), lengan_kanan=(-26, 34, 0), siku_kanan=118, lengan_kiri=(64, 26, 10), siku_kiri=62, jari_kiri=(.1, .1, .1), tapak_kanan=(-.050, 0, -.200, -36, 0, 16, 0), tapak_kiri=(.036, 0, .120, 8, 0, 0, 0)); pk = {**pukul_kanan(), "geser": (.010, -.110, .300), "tapak_kanan": (-.036, 0, -.080, 4, 0, 40, 0), "tapak_kiri": (.034, 0, .420, 6, 0, 0, 0), "rahang": 14}
    mj = {**kd(.10, .02), "tapak_kiri": (.034, .050, .300, 6, 10, 0, .3), "geser": (-.004, -.090, .120), "lengan_kanan": (10, 34, 0)}
    K = [(0, D0), (.32, kd()), (.70, kd(-.012, -.012)), (.80, mj), (.90, pk), (1.02, {**pk, "geser": (.012, -.116, .312)}), (1.34, pk), (1.80, jaga(geser=(0, -.070, .200), pinggul=(4, 4, 0), badan=(8, 4, 0), kepala=(-6, -6, 0), tapak_kanan=(-.030, 0, .020, -14, 0, 14, 0), tapak_kiri=(.030, 0, .340, 6, 0, 0, 0))), (2.10, T_((0, -.040, .090), (3, 0, 0), (4, 0, 0), kn=KN(-.030, y=.0, toleh=-16), kr=KR(.200, y=.020), **dua(20, 24, 6, 50))), (2.5, D0)]
    kp = lambda W: W["tangan_kanan"][:3, 3] + W["tangan_kanan"][:3, :3] @ (ARAH["kanan"] * .045); tb = .90
    def isi(t, W): a = hidup(t, .24, .60, 1.40, 1.75); return (kp(W), putar_acak(t, 1), .55 + .55 * a) if a > .05 else NOL
    def isi2(t, W): a = hidup(t, .38, .66, .88, .94); return (kp(W) + A(0, .02, -.05), putar_acak(t, 7), .35 + .45 * a) if a > .05 else NOL
    def sb(t, W): q = (t - tb) / .42; return (kp(W) + A(0, 0, .06), rz(90 * (int(t * 22) % 4)), A(1, 1, min(1, .35 + q * 6)) * A(*(2 * [1.25 - .9 * naik_(q, .55, 1)]), 1)) if 0 <= q <= 1 else NOL
    chy = lambda t, W: (lambda h, b: (kp(W) + A(0, 0, .04), np.eye(3), .14 + .28 * h + .38 * b) if h + b > .03 else NOL)(hidup(t, .25, .75, .95, 1.35), hidup(t, .88, .94, 1.0, 1.25))
    TK.FPS["Tinju_Petir"] = 60; klip("Tinju_Petir", 2.5, Kurva(K, 2.5), efek_hantam=[(.86, .90, 1.10, "tangan_kanan")], efek_sendiri={**kedip_petir("efek_kilat_", NK, isi), **kedip_petir("efek_kilat_b_", NK, isi2), **kedip_petir("efek_sambar_", NB, sb, 18), "efek_cahaya": chy, "efek_kejut": cincin([(.36, -.05, .7), (.92, .62, 1.3), (1.00, 1.7, 1.2)], .55), **percik_sekali(lambda W: kp(W) + A(0, 0, .10), [(.92, 2.4, 2.0), (1.12, 2.0, 1.6)], jatuh=.14)})
def raungan_naga():
    """memusatkan tenaga, membusungkan dada mengaum; naga petir naik melilit, mengaum di atas, lalu diterjangkan dengan dorongan dua tangan"""
    ps = lambda dy=0, bd=17: T_((0, -.135 + dy, .005), (7, 0, 0), (bd, 0, 0), kn=KN(-.020, -.080, toleh=-30), kr=KR(.020, .080, toleh=30), pd=(.8, 0, 6), **dua(-14, 34, 0, 104)); CK = (.42, .50, .40); ra = lambda dy=0, bd=-15, rh=26: T_((0, -.060 + dy, -.004), (-3, 0, 0), (bd, 0, 0), kn=KN(-.020, -.080, toleh=-30), kr=KR(.020, .080, toleh=30), pd=(1, 0, -24), rahang=rh, **dua(18, 62, -10, 52, CK)); tk = lambda dz=0, sk=100: T_((0, -.090, -.030 + dz), (4, 0, 0), (2, 0, 0), kn=KN(-.150, -.050, toleh=-28), kr=KR(.110, .060, toleh=20), pd=(1, 0, -10), **dua(58, 30, 24, sk, CK)); dg = lambda dz=0, dy=0: T_((0, -.150 + dy, .130 + dz), (9, 0, 0), (16, 0, 0), kn=KN(-.210, -.030, toleh=-24, jin=36), kr=KR(.270, .040, toleh=10), pd=(1, 0, 2), rahang=24, **dua(92, 6, 10, 12, (.14, .20, .12)))
    K = [(0, D0), (.40, ps()), (.60, ps(-.010, 19)), (.82, ps(-.004, 18)), (1.02, ra()), (1.35, ra(-.006, -17, 28)), (1.70, ra(.0, -15, 24)), (2.20, ra(-.004, -16, 27)), (2.62, tk()), (2.80, tk(-.020, 108)), (2.96, dg()), (3.10, dg(.014, -.010)), (3.70, dg(.0, .0)), (4.15, T_((0, -.050, .040), (3, 0, 0), (4, 0, 0), kn=KN(-.080, toleh=-20, jin=8), kr=KR(.140, y=.012), **dua(24, 26, 6, 46))), (4.6, D0)]
    SP = [(-.10, .10, -1.10), (-.42, .20, -.78)] + [(.78 * sin(a), .26 + 1.10 * u, .78 * cos(a) + .02) for u in np.linspace(0, 1, 15) for a in (rad(215 + 470 * u),)] + [(-.40, 1.66, -.62), (-.10, 1.98, -.40), (.02, 2.18, .10), (.02, 2.08, .58), (.0, 1.72, 1.10), (.0, 1.36, 1.80), (0, 1.12, 2.60), (0, 1.02, 3.50), (0, 1.0, 4.4)]; Q = np.array(kurva(SP, 420)); S = np.r_[0, np.cumsum(np.linalg.norm(np.diff(Q, axis=0), axis=1))]; ST = S[-1]; at = lambda s: np.array([np.interp(s, S, Q[:, q]) for q in range(3)]); s_a = S[np.argmin(np.linalg.norm(Q - A(.02, 2.08, .58), axis=1))]
    hd = kunci([(.86, 0.05), (1.40, s_a * .42), (2.10, s_a * .92), (2.45, s_a), (2.82, s_a + .02), (3.40, ST - .25), (3.6, ST - .05)]); PJ = 2.75; mt = lambda t: 1 - naik_(t, 3.34, 3.62)
    def kv(t, W):
        if t < .90 or mt(t) < .03: return None
        h = hd(t) - .12; s = np.linspace(max(0, h - PJ), h, 40)
        if h < .12: return None
        P_ = np.array([at(x) for x in s]); u = np.linspace(0, 1, 40); return P_ + np.stack([.045 * np.sin(9 * u - 7 * t), .035 * np.cos(8 * u - 6 * t), 0 * u], 1) * (1 - u)[:, None]
    def kpl(t, W):
        if t < .90 or mt(t) < .03: return NOL
        h = hd(t); d = nrm(at(h + .06) - at(max(0, h - .16))); g_ = hidup(t, 2.15, 2.45, 2.80, 2.95); d = nrm(d * (1 - g_) + A(0, -.10, 1) * g_); x = nrm(np.cross(A(0, 1, 0), d)); R = np.stack([x, np.cross(d, x), d], 1); return at(h), R @ rx(7 * g_ * sin(26 * t)), 1.02 * naik_(t, .90, 1.15) * mt(t) * (1 + .06 * g_ * abs(sin(26 * t)))
    dd = lambda W: W["badan"][:3, 3] + A(0, .12, .02)
    def kb(k): return lambda t, W: (lambda a: (dd(W) + A(*(np.random.default_rng(int(t * 22) * 7 + k).uniform(-1, 1, 3) * (.26, .42, .22))), putar_acak(t, k), .5 + .5 * a) if a > .05 else NOL)(hidup(t, .20, .55, 2.3, 2.6))
    def kn_(t, W):
        if t < 1.0 or mt(t) < .1: return NOL
        r_ = np.random.default_rng(int(t * 22) * 13 + 5); return at(max(.1, hd(t) - PJ * r_.uniform(.0, .8))) + r_.uniform(-.12, .12, 3), putar_acak(t, 3), .9
    chy = lambda t, W: (lambda a, b: (at(hd(t)), np.eye(3), .34 + .34 * b) if b > .02 else (dd(W), np.eye(3), .25 + .35 * a) if a > .02 else NOL)(hidup(t, .2, .8, .95, 1.1), hidup(t, 1.1, 1.4, 3.3, 3.6))
    P2 = np.array([at(ST - .3)])[0]; klip("Raungan_Naga", 4.6, Kurva(K, 4.6), efek_sendiri={**gerak_rantai("efek_padat_naga_", NR, kv, lambda t, u: (.22 + .78 * min(1, u * 2.0) ** .8) * mt(t) * naik_(t, .92, 1.15), muka=(0, -1, 0)), "efek_padat_naga_kepala": kpl, **kedip_petir("efek_kilat_", NK, kb(1)), **kedip_petir("efek_kilat_b_", NK, kn_), "efek_cahaya": chy, "efek_kejut": cincin([(.50, 0, .9), (1.02, 0, 1.4), (2.46, 0, 1.6), (2.96, .5, 1.3), (3.42, 3.0, 1.5)], .7), **percik_sekali(lambda W: A(0, 1.15, .1), [(1.02, 2.6, 2.0)], jatuh=.1), **percik_sekali(lambda W: P2, [(3.42, 4.0, 3.2)], jatuh=.2), **hujan(2.3, 3.9, .6)})
def gerak():
    from tokoh import UKURAN
    TK.PANDANG.update(Tinju_Petir=(.95, 1.60), Raungan_Naga=(.90, 1.75)); klip_siap("Diam", "Siaga", "Jalan", "Lari", "Lompat", "Pukul", "Tendang"); lari_biasa(38, 82, 22); tinju_petir(); raungan_naga()
