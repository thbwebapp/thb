# lukisan.py - motif daun, lambang dada, dan serat pelindung Sumire
from lukis import *; import lukis
P2 = lambda *a: np.array(a, float)
def daun(K, x, y, a, l, w_, w, al=.9, tulang=None):
    """sehelai daun: pangkal (x, y), arah a derajat"""
    d = P2(math.cos(math.radians(a)), math.sin(math.radians(a))); n = P2(-d[1], d[0]); p = P2(x, y); K.bidang([p, p + d * l * .30 + n * w_, p + d * l * .62 + n * w_ * .82, p + d * l, p + d * l * .62 - n * w_ * .82, p + d * l * .30 - n * w_], w, al); tulang and K.garis([p, p + d * l * .92], [w_ * .16, w_ * .05], tulang, al, False)
def ranting(K, x, y, a, n, l, w, tl, lengkung_=14, w_=.30, al=.85):
    """ranting berdaun berselang-seling"""
    p = P2(x, y); L_ = [p]
    for i in range(n): r = math.radians(a + lengkung_ * i); p = p + P2(math.cos(r), math.sin(r)) * l * .62; L_.append(p)
    K.garis(L_, [.0014, .0007], tl, al)
    for i, q in enumerate(L_[1:]): daun(K, *q, a + lengkung_ * i + (52 if i % 2 else -52), l * (1 - .05 * i), l * w_, w, al, tl)
    daun(K, *L_[-1], a + lengkung_ * n, l, l * w_, w, al, tl)
def motif(dasar_, daun_, urat, benih=3, n=16, besar=.024, ppm=1500):
    """ubin .30 x .30 m yang bersambung: ranting daun tersebar"""
    K = Kanvas(0, .30, 0, .30, ppm); K.dasar([(.30, dasar_), (0, dasar_)]); g = np.random.default_rng(benih); k = int(math.sqrt(n))
    for i in range(k):
        for j in range(k):
            x, y, a = (i + .5 + .5 * (j % 2) + g.uniform(-.14, .14)) * .30 / k, (j + .5 + g.uniform(-.14, .14)) * .30 / k, g.uniform(0, 360)
            for dx in (-.30, 0, .30):
                for dy in (-.30, 0, .30): ranting(K, x + dx, y + dy, a, 3, besar * (.85 + .3 * ((i + j) % 2)), daun_, urat, 16 if (i + j) % 2 else -16)
    return K.beku()
def lambang():
    """lambang daun di dada: x -.10..+.10, y 1.00..1.16 (putih = tertutup daun, kanal biru = urat)"""
    K = Kanvas(-.10, .10, 1.00, 1.16, 2600); K.dasar([(1.16, "#000000"), (1.0, "#000000")])
    for a, l, w_ in ((18, .062, .0100), (162, .062, .0100), (44, .064, .0110), (136, .064, .0110), (68, .062, .0110), (112, .062, .0110), (90, .066, .0110)): daun(K, 0, 1.040, a, l, w_, "#ffffff", 1, "#808080")
    return K.beku()
