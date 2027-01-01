# lukisan.py - lukisan Kirara: burung branjangan terbang, awan gelombang, bulu
from lukis import *; import lukis
LB = .60
def burung(K, x, y, s, d=0, w="#ffffff", a=1.0, kepak=0.0):
    """siluet branjangan melayang: dua sayap melengkung, badan ramping, ekor bercabang, jambul kecil. s = setengah bentang, d = putaran derajat"""
    c, q = math.cos(math.radians(d)), math.sin(math.radians(d)); R = lambda P: [(x + s * (u * c - v * q), y + s * (u * q + v * c)) for u, v in P]; h = .30 + .22 * kepak
    for m in (-1, 1): K.bidang(R([(m * u, v) for u, v in ((.02, .10), (.22, .20 + h * .5), (.52, .18 + h), (1.0, .02 + h * .7), (.72, .02 + h * .55), (.66, -.06 + h * .45), (.50, .00 + h * .35), (.42, -.08 + h * .25), (.26, -.02 + h * .12), (.06, -.10))]), w, a)
    K.bidang(R([(0, .36), (.055, .27), (.085, .12), (.070, -.10), (.035, -.28), (-.035, -.28), (-.070, -.10), (-.085, .12), (-.055, .27)]), w, a); K.bidang(R([(-.03, -.22), (-.13, -.62), (-.045, -.50), (0, -.40), (.045, -.50), (.13, -.62), (.03, -.22)]), w, a, False); K.bidang(R([(0, .30), (-.035, .44), (.030, .33)]), w, a, False)
def awan(K, x, y, s, w="#ffffff", g="#d9b25a", a=1.0, arah=1, isi=.9):
    """awan gelombang: tiga ikal bertumpuk bergaris emas, ekor memanjang ke satu sisi"""
    for dx, dy, r in ((0, 0, .50), (.62, -.10, .38), (-.58, -.12, .34)):
        cx, cy = x + s * dx * arah, y + s * dy; K.bidang([(cx + s * r * math.cos(t), cy + s * r * .92 * math.sin(t)) for t in np.linspace(0, TAU, 20)[:-1]], w, isi * a)
    K.bidang([(x - s * 1.35 * arah, y - s * .40), (x - s * .9 * arah, y - s * .22), (x, y - s * .20), (x + s * .9 * arah, y - s * .22), (x + s * 2.1 * arah, y - s * .42), (x + s * .9 * arah, y - s * .50), (x - s * .5 * arah, y - s * .50)], w, isi * a)
    for dx, dy, r in ((0, 0, .50), (.62, -.10, .38), (-.58, -.12, .34)):
        cx, cy = x + s * dx * arah, y + s * dy; t = np.linspace(-.5, TAU * 1.28, 46); rr = s * r * (1 - .78 * np.clip((t + .5) / (TAU * 1.28 + .5), 0, 1)); K.garis([(cx + arah * q * math.cos(u), cy + q * .92 * math.sin(u)) for u, q in zip(t, rr)], [s * .012, s * .062, s * .05, s * .02], g, a, False)
    K.garis([(x - s * 1.35 * arah, y - s * .40), (x - s * .4 * arah, y - s * .50), (x + s * .9 * arah, y - s * .50), (x + s * 2.1 * arah, y - s * .42)], [s * .01, s * .05, s * .05, s * .01], g, a)
def jubah():
    """x 0-LB = lebar jubah (kanan ke kiri tokoh), y 0-1 = ujung ke bahu"""
    K = Kanvas(0, LB, 0, 1.0, 1700); K.dasar([(1.0, "#234f96"), (.62, "#3a78c2"), (.34, "#77b6e6"), (.16, "#c9e7f8"), (0, "#f8fcff")])
    for r, (y0, n, w, a) in enumerate(((.02, 13, "#ffffff", .55), (.10, 12, "#e4f4fd", .55), (.18, 11, "#b7dcf4", .45))):                # bulu bersusun di ujung
        for i in range(n + 1): x = (i + .5 * (r % 2)) * LB / n; h = .13; lb = .62 * LB / n; K.bidang([(x - lb, y0 + h), (x - lb * .92, y0 + h * .45), (x - lb * .45, y0 + .012), (x, y0), (x + lb * .45, y0 + .012), (x + lb * .92, y0 + h * .45), (x + lb, y0 + h)], w, a); K.garis([(x, y0 + .006), (x, y0 + h * .9)], [.0016, .0008], "#7fb4dc", .55); K.garis([(x - lb * .92, y0 + h * .45), (x - lb * .45, y0 + .012), (x, y0), (x + lb * .45, y0 + .012), (x + lb * .92, y0 + h * .45)], .0015, "#6aa4d2", .6)
    for x, y, s, ar in ((.20, .45, .046, 1), (.80, .46, .044, -1), (.06, .31, .032, 1), (.94, .32, .032, -1), (.34, .34, .030, -1), (.66, .33, .030, 1)): awan(K, x * LB, y, s, "#f6fbff", "#d9b25a", .95, ar)
    for x, y, s, d, k in ((.36, .64, .062, 24, .5), (.68, .58, .070, -18, .9), (.50, .82, .046, 8, .2), (.17, .72, .038, 30, .8), (.85, .74, .040, -26, .4), (.50, .46, .034, 14, .7)): burung(K, x * LB, y, s, d, "#f4fbff", .96, k)
    return K.beku()
def hakama():
    """x = sudut * .20, y = tinggi"""
    K = Kanvas(-.66, .66, .10, .90, 1500); K.dasar([(.90, "#244e92"), (.62, "#2f66ae"), (.40, "#5a9cd8"), (.24, "#8fc8ec"), (.12, "#cde8f8")])
    for x, y, s, ar in ((.13, .285, .034, 1), (-.16, .255, .040, -1), (.36, .250, .036, -1), (-.42, .290, .034, 1), (.58, .285, .034, 1), (-.02, .205, .030, 1), (.24, .190, .028, 1), (-.32, .190, .030, -1), (.47, .185, .028, 1), (-.58, .195, .030, 1)): awan(K, x, y, s * 1.32, "#fbfeff", "#cfa64c", .95, ar)
    for x, y, s, d, k in ((.055, .400, .040, 18, .6), (-.10, .455, .032, -14, .2), (.30, .415, .036, -20, .8), (-.33, .410, .038, 22, .5), (.50, .440, .034, 12, .3), (-.53, .430, .034, -16, .8)): burung(K, x, y, s * 1.25, d, "#f2faff", .92, k)
    return K.beku()
def sarung():
    """x = keliling (0-1), y = panjang 0-.70 m"""
    K = Kanvas(0, .12, 0, .72, 1700); K.dasar([(.72, "#244e92"), (.30, "#3a78c2"), (0, "#a6d6f2")])
    for x, y, s, ar in ((.03, .16, .016, 1), (.09, .24, .015, -1), (.03, .34, .014, 1), (.09, .44, .014, -1)): awan(K, x, y, s, "#f4fbff", "#d9b25a", .95, ar)
    for x, y, d in ((.09, .11, 80), (.03, .53, 90), (.09, .60, 70)): burung(K, x, y, .020, d, "#eef8ff", .95, .5)
    return K.beku()
