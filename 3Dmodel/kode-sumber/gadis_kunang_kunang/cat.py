# cat.py - melukis tekstur: haori, kimono, obi, pita, topeng, wajah, rambut
from dasar import *; import skia
rgb = lambda h: A(*[int(h.lstrip('#')[i:i + 2], 16) / 255 for i in (0, 2, 4)])
def lerp(a, b, t): t = np.asarray(t)[..., None]; return a * (1 - t) + b * t
def ramp(t, st):
    x = [s[0] for s in st]; c = np.array([rgb(s[1]) for s in st]); return np.stack([np.interp(t, x, c[:, i]) for i in range(3)], -1)
rng = np.random.default_rng(11)
class Kanvas:
    """kanvas gambar dalam meter (y ke atas) dengan lapisan warna dan lapisan pijar"""
    def __init__(s, x0, x1, y0, y1, ppm):
        s.x0, s.x1, s.y0, s.y1, s.ppm = x0, x1, y0, y1, ppm; s.w, s.h = int((x1 - x0) * ppm), int((y1 - y0) * ppm); s.S = [skia.Surface(s.w, s.h) for _ in (0, 1)]; s.c = [q.getCanvas() for q in s.S]; s.c[1].clear(skia.ColorBLACK)
        for c in s.c: c.scale(ppm, -ppm); c.translate(-x0, -y1)
    def cat(s, w, a=1.0, r=None, blur=0): r_ = rgb(w); p = skia.Paint(AntiAlias=True, Color4f=skia.Color4f(*r_, a)); r and p.setStyle(skia.Paint.kStroke_Style); r and p.setStrokeWidth(r); p.setStrokeCap(skia.Paint.kRound_Cap); p.setStrokeJoin(skia.Paint.kRound_Join); blur and p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur)); return p
    def dasar(s, stops):                                                  # gradasi tegak [(y, warna)]
        st = sorted(stops); p = skia.Paint(Shader=skia.GradientShader.MakeLinear([skia.Point(0, st[0][0]), skia.Point(0, st[-1][0])], [skia.Color4f(*rgb(c), 1).toColor() for _, c in st], [(y - st[0][0]) / (st[-1][0] - st[0][0]) for y, _ in st])); s.c[0].drawPaint(p)
    def jalur(s, P, tutup=False): q = skia.Path(); q.moveTo(*map(float, P[0])); [q.lineTo(*map(float, p)) for p in P[1:]]; tutup and q.close(); return q
    def garis(s, P, r, w, a=1.0, halus=True, n=40, blur=0, pijar=0.0):    # garis meruncing: r = tebal penuh (angka / daftar)
        P = np.array([[*p, 0] for p in P], float); P = lengkung(P, n)[:, :2] if halus else P[:, :2]; m = len(P); r = np.full(m, r) if np.isscalar(r) else np.interp(np.linspace(0, 1, m), np.linspace(0, 1, len(r)), r); t = np.gradient(P, axis=0); t /= np.maximum(np.linalg.norm(t, axis=1, keepdims=True), 1e-9); nn = np.stack([-t[:, 1], t[:, 0]], 1); Q = np.concatenate([P + nn * r[:, None] / 2, (P - nn * r[:, None] / 2)[::-1]]); q = s.jalur(Q, True); s.c[0].drawPath(q, s.cat(w, a, None, blur)); pijar and s.c[1].drawPath(q, s.cat(w, a * pijar, None, blur))
    def bidang(s, P, w, a=1.0, halus=True, blur=0, pijar=0.0): q = s.jalur(halus2(np.array(P, float), 3) if halus else P, True); s.c[0].drawPath(q, s.cat(w, a, None, blur)); pijar and s.c[1].drawPath(q, s.cat(w, a * pijar, None, blur))
    def aliran(s, P, lebar, w="#79d6cd", n=6, a=.80, r=.0016, pijar=.10, geser=0.0):  # pusaran air: garis-garis sejajar yang merapat dan merenggang
        P = lengkung(np.array([[*p, 0] for p in P], float), 90)[:, :2]; t = np.gradient(P, axis=0); t /= np.linalg.norm(t, axis=1, keepdims=True); nn = np.stack([-t[:, 1], t[:, 0]], 1); L = np.interp(np.linspace(0, 1, 90), np.linspace(0, 1, len(lebar)), lebar)
        for i in range(n):
            u = (i / (n - 1) - .5) * 2; k = int(6 * abs(u) + 10 * rng.random()); j = 90 - int(6 * abs(u) + 12 * rng.random()); o = P + nn * (L * (u + .10 * np.sin(np.linspace(0, 5, 90) + i * 1.7)))[:, None]; s.garis(o[k:j], [0, r * (.7 + .8 * rng.random()), r * (1.1 + .7 * rng.random()), r * .8, 0], w, a * (.65 + .35 * rng.random()), False, pijar=pijar)
        q = np.concatenate([P + nn * (L * .25)[:, None], (P - nn * (L * .55)[:, None])[::-1]]); s.c[0].drawPath(s.jalur(q, True), s.cat(w, .13))
    def kunang(s, x, y, r=.011, kaki=False, w="#e8f27c", k=1.0):
        for c, a in ((s.c[0], .62 * k), (s.c[1], .85 * k)): W = rgb(w); c.drawCircle(x, y, r, skia.Paint(AntiAlias=True, Shader=skia.GradientShader.MakeRadial(skia.Point(x, y), r, [skia.Color4f(*W, a).toColor(), skia.Color4f(*W, a * .35).toColor(), skia.Color4f(*W, 0).toColor()], [0, .38, 1])))
        e = r * .26; R_ = skia.Rect.MakeLTRB(x - e, y - e * 1.45, x + e, y + e * 1.45); [c.drawOval(R_, s.cat("#fdffd2")) for c in s.c]
        if kaki:
            b = y + e * 1.5
            for q in ([(x, b), (x - e * 1.6, b + e * 1.5)], [(x, b), (x + e * 1.6, b + e * 1.5)], [(x, b), (x - e * 2.3, b + e * .5)], [(x, b), (x + e * 2.3, b + e * .5)]): s.garis(q, [r * .13, r * .04], "#12222c", .95, False)
            s.c[0].drawOval(skia.Rect.MakeLTRB(x - e * .55, b - e * .3, x + e * .55, b + e * 1.1), s.cat("#12222c"))
    def debu(s, n, x0, x1, y0, y1, padat=None, w="#a9ece4", r=(.0004, .0012), a=(.25, .8), pijar=.15):
        for _ in range(n):
            x, y = rng.uniform(x0, x1), rng.uniform(y0, y1)
            if padat and rng.random() > padat(x, y): continue
            q = rng.uniform(*r); a_ = rng.uniform(*a); s.c[0].drawCircle(x, y, q, s.cat(w, a_)); s.c[1].drawCircle(x, y, q, s.cat(w, a_ * pijar))
    def ambil(s): return [np.asarray(q.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType))[..., :3].astype(np.float32) / 255 for q in s.S]
    def beku(s): s.im = s.ambil(); return s
    def contoh(s, x, y, i=0):                                             # ambil warna pada titik (m) dengan bilinear
        im = s.im[i]; u = np.clip((np.asarray(x) - s.x0) * s.ppm - .5, 0, s.w - 1.001); v = np.clip((s.y1 - np.asarray(y)) * s.ppm - .5, 0, s.h - 1.001); a, b = u.astype(int), v.astype(int); p, q = (u - a)[:, None], (v - b)[:, None]; return (im[b, a] * (1 - p) + im[b, a + 1] * p) * (1 - q) + (im[b + 1, a] * (1 - p) + im[b + 1, a + 1] * p) * q

D2 = lambda x, y: ((x / 3 + 100 - 266) * PX, (538 - y / 3) * PX)          # potongan depan (badan)
F2 = lambda x, y: (-(466 - x) / 4 * PX, (678 - y / 4) * PX)               # potongan belakang (x cermin: kiri gambar)
R2 = lambda x, y: ((x / 5 - 107) * PX, (678 - y / 5) * PX)                # potongan kepala/dada depan
TEAL, BIRU = "#7bd9cf", "#8fd6ea"
HG = [(1.18, "#3c9d86"), (1.02, "#349482"), (.90, "#2a8181"), (.80, "#226a7d"), (.68, "#1e5376"), (.50, "#1f4c73")]
def lipatan_gelap(K, L, w="#0f3a4e", a=.34):
    for P, r in L: K.garis(P, [0, r, r * .8, 0], w, a, blur=.0007); K.garis(P, [0, .0010, .0008, 0], "#0c2434", .55)
def haori_depan():
    K = Kanvas(-.42, .42, .48, 1.20, 1900); K.dasar(HG)
    for sd in (-1, 1):                                                     # pinggir lengan lebih biru
        K.bidang([(sd * .40, .90), (sd * .33, .955), (sd * .25, .86), (sd * .21, .80), (sd * .19, .64), (sd * .28, .64)], "#1d4f78", .55, blur=.03)
    K.debu(1500, -.42, .42, .48, 1.0, lambda x, y: float(sst(-y, -.97, -.60)) * .8 + (.5 if abs(x) > .26 and y < .93 else 0))
    for sd in (-1, 1): K.debu(900, min(sd * .20, sd * .40), max(sd * .20, sd * .40), .68, .93, lambda x, y: float(np.exp(-((( abs(x) * .85 + (y - .8) * -.4) - .27) / .045) ** 2)), r=(.0004, .0010), w="#8fe6df")
    # pusaran di lengan
    for sd in (-1, 1): K.aliran([(sd * .355, .945), (sd * .310, .960), (sd * .270, .935), (sd * .285, .895), (sd * .320, .868), (sd * .300, .835), (sd * .245, .815), (sd * .215, .760)], [.004, .010, .012, .007, .011, .008, .011, .004], TEAL, 6, .85); K.aliran([(sd * .235, .905), (sd * .262, .880), (sd * .245, .850), (sd * .210, .845)], [.002, .006, .006, .002], TEAL, 4, .7)
    # pusaran di panel depan
    for sd, dx in ((-1, 0), (1, .012)): K.aliran([(sd * (.205 + dx), .745), (sd * (.170 + dx), .720), (sd * (.140 + dx), .690), (sd * (.165 + dx), .650), (sd * (.200 + dx), .625), (sd * (.180 + dx), .585), (sd * (.145 + dx), .555), (sd * (.150 + dx), .500)], [.003, .010, .009, .006, .012, .009, .012, .006], TEAL, 6, .85); K.aliran([(sd * (.215 + dx), .600), (sd * (.200 + dx), .560), (sd * (.215 + dx), .520)], [.002, .006, .002], TEAL, 4, .6)
    for x, y, r, k in ((-.232, .915, .008, 0), (-.236, .938, .006, 0), (-.262, .870, .017, 1), (-.300, .900, .010, 0), (-.196, .770, .012, 0), (-.215, .690, .010, 0), (-.150, .620, .013, 1), (-.225, .800, .015, 1), (-.170, .840, .006, 0), (-.155, 1.02, .005, 0), (.215, .930, .018, 1), (.262, .945, .007, 0), (.235, .862, .010, 0), (.300, .880, .013, 1), (.255, .820, .010, 0), (.180, .735, .012, 0), (.215, .690, .009, 0), (.165, .610, .014, 1), (.205, .560, .010, 0), (.185, 1.00, .005, 0), (.330, .905, .008, 0), (-.335, .905, .008, 0), (-.190, .565, .011, 0)): K.kunang(x, y, r, bool(k))
    for sd in (-1, 1): lipatan_gelap(K, [([(sd * .168, 1.02), (sd * .162, .93), (sd * .176, .82)], .012), ([(sd * .150, .99), (sd * .140, .90), (sd * .146, .78)], .009), ([(sd * .205, 1.02), (sd * .200, .95), (sd * .215, .88)], .008), ([(sd * .172, .70), (sd * .178, .62), (sd * .186, .52)], .009), ([(sd * .214, .74), (sd * .220, .66), (sd * .226, .58)], .008), ([(sd * .27, .99), (sd * .29, .93), (sd * .30, .89)], .007)]); K.garis([(sd * .186, 1.120), (sd * .168, 1.055), (sd * .150, .985)], .0012, "#0d2c3b", .8)
    return K.beku()
def haori_belakang():
    K = Kanvas(-.42, .42, .48, 1.20, 1900); K.dasar(HG)                     # digambar seperti terlihat dari belakang; x = -X dunia
    for sd in (-1, 1): K.bidang([(sd * .40, .90), (sd * .33, .955), (sd * .25, .86), (sd * .21, .80), (sd * .19, .64), (sd * .28, .64)], "#1d4f78", .55, blur=.03)
    K.bidang([(-.23, .60), (.23, .60), (.24, .48), (-.24, .48)], "#2b8f9a", .45, blur=.03)
    K.debu(2200, -.42, .42, .48, 1.0, lambda x, y: float(sst(-y, -.95, -.55)) * .95 + (.4 if abs(x) > .26 and y < .93 else 0)); K.debu(900, -.23, .23, .49, .60, None, r=(.0004, .0010))
    for sd in (-1, 1): K.debu(900, min(sd * .20, sd * .40), max(sd * .20, sd * .40), .68, .93, lambda x, y: float(np.exp(-(((abs(x) * .85 + (y - .8) * -.4) - .27) / .045) ** 2)), r=(.0004, .0010), w="#8fe6df"); K.aliran([(sd * .355, .945), (sd * .305, .950), (sd * .285, .915), (sd * .310, .880), (sd * .270, .850), (sd * .230, .815), (sd * .205, .745)], [.004, .011, .009, .010, .010, .010, .003], TEAL, 6, .85)
    # pusaran besar di ujung belakang (gambar acuan)
    K.aliran([(.120, .690), (.070, .690), (.040, .668), (.060, .640), (.100, .618), (.080, .585), (.020, .562), (-.060, .550), (-.120, .535), (-.150, .500)], [.004, .011, .010, .007, .014, .010, .012, .010, .013, .008], TEAL, 7, .9)
    K.aliran([(.190, .640), (.165, .612), (.130, .600), (.110, .572), (.050, .545), (-.010, .515)], [.003, .009, .008, .010, .008, .003], TEAL, 5, .75); K.aliran([(-.205, .650), (-.165, .640), (-.150, .615), (-.175, .590), (-.200, .560)], [.003, .010, .008, .009, .003], TEAL, 5, .85)
    for x, y, r, k in ((.052, 1.012, .017, 1), (-.108, 1.046, .007, 0), (.085, 1.072, .004, 0), (-.232, .888, .016, 1), (.216, .820, .017, 1), (-.200, .795, .010, 0), (.222, .925, .008, 0), (.215, .870, .006, 0), (-.190, .705, .011, 0), (.082, .712, .019, 1), (.133, .660, .012, 0), (.050, .585, .015, 0), (.170, .590, .016, 1), (.040, .553, .009, 0), (.118, .562, .010, 0), (.108, .548, .006, 0), (-.030, .635, .006, 0), (-.210, .642, .010, 0), (-.110, .600, .009, 0), (.280, .905, .012, 1), (-.305, .905, .012, 0), (.255, .775, .011, 0), (-.255, .800, .009, 0), (-.060, .690, .008, 0)): K.kunang(x, y, r, bool(k))
    for sd in (-1, 1): lipatan_gelap(K, [([(sd * .148, 1.09), (sd * .142, .99), (sd * .140, .88)], .012), ([(sd * .128, 1.085), (sd * .130, 1.02), (sd * .133, .97)], .009), ([(sd * .200, 1.03), (sd * .196, .95), (sd * .205, .87)], .009), ([(sd * .185, .80), (sd * .200, .70), (sd * .205, .60)], .008), ([(sd * .095, 1.03), (sd * .070, 1.005), (sd * .030, .998)], .008), ([(sd * .12, .76), (sd * .15, .68), (sd * .165, .58)], .007), ([(sd * .27, .99), (sd * .29, .93), (sd * .30, .89)], .007)]); K.garis([(sd * .186, 1.120), (sd * .165, 1.05), (sd * .145, .985)], .0012, "#0d2c3b", .8)
    K.garis([(0, 1.15), (0, .49)], .0011, "#0d2c3b", .55, False); return K.beku()
def kimono_a():
    K = Kanvas(-.27, .27, .78, 1.22, 2400); K.dasar([(1.2, "#3a3570"), (1.08, "#373271"), (.98, "#2f2a63"), (.80, "#2c2860")])
    K.bidang([(-.11, 1.05), (-.05, 1.0), (-.06, .965), (-.12, .965)], "#221f4d", .5, blur=.006)
    P = [R2(*p) for p in ((730, 840), (830, 850), (880, 905), (830, 965), (740, 990), (670, 1020), (660, 1060), (710, 1095), (780, 1125), (770, 1165), (680, 1185), (560, 1210))]; K.aliran(P, [.002, .007, .009, .006, .008, .007, .006, .007, .008, .006, .007, .002], "#74c3dc", 6, .95, .0017, .12)
    K.aliran([R2(*p) for p in ((690, 910), (640, 890), (620, 850), (660, 825))], [.001, .004, .004, .001], "#74c3dc", 4, .8); K.aliran([R2(*p) for p in ((690, 975), (610, 965), (550, 1000), (570, 1030), (620, 1030))], [.001, .005, .006, .005, .001], "#74c3dc", 4, .9); K.aliran([R2(*p) for p in ((760, 880), (700, 865), (690, 835))], [.001, .003, .001], "#74c3dc", 3, .7)
    for x, y, r in ((749, 900, .009), (690, 1115, .012), (653, 1082, .007), (765, 1018, .004), (778, 1048, .004), (893, 1040, .005)): K.kunang(*R2(x, y), r, False, "#f1e9b8")
    K.debu(160, .02, .20, .97, 1.14, None, "#cfd8f4", (.0004, .0009), (.3, .8))
    for P, r in (([(-.055, 1.13), (-.045, 1.07), (-.020, 1.03)], .004), ([(.060, 1.12), (.085, 1.05), (.080, .98)], .005), ([(.115, 1.10), (.112, 1.04), (.118, .98)], .007), ([(-.09, 1.02), (-.085, .99), (-.092, .97)], .006), ([(.03, 1.02), (.02, .99), (0, .97)], .004), ([(.150, 1.07), (.146, 1.03)], .006)): K.garis(P, [0, r, 0], "#191640", .5, blur=.0006); K.garis(P, [0, .0011, 0], "#14122f", .8)
    return K.beku()
def kimono_b():
    """kanvas bidang (sudut, tinggi): x = sudut * .17 m"""
    K = Kanvas(-.56, .56, .54, .88, 1900); K.dasar([(.87, "#34306f"), (.74, "#393880"), (.62, "#3b4a86"), (.545, "#4a6f92")])
    al = lambda P, L, n=6, a=.9: K.aliran(P, L, "#76cbe0", n, a, .0017, .12)
    al([(.175, .775), (.110, .765), (.060, .735), (.055, .700), (.105, .680), (.165, .668), (.175, .632), (.120, .612), (.075, .590)], [.002, .008, .010, .008, .009, .011, .009, .011, .004]); al([(-.150, .760), (-.110, .745), (-.080, .715), (-.105, .685), (-.150, .672), (-.170, .640), (-.120, .615), (-.080, .640)], [.002, .007, .009, .008, .009, .008, .008, .002]); al([(.020, .835), (.050, .845), (.090, .835), (.120, .845)], [.001, .006, .007, .001], 5); al([(.300, .70), (.250, .69), (.230, .65), (.270, .62), (.25, .58)], [.002, .009, .009, .01, .003]); al([(-.300, .72), (-.25, .70), (-.24, .66), (-.28, .63), (-.25, .59)], [.002, .009, .009, .01, .003]); al([(0, .690), (.030, .650), (.080, .632), (.130, .588), (.20, .575)], [.002, .007, .008, .008, .004], 5, .75)
    K.debu(500, -.35, .35, .56, .80, lambda x, y: float(sst(-y, -.80, -.62)), "#d6e6f8", (.0004, .0010), (.3, .85))
    for x, y, r, k in ((.075, .735, .013, 0), (.095, .668, .016, 0), (-.095, .690, .016, 1), (-.120, .735, .009, 0), (-.090, .632, .013, 0), (.150, .700, .008, 0), (.040, .612, .010, 0), (.130, .630, .010, 0), (.250, .640, .014, 1), (-.260, .640, .013, 0), (.185, .600, .011, 0)): K.kunang(x, y, r, bool(k), "#f0ea86")
    K.garis([(-.56, .812), (.56, .812)], .0013, "#14122f", .8, False); K.garis([(-.120, .81), (-.100, .75), (-.060, .690), (-.043, .660)], .0014, "#14122f", .95); K.garis([(-.112, .81), (-.092, .75), (-.050, .688)], [.008, .007, .001], "#1d1a48", .45, blur=.001); return K.beku()
def obi_():
    K = Kanvas(-.14, .14, .83, .985, 2600); K.dasar([(.98, "#3a322b"), (.905, "#2e2823"), (.83, "#352d26")]); EM = "#b98f43"
    K.bidang([(-.14, .975), (-.085, .975), (.045, .912), (.045, .900), (-.02, .918), (-.14, .950)], EM, 1, False); K.bidang([(-.14, .835), (-.085, .835), (.045, .898), (.045, .910), (-.02, .892), (-.14, .860)], "#ad833a", 1, False)
    for _ in range(1400): x, y = rng.uniform(-.14, .05), rng.uniform(.83, .98); K.c[0].drawCircle(x, y, rng.uniform(.0006, .0022), K.cat(rng.choice(["#8f6c2f", "#d0a656", "#7d5c28", "#c89a4a"]), .10))
    for P in ([(-.14, .950), (-.02, .918), (.045, .900)], [(-.085, .975), (.045, .912)], [(-.14, .860), (-.02, .892), (.045, .910)], [(-.085, .835), (.045, .898)]): K.garis(P, .0013, "#16110d", .9, False)
    for j in range(4): K.garis([(.020, .966 - j * .002), (.045, .955 - j * .0025), (.070, .962 - j * .003), (.100, .950 - j * .003), (.13, .960 - j * .002)], [0, .0010, .0013, .0010, 0], EM, .8); K.garis([(-.02, .846 + j * .002), (.02, .858 + j * .003), (.05, .850 + j * .003), (.09, .862 + j * .003), (.13, .85 + j * .002)], [0, .0010, .0013, .0010, 0], EM, .75)
    for cx, cy in ((.075, .958), (.02, .852)): [K.garis([(cx + r * math.cos(t), cy + r * .7 * math.sin(t)) for t in np.linspace(0, 4.6, 8)], [0, .0012, 0], "#c79d52", .8) for r in (.006, .010, .014)]
    return K.beku()
def pita_():
    K = Kanvas(-.17, .17, .755, 1.0, 2600); K.dasar([(1, "#3d3530"), (.76, "#322b27")]); EM = "#b48a41"; f = lambda L: [F2(*p) for p in L]
    for P in ([(180, 990), (400, 1005), (390, 1085), (290, 1040), (270, 1110), (200, 1120)], [(540, 1100), (640, 1150), (740, 1160), (720, 1262), (620, 1225), (560, 1170)], [(400, 1170), (520, 1000), (550, 1000), (545, 1080), (470, 1170)], [(200, 1240), (300, 1240), (430, 1160), (380, 1360), (340, 1350)], [(620, 1290), (700, 1210), (740, 1260), (640, 1330)]): K.bidang(f(P), EM, 1, True); q = halus2(np.array(f(P)), 3); K.c[0].drawPath(K.jalur(q, True), K.cat("#1a1410", .85, .0014))
    for _ in range(2600): x, y = rng.uniform(-.17, .17), rng.uniform(.755, 1.0); K.c[0].drawCircle(x, y, rng.uniform(.0006, .0024), K.cat(rng.choice(["#8a682d", "#cfa556", "#7a5a27", "#5c4522"]), .08))
    for i in range(4): d = i * 9; K.garis(f([(560, 1100 - d * .3), (640, 1120 - d), (700, 1080 - d), (760, 1050 - d)]), [0, .0012, .0014, 0], "#c89c4e", .85); K.garis(f([(210, 1150 + d), (280, 1165 + d), (330, 1140 + d), (400, 1130 + d)]), [0, .0012, .0014, 0], "#c89c4e", .85); K.garis(f([(590, 1350 - d), (640, 1290 - d), (700, 1240 - d), (735, 1200 - d)]), [0, .0012, .0014, 0], "#c89c4e", .8); K.garis(f([(410 + d, 1040), (440 + d, 1020), (470 + d, 1060), (520, 1070 + d)]), [0, .0010, .0012, 0], "#c89c4e", .7); K.garis(f([(430, 1290 - d * .5), (480, 1262 - d), (520, 1230 - d)]), [0, .0012, 0], "#c89c4e", .8)
    for sd in (-1, 1): lipatan_gelap(K, [([(sd * .040, .945), (sd * .075, .952), (sd * .105, .940)], .008), ([(sd * .040, .915), (sd * .080, .895), (sd * .115, .870)], .007), ([(sd * .040, .930), (sd * .090, .925), (sd * .145, .925)], .006)], "#120d0a", .5)
    return K.beku()
def topeng_():
    """kanvas (sudut * .098 m, tinggi)"""
    K = Kanvas(-.19, .19, 1.17, 1.315, 5200); K.dasar([(1.31, "#2a2c35"), (1.27, "#1f2027"), (1.17, "#17181d")])
    for sd in (-1, 1):
        K.garis([(sd * .006, 1.296), (sd * .010, 1.283), (sd * .020, 1.274)], [.001, .003, 0], "#4a4e5c", .55, blur=.0008); K.garis([(sd * .030, 1.285), (sd * .060, 1.276), (sd * .10, 1.281)], [0, .004, 0], "#3a3e4a", .55, blur=.0012); K.garis([(sd * .022, 1.262), (sd * .045, 1.268), (sd * .070, 1.258)], [0, .003, 0], "#07070a", .8, blur=.0006); K.garis([(sd * .050, 1.232), (sd * .075, 1.246), (sd * .115, 1.262)], [0, .0013, .0010], "#08080b", .9)
        # hiasan pipi toska berbingkai emas
        E_ = [(sd * x, y) for x, y in ((.060, 1.262), (.066, 1.275), (.088, 1.282), (.112, 1.280), (.108, 1.268), (.090, 1.257), (.070, 1.253))]; q = K.jalur(halus2(np.array(E_), 2), True); K.c[0].drawPath(q, K.cat("#1b4a4f")); K.c[0].drawPath(q, K.cat("#8c7440", 1, .0013))
        for r, a in ((.0165, .9), (.0105, .95), (.005, 1)): K.garis([(sd * .087 + r * 1.15 * math.cos(t), 1.2685 + r * .62 * math.sin(t)) for t in np.linspace(.5, 5.6, 10)], [0, .0017, .0012, 0], "#4fc0b0", a, pijar=.25)
        E_ = [(sd * x, y) for x, y in ((.112, 1.256), (.126, 1.266), (.140, 1.262), (.132, 1.248), (.118, 1.244))]; q = K.jalur(halus2(np.array(E_), 2), True); K.c[0].drawPath(q, K.cat("#2c7d77")); K.c[0].drawPath(q, K.cat("#8c7440", 1, .0010))
    K.garis([(0, 1.298), (0, 1.278)], [.001, .0035, .001], "#5b6070", .6, blur=.0010); K.garis([(-.018, 1.210), (0, 1.206), (.018, 1.210)], [0, .004, 0], "#3d414d", .6, blur=.0010); K.garis([(-.022, 1.219), (0, 1.221), (.022, 1.219)], [0, .002, 0], "#07070a", .8, blur=.0004); return K.beku()
def wajah_():
    K = Kanvas(-.13, .13, 1.155, 1.435, 3700); K.dasar([(1.44, "#fbe8dc"), (1.30, "#fbe6d9"), (1.16, "#f6dccd")]); r2 = lambda L: [R2(*p) for p in L]
    # bayangan poni & rona lembut
    K.bidang(r2([(300, 200), (770, 200), (760, 420), (640, 400), (610, 455), (545, 490), (490, 475), (430, 455), (340, 450)]), "#e8bfb4", .55, blur=.004)
    for sd in (-1, 1): K.c[0].drawOval(skia.Rect.MakeXYWH(sd * .062 - .020, 1.2915, .040, .016), K.cat("#f3a79c", .38, None, .005))
    for m in (0, 1):                                                       # dua mata; m = 1 mata kiri tokoh (dicermin + sedikit beda)
        f = (lambda L: [R2(*p) for p in L]) if not m else (lambda L: [R2(1072 - x, y - 1) for x, y in L])
        atas = [(487, 497), (478, 470), (456, 452), (428, 446), (400, 451), (376, 464), (362, 470)]; bawah = [(372, 484), (390, 507), (415, 520), (445, 522), (472, 514), (487, 497)]
        P = lengkung(np.array([[*p, 0] for p in f(atas)]), 30)[:, :2]; Q = lengkung(np.array([[*p, 0] for p in f(bawah)]), 30)[:, :2]; mata = K.jalur(np.concatenate([P, Q]), True)
        K.garis(f([(372, 449), (400, 434), (432, 430), (468, 441), (490, 462)]), [0, .0010, .0011, .0006], "#a86f62", .8)                                                             # lipatan kelopak
        c = K.c[0]; c.save(); c.clipPath(mata, doAntiAlias=True); K.bidang(f([(340, 420), (520, 420), (520, 540), (340, 540)]), "#fbfdfd", 1, False)
        ix, iy = f([(434, 485)])[0]; rx_, ry_ = .0190, .0196
        for r, w in ((1.0, "#12525c"), (.90, "#2b9fa0"), (.80, "#3fbcb4"), (.62, "#5fd5c8")): c.drawOval(skia.Rect.MakeLTRB(ix - rx_ * r, iy - ry_ * r, ix + rx_ * r, iy + ry_ * r), K.cat(w))
        c.drawOval(skia.Rect.MakeLTRB(ix - rx_ * .72, iy - ry_ * .84, ix + rx_ * .72, iy - ry_ * .05), K.cat("#9af2e2", .75, None, .0016)); c.drawOval(skia.Rect.MakeLTRB(ix - rx_ * .92, iy + ry_ * .10, ix + rx_ * .92, iy + ry_ * 1.02), K.cat("#0f4d5a", .62, None, .0022))
        for t in np.linspace(0, TAU, 26, endpoint=False): K.garis([(ix + rx_ * .30 * math.cos(t), iy + ry_ * .32 * math.sin(t)), (ix + rx_ * .82 * math.cos(t), iy + ry_ * .84 * math.sin(t))], [.0004, .0009, .0002], "#1f8288", .42, False)
        K.garis([(ix, iy + ry_ * .66), (ix, iy + ry_ * .1), (ix, iy - ry_ * .64)], [.0004, .0052, .0004], "#06222c", 1); K.garis([(ix - rx_ * .2, iy + ry_ * .5), (ix - rx_ * .27, iy), (ix - rx_ * .2, iy - ry_ * .5)], [0, .0010, 0], "#b9fff2", .5)
        c.drawOval(skia.Rect.MakeXYWH(ix - .0118, iy + .0040, .0082, .0092), K.cat("#ffffff")); c.drawOval(skia.Rect.MakeXYWH(ix + .0066, iy - .0110, .0042, .0046), K.cat("#eafffb", .95)); K.bidang(f([(340, 440), (500, 440), (500, 478), (430, 466), (350, 484)]), "#7d93b5", .42, True, .0015); c.restore()
        K.c[1].drawOval(skia.Rect.MakeLTRB(ix - rx_ * .7, iy - ry_ * .85, ix + rx_ * .7, iy + ry_ * .2), K.cat("#2f9a92", .28, None, .002))
        K.garis(f([(489, 499), (479, 469), (456, 450), (428, 444), (400, 449), (376, 462), (353, 455)]), [.0010, .0026, .0036, .0040, .0044, .0048, .0004], "#18162a", 1); K.garis(f([(378, 462), (366, 470), (362, 478)]), [.0030, .0016, .0003], "#18162a", 1); K.garis(f([(396, 450), (380, 440)]), [.0020, .0002], "#18162a", 1); K.garis(f([(372, 486), (391, 509), (416, 522), (446, 524), (470, 516)]), [.0006, .0014, .0012, .0008, .0002], "#5a3a40", .9)
        for x in (400, 420, 440): K.garis(f([(x, 527), (x - 3, 536)]), [.0008, .0002], "#5a3a40", .7)
        K.garis(f([(366, 408), (396, 399), (430, 405), (462, 416), (486, 428)]), [.0003, .0016, .0020, .0022, .0010], "#2a2a4a", 1)
    # sisik toska di pelipis kiri tokoh, bawah mata, dan leher
    T_ = "#5cc7c2"; sel = [(650, 345), (668, 358), (655, 372), (676, 378), (692, 392), (672, 398), (690, 414), (706, 408), (704, 430), (716, 446), (712, 470), (722, 486), (708, 498), (716, 512), (696, 518), (676, 528), (690, 536), (660, 534), (712, 532), (730, 500), (728, 460), (722, 424), (684, 366), (640, 330)]
    for i, (x, y) in enumerate(sel):
        cx, cy = R2(x, y); r = .0036 * (1 + .35 * math.sin(i * 2.4)); a0 = i * 1.1; H_ = [(cx + r * math.cos(a0 + TAU * k / 6), cy + r * 1.1 * math.sin(a0 + TAU * k / 6)) for k in range(6)]; K.bidang(H_, T_, .42, False, pijar=.12); K.c[0].drawPath(K.jalur(H_, True), K.cat("#2f9ea2", .95, .0007)); K.c[0].drawCircle(cx - r * .2, cy + r * .25, r * .28, K.cat("#e3fffb", .8))
    for P in ([(640, 335), (672, 372), (694, 408), (706, 440)], [(716, 446), (720, 490), (700, 520), (660, 534)]): K.garis(r2(P), [.0002, .0009, .0002], "#3aa6a8", .8)
    for x, y in ((578, 768), (590, 757), (600, 768), (584, 782), (596, 784), (604, 752)): cx, cy = R2(x, y); H_ = [(cx + .0028 * math.cos(TAU * k / 6 + x), cy + .0030 * math.sin(TAU * k / 6 + x)) for k in range(6)]; K.bidang(H_, T_, .5, False); K.c[0].drawPath(K.jalur(H_, True), K.cat("#2f9ea2", .9, .0006))
    K.bidang([(-.075, 1.245), (.075, 1.245), (.05, 1.17), (-.05, 1.17)], "#d99f95", .55, blur=.006); return K.beku()
def rambut_():
    """8 lajur; u = lintang helai, v = tinggi 1.16..1.52"""
    N_, W_, Hh = 8, 1024, 1024; y = 1.52 - (np.arange(Hh) + .5) / Hh * .36; im = np.zeros((Hh, W_, 3)); w = W_ // N_
    from scipy.ndimage import gaussian_filter1d as gf
    for k in range(N_):
        u = (np.arange(w) + .5) / w; f1 = gf(rng.normal(size=w * 3), 3.0)[w:2 * w]; f2 = gf(rng.normal(size=w * 3), 9)[w:2 * w]; f1 /= f1.std(); f2 /= f2.std(); yt = 1.263 + .009 * f1 + .010 * f2 + .012 * np.cos((u - .5) * TAU)
        Y = y[:, None]; t = sst(yt[None] - Y, -.020, .022); t2 = sst(1.235 - Y, -.02, .03); nav = ramp(sst(Y, 1.27, 1.50), [(0, "#25315a"), (.55, "#2c3a66"), (1, "#26325a")]); tl = lerp(np.broadcast_to(rgb("#1f8fa6"), (Hh, w, 3)), rgb("#3bc6cd"), np.broadcast_to(t2, (Hh, w))); C = lerp(np.broadcast_to(nav, (Hh, w, 3)), tl, np.broadcast_to(t, (Hh, w)))
        st = np.clip(1 + .055 * f1 + .05 * f2, .8, 1.2)[None, :, None]; C = C * st; ed = np.minimum(u, 1 - u); C *= (.72 + .28 * sst(ed, 0, .13))[None, :, None]
        for _ in range(3): u0, ww = rng.uniform(.15, .85), rng.uniform(.006, .016); C *= (1 - .45 * np.exp(-((u + .02 * np.sin(k)) - u0) ** 2 / ww ** 2))[None, :, None]
        hy = 1.418 + .006 * f2; hh = np.clip(.011 + .008 * f1, .001, .03); g = np.exp(-np.abs((Y - hy[None]) / hh[None]) ** 3) * np.clip(.5 + .45 * f1, 0, 1)[None] * sst(ed, .08, .25)[None]; C = lerp(C, rgb("#7f9dcc"), np.clip(g * .75, 0, 1)); im[:, k * w:(k + 1) * w] = C
    return np.clip(im, 0, 1)
if __name__ == "__main__":
    from PIL import Image
    for n, f in dict(haori_depan=haori_depan, haori_belakang=haori_belakang, kimono_a=kimono_a, kimono_b=kimono_b, obi=obi_, pita=pita_, topeng=topeng_, wajah=wajah_).items(): im = f().im[0]; Image.fromarray((im * 255).astype(np.uint8)).save(f"kv_{n}.png"); print(n, im.shape)
    Image.fromarray((rambut_() * 255).astype(np.uint8)).save("kv_rambut.png")
