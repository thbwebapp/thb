# lemari.py - lemari kostum: potongan baju, motif, dan setelan siap pakai untuk kostum.py (5 kostum per tokoh)
# Pakai: from lemari import *; from tokoh import *   lalu KOSTUM = [...] (contoh di contoh/narumi/kostum.py). Semua cat bernama "k_..." supaya tidak bentrok dengan cat baju asli.
from baju_tempur import *; import skia
from PIL import Image as _Im
# ================================================================= motif
def _pt(f, n=40, a=0, b=TAU): return [f(t) for t in np.linspace(a, b, n)]
def _daun(r=1, l=.42): return [(l * r * sin(pi_ * t) ** .85 * s, r * (1 - 2 * t)) for s, T in ((1, np.linspace(0, 1, 18)), (-1, np.linspace(1, 0, 18))) for t in T]
pi_ = math.pi
def ikon(jenis):
    """motif berukuran satuan (-1..1, y ke atas): daftar (titik poligon, 0 = warna utama | 1 = warna kedua)"""
    P = []; ad = lambda q, w=0: P.append((q, w)); lk = lambda x, y, r, w=0, ry=None: ad(_pt(lambda t: (x + r * cos(t), y + (ry or r) * sin(t)), 26), w); pt = lambda q, d, s=1, x=0, y=0: [(x + s * (a * cos(rad(d)) - b * sin(rad(d))), y + s * (a * sin(rad(d)) + b * cos(rad(d)))) for a, b in q]
    if jenis == "daun": ad(pt(_daun(), 18)); ad(pt([(-.03, -1.25), (.03, -1.25), (.02, .7), (-.02, .7)], 18), 1); [ad(pt([(0, y), (s * .30, y + .26), (s * .28, y + .30), (0, y + .07)], 18), 1) for y in (-.55, -.15, .25) for s in (-1, 1)]
    elif jenis == "maple": R_ = [(90, 1), (68, .52), (50, .86), (38, .40), (12, .84), (-8, .36), (-34, .56), (-62, .26), (-84, .30)]; q = [(r * cos(rad(a)), r * sin(rad(a))) for a, r in R_]; ad(q + [(-x, y) for x, y in q[::-1]]); ad([(-.035, -.95), (.035, -.95), (.02, .3), (-.02, .3)], 1)
    elif jenis in ("bunga", "melati", "sakura"):
        n = 6 if jenis == "melati" else 5; l = .34 if jenis == "melati" else .46
        for k in range(n): q = _daun(.5, l * 1.05); q = [(x * (1.25 if jenis != "melati" else 1), y - (.13 * (1 - abs(x) / .12) if jenis == "sakura" and y > .40 and abs(x) < .12 else 0)) for x, y in q]; ad(pt([(x, y + .52) for x, y in q], 360 * k / n))
        lk(0, 0, .19, 1); [lk(.33 * cos(rad(90 + 360 * (k + .5) / n)), .33 * sin(rad(90 + 360 * (k + .5) / n)), .045, 1) for k in range(n)]
    elif jenis == "bintang": ad([((1, .27, .58, .27)[k % 4] * cos(rad(90 + 22.5 * k)), (1, .27, .58, .27)[k % 4] * sin(rad(90 + 22.5 * k))) for k in range(16)]); lk(0, 0, .14, 1)          # delapan sinar
    elif jenis == "bintang5": ad([((1 if k % 2 == 0 else .44) * cos(rad(90 + 36 * k)), (1 if k % 2 == 0 else .44) * sin(rad(90 + 36 * k))) for k in range(10)])
    elif jenis == "bulan": ad([(cos(t), sin(t)) for t in np.linspace(rad(50), rad(310), 30)] + [(.38 + .80 * cos(t), .80 * sin(t)) for t in np.linspace(rad(286), rad(74), 26)]); [lk(x, y, r, 1) for x, y, r in ((.52, .34, .09), (.74, -.06, .13), (.46, -.34, .07))]
    elif jenis == "petir": ad([(.15, 1), (-.58, -.10), (-.08, -.06), (-.30, -1), (.58, .22), (.10, .18), (.46, 1)])
    elif jenis == "nada": lk(-.42, -.70, .30, 0, .22); lk(.46, -.52, .30, 0, .22); ad([(-.22, -.7), (-.12, -.7), (-.12, .72), (-.22, .72)]); ad([(.66, -.5), (.76, -.5), (.76, .92), (.66, .92)]); ad([(-.22, .72), (.76, .94), (.76, .62), (-.22, .40)])
    elif jenis == "gerigi": ad([((1 if (k // 2) % 2 == 0 else .76) * cos(TAU * k / 32), (1 if (k // 2) % 2 == 0 else .76) * sin(TAU * k / 32)) for k in range(32)]); lk(0, 0, .36, 1)
    elif jenis == "bulu": ad(pt(_daun(1, .30), -28)); ad(pt([(-.03, -1.3), (.03, -1.3), (.015, .8), (-.015, .8)], -28), 1); [ad(pt([(0, y), (s * .34, y + .20), (s * .34, y + .25), (0, y + .06)], -28), 1) for y, s in ((-.35, 1), (.05, -1), (.30, 1))]
    elif jenis == "api": ad([(0, 1), (.10, .55), (.42, .30), (.62, -.12), (.55, -.62), (.22, -.96), (-.22, -.96), (-.58, -.62), (-.60, -.10), (-.42, .22), (-.34, -.06), (-.18, .10), (-.22, .55)]); ad([(.02, .20), (.26, -.22), (.26, -.60), (.02, -.82), (-.24, -.62), (-.22, -.30), (-.06, -.24)], 1)
    elif jenis == "tapak": lk(0, -.32, .50, 0, .42); [lk(x, y, .20, 0, .25) for x, y in ((-.62, .22), (-.24, .60), (.24, .60), (.62, .22))]
    elif jenis == "awan": [lk(x, y, r) for x, y, r in ((-.55, -.12, .34), (-.12, .16, .46), (.42, -.02, .40), (.78, -.22, .22))]; ad([(-.86, -.42), (.98, -.42), (.98, -.18), (-.86, -.18)]); ad(_pt(lambda t: (-.12 + (.30 - .035 * t) * cos(t), .10 + (.30 - .035 * t) * sin(t)), 40, 0, 6) + _pt(lambda t: (-.12 + (.24 - .035 * t) * cos(t), .10 + (.24 - .035 * t) * sin(t)), 40, 6, 0), 1)
    elif jenis == "bambu": [ad([(-.09, y), (.09, y), (.07, y + .56), (-.07, y + .56)]) for y in (-1, -.38, .24)]; [ad(pt(_daun(.46, .26), d, 1, x, y)) for d, x, y in ((-62, .46, .16), (58, -.42, -.36), (-40, .34, .74), (46, -.30, .62))]
    elif jenis == "perisai": ad([(-.72, .82), (0, 1), (.72, .82), (.70, .02), (.42, -.62), (0, -1), (-.42, -.62), (-.70, .02)]); ad([(x * .50, y * .50 + .16) for x, y in ikon("bintang5")[0][0]], 1)
    elif jenis == "sayap": [ad(pt(_daun(l, .24), d, 1, s * x, y)) for s in (-1, 1) for l, d, x, y in ((.60, -s * 58, .50, .30), (.50, -s * 76, .46, .02), (.40, -s * 96, .38, -.24))]; lk(0, .02, .13, 1)
    elif jenis == "lentera": ad(_pt(lambda t: (.62 * cos(t), .66 * sin(t)), 30)); ad([(-.34, .58), (.34, .58), (.34, .76), (-.34, .76)], 1); ad([(-.34, -.58), (.34, -.58), (.34, -.76), (-.34, -.76)], 1); [ad([(x - .025, -.52), (x + .025, -.52), (x * 1.0 + .025, .52), (x - .025, .52)], 1) for x in (-.22, .22)]; ad([(-.03, .76), (.03, .76), (.03, 1.05), (-.03, 1.05)], 1); ad([(-.03, -.76), (.03, -.76), (.03, -1.1), (-.03, -1.1)], 1)
    elif jenis == "angin": 
        for y, l, s in ((.34, .95, 1), (-.10, .80, -1), (-.52, .60, 1)): q = [(-l + 1.45 * l * t, y) for t in np.linspace(0, 1, 10)] + [(.45 * l + (.27 - .022 * t) * sin(t), y + s * (.27 - (.27 - .022 * t) * cos(t))) for t in np.linspace(.2, 5.2, 26)]; q = np.array(q); n_ = np.gradient(q, axis=0); n_ = np.stack([-n_[:, 1], n_[:, 0]], 1) / np.maximum(np.linalg.norm(n_, axis=1, keepdims=True), 1e-6) * (.055 * np.sin(np.linspace(.15, 3.0, len(q))))[:, None]; ad([*map(tuple, q + n_), *map(tuple, (q - n_)[::-1])])
    elif jenis == "es": 
        for k in range(6): ad(pt([(-.045, 0), (.045, 0), (.045, 1), (-.045, 1)], 60 * k)); [ad(pt([(0, y), (s * .28, y + .24), (s * .28, y + .33), (0, y + .10)], 60 * k)) for y in (.34, .60) for s in (-1, 1)]
    elif jenis == "titik": lk(0, 0, .5)
    elif jenis == "belah": ad([(0, 1), (.62, 0), (0, -1), (-.62, 0)]); ad([(0, .45), (.28, 0), (0, -.45), (-.28, 0)], 1)
    elif jenis == "ratu": ad([(-.8, -.5), (.8, -.5), (.95, .55), (.42, .02), (0, .85), (-.42, .02), (-.95, .55)]); ad([(-.8, -.72), (.8, -.72), (.8, -.56), (-.8, -.56)], 1)
    elif jenis == "ular": ad([(.0, 1), (.55, .5), (.72, -.1), (.42, -.75), (0, -1), (-.42, -.75), (-.72, -.1), (-.55, .5)]); ad([(0, .55), (.22, 0), (0, -.6), (-.22, 0)], 1)
    else: raise SystemExit(f"PERBAIKI: motif '{jenis}' tidak ada")
    return P
class _Cap:
    """gambar kecil berlatar bening (RGBA) dari ikon"""
    def __init__(s, w_m, h_m, px): s.w, s.h = w_m, h_m; s.k = px / max(w_m, h_m); s.S = skia.Surface(max(2, int(w_m * s.k)), max(2, int(h_m * s.k))); s.c = s.S.getCanvas(); s.c.clear(skia.ColorTRANSPARENT); s.c.scale(s.S.width() / w_m, -s.S.height() / h_m); s.c.translate(0, -h_m)
    def bidang(s, P, w, a=1.0): q = skia.Path(); q.moveTo(*map(float, P[0])); [q.lineTo(*map(float, p)) for p in P[1:]]; q.close(); s.c.drawPath(q, skia.Paint(AntiAlias=True, Color4f=skia.Color4f(*rgb(w), a)))
    def cap(s, jenis, x, y, r, d, w, w2, a=1.0):
        for P, k in ikon(jenis): s.bidang([(x + r * (p * cos(rad(d)) - q * sin(rad(d))), y + r * (p * sin(rad(d)) + q * cos(rad(d)))) for p, q in P], w2 if k else w, a)
    def beku(s): im = np.asarray(s.S.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)).astype(np.float32) / 255; s.im = im; return s
    def ambil(s, u, v, ulang):
        H_, W_ = s.im.shape[:2]; x, y = u / s.w * W_ - .5, (1 - v / s.h) * H_ - .5; i, j = np.floor(x).astype(int), np.floor(y).astype(int); a, b = (x - i)[:, None], (y - j)[:, None]
        def px(ii, jj): return s.im[jj % H_, ii % W_] if ulang else s.im[np.clip(jj, 0, H_ - 1), np.clip(ii, 0, W_ - 1)] * ((jj >= 0) & (jj < H_) & (ii >= 0) & (ii < W_))[:, None]
        q = (px(i, j) * (1 - a) + px(i + 1, j) * a) * (1 - b) + (px(i, j + 1) * (1 - a) + px(i + 1, j + 1) * a) * b; al = q[:, 3]; return q[:, :3] / np.maximum(al, 1e-4)[:, None] if 0 else q[:, :3], al
def pola(jenis, w="#ffffff", w2=None, r=.012, jarak=.052, benih=3, a=1.0, putar=40):
    """motif berulang -> f(u, v) = (warna, kepekatan). Ikon tersebar (daun, maple, bunga, melati, sakura, bintang, bintang5, bulan, petir, nada, gerigi, bulu, api, tapak, awan, bambu, perisai, sayap, lentera, angin, es, titik, belah, ratu, ular) atau motif penuh: kawung, parang, mega, songket, ombak, kotak, garis, sisik, truntum"""
    w2 = w2 or w; g = np.random.default_rng(benih)
    if jenis in ("kawung", "parang", "mega", "songket", "ombak", "kotak", "garis", "sisik", "truntum"):
        T = jarak; K = _Cap(T, T, 220); rl = lambda P, w_, a_=1.0: [K.bidang([(x + dx * T, y + dy * T) for x, y in P], w_, a_) for dx in (-1, 0, 1) for dy in (-1, 0, 1)]; pt = lambda q, d, x, y, s: [(x + s * (p * cos(rad(d)) - z * sin(rad(d))), y + s * (p * sin(rad(d)) + z * cos(rad(d)))) for p, z in q]
        if jenis == "kawung":
            for d in (45, 135, 225, 315): e = T * .245; x, y = T / 2 + e * cos(rad(d)), T / 2 + e * sin(rad(d)); q = [(.60 * cos(t), .92 * sin(t)) for t in np.linspace(0, TAU, 26)]; rl(pt(q, d - 90, x, y, T * .235), w); rl(pt(q, d - 90, x, y, T * .165), w2, .55); rl(pt([(.10 * p, .5 * z) for p, z in q], d - 90, x, y, T * .20), w)
            rl(pt([(cos(t), sin(t)) for t in np.linspace(0, TAU, 14)], 0, 0, 0, T * .045), w); rl(pt([(cos(t), sin(t)) for t in np.linspace(0, TAU, 14)], 0, T / 2, T / 2, T * .030), w)
        elif jenis == "parang":
            for k in range(-1, 3): 
                x0 = k * T / 2; q = [(x0 + t * T + T * .055 * sin(TAU * 2 * t), t * T) for t in np.linspace(-.1, 1.1, 40)]; lb = T * .085; rl([(x - lb, y) for x, y in q] + [(x + lb, y) for x, y in q[::-1]], w); q2 = [(x + T * .25, y) for x, y in q]; rl([(x - lb * .18, y) for x, y in q2] + [(x + lb * .18, y) for x, y in q2[::-1]], w2)
            for k in range(2): 
                for j in range(4): x = (k * .5 + j * .25 + .25) * T; y = j * .25 * T + T * .125; rl(pt([(0, .5), (.3, 0), (0, -.5), (-.3, 0)], 0, x, y, T * .075), w2)
        elif jenis == "mega":
            for x, y, s in ((.28, .30, 1), (.78, .80, 1)):
                for i, (rr, w_) in enumerate(((.27, w2), (.215, w), (.16, w2), (.105, w), (.05, w2))): [rl([(T * x + T * rr * cos(t) + T * dx * rr, T * y + T * rr * .62 * sin(t) + T * dy * rr) for t in np.linspace(0, TAU, 24)], w_) for dx, dy in ((0, 0), (-.72, -.22), (.72, -.22))]
        elif jenis == "songket": 
            for x, y in ((.5, .5), (0, 0)): [rl([(T * x + T * k * a_, T * y + T * k * b_) for a_, b_ in ((0, 1), (1, 0), (0, -1), (-1, 0))], w_) for k, w_ in ((.42, w), (.36, w2), (.27, w), (.17, w2), (.09, w))]
        elif jenis == "ombak": [[rl([(T * x + T * k * cos(t), T * y + T * k * sin(t)) for t in np.linspace(0, TAU, 40)], w_) for k, w_ in ((.50, w), (.44, w2), (.36, w), (.30, w2), (.20, w), (.14, w2))] for y, X in ((1.0, (0, 1)), (.75, (.5,)), (.5, (0, 1)), (.25, (.5,)), (0, (0, 1))) for x in X]
        elif jenis == "kotak": K.bidang([(0, 0), (T * .34, 0), (T * .34, T), (0, T)], w, .55); K.bidang([(0, 0), (T, 0), (T, T * .34), (0, T * .34)], w, .55); [K.bidang([(T * x, 0), (T * (x + .03), 0), (T * (x + .03), T), (T * x, T)], w2, .8) for x in (.62, .70)]; [K.bidang([(0, T * x), (T, T * x), (T, T * (x + .03)), (0, T * (x + .03))], w2, .8) for x in (.62, .70)]
        elif jenis == "garis": K.bidang([(0, 0), (T * .30, 0), (T * .30, T), (0, T)], w); K.bidang([(T * .60, 0), (T * .66, 0), (T * .66, T), (T * .60, T)], w2)
        elif jenis == "sisik": [rl([(T * x + T * k * a_, T * y + T * k * b_) for a_, b_ in ((0, .62), (.5, .12), (.38, -.36), (0, -.62), (-.38, -.36), (-.5, .12))], w_, a_2) for x, y in ((0, 0), (.5, .5)) for k, w_, a_2 in ((.92, w, .9), (.74, w2, .9))]
        else: [K.cap("bintang", T * x, T * y, T * .20, d, w, w2) for x, y, d in ((.25, .25, 0), (.75, .75, 0), (.25, .75, 45), (.75, .25, 45))]; [rl(pt([(cos(t), sin(t)) for t in np.linspace(0, TAU, 12)], 0, T * x, T * y, T * .03), w2) for x, y in ((.5, .5), (0, .5), (.5, 0), (0, 0))]
    else:
        T = jarak * 3; K = _Cap(T, T * 1.0, 420)
        for i in range(3):
            for j in range(3): x, y = ((i + .5 * (j % 2) + .25 + g.uniform(-.24, .24)) * jarak) % T, ((j + .5 + g.uniform(-.24, .24)) * jarak) % T; d = g.uniform(-putar, putar); s_ = r * g.uniform(.75, 1.12); [K.cap(jenis, x + dx * T, y + dy * T, s_, d, w, w2) for dx in (-1, 0, 1) for dy in (-1, 0, 1)]
    K.beku(); return lambda u, v: (lambda c, al: (c / np.maximum(al, 1e-3)[:, None], al * a))(*K.ambil(np.asarray(u) % K.w, np.asarray(v) % K.h, True))
def bidang_uv(P, b):
    """koordinat kain rata (meter) untuk motif: lengan menurut ruas lengan, celana dan kaus kaki per kaki, sisanya melingkar badan"""
    n = b["nama"]; x, y, z = P.T
    if n.startswith(("celana", "kaki", "sepatu", "pelindung", "saku_kargo")) : sd = np.where(x < 0, -1, 1); q = y < .72; u = np.where(q, np.arctan2(x - sd * LP, z) * .070, np.arctan2(x, z) * .150); return u, y
    u, v = np.arctan2(x, z) * np.clip(.150 + .35 * (.80 - y), .150, .26), y.copy()
    for _, s, a, j, k in ruas_lengan(P, .105): k = k & (s > .015); u = np.where(k, a * .050, u); v = np.where(k, 1.12 - s, v)
    return u, v
def cap_ikon(jenis, x, y, r, w, w2=None, sisi=1, putar=0, a=1.0):
    """hiasan satu ikon pada baju: (x, y) = tengah, r = jari-jari, sisi 1 = depan, -1 = punggung"""
    K = _Cap(3 * r, 3 * r, 300); K.cap(jenis, 1.5 * r, 1.5 * r, r, putar, w, w2 or w); K.beku()
    def f(P, N, b, c): c_, al = K.ambil(sisi * (P[:, 0] - x) + 1.5 * r, P[:, 1] - y + 1.5 * r, False); al = al * (N[:, 2] * sisi > .1) * a; return lerp(c, c_ / np.maximum(K.ambil(sisi * (P[:, 0] - x) + 1.5 * r, P[:, 1] - y + 1.5 * r, False)[1], 1e-3)[:, None], al)
    return f
# ================================================================= cat kain dan hiasan jahitan
_TT = lambda w: gelap(w, .42, ("#1a1430", .25))
def kain(nama, w, motif=None, hiasan=(), lipat=1.0, turun=.10, siku=True, pinggang_=.875, y0=.70, y1=1.16, jenis=None):
    """cat kain: warna w, motif = pola(...) atau daftar pola, hiasan = fungsi(P, N, b, c) berurutan; lipatan di siku, ketiak, pinggang, dan lutut ikut digambar"""
    W1 = rgb(w); M_ = [] if motif is None else motif if isinstance(motif, (list, tuple)) else [motif]
    def f(P, N, b):
        x, y, z = P.T; c = np.tile(W1, (len(P), 1)) * (1 + .05 * N[:, 1] - turun * (1 - sst(y, y0, y1)))[:, None]
        if M_: u, v = bidang_uv(P, b); 
        for m in M_: q, al = m(u, v); c = lerp(c, q * (1 + .05 * N[:, 1])[:, None], al)
        k = np.zeros(len(P)); n = b["nama"]
        if n.startswith("celana"):
            sd = np.where(x < 0, -1, 1); a = np.arctan2(x - sd * LP, z) * sd; k = np.maximum(k, g_(y - .400 - .018 * np.cos(a * 1.4 + .4), .0016) * (np.abs(a) < 1.25) * .8); k = np.maximum(k, g_(y - .372 + .014 * np.cos(a * 1.7 - .3), .0014) * (np.abs(a - .2) < .9) * .7); k = np.maximum(k, g_(y - .705 + .35 * np.abs(x) - .02 * np.sin(a), .0018) * (z > 0) * (np.abs(x) < .10) * .8); k = np.maximum(k, g_(y - .155 - .010 * np.sin(2 * a), .0014) * (np.sin(a * 2 + 1) > -.2) * .6); k = np.maximum(k, g_(a - 1.45, .018) * .45 * (y < .74))
            f_ = np.sin(y * 34 + 2.2 * np.sin(a + 3 * y)) * sst(np.abs(y - .40), .16, .03) + np.sin(y * 60 + 2 * np.sin(a * 2)) * sst(-y, -.26, -.15); c = lipat_kain(c, f_ * lipat, .82, 1.10, .42)
        elif n.startswith(("rok", "kain_bawah", "gaun")): pass
        else:
            for _, s, a, j, L__ in ruas_lengan(P, .105):
                if not siku: break
                L__ = L__ & (s > .02); q = np.maximum(g_(s - .192 - .010 * np.sin(1.6 * a + .3), .0014) * (np.sin(a + .6) > -.1), g_(s - .216 - .012 * np.sin(1.9 * a), .0013) * (np.sin(a + .2) > .15)); q = np.maximum(q, g_(s - .170 + .014 * np.sin(1.4 * a), .0013) * (np.sin(a + .5) > .2)); k = np.where(L__, q * .75, k); c = np.where(L__[:, None], lipat_kain(c, np.sin(s * 46 + 1.6 * np.sin(a * 1.5)) * sst(np.abs(s - .195), .075, .02) * lipat, .82, 1.08, .42), c)
            bd = np.abs(x) < .125; t = np.abs(x); k = np.maximum(k, bd * (z > 0) * np.maximum.reduce([g_(y - pinggang_ - .020 - .30 * (t - .055), .0014) * (t > .045) * (t < .105), g_(y - pinggang_ + .012 - .22 * (t - .040), .0014) * (t > .050) * (t < .115), g_(y - 1.040 + .95 * (t - .108), .0014) * (t > .082) * (t < .118)]) * .75 * lipat); k = np.maximum(k, bd * (z < -.02) * np.maximum(g_(y - pinggang_ - .012 - .20 * t, .0014) * (t < .085), g_(y - pinggang_ + .020 - .12 * t, .0013) * (t > .03) * (t < .10)) * .65 * lipat)
        c = lerp(c, c * A(.42, .38, .46), .72 * np.clip(k, 0, 1))
        for h in hiasan: c = h(P, N, b, c)
        return np.clip(c, 0, 1)
    cat_fungsi(nama, f); jenis and bahan(jenis, nama)
def _depan(P, N): return (N[:, 2] > 0) & (P[:, 2] > 0) & (np.abs(P[:, 0]) < .12)
def h_kancing(ys, w="#e8dcc0", x=0.0, r=.0052):
    def f(P, N, b, c): d = np.min([np.hypot(P[:, 0] - x, P[:, 1] - y) for y in ys], 0); m = _depan(P, N); c = lerp(c, rgb(w) * np.ones((len(P), 1)), np.clip((r - d) / .0008, 0, 1) * m); return lerp(c, rgb("#221a24"), .8 * m * np.maximum(g_(d - r, .0007), (d < r) * g_(np.abs(P[:, 0] - x) - .0013, .0006) * (np.min([np.abs(P[:, 1] - y) for y in ys], 0) < .0010)))
    return f
def h_belahan(w=None, lebar=.013, x=0.0, y0=0, y1=1.3):
    """lajur kancing / bukaan depan: w = warna lajur (None = garis saja)"""
    def f(P, N, b, c): m = _depan(P, N) & (P[:, 1] > y0) & (P[:, 1] < y1); d = np.abs(P[:, 0] - x); c = np.where((m & (d < lebar))[:, None], rgb(w) * (1 + .05 * N[:, 1])[:, None], c) if w else c; return lerp(c, c * .40, .8 * m * (g_(d - lebar, .0009) if w else g_(P[:, 0] - x, .0010)))
    return f
def h_resleting(w="#cfd4dc", y0=.78, y1=1.17):
    def f(P, N, b, c): m = _depan(P, N) & (P[:, 1] > y0) & (P[:, 1] < y1); d = np.abs(P[:, 0]); c = np.where((m & (d < .0036))[:, None], rgb(w) * np.where(np.sin(P[:, 1] * 1500) > 0, 1.0, .55)[:, None], c); return lerp(c, c * .4, .7 * m * g_(d - .0066, .0008))
    return f
def h_lis_bawah(y, lebar, w, tepi=True, sudut=None):
    """pita di ujung bawah: antara y dan y + lebar"""
    def f(P, N, b, c): yy = P[:, 1] - (sudut(np.arctan2(P[:, 0], P[:, 2])) if sudut else 0); m = (yy > y) & (yy < y + lebar); m &= ~np.any([k for *_, k in ruas_lengan(P, .105)], 0) if b["nama"].startswith(("atasan", "jaket", "kimono")) else True; c = np.where(m[:, None], rgb(w) * (1 + .05 * N[:, 1])[:, None], c); return lerp(c, c * .38, .7 * g_(yy - y - lebar, .0009) * (tepi and 1))
    return f
def _ruas(P, N, r=.105):
    """ruas_lengan tanpa sisi badan di bawah ketiak: titik lengan menghadap keluar dari sumbu lengan, sisi badan menghadap ke arah lengan"""
    H = []
    for n, s, a, j, k in ruas_lengan(P, r): q = P - SENDI[n][0]; q = q - s[:, None] * ARAH[n]; H.append((n, s, a, j, k & ((N * q).sum(1) > -.1 * j)))
    return H
def h_lengan(s0, s1, w, tepi=True):
    """gelang warna di lengan dari s0 ke s1 (jarak dari bahu)"""
    def f(P, N, b, c):
        for _, s, a, j, k in _ruas(P, N): m = k & (s > s0) & (s < s1); c = np.where(m[:, None], rgb(w) * (1 + .05 * N[:, 1])[:, None], c); c = lerp(c, c * .4, .75 * k * np.maximum(g_(s - s0, .0010), g_(s - s1, .0010)) * (tepi and 1))
        return c
    return f
def h_strip_lengan(w, lebar=.010, geser=0.0, dari=.0):
    def f(P, N, b, c):
        for _, s, a, j, k in _ruas(P, N): d = (a - geser) * .048; m = k & (s > dari) & (np.abs(d) < lebar); c = np.where(m[:, None], rgb(w) * (1 + .05 * N[:, 1])[:, None], c); c = lerp(c, c * .5, .6 * k * (s > dari) * g_(np.abs(d) - lebar, .0008))
        return c
    return f
def h_strip_celana(w, lebar=.009, jumlah=1, geser=0.0):
    """garis di sisi luar celana"""
    def f(P, N, b, c):
        sd = np.where(P[:, 0] < 0, -1, 1); a = np.where(P[:, 1] < .70, np.arctan2(P[:, 2] + .002, (P[:, 0] - sd * LP) * sd), P[:, 2] / .12); d = a * .062 - geser
        for i in range(jumlah): q = np.abs(d - (i - (jumlah - 1) / 2) * lebar * 3); m = (q < lebar) & (N[:, 0] * sd > -.2); c = np.where(m[:, None], rgb(w) * np.ones((len(P), 1)), c)
        return c
    return f
def h_bahu(w, y=1.075, lekuk=.18, lis=None):
    """bahu dan dada atas berwarna lain (yoke)"""
    def f(P, N, b, c): d = P[:, 1] - y - lekuk * np.abs(P[:, 0]) * np.where(P[:, 2] > 0, -1, -.4); L__ = np.any([k & (s > .03) for _, s, a, j, k in ruas_lengan(P, .105)], 0); m = (d > 0) & ~L__; c = np.where(m[:, None], rgb(w) * (1 + .05 * N[:, 1])[:, None], c); return lerp(c, rgb(lis) if lis else c * .4, .85 * g_(d, .0022 if lis else .0010) * ~L__)
    return f
def h_warna_lengan(w, dari=.012):
    def f(P, N, b, c):
        for _, s, a, j, k in _ruas(P, N): d = s - dari - .012 * np.cos(a); c = np.where((k & (d > 0))[:, None], rgb(w) * (1 + .05 * N[:, 1])[:, None] * (1 - .08 * np.clip(s / .36, 0, 1))[:, None], c); c = lerp(c, c * .4, .7 * k * g_(d, .0010))
        return c
    return f
def h_saku(x, y, a, b_, w=None, tutup=True, sisi=1):
    """saku jahit: tengah (x, y), setengah ukuran a x b_"""
    def f(P, N, b, c): m = (N[:, 2] * sisi > .15); dx, dy = np.abs(P[:, 0] - x) - a, np.abs(P[:, 1] - y) - b_; d = np.maximum(dx, dy); c = np.where((m & (d < 0))[:, None], rgb(w) * (1 + .05 * N[:, 1])[:, None], c) if w else c; c = lerp(c, c * .38, .8 * m * g_(d, .0009)); return lerp(c, c * .42, .75 * m * (d < 0) * g_(P[:, 1] - y - b_ * .42 + (.10 * a - .16 * np.abs(P[:, 0] - x)) * 0, .0009)) if tutup else c
    return f
def h_kanguru(y=.845, w=.075, t=.060):
    def f(P, N, b, c): x, yy = np.abs(P[:, 0]), P[:, 1] - y; m = _depan(P, N); tp = w - .42 * np.clip(yy + .012, 0, 1) * 1.0; d = np.maximum(x - tp, np.abs(yy) - t / 2); return lerp(c, c * .40, .8 * m * g_(d, .0011))
    return f
def h_kerah_jas(w, lebar=.050, y=.955, buka=(.030, .055), y_b=.74):
    """kelepak jas di tepi bukaan jaket"""
    def f(P, N, b, c): xb = np.interp(P[:, 1], [y_b, .95, 1.12], [buka[1], (buka[0] + buka[1]) / 2, buka[0]]); d = np.abs(P[:, 0]) - xb; m = (P[:, 2] > .0) & (N[:, 2] > -.2) & (P[:, 1] > y); L_ = np.interp(P[:, 1], [y, y + .055, 1.085, 1.10, 1.17], [0, lebar * .62, lebar, lebar * .74, lebar * .92]); c = np.where((m & (d < L_))[:, None], rgb(w) * (1 + .05 * N[:, 1])[:, None], c); return lerp(c, c * .36, .85 * m * g_(d - L_, .0011))
    return f
def h_tabur_bawah(motif, y0, y1):
    """motif hanya di dekat ujung bawah, memudar ke atas"""
    def f(P, N, b, c):
        u, v = bidang_uv(P, b); k = sst(-P[:, 1], -y1, -y0)
        for m in (motif if isinstance(motif, (list, tuple)) else [motif]): q, al = m(u, v); c = lerp(c, q, al * k)
        return c
    return f
def h_gradasi(w, y0, y1):
    """warna berubah menjadi w di ujung bawah: penuh di y0, mulai di y1"""
    def f(P, N, b, c): return lerp(c, rgb(w) * (1 + .05 * N[:, 1])[:, None], sst(-P[:, 1], -y1, -y0))
    return f
# ================================================================= potongan baju
def k_atasan(P_=True, longgar=.006, lengan=.352, r0=.054, r1=.043, y=.785, pinggang=.016, leher="bulat", y_leher=1.152, warna="k_atas", kulit_=True):
    b = atasan(warna, perempuan=P_, longgar=longgar, lengan=lengan, r0=r0, r1=r1, y_bawah=y, y_leher=y_leher, leher=leher, pinggang=pinggang); TK.B[-1]["rapat"] = 1.45
    if lengan < .30 and kulit_: lengan_kulit(max(.02, lengan - .05))
    return b
def k_celana(y=.13, longgar=.012, ujung=None, warna="k_celana"): celana(warna, y, longgar, ujung); TK.B[-1]["rapat"] = 1.15; y > .33 and kaki("kulit_tubuh", y_bawah=.095, warna_pinggul="k_dalaman")
def k_sepatu(tinggi=.092, w="#f2f2f4", sol="#ffffff", lis=None, ujung=None, tali="#ffffff"):
    """sepatu kets / pantofel / bot; ujung = warna tutup jari, lis = garis samping, tali = warna tali (None = tanpa tali)"""
    sepatu(tinggi, "k_sepatu", "k_sol"); cat_polos(k_sol=sol)
    def f(P, N, b):
        x, y, z = P.T; sd = np.sign(x.mean()); u = x - sd * LP; c = np.tile(rgb(w), (len(P), 1)) * (.90 + .14 * sst(y, .02, .09))[:, None]; tp = z - .078 + .9 * np.abs(u) * .5
        if ujung: c = np.where((tp > 0)[:, None], rgb(ujung) * (1 + .06 * N[:, 1])[:, None], c)
        c = lerp(c, c * .42, .7 * g_(tp, .0010) * (y < .075)); lid = np.abs(u) - .0155 - .05 * np.clip(z, 0, .1)
        if tali: m = (z > .005) & (N[:, 1] > .05) & (y > .040); c = lerp(c, c * .5, .65 * g_(lid, .0009) * m); q = (z * 1.0 - y * .55) * 1000 / 13.5; c = np.where(((np.abs(q % 1 - .5) < .22) & (lid < .001) & m & (tp < -.004))[:, None], rgb(tali) * np.ones((len(P), 1)), c)
        if lis: d = np.abs(y - .046 - .28 * (z + .01)); c = np.where(((d < .0052) & (np.abs(z - .010) < .040) & (np.abs(u) > .018))[:, None], rgb(lis) * np.ones((len(P), 1)), c)
        return lerp(c, c * .45, .7 * g_(y - tinggi + .010, .0010))
    cat_fungsi("k_sepatu", f); bahan("licin", "k_sepatu")
def k_kaus_kaki(y=.30, w="#ffffff", lis=None, kulit_=True, warna="k_kaki"):
    """kaki dengan kaus kaki setinggi y (kulit di atasnya); lis = garis di ujungnya"""
    kaki(warna, y_bawah=.095, warna_pinggul="k_dalaman"); kl = rgb(TK.POLOS.get("kulit_tubuh", TK.WAJAH["kulit"]))
    def f(P, N, b): yy = P[:, 1]; c = np.where((yy < y)[:, None], rgb(w) * (.93 + .07 * sst(yy, .08, .3))[:, None], kl * (1 + .04 * N[:, 1])[:, None]); c = np.where(((yy < y - .010) & (yy > y - .022))[:, None], rgb(lis) * np.ones((len(P), 1)), c) if lis else c; return lerp(c, c * A(.50, .42, .46), .8 * g_(yy - y, .0010))
    cat_fungsi(warna, f)
def k_rok(w="#2b3a63", y=.475, lipit=22, mekar=1.05, motif=None, hiasan=(), y_atas=.795, nama="rok"):
    rok("k_rok", y_atas=y_atas, y_bawah=y, lipit=lipit, mekar=mekar, nama=nama); W1 = rgb(w)
    def f(P, N, b):
        u, v = b["uvp"].T; dalam = v > 1.5; l = (u * lipit + .5) % 1 if lipit else 0 * u + .4; c = np.tile(W1, (len(P), 1)) * (1.02 - (.26 * (l > .86) if lipit else 0) - .10 * (P[:, 1] < .55))[:, None]
        for m in (motif if isinstance(motif, (list, tuple)) else [motif] if motif else []): q, al = m(np.arctan2(P[:, 0], P[:, 2]) * .19, P[:, 1]); c = lerp(c, q * (1.02 - (.22 * (l > .86) if lipit else 0))[:, None], al)
        for h in hiasan: c = h(P, N, b, c)
        c = lerp(c, c * .45, .5 * g_((l - .86) * .05, .0010)) if lipit else lipat_kain(c, np.sin(u * TAU * 9 + .8) * sst(v, .1, .7), .80, 1.08, .5); return np.where(dalam[:, None], W1 * .45, c)
    cat_fungsi("k_rok", f)
def k_rok_panjang(w="#5b3a2a", hem=.17, motif=None, hiasan=(), NL=0, lebar=1.0, y_atas=.872, sempit=.0, warna="k_rok"):
    """kain panjang semata kaki (batik, gaun, hakama). lebar = pengali mekar, sempit = 0-1 menyempit di bawah (kain lilit), NL = jumlah lipit"""
    pr = [(.90, .118, .102, .009), (.84, .128, .112, .007), (.76, .144, .128, .004), (.68, .156, .140, .002), (.60, .164, .148, .001), (.50, .172, .156, 0), (.35, .186, .170, 0), (.10, .204, .188, 0)]; pr = [(y, .118 + (a - .118) * (lebar if y < .8 else 1) - sempit * .040 * float(sst(-y, -.62, -.2)), .102 + (b - .102) * (lebar if y < .8 else 1) - sempit * .040 * float(sst(-y, -.62, -.2)), z) for y, a, b, z in pr]; lp = (lambda th, y, v: .0125 * (.2 + .8 * v) * np.where((th / TAU * NL + .5) % 1 < .86, ((th / TAU * NL + .5) % 1) / .86 - .5, .5 - ((th / TAU * NL + .5) % 1 - .86) / .14)) if NL else (lambda th, y, v: .0035 * v * np.sin(7 * th + .8)); W1 = rgb(w)
    V, T, N, U = tabung_kain(y_atas, lambda t: hem - .006 * cos(t), pr, .0040, NL * 8 if NL else 88, 17, lp, 50 if NL else 180); bagian("rok_panjang", V, T, N, w_kain_panjang(V, .80, .60), warna, uv2=U, rapat=1.2)
    def f(P, N, b):
        u, v = b["uvp"].T; dalam = v > 1.5; a = np.arctan2(P[:, 0], P[:, 2]); c = np.tile(W1, (len(P), 1)) * (1.03 - .10 * np.clip((.8 - P[:, 1]) / .7, 0, 1))[:, None]
        for m in (motif if isinstance(motif, (list, tuple)) else [motif] if motif else []): q, al = m(a * .185, P[:, 1]); c = lerp(c, q, al)
        for h in hiasan: c = h(P, N, b, c)
        if NL: l = (u * NL + .5) % 1; c = c * (1 - .28 * (l > .86))[:, None]; c = lerp(c, c * .5, .5 * g_((l - .86) * .06, .0012))
        else: c = lipat_kain(c, np.sin(a * 8 + 1.2 * np.sin(P[:, 1] * 9)) * sst(v, .15, .8), .80, 1.08, .5); c = lerp(c, c * .45, .55 * g_(a - .55 - .25 * (P[:, 1] - .5), .008) * (sempit > 0) * (P[:, 1] < .84))
        return np.where(dalam[:, None], W1 * .72, c)
    cat_fungsi(warna, f); return pr
def k_kerah_lipat(w="#ffffff", lebar=.034, ujung=.020, r=.056, y=1.186, celah=.10, warna="k_kerah"):
    """kerah kemeja yang terlipat, dua ujung runcing di depan"""
    n, m = 7, 41; G = np.zeros((n, m, 3)); a0 = math.pi - celah
    for i in range(m):
        u = 2 * i / (m - 1) - 1; t = math.pi + u * a0; dp = sst(abs(u), .62, 1.0); yt = y - .030 * float(sst(abs(u), .35, 1.0)); lb = lebar + ujung * float(dp ** 2)
        for j, (dr, dy) in enumerate(((.000, -.026), (.001, -.010), (.0035, .0), (.0085, -.004), (.0150, -.36), (.0215, -.70), (.0255, -1.0))): rr = r + dr * (1.0 + .35 * dp); yy = yt + (dy if j < 4 else dy * lb); G[j, i] = A(rr * sin(t) * 1.10, yy, -.012 + rr * cos(t) * 1.06)
    nk = np.cross(G[4, 21] - G[4, 20], G[5, 20] - G[4, 20]); lembar("kerah", G if nk[2] < 0 else G[:, ::-1], .0030, lambda V: campur(BADAN(V), satu(len(V), "kepala"), .12 * sst(V[:, 1], 1.15, 1.20)), warna, 80, garis=.0012); w and cat_polos(**{warna: w})
def k_dasi(w="#b23a48", bentuk=None, panjang=.205, garis_=None, y=1.142, warna="k_dasi"):
    b = bentuk or dada_(False, .008); zf = lambda yy, g=.0072: permukaan_z(b, 0, yy) + g; yy = np.array([y - .010, y - .06, y - .11, y - .16, y - panjang + .018, y - panjang]); Q = [A(0, q, zf(q)) for q in yy]; J = helai(Q, [.0075, .0110, .0140, .0165, .0175, .0010], [.0030] * 6, lambda p: Z_, 18, 7, 1.0); jaring("dasi", gabung(J, elip_jaring(A(0, y - .002, zf(y - .002) + .001), (.0098, .0092, .0062), None, 7, 12)), WP, warna, 60, garis=.0010)
    if garis_: cat_fungsi(warna, lambda P, N, b: np.where((np.sin((P[:, 1] + P[:, 0] * .8) * 330) > .35)[:, None], rgb(garis_), rgb(w)) * (1 + .06 * N[:, 1])[:, None])
    else: cat_polos(**{warna: w})
def k_pita_dada(w="#c2385a", bentuk=None, y=1.118, ukuran=.62, warna="k_pita"): b = bentuk or dada_(True, .008); pita(warna, (0, y, permukaan_z(b, 0, y) + .008), ukuran, True, 1); cat_polos(**{warna: w})
def k_tudung(w, dalam=None, FT=None, tali="#f4f4f4", bentuk_=None):
    """tudung hoodie yang tergantung di punggung"""
    FT = FT or dada_(True, .010); n, m = 13, 41; G = np.zeros((n, m, 3)); a0 = math.pi - .22
    for i in range(m):
        u = 2 * i / (m - 1) - 1; k = abs(u); t = math.pi + u * a0; s, c = sin(t), cos(t); I = lambda X, Y: float(np.interp(k, X, Y)); yb_, rb = I([0, .30, .52, .78, 1], [1.050, 1.080, 1.140, 1.128, 1.090]), I([0, .30, .52, .78, 1], [.142, .140, .122, .104, .096]); yr, rr = I([0, .45, .75, 1], [1.186, 1.186, 1.160, 1.118]), I([0, .45, .75, 1], [.104, .092, .082, .080])
        K_ = kurva([(r, y, 0) for r, y in ((rr - .020, yr - .055), (rr - .012, yr - .020), (rr, yr), (rr + (rb - rr) * .45 + .004, yr - .006), (rb + .012 * (1 - k), yr - (yr - yb_) * .34), (rb + .014 * (1 - k), yr - (yr - yb_) * .70), (rb - .012, yb_))], n)
        for j in range(n): r, y, _ = K_[j]; p = A(r * s * 1.02, y, -.010 + r * c * .98); G[j, i] = keluarkan(p, FT, .0060) if j > 5 else p
    nk = np.cross(G[7, 21] - G[7, 20], G[8, 20] - G[7, 20]); lembar("tudung", G if nk[2] < 0 else G[:, ::-1], .0060, lambda V: campur(BADAN(V), satu(len(V), "kepala"), .10 * sst(V[:, 1], 1.15, 1.20)), "k_tudung", 80, garis=.0015, rapat=1.2); W1, W2 = rgb(w), rgb(dalam or gelap(w, .72))
    cat_fungsi("k_tudung", lambda P, N, b: (lambda v: np.where(((v % 2 < .26) | (v > 1.5))[:, None], W2 * (.80 + .6 * (v % 2))[:, None], W1 * (1.06 - .16 * (v % 2) + .10 * np.sin(b["uvp"][:, 0] * 36 + 3 * v) * sst(v % 2, .35, .8))[:, None]))(b["uvp"][:, 1]))
    if tali:
        for sd in (-1, 1): z = lambda yy: permukaan_z(FT, sd * .024, yy) + .004; jaring("tali_tudung", gabung(pipa([A(sd * .030, 1.100, z(1.100) + .004), A(sd * .025, 1.060, z(1.060)), A(sd * .023, 1.012, z(1.012))], .0026, 9, 6), pipa([A(sd * .023, 1.012, z(1.012)), A(sd * .023, .996, z(.996))], .0036, 4, 6)), BADAN, "k_tali_tudung", garis=.0007)
        cat_polos(k_tali_tudung=tali)
def k_pelaut(w="#2c4a86", lis="#ffffff", P_=True, longgar=.0085):
    """kerah pelaut: V di depan, persegi di punggung"""
    F = dada_(P_, longgar); dp = lambda P: np.abs(P[..., 0]) - np.interp(P[..., 1], [1.040, 1.180], [.0, .050]); lr = lambda P: np.interp(P[..., 1], [1.040, 1.100, 1.150], [.030, .074, .092]) - np.abs(P[..., 0]); pt = [lambda P: np.where(P[..., 2] > .0, mn(dp(P), lr(P)), .092 - np.abs(P[..., 0])), lambda P: P[..., 1] - np.where(P[..., 2] > .0, 1.040, 1.020), lambda P: 1.166 + .020 * sst(-P[..., 2], -.03, .05) + .0 - P[..., 1], lambda P: np.hypot(P[..., 0] / 1.05, P[..., 2] + .010) - .052]
    kain_tipis("kerah_pelaut", F.tebal(.0035), pt, WP, "k_pelaut", "k_pelaut_dalam", h=.0092, tebal=.0040, rapat=1.4, garis=.0014); W1 = rgb(w); cat_polos(k_pelaut_dalam=gelap(w, .7))
    def f(P, N, b): d = np.where(P[:, 2] > 0, lr(P), np.minimum(.092 - np.abs(P[:, 0]), P[:, 1] - 1.020)); c = np.tile(W1, (len(P), 1)) * (1 + .06 * N[:, 1])[:, None]; return np.where(((np.abs(d - .010) < .0020) | (np.abs(d - .0165) < .0013))[:, None], rgb(lis), c)
    cat_fungsi("k_pelaut", f)
def k_jaket(w, dalam="#3a3440", y=.76, lengan=.350, r0=.060, r1=.050, longgar=.014, buka=(.030, .055), P_=True, kerah_=None, hiasan=(), motif=None, mekar=0.0, tutup=("atasan", "k_atas"), **x):
    """jaket / blazer / rompi / mantel terbuka; baju di bawahnya ditekan ke dalam supaya tidak menembus"""
    jaket("k_jaket", "k_jaket_dalam", y_bawah=y, lengan=lengan, r0=r0, r1=r1, longgar=longgar, buka=buka, perempuan=P_, kerah="k_kerah_jaket" if kerah_ else None, mekar=mekar, **x); sembunyikan(TK.jaket, TK.jaket_buka, tutup, y_min=max(.80, y)); kain("k_jaket", w, motif, hiasan); cat_polos(k_jaket_dalam=dalam); kerah_ and cat_polos(k_kerah_jaket=kerah_)
def potong_kaki(y):
    """di bawah kain semata kaki hanya kaki bawah yang disisakan: lutut dan paha tidak bisa menembus kain saat berlari atau berlutut"""
    for b in TK.B:
        if b["nama"] == "kaki": c = b["V"][b["T"]].mean(1); buang(b, c[:, 1] > y)
    TK.B[:] = [b for b in TK.B if len(b["T"])]
def k_obi(w="#c8a24a", w2=None, y=.888, lebar=.082, motif=None, tali="#ffffff", simpul=True, uk=1.0, P_=True, g=.0045):
    """obi lebar bermotif, tali obi, dan simpul pita di punggung"""
    f = dada_(True, .002, datar=True).atau(kerucut(TORSO), .01); W1 = rgb(w); lilit("obi", f, y, lebar, g, .0062, "k_obi", lambda V: w_batang(V, .815, .955), rapat=1.5)
    def ct(P, N, b): c = np.tile(W1, (len(P), 1)) * (1 + .05 * N[:, 1])[:, None]; v = b["uvp"][:, 1] if b.get("uvp") is not None and b["nama"] == "obi" else 0 * P[:, 0]; q = motif(np.arctan2(P[:, 0], P[:, 2]) * .13, P[:, 1]) if motif else None; c = lerp(c, *q) if q else c; return lerp(c, rgb(w2) if w2 else c * .5, .9 * (np.abs(np.abs(v) - .84) < .07))
    cat_fungsi("k_obi", ct)
    if tali: lilit("tali_obi", f, y - .002, .011, g + .0060, .0050, "k_tali_obi", lambda V: w_batang(V, .815, .955)); cat_polos(k_tali_obi=tali)
    if simpul: pita("k_obi", (0, y + .012, -.128), 1.05 * uk, True, -1)
def k_sabuk(w="#5a3a26", y=.800, lebar=.030, gesper_="#d8b25a", f=None, g=.004): f = f or kerucut([(.70, .128, .112, .002), (.76, .134, .118, .003), (.83, .128, .110, .005), (.90, .122, .106, .008)]); lilit("sabuk", f, y, lebar, g, .0055, "k_sabuk", lambda V: w_batang(V, .84, .955)); cat_polos(k_sabuk=w, k_gesper=gesper_); bahan("kilap", "k_gesper"); p = A(0, y, cari_luar(f, A(0, y, 0), Z_) + g + .006); jaring("gesper", gesper_(p, np.eye(3), .016, lebar * .60, .0032, 6) if callable(globals().get("gesper_")) and False else pipa([p + A(a, c, 0) for a, c in ((-.016, -.013), (.016, -.013), (.016, .013), (-.016, .013))], .0032, m=6, acuan=lambda _: Z_, tutup=True, halus=False), lambda V: w_batang(V, .84, .955), "k_gesper", garis=.0008)
def k_sarung_tangan(w="#3a3440", ujung=1.2): kl = TK.WAJAH["kulit"]; cat_fungsi("k_tangan", cat_tangan(kl, ujung, w)); tangan(warna="k_tangan")
def k_tangan(): tangan()
def k_syal(w="#c8463c", ekor=((1, .30), (1, .22)), r=.030, arah_ekor=-1, garis_=None, ujung=None):
    syal("k_syal", r=r, ekor=ekor, arah_ekor=arah_ekor); W1 = rgb(w)
    def f(P, N, b): c = np.tile(W1, (len(P), 1)) * (1 + .07 * N[:, 1])[:, None]; y = P[:, 1]; c = np.where((np.abs((y * 1000 / 58) % 1 - .5) < .16)[:, None], rgb(garis_), c) if garis_ else c; return c * (1 - .06 * (np.sin(P @ A(300, 500, 260)) > .3))[:, None]
    cat_fungsi("k_syal", f)
def k_kimono(w, kerah_="#ffffff", dalam="#ffffff", motif=None, hiasan=(), lebar=True, bawah=.115, kaki_="telanjang", hem=None, belah=True):
    """kimono / yukata / haori tertutup: atasan bersilang, lengan lebar, kain bawah sampai mata kaki"""
    kimono("k_kimono", "k_kerah_kimono", "k_juban", lengan=(.11, .11) if lebar else (.34, .34)); kain("k_kimono", w, motif, hiasan, turun=.04); cat_polos(k_kerah_kimono=kerah_, k_juban=dalam, k_kimono_dalam=gelap(w, .62))
    if lebar:
        KI = [(.086, 1.158), (.122, 1.156), (.170, 1.120), (.262, 1.010), (.350, .895), (.350, .895), (.300, .690), (.300, .690), (.232, .706), (.186, .830), (.144, .960), (.112, 1.010), (.086, 1.020)]
        for n, sd in SISI: r = lengan_lebar(f"kimono_lengan_{n}", n, KI, [lambda P, sd=sd: sd * P[..., 0] - .100, lambda P, n=n: .345 - (P - SENDI[n][0]) @ ARAH[n]], "k_kimono", "k_kimono_dalam", tebal_atas=.054, tebal_bawah=.020, y_bawah=(.76, .90), rapat=1.35); buang_ketiak(r[2][1], .085) if len(r) > 2 else None
        lengan_kulit(.18)
    if bawah: k_rok_panjang(w, bawah, motif, hiasan, 0, .92, .872, .55)
def k_tabi(w="#ffffff", sol="#7a4a2e", tali="#c23a3a", y=.17): telapak("k_tabi"); sandal("k_sol_kayu", "k_tali_sandal"); cat_polos(k_tabi=w, k_sol_kayu=sol, k_tali_sandal=tali); kaki("k_tabi", y_bawah=.095, warna_pinggul="k_dalaman")
def k_sandal(sol="#8a5a3a", tali="#3a2c28"):
    if not any(b["nama"] == "kaki" for b in TK.B): kaki("kulit_tubuh", y_bawah=.095, warna_pinggul="k_dalaman")
    telapak("kulit_tubuh"); sandal("k_sol_kayu", "k_tali_sandal"); cat_polos(k_sol_kayu=sol, k_tali_sandal=tali)
def k_zirah_dada(w="#b9c2cf", tepi="#d8b25a", P_=True, lambang=None, y=(1.085, .905), longgar=.010):
    """pelat dada dan punggung ringan"""
    F = dada_(P_, longgar).atau(kerucut(TORSO).tebal(longgar + .004), .02); at = lambda u: y[0] - .030 * abs(u) ** 2 - .026 * (1 - abs(u)) ** 2; bw = lambda u: y[1] - .030 * (1 - abs(u)) ** 1.4; pelat_badan("zirah_dada", F, -1.32, 1.32, at, bw, "k_pelat", g=.0045, tonjol=.0085, tebal=.0070, W=WP); pelat_badan("zirah_punggung", F, math.pi - 1.25, math.pi + 1.25, lambda u: 1.110 - .02 * abs(u), lambda u: .915, "k_pelat", g=.0045, tonjol=.004, tebal=.0065, W=WP)
    p = cat_pelat(w, tepi); L_ = cap_ikon(lambang[0], 0, 1.010, .024, lambang[1], lambang[2] if len(lambang) > 2 else None) if lambang else None
    def f(P, N, b): c = p(P, N, b); return L_(P, N, b, c) if L_ else c
    cat_fungsi("k_pelat", f); bahan("kilap", "k_pelat")
def k_pelindung(w="#8d99ab", lis="#d8b25a", lengan=True, kaki_=True, bahu_=False):
    if lengan: 
        for n, sd in SISI: tabung_lengan(n, [(.222, .0445), (.240, .0475), (.300, .0435), (.352, .0385), (.372, .0390)], "k_pelindung", rapat=1.3); gelang(n, .222, .234, .0475, "k_lis_pelindung"); gelang(n, .362, .374, .0400, "k_lis_pelindung")
    if kaki_: pelindung_kaki("k_pelindung", (.125, .345), .0145, "k_lis_pelindung")
    if bahu_:
        for n, sd in SISI: t = tulang(f"zirah_bahu_{n}", f"bahu_{n}", SENDI[n][0]); TK.KAKU.add(t); [pelat_lengan("zirah_bahu", n, s0, s1, lambda s, k=k: .064 + .006 * k - .05 * max(0, s - .02), (1.55, 1.40), "k_pelindung", tebal=.0050, pusat=.0, ujung=.012, uk=(.075, s1 - s0), W=t) for k, (s0, s1) in enumerate(((.040, .095), (-.030, .052)))]
    cat_polos(k_pelindung=w, k_lis_pelindung=lis); bahan("kilap", "k_pelindung", "k_lis_pelindung"); rona_tegak("k_pelindung", .1, .80, 1.1, 1.08)
def k_dalaman(w="#2a2630"): cat_polos(k_dalaman=w)
# ================================================================= setelan siap pakai (tanpa rambut, hiasan kepala, senjata; tangan sudah termasuk kecuali tangan_=False)
def _bawah(jenis, w, sepatu_=None, P_=True, kaus="#ffffff", lis_kaus=None, hiasan=(), motif=None, longgar=.012, tinggi_kaus=.30, y_rok=.500, lipit=22):
    """bagian bawah: panjang | pendek | rok | ketat | longgar"""
    k_dalaman()
    if jenis == "panjang": k_celana(.118, longgar); kain("k_celana", w, motif, hiasan)
    elif jenis == "longgar": k_celana(.150, .022, .016); kain("k_celana", w, motif, hiasan)
    elif jenis == "ketat": celana_ketat("k_celana", y_bawah=.12); kain("k_celana", w, motif, hiasan)
    elif jenis == "pendek": k_celana(.440, .016, .020); kain("k_celana", w, motif, hiasan); TK.B[:] = [b for b in TK.B if b["warna"] != "k_dalaman"]; [buang_kaki_atas(b) for b in TK.B if b["nama"] == "kaki"]; k_warna_kaki(tinggi_kaus, kaus, lis_kaus)
    elif jenis == "rok": k_kaus_kaki(tinggi_kaus, kaus, lis_kaus); k_rok(w, y_rok, lipit, 1.05, motif, hiasan)
def buang_kaki_atas(b): c = b["V"][b["T"]].mean(1); buang(b, c[:, 1] > .53); b["warna"] = "k_kaki"
def k_warna_kaki(y, w, lis=None):
    kl = rgb(TK.POLOS.get("kulit_tubuh", TK.WAJAH["kulit"]))
    def f(P, N, b): yy = P[:, 1]; c = np.where((yy < y)[:, None], rgb(w) * (1 + .04 * N[:, 1])[:, None], kl * (1 + .04 * N[:, 1])[:, None]); c = np.where(((yy < y - .010) & (yy > y - .022))[:, None], rgb(lis) * np.ones((len(P), 1)), c) if lis else c; return lerp(c, c * A(.50, .42, .46), .8 * g_(yy - y, .0010))
    cat_fungsi("k_kaki", f)
def s_hoodie(w, bawah=("panjang", "#2f3548"), sepatu_=("#f2f2f4", "#ffffff", None), aksen="#ffffff", P_=True, lambang=None, motif=None, tudung=True, lengan2=None, tangan_=True, punggung=None):
    """hoodie kasual. lambang = (ikon, warna, warna2) di dada; punggung = sama, besar di punggung"""
    hi = [h_warna_lengan(lengan2)] if lengan2 else []; hi += [h_kanguru(), h_lis_bawah(.785, .022, gelap(w, .84)), h_lengan(.340, .39, gelap(lengan2 or w, .84))]; lambang and hi.append(cap_ikon(lambang[0], 0, .985, .034, lambang[1], lambang[2])); punggung and hi.append(cap_ikon(punggung[0], 0, .985, .055, punggung[1], punggung[2], -1))
    k_atasan(P_, .0105, .366, .060, .048, .785, .022); kain("k_atas", w, motif, hi); FT = dada_(P_, .0115); tudung and k_tudung(w, gelap(w, .70), FT, aksen); _bawah(*bawah); k_sepatu(.092, *sepatu_); tangan_ and k_tangan()
def s_varsity(w, lengan2="#f3efe6", aksen="#e8b64a", kaos="#ffffff", bawah=("panjang", "#2f3548"), sepatu_=("#f2f2f4", "#ffffff", None), P_=True, lambang=("bintang5", "#e8b64a", "#ffffff"), tangan_=True, punggung=None):
    """jaket varsity: lengan beda warna, manset bergaris, lambang di dada kiri dan punggung"""
    k_atasan(P_, .004, .10, .050, .044, .775, .012, kulit_=False); kain("k_atas", kaos); rib = [h_lis_bawah(.760, .030, w), h_lis_bawah(.768, .005, aksen, False), h_lis_bawah(.779, .005, aksen, False), h_lengan(.322, .37, w), h_lengan(.332, .338, aksen, False), h_lengan(.345, .351, aksen, False)]; lam = [cap_ikon(lambang[0], .078, 1.015, .021, lambang[1], lambang[2]), cap_ikon((punggung or lambang)[0], 0, .985, .052, (punggung or lambang)[1], (punggung or lambang)[2], -1)]
    k_jaket(w, gelap(w, .5), .760, .352, .061, .050, .015, (.028, .046), P_, w, [h_warna_lengan(lengan2)] + rib + lam); _bawah(*bawah); k_sepatu(.092, *sepatu_); tangan_ and k_tangan()
def s_seragam(jas="#2b3a63", kemeja="#ffffff", dasi="#b23a48", bawah=("rok", "#5a6684"), sepatu_=("#3a2620", "#2a1c18", None, None, None), P_=True, lis="#e8d9a8", lambang=None, pita_=False, kelepak=None, kotak=None, tangan_=True, garis_dasi=None):
    """seragam sekolah: jas berkelepak, kemeja, dasi atau pita, rok lipit atau celana"""
    k_atasan(P_, .004, .345, .048, .038, .775, .010, kulit_=False); kain("k_atas", kemeja, None, [h_belahan(None), h_kancing([1.06, 1.00, .94, .88, .82], gelap(kemeja, .8))]); k_kerah_lipat(kemeja); (k_pita_dada(dasi, dada_(P_, .006)) if pita_ else k_dasi(dasi, dada_(P_, .006), garis_=garis_dasi))
    hi = [h_kerah_jas(kelepak or gelap(jas, .86), .046, .945, (.034, .050), .735), h_saku(-.082, .845, .034, .024, None, True), h_saku(.082, .845, .034, .024, None, True), h_lengan(.318, .323, lis, False), h_kancing([.905, .850], lis, .062)]; lambang and hi.append(cap_ikon(lambang[0], .084, 1.010, .017, lambang[1], lambang[2]))
    k_jaket(jas, gelap(jas, .5), .735, .340, .056, .046, .011, (.034, .050), P_, None, hi); q = dict(motif=pola("kotak", kotak[0], kotak[1], jarak=.050)) if kotak else {}; _bawah(*bawah, **q); k_sepatu(.080, *sepatu_); tangan_ and k_tangan()
def s_pelaut(w="#ffffff", kerah_="#2c4a86", lis="#ffffff", pita_="#c2385a", bawah=("rok", "#2c4a86"), sepatu_=("#3a2620", "#2a1c18", None, None, None), P_=True, panjang=True, tangan_=True):
    k_atasan(P_, .0075, .345 if panjang else .115, .056, .044, .775, .016); kain("k_atas", w, None, [h_lengan(.315, .36, kerah_), h_lengan(.324, .328, lis, False), h_lengan(.335, .339, lis, False)] if panjang else [h_lengan(.090, .12, kerah_), h_lengan(.097, .101, lis, False)]); k_pelaut(kerah_, lis, P_, .0085); k_pita_dada(pita_, dada_(P_, .014), 1.040, .60); _bawah(*bawah); k_sepatu(.080, *sepatu_); tangan_ and k_tangan()
def s_batik(w, motif, celana="#2a2622", P_=False, panjang=True, lis="#c9a45a", sepatu_=("#2a1e1a", "#1a1412", None, None, None), peci=None, tangan_=True):
    """kemeja batik: motif sampai lengan, kerah dan lajur kancing"""
    k_atasan(P_, .0095, .345 if panjang else .150, .056, .045 if panjang else .054, .735, .018); kain("k_atas", w, motif, [h_belahan(gelap(w, .80), .012), h_kancing([1.08, 1.02, .96, .90, .84, .78], lis), h_lis_bawah(.735, .012, gelap(w, .7))] + ([h_lengan(.318, .36, gelap(w, .7))] if panjang else [h_lengan(.134, .16, gelap(w, .7))]), .6); k_kerah_lipat(gelap(w, .80)); _bawah("panjang", celana); k_sepatu(.080, *sepatu_); tangan_ and k_tangan()
def s_kebaya(w, kain_, motif, bunga=None, lis="#e8c96a", obi_="#7a2f3a", kerah_=None, selop=("#8a5a3a", "#d8b25a"), motif_atas=None, tangan_=True, hem=.135):
    """kebaya berenda dengan kain batik lilit"""
    k_atasan(True, .0050, .345, .050, .043, .735, .024, "v", 1.158); b2 = bunga or gelap(w, 1.18, ("#ffffff", .35)); kain("k_atas", w, motif_atas or pola("melati", b2, lis, .010, .040, 5, .85), [h_belahan(lis, .0045), h_kancing([1.05, 1.00, .95, .90, .85], lis, r=.0060), h_lis_bawah(.735, .014, lis, True), h_lengan(.326, .36, lis)], .7); k_dalaman(gelap(kain_, .5)); k_rok_panjang(kain_, hem, motif, [h_lis_bawah(hem - .008, .040, lis)], 0, .90, .872, .75); k_sandal(*selop); tangan_ and k_tangan()
    obi_ and (lilit("sabuk", dada_(True, .0060).atau(kerucut([(.78, .136, .116, .004), (.86, .121, .105, .008), (.905, .117, .103, .010)]), .01), .868, .030, .0040, .0050, "k_sabuk", lambda V: w_batang(V, .815, .955)), cat_polos(k_sabuk=obi_))
    potong_kaki(hem + .12)
def s_yukata(w, motif=None, obi_=("#c8a24a", None), kerah_="#ffffff", dalam="#ffffff", tali="#ffffff", hiasan=(), motif_obi=None, tabi=False, sol="#7a4a2e", tali_kaki="#c23a3a", tangan_=True, simpul=True, hem=.115):
    """yukata / kimono festival berlengan lebar"""
    k_kimono(w, kerah_, dalam, motif, hiasan, True, hem); k_obi(obi_[0], obi_[1], motif=motif_obi, tali=tali, simpul=simpul); k_dalaman(gelap(w, .5)); (k_tabi("#ffffff", sol, tali_kaki) if tabi else k_sandal(sol, tali_kaki)); tangan_ and k_tangan(); potong_kaki(hem + .12)
def s_silat(w="#1d1b22", lis="#d8b25a", sabuk_="#c23a3a", songket=("#7a1f2c", "#e0b84e", "#f4dc92"), P_=True, celana=None, lambang=None, tangan_=True, sarung=True, motif=None):
    """baju silat: atasan longgar, celana longgar, kain songket di pinggang, sabuk berjuntai, tanpa alas kaki tinggi"""
    k_atasan(P_, .0110, .335, .062, .057, .735, .024, "v", 1.158); hi = [h_belahan(None), h_lis_bawah(.735, .012, lis), h_lengan(.318, .36, lis)]; lambang and hi.append(cap_ikon(lambang[0], .070, 1.010, .022, lambang[1], lambang[2])); lambang and hi.append(cap_ikon(lambang[0], 0, .985, .056, lambang[1], lambang[2], -1)); kain("k_atas", w, motif, hi); _bawah("longgar", celana or w, hiasan=[h_lis_bawah(.150, .012, lis)]); cat_polos(k_sabuk=sabuk_)
    if sarung: kain_bawah("k_songket", lambda t: .560 + .050 * cos(t - .5), .872, [(.88, .134, .116, .008), (.82, .151, .134, .006), (.76, .168, .153, .004), (.68, .184, .169, .002), (.56, .199, .184, .002), (.40, .212, .198, 0)], nama="kain_bawah"); mt = pola("songket", songket[1], songket[0], jarak=.034, a=.9); kain("k_songket", songket[0], mt, [h_lis_bawah(.0, .0, songket[1])], 0); TK.LUKIS["k_songket"] = _songket(songket, mt)
    F = dada_(P_, .010).atau(kerucut([(.70, .165, .148, .002), (.78, .158, .140, .004), (.86, .138, .121, .008), (.905, .128, .112, .010)]), .01); lilit("sabuk", F, .862, .042, .0040, .0060, "k_sabuk", lambda V: w_batang(V, .815, .955)); z = permukaan_z(F, .060, .855)
    for k, (dx, pj) in enumerate(((.052, .24), (.078, .19))): strip_kain(f"ujung_sabuk_{k}", [A(dx, .860, z + .008), A(dx + .006, .80, z + .018), A(dx + .010, .74, z + .026), A(dx + .014, .862 - pj, z + .028)], [.012, .017, .019, .020], .0036, Z_, "pinggul", "k_sabuk", (f"sabuk_juntai_{k}", (2, 12, 26), (34, 26)), "lurus", 28, 7)
    telapak("kulit_tubuh"); kaki("kulit_tubuh", y_bawah=.095, warna_pinggul="k_dalaman"); potong_kaki(.215); tangan_ and k_tangan()
def _songket(w, mt):
    W1 = rgb(w[0])
    def f(P, N, b): v = b["uvp"][:, 1]; a = np.arctan2(P[:, 0], P[:, 2]); c = np.tile(W1, (len(P), 1)) * (1 + .05 * N[:, 1])[:, None]; c = lerp(c, *mt(a * .17, P[:, 1])); u = v % 2; c = np.where((np.abs(u - .93) < .035)[:, None] | (np.abs(u - .84) < .012)[:, None], rgb(w[1]), c); c = lipat_kain(c, np.sin(a * 9) * sst(u, .2, .9), .80, 1.08, .4); return np.where((v > 1.5)[:, None], W1 * .5, c)
    return f
def s_mantel(w, syal_=("#c8463c", None), bawah=("panjang", "#2f3548"), bot_=("#4a3226", "#2a1c16"), kancing="#e8d9b8", P_=True, bulu=None, pola_=None, y=.480, tangan_=True, dalam="#e9e2d6", lambang=None):
    """mantel musim dingin selutut dengan syal; bulu = warna bulu tebal di ujung lengan dan bawah"""
    k_atasan(P_, .003, .30, .046, .037, .80, .0, "tegak", kulit_=False); kain("k_atas", dalam); hi = [h_kancing([1.03, .955, .880, .805], kancing, .030, .0085), h_kancing([1.03, .955, .880, .805], kancing, -.030, .0085), h_belahan(None, x=-.006, y0=.50, y1=1.12), h_saku(-.088, .790, .034, .012, None, False), h_saku(.088, .790, .034, .012, None, False)]
    if bulu: hi += [h_lis_bawah(y, .040, bulu), h_lengan(.312, .37, bulu)]
    else: hi += [h_lengan(.300, .305, gelap(w, .5), False)]
    lambang and hi.append(cap_ikon(lambang[0], 0, .985, .050, lambang[1], lambang[2], -1)); k_jaket(w, gelap(w, .5), y, .350, .064, .055, .018, (.002, .012), P_, None, hi, pola_, .10, leher=.060); k_syal(syal_[0], garis_=syal_[1]); _bawah(*bawah); k_sepatu(.205, bot_[0], bot_[1], None, None, "#d9c7a8"); tangan_ and k_tangan()
def s_olahraga(w, strip="#ffffff", bawah=None, sepatu_=("#ffffff", "#ffffff", None), P_=True, lambang=None, atas2=None, jaket_=True, tangan_=True, kaus="#ffffff"):
    """baju olahraga: jaket latihan beresleting dan celana bergaris, atau kaos dan celana pendek (jaket_=False)"""
    if jaket_: k_atasan(P_, .0085, .354, .056, .043, .780, .018, "tegak"); hi = ([h_bahu(atas2, 1.050, .30, strip)] if atas2 else []) + [h_resleting(), h_strip_lengan(strip, .0075, .16), h_strip_lengan(strip, .0075, -.44), h_lis_bawah(.780, .018, gelap(w, .8)), h_lengan(.336, .37, gelap(w, .8))]
    else: k_atasan(P_, .0085, .125, .056, .052, .760, .016); hi = ([h_bahu(atas2, 1.065, .25, strip)] if atas2 else []) + [h_lengan(.105, .13, strip), h_lis_bawah(.760, .010, strip)]
    if lambang: hi += [cap_ikon(lambang[0], .062, 1.020, .018, lambang[1], lambang[2]), cap_ikon(lambang[0], 0, .985, .050, lambang[1], lambang[2], -1)]
    kain("k_atas", w, None, hi); b_ = bawah or (("panjang", w) if jaket_ else ("pendek", w)); _bawah(b_[0], b_[1], hiasan=[h_strip_celana(strip, .0055, 2)], kaus=kaus, lis_kaus=strip, tinggi_kaus=.235); k_sepatu(.092, sepatu_[0], sepatu_[1], sepatu_[2] or strip); tangan_ and k_tangan()
def s_jas(jas="#22242e", rompi="#7a2f3f", kemeja="#ffffff", dasi="#d8b25a", celana=None, P_=False, lis="#d8b25a", y=.560, motif=None, lambang=None, kelepak=None, tangan_=True, sarung=None, sepatu_=("#1c1a20", "#121016", None, None, None)):
    """setelan pesta: jas panjang berkelepak, rompi, dasi"""
    k_atasan(P_, .0050, .345, .048, .038, .765, .012, kulit_=False); kain("k_atas", rompi, motif, [h_bahu(kemeja, 1.085, .9), h_warna_lengan(kemeja, -.02), h_belahan(None, y1=1.03), h_kancing([1.01, .965, .92, .875, .83], lis)]); k_kerah_lipat(kemeja); k_dasi(dasi, dada_(P_, .007), .120); hi = [h_kerah_jas(kelepak or gelap(jas, .7, ("#8a7a5a", .12)), .050, .930, (.040, .066), y), h_lengan(.306, .310, lis, False), h_kancing([.880, .835], lis, .088), h_lis_bawah(y, .006, lis, False)]; lambang and hi.append(cap_ikon(lambang[0], .088, 1.020, .015, lambang[1], lambang[2]))
    k_jaket(jas, gelap(rompi, .7), y, .340, .056, .046, .012, (.040, .066), P_, None, hi, None, .08); _bawah("panjang", celana or jas, longgar=.006); k_sepatu(.080, *sepatu_); k_sarung_tangan(sarung) if sarung else (tangan_ and k_tangan())
def s_gaun(w, rok2=None, motif=None, pita_="#e8c96a", lis="#ffffff", lengan=.115, hem=.200, kerah_=None, sepatu_=("#e9dcd0", "#c9b8a8", None, None, None), gradasi=None, lebar=1.22, motif_atas=None, tangan_=True, kancing=None):
    """gaun panjang melebar dengan pita pinggang"""
    k_atasan(True, .0055, lengan, .054, .050 if lengan < .2 else .040, .800, .010, "bulat", 1.156); kain("k_atas", w, motif_atas, [h_lengan(lengan - .018, lengan + .02, lis), *([h_kancing([1.09, 1.045, 1.00, .955], kancing)] if kancing else [])], .7); kerah_ and k_kerah_lipat(kerah_); k_dalaman(gelap(rok2 or w, .6)); hi = ([h_gradasi(gradasi, hem, hem + .34)] if gradasi else []) + ([h_tabur_bawah(motif, hem, hem + .42)] if motif else []) + [h_lis_bawah(hem - .008, .018, lis, True)]; k_rok_panjang(rok2 or w, hem, None, hi, 0, lebar, .868); F = dada_(True, .007).atau(kerucut([(.80, .137, .119, .006), (.86, .127, .110, .008), (.905, .119, .105, .010)]), .01)
    lilit("sabuk", F, .862, .036, .0035, .0050, "k_sabuk", lambda V: w_batang(V, .815, .955)); pita("k_sabuk", (0, .872, -.128), 1.0, True, -1); cat_polos(k_sabuk=pita_); kaki("k_kaki", y_bawah=.095, warna_pinggul="k_dalaman"); k_warna_kaki(.20, "#ffffff"); k_sepatu(.070, *sepatu_); tangan_ and k_tangan(); potong_kaki(hem + .11)
def s_zirah(tunik="#2f3a55", pelat="#b9c2cf", lis="#d8b25a", celana="#2a2c36", kain_=None, P_=True, lambang=None, bot_=("#3a2c28", "#1c1614"), sabuk_="#5a3a26", bahu_=True, tangan_="#3a2e2a", motif=None, y=.640):
    """zirah ringan: tunik, pelat dada, pelindung lengan, bahu, dan kaki"""
    k_atasan(P_, .0040, .300, .050, .034, .80, .012, "tegak", kulit_=False); kain("k_atas", tunik, motif, [h_lengan(.10, .112, lis)]); kain_bawah("k_kain_depan", lambda t: y + .035 * abs(sin(t)), .872, nama="kain_bawah"); kain("k_kain_depan", kain_ or tunik, motif, [h_lis_bawah(y, .010, lis, True, lambda t: .035 * np.abs(np.sin(t)))], 0); _bawah("panjang", celana, longgar=.004); k_zirah_dada(pelat, lis, P_, lambang); k_sabuk(sabuk_, .838, .032, lis, kerucut([(.70, .160, .144, .002), (.78, .144, .128, .004), (.86, .134, .117, .008), (.905, .126, .110, .010)])); k_pelindung(pelat, lis, True, True, bahu_); k_sepatu(.150, bot_[0], bot_[1], None, None, None); k_sarung_tangan(tangan_) if isinstance(tangan_, str) else (tangan_ and k_tangan())
def s_santai(w, bawah=("pendek", "#3f6fa8"), motif=None, P_=True, lis=None, alas=("#8a5a3a", "#3a2c28"), lambang=None, kemeja=None, tangan_=True, sepatu_=None):
    """musim panas: kaos bermotif, celana pendek atau rok, sandal; kemeja = (warna, motif) kemeja pantai terbuka di atas kaos"""
    k_atasan(P_, .0080, .120, .056, .053, .750, .016, kulit_=not kemeja); hi = [h_lengan(.104, .13, lis), h_lis_bawah(.750, .010, lis)] if lis else []; lambang and hi.append(cap_ikon(lambang[0], 0, .990, .038, lambang[1], lambang[2])); kain("k_atas", w, motif, hi)
    if kemeja: k_jaket(kemeja[0], gelap(kemeja[0], .6), .735, .135, .064, .062, .016, (.034, .066), P_, None, [h_lengan(.118, .15, gelap(kemeja[0], .8))], kemeja[1]); lengan_kulit(.085); k_kerah_lipat(gelap(kemeja[0], .9), .036, .022, .060)
    _bawah(bawah[0], bawah[1], *(bawah[2:]), kaus=("#ffffff" if sepatu_ else TK.WAJAH["kulit"]), tinggi_kaus=.17 if sepatu_ else .09); k_sepatu(.085, *sepatu_) if sepatu_ else k_sandal(*alas); tangan_ and k_tangan()
def s_malam(w="#23242f", syal_="#7a2f3f", lis="#8d99ab", P_=True, motif=None, lambang=None, tangan_="#23242f", bot_=None, juntai=.34):
    """pakaian malam: baju pas badan, celana longgar terikat, pelindung ringan, syal berjuntai"""
    k_atasan(P_, .0040, .300, .049, .034, .775, .014, "tegak", kulit_=False); kain("k_atas", w, motif, [h_belahan(None, x=.012, y0=.90), h_lengan(.10, .106, lis, False)] + ([cap_ikon(lambang[0], 0, .985, .048, lambang[1], lambang[2], -1)] if lambang else [])); k_celana(.150, .015, .004); kain("k_celana", w, None, [h_lis_bawah(.330, .010, lis)]); k_dalaman(); k_sabuk(gelap(syal_, .8), .826, .044, lis); k_pelindung(gelap(w, 1.45, ("#8088a0", .18)), lis, True, True, False); k_syal(syal_, ((1, juntai), (1, juntai * .76)), .029); k_sepatu(.110, bot_ or gelap(w, .7), gelap(w, .5), None, None, None); k_sarung_tangan(tangan_) if isinstance(tangan_, str) else (tangan_ and k_tangan())
