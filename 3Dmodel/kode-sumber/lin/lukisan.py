# lukisan.py - motif bambu emas Lin
from lukis import *; import lukis
EM, ET = "#a8914f", "#8b773c"
def daun(K, x, y, a, l, w, c=EM, al=.9):
    """sehelai daun bambu: pangkal (x, y), arah a derajat, panjang l, lebar w"""
    d, n = A(math.cos(math.radians(a)), math.sin(math.radians(a))), A(-math.sin(math.radians(a)), math.cos(math.radians(a))); p = A(x, y)[:2]; d, n = d[:2], n[:2]; K.bidang([p, p + d * l * .30 + n * w, p + d * l * .65 + n * w * .7, p + d * l, p + d * l * .60 - n * w * .75, p + d * l * .25 - n * w * .7], c, al); K.garis([p, p + d * l * .85], [w * .12, w * .05], ET, .8 * al, False)
def rumpun(K, x, y, s, arah_=(-150, -120, -85, -50, 170), c=EM, al=.9):
    for i, a in enumerate(arah_): daun(K, x, y, a, s * (1.0 - .10 * abs(i - 2)), s * .12, c, al)
def batang(K, P, w, c=EM, al=.9, ruas=5):
    """batang bambu beruas dari titik P[0] ke P[1]"""
    a, b = A(*P[0])[:2], A(*P[1])[:2]; d = (b - a) / np.linalg.norm(b - a); n = A(-d[1], d[0])[:2]
    for i in range(ruas): p, q = a + (b - a) * (i / ruas + .008), a + (b - a) * ((i + 1) / ruas - .008); K.bidang([p + n * w, (p + q) / 2 + n * w * .82, q + n * w, q - n * w, (p + q) / 2 - n * w * .82, p - n * w], c, al, False); K.garis([q + n * w * 1.5, q - n * w * 1.5], w * .30, ET, al, False)
def ranting(K, P, r=.0012, c=EM, al=.9): K.garis(P, [r, r * .5], c, al)
HJ = [(1.20, "#568571"), (1.02, "#517f6c"), (.90, "#497362"), (.66, "#476f5e")]
def dada():
    K = Kanvas(-.19, .19, .84, 1.20, 2400); K.dasar(HJ); lipatan_gelap(K, [([(-.030, 1.00), (.010, 1.005), (.050, .995)], .010), ([(-.050, .975), (-.010, .965), (.030, .97)], .008), ([(.085, 1.04), (.100, 1.00), (.105, .96)], .008)], "#24503f", .45, "#1d4334")
    batang(K, [(.108, 1.150), (.070, .940)], .0042, ruas=6); ranting(K, [(.098, 1.090), (.075, 1.072)]); rumpun(K, .078, 1.074, .040, (-160, -125, -95, 175)); ranting(K, [(.096, 1.084), (.116, 1.100)]); rumpun(K, .114, 1.098, .030, (60, 20, -20, -60)); ranting(K, [(.080, 1.000), (.055, .985)]); rumpun(K, .056, .986, .036, (-170, -140, -105, 165)); ranting(K, [(.078, .985), (.100, .995)]); rumpun(K, .098, .994, .028, (50, 10, -35, -75)); rumpun(K, .104, 1.135, .024, (-170, -130, 10, -40)); return K.beku()
def punggung():
    """seperti terlihat dari belakang: bambu di sisi kiri tokoh (x negatif di kanvas)"""
    K = Kanvas(-.19, .19, .84, 1.20, 2400); K.dasar(HJ); lipatan_gelap(K, [([(-.020, 1.00), (.030, .99), (.070, 1.01)], .009), ([(.060, .97), (.090, .985)], .008)], "#24503f", .45, "#1d4334"); batang(K, [(-.102, 1.150), (-.060, .940)], .0042, ruas=6); rumpun(K, -.090, 1.090, .040, (-20, -60, -95, 10, 160)); rumpun(K, -.080, 1.030, .036, (-150, -110, -70, -25, 165)); rumpun(K, -.066, .975, .034, (20, -20, -70, -120, 170)); rumpun(K, -.098, 1.130, .026, (-30, -80, -150, 20)); return K.beku()
def panel():
    """bidang panel bawahan: u 0-1 melintang, v 0-1 ke bawah -> x = u * .30, y = -v * .20"""
    K = Kanvas(0, .30, -.20, 0, 2200); K.dasar([(0, "#4d7866"), (-.10, "#507d6a"), (-.20, "#476f5e")]); batang(K, [(.230, -.010), (.196, -.190)], .0046, ruas=5); ranting(K, [(.216, -.100), (.180, -.120)]); rumpun(K, .182, -.120, .046, (-175, -145, -110, 165)); rumpun(K, .206, -.075, .036, (30, -10, -50)); rumpun(K, .202, -.150, .034, (-160, -120, -20, 25)); return K.beku()
def panel_blk():
    K = Kanvas(0, .30, -.20, 0, 2200); K.dasar([(0, "#4d7866"), (-.10, "#507d6a"), (-.20, "#476f5e")]); batang(K, [(.078, -.010), (.052, -.190)], .0046, ruas=5); batang(K, [(.052, -.06), (.076, -.190)], .0030, ruas=4, al=.7); rumpun(K, .070, -.110, .048, (25, -10, -45, 160, -160)); rumpun(K, .060, -.155, .036, (10, -30, -150, 165))
    for q in (0, 1): K.garis([(.262, -.150), (.272, -.166), (.262, -.176), (.250, -.166), (.256, -.156)], .0014, EM, .9); K.garis([(.236, -.180), (.250, -.172), (.262, -.182), (.276, -.170)], .0014, EM, .9)
    return K.beku()
