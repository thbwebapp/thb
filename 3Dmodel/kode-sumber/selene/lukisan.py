# lukisan.py - sulaman perak Selene: rangkaian bulan sabit, sulur sudut jubah, sulur panel depan
from lukis import *; import lukis
PR, PR2 = "#a3a7ba", "#7f84a0"; NV = [(1.20, "#353b5a"), (1.00, "#323857"), (.84, "#2d3350")]
P2 = lambda *a: np.array(a, float)
def bulan(K, x, y, r, a, w=PR, tipis=.62, al=.95):
    """bulan sabit: jari-jari r, terbuka ke arah a derajat"""
    d = P2(math.cos(math.radians(a)), math.sin(math.radians(a))); c = P2(x, y); t = np.radians(np.linspace(52, 308, 26)); f = lambda q, o, R: c + d * o + R * P2(math.cos(math.radians(a) + q), math.sin(math.radians(a) + q)); A_ = [f(q, 0, r) for q in t]; B_ = [f(q, r * .34, r * tipis * 1.18) for q in np.radians(np.linspace(300, 60, 26))]; K.bidang(A_ + B_, w, al, False)
def bintang(K, x, y, r, w=PR, al=.95, n=4, a0=90): q = [P2(x + math.cos(math.radians(a0 + 180 * i / n)) * (r if i % 2 == 0 else r * .26), y + math.sin(math.radians(a0 + 180 * i / n)) * (r if i % 2 == 0 else r * .26)) for i in range(2 * n)]; K.bidang(q, w, al, False)
def daun(K, x, y, a, l, w_, w=PR, al=.9): d = P2(math.cos(math.radians(a)), math.sin(math.radians(a))); n = P2(-d[1], d[0]); p = P2(x, y); K.bidang([p, p + d * l * .35 + n * w_, p + d * l, p + d * l * .35 - n * w_], w, al)
def sulur(K, P, r=.0017, w=PR, al=.92): K.garis(P, [r * .4, r, r, r * .3], w, al)
def dada():
    K = Kanvas(-.19, .19, .84, 1.20, 2600); K.dasar(NV); lipatan_gelap(K, [([(-.060, .985), (-.020, .975), (.020, .985)], .008), ([(.050, .955), (.075, .985), (.080, 1.02)], .007), ([(-.085, 1.02), (-.090, .98), (-.080, .94)], .007)], "#1b2140", .5, "#151a33")
    for s in (-1, 1): K.garis([(s * .062, 1.075), (s * .058, 1.02), (s * .052, .96), (s * .056, .90)], .0009, "#171c36", .8)
    K.garis([(.004, 1.098), (-.016, 1.045), (-.034, .985), (-.050, .925), (-.056, .88)], .0030, "#8f94ab", .95); K.garis([(.004, 1.098), (-.016, 1.045), (-.034, .985), (-.050, .925), (-.056, .88)], .0008, "#5b607c", .8)
    sulur(K, [(.082, 1.098), (.070, 1.062), (.040, 1.040), (.018, 1.010), (.010, .975), (-.008, .945), (-.014, .915)]); bulan(K, .066, 1.074, .0155, 20); bulan(K, .034, 1.026, .0135, -30); bulan(K, .010, .982, .0120, 200); bulan(K, -.006, .940, .0100, -20); bintang(K, -.014, .910, .0110)
    for P_ in ([(.070, 1.062), (.084, 1.050), (.088, 1.034), (.078, 1.030)], [(.040, 1.040), (.052, 1.020), (.048, 1.006), (.038, 1.012)], [(.018, 1.010), (.000, 1.016), (-.006, 1.004), (.004, .998)], [(.010, .975), (.028, .966), (.032, .952), (.022, .950)], [(-.008, .945), (-.024, .944), (-.028, .932), (-.018, .930)]): sulur(K, P_, .0014)
    for x, y, a in ((.056, 1.052, 140), (.028, 1.032, 60), (.022, .990, 10), (.000, .962, 170), (-.012, .926, 215), (.080, 1.088, 100)): daun(K, x, y, a, .012, .0026)
    return K.beku()
def sudut():
    """sulaman sudut jubah: x = jarak dari tepi tegak, y = jarak dari ujung bawah (m)"""
    K = Kanvas(0, .15, 0, .20, 2200); K.dasar([(.2, "#000000"), (0, "#000000")]); W_ = "#ffffff"
    for r in (.0135,): K.garis([(.030 + r * math.cos(q), .032 + r * math.sin(q)) for q in np.linspace(0, TAU, 26)], .0034, W_, 1, False)
    K.garis([(.014, .125), (.020, .092), (.036, .066), (.034, .048)], [.001, .0032, .0034, .0024], W_); K.garis([(.044, .034), (.062, .046), (.084, .040), (.110, .020)], [.0024, .0034, .0030, .0010], W_); K.garis([(.036, .066), (.050, .064), (.054, .054), (.046, .050)], .0024, W_); K.garis([(.062, .046), (.062, .060), (.072, .064), (.078, .056)], .0024, W_)
    for x, y, a, l in ((.052, .082, 62, .026), (.018, .094, 50, .012), (.084, .040, 60, .012)): daun(K, x, y, a, l, .0042, W_, 1)
    return K.beku()
def panel():
    """panel depan: x = -.10..+.10, y = 0 (ujung lancip) .. .34"""
    K = Kanvas(-.12, .12, 0, .36, 1900); K.dasar([(.36, "#000000"), (0, "#000000")]); W_ = "#ffffff"
    for s in (-1, 1):
        m = lambda L_: [(s * x, y) for x, y in L_]; K.garis(m([(.000, .040), (.022, .062), (.044, .070), (.052, .092), (.040, .104), (.032, .092), (.040, .084)]), [.001, .0032, .0034, .0032, .0028, .0024, .0010], W_); K.garis(m([(.044, .076), (.050, .120), (.036, .150), (.044, .178), (.052, .196)]), [.001, .0030, .0030, .0026, .0008], W_); K.garis(m([(.008, .050), (.016, .078), (.010, .094)]), [.0026, .0028, .0008], W_); daun(K, s * .040, .150, 90 + s * 40, .018, .0036, W_, 1); daun(K, s * .046, .126, 90 - s * 40, .015, .0034, W_, 1)
    daun(K, 0, .056, 90, .034, .0052, W_, 1); return K.beku()
