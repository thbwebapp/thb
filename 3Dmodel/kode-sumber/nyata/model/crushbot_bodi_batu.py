"""Bodi Crush Bot: batu. Bongkah batu alam bersegi dengan retakan dalam dan lumut, diikat dua sabuk baja berbaut, mata menyala di celah batu. Klip: Diam, Maju, Mundur, Belok_Kiri, Belok_Kanan, Kena, Menang."""
import sys; sys.path.insert(0, '..'); sys.path.insert(0, '.')
from tarung import *
h = Bodi('Bodi Batu', .45); h.sasis(.46, pegas=None); h.soket(); h.roda_(6, m=18, dalam=.0080, r_dalam=.56); hp = GELAP()
def bongkah(c, r, seed, tajam=.35):
    """Batu bersegi: elipsoid dipotong bidang acak."""
    rg = np.random.default_rng(seed); n = satuan_baris(rg.normal(size=(20, 3))); c, r = np.asarray(c, float), np.asarray(r, float); k = rg.uniform(.68, .93, 20)
    def f(P): Q = (P - c) / r; d = np.linalg.norm(Q, axis=1); e = (Q @ n.T - k).max(1); q = np.maximum(d - 1, e); return q * r.min() * .82
    return bebas(f, c - r * 1.05, c + r * 1.05)
M = Medan(); [M.tambah(bongkah(c, r * 1.10 if 0 else np.asarray(r) * 1.08, s), .006) for c, r, s in (((0, .205, -.030), (.290, .150, .330), 1), ((.130, .245, .130), (.165, .115, .170), 2), ((-.140, .250, .060), (.170, .125, .190), 3), ((.120, .255, -.220), (.165, .115, .175), 4), ((-.110, .240, -.260), (.170, .110, .160), 5), ((0, .225, .280), (.175, .100, .135), 6), ((.0, .292, -.060), (.140, .078, .150), 7), ((.215, .190, -.040), (.095, .085, .130), 8), ((-.220, .185, -.110), (.090, .080, .120), 9))]; M.iris(kotak((0, .41, -.02), (.600, .60, .84), .01), .008)
rt = [[(-.030, .43, .30), (.010, .43, .17), (-.045, .43, .06), (.030, .43, -.06), (-.020, .43, -.19), (.040, .43, -.33)], [(-.045, .43, .06), (-.140, .43, .02), (-.215, .43, .055), (-.29, .43, .02)], [(.030, .43, -.06), (.130, .43, -.03), (.200, .43, -.075), (.29, .43, -.05)], [(-.020, .43, -.19), (-.120, .43, -.165), (-.205, .43, -.215), (-.29, .43, -.18)]]
def retak(P):
    d = np.full(len(P), 9.); w = fbm(P / .03, 3, 9) * .010
    for L in rt:
        for a, b in zip(L[:-1], L[1:]): a, b = np.array([a[0], a[2]]), np.array([b[0], b[2]]); e = b - a; X = P[:, [0, 2]] + w[:, None]; t = np.clip(((X - a) @ e) / (e @ e), 0, 1); d = np.minimum(d, np.linalg.norm(X - a - t[:, None] * e, axis=1))
    return d + 9 * (P[:, 1] < .17)
rl = lambda P: .0060 * fbm(P / .055, 5, 3) + .0022 * fbm(P / .010, 3, 5) - .0085 * np.exp(-(retak(P) / .0055) ** 2)
def cat_b(P, N, px, info): n = len(P); f = fbm(P / .06, 5, 3); g = fbm(P / .008, 3, 5); s = derau(P / .0030, 6); c = np.exp(-(retak(P) / .0050) ** 2); w = campur(np.tile(lin('#8a8378'), (n, 1)), lin('#b7ab97'), np.clip(.5 + 1.2 * f, 0, 1)) * (.86 + .30 * g + .40 * (s - .5) - .25 * np.clip(.95 - info['ao'], 0, 1))[:, None]; w = campur(w, lin('#3a3530'), ss((-.12 - fbm(P / .11, 4, 21)) / .10) * .55); w = w * (1 - .93 * c)[:, None]; return dict(warna=np.clip(w, .01, .97), kasar=np.clip(.90 + .06 * g, 0, 1), logam=np.zeros(n))
h.sdf(M, .0078, 12000, cat_b, 'badan', tinggi=rl, h_normal=.0022); K = KulitBodi(M, .009, 8000)
# lumut: tambalan tipis berbulu di sisi atas
nm = lambda P: fbm(P / .075, 4, 12); lm = lambda P: np.maximum(.10 - nm(P) - 1.6 * np.clip(P[:, 1] - .29, -.05, .04), .215 - P[:, 1]); h.stiker(K, lm, lambda P, N, px, info: (lambda f, g, n: dict(warna=np.clip(campur(np.tile(lin('#4f6b24'), (n, 1)), lin('#8ea23c'), np.clip(.5 + .9 * f, 0, 1)) * (.65 + .7 * g)[:, None], 0, 1), kasar=np.full(n, .97), logam=np.zeros(n)))(fbm(P / .012, 3, 4), derau(P / .0022, 8), len(P)), naik=.0022)
# sabuk baja mengikuti permukaan
for z in (.055, -.205):
    Q = [];
    for a in np.linspace(-.10, np.pi + .10, 41): d = np.array([np.cos(a), np.sin(a), 0]); r = np.linspace(.42, .05, 160); p = np.array([0, .150, z]) + d * r[:, None]; v = M.nilai(p, detail=False); i = np.flatnonzero(v < 0); Q.append(p[i[0]] if len(i) else p[-1])
    Q = np.array(Q); 
    for _ in range(3): R_ = np.hypot(Q[:, 0], Q[:, 1] - .15); R2 = np.maximum(np.convolve(np.pad(R_, 2, 'edge'), [.1, .2, .4, .2, .1], 'valid'), R_ * .985); Q[:, :2] = np.array([0, .15]) + (Q[:, :2] - np.array([0, .15])) * (R2 / R_)[:, None]
    dr = satuan_baris(Q - np.array([0, .15, z])); Q = Q + dr * .0045; h.tambah(sapu(Q, persegi(.034, .0065, .0015, 1), atas=(0, 1, .001)) if 0 else (lambda V, F: Jala(V, F, normal_jala(V, F), None))(*(lambda A: (A, np.array([(i * 4 + k, i * 4 + (k + 1) % 4, i * 4 + 4 + (k + 1) % 4) for i in range(len(Q) - 1) for k in range(4)] + [(i * 4 + k, i * 4 + 4 + (k + 1) % 4, i * 4 + 4 + k) for i in range(len(Q) - 1) for k in range(4)])))(np.stack([Q + dr * .0040 + (0, 0, .018), Q + dr * .0040 - (0, 0, .018), Q - dr * .0060 - (0, 0, .018), Q - dr * .0060 + (0, 0, .018)], 1).reshape(-1, 3))) if 0 else gabung([sapu(Q + dr * 0, persegi(.0075, .0360, .0015, 1), atas=(0, 0, 1))]), cat_k('cat', .30, kotor=.6), 'badan', kepadatan=.8); h.tambah([baut(Q[i] + dr[i] * .0036, dr[i], .0072) for i in (3, 9, 15, 25, 31, 37)], BAJA(.3), 'badan', kepadatan=.4)
# sabuk memanjang di punggung, pelat samping berwarna, dan garis aksen
Q = []
for z in np.linspace(-.345, .300, 34): y = np.linspace(.50, .15, 200); v = M.nilai(np.stack([0 * y + .0, y, 0 * y + z], 1), detail=False); i = np.flatnonzero(v < 0); Q.append((.0, y[i[0]] if len(i) else .2, z))
Q = np.array(Q)
for _ in range(4): Q[:, 1] = np.maximum(np.convolve(np.pad(Q[:, 1], 2, 'edge'), [.1, .2, .4, .2, .1], 'valid'), Q[:, 1] - .001)
h.tambah(sapu(Q + (0, .0070, 0), persegi(.0480, .0075, .0015, 1), atas=(0, 1, 0)), cat_k('cat', .30, kotor=.6), 'badan', kepadatan=.8); h.tambah(sapu(Q + (0, .0112, 0), persegi(.0150, .0030, .0008, 1), atas=(0, 1, 0)), cat_k('cat2', .30, kotor=.5), 'badan', kepadatan=.6); h.tambah([baut(Q[i] + (sg * .0165, .0108, 0), (0, 1, 0), .0060) for i in (2, 9, 16, 23, 30) for sg in (-1, 1)], BAJA(.3), 'badan', kepadatan=.4)
for sg in (-1, 1): h.tambah([plat(poli_bulat([(-.215, .108), (-.200, .218), (.060, .218), (.075, .108)], .012), .0100, sg * .2990, .002)], cat_k('cat', .28, kotor=.6), 'badan', kepadatan=.9); h.tambah([plat(poli_bulat([(-.196, .158), (-.193, .176), (.051, .176), (.054, .158)], .003), .0030, sg * .3050, .0005)], cat_k('cat2', .28, kotor=.5), 'badan', kepadatan=.6); h.tambah([baut((sg * .3040, y, z), (sg, 0, 0), .0060) for z in (-.190, -.110, -.030, .050) for y in (.124, .202)], BAJA(.3), 'badan', kepadatan=.35)
# mata di celah dan rahang batu
E_ = [di_kulit(M, (sg * .066, .262, .420))[0] for sg in (-1, 1)]; [h.lampu_bulat(e + np.array([0, 0, .002]), (sg * .2, .05, 1), .0190, rumah=polos('#101113', .8)) for e, sg in zip(E_, (-1, 1))]; A_ = Medan(); [A_.tambah(kotak(e + np.array([sg * .004, .0270, -.002]), (.070, .024, .044), .008, rotz(sg * .22))) for e, sg in zip(E_, (-1, 1))]; h.sdf(A_, .0068, 900, cat_b, 'badan', tinggi=lambda P: .003 * fbm(P / .02, 4, 3), kepadatan=.8)
h.bara([balok((.040, .016, .010), .004, 1, c=(sg * .150, .150, -.4350)) for sg in (-1, 1)]); h.tambah([balok((.056, .030, .016), .004, 1, c=(sg * .150, .150, -.4280)) for sg in (-1, 1)], hp, 'badan', kepadatan=.4)
h.rakit(1536, 1024); h.klip_baku(); h.simpan('crushbot_bodi_batu', info=dict(game='Crush Bot'))
