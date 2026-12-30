# klip.py - gerakan siap pakai. Panggil klip_siap("Diam", "Jalan", ...) di gerak() tokoh, atau tiru polanya untuk gerakan baru.
from gerak import *; import gerak as GR
def Diam(lama=4.0):
    def diam(t):
        b = math.sin(TAU * t / 4); c = math.sin(TAU * t / 4 + 1.1); k = dict(D0); k["geser"] = (.004 * c, -.016 - .003 * b, 0); k["badan"] = (3 + 1.3 * b, -4 + 1.2 * c, .5 * c); k["kepala"] = (-1 - 1.1 * b, -2 + 2.5 * math.sin(TAU * t / 4 + .5), 0); k["kedip"] = kedipkan(t, (1.4, 3.3))
        for n, sd in SISI: k[f"lengan_{n}"] = (4 + 1.4 * b, 17 + 1.2 * b, 6); k[f"siku_{n}"] = 20 + 2.5 * b; k[f"jari_{n}"] = (.14 + .03 * c, .20 + .04 * c, .10)
        return k
    klip("Diam", lama, diam, True)
def ay_jalan(k, n, sd, w, u): k[f"lengan_{n}"] = (-20 * w + 3, 17, 8); k[f"siku_{n}"] = 20 + 16 * max(0, .5 - .5 * w); k[f"jari_{n}"] = (.2, .26, .15)
def ay_lari(k, n, sd, w, u): k[f"lengan_{n}"] = (-52 + 5 * w, 24, 0); k[f"siku_{n}"] = 12 + 4 * w; k[f"jari_{n}"] = (.10, .16, .05); k[f"tangan_{n}"] = (-10, 0, 0)
KEC = {}
def Jalan(): f, KEC["Jalan"] = langkah(1.0, .185, .60, .085, 14, 30, .011, .985, ay_jalan, 4); klip("Jalan", 1.0, f, True)
def Lari(): f, KEC["Lari"] = langkah(.56, .250, .38, .19, 4, 42, .026, .925, ay_lari, 34, 7); klip("Lari", .56, f, True)

KEPAL = (1.0, 1.02, 1.0)
def jaga(**x):                                                            # sikap tinju: dua kepalan menjaga dagu
    k = P(geser=(0, -.050, .005), pinggul=(4, -8, 0), badan=(9, -8, 0), kepala=(-6, 14, 0))
    k.update(lengan_kanan=(46, 20, 10), siku_kanan=112, tangan_kanan=(0, 0, 0), jari_kanan=KEPAL, lengan_kiri=(58, 16, 10), siku_kiri=96, tangan_kiri=(0, 0, 0), jari_kiri=KEPAL, tapak_kanan=(-.040, 0, -.120, -28, 0, 14, 0), tapak_kiri=(.030, 0, .105, 6, 0, 0, 0)); k.update(x); return k
def pukul_kanan(m=1.0): return jaga(geser=(.012, -.074, .085), pinggul=(5, 24, 0), badan=(11, 26, 0), kepala=(-10, -44, 0), lengan_kanan=(93, 44, 0), siku_kanan=4, puntir_kanan=42, tangan_kanan=(0, 30, 0), lengan_kiri=(40, 24, 10), siku_kiri=118, tapak_kanan=(-.030, 0, -.110, 8, 0, 34, 0), tapak_kiri=(.030, 0, .175, 8, 0, 0, 0))
def pukul_kiri(): return jaga(geser=(-.010, -.070, .105), pinggul=(5, -24, 0), badan=(11, -30, 0), kepala=(-10, 48, 0), lengan_kiri=(93, 48, 0), siku_kiri=4, puntir_kiri=42, tangan_kiri=(0, 30, 0), lengan_kanan=(40, 24, 10), siku_kanan=118, tapak_kanan=(-.040, 0, -.110, -24, 0, 22, 0), tapak_kiri=(.030, 0, .175, 4, 0, 0, 0))
def Pukul():
    K = [(0, D0), (.24, jaga(geser=(-.012, -.066, -.030), pinggul=(2, -22, 0), badan=(6, -24, 0), kepala=(-4, 38, 0), lengan_kanan=(24, 26, 10), siku_kanan=124)), (.36, pukul_kanan()), (.47, {**pukul_kanan(), "geser": (.012, -.078, .092)}), (.62, jaga(geser=(.006, -.066, .070), pinggul=(3, 20, 0), badan=(8, 20, 0), kepala=(-6, -30, 0), lengan_kiri=(28, 26, 10), siku_kiri=122, tapak_kiri=(.030, 0, .175, 8, 0, 0, 0))), (.75, pukul_kiri()), (.90, {**pukul_kiri(), "geser": (-.010, -.074, .112)}), (1.10, jaga(tapak_kiri=(.026, 0, .140, 6, 0, 0, 0))), (1.50, D0)]
    klip("Pukul", 1.5, Kurva(K, 1.5), efek_hantam=[(.33, .36, .52, "tangan_kanan"), (.72, .75, .92, "tangan_kiri")])

jk = dict(badan=(24, -2, 0), pinggul=(14, 2, 0), kepala=(-22, 0, 0))
def kaki2(dy, dz=(0, 0), jj=0, jr=0, gt=0, dx=.016): return dict(tapak_kanan=(-dx, dy, dz[0], -8, jr, jj, gt), tapak_kiri=(dx, dy, dz[1], 8, jr, jj, gt))
def lg(a, b, c, e, **x): return dict(lengan_kanan=(a, b, c), lengan_kiri=(a, b, c), siku_kanan=e, siku_kiri=e, **x)
TJ = .40
def Lompat():
    K = [(0, D0), (.30, P(geser=(0, -.190, -.030), **jk, **kaki2(0, (-.03, .03)), **lg(-48, 24, 0, 22))), (.42, P(geser=(0, -.010, .010), badan=(-2, 0, 0), pinggul=(2, 0, 0), kepala=(-8, 0, 0), **kaki2(0, (-.03, .03), 46), **lg(60, 34, 0, 30))), (.50, P(geser=(0, .13, .010), badan=(-6, 0, 0), pinggul=(-2, 0, 0), kepala=(-6, 0, 0), **kaki2(.125, (-.05, .00), 40, 0, .5), **lg(140, 30, 0, 22, jari_kanan=(0, .05, 0), jari_kiri=(0, .05, 0)))),
         (.70, P(geser=(0, TJ, 0), badan=(10, 0, 0), pinggul=(6, 0, 0), kepala=(-6, 0, 0), tapak_kanan=(-.02, TJ + .20, .02, -6, 0, 0, 1), tapak_kiri=(.02, TJ + .10, -.10, 6, 0, 0, 1), lutut_kanan=14, lutut_kiri=12, **lg(112, 52, 0, 34))), (.90, P(geser=(0, .13, 0), badan=(6, 0, 0), pinggul=(2, 0, 0), kepala=(4, 0, 0), **kaki2(.125, (-.02, .03), 18, 0, .2), **lg(80, 62, 0, 26))), (.985, P(geser=(0, -.055, 0), badan=(14, 0, 0), pinggul=(6, 0, 0), kepala=(-6, 0, 0), **kaki2(0, (-.035, .04), 0), **lg(52, 48, 0, 30))), (1.10, P(geser=(0, -.170, -.015), **jk, **kaki2(0, (-.035, .04)), **lg(30, 38, 0, 34))), (1.55, D0)]
    klip("Lompat", 1.55, Kurva(K, 1.55))

CAKAR = (.30, .34, .30)
def cakar(k, a, b, e, c=0): k.update(lengan_kanan=(a, b, c), lengan_kiri=(a, b, c), siku_kanan=e, siku_kiri=e, puntir_kanan=30, puntir_kiri=30, tangan_kanan=(-14, 10, 0), tangan_kiri=(-14, 10, 0), jari_kanan=CAKAR, jari_kiri=CAKAR); return k
tb = dict(tapak_kanan=(-.045, 0, -.130, -22, 0, 0, 0), tapak_kiri=(.030, 0, .080, 6, 0, 0, 0)); tm = dict(tapak_kanan=(-.045, 0, -.140, -12, 0, 32, 0), tapak_kiri=(.030, 0, .220, 6, 0, 0, 0))
g1 = cakar(P(geser=(0, -.085, -.065), pinggul=(-4, -4, 0), badan=(-10, -4, 0), kepala=(-14, 6, 0), rahang=16, **tb), 30, 56, 92); g2 = cakar(P(geser=(0, -.115, .165), pinggul=(16, 0, 0), badan=(26, 0, 0), kepala=(-42, 0, 0), rahang=38, **tm), 66, 44, 52); g3 = cakar(P(geser=(0, -.125, .190), pinggul=(18, 0, 0), badan=(30, 0, 0), kepala=(-36, 0, 0), rahang=0, **tm), 72, 22, 64)
def Gigit():
    K = [(0, D0), (.28, g1), (.36, {**g1, "rahang": 26, "badan": (-12, -4, 0)}), (.50, g2), (.575, g3), (.66, {**g3, "kepala": (-38, 12, 7)}), (.75, {**g3, "kepala": (-38, -12, -7)}), (.84, {**g3, "kepala": (-37, 7, 4)}), (.98, cakar(P(geser=(0, -.090, .080), pinggul=(4, 0, 0), badan=(4, 0, 0), kepala=(-12, 0, 0), rahang=12, tapak_kanan=(-.045, 0, -.140, -18, 0, 10, 0), tapak_kiri=(.030, 0, .180, 6, 0, 0, 0)), 40, 46, 70)), (1.45, D0)]
    klip("Gigit", 1.45, Kurva(K, 1.45), taring=(.34, .50, .575, .86))

def Tendang():
    TT = 1.60; dk, dl = D0["tapak_kanan"], D0["tapak_kiri"]                      # tendangan melingkar kaki kanan
    jt = Jalur(TT,
        geser=[(0, D0["geser"]), (.17, (.016, -.066, -.020)), (.31, (.060, -.040, .050)), (.42, (.054, .008, .108)), (.53, (.032, .060, .146)), (.63, (.030, .056, .150)), (.80, (.050, -.004, .100)), (.98, (.030, -.050, .040)), (1.10, (.012, -.064, .012)), (1.30, (.004, -.040, .004)), (TT, D0["geser"])],
        pinggul=[(0, D0["pinggul"]), (.17, (5, -16, 0)), (.29, (5, 2, -2)), (.40, (0, 38, -12)), (.51, (-4, 78, -27)), (.62, (-4, 88, -30)), (.76, (0, 64, -16)), (.92, (4, 24, -4)), (1.08, (6, 4, 0)), (TT, D0["pinggul"])],
        badan=[(0, D0["badan"]), (.18, (9, -16, 0)), (.33, (8, -20, 2)), (.45, (3, -30, 1)), (.56, (0, -32, 0)), (.66, (1, -22, 1)), (.84, (8, 4, 3)), (1.06, (13, 4, 0)), (1.28, (6, -2, 0)), (TT, D0["badan"])],
        pandang=[(0, (0, 0, 0)), (.16, (.9, 0, 4)), (.60, (1, 0, 2)), (1.05, (.9, 0, 4)), (TT, (0, 0, 0))],
        ayun_kanan=[(0, (6, -14, 0, 30, 0)), (.24, (8, -20, 0, 50, 0)), (.33, (26, 22, 18, 96, .75)), (.41, (56, 46, 26, 122, 1)), (.47, (70, 34, 16, 98, 1)), (.535, (79, 16, 4, 8, 1)), (.60, (81, 13, 2, 5, 1)), (.70, (76, 28, 12, 74, 1)), (.80, (50, 40, 16, 104, 1)), (.91, (20, 28, 8, 82, .8)), (1.02, (8, 6, 0, 40, 0)), (TT, (6, -14, 0, 30, 0))],
        tapak_kanan=[(0, dk), (.12, (dk[0], 0, dk[2], -18, 0, 10, 0)), (.27, (dk[0], .004, dk[2] + .010, -6, 0, 50, .1)), (.40, (dk[0], .05, dk[2] + .06, 0, 0, 40, 1)), (.88, (dk[0], .06, dk[2] + .06, -4, 0, 12, .7)), (.96, (dk[0], .030, dk[2] + .02, -8, 0, 12, .3)), (1.04, (dk[0], .002, dk[2], -12, 0, 8, 0)), (1.12, (dk[0], 0, dk[2], -16, 0, 0, 0)), (TT, dk)],
        toleh_tumpu=[(0, (dl[3], 0)), (.24, (14, 0)), (.36, (34, 8)), (.44, (64, 17)), (.54, (98, 22)), (.63, (102, 18)), (.78, (72, 12)), (.94, (28, 5)), (1.08, (10, 0)), (TT, (dl[3], 0))],
        lutut_kiri=[(0, 10), (.5, 2), (.7, 2), (1.1, 12), (TT, 10)],
        lengan_kiri=[(0, D0["lengan_kiri"]), (.18, (56, 14, 12)), (.42, (52, 16, 16)), (.56, (50, 20, 18)), (.80, (54, 16, 14)), (1.08, (52, 14, 12)), (TT, D0["lengan_kiri"])], siku_kiri=[(0, 20), (.18, 104), (.54, 118), (.80, 108), (1.10, 100), (TT, 20)],
        lengan_kanan=[(0, D0["lengan_kanan"]), (.18, (46, 18, 10)), (.32, (34, 24, 6)), (.44, (0, 26, 0)), (.55, (-44, 20, 0)), (.64, (-50, 18, 0)), (.84, (2, 26, 4)), (1.06, (44, 20, 10)), (TT, D0["lengan_kanan"])], siku_kanan=[(0, 20), (.18, 108), (.34, 92), (.48, 48), (.58, 26), (.68, 30), (.86, 74), (1.08, 102), (TT, 20)],
        jari_kanan=[(0, D0["jari_kanan"]), (.18, (1, 1, 1)), (1.12, (1, 1, 1)), (TT, D0["jari_kanan"])], jari_kiri=[(0, D0["jari_kiri"]), (.18, (1, 1, 1)), (1.12, (1, 1, 1)), (TT, D0["jari_kiri"])])
    def tendang(t): k = jt(t); tl = k.pop("toleh_tumpu"); k["tapak_kiri"] = poros("kiri", tl[0], tl[1]); return k
    klip("Tendang", TT, tendang, tebasan=(.44, .56, .76))

SEGEL = (0.0, 1.0, .75); kd = dict(tapak_kanan=(-.075, 0, -.050, -22, 0, 0, 0), tapak_kiri=(.075, 0, .050, 22, 0, 0, 0))
def segel(**x): return P(**{**dict(geser=(0, -.050, 0), pinggul=(2, 0, 0), badan=(6, 0, 0), kepala=(10, 0, 0), lengan_kanan=(48, -4, 23), siku_kanan=108, lengan_kiri=(48, -4, 23), siku_kiri=108, tangan_kanan=(8, 0, 0), tangan_kiri=(8, 0, 0), jari_kanan=SEGEL, jari_kiri=SEGEL, **kd), **x})
def tolak(**x): return P(**{**dict(geser=(0, -.115, .085), pinggul=(8, 0, 0), badan=(14, 0, 0), kepala=(-18, 0, 0), lengan_kanan=(106, -3, 0), siku_kanan=8, lengan_kiri=(106, -3, 0), siku_kiri=8, puntir_kanan=50, puntir_kiri=50, tangan_kanan=(-26, 34, 0), tangan_kiri=(-26, 34, 0), jari_kanan=(.05, .08, 0), jari_kiri=(.05, .08, 0), tapak_kanan=(-.060, 0, -.170, -24, 0, 18, 0), tapak_kiri=(.050, 0, .185, 10, 0, 0, 0)), **x})
buka = P(geser=(0, -.070, -.010), pinggul=(-2, 0, 0), badan=(-6, 0, 0), kepala=(-4, 0, 0), lengan_kanan=(28, 96, 0), siku_kanan=26, lengan_kiri=(28, 96, 0), siku_kiri=26, puntir_kanan=-20, puntir_kiri=-20, tangan_kanan=(-10, 0, 0), tangan_kiri=(-10, 0, 0), jari_kanan=(.08, .1, 0), jari_kiri=(.08, .1, 0), **kd)
tarik = P(geser=(0, -.125, -.060), pinggul=(0, -10, 0), badan=(4, -12, 0), kepala=(-6, 20, 0), lengan_kanan=(18, 20, 20), siku_kanan=96, lengan_kiri=(40, 4, 40), siku_kiri=92, puntir_kanan=20, puntir_kiri=20, tangan_kanan=(-8, 0, 0), tangan_kiri=(-8, 0, 0), jari_kanan=(.2, .25, .1), jari_kiri=(.2, .25, .1), tapak_kanan=(-.060, 0, -.150, -26, 0, 0, 0), tapak_kiri=(.050, 0, .110, 12, 0, 0, 0))
def Jurus():
    S = lambda **x: satukan(segel(**x), .020)
    K = [(0, D0), (.36, S()), (.90, S(geser=(0, -.062, 0), kepala=(13, 0, 0))), (1.18, buka), (1.32, {**buka, "geser": (0, -.066, -.012)}), (1.56, tarik), (1.68, {**tarik, "geser": (0, -.132, -.070)}), (1.80, tolak()), (1.90, tolak(geser=(0, -.120, .092))), (2.02, tolak(geser=(0, -.114, .082))), (2.14, tolak(geser=(0, -.120, .090))), (2.26, tolak(geser=(0, -.114, .083))), (2.38, tolak(geser=(0, -.119, .088))), (2.62, tolak(geser=(0, -.112, .080))), (3.30, D0)]
    kj = Kurva(K, 3.3)
    def jurus(t): k = kj(t); k["kedip"] = float(sst(t, .36, .46) * (1 - sst(t, 1.00, 1.08))); return k
    klip("Jurus", 3.3, jurus, jurus=True)

# ---------------------------------------------------------------- gerakan tambahan
def Siaga():
    """kuda-kuda bertarung, berulang"""
    a = jaga(); b = jaga(geser=(0, -.062, .009), badan=(11, -9, 0), lengan_kanan=(43, 20, 10), lengan_kiri=(55, 16, 10)); f = Kurva([(0, a), (.55, b), (1.1, a), (1.65, b), (2.2, a)], 2.2); klip("Siaga", 2.2, f, True)
def Melambai(tangan=None):
    """siku tetap di bawah bahu, telapak terbuka menghadap depan, lengan bawah berayun; pakai tangan yang kosong"""
    n = tangan or ("kiri" if "kanan" in TK.GENGGAM else "kanan")
    if n in TK.GENGGAM: print("Melambai dilewati: kedua tangan memegang alat"); return
    f0 = Kurva([(0, {**D0}), (.42, {**D0, f"lengan_{n}": (18, 40, -78), f"siku_{n}": 118, f"puntir_{n}": -4, f"jari_{n}": (0, .04, 0), "kepala": (-2, 0, 4 if n == "kiri" else -4)}), *[(t, {**D0, f"lengan_{n}": (18, 40 + 3 * s, -78), f"siku_{n}": 118 - 20 * s, f"puntir_{n}": -4, f"jari_{n}": (0, .04, 0), "kepala": (-2, 0, 4 if n == "kiri" else -4)}) for t, s in ((.62, 1), (.86, -1), (1.10, 1), (1.34, -1), (1.55, .3))], (2.1, D0)], 2.1); klip("Melambai", 2.1, f0)
def tukar(p):
    """pose dicermin untuk lengan: gerakan tangan kanan menjadi tangan kiri dan sebaliknya"""
    q = dict(p)
    for x in ("lengan", "siku", "puntir", "tangan", "jari"): q[f"{x}_kanan"], q[f"{x}_kiri"] = p[f"{x}_kiri"], p[f"{x}_kanan"]
    return q
def Bicara(lama=3.0):
    """berbicara sambil menggerakkan tangan, berulang"""
    a = P(kepala=(-2, 3, 1), lengan_kanan=(26, 14, 4), siku_kanan=62, jari_kanan=(.10, .16, .05)); b = P(kepala=(2, -4, -2), badan=(4, -1, 0), lengan_kanan=(34, 20, 0), siku_kanan=74, jari_kanan=(.04, .10, 0), lengan_kiri=(18, 16, 4), siku_kiri=48)
    if "kanan" in TK.GENGGAM: a, b = tukar(a), tukar(b)                    # tangan yang memegang alat tetap tenang
    f0 = Kurva([(0, a), (.8, b), (1.5, a), (2.2, {**b, "kepala": (-1, 5, 2)}), (lama, a)], lama)
    def f(t): k = f0(t); q = TAU * t / lama; k["rahang"] = max(0, 13 + 12 * math.sin(9 * q) + 6 * math.sin(14 * q + 1) - 6 * math.cos(4 * q)) * .8; k["kedip"] = kedipkan(t, (1.1, 2.5)); return k
    klip("Bicara", lama, f, True)
def Kena():
    """terkena serangan"""
    a = jaga(geser=(0, -.060, -.060), pinggul=(-6, 10, 0), badan=(-16, 16, 6), kepala=(-14, 18, 8), rahang=16, kedip=1, lengan_kanan=(20, 40, 0), siku_kanan=50, lengan_kiri=(24, 38, 0), siku_kiri=46, jari_kanan=(.4, .5, .3), jari_kiri=(.4, .5, .3), tapak_kanan=(-.040, 0, -.170, -28, 0, 0, 0)); klip("Kena", .9, Kurva([(0, D0), (.10, a), (.24, {**a, "geser": (0, -.075, -.075)}), (.55, jaga(tapak_kanan=(-.040, 0, -.150, -28, 0, 6, 0))), (.9, D0)], .9))
def Tebas(ujung=.62, pangkal=.30, miring=55):
    """tebasan pedang menyilang dari kanan atas ke kiri bawah; pinggul memimpin, lengan menyusul, pergelangan tetap lurus"""
    a = P(geser=(-.014, -.062, -.030), pinggul=(2, -26, 0), badan=(2, -28, -3), pandang=(.9, 0, 3), lengan_kanan=(142, 34, 0), siku_kanan=72, lengan_kiri=(58, 10, 14), siku_kiri=58, jari_kiri=(.30, .36, .2), tapak_kanan=(-.040, 0, -.130, -30, 0, 0, 0), tapak_kiri=(.030, .004, .060, 6, 4, 0, 0))
    b = P(geser=(.004, -.088, .060), pinggul=(6, 8, 0), badan=(12, 4, 0), pandang=(.9, 0, 4), lengan_kanan=(98, 6, 0), siku_kanan=26, lengan_kiri=(24, 30, 6), siku_kiri=50, jari_kiri=(.30, .36, .2), tapak_kanan=(-.040, 0, -.130, -16, 0, 14, 0), tapak_kiri=(.034, 0, .180, 8, 0, 0, 0))
    c = P(geser=(.010, -.112, .098), pinggul=(9, 28, 0), badan=(20, 26, 4), pandang=(.9, 0, 6), lengan_kanan=(54, -22, 0), siku_kanan=12, lengan_kiri=(-14, 34, 0), siku_kiri=44, jari_kiri=(.30, .36, .2), tapak_kanan=(-.034, 0, -.125, 0, 0, 30, 0), tapak_kiri=(.034, 0, .190, 8, 0, 0, 0))
    K = [(0, D0), (.24, a), (.34, {**a, "geser": (-.018, -.068, -.036), "badan": (0, -31, -3)}), (.43, b), (.51, c), (.66, {**c, "geser": (.010, -.116, .102), "lengan_kanan": (40, -30, 0), "siku_kanan": 22}), (.98, P(geser=(0, -.060, .040), pinggul=(4, 6, 0), badan=(8, 4, 0), lengan_kanan=(38, 10, 4), siku_kanan=48, lengan_kiri=(16, 22, 6), siku_kiri=40, tapak_kanan=(-.030, 0, -.090, -14, 0, 6, 0), tapak_kiri=(.026, 0, .120, 8, 0, 0, 0))), (1.4, D0)]
    klip("Tebas", 1.4, Kurva(K, 1.4), jejak=dict(tangan="kanan", ujung=ujung, pangkal=pangkal, miring=miring, t0=.36, t1=.56))
SIAP = dict(Tebas=Tebas, Diam=Diam, Jalan=Jalan, Lari=Lari, Pukul=Pukul, Tendang=Tendang, Lompat=Lompat, Gigit=Gigit, Jurus=Jurus, Siaga=Siaga, Melambai=Melambai, Bicara=Bicara, Kena=Kena)
def klip_siap(*nama): [SIAP[n]() for n in (nama or [k for k in SIAP if k != "Tebas"])]
