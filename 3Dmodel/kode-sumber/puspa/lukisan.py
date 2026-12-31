# lukisan.py - lukisan kain Puspa: peoni, kamelia, kuncup, daun, bunga sakura
from lukis import *; import lukis
MERAH, DAUN, URAT = "#c4777a", "#a3b78d", "#66805f"
def lingkup(x, y, r, n=22, g=None): return [(x + math.cos(t) * r * (g(t) if g else 1), y + math.sin(t) * r * (g(t) if g else 1)) for t in np.linspace(0, TAU, n, endpoint=False)]
def kelopak(K, x, y, a, r, w, isi, tepi, tb=.0008):
    """satu kelopak bergelombang: pangkal di (x, y), arah a, panjang r, lebar w"""
    d, s = A(math.cos(a), math.sin(a)), A(-math.sin(a), math.cos(a)); c = A(x, y); j = lukis.rng.uniform(-.05, .05, 5); P = [c, c + d * r * .45 + s * w * .55, c + d * r * (.86 + j[0]) + s * w * .50, c + d * r * (1.00 + j[1]) + s * w * .20, c + d * r * (.93 + j[2]), c + d * r * (1.01 + j[3]) - s * w * .22, c + d * r * (.85 + j[4]) - s * w * .52, c + d * r * .45 - s * w * .55]
    K.bidang(P, isi, 1); K.garis(P + [P[0]], tb, tepi, .85); K.garis([c + d * r * .35, c + d * r * .75], [tb * .8, tb * .3], tepi, .35, False)
def peoni(K, x, y, r, putar=0.0, w=("#fbdcd3", "#f8cbc3", "#f3b3ae", "#ee9d9d"), tepi=MERAH, tb=.0008):
    K.bidang(lingkup(x, y, r * .92), w[1], 1)
    for k, (n, rr, lb, of) in enumerate(((9, 1.0, .74, 0), (8, .80, .66, .35), (7, .60, .56, .1), (6, .42, .44, .5))):
        for i in range(n): a = putar + of + TAU * i / n + lukis.rng.uniform(-.08, .08); kelopak(K, x + math.cos(a) * r * .04, y + math.sin(a) * r * .04, a, r * rr * lukis.rng.uniform(.94, 1.04), r * lb, w[min(k, 3)] if k else w[0], tepi, tb)
    K.bidang(lingkup(x, y, r * .17), "#e9b04e", 1); [K.bidang(lingkup(x + math.cos(a) * r * .15, y + math.sin(a) * r * .15, r * .035, 8), "#f6d98c", 1) for a in np.arange(9) * TAU / 9]
def kamelia(K, x, y, r, w="#dd6f6c", tepi="#a84a50"):
    K.bidang(lingkup(x, y, r * .8), w, 1); [kelopak(K, x, y, .3 + TAU * i / 6, r, r * .95, (w, "#e58a83")[i % 2], tepi, .0008) for i in range(6)]; K.bidang(lingkup(x, y, r * .27), "#f1c169", 1); K.garis(lingkup(x, y, r * .27) + [(x + r * .27, y)], .0006, "#b07a35", .8)
def daun(K, x, y, a, r, w=DAUN):
    d, s = A(math.cos(a), math.sin(a)), A(-math.sin(a), math.cos(a)); c = A(x, y); P = [c, c + d * r * .35 + s * r * .28, c + d * r * .72 + s * r * .20, c + d * r, c + d * r * .72 - s * r * .20, c + d * r * .35 - s * r * .28]; K.bidang(P, w, 1); K.garis(P + [P[0]], .0007, URAT, .8); K.garis([c, c + d * r * .9], [.0009, .0004], URAT, .8, False)
def ranting(K, P, kuncup=(), daun_=(), w="#7f9570"):
    K.garis(P, [.0016, .0014, .0010], w, .95)
    for x, y, a, r in daun_: daun(K, x, y, a, r)
    for x, y, a, r in kuncup: d = A(math.cos(a), math.sin(a)); K.bidang([(x, y), *(A(x, y) + d * r * .5 + A(-d[1], d[0]) * r * .42 * q for q in (1,)), tuple(A(x, y) + d * r), *(A(x, y) + d * r * .5 - A(-d[1], d[0]) * r * .42 * q for q in (1,))], "#f0a9a6", 1); K.garis([(x, y), A(x, y) + d * r * .5 + A(-d[1], d[0]) * r * .40, A(x, y) + d * r, A(x, y) + d * r * .5 - A(-d[1], d[0]) * r * .40, (x, y)], .0006, MERAH, .85); K.garis([(x, y), A(x, y) + d * r * .4], [.0030, .0004], "#8fa57c", .9, False)
def sakura(K, x, y, r, putar=0.0, w="#f2a4ab", tepi="#c9707e", inti="#fbe3c0", a=1.0):
    for i in range(5):
        b = putar + TAU * i / 5; d, s = A(math.cos(b), math.sin(b)), A(-math.sin(b), math.cos(b)); c = A(x, y); P = [c, c + d * r * .5 + s * r * .42, c + d * r * .92 + s * r * .30, c + d * r * .84, c + d * r * .92 - s * r * .30, c + d * r * .5 - s * r * .42]; K.bidang(P, w, a); K.garis(P + [P[0]], .0006, tepi, .75 * a)
    K.bidang(lingkup(x, y, r * .16), inti, a); [K.garis([(x, y), (x + math.cos(b) * r * .42, y + math.sin(b) * r * .42)], .0005, tepi, .8 * a, False) for b in putar + (np.arange(10) + .5) * TAU / 10]
def lengan_(K, s):
    """rangkaian bunga di lengan (s = sisi kanvas)"""
    X = lambda x: s * x; r0 = lambda a: a if s > 0 else math.pi - a
    ranting(K, [(X(.285), .940), (X(.258), .985), (X(.232), 1.020), (X(.214), 1.060)], [(X(.214), 1.060, r0(1.9), .016), (X(.236), 1.026, r0(1.0), .015), (X(.226), 1.042, r0(2.9), .013)], [(X(.262), .984, r0(.6), .030), (X(.246), 1.000, r0(2.9), .028)]); ranting(K, [(X(.262), .940), (X(.225), .925), (X(.204), .950), (X(.196), .975)], [(X(.196), .975, r0(1.7), .015), (X(.206), .950, r0(3.0), .013)], [(X(.226), .926, r0(2.2), .026)])
    ranting(K, [(X(.280), .930), (X(.262), .890), (X(.240), .862)], (), [(X(.262), .892, r0(-2.0), .026), (X(.246), .868, r0(-2.6), .024)])
    for x, y, a, r in ((.300, .918, .9, .034), (.316, .935, .2, .034), (.262, .930, 3.4, .030), (.292, .905, -1.2, .032), (.252, .905, -2.4, .028)): daun(K, X(x), y, r0(a), r)
    peoni(K, X(.292), .950, .0385, .3 * s); kamelia(K, X(.238), .888, .0205)
    K.bidang([(X(.30), .86), (X(.21), .74), (X(.17), .66), (X(.32), .64)], "#e9a9a4", .40, blur=.018); peoni(K, X(.240), .752, .030, .8, ("#f7cfc7", "#f3bbb4", "#efa5a1", "#e88f90")); ranting(K, [(X(.250), .776), (X(.262), .806), (X(.268), .826)], [(X(.268), .826, r0(1.5), .012)], [(X(.260), .802, r0(.4), .020)]); daun(K, X(.262), .735, r0(-.5), .024); daun(K, X(.222), .732, r0(-2.4), .022)
def haori_depan():
    K = Kanvas(-.42, .42, .58, 1.22, 2100); K.dasar([(1.22, "#fdf9f0"), (.90, "#fcf6ea"), (.74, "#fbeee2"), (.665, "#f5c9bd"), (.60, "#eda79f")])
    for s in (-1, 1):
        lipatan_gelap(K, [([(s * .150, 1.04), (s * .142, .94), (s * .150, .80)], .014), ([(s * .186, 1.02), (s * .182, .93), (s * .192, .83)], .012), ([(s * .172, .86), (s * .176, .76), (s * .186, .66)], .012), ([(s * .205, .99), (s * .214, .92), (s * .212, .85)], .010)], "#b9a196", .40, "#a0867e"); K.garis([(s * .176, 1.105), (s * .160, 1.040), (s * .140, .975)], .0010, "#8d7a74", .7)
        lengan_(K, s); r0 = lambda a, s=s: a if s > 0 else math.pi - a
        peoni(K, s * .178, 1.108, .026, .5, ("#fde4d6", "#fbd6c8", "#f8c5b6", "#f4b3a8"), "#d99a8e"); daun(K, s * .170, 1.082, r0(-1.8), .022, "#b7c5a2")
        ranting(K, [(s * .176, .715), (s * .160, .765), (s * .150, .800)], [(s * .150, .800, r0(1.8), .013)], [(s * .164, .752, r0(.7), .032), (s * .160, .768, r0(2.6), .026), (s * .176, .728, r0(.2), .030)]); peoni(K, s * .186, .672, .048, .2, ("#f3b2ab", "#ee9d99", "#e78a8a", "#df7a7d"), "#b4585f"); daun(K, s * .206, .636, r0(-.6), .026); sakura(K, s * .150, .640, .017, .4, "#f7c4bd", "#d58b88"); sakura(K, s * .226, .705, .013, .9, "#f7c4bd", "#d58b88")
    K.debu(500, -.24, .24, .60, .70, None, "#ffffff", (.0005, .0012), (.25, .6), 0); return K.beku()
def haori_samping():
    """sisi luar lengan dan sisi badan; x = z dunia"""
    K = Kanvas(-.24, .24, .58, 1.22, 1700); K.dasar([(1.22, "#fdf9f0"), (.90, "#fcf6ea"), (.74, "#fbeee2"), (.665, "#f5c9bd"), (.60, "#eda79f")])
    ranting(K, [(-.004, .960), (-.012, 1.000), (.004, 1.040)], [(.004, 1.040, 1.2, .015), (-.022, 1.022, 2.3, .013)], [(-.010, .995, .5, .028), (-.010, .990, 2.7, .026)]); ranting(K, [(.020, .930), (.036, .965), (.032, .990)], [(.032, .990, 1.6, .013)], [(.034, .955, .6, .020)]); daun(K, -.020, .900, -2.0, .030); daun(K, .016, .894, -1.0, .026); peoni(K, -.006, .932, .034, .4); kamelia(K, .036, .904, .015)
    for x in (-.12, .10): daun(K, x + .02, .680, -.7, .034); daun(K, x - .02, .684, 3.7, .034); ranting(K, [(x, .72), (x + .016, .77), (x + .010, .80)], [(x + .010, .80, 1.8, .013)], [(x + .014, .765, .4, .026)]); peoni(K, x, .706, .040, .3, ("#f8cfc7", "#f3b9b2", "#ee a3a0".replace(" ", ""), "#e58b8d"))
    return K.beku()
def haori_belakang():
    """seperti terlihat dari belakang; x = -X dunia"""
    K = Kanvas(-.42, .42, .58, 1.22, 2100); K.dasar([(1.22, "#fdf9f0"), (.88, "#fcf6ea"), (.76, "#fbeee2"), (.675, "#f4c5b9"), (.60, "#eeaca3")])
    for s in (-1, 1): lipatan_gelap(K, [([(s * .150, 1.05), (s * .140, .97), (s * .146, .88)], .014), ([(s * .188, 1.01), (s * .182, .92), (s * .194, .82)], .012), ([(s * .120, .86), (s * .140, .80), (s * .150, .74)], .012), ([(s * .070, .862), (s * .090, .83), (s * .096, .80)], .010), ([(s * .110, .975), (s * .070, .968), (s * .030, .972)], .009)], "#b9a196", .40, "#a0867e"); K.garis([(s * .176, 1.105), (s * .160, 1.040), (s * .140, .975)], .0010, "#8d7a74", .7); lengan_(K, s)
    K.garis([(0, 1.20), (0, .58)], .0010, "#a5938b", .8, False)
    daun(K, .026, 1.110, 2.6, .030); daun(K, .024, 1.076, 3.3, .028); daun(K, .036, 1.056, -1.7, .032); peoni(K, .052, 1.085, .031, .1); kamelia(K, .050, 1.030, .011, "#f1aba6", "#cf8485"); ranting(K, [(-.060, 1.018), (-.046, 1.040), (-.040, 1.056)], [(-.040, 1.056, 1.4, .013)], [(-.050, 1.034, 2.3, .022), (-.046, 1.030, .1, .026)]); peoni(K, -.068, .998, .027, .6); daun(K, -.062, .972, -1.4, .022)
    ranting(K, [(-.090, .745), (-.060, .790), (-.066, .815), (-.080, .822)], [(-.080, .822, 2.6, .014), (-.058, .800, .6, .015)], [(-.086, .752, .3, .040)]); ranting(K, [(-.080, .745), (-.040, .765), (-.030, .790), (-.024, .812)], [(-.024, .812, 1.2, .017), (-.034, .780, .3, .016)], []); ranting(K, [(-.090, .690), (-.055, .676), (-.030, .684)], [(-.030, .684, .5, .013), (-.046, .680, 1.4, .012)], []); daun(K, -.142, .690, 3.9, .034); daun(K, -.112, .668, -1.2, .034); peoni(K, -.120, .722, .044, .2)
    ranting(K, [(.080, .740), (.052, .745), (.044, .768)], [(.044, .768, 1.7, .014), (.052, .748, 2.6, .013)], []); kamelia(K, .084, .790, .021, "#ea8f8c", "#bd5b62"); ranting(K, [(.088, .770), (.092, .752)], (), [(.090, .764, .2, .018)]); daun(K, .060, .700, 3.6, .038); daun(K, .080, .684, -1.9, .036); daun(K, .150, .712, .2, .034); daun(K, .144, .694, -.7, .036); peoni(K, .108, .718, .050, .5); sakura(K, .02, .650, .016, .2, "#fad9d1", "#dfa19a"); sakura(K, .175, .650, .018, .8, "#fad9d1", "#dfa19a"); sakura(K, -.185, .648, .016, .5, "#fad9d1", "#dfa19a")
    K.debu(700, -.24, .24, .60, .70, None, "#ffffff", (.0005, .0012), (.25, .6), 0); return K.beku()
def kaus_kaki():
    """x = sudut * .055 (0 = depan, + = ke luar), y = tinggi"""
    K = Kanvas(-.18, .18, .32, .51, 2600); K.dasar([(.51, "#b9dbb0"), (.42, "#a6cd9f"), (.32, "#98c094")])
    for i in range(46): x, y = lukis.rng.uniform(-.17, .17), lukis.rng.uniform(.335, .478); a = lukis.rng.uniform(0, TAU); q = [(x, y)]; [q.append((q[-1][0] + math.cos(a + k * .9) * .010, q[-1][1] + math.sin(a + k * .9) * .010)) for k in range(4)]; K.garis(q, [.0002, .0010, .0010, .0002], "#e3efc9", .75)
    for y in (.4825, .4770): K.garis([(-.18, y), (0, y), (.18, y)], .0012, "#e59aa4", .9, False)
    for x, y, r, p in ((.040, .462, .0175, .3), (-.048, .452, .013, 1.0), (.046, .418, .012, .7), (-.010, .432, .0105, .2), (.030, .376, .015, 1.1), (-.040, .385, .014, .5), (.095, .440, .017, .1), (.110, .385, .014, .9), (-.100, .430, .016, .4), (-.110, .375, .013, 1.2), (.150, .466, .013, .6), (-.152, .470, .013, .2), (.158, .405, .014, 1.0), (-.004, .358, .010, .8)): sakura(K, x, y, r, p)
    return K.beku()
def sarung():
    """x = sudut keliling * .019, y = jarak dari titik genggam"""
    K = Kanvas(-.062, .062, .08, .80, 2000); K.dasar([(.80, "#f1eef7"), (.45, "#f8f6fb"), (.08, "#fbfafd")])
    for s in (-1, 1): ranting(K, [(s * .030, .44), (s * .026, .50), (s * .032, .55), (s * .028, .60)], [(s * .030, .44, -1.6, .013), (s * .034, .50, -.6 if s > 0 else -2.5, .011)], [(s * .027, .515, 2.4, .020), (s * .031, .545, .7, .020), (s * .029, .575, -2.4, .020)]); peoni(K, s * .030, .632, .0175, .4, tb=.0006); sakura(K, s * .034, .672, .010, .3); sakura(K, s * .026, .59, .008, .9)
    return K.beku()
def pelindung():
    """x = u, y = v pelat lengan (meter)"""
    K = Kanvas(-.05, .05, 0, .16, 3000); K.dasar([(.16, "#dccda2"), (0, "#e8dcb8")])
    for i in range(70): x, y = lukis.rng.uniform(-.05, .05), lukis.rng.uniform(0, .16); daun(K, x, y, lukis.rng.uniform(0, TAU), .010, "#b7c096")
    for i in range(24): x, y = lukis.rng.uniform(-.046, .046), lukis.rng.uniform(.004, .156); sakura(K, x, y, lukis.rng.uniform(.006, .011), lukis.rng.uniform(0, 1.2), ("#eda5a0", "#f6cfc2", "#e08a88")[i % 3], "#bb7470")
    return K.beku()
