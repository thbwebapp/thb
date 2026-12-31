# jurus.py - gerakan Rasi: gerakan siap pakai, membenahi kacamata, dan jurus Hujan Bintang
from alat import *; import gerak as GR, efek as EK; from scipy.optimize import least_squares
EFEK_SENDIRI = {}; lin = EK.lin; UNGU, MUDA, BIRU, PUTIH = lin("#7a5cf0"), lin("#cbbcff"), lin("#45c4f0"), lin("#ffffff"); NOL = (A(0, 0, 0), np.eye(3), 0); _r = np.random.default_rng(8)

# ---------------------------------------------------------------- bentuk efek
def bintang(c, r, w, a=1.0, kurus=.16, bidang=((A(1, 0, 0), A(0, 1, 0)), (A(0, 0, 1), A(0, 1, 0)), (A(1, 0, 0), A(0, 0, 1)))):
    """bintang berujung empat, terlihat dari segala arah: inti putih, ujung berwarna"""
    L_ = []
    for e1, e2 in bidang:
        for rr, k, w0, w1, al in ((r, kurus, PUTIH, w, a), (r * .62, kurus * 1.5, PUTIH, w, a * .5)):
            t0 = 0 if rr == r else math.pi / 4; q = [A(*c)] + [A(*c) + (e1 * math.cos(t0 + i * TAU / 8) + e2 * math.sin(t0 + i * TAU / 8)) * (rr if i % 2 == 0 else rr * k) for i in range(8)]; T = [(0, 1 + i, 1 + (i + 1) % 8) for i in range(8)]; C_ = np.array([np.r_[w0, al]] + [np.r_[w1, al * .15] if i % 2 == 0 else np.r_[w0 * .5 + w1 * .5, al * .9] for i in range(8)]); L_.append((np.array(q), np.array(T), C_))
    return EK.gab(L_)
def lingkaran(r, w, c, a, y=0.0, n=73, garis=1): t = np.linspace(0, TAU, n); return EK.pita_efek(np.stack([np.cos(t) * r, 0 * t + y, np.sin(t) * r], 1), lambda p: A(0, 1, 0), np.full(n, w), c, c, np.full(n, a), garis)
def garis3(a, b, w, c, al): n = 6; P_ = np.linspace(A(*a), A(*b), n); return EK.gab([EK.pita_efek(P_, lambda p, o=o: o, np.full(n, w), c, c, np.full(n, al), 1) for o in (A(0, 1, 0), nrm(np.cross(A(*b) - A(*a), (0, 1, 0))))])
def bangun_efek():
    E_ = EFEK_SENDIRI; L_ = [lingkaran(.74, .020, UNGU, .75), lingkaran(.74, .006, PUTIH, .95), lingkaran(.66, .005, BIRU, .8), lingkaran(.30, .006, MUDA, .85), lingkaran(.25, .003, BIRU, .7)]
    for i in range(24): a = TAU * i / 24; q = A(math.cos(a), 0, math.sin(a)); L_.append(garis3(q * .66, q * (.71 if i % 2 else .74), .0045 if i % 2 else .008, MUDA, .85))
    P_ = [A(math.cos(TAU * i / 9 + .35 * _r.uniform(-1, 1)) * r, .02 * _r.uniform(-1, 1), math.sin(TAU * i / 9 + .35 * _r.uniform(-1, 1)) * r) for i, r in enumerate(_r.uniform(.36, .60, 9))]        # rasi bintang di dalam roda
    for i, j in ((0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (2, 5)): L_.append(garis3(P_[i], P_[j], .0055, BIRU, .85))
    for i, q in enumerate(P_): L_ += [bintang(q, .070 if i % 3 == 0 else .046, BIRU if i % 2 else MUDA), EK.halo(q, .055, MUDA, .5, 6, 10)]
    L_ += [bintang((0, 0, 0), .21, UNGU, 1.0, .14), EK.halo(A(0, 0, 0), .20, UNGU, .55, 6, 16)]; E_["efek_roda"] = EK.gab(L_)
    for i in range(8):                                                      # bintang jatuh: kepala di titik nol, ekor ke arah +Y
        w = (UNGU, BIRU, MUDA)[i % 3]; n = 16; u = np.linspace(0, 1, n); P2 = np.stack([0 * u, .03 + .95 * u, 0 * u], 1); E_[f"efek_bintang_{i + 1}"] = EK.gab([EK.pita_efek(P2, lambda p, o=o: o, .040 * (1 - u) ** .8 + .001, PUTIH, w, .95 * (1 - u) ** 1.2, 1) for o in (A(1, 0, 0), A(0, 0, 1))] + [EK.pita_efek(P2 * A(1, .7, 1), lambda p, o=o: o, .095 * (1 - u) ** .7 + .001, w, w, .40 * (1 - u), 1) for o in (A(1, 0, 0), A(0, 0, 1))] + [bintang((0, 0, 0), .17, w, 1.0, .20), EK.halo(A(0, 0, 0), .11, w, .7, 6, 12)])
    for i in range(4):
        w = (UNGU, BIRU, MUDA, UNGU)[i]; L_ = [lingkaran(1.0, .11, w, .55, .012, 41), lingkaran(1.0, .030, PUTIH, .95, .016, 41), lingkaran(.55, .035, w, .6, .014, 33), EK.halo(A(0, .10, 0), .62, w, .55, 6, 16), bintang((0, .28, 0), .75, w, .95, .10)]
        for k in range(7): a = TAU * k / 7 + _r.uniform(-.2, .2); d = A(math.cos(a), _r.uniform(.6, 1.3), math.sin(a)); L_.append(bintang(d * _r.uniform(.5, .85), _r.uniform(.10, .20), (UNGU, BIRU, MUDA)[k % 3], .95))
        E_[f"efek_ledak_{i + 1}"] = EK.gab(L_)
    E_["efek_kilap"] = EK.gab([bintang((0, 0, 0), .10, BIRU, 1.0, .12), EK.halo(A(0, 0, 0), .055, MUDA, .7, 6, 12)])
bangun_efek()

# ---------------------------------------------------------------- membenahi kacamata
KP0 = A(0, 1.175, -.008); _pose = GR.pose; KEPALA = .86
def pose_rasi(k): W = _pose(k); W["kacamata"] = W["kepala"] @ M4(None, POS["kacamata"] - POS["kepala"] + A(0, .0070, .0010) * k.get("kaca", 0)); return W
def ujung_jari(W, n="kanan"): M = W[f"telunjuk3_{n}"]; return M[:3, 3] + M[:3, :3] @ (ARAH[n] * TG * .11 + JARI[n]["pn"] * .004)
TUNJUK = (.10, 1.0, .8)
def ke_wajah(k, titik, arah_, telapak, x0):
    """sudut lengan kanan supaya ujung telunjuk menyentuh titik di kepala (koordinat tubuh baku), jari searah arah_, telapak menghadap telapak"""
    k = {**k, "jari_kanan": TUNJUK}; Wh = _pose(k)["kepala"]; p = Wh[:3, 3] + Wh[:3, :3] @ ((A(*titik) - KP0) * KEPALA); a_, t_ = nrm(Wh[:3, :3] @ A(*arah_)), nrm(Wh[:3, :3] @ A(*telapak)); LO, HI = A(-20, -30, -40, 5, -75, -28, -30, -20), A(150, 80, 95, 146, 80, 28, 30, 20)
    def isi(x): return {**k, "lengan_kanan": tuple(x[:3]), "siku_kanan": float(x[3]), "puntir_kanan": float(x[4]), "tangan_kanan": tuple(x[5:8])}
    def f(x): W = _pose(isi(x)); M = W["tangan_kanan"][:3, :3]; return np.r_[(ujung_jari(W) - p) * 100, (M @ ARAH["kanan"] - a_) * 3, (M @ JARI["kanan"]["pn"] - t_) * 2, (x - x0) * .004, x[5:8] * .02]
    r = least_squares(f, np.clip(x0, LO + .1, HI - .1), bounds=(LO, HI), x_scale=30.0, max_nfev=80); print(f"  kacamata: selisih ujung jari {np.linalg.norm(r.fun[:3]):.1f} cm"); return isi(r.x)
def benahi_kacamata():
    b = P(geser=(0, -.018, 0), pinggul=(1, 4, 0), badan=(4, -8, 0), kepala=(9, 4, 0), lengan_kiri=(2, 20, 4), siku_kiri=26); x0 = A(66, 8, 50, 122, 10, 0, 0, 0)
    dekat = ke_wajah({**b, "kepala": (8, 4, 0)}, (-.012, 1.272, .190), (.45, .80, -.40), (.55, .10, -.83), x0); xs = np.r_[dekat["lengan_kanan"], dekat["siku_kanan"], dekat["puntir_kanan"], dekat["tangan_kanan"]]; sentuh = ke_wajah(b, (-.002, 1.2835, .1420), (.45, .80, -.40), (.55, .10, -.83), xs); dorong = ke_wajah({**b, "kepala": (2, 4, -3)}, (-.002, 1.2915, .1420), (.45, .80, -.40), (.55, .10, -.83), xs)
    K = Kurva([(0, D0), (.55, dekat), (.74, sentuh), (.86, sentuh), (1.10, dorong), (1.45, dorong), (1.70, {**dekat, "kepala": (-1, 2, -3)}), (2.5, D0)], 2.5)
    def f(t): k = K(t); k["kaca"] = float(sst(t, .86, 1.08) * (1 - sst(t, 2.2, 2.5))); k["kedip"] = float(sst(t, .72, .82) * (1 - sst(t, 1.02, 1.12))) * .95; return k
    def kilap(t, W): u = (t - 1.12) / .42; M = W["kacamata"]; return (M[:3, 3] + M[:3, :3] @ (A(.056, .014, .010) * KEPALA), rz(90 * u), math.sin(math.pi * u) ** .7) if 0 < u < 1 else NOL
    klip("Benahi_Kacamata", 2.5, f, efek_sendiri=dict(efek_kilap=kilap))

# ---------------------------------------------------------------- jurus: roda rasi terbuka di langit, bintang-bintang jatuh ke arah telunjuk
def hujan_bintang():
    kk = lambda dz, dx=-.030, y=0, tl=-14, jin=0: (dx, y, dz, tl, 0, jin, 0); ki = lambda dz, dx=.026, y=0, tl=10, jin=0: (dx, y, dz, tl, 0, jin, 0); TJ = (0.0, 1.0, .85)
    a = P(geser=(-.006, -.085, -.020), pinggul=(4, 20, 0), badan=(12, 22, 0), pandang=(.9, 0, 8), lengan_kanan=(38, -12, 46), siku_kanan=72, jari_kanan=TJ, lengan_kiri=(-18, 28, 0), siku_kiri=46, jari_kiri=(.5, .6, .4), tapak_kanan=kk(-.080), tapak_kiri=ki(.080))
    b = P(geser=(.004, -.030, .000), pinggul=(-2, -14, 0), badan=(-7, -12, 3), pandang=(.8, 0, -30), lengan_kanan=(166, 8, 0), siku_kanan=8, tangan_kanan=(0, 0, 0), jari_kanan=TJ, lengan_kiri=(-10, 34, 0), siku_kiri=34, jari_kiri=(.25, .3, .2), tapak_kanan=kk(-.080), tapak_kiri=ki(.080, jin=4))
    b2 = {**b, "geser": (.004, -.024, .004), "badan": (-9, -14, 3), "lengan_kanan": (170, 10, 0)}; b3 = {**b, "geser": (.002, -.050, -.020), "badan": (-10, -20, 3), "pinggul": (-3, -18, 0), "lengan_kanan": (174, 14, 0), "siku_kanan": 24, "pandang": (.9, 0, -8)}
    c = P(geser=(.006, -.125, .130), pinggul=(7, 22, 0), badan=(14, 26, 0), pandang=(1, 0, 4), lengan_kanan=(93, 45, 0), siku_kanan=5, tangan_kanan=(0, 0, 0), jari_kanan=TJ, lengan_kiri=(-34, 24, 0), siku_kiri=40, jari_kiri=(.9, 1, .9), tapak_kanan=kk(-.090, tl=-4, jin=34), tapak_kiri=ki(.270)); c2 = {**c, "geser": (.006, -.132, .138), "badan": (15, 28, 0)}
    d = P(geser=(0, -.060, .060), pinggul=(3, 4, 0), badan=(6, 2, 0), lengan_kanan=(40, 14, 4), siku_kanan=40, lengan_kiri=(4, 20, 4), siku_kiri=34, tapak_kanan=kk(-.070, jin=8), tapak_kiri=ki(.190, y=.018))
    K = Kurva([(0, D0), (.38, a), (.50, a), (.88, b), (1.45, b2), (1.60, b3), (1.80, c), (1.92, c2), (2.75, {**c2, "geser": (.006, -.126, .134)}), (3.08, d), (3.6, D0)], 3.6); BT = [(1.86 + .105 * i, x, z) for i, (x, z) in enumerate(((.02, 1.10), (-.46, 1.02), (.44, 1.24), (-.16, 1.52), (.62, .86), (-.60, 1.44), (.24, 1.70), (0, 1.32)))]; DR = .24
    PR_ = A(0, 1.99, .06)
    def roda(t, W):
        if not .62 < t < 3.05: return NOL
        q = float(sst(t, .62, 1.20)); h = 1 - float(sst(t, 2.72, 3.05)); m = float(sst(t, 1.55, 1.85)); return PR_ + A(0, .10, .22) * m, rx(26 + 16 * m) @ ry(60 * t + 150 * m), (.12 + .88 * q) * (1 + .22 * m) * max(h, .001)
    def jatuh(i):
        t0, x, z = BT[i]; p1 = A(x, .03, z); a0 = TAU * i * 3 / 8; p0 = PR_ + A(.45 * math.cos(a0), .10, .50 + .25 * math.sin(a0)); y = nrm(p0 - p1); e = nrm(np.cross(y, A(0, 0, 1))); R = np.stack([e, y, np.cross(e, y)], 1)
        def f(t, W): u = (t - t0) / DR; return (p0 + (p1 - p0) * u ** 1.5, R @ ry(300 * u), .55 + .75 * u) if 0 <= u <= 1 else NOL
        return f
    def ledak(i):
        def f(t, W):
            for j in (i, i + 4):
                t0, x, z = BT[j]; u = (t - t0 - DR + .01) / (.42 if j < 7 else .60)
                if 0 <= u <= 1: s = (.10 + .26 * u ** .5) * (1 if j < 7 else 1.55); return A(x, 0, z), ry(40 * j), A(s, s * max(.05, 1 - u ** 2), s) * (1 if u < .75 else max(.02, (1 - u) / .25))
            return NOL
        return f
    def ujung(t, W): z = float(sst(t, .30, .55) * (1 - sst(t, 1.84, 2.1))); return (ujung_jari(W), ry(220 * t) @ rz(90 * t), .30 + 1.0 * z * (1 + .12 * math.sin(30 * t))) if z > .01 else NOL
    klip("Hujan_Bintang", 3.6, K, efek_sendiri={"efek_roda": roda, "efek_kilap": ujung, **{f"efek_bintang_{i + 1}": jatuh(i) for i in range(8)}, **{f"efek_ledak_{i + 1}": ledak(i) for i in range(4)}})

def gerak():
    GR.pose = pose_rasi; TK.PINDAH.add("Benahi_Kacamata"); klip_siap("Diam", "Siaga", "Jalan", "Lari", "Pukul", "Tendang", "Lompat"); benahi_kacamata(); hujan_bintang()
