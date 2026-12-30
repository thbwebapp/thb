# lukisan.py - lukisan kain Narumi: petir, ombak emas, awan, obi, pita, zirah
from lukis import *; import lukis
EMAS, EMAS2 = "#c9a566", "#8f6f3c"
def petir_garis(K, a, b, r=.0030, goyang=.18, n=5, cabang=2, w="#ffe3ff", halo="#d88cf5", pj=.9, s=0):
    """kilat bercabang dari a ke b: pendar lebar + inti terang"""
    P = [A(*a), A(*b)]
    for i in range(n):
        Q = [P[0]]
        for p, q in zip(P[:-1], P[1:]): d = q - p; t = A(-d[1], d[0]); Q += [(p + q) / 2 + t * lukis.rng.uniform(-goyang, goyang) * (1.15 if i < 2 else .9), q]
        P = Q
    P = np.array(P); K.garis(P, [r * 3, r * 7, r * 3], halo, .30, False, blur=r * 2.2, pijar=.55 * pj); K.garis(P, [r * .5, r * 1.7, r * .3], halo, .75, False, pijar=.7 * pj); K.garis(P, [r * .3, r * .8, r * .1], w, 1, False, pijar=pj)
    for c in range(cabang):
        i = int(len(P) * lukis.rng.uniform(.25, .75)); d = nrm(P[min(len(P) - 1, i + 6)] - P[i - 1]); an = lukis.rng.choice([-1, 1]) * lukis.rng.uniform(.5, 1.0); d2 = A(d[0] * math.cos(an) - d[1] * math.sin(an), d[0] * math.sin(an) + d[1] * math.cos(an)); L_ = np.linalg.norm(A(*b) - A(*a)) * lukis.rng.uniform(.18, .34); petir_garis(K, P[i], P[i] + d2 * L_, r * .6, goyang, max(3, n - 1), 0, w, halo, pj * .8)
def pita_ombak(K, P, lebar, isi="#b8a4a0", a=.62, tepi=EMAS, rt=.0018):
    """sapuan ombak berisi warna pudar dengan garis tepi emas"""
    P = lengkung(np.array([[*p, 0] for p in P], float), 70)[:, :2]; L = np.interp(np.linspace(0, 1, 70), np.linspace(0, 1, len(lebar)), lebar); t = np.gradient(P, axis=0); t /= np.maximum(np.linalg.norm(t, axis=1, keepdims=True), 1e-9); nn = np.stack([-t[:, 1], t[:, 0]], 1); K.garis(P, L, isi, a, False)
    for s in (-1, 1): K.garis(P + nn * (L * .5)[:, None] * s, [rt * .4, rt, rt, rt * .3], tepi, .95, False)
def ombak(K, x, y, s=1.0, c=1):
    """gulungan ombak: pusat gulungan (x, y), ekor mengalir ke bawah; c = arah gulung (+1 kanan)"""
    f = lambda L: [(x + c * p * s, y + q * s) for p, q in L]; g = [(.012 * math.cos(t) * (1 + t * .28), .012 * math.sin(t) * (1 + t * .28)) for t in np.linspace(.4, 5.6, 14)]
    pita_ombak(K, f([(.010, .078), (-.020, .060), (-.044, .024), (-.040, -.014), (-.014, -.034), (.018, -.022), (.022, .006), (.004, .016)]), [.004 * s, .018 * s, .026 * s, .024 * s, .019 * s, .012 * s, .008 * s, .002 * s])
    pita_ombak(K, f([(.022, -.026), (-.010, -.066), (-.054, -.092), (-.078, -.128), (-.060, -.166), (-.020, -.176)]), [.003 * s, .015 * s, .017 * s, .014 * s, .009 * s, .002 * s])
    for d in (.0, .022, .044): K.garis(f([(.034 + d * .5, -.030 - d * .3), (.006 + d, -.080), (-.030 + d, -.118), (-.036 + d, -.156), (.000 + d, -.182 + d * .3)]), [.0006, .0030 * s, .0034 * s, .0024 * s, .0004], EMAS, .85)
def awan(K, x, y, s=1.0, w=EMAS, a=.75):
    for cx, cy, r in ((0, 0, .030), (.036, .012, .036), (.080, .004, .028), (.022, -.020, .026), (.060, -.022, .024)):
        for k in (1.0, .62): K.garis([(x + (cx + r * k * math.cos(t)) * s, y + (cy + r * k * math.sin(t)) * s) for t in np.linspace(-.35, 3.5, 16)], [.0004, .0018 * s, .0018 * s, .0004], w, a, False)
def lengan():
    """lengan panjang (x = |x| tubuh baku): putih di bahu, ungu tua di ujung"""
    K = Kanvas(0, .46, .38, 1.22, 1900); K.dasar([(1.20, "#f6f3fa"), (.98, "#ece6f6"), (.86, "#bfa6de"), (.76, "#8a6ac0"), (.64, "#5d449a"), (.50, "#4a3787"), (.40, "#432f7c")]); K.bidang([(.10, .92), (.30, 1.00), (.42, .90), (.42, .80), (.16, .84)], "#a98ad4", .30, blur=.03)
    K.debu(900, .14, .44, .40, .86, lambda x, y: float(sst(-y, -.84, -.60)), "#d9c8ff", (.0004, .0011), (.3, .9)); K.debu(420, .14, .44, .40, .70, None, "#e6cf9a", (.0004, .0010), (.3, .8))
    ombak(K, .312, .640, 1.12, -1); ombak(K, .215, .560, .7, 1)
    for a_, b_, r in (((.225, 1.000), (.320, .760), .0036), ((.355, .900), (.250, .700), .0030), ((.290, .840), (.375, .690), .0024)): petir_garis(K, a_, b_, r, cabang=3)
    for x, y in ((.33, .52), (.27, .47), (.235, .66), (.36, .585)): K.kunang(x, y, .0065, w="#ffffff")
    for P, r in (([(.150, 1.10), (.190, 1.00), (.200, .90)], .010), ([(.24, 1.05), (.27, .97), (.29, .91)], .008), ([(.205, .86), (.215, .74), (.225, .62)], .009), ([(.255, .80), (.262, .68)], .007)): K.garis(P, [0, r, r * .8, 0], "#5a4490", .22, blur=.0009); K.garis(P, [0, .0010, .0008, 0], "#3a2c6e", .45)
    return K.beku()
def gantung():
    K = Kanvas(.10, .36, .38, 1.10, 1900); K.dasar([(1.08, "#8f74c6"), (.90, "#7a5db6"), (.70, "#5a4298"), (.40, "#42307c")]); K.debu(700, .10, .36, .40, .86, None, "#d9c8ff", (.0004, .0011), (.3, .9)); ombak(K, .245, .610, 1.0, -1); petir_garis(K, (.205, .92), (.245, .66), .0030, cabang=3)
    for x, y in ((.27, .50), (.22, .56), (.24, .74)): K.kunang(x, y, .0065, w="#ffffff")
    for P in ([(.165, 1.0), (.175, .85), (.185, .65)], [(.205, 1.0), (.225, .84), (.250, .70)]): K.garis(P, [0, .007, .006, 0], "#33246a", .35, blur=.0009); K.garis(P, [0, .0010, .0008, 0], "#2c2060", .5)
    return K.beku()
def rok_luar():
    """x = |sudut| * .25 m; 0 = depan"""
    K = Kanvas(0, .80, .08, .92, 1500); K.dasar([(.90, "#2f2c62"), (.62, "#383470"), (.40, "#453a7c"), (.24, "#5a4684"), (.10, "#6a4c86")]); K.bidang([(.10, .40), (.36, .46), (.46, .30), (.44, .08), (.10, .08)], "#553f97", .55, blur=.03)
    awan(K, .205, .440, 1.05); awan(K, .300, .405, .8); ombak(K, .335, .330, 1.25, 1); ombak(K, .250, .245, .75, -1); K.debu(260, .18, .46, .10, .46, None, "#d9c8ff", (.0004, .0011), (.3, .8))
    for P in ([(.47, .40), (.40, .26), (.30, .17), (.24, .10)], [(.48, .33), (.42, .20), (.36, .12)]): pita_ombak(K, P, [.002, .014, .012, .002], a=.5)
    return K.beku()
def kimono_depan():
    """bawahan depan, koordinat x tubuh (kiri tokoh +), tinggi y"""
    K = Kanvas(-.26, .26, .44, .90, 2300); K.dasar([(.90, "#5b4596"), (.70, "#4d3a8a"), (.52, "#54418f"), (.45, "#7d6ab0")]); K.bidang([(.06, .50), (.12, .54), (.20, .60), (.26, .62), (.26, .44), (.05, .44)], "#a596d0", .8, blur=.004); awan(K, .075, .565, .9); awan(K, .125, .610, .75); K.garis([(.055, .485), (.10, .525), (.15, .545), (.20, .60)], [.0005, .0026, .0026, .0005], EMAS, .9)
    K.bidang([(-.26, .90), (-.040, .90), (-.062, .44), (-.26, .44)], "#e9e3f5", 1, False); K.bidang([(-.26, .80), (-.13, .80), (-.14, .44), (-.26, .44)], "#c9b9e6", .7, blur=.012)
    for i in range(12): y = .80 - i * .032; K.garis([(-.16, y), (-.12, y - .018), (-.08, y)], [0, .0011, 0], "#b7a4dc", .7, False); K.garis([(-.15, y - .008), (-.12, y - .022), (-.09, y - .008)], [0, .0008, 0], "#b7a4dc", .6, False)
    return K.beku()
def obi_kain():
    K = Kanvas(-.14, .14, .81, .985, 2600); K.dasar([(.98, "#2b2f5e"), (.90, "#262a56"), (.82, "#22264e")]); C = "#a79a86"
    for cx, cy in ((-.045, .938), (.045, .938), (-.095, .846), (0, .846), (.095, .846), (-.135, .938), (.135, .938)):
        for k in (1.0, .68, .38): K.garis([(cx - .036 * k, cy), (cx, cy + .018 * k), (cx + .036 * k, cy), (cx, cy - .018 * k), (cx - .036 * k, cy)], .0015, C, .85, True)
        K.c[0].drawCircle(cx, cy, .0035, K.cat("#c9b68e"))
    for y in (.965, .912, .872, .822): K.garis([(x, y + .003 * math.sin(x * 90)) for x in np.linspace(-.14, .14, 40)], .0010, C, .55, False)
    return K.beku()
def pita_kain():
    K = Kanvas(-.19, .19, .74, 1.0, 2400); K.dasar([(1, "#2d3164"), (.76, "#232750")])
    for sd in (-1, 1):
        ombak(K, sd * .115, .930, .62, sd); ombak(K, sd * .070, .900, .42, -sd)
        for r in (.018, .028, .038): K.garis([(sd * .150 + r * math.cos(t), .865 + r * .7 * math.sin(t)) for t in np.linspace(.2, 3.0, 12)], [.0004, .0018, .0004], EMAS, .85, False)
        lipatan_gelap(K, [([(sd * .03, .945), (sd * .07, .955), (sd * .11, .945)], .008), ([(sd * .03, .905), (sd * .075, .89), (sd * .12, .86)], .008)], "#11132e", .5, "#0b0c20")
    return K.beku()
def kulit_bahu():
    K = Kanvas(-.02, .24, .98, 1.20, 2600); K.dasar([(1.2, "#fbe7e0"), (1.0, "#fae3dc")]); K.bidang([(.06, 1.09), (.12, 1.15), (.19, 1.13), (.19, 1.05), (.10, 1.05)], "#f7b9df", .60, blur=.012, pijar=.10)
    for a_, b_ in (((.060, 1.115), (.150, 1.100)), ((.095, 1.150), (.115, 1.060)), ((.120, 1.105), (.175, 1.140))): petir_garis(K, a_, b_, .0017, .16, 4, 1, "#ffffff", "#f3a4ee", .6)
    return K.beku()
