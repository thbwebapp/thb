# lukisan.py - lukisan Soraia: langit berbintang, rasi, fase bulan, sulur emas
from lukis import *; import lukis
EMAS = "#a98f5c"
def titik(K, x, y, r, w="#ffffff", a=1.0): K.bidang([(x + math.cos(b) * r, y + math.sin(b) * r) for b in np.linspace(0, TAU, 9, endpoint=False)], w, a, False)
def bintang_(K, x, y, r, w=EMAS, a=1.0): K.garis([(x - r, y), (x, y), (x + r, y)], [.0002, r * .34, .0002], w, a, False); K.garis([(x, y - r * 1.25), (x, y), (x, y + r * 1.25)], [.0002, r * .34, .0002], w, a, False)
def rasi(K, P, E_, w=EMAS):
    for i, j in E_: K.garis([P[i], P[j]], .0011, w, .75, False)
    for k, (x, y) in enumerate(P): bintang_(K, x, y, .0125 if k % 3 == 1 else .0085, w); titik(K, x, y, .0030, w)
def bulan(K, x, y, r, f, w=EMAS):
    """fase bulan: f -1..1 (0 = separuh); lingkar tipis + bagian terang"""
    a = np.linspace(-math.pi / 2, math.pi / 2, 18); P = [(x - math.cos(b) * r, y + math.sin(b) * r) for b in a] + [(x - math.cos(b) * r * f, y + math.sin(b) * r) for b in a[::-1]]; K.bidang(P, w, 1, False); K.garis([(x + math.cos(b) * r, y + math.sin(b) * r) for b in np.linspace(0, TAU, 30)], .0009, w, .8, False)
def langit(K, n, x0, x1, y0, y1, padat=1.0):
    g = lukis.rng
    for _ in range(int(n * .06)): x, y = g.uniform(x0, x1), g.uniform(y0, y1); K.bidang([(x + math.cos(b) * .05 * g.uniform(.6, 1.2), y + math.sin(b) * .03 * g.uniform(.6, 1.3)) for b in np.linspace(0, TAU, 9, endpoint=False)], ("#5a62b8", "#7a5fae", "#4a78b8")[int(g.integers(0, 3))], .16, True, blur=.018)
    for _ in range(n): x, y = g.uniform(x0, x1), g.uniform(y0, y1); titik(K, x, y, abs(g.normal(0, .0009)) + .0005, ("#ffffff", "#cfd6ff", "#e8dcff")[int(g.integers(0, 3))], g.uniform(.35, .95))
    for _ in range(int(n * .05)): x, y = g.uniform(x0, x1), g.uniform(y0, y1); bintang_(K, x, y, g.uniform(.004, .008), "#f2f4ff", .95)
def jubah():
    """u x v kain: x 0-1.2 (lebar), y 0-1 (0 = atas)"""
    K = Kanvas(0, 1.2, 0, 1.0, 1100); K.dasar([(0, "#2f3355"), (.35, "#383c65"), (.70, "#4d4b7a"), (1.0, "#695f8e")]); langit(K, 1500, 0, 1.2, 0, 1); return K.beku()
def rok():
    """x = sudut * .22, y = tinggi"""
    K = Kanvas(-.70, .70, .30, .90, 1300); K.dasar([(.90, "#262a43"), (.62, "#2a2f4a"), (.45, "#393a5b"), (.33, "#50486e")]); g = lukis.rng
    for _ in range(1100): x = g.uniform(-.7, .7); y = .33 + abs(g.normal(0, .085)); titik(K, x, y, abs(g.normal(0, .0009)) + .0005, "#ffffff", g.uniform(.3, .9))
    for _ in range(40): bintang_(K, g.uniform(-.7, .7), .34 + abs(g.normal(0, .06)), g.uniform(.004, .007), "#f2f4ff", .9)
    return K.beku()
def hem():
    """hiasan emas di bawah mantel: x = sudut * .27 (0 = depan, +-.85 punggung), y = tinggi"""
    K = Kanvas(-.90, .90, .26, .62, 1500); K.dasar([(.62, "#000000"), (.26, "#000000")]); W = "#ffffff"
    for s in (-1, 1):
        X = lambda *P: [(s * x, y) for x, y in P]; rasi(K, X((.215, .470), (.250, .432), (.236, .395), (.285, .485), (.262, .365), (.298, .418)), ((0, 1), (1, 2), (1, 3), (2, 4), (1, 5)), W); rasi(K, X((.385, .470), (.420, .440), (.452, .462), (.470, .420), (.500, .448), (.440, .398)), ((0, 1), (1, 2), (1, 5), (2, 3), (3, 4)), W); rasi(K, X((.575, .440), (.612, .462), (.650, .440), (.634, .404), (.596, .404), (.690, .458)), ((0, 1), (1, 2), (2, 3), (3, 4), (4, 0), (2, 5)), W); rasi(K, X((.735, .455), (.760, .425), (.745, .395), (.785, .380)), ((0, 1), (1, 2), (2, 3)), W)
        for x, y, r, f in ((.232, .338, .0155, .55), (.278, .345, .0125, .35), (.316, .356, .0110, .0), (.350, .366, .0095, -.4)): bulan(K, s * x, y, r, f * s if s > 0 else f, W)
        c = (s * .172, .304)
        for b0 in (.15, .55, .95, 1.35): K.garis([c, (c[0] + s * math.cos(b0) * .030 - s * math.sin(b0) * .008, c[1] + math.sin(b0) * .030 + math.cos(b0) * .008), (c[0] + s * math.cos(b0) * .058, c[1] + math.sin(b0) * .058)], [.0012, .0012, .0004], W, .9); K.garis([c, (c[0] + s * math.cos(b0) * .030 + s * math.sin(b0) * .008, c[1] + math.sin(b0) * .030 - math.cos(b0) * .008), (c[0] + s * math.cos(b0) * .058, c[1] + math.sin(b0) * .058)], [.0012, .0012, .0004], W, .9)
        c = (s * .838, .318); [K.garis([c, (c[0] - s * math.cos(b0) * .028, c[1] + math.sin(b0) * .030 + .006), (c[0] - s * math.cos(b0) * .054, c[1] + math.sin(b0) * .056)], [.0012, .0012, .0004], W, .9) for b0 in (.2, .6, 1.0, 1.35)]
        for x, y in ((.33, .455), (.36, .405), (.53, .47), (.545, .40), (.705, .40), (.80, .43)): bintang_(K, s * x, y, .006, W, .9)
    g = lukis.rng; [titik(K, g.uniform(-.88, .88), .31 + abs(g.normal(0, .06)), .0009, W, g.uniform(.3, .8)) for _ in range(320)]; return K.beku()
def kelepak():
    """sulur emas pada kelepak: x = jarak dari tepi luar bukaan (0-.06), y = tinggi"""
    K = Kanvas(-.005, .070, .95, 1.17, 3000); K.dasar([(1.17, "#000000"), (.95, "#000000")]); W = "#ffffff"
    for y0, y1, x0, x1 in ((.985, 1.012, .006, .016), (1.012, 1.040, .012, .026), (1.040, 1.066, .016, .038), (1.062, 1.080, .026, .044)):
        K.garis([(x0, y0), (x0 + .006, (y0 + y1) / 2), (x1, y1)], [.0003, .0013, .0010], W, .95); t = np.linspace(0, TAU * 1.2, 22); r = .0062; cx, cy = x1 - .003, y1 - .006; K.garis([(cx + math.cos(q + 1.2) * r * (1 - q / 9), cy + math.sin(q + 1.2) * r * (1 - q / 9)) for q in t], .0010, W, .95); bintang_(K, x0 + .012, y0 + .004, .0040, W)
    for x, y in ((.014, 1.112), (.026, 1.120), (.020, 1.134), (.034, 1.108)): bintang_(K, x, y, .0045, W)
    K.garis([(.008, 1.104), (.020, 1.110), (.030, 1.126), (.028, 1.144)], [.0003, .0012, .0012, .0003], W, .9); return K.beku()
def manset():
    """x = sudut keliling * .058, y = jarak dari bahu"""
    K = Kanvas(-.19, .19, .28, .40, 2600); K.dasar([(.40, "#000000"), (.28, "#000000")]); W = "#ffffff"; bulan(K, 0, .336, .0140, .45, W)
    for s in (-1, 1): K.garis([(s * .020, .350), (s * .036, .356), (s * .052, .346), (s * .066, .330), (s * .086, .326)], [.0003, .0014, .0014, .0012, .0003], W, .95); K.garis([(s * .024, .322), (s * .040, .316), (s * .058, .322)], [.0003, .0013, .0003], W, .95); [bintang_(K, s * x, y, r, W) for x, y, r in ((.030, .336, .0060), (.074, .348, .0052), (.100, .338, .0060), (.130, .346, .0045), (.150, .328, .0050))]
    return K.beku()
