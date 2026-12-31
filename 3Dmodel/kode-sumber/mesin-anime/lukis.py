# lukis.py - warna: cat polos, kanvas bermotif, fungsi warna, wajah, rambut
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
def acak(b): global rng; rng = np.random.default_rng(b)                  # ulangi pola acak yang sama
def gelap(h, k=.7, geser=None):
    """warna lebih gelap / terang (k > 1), geser = campuran ke warna lain (hex, 0-1)"""
    c = np.clip(rgb(h) * k, 0, 1); c = c if geser is None else c * (1 - geser[1]) + rgb(geser[0]) * geser[1]; return "#%02x%02x%02x" % tuple(int(round(x * 255)) for x in c)

# ---------------------------------------------------------------- daftar cat
def cat_polos(**w):
    """cat_polos(jaket="#2b4a7a", sol="#ffffff") : satu warna rata per nama"""
    TK.POLOS.update(w)
def cat_fungsi(nama, f):
    """f(P, N, b) -> warna (n, 3) atau (warna, pijar); P = titik permukaan (m, tubuh baku), N = normal, b = bagian. Dipanggang ke tekstur."""
    TK.LUKIS[nama] = f
def cat_kanvas(nama, depan, belakang=None, batas=.30):
    """tempel Kanvas dari depan (x, y) dan belakang (x dicermin: gambarlah seperti terlihat dari belakang)"""
    def f(P, N, b):
        x, y = P[:, 0], P[:, 1]; t = sst(N[:, 2], -batas, batas) if belakang is not None else np.ones(len(P)); B = belakang or depan; return lerp(B.contoh(-x, y), depan.contoh(x, y), t), lerp(B.contoh(-x, y, 1), depan.contoh(x, y, 1), t)
    TK.LUKIS[nama] = f
def cat_putar(nama, K, jari=.17, zc=0.0):
    """tempel Kanvas melingkar (rok, sabuk): x kanvas = sudut * jari; 0 = depan"""
    def f(P, N, b): u = np.arctan2(P[:, 0], P[:, 2] - zc) * jari; return K.contoh(u, P[:, 1]), K.contoh(u, P[:, 1], 1)
    TK.LUKIS[nama] = f
def pijar(**w): TK.PIJAR.update({n: tuple(rgb(v) * k) for n, (v, k) in w.items()})          # pijar(permata=("#30ffe0", .4))
def bahan(jenis, *nama): TK.KILAP.update({n: jenis for n in nama})         # jenis: "kilap" (logam, permata), "licin" (kulit sepatu, topeng), "cahaya" (menyala), "tipis" (kain tembus pandang; beri garis=0 dan pinggir padat)
def rona(nama, f): TK.MOD[nama] = f                                       # f(V, N) -> pengali warna (n, 3) per titik: gradasi halus tanpa tekstur
def rona_tegak(nama, y0, w0, y1, w1): rona(nama, lambda V, N: lerp(A(*np.broadcast_to(w0, 3)), A(*np.broadcast_to(w1, 3)), sst(V[:, 1], y0, y1)))          # w = pengali, angka atau (r, g, b)
def garis_tipis(d, r=.0007): return np.clip(1 - np.abs(d) / r, 0, 1)      # garis gambar tipis pada d = 0
def lipatan_gelap(K, L, w="#0f3a4e", a=.34, w2="#0c2434"):
    """bayangan lipatan gaya kartun: L = [(titik, lebar), ...]"""
    for P, r in L: K.garis(P, [0, r, r * .8, 0], w, a, blur=.0007); K.garis(P, [0, .0010, .0008, 0], w2, .55)

# ---------------------------------------------------------------- rambut
def warna_rambut(atas="#2c3a66", ujung=None, y_ujung=1.263, lembut=.021, kilau=None, y_bawah=1.16, kilau_y=1.418, serat=1.0, sorot=None):
    """atas = warna utama; ujung = warna ujung (gradasi), berubah di tinggi y_ujung; kilau = warna cincin cahaya; y_bawah = ujung rambut terendah (rambut panjang: samakan dengan y rambut_belakang - .02); sorot = warna helai selang-seling"""
    TK.RAMBUT = dict(y1=1.52, y0=min(1.16, y_bawah)); TK.POLOS.setdefault("ikat_rambut", gelap(atas, .5)); N_, W_, Hh = 8, 1024, 1024; pj = 1.52 - TK.RAMBUT["y0"]; y = 1.52 - (np.arange(Hh) + .5) / Hh * pj; im = np.zeros((Hh, W_, 3)); w = W_ // N_; from scipy.ndimage import gaussian_filter1d as gf; kilau = kilau or gelap(atas, 1.7, ("#ffffff", .30))
    for k in range(N_):
        u = (np.arange(w) + .5) / w; f1 = gf(rng.normal(size=w * 3), 3.0)[w:2 * w]; f2 = gf(rng.normal(size=w * 3), 9)[w:2 * w]; f1 /= f1.std(); f2 /= f2.std(); Y = y[:, None]; at = sorot if sorot and k % 4 == 1 else atas; C = np.broadcast_to(ramp(sst(Y, 1.27, 1.50), [(0, gelap(at, .92)), (.55, at), (1, gelap(at, .92))]), (Hh, w, 3))
        if ujung: s_ = max(1, pj / .36); yt = y_ujung + (.009 * f1 + .010 * f2 + .012 * np.cos((u - .5) * TAU)) * s_; t = sst(yt[None] - Y, -lembut * s_, lembut * s_); tl = lerp(np.broadcast_to(rgb(gelap(ujung, .84)), (Hh, w, 3)), rgb(ujung), np.broadcast_to(sst(y_ujung - .028 - Y, -.02, .03), (Hh, w))); C = lerp(C, tl, np.broadcast_to(t, (Hh, w)))
        C = C * np.clip(1 + (.055 * f1 + .05 * f2) * serat, .8, 1.2)[None, :, None]; ed = np.minimum(u, 1 - u); C = C * (.72 + .28 * sst(ed, 0, .13))[None, :, None]
        for _ in range(3): u0, ww = rng.uniform(.15, .85), rng.uniform(.006, .016); C = C * (1 - .45 * serat * np.exp(-((u + .02 * np.sin(k)) - u0) ** 2 / ww ** 2))[None, :, None]
        hy = kilau_y + .006 * f2; hh = np.clip(.011 + .008 * f1, .001, .03); g = np.exp(-np.abs((Y - hy[None]) / hh[None]) ** 3) * np.clip(.5 + .45 * f1, 0, 1)[None] * sst(ed, .08, .25)[None]; im[:, k * w:(k + 1) * w] = lerp(C, rgb(kilau), np.clip(g * .75, 0, 1))
    TK.RAMBUT["im"] = np.clip(im, 0, 1); return TK.RAMBUT["im"]

# ---------------------------------------------------------------- wajah: lihat muka.py
from muka import wajah, acak_wajah, kulit_rata, garis_mata_, Y_MULUT
