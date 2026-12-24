"""Kupu-kupu: sayap bersisik jingga berurat hitam dengan titik putih, badan berbulu, sungut bergada, belalai pengisap yang bisa bergulung. Klip: Hinggap, Terbang."""
import sys; sys.path.insert(0, '..'); sys.path.insert(0, '.')
from serangga import *
h = Artropoda('Kupu-kupu'); S_ = .05; h.fps = 60
ht, ck, pt = lin('#1b1512'), lin('#4a3524'), lin('#f4ecdc')
h.tulang('dada', None, (0, .34, .10)); h.tulang('kepala', 'dada', (0, .355, .255)); h.ne = h.deret('perut', 'dada', [(0, .335, -.04), (0, .315, -.20), (0, .295, -.36)])
BL = [(0, .315, .345), (0, .265, .375), (0, .215, .398), (0, .165, .415), (0, .115, .428), (0, .068, .438), (0, .022, .445)]; par = 'kepala'
for i, p in enumerate(BL[:-1]): h.tulang('belalai%d' % (i + 1), par, p); par = 'belalai%d' % (i + 1)
def w_b(P, N, px, info): n = len(P); x, y, z = P.T; w = np.tile(ht, (n, 1)); w = campur(w, ck, ss((fbm(P / .03, 3, 4) + .1) / .4) * .5); return campur(w, pt, ss((np.sin(z * 9 * 1.) * 0 + fbm(P / .022, 2, 8) - .34) / .05) * .8)
kb = kat_kitin(w_b, .62, .10, .02)
M = Medan().tambah(elips((0, .345, .105), (.098, .108, .155))); M.tambah(elips((0, .350, .235), (.055, .058, .06)), .03); jd = h.ruas(M, .010, 1200, kb, 'dada'); M = Medan().tambah(elips((0, .355, .305), (.066, .066, .062))); M.tambah(urat([(.022, .325, .345), (.026, .345, .400)], [.018, .008]), .01); M.tambah(urat([(-.022, .325, .345), (-.026, .345, .400)], [.018, .008]), .01); jk = h.ruas(M, .007, 700, kb, 'kepala'); M = Medan().tambah(elips((.052, .362, .322), (.034, .046, .042))); h.ruas(M, .0052, 420, cat_majemuk('#2a1812', '#7a4a2a', .0062, .10), 'kepala', dua=True)
RZ = [-.10, -.17, -.24, -.31, -.38, -.45]; rp = lambda P: np.min([np.abs(P[:, 2] - z) for z in RZ], 0)
M = Medan().tambah(lorong([((.338, .02), .060, .062, .060), ((.330, -.10), .062, .064, .062), ((.310, -.28), .054, .056, .054), ((.288, -.45), .034, .034, .034), ((.278, -.52), .014, .014, .014)], (.03, .015))); M.geser(lambda P: -.0042 * np.exp(-(rp(P) / .008) ** 2)); jp = dari_medan(M, .0085, 1500, detail=True); jp.medan = M; fp = h.ruas_bobot(['dada'] + h.ne, (0, .277, -.54), .4); h.b.tambah(jp, kat_kitin(lambda P, N, px, info: campur(campur(w_b(P, N, px, info), lin('#7a5a36'), ss((.31 - P[:, 1] - .10 * P[:, 2]) / .03) * .6), pt, np.exp(-(rp(P) / .006) ** 2) * ss((np.abs(P[:, 0]) - .03) / .01) * .8), .6, .1, .02)[0], tulang=fp)
j = sapu(haluskan_jalur(BL, 4), lingkaran(1., 7), skala=np.linspace(.0085, .0050, len(haluskan_jalur(BL, 4))), tajam=80); fb = h.ruas_bobot(['belalai%d' % i for i in range(1, 7)], BL[-1], .5); h.b.tambah(j, kat_kitin('#2a1c14', .4)[0], tulang=fb, kepadatan=.6); h.sungut('sungut', 'kepala', [(.022, .405, .335), (.120, .500, .560), (.250, .560, .790), (.300, .570, .870)], (.0062, .0050), kat_kitin('#1b1512', .45), tulang_=4, gada=2.6, ruas_=26, segitiga=300)
# sayap: lukisan sisik
def lukis(H, W, belakang):
    y, x = np.mgrid[0:H, 0:W]; u, v = (x + .5) / W, (y + .5) / H; P = np.stack([u.ravel() * 30, v.ravel() * 22, 0 * u.ravel()], 1); g = fbm(P, 3, 3).reshape(H, W); s = derau(np.stack([u.ravel() * 210, v.ravel() * 40, 0 * u.ravel()], 1), 5).reshape(H, W); a, b, c = (np.array(ke_srgb(lin(q))) for q in ('#e8761c', '#f6b13a', '#160f0c')); m = np.clip(.75 - u * .8 + .25 * g, 0, 1)[..., None]; C = a * (1 - m) + b * m
    if not belakang: tp = np.minimum((1 - u) * 1.05 + .02, (1 - v) * .62 + .10 * (1 - u)); tp = np.minimum(tp, v * 1.4 + .03); ur = [(.10, .16), (.24, .36), (.38, .52), (.55, .68), (.75, .84)]; bt_ = .135 + .02 * g; sudut = ss((u - .60 + .35 * v) / .10) * 0
    else: tp = np.minimum((1 - u) * .9, (1 - v) * .72); ur = [(.16, .10), (.32, .26), (.48, .44), (.62, .62), (.78, .80), (.92, .93)]; bt_ = .150 + .02 * g
    k = ss((bt_ - tp) / .035)
    for i, (p, q) in enumerate(ur): w = p + (q - p) * u; k = np.maximum(k, np.exp(-((v - w) / (.011 + .006 * u)) ** 2) * ss((u - (.05 if i % 2 == 0 else .22)) / .1))
    if not belakang: k = np.maximum(k, np.exp(-((u - .44 - .10 * np.abs(v - .32)) / .014) ** 2) * ss((v - .12) / .03) * ss((.55 - v) / .03)); k = np.maximum(k, ss((u + .35 * (1 - v) - .92) / .05))
    k = np.maximum(k, ss((.05 - u) / .03) * .7); C = C * (1 - k[..., None]) + c * k[..., None]
    for d0, r, n_ in ((.055, .013, 26), (.100, .010, 26)):                                         # dua baris titik putih di tepi hitam
        t = (u * .5 + (1 - v) * .0 + v * .5) if False else np.arctan2(1 - v, 1 - u) ; q = (t * n_ * .62) % 1 - .5; dd = np.hypot((tp - d0) / r, q / .24); C = C * (1 - (np.clip((1.1 - dd) * 3, 0, 1) * k)[..., None]) + np.array(ke_srgb(pt)) * (np.clip((1.1 - dd) * 3, 0, 1) * k)[..., None]
    if not belakang:
        for cu, cv, ru, rv in ((.78, .16, .045, .055), (.84, .30, .035, .050), (.72, .30, .030, .045), (.90, .45, .026, .040)): m = np.clip((1 - np.hypot((u - cu) / ru, (v - cv) / rv)) * 5, 0, 1)[..., None]; C = C * (1 - m) + np.array(ke_srgb(pt)) * m
    return np.clip(C * (1 + .10 * s + .06 * g)[..., None], 0, 1)
b1, b2 = Bahan('sayap_depan', '#ffffff', .58, 0., t_warna=jpeg(lukis(384, 640, False), 90, 0), dua_sisi=True), Bahan('sayap_belakang', '#ffffff', .58, 0., t_warna=jpeg(lukis(384, 512, True), 90, 0), dua_sisi=True); SD, SB = (.050, .425, .140), (.050, .418, .050)
j1 = sayap_jala([(.050, .425, .190), (.42, .440, .470), (.86, .455, .690), (1.12, .462, .715), (1.17, .465, .650)], [(.050, .423, .085), (.42, .432, .000), (.78, .446, .050), (1.02, .456, .270), (1.13, .463, .470), (1.17, .465, .640)], b1, n=26, m=13, camber=.03); pasang_sayap(h, j1, 'sayap_depan', [SD, (.42, .435, .24), (.80, .450, .38), (1.17, .465, .64)], b1)
j2 = sayap_jala([(.050, .418, .080), (.42, .424, .080), (.76, .430, -.030), (.90, .432, -.190), (.915, .432, -.260)], [(.050, .416, .015), (.075, .416, -.300), (.240, .420, -.570), (.480, .425, -.650), (.730, .430, -.520), (.880, .432, -.360), (.915, .432, -.270)], b2, n=24, m=13, camber=.03); pasang_sayap(h, j2, 'sayap_belakang', [SB, (.36, .424, -.14), (.915, .432, -.27)], b2)
# bulu badan
for jx, tl, m, L, sd in ((jd, 'dada', 420, .055, 3), (jk, 'kepala', 120, .034, 4), (jp, None, 160, .034, 5)):
    P_, N_ = titik_acak(jx, m, sd, (lambda V, N: 1. * (np.hypot(V[:, 0], V[:, 1] - .36) < 9) * ((V[:, 2] < .335) if tl == 'kepala' else 1.))); b_ = jumbai(P_ - N_ * .003, N_ * .6 + np.array([0, 0, -.7]), L, .0052, ck * 1.1, tebal=.5, n=2, lengkung=.2, seed=sd, acak=.4, ujung=.1, warna2=lin('#8a6a44'), bahan=bahan_serat('bulu_kitin', 3, 5, .6, .25), gelap_pangkal=.6)
    if tl: b_.kaku(h.r.idx[tl])
    else: b_.J, b_.W = empat(fp(b_.V))
    h.jala.append(b_)
kk_ = kat_kitin('#1f1712', .5); RK = [(.011, .012, .009), (.0085, .0075, .0065), (.006, .005, .0035)]
for no, P in ((1, [(.050, .250, .200), (.140, .270, .330), (.200, .090, .385), (.225, .008, .450)]), (2, [(.058, .240, .110), (.190, .265, .120), (.260, .090, .090), (.285, .008, .060)]), (3, [(.052, .245, .020), (.170, .270, -.090), (.250, .090, -.170), (.275, .008, -.230)])): h.kaki(no, 'dada', P, RK, kk_, segitiga=(130, 110, 80), cakar=(.018, .0035), duri_=[(1, 5, .018)])
h.rakit(768, 512)
def bel(b): return {'belalai%d' % (i + 1): rotx(-(1 - b) * (.55 if i == 0 else 1.28 + .10 * i)) for i in range(6)}                          # b 0 = bergulung, 1 = lurus
sgt = lambda t, D, a=.05, k=1: {n % q: euler((a * np.sin(TAU * k * t / D - .5 * i + (0 if sg > 0 else 1.2)), 0, 0)) for i, n in enumerate(h.sgt) for q, sg in SISI.items()}
def buka(s, l=0.): return gab({'sayap_depan1_' + q: rotz(sg * s) for q, sg in SISI.items()}, {'sayap_belakang1_' + q: rotz(sg * (s * .97 + .01)) for q, sg in SISI.items()}, {'sayap_depan%d_%s' % (i, q): rotz(sg * l) for i in (2, 3) for q, sg in SISI.items()}, {'sayap_belakang2_' + q: rotz(sg * l) for q, sg in SISI.items()})
SW = PchipInterpolator([0, .7, 1.5, 2.2, 3.1, 4.], [.30, .12, 1.30, .45, .95, .30])
def hinggap(t): u = t / 4.; s = float(SW(t)); ds = float(SW(t, 1)) if 0 < t < 4 else 0.; b = float(jendela(t, .5, 3.3, .5)); return h.berdiri(gab(buka(s, -.030 * ds), bel(b), sgt(t, 4., .06, 2), {'kepala': rotx(.10 * b + .02 * np.sin(TAU * 3 * u)), 'perut1': rotx(-.03 * np.sin(TAU * 2 * u)), 'perut2': rotx(-.03 * np.sin(TAU * 2 * u - .6))}), {'dada': np.array([0, .004 * np.sin(TAU * u), 0])})
def terbang(t):
    u = t / .4; p = 2 * u; s = np.sin(TAU * p); y = .42 - .060 * np.sin(TAU * p - .5); R = gab(kepak(h, p, .98, .32, 'sayap_depan', 3, .22, .28, .8, .16), kepak(h, p - .045, .92, .30, 'sayap_belakang', 2, .25, .15, .9, .0)); return h.berdiri(gab(R, bel(0.), sgt(t, .4, .05, 1), {'dada': rotx(-.12 + .10 * np.sin(TAU * p + .6)), 'perut1': rotx(-.12 * np.sin(TAU * p)), 'perut2': rotx(-.10 * np.sin(TAU * p - .5)), 'kepala': rotx(.06)}), {'dada': np.array([0, y, 0])}, {('k' if sg > 0 else 'n') + str(i): (-sg * .10, y + .08, (.0 if i == 1 else -.06 if i == 2 else -.10), .8, 0) for sg in (1, -1) for i in (1, 2, 3)})
h.tambah_klip('Hinggap', 4., hinggap); h.tambah_klip('Terbang', .4, terbang); h.simpan('kupu_kupu', skala=S_)
