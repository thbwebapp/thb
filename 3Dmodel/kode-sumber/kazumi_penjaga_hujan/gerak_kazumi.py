# Klip Kazumi: gagang payung diarahkan dengan IK lengan (pergelangan paling banyak ±15 derajat), payung membuka-menutup lewat tulang rusuk.
from badan_kazumi import *
from gerak3d import pose, telapak, melangkah, dari_kunci, DASAR, BICARA
from wajah3d import mimik_diam, mimik_bicara
from scipy.optimize import least_squares
FPS = 30
ARM = ("bahu_kanan", "lengan_atas_kanan", "lengan_bawah_kanan", "tangan_kanan")
LO = np.array([-60, -35, -95, 4, -15, -70, -12.0]); HI = np.array([185, 125, 95, 146, 15, 70, 12.0]); X0 = np.array([25, 12, 10, 100, 0, 0, 0.0])

def rantai(m, x):
    a, b, c, si, h0, h1, h2 = x; R0 = rz(-SP); bh = rz(-max(0, max(a - 90, b - 80)) * .22)
    L = (bh, bh.T @ rx(-a) @ rz(-b) @ ry(c) @ R0.T, R0 @ rx(-si) @ R0.T, R0 @ rx(-h0) @ ry(h1) @ rz(-h2) @ R0.T); R, p = np.eye(3), m.W0["badan"][:3, 3]; T = []
    for n, r in zip(ARM, L): p = p + R @ m._r[n][:3, 3]; R = R @ r; T.append(p)
    q = m._r["payung"]; return p + R @ q[:3, 3], (R @ q[:3, :3])[:, 1], T, L
SP = 38

def pegang(m, titik, sumbu, x0, siku=None, bobot=1.0):
    """Sudut lengan kanan supaya gagang berada di `titik` (ruang dada saat tegak) dan payung menunjuk ke `sumbu`."""
    titik, sumbu = np.asarray(titik, float), np.asarray(sumbu, float); sumbu = sumbu / np.linalg.norm(sumbu)
    def f(x):
        p, u, T, _ = rantai(m, x); e = [*(p - titik) * 14, *(u - sumbu) * 2.2, x[4] / 15 * .10, x[5] / 70 * .12, x[6] / 12 * .10, *((x - x0) / 90 * .05)]
        e.append(max(0, T[2][1] - (T[1][1] + .02)) * 1.2)                                                     # siku tidak lebih tinggi dari bahu
        if siku is not None: e += list((T[2] - np.asarray(siku)) * .9 * bobot)
        return e
    return least_squares(f, np.clip(x0, LO + 1e-3, HI - 1e-3), bounds=(LO, HI), x_scale=np.array([30, 30, 40, 30, 10, 30, 10.0]), max_nfev=40, xtol=1e-6, ftol=1e-7).x

def klip(m, nama, lama, dasar, tangan, buka, juntai, ulang=True, mimik=None, tl=True):
    """dasar(t) -> dict tulang; tangan(t) -> (titik, sumbu dunia, titik siku | None); buka(t) 0..1; juntai(t) -> (ke belakang, ke luar)."""
    K = max(2, int(round(lama * FPS)) + 1); tm = np.linspace(0, lama, K); tab = []; x = X0.copy(); galat = 0; sudut = []
    for putaran_ in range(2 if ulang else 1):
        tab = []; sudut = []
        if not ulang:
            for _ in range(3): x = pegang(m, *_target(m, dasar(0), tangan(0)), x) if False else _selesaikan(m, dasar(0), tangan(0), x)
        for t in tm:
            O = dict(dasar(t)); x = _selesaikan(m, O, tangan(t), x); sudut.append(x)
            p, u, T, L = rantai(m, x); tt, su, _ = _target(m, O, tangan(t)); galat = max(galat, np.linalg.norm(p - tt) + 0 * np.degrees(np.arccos(np.clip(u @ su, -1, 1)))); 
            for n, r in zip(ARM, L): O[n] = M4(r)
            O.update(sudut_payung(buka(t))); bl, lr = juntai(t); tb = juntai((t - .12) % lama) if ulang else juntai(max(0, t - .12))
            for i in (1, 2): f = 1 + .12 * (i - 1.5); O[f"juntai_{i}a"] = E(bl * f, 0, lr * f); O[f"juntai_{i}b"] = E((tb[0] - bl * .35) * .8 * f, 0, tb[1] * .35)
            tab.append(O)
    if ulang:                                                                                             # sambungan mulus: ratakan selisih kecil akhir-awal
        d = sudut[0] - sudut[-1]
        for i in range(K):
            w = i / (K - 1); y = sudut[i] + d * w ** 2
            for n, r in zip(ARM, rantai(m, y)[3]): tab[i][n] = M4(r)
    S = np.array(sudut); ax = max(np.degrees(np.arccos(np.clip(rantai(m, S[i])[1] @ _target(m, tab[i], tangan(tm[i]))[1], -1, 1))) for i in range(K)); RR = [rantai(m, y)[3] for y in S]; pt = max(np.degrees(np.arccos(np.clip((np.trace(RR[i][k].T @ RR[i + 1][k]) - 1) / 2, -1, 1))) for i in range(K - 1) for k in range(1, 4)); print("   sudut lengan awal", np.round(S[0]), "putar per bingkai %.0f" % pt); print(f"  {nama:15s} galat gagang {galat * 100:.1f} cm, arah {ax:.0f} der, pergelangan {np.abs(S[:, 4]).max():.0f}/{np.abs(S[:, 5]).max():.0f}/{np.abs(S[:, 6]).max():.0f}, loncat {np.abs(np.diff(S, axis=0)).max():.0f}")
    TL = telapak(m); fn = lambda t: (tab[int(round(t / lama * (K - 1)))], TL) if tl else tab[int(round(t / lama * (K - 1)))]
    m.gerak(nama, lama, fn, ulang, mimik); return tab

def _target(m, O, tg):
    p, u, sk = tg; W = m.fk({k: v for k, v in O.items() if k in ("pinggul", "badan")}); Rb = W["badan"][:3, :3]; u = Rb.T @ np.asarray(u, float); return np.asarray(p, float), u / np.linalg.norm(u), sk
def _selesaikan(m, O, tg, x): p, u, sk = _target(m, O, tg); return pegang(m, p, u, x, sk)


# ---------------------------------------------------------------- sikap tangan kanan (titik gagang, arah payung, titik siku)
BAHU = ((-.200, 1.060, .150), (-.10, .84, -.53), (-.24, .96, -.02))                                              # payung bersandar di bahu
SIAGA = ((-.190, 1.000, .270), (.12, .62, .77), (-.27, .95, .02))
def antara(K):
    """Kurva sikap: [(detik, (titik, sumbu, siku)), ...]."""
    return lambda t: tuple(kunci(t, [(a, b[i]) for a, b in K]) for i in range(3))

def goyang_kain(bl, a, T, lr=2.0, al=1.5, f=0): return lambda t: (bl + a * gel(t, T, f), lr + al * gel(t, T, f + .3))

def semua(m):
    global BAHU; m.siap()
    def dari_sudut(*x): p, u, T, _ = rantai(m, np.array([*x, 0], float)); return tuple(p), tuple(u), tuple(T[2])
    BAHU = dari_sudut(8, 12, -20, 119, 8, -20); s = m.U["s"]; tl = telapak(m); kiri = dict(lengan_kiri=(3, 10, 4), siku_kiri=16)
    J = {}
    # ---- Diam: payung terbuka bersandar di bahu
    def diam(t): b = gel(t, 4); return pose(m, {"badan": (1.0 * b, 1.6 * gel(t, 4, .2), .7 * gel(t, 4, .1)), "kepala": (-.8 * b, 3 * gel(t, 4, .35), 1.5), "lengan_kiri": (2 + 1.2 * b, 11 + .8 * b, 4), "siku_kiri": 16 + 2 * b, "paha_kanan": (2, 3, 0), "paha_kiri": (-2, 4, 6), "lutut_kanan": 3, "lutut_kiri": 4, "kaki_kanan": 1, "kaki_kiri": 6})
    bahu = lambda T, a=.03: (lambda t: (np.add(BAHU[0], (0, .004 * gel(t, T, .1), 0)), np.add(BAHU[1], (a * gel(t, T, .15), 0, a * gel(t, T, .4))), BAHU[2]))
    klip(m, "Diam", 4.0, diam, bahu(4), lambda t: 1.0, goyang_kain(1, 2, 4), True, mimik_diam(4.0, (1.35, 3.30), "yakin"))
    S = m.U["L"] * .28; f, v1 = melangkah(m, 1.0, S, ayun=24, condong=2.5)
    klip(m, "Jalan", 1.0, f, bahu(1.0, .035), lambda t: 1.0, lambda t: (9 + 7 * gel(t, 1.0, .1), 4 + 3 * gel(t, 1.0, .4)), True, mimik_diam(1.0, (), "senang"), tl=False)
    f, v2 = melangkah(m, .62, m.U["L"] * .38, st=.36, angkat=.20, tum=6, jin=46, naik=.026, ayun=44, siku=(72, 26), condong=11, goyang=3, tekuk=.945)
    LARI = dari_sudut(4, 14, -18, 116, 10, -20)
    klip(m, "Lari", .62, f, lambda t: (np.add(LARI[0], (0, .010 * gel(t, .31), .012 * gel(t, .62))), np.add(LARI[1], (0, .04 * gel(t, .31, .2), 0)), LARI[2]), lambda t: 0.0, lambda t: (38 + 9 * gel(t, .31), 6 + 5 * gel(t, .62, .3)), True, mimik_diam(.62, (), "yakin"), tl=False)
    # ---- Lompat (payung tertutup)
    LJ = [(0, {}), (.32, {"badan": (20, 0, 0), "pinggul": (12, 0, 0), "paha_kanan": (60, 5, 0), "paha_kiri": (60, 5, 0), "lutut_kanan": 86, "lutut_kiri": 86, "kaki_kanan": 26, "kaki_kiri": 26, "lengan_kiri": (-38, 18, 0), "siku_kiri": 20}), (.52, {"badan": (-4, 0, 0), "paha_kanan": (6, 3, 0), "paha_kiri": (2, 3, 0), "lutut_kanan": 12, "lutut_kiri": 14, "kaki_kanan": -36, "kaki_kiri": -36, "lengan_kiri": (120, 30, 0), "siku_kiri": 16}), (.74, {"badan": (6, 0, 0), "paha_kanan": (38, 5, 0), "paha_kiri": (14, 5, 0), "lutut_kanan": 62, "lutut_kiri": 48, "kaki_kanan": -14, "kaki_kiri": -20, "lengan_kiri": (80, 56, 0), "siku_kiri": 26}), (.98, {"badan": (22, 0, 0), "pinggul": (10, 0, 0), "paha_kanan": (56, 6, 0), "paha_kiri": (56, 6, 0), "lutut_kanan": 82, "lutut_kiri": 82, "kaki_kanan": 26, "kaki_kiri": 26, "lengan_kiri": (26, 34, 0), "siku_kiri": 26}), (1.3, {})]
    fl = dari_kunci(m, LJ, 1.3, False); LJT = antara([(0, LARI), (.32, LARI), (.52, dari_sudut(32, 32, -16, 98, 2, -18)), (.74, dari_sudut(36, 38, -14, 92, 0, -16)), (.98, LARI), (1.3, LARI)])
    def mapan(O, y):
        W = m.fk(O); yy = min((W[b] @ A(*p, 1))[1] for b, p in tl); O = dict(O); O["pinggul"] = O["pinggul"].copy(); O["pinggul"][1, 3] += y - yy; return O
    def lompat(t): u = (t - .50) / .42; return mapan(fl(t)[0], .30 * s * 4 * u * (1 - u) if 0 < u < 1 else 0)
    klip(m, "Lompat", 1.3, lompat, LJT, lambda t: 0.0, lambda t: (kunci(t, [(0, 2), (.3, 10), (.55, 20), (.75, -25), (.95, -10), (1.3, 2)]), kunci(t, [(0, 2), (.6, 4), (.8, 30), (1.0, 14), (1.3, 2)])), False, mimik_diam(1.3, (), "senang"), tl=False)
    # ---- kuda-kuda dan serangan (payung tertutup sebagai pedang)
    KD = {"pinggul": (4, -16, 0), "badan": (4, -10, 0), "kepala": (-4, 24, 0), "paha_kanan": (-14, 14, -20), "paha_kiri": (34, 8, 8), "lutut_kanan": 30, "lutut_kiri": 44, "kaki_kanan": 14 + 24, "kaki_kiri": 6, "lengan_kiri": (28, 42, 10), "siku_kiri": 62}
    KD["kaki_kanan"] = 40
    def siaga(t): b = gel(t, 2.4); k = dict(KD); k["badan"] = (4 + 1.2 * b, -10, 0); k["kepala"] = (-4 - b, 24, 0); k["lutut_kiri"] = 44 + 2 * b; k["paha_kiri"] = (34 + 1.4 * b, 8, 8); k["lengan_kiri"] = (28 + 2 * b, 42, 10); return pose(m, k)
    klip(m, "Siaga", 2.4, siaga, lambda t: (np.add(SIAGA[0], (0, .006 * gel(t, 2.4, .1), 0)), np.add(SIAGA[1], (0, .03 * gel(t, 2.4, .2), 0)), SIAGA[2]), lambda t: 0.0, goyang_kain(3, 3, 2.4), True, mimik_diam(2.4, (1.2,), "yakin"))
    def kd(**x): return {**KD, **x}
    TB = [(0, KD), (.30, kd(pinggul=(0, -30, 0), badan=(-6, -26, 3), kepala=(0, 48, 0), lutut_kanan=42, paha_kanan=(-6, 14, -20), kaki_kanan=44, paha_kiri=(30, 8, 8), lutut_kiri=30, kaki_kiri=0, lengan_kiri=(60, 26, 0), siku_kiri=40)), (.56, kd(pinggul=(8, 8, 0), badan=(16, 22, -2), kepala=(-12, -20, 0), paha_kanan=(-26, 12, -10), lutut_kanan=16, kaki_kanan=40, paha_kiri=(48, 8, 6), lutut_kiri=58, kaki_kiri=8, lengan_kiri=(-24, 40, 0), siku_kiri=46)), (.74, kd(pinggul=(8, 12, 0), badan=(16, 28, -2), kepala=(-12, -28, 0), paha_kanan=(-26, 12, -10), lutut_kanan=18, kaki_kanan=40, paha_kiri=(48, 8, 6), lutut_kiri=58, kaki_kiri=8, lengan_kiri=(-28, 42, 0), siku_kiri=50)), (1.08, kd(pinggul=(4, -24, 0), badan=(6, -30, 2), kepala=(-6, 44, 0), lutut_kanan=34, paha_kanan=(-14, 16, -20), paha_kiri=(36, 8, 8), lutut_kiri=44, lengan_kiri=(44, 50, 0), siku_kiri=40)), (1.24, kd(pinggul=(4, -26, 0), badan=(6, -32, 2), kepala=(-6, 46, 0), lutut_kanan=34, paha_kanan=(-14, 16, -20), paha_kiri=(36, 8, 8), lutut_kiri=44, lengan_kiri=(44, 50, 0), siku_kiri=42)), (1.8, KD)]
    ftb = dari_kunci(m, TB, 1.8, False)
    TBT = antara([(0, SIAGA), (.30, ((-.225, 1.270, .060), (-.25, .80, -.55), (-.33, 1.13, .02))), (.45, ((-.130, 1.200, .330), (.05, .62, .78), (-.27, 1.08, .12))), (.56, ((-.020, 1.000, .350), (.45, .02, .88), (-.20, 1.00, .14))), (.74, ((.030, .930, .300), (.80, -.05, .58), (-.18, .98, .13))), (.91, ((-.140, 1.010, .350), (.10, .12, .98), (-.26, 1.00, .10))), (1.09, ((-.330, 1.040, .230), (-.72, .22, .66), (-.34, 1.00, .0))), (1.24, ((-.350, 1.050, .200), (-.80, .28, .52), (-.35, 1.00, -.02))), (1.8, SIAGA)])
    klip(m, "Tebas", 1.8, lambda t: ftb(t)[0], TBT, lambda t: 0.0, lambda t: (kunci(t, [(0, 3), (.3, 6), (.56, 26), (.78, 8), (1.0, -14), (1.25, 4), (1.8, 3)]), kunci(t, [(0, 2), (.3, 10), (.56, 24), (.78, 30), (1.05, 6), (1.8, 2)])), True, mimik_diam(1.8, (), "marah"))
    # ---- Tangkis: payung mengembang ke depan sebagai perisai
    TK = [(0, KD), (.26, kd(pinggul=(4, -6, 0), badan=(8, 4, 0), kepala=(-6, 2, 0), lengan_kiri=(-10, 34, 0), siku_kiri=58, paha_kiri=(42, 8, 8), lutut_kiri=54, kaki_kiri=8)), (.95, kd(pinggul=(4, -4, 0), badan=(9, 5, 0), kepala=(-6, 0, 0), lengan_kiri=(-14, 34, 0), siku_kiri=60, paha_kiri=(43, 8, 8), lutut_kiri=56, kaki_kiri=8)), (1.4, KD)]
    ftk = dari_kunci(m, TK, 1.4, False); PR = ((-.040, 1.020, .270), (.04, .14, .99), (-.27, 1.00, .10))
    klip(m, "Tangkis", 1.4, lambda t: ftk(t)[0], antara([(0, SIAGA), (.26, PR), (.95, PR), (1.4, SIAGA)]), lambda t: float(np.clip(kunci(t, [(0, 0), (.16, 0), (.34, 1.0), (.92, 1.0), (1.14, 0), (1.4, 0)]), 0, 1)), lambda t: (kunci(t, [(0, 3), (.3, 16), (.6, 4), (1.4, 3)]), 3), True, mimik_diam(1.4, (), "marah"))
    # ---- membuka dan menutup payung
    D0 = {"badan": (0, 1.5, .4), "kepala": (0, 2.4, 1.5), "lengan_kiri": (2, 11, 4), "siku_kiri": 16, "paha_kanan": (2, 3, 0), "paha_kiri": (-2, 4, 6), "lutut_kanan": 3, "lutut_kiri": 4, "kaki_kanan": 1, "kaki_kiri": 6}; TGH = dari_sudut(36, 26, -16, 84, -8, -8); mid = {**D0, "kepala": (-12, 8, 0), "lengan_kiri": (14, 24, 0), "siku_kiri": 36}
    d0 = diam(0); f1 = dari_kunci(m, [(0, KD), (.45, mid), (1.3, D0)], 1.3, False); f2 = dari_kunci(m, [(0, D0), (.6, mid), (1.2, KD)], 1.2, False); B0 = (bahu(4)(0))
    klip(m, "Buka_Payung", 1.3, lambda t: f1(t)[0], antara([(0, SIAGA), (.40, TGH), (.72, TGH), (1.3, B0)]), lambda t: ss((t - .42) / .26), lambda t: (kunci(t, [(0, 3), (.5, 8), (1.3, 1)]), 2), False, mimik_diam(1.3, (), "senang"))
    klip(m, "Tutup_Payung", 1.2, lambda t: f2(t)[0], antara([(0, B0), (.45, TGH), (.72, TGH), (1.2, SIAGA)]), lambda t: 1 - ss((t - .42) / .30), lambda t: (kunci(t, [(0, 1), (.5, 6), (1.2, 3)]), 2), False, mimik_diam(1.2, (), "yakin"))
    # ---- melayang dengan payung terbuka
    AT = dari_sudut(82, 20, 0, 36, -10, 0); AT = (AT[0], (0, 1, 0), AT[2]); MY = {"pinggul": (-10, 0, -4), "badan": (-3, 0, 0), "kepala": (12, 6, 6), "paha_kanan": (16, 4, 0), "paha_kiri": (38, 5, 0), "lutut_kanan": 34, "lutut_kiri": 62, "kaki_kanan": -34, "kaki_kiri": -30, "lengan_kiri": (16, 52, 0), "siku_kiri": 24}
    def melayang(t, T=3.0): a, b = gel(t, T), gel(t, T, .25); return pose(m, {**MY, "pinggul": (-10 + 3 * b, 4 * a, -4 + 3.5 * a), "geser": (.030 * a, .10 + .022 * b, 0), "paha_kanan": (16 + 5 * a, 4, 0), "paha_kiri": (38 - 5 * a, 5, 0), "lutut_kanan": 34 + 6 * b, "lutut_kiri": 62 - 6 * b, "lengan_kiri": (16 + 3 * b, 52 + 5 * a, 0)})
    atas = lambda T: (lambda t: (np.add(AT[0], (0, .008 * gel(t, T, .25), 0)), (.05 * gel(t, T, .1), 1.0, .03 * gel(t, T, .3)), AT[2]))
    klip(m, "Melayang", 3.0, melayang, atas(3.0), lambda t: 1.0, lambda t: (-14 + 10 * gel(t, 1.5), 34 + 9 * gel(t, 1.5, .3)), True, mimik_diam(3.0, (1.6,), "senang"), tl=False)
    LD = {"badan": (18, 0, 0), "pinggul": (8, 0, 0), "kepala": (-10, 0, 0), "paha_kanan": (52, 7, 0), "paha_kiri": (56, 7, 0), "lutut_kanan": 76, "lutut_kiri": 80, "kaki_kanan": 24, "kaki_kiri": 24, "lengan_kiri": (24, 46, 0), "siku_kiri": 30}; SI = {**MY, "pinggul": (-2, 0, -1), "paha_kanan": (14, 4, 0), "paha_kiri": (18, 5, 0), "lutut_kanan": 18, "lutut_kiri": 24, "kaki_kanan": -26, "kaki_kiri": -26}
    ft = dari_kunci(m, [(0, MY), (1.7, {**MY, "paha_kanan": (24, 4, 0), "paha_kiri": (30, 5, 0)}), (2.45, SI), (2.80, LD), (3.10, LD), (4.0, D0)], 4.0, False)
    def turun(t):
        O = mapan(ft(t)[0], 1.60 * (1 - min(1, t / 2.55)) ** 1.25 if t < 2.55 else 0.0); w = 1 - ss((t - 1.4) / 1.1); O["pinggul"] = O["pinggul"] @ E(2 * w * gel(t, 1.6, .25), 0, 6 * w * gel(t, 1.6), (.10 * w * gel(t, 1.6), 0, 0)); return O
    TGK = (AT[0], AT[1], AT[2]); klip(m, "Melayang_Turun", 4.0, turun, antara([(0, TGK), (2.5, TGK), (2.75, dari_sudut(68, 24, -8, 62, 0, -6)), (3.15, dari_sudut(36, 16, -12, 92, 4, -12)), (4.0, B0)]), lambda t: 1.0 - .05 * math.exp(-((t - 2.72) / .10) ** 2), lambda t: (kunci(t, [(0, -12), (2.4, -14), (2.8, 10), (3.2, -4), (4, 1)]), kunci(t, [(0, 34), (1.2, 42), (2.4, 40), (2.8, 10), (4, 2)])), False, mimik_diam(4.0, (1.0, 3.3), "senang"), tl=False)
    # ---- sehari-hari
    LM = [(0, {}), (.4, {"lengan_kiri": (0, 60, -90), "siku_kiri": 120, "kepala": (0, 6, -5)}), (.65, {"lengan_kiri": (0, 62, -90), "siku_kiri": 98, "kepala": (0, 6, -6)}), (.9, {"lengan_kiri": (0, 58, -90), "siku_kiri": 140, "kepala": (0, 6, -5)}), (1.15, {"lengan_kiri": (0, 62, -90), "siku_kiri": 98, "kepala": (0, 6, -6)}), (1.4, {"lengan_kiri": (0, 58, -90), "siku_kiri": 140, "kepala": (0, 6, -5)}), (1.65, {"lengan_kiri": (0, 60, -90), "siku_kiri": 120, "kepala": (0, 4, -4)}), (2.0, {})]
    fw = dari_kunci(m, LM, 2.0); klip(m, "Melambai", 2.0, lambda t: fw(t)[0], bahu(2.0, .02), lambda t: 1.0, goyang_kain(1, 2, 2), True, mimik_diam(2.0, (.2,), "senang"))
    dd = {"badan": (3, 0, 0), "paha_kanan": (86, 5, 0), "paha_kiri": (86, 5, 0), "lutut_kanan": 86, "lutut_kiri": 86, "lengan_kiri": (34, 8, 6), "siku_kiri": 48}; fd = dari_kunci(m, [(0, dd), (2, {**dd, "kepala": (0, 8, 0)}), (4, dd)], 4.0); klip(m, "Duduk", 4.0, lambda t: fd(t)[0], bahu(4.0), lambda t: 1.0, goyang_kain(0, 2, 4), True, mimik_diam(4.0, (1.0, 2.9), "senang"))
    BC = [(t, {k: v for k, v in p.items() if not k.endswith("kanan")}) for t, p in BICARA]; fb = dari_kunci(m, BC, 4.0); klip(m, "Bicara", 4.0, lambda t: fb(t)[0], bahu(4.0), lambda t: 1.0, goyang_kain(1, 2, 4), True, mimik_bicara(4.0))
    m.info["kecepatan"] = {"Jalan": round(v1, 2), "Lari": round(v2, 2)}
