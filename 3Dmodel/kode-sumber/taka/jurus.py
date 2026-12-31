# jurus.py - gerakan Taka: pisau rimba satu tangan (cabut, siaga, tebas berputar, sarungkan), memanggil elang ke sarung tangan, dan Sambaran Elang
from gerak_pedang import *; import gerak_pedang as GP, efek_jurus as EJ, gerak_alat as GT
from efek_jurus import lin, PUTIH, bintang, lingkaran, garis3, kejut, percikan, percik_kilau, percik_sekali, taburan, cincin, hujan, tahan
from burung import *
EFEK_SENDIRI = {}; EM, KR_, CK, HJ = lin("#ffb84a"), lin("#fff0c8"), lin("#b9763a"), lin("#8fc06a"); GP.WARNA_JEJAK[:] = [lin("#fff6e2"), lin("#ffcf7a"), lin("#d08a35")]
DN = [(0, -1.0), (.16, -.50), (.24, .05), (.17, .60), (0, 1.0), (-.17, .60), (-.24, .05), (-.16, -.50)]
def helai_bulu(lo=.022, hi=.046): return lambda c: EJ.lembaran(EJ._r.uniform(lo, hi), EJ.Racak(), c, DN, KR_, CK, .98) if EJ._r.uniform() < .62 else bintang(c, EJ._r.uniform(.012, .026), EM, 1.0)
def bangun_efek():
    EJ.benih(113); bangun_elang(EFEK_SENDIRI)
    for i in range(3): EFEK_SENDIRI[f"efek_percik_{i + 1}"] = percikan(helai_bulu(.018, .036), 11, (.03, .20), EM, .10)
    EFEK_SENDIRI["efek_kejut"] = kejut(EM, CK, helai_bulu(.022, .040), 18)
    for i in (1, 2): EFEK_SENDIRI[f"efek_hujan_{i}"] = taburan(helai_bulu(.016, .034), 26, 1.0, (.1, 1.9), (-.7, 1.1))
    # tiga goresan cakar di udara, menghadap kamera depan (bidang XY)
    L_ = []; u = np.linspace(0, 1, 26); f = np.sin(np.pi * u) ** .8
    for i, dx in enumerate((-.15, 0, .15)): P_ = np.stack([dx + .34 * (u - .5) + .05 * np.sin(np.pi * u), .52 * (1 - u) - .24 + .04 * dx, .05 * np.sin(np.pi * u)], 1); L_ += [EK.pita_efek(P_, lambda p: A(0, 0, 1), .034 * f + .0008, PUTIH, EM, .95 * f ** .5, 1), EK.pita_efek(P_ + A(.012, 0, -.01), lambda p: A(0, 0, 1), .060 * f + .0008, EM, CK, .55 * f ** .5, 1)]
    EFEK_SENDIRI["efek_cakar"] = EK.gab(L_)
    # ekor angin keemasan di belakang elang yang menukik (ke -Z)
    u = np.linspace(0, 1, 22); L_ = []
    for i in range(4): th = TAU * (i / 4 + .55 * u); r = .10 + .14 * u; P_ = np.stack([r * np.cos(th), r * np.sin(th) + .01, -.05 - 1.25 * u], 1); L_.append(EK.pita_efek(P_, lambda p: nrm(A(p[0], p[1], 1e-6)), .030 * np.sin(np.pi * np.clip(u + .06, 0, 1)) + .001, KR_, EM, .80 * (1 - u) ** .7, 2))
    L_ += [EK.pita_efek(np.stack([0 * u, 0 * u, -.05 - 1.0 * u], 1), lambda p, o=o: o, .075 * (1 - u) + .001, EM, CK, .40 * (1 - u), 2) for o in (A(1, 0, 0), A(0, 1, 0))] + [helai_bulu()((EJ._r.normal(0, .12), EJ._r.normal(0, .10), -EJ._r.uniform(.3, 1.2))) for _ in range(9)]; EFEK_SENDIRI["efek_ekor_angin"] = EK.gab(L_)
    # gelombang siulan
    EFEK_SENDIRI["efek_siul"] = EK.gab([EK.pita_efek(np.stack([np.cos(a := np.radians(np.linspace(-38, 38, 16))) * 0 + .0, np.sin(a) * r, np.cos(a) * r], 1), lambda p: A(1, 0, 0), np.full(16, .0065), EM, KR_, .9 * np.sin(np.linspace(.2, np.pi - .2, 16)), 1) for r in (.10, .17, .24)] + [EK.pita_efek(np.stack([np.sin(a := np.radians(np.linspace(-38, 38, 16))) * r, 0 * a, np.cos(a) * r], 1), lambda p: A(0, 1, 0), np.full(16, .0065), EM, KR_, .9 * np.sin(np.linspace(.2, np.pi - .2, 16)), 1) for r in (.10, .17, .24)])
bangun_efek(); GP.percik = lambda di, waktu, s=1.0, tahan=.05: percik_kilau(di, waktu, s, tahan)
KP = (.95, 1, .92); TJ = lambda a, b, c, s, j=KP: dict(lengan_kiri=(a, b, c), siku_kiri=s, jari_kiri=j)
GD = TJ(66, 16, 40, 84); C1 = ((-.225, -.255, .235), (.10, .40, .91), (0, -.91, .40)); LS = (.30, .42, .25)                # siaga: lengan bersarung melintang di depan dada
SK = dict(g=(0, -.074, .006), pg=(4, -16, 0), bd=(8, -10, 0), kn=TK_K(-.165, -.026, toleh=-28, jin=16), kr=(.022, 0, .150, 4, 0, 0, 0), **GD); PJ_ = TU.BIL - .006
def sk(**x): return T_(**{**SK, **x})
def diam():
    Diam(); n, l, f, u, e = TK.KLIP.pop()
    def f2(t):
        k = f(t); b = math.sin(TAU * t / 4)
        for n_ in ("kanan", "kiri"): k[f"lengan_{n_}"] = (3 + 1.2 * b, 24 + b, 8); k[f"siku_{n_}"] = 26 + 1.5 * b; k[f"jari_{n_}"] = (.24, .32, .18)
        return k
    klip("Diam", l, f2, True)
def cabut_t():
    K = [(0, D0), (.22, T_((.010, -.030, 0), (2, 6, 0), (3, 4, 0), kr=(.018, .016, -.050, 14, 0, 10, 0), lengan_kanan=(30, 12, 20), siku_kanan=60)), (.40, T_((-.006, -.062, .0), (5, 14, 0), (7, 14, 0), kr=(.020, 0, -.120, 22, 0, 12, 0))), (.60, T_((-.004, -.078, .008), (6, 16, 0), (8, 18, 0), kr=(.020, 0, -.120, 24, 0, 14, 0))), (.76, T_((0, -.082, .010), (5, 2, 0), (6, 6, 0), kr=(.020, .014, -.040, 18, 0, 10, .1), **TJ(20, 24, 20, 62, (.7, .8, .6)))),
         (.92, T_((.0, -.078, .008), (4, -14, 0), (6, -16, 0), kn=TK_K(-.110, -.022, toleh=-24, jin=10), kr=(.022, .016, .090, 8, 4, 0, .1), **TJ(50, 20, 34, 80))), (1.12, sk(g=(0, -.082, .010), bd=(8, -16, 0))), (1.5, sk())]
    p = [S(.38, 0), S(.50, .03), S(.60, .06), S(.735, PJ_), B(.79, (.05, -.13, .46), (.92, -.18, .24), (-.1, -.9, .3)), B(.85, (-.06, -.08, .48), (.34, .10, .94), (.6, -.75, .0)), B(.93, (-.30, .00, .34), (-.70, .44, .56), (.2, -.7, .7)), B(1.08, (-.30, -.10, .26), (-.42, .74, .52), (.1, -.6, .8)), B(1.30, *C1), B(1.5, *C1)]
    susun("Cabut_Pisau", 1.5, K, p, [(.06, 0), (.34, 1), (1.5, 1)], [(.50, 1.5)], kiri_sarung=[(.02, 0), (.28, 1), (.70, 1), (.84, 0)], sarung=[(.16, (0, 0)), (.46, (.35, .0)), (.60, (.5, .02)), (.76, (.55, .08)), (.92, (.3, .03)), (1.2, (0, 0))], jejak=[jj(.75, .95)], efek_sendiri=GP.percik(mulut_sarung, [(.48, .70, .32)]))
def siaga_t():
    n = lambda t: sk(g=(.003 * math.cos(TAU * t / 2.4), -.074 - .007 * math.sin(TAU * t / 2.4), .006), bd=(8 + 1.3 * math.sin(TAU * t / 2.4), -10, 0)); T = [0, .6, 1.2, 1.8, 2.4]; s = [0, 1, 0, -1, 0]
    susun("Siaga_Pisau", 2.4, [(t, n(t)) for t in T], [B(t, (C1[0][0], C1[0][1] - .008 * b, C1[0][2]), (.10, .40 + .02 * b, .91), C1[2]) for t, b in zip(T, s)], [(0, 1)], [(0, 9)], ulang=True, fps=30)
def tebas_t():
    """tebasan rendah menyilang, balik naik, lalu tebasan sambil berputar penuh di atas kaki kiri"""
    kk = lambda dz, dx=-.024, y=0, tl=-10, nk=0, jin=0, gt=0: (dx, y, dz, tl, nk, jin, gt); ki = lambda dz, dx=.022, y=0, tl=10, nk=0, jin=0, gt=0: (dx, y, dz, tl, nk, jin, gt)
    K = [(0, sk()), (.22, sk(g=(-.008, -.074, -.030), pg=(3, -26, 0), bd=(5, -26, -2), kn=kk(-.165, tl=-30, jin=8), **TJ(72, 14, 40, 78))), (.34, sk(g=(-.002, -.080, .030), pg=(5, -8, 0), bd=(9, -6, 0), kn=kk(.020, y=.030, tl=-16, nk=6, jin=8), **TJ(56, 20, 30, 84))), (.45, sk(g=(.006, -.120, .110), pg=(9, 18, 0), bd=(17, 20, 3), kn=kk(.290, -.018, tl=-4), kr=ki(.100, tl=16, jin=22), **TJ(4, 36, 6, 70))), (.58, sk(g=(.008, -.126, .116), pg=(9, 24, 0), bd=(18, 26, 3), kn=kk(.290, -.018, tl=-4), kr=ki(.100, tl=16, jin=26), **TJ(-8, 40, 0, 62))),
         (.74, sk(g=(.004, -.112, .114), pg=(6, 6, 0), bd=(12, 4, 0), kn=kk(.290, -.018, tl=-4), kr=ki(.100, tl=16, jin=26), **TJ(10, 34, 10, 74))), (.86, sk(g=(-.004, -.080, .124), pg=(2, -18, 0), bd=(2, -24, -2), kn=kk(.290, -.018, tl=-8), kr=ki(.100, tl=12, jin=30), **TJ(54, 14, 30, 88))), (1.02, sk(g=(-.004, -.066, .134), pg=(1, -24, 0), bd=(0, -30, -2), kn=kk(.290, -.018, tl=-8), kr=ki(.110, y=.010, tl=8, jin=34, gt=.1), **TJ(64, 14, 34, 84))),
         (1.18, sk(g=(.0, -.110, .190), pg=(6, -26, 0), bd=(8, -30, 0), kn=kk(.200, -.030, tl=-20, jin=26), kr=ki(.330, .010, tl=0), **TJ(70, 20, 36, 82))), (1.32, sk(g=(.0, -.100, .260), pg=(6, -10, 0), bd=(9, -20, 0), kn=kk(.170, -.050, y=.060, tl=0, jin=30, gt=.6), kr=ki(.290, .000, tl=0, jin=18), **TJ(66, 30, 20, 60))), (1.46, sk(g=(.0, -.105, .275), pg=(6, 4, 0), bd=(10, -2, 0), kn=kk(.210, -.060, y=.070, tl=0, jin=26, gt=.6), kr=ki(.290, .000, tl=0, jin=20), **TJ(50, 44, 10, 50))), (1.60, sk(g=(.004, -.165, .300), pg=(9, 16, 0), bd=(16, 22, 2), kn=kk(.480, -.024, tl=-6), kr=ki(.240, .026, tl=22, jin=22), **TJ(0, 42, 0, 60))), (1.86, sk(g=(.004, -.168, .302), pg=(9, 18, 0), bd=(16, 26, 2), kn=kk(.480, -.024, tl=-6), kr=ki(.240, .026, tl=22, jin=24), **TJ(-6, 44, 0, 56))),
         (2.10, sk(g=(0, -.100, .180), kn=kk(.300, y=.030, tl=-14, nk=4, jin=6), kr=ki(.230, tl=12, jin=6))), (2.32, sk(g=(0, -.080, .070), kn=kk(-.080, y=.012, tl=-24, jin=16), kr=ki(.210, y=.012, tl=6))), (2.6, sk())]
    p = [B(0, *C1), B(.16, (-.30, -.10, .10), (-.30, .88, -.20), (.1, .1, .98)), B(.27, (-.31, .02, -.02), (-.50, .58, -.64), (.2, .6, .75)), B(.37, (-.22, -.06, .32), (-.42, .20, .88), (.80, -.5, .3)), B(.43, (-.03, -.18, .47), (.28, -.10, .95), (.85, -.5, -.2)), B(.49, (.11, -.30, .38), (.74, -.34, .56), (.3, -.7, -.6)), B(.60, (.14, -.33, .32), (.84, -.40, .34), (.1, -.4, -.9)),
         B(.72, (.13, -.30, .34), (.86, -.42, .28), (-.3, .1, .95)), B(.80, (-.02, -.12, .49), (.26, .02, .96), (-.88, .4, .2)), B(.87, (-.28, .06, .38), (-.62, .54, .56), (-.5, .5, -.7)), B(1.00, (-.36, .14, .20), (-.72, .66, .10), (-.4, .2, -.9)), B(1.18, (-.40, -.06, .06), (-.92, .12, -.36), (.3, 0, .95)), B(1.34, (-.44, -.08, .10), (-.96, .04, -.20), (.2, -.1, .97)), B(1.46, (-.40, -.10, .22), (-.88, .02, .46), (.46, -.1, .88)), B(1.55, (-.10, -.18, .48), (.10, -.04, .99), (.98, -.15, -.1)), B(1.62, (.12, -.24, .38), (.80, -.12, .56), (.5, -.2, -.8)), B(1.86, (.15, -.26, .32), (.90, -.14, .38), (.35, -.2, -.9)), B(2.10, (-.12, -.26, .34), (.24, .30, .92), (0, -.95, .3)), B(2.32, *C1), B(2.6, *C1)]
    uj = lambda W: ujung_pedang(W, .44)
    susun("Tebas", 2.6, K, p, [(0, 1)], [(0, 9)], arah=[(1.14, 0), (1.62, 360), (2.6, 360)], jejak=[jj(.31, .53), jj(.75, .92), jj(1.24, 1.44), jj(1.42, 1.64)], efek_sendiri={"efek_kejut": cincin([(1.52, .22, .60)], .5), **GP.percik(uj, [(.42, .58, .5), (.82, .98, .5), (1.50, 1.76, .8)])})
def sarungkan_t():
    K = [(0, sk()), (.26, T_((-.004, -.060, .004), (3, -6, 0), (5, -8, 0), kn=TK_K(-.140, -.024, toleh=-26, jin=10), kr=(.022, 0, .150, 4, 0, 0, 0), **TJ(48, 22, 30, 74))), (.52, T_((-.004, -.060, .0), (4, 6, 0), (6, 8, 0), kn=TK_K(-.060, -.020, y=.012, toleh=-20, jin=8), kr=(.020, 0, .100, 8, 0, 0, 0), pd=(1, 6, 8), **TJ(14, 26, 14, 50))), (.86, T_((-.004, -.066, .004), (5, 14, 0), (7, 22, 0), kn=(-.018, 0, -.045, -16, 0, 0, 0), kr=(.020, 0, .060, 10, 0, 0, 0), pd=(1, 12, 12))), (1.24, T_((-.004, -.058, .002), (4, 12, 0), (6, 14, 0), pd=(1, 12, 12))), (1.46, T_((0, -.044, 0), (3, 10, 0), (4, 6, 0), pd=(1, 4, 6))), (1.72, T_((0, -.026, 0), (1, 7, 0), (3, -2, 0), pd=(.4, 0, 1))), (2.0, D0)]
    p = [B(0, *C1), B(.20, (-.26, -.10, .30), (-.36, .74, .56), (.1, -.6, .8)), B(.46, (-.16, -.06, .42), (.18, .30, .93), (.2, -.93, .3)), B(.70, (.0, -.10, .48), (.92, .02, .38), (.1, -.98, .1)), S(.92, PJ_), S(1.24, .08), S(1.36, .03), S(1.42, 0)]
    susun("Sarungkan", 2.0, K, p, [(0, 1), (1.50, 1), (1.90, 0)], [(0, 1.42)], kiri_sarung=[(.40, 0), (.70, 1), (1.52, 1), (1.90, 0)], sarung=[(.50, (0, 0)), (.86, (.5, .06)), (1.24, (.35, .02)), (1.42, (.2, 0)), (1.7, (0, 0))], efek_sendiri=GP.percik(mulut_sarung, [(1.40, 1.56, .28)]))

# ================================================================= elang
def pijakan(W): M = W["lengan_bawah_kiri"]; q = M[:3, 3] + M[:3, :3] @ (ARAH["kiri"] * .150); return q + A(0, .046, 0)                         # punggung pergelangan bersarung
LK = dict(lengan_kiri=(58, 50, 14), siku_kiri=54, puntir_kiri=30, jari_kiri=KP); LB = (.10, .22, .06)
def panggil():
    """bersiul, mengangkat lengan bersarung, elang datang dan hinggap, lalu dilepas terbang lagi"""
    z = lambda g, pg, bd, kn, kr, **x: T_(g, pg, bd, kn=kn, kr=kr, **x); kn, kr = TK_K(-.060, toleh=-18), (.020, 0, .070, 10, 0, 0, 0); mulut = lambda W: GT.di_kepala(W, (-.006, 1.2430, .108)); LL = dict(lengan_kiri=(6, 26, 8), siku_kiri=30, jari_kiri=(.3, .4, .2)); L2 = dict(lengan_kiri=(66, 52, 14), siku_kiri=42, puntir_kiri=30, jari_kiri=KP); L3 = {**LK, "lengan_kiri": (51, 50, 14), "siku_kiri": 58}
    K = [(0, D0), (.45, z((0, -.022, 0), (2, 2, 0), (2, 4, 0), kn, kr, pd=(.8, 14, -8), **LL)), (1.00, z((0, -.018, .002), (0, 4, 0), (-3, 6, 0), kn, kr, pd=(1, 30, -20), **LL)), (1.45, z((0, -.030, .004), (1, 8, 0), (0, 10, 0), TK_K(-.090, toleh=-20, jin=6), kr, pd=(1, 40, -22), **LK)), (1.95, z((0, -.036, -.006), (0, 10, 0), (-3, 12, -2), TK_K(-.090, toleh=-20, jin=4), kr, pd=(1, 34, -12), **L2)), (2.08, z((0, -.052, -.014), (2, 10, 0), (-1, 12, -2), TK_K(-.090, toleh=-20), kr, pd=(1, 34, 0), **L3)), (2.35, z((0, -.036, -.004), (1, 10, 0), (0, 10, 0), TK_K(-.080, toleh=-20), kr, pd=(1, 32, 2), **LK)),
         (2.95, z((0, -.036, 0), (1, 8, 0), (1, 10, 0), TK_K(-.080, toleh=-20), kr, pd=(1, 30, 4), **LK)), (3.30, z((0, -.075, .010), (4, 6, 0), (7, 8, 0), TK_K(-.080, toleh=-20), kr, pd=(1, 26, 2), **{**LK, "lengan_kiri": (42, 46, 14), "siku_kiri": 66})), (3.52, z((0, -.010, .020), (-1, 8, 0), (-7, 12, -2), TK_K(-.080, toleh=-20, jin=12), kr, pd=(1, 26, -20), **{**L2, "lengan_kiri": (98, 48, 8), "siku_kiri": 28})), (3.95, z((0, -.016, .016), (0, 6, 0), (-4, 8, 0), TK_K(-.080, toleh=-20, jin=8), kr, pd=(1, 10, -24), **{**L2, "lengan_kiri": (82, 44, 12), "siku_kiri": 40})), (4.5, D0)]
    R_ = [GT.G(0, (-.20, -.34, .10), (0, -.9, .3), (0, 0, -1), 0), GT.G(.45, mulut, (.42, .82, -.38), (.30, -.10, -.94)), GT.G(1.15, mulut, (.42, .82, -.38), (.30, -.10, -.94)), GT.G(1.70, (-.20, -.30, .12), (0, -.9, .3), (0, 0, -1), 0)]
    elus = lambda W: pijakan(W) + A(-.075, .115, .075); R_ += [GT.G(2.40, (-.18, -.30, .14), (.2, -.6, .7), (.6, 0, -.5), 0), GT.G(2.68, elus, (.75, .20, .55), (.55, -.80, -.1)), GT.G(2.98, lambda W: pijakan(W) + A(-.068, .070, .085), (.75, .05, .60), (.55, -.80, -.1)), GT.G(3.25, (-.16, -.28, .16), (.2, -.6, .7), (.6, 0, -.5), 0)]
    DT = terbang([(.90, (2.3, 2.9, -2.2)), (1.20, (1.75, 2.45, -1.0)), (1.50, (1.35, 2.05, .15)), (1.75, (.95, 1.72, .72)), (1.95, (.62, 1.42, .62)), (2.10, (.45, 1.30, .50))], 3.0, 36, [(1.05, 1.60, 4)]); PG = terbang([(3.40, (.42, 1.30, .46)), (3.62, (.52, 1.72, .86)), (3.90, (.50, 2.12, 1.60)), (4.20, (.10, 2.65, 2.5)), (4.48, (-.7, 3.3, 3.2))], 3.6, 44)
    def el(t, W):
        if not .92 < t < 4.44: return None
        h = hinggap(pijakan(W), -14 + 10 * math.sin(1.7 * t)); lk = float(np.interp(t, [2.2, 2.45, 2.7, 2.95, 3.2], [-10, 30, -34, 10, 0])); h["kepala"] = ry(-14 + lk) @ rx(6 * math.sin(5 * t))
        if t < 2.10:                                                        # mendarat: badan menegak, sayap mengerem
            a = DT(t); w = float(sst(t, 1.66, 2.08)); b = {**h, "buka": 1.0, "kepak": 26 * math.sin(TAU * 4.6 * t) + 10, "siku": -16 * math.sin(TAU * 4.6 * t - 1), "sapu": 8}; q = campur_burung(a, b, w); q["s"] = float(sst(t, .92, 1.1)) * .999 + .001; return q
        if t < 2.42: return {**h, "buka": 1.0 if t < 2.36 else 0.0, "kepak": 34 * (1 - (t - 2.1) / .4) + 20 * float(sst(t, 2.1, 2.36)), "siku": -10 - 80 * float(sst(t, 2.14, 2.36)), "sapu": 8 + 46 * float(sst(t, 2.12, 2.36))}
        if t < 3.24: return h
        if t < 3.40: return {**h, "buka": 1.0, "kepak": 20 + 34 * float(sst(t, 3.24, 3.40)), "siku": -40 * (1 - float(sst(t, 3.24, 3.38))), "sapu": 30 * (1 - float(sst(t, 3.24, 3.38)))}
        a = PG(t); w = float(sst(t, 3.40, 3.70)); b = {**h, "buka": 1.0, "kepak": a["kepak"], "siku": a["siku"], "sapu": 0}; q = campur_burung(b, a, w); q["s"] = 1 - .999 * float(sst(t, 4.25, 4.44)); return q
    def siul(t, W): u = ((t - .52) / .30) % 1; return (GT.di_kepala(W, (0, 1.244, .13)), W["kepala"][:3, :3], .35 + .9 * u) if .52 < t < 1.12 else NOL
    GT.susun_alat("Panggil_Elang", 4.5, K, {"kanan": R_}, jari=("kanan",), jari_kunci={"kanan": [(0, (.14, .2, .1)), (.40, (.10, 1.0, .8)), (1.15, (.10, 1.0, .8)), (1.6, LS), (2.5, LB), (3.1, LB), (4.4, (.14, .2, .1))]}, efek_sendiri={**gerak_elang(el), "efek_siul": siul, **percik_sekali(lambda W: pijakan(W) + A(0, .12, 0), [(2.06, 2.6, .55), (3.42, 4.0, .75)], jatuh=.25)})
def sambaran():
    """lengan diayun ke depan, elang melesat dari balik bahu, menukik menyambar sasaran dengan cakarnya, lalu melambung pulang"""
    z = lambda g, pg, bd, kn, kr, **x: T_(g, pg, bd, kn=kn, kr=kr, **x); RK = lambda a, b, c, s, j=LS: dict(lengan_kanan=(a, b, c), siku_kanan=s, jari_kanan=j); LK_ = lambda a, b, c, s, pu=0, j=KP: dict(lengan_kiri=(a, b, c), siku_kiri=s, puntir_kiri=pu, jari_kiri=j); TJK = (.02, 1.0, .85)
    k1, k2 = TK_K(-.150, -.028, toleh=-30, jin=10), (.024, 0, .130, 8, 0, 0, 0)
    K = [(0, D0), (.42, z((0, -.075, -.030), (3, 22, 0), (5, 26, 0), TK_K(-.150, -.028, toleh=-30), (.024, 0, .090, 12, 0, 0, 0), pd=(1, 0, -4), **LK_(30, 44, 20, 96), **RK(24, 28, 10, 70))), (.72, z((0, -.088, -.038), (4, 28, 0), (6, 34, 0), TK_K(-.150, -.028, toleh=-32), (.024, 0, .090, 12, 0, 0, 0), pd=(1, 0, -6), **LK_(26, 58, 10, 100), **RK(28, 26, 12, 74))), (.90, z((.002, -.112, .110), (8, -14, 0), (13, -20, 0), TK_K(-.150, -.028, toleh=-24, jin=36), (.024, 0, .290, 4, 0, 0, 0), pd=(1, 0, 0), **LK_(88, 12, 0, 10), **RK(-14, 34, 0, 60))), (1.05, z((.002, -.116, .116), (8, -18, 0), (14, -24, 0), TK_K(-.150, -.028, toleh=-24, jin=38), (.024, 0, .290, 4, 0, 0, 0), pd=(1, 0, 0), **LK_(88, 14, 0, 8), **RK(-20, 36, 0, 56))),
         (1.55, z((.002, -.112, .112), (8, -17, 0), (13, -22, 0), TK_K(-.150, -.028, toleh=-24, jin=36), (.024, 0, .290, 4, 0, 0, 0), pd=(1, 0, 0), **LK_(90, 14, 0, 9), **RK(-18, 36, 0, 58))), (1.80, z((0, -.105, .105), (6, 4, 0), (10, 8, 0), TK_K(-.150, -.028, toleh=-24, jin=32), (.024, 0, .290, 4, 0, 0, 0), pd=(1, 0, 0), **LK_(60, 30, 10, 46), **RK(66, 10, 10, 64, TJK))), (1.94, z((.002, -.108, .118), (7, 14, 0), (12, 22, 0), TK_K(-.150, -.028, toleh=-22, jin=36), (.024, 0, .290, 4, 0, 0, 0), pd=(1, 0, -2), **LK_(10, 38, 6, 60), **RK(90, 12, 0, 8, TJK))), (2.45, z((.002, -.104, .114), (6, 12, 0), (10, 18, 0), TK_K(-.150, -.028, toleh=-22, jin=34), (.024, 0, .290, 4, 0, 0, 0), pd=(1, 0, -10), **LK_(8, 36, 6, 58), **RK(94, 14, 0, 8, TJK))),
         (2.90, z((0, -.050, .050), (2, 6, 0), (-2, 8, 0), TK_K(-.120, -.024, toleh=-22, jin=14), (.022, 0, .270, 6, 4, 0, 0), pd=(1, 10, -26), **LK_(8, 28, 8, 40, j=LS), **RK(40, 22, 6, 40))), (3.25, z((0, -.030, .014), (1, 6, 0), (-2, 4, 0), TK_K(-.060, toleh=-18, jin=4), (.018, .020, .130, 8, 4, 0, .1), pd=(.8, 14, -24), **LK_(6, 22, 8, 26, j=LS), **RK(8, 22, 8, 28))), (3.7, D0)]
    JL = terbang([(.40, (1.2, 2.6, -2.6)), (.66, (.70, 2.05, -1.35)), (.88, (.48, 1.62, -.25)), (1.02, (.30, 1.45, .50)), (1.22, (.05, 1.90, 1.05)), (1.42, (-.30, 2.16, 1.10)), (1.62, (-.26, 2.02, .86)), (1.80, (-.04, 1.50, .92)), (1.96, (.02, .98, 1.18)), (2.10, (.10, .90, 1.42)), (2.30, (.42, 1.25, 1.62)), (2.60, (.86, 2.00, 1.30)), (2.95, (.90, 2.55, .40)), (3.30, (.55, 3.0, -.8)), (3.62, (.1, 3.3, -2.2))], 3.4, 40, [(.44, 1.10, 30), (1.62, 2.08, 46), (2.70, 3.3, 2)]); tk = 1.95
    def el(t, W):
        if not .42 < t < 3.60: return None
        q = JL(t); w = float(sst(t, 1.80, 1.92) * (1 - sst(t, 2.02, 2.16))); q["s"] = 1.12 * float(sst(t, .42, .58) * (1 - sst(t, 3.40, 3.6))) + .001
        if w > 0: from gerak import campur_putar as cp; q["R"] = cp(q["R"], rx(-34), w); q["sapu"] = q["sapu"] * (1 - w); q["kepak"] = q["kepak"] * (1 - w) + 52 * w; q["kaki"] = w                          # cakar ke depan, sayap terangkat
        return q
    def ekor(t, W):
        for a, b in ((.86, 1.30), (1.68, 2.02)):
            if a < t < b: q = JL(t); u = (t - a) / (b - a); return q["p"], q["R"], A(1, 1, .55 + .6 * min(1, 2 * u)) * (min(1, 6 * u) if u < .7 else max(.01, (1 - u) / .3))
        return NOL
    def cakar_(t, W): u = (t - tk) / .46; return (A(.02, .95, 1.26), rz(-6), (.75 + .55 * min(1, 5 * u)) * (1 if u < .62 else max(.01, (1 - u) / .38))) if 0 <= u <= 1 else NOL
    klip("Sambaran_Elang", 3.7, Kurva(K, 3.7), efek_sendiri={**gerak_elang(el), "efek_ekor_angin": ekor, "efek_cakar": cakar_, "efek_kejut": cincin([(.86, .10, .70), (tk, 1.22, 1.05)], .6), **percik_sekali(lambda W: A(0, .98, 1.24), [(tk, tk + .9, 2.0), (tk + .06, tk + .9, 1.5)], jatuh=.5), **hujan(1.0, 3.3, .5)})
def pose_taka(k):
    """mantel bulu di bahu kiri mengikuti lengan sebagian"""
    W = pose_pedang(k); W["zirah_bahu_kiri"] = M4(campur_putar(W["bahu_kiri"][:3, :3], W["lengan_atas_kiri"][:3, :3], .55), W["zirah_bahu_kiri"][:3, 3]); return W
def gerak():
    from tokoh import UKURAN
    siap_pedang(); GR.pose = pose_taka; GT.KEPALA[0] = UKURAN["kepala"]; TK.PINDAH.update(("Cabut_Pisau", "Sarungkan")); TK.PANDANG.update(Sambaran_Elang=(.55, 1.45)); diam(); klip_siap("Jalan", "Lari", "Lompat"); GT.lari_biasa(38, 76, 22); cabut_t(); siaga_t(); tebas_t(); panggil(); sambaran(); sarungkan_t()
