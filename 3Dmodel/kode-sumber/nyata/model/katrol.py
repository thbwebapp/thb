"""Katrol: alat peraga IPA dengan tiga jenis katrol pada satu rangka kayu dan baja, yaitu katrol tetap, katrol bebas, dan katrol majemuk.
Papan berskala sentimeter, roda beralur pada poros berbaut, anak timbangan kuningan, tali pilin yang benar-benar berjalan lewat alur roda, dan pegangan tarik dengan panah arah gaya.
Klip: Diam, Katrol Tetap, Katrol Bebas, Katrol Majemuk."""
import sys; sys.path.insert(0, '..'); sys.path.insert(0, '.')
from mesin import *
h = Mesin('Katrol'); RK, ZR, YB = .042, .058, .050                      # jari-jari alur (sumbu tali), bidang tali, permukaan alas
YP, YF, YA = .985, .815, .922                                             # palang, pusat katrol tetap, titik gantung tali
X1, X2, X3m, X3f = -.310, -.005, .255, .339                                # sumbu tiap perangkat
YL1, YM2, YM3 = .184, .300, .300; H1, H2, H3 = .300, .180, .180           # letak awal dan tinggi angkat
YH1, YH2, YH3 = .640, .585, .560                                           # ujung tali (pegangan) saat awal
F1, F3 = np.array([X1, YF]), np.array([X3f, YF])
# ---------------------------------------------------------------- jalur tali (mm nyata): daftar ruas lurus dan busur
def jalan(ruas, s):
    for i, r in enumerate(ruas):
        akhir = i == len(ruas) - 1
        if r[0] == 'g':
            a, b = np.asarray(r[1], float), np.asarray(r[2], float); L = np.linalg.norm(b - a); e = (b - a) / L
            if s <= L or akhir: return a + e * s, np.arctan2(e[1], e[0])
        else:
            c, R, a0, a1 = r[1:]; L = abs(a1 - a0) * R; sg = np.sign(a1 - a0)
            if s <= L or akhir: q = a0 + sg * s / R; return np.asarray(c) + R * np.array([np.cos(q), np.sin(q)]), q + sg * np.pi / 2
        s -= L
def jalur1(u, ay=0.): T = F1 + (RK, 0); return [('g', (X1 - RK, YL1 + u), (X1 - RK, YF)), ('b', F1, RK, np.pi, 0), ('g', T, T + np.array([np.sin(ay), -np.cos(ay)]))]
def jalur2(u): M = np.array([X2, YM2 + u]); return [('g', (X2 - RK, YA), (X2 - RK, M[1])), ('b', M, RK, np.pi, TAU), ('g', (X2 + RK, M[1]), (X2 + RK, M[1] + 1))]
def jalur3(u, ay=0.): M = np.array([X3m, YM3 + u]); T = F3 + (RK, 0); return [('g', (X3m - RK, YA), (X3m - RK, M[1])), ('b', M, RK, np.pi, TAU), ('g', (X3m + RK, M[1]), (X3m + RK, YF)), ('b', F3, RK, np.pi, 0), ('g', T, T + np.array([np.sin(ay), -np.cos(ay)]))]
PI = np.pi * RK; L1 = YF - YL1 + PI + YF - YH1; L2 = YA - YM2 + PI + YH2 - YM2; L3 = YA - YM3 + PI + YF - YM3 + PI + YF - YH3
def simpul(a, b, L, d=.0262):
    """Letak tulang tali: rapat hanya di bagian yang melewati roda."""
    q = [0.]
    for x, y in zip(a, b): q += list(np.linspace(x, y, int(np.ceil((y - x) / d)) + 1))
    q.append(L); return np.unique(np.round(np.clip(q, 0, L), 5))
s1 = YF - YL1; S1 = simpul([s1 - H1 - .006], [s1 + PI + .006], L1); s2 = YA - YM2; S2 = simpul([s2 - H2 - .006], [s2 + PI + .006], L2); s3 = YA - YM3; s4 = s3 + PI + YF - YM3; S3 = simpul([s3 - H3 - .006, s4 - 2 * H3 - .006], [s3 + PI + .006, s4 + PI + .006], L3)
h.tulang('akar', None, (0, 0, 0)); TL = []
XB = (-.75, 0., .75); ZB = .30
for k, S in enumerate((S1, S2, S3)): nm = ['tali%d_%d' % (k + 1, i + 1) for i in range(len(S))]; [h.tulang(n, 'akar', (XB[k], .05 + s, ZB)) for n, s in zip(nm, S)]; TL.append(nm)
P3 = lambda q, z=ZR: np.array([q[0], q[1], z]); M2, M3 = np.array([X2, YM2]), np.array([X3m, YM3])
h.tulang('roda_tetap', 'akar', P3(F1)); h.tulang('beban_tetap', 'akar', (X1 - RK, YL1, ZR)); h.tulang('pegangan_tetap', 'akar', (X1 + RK, YH1, ZR)); h.tulang('blok_bebas', 'akar', P3(M2)); h.tulang('roda_bebas', 'blok_bebas', P3(M2)); h.tulang('pegangan_bebas', 'akar', (X2 + RK, YH2, ZR)); h.tulang('blok_majemuk', 'akar', P3(M3)); h.tulang('roda_majemuk_bawah', 'blok_majemuk', P3(M3)); h.tulang('roda_majemuk_atas', 'akar', P3(F3)); h.tulang('pegangan_majemuk', 'akar', (X3f + RK, YH3, ZR))
PA = [(X1 + RK + .052, YH1, ZR + .012), (X2 + RK + .052, YH2, ZR + .012), (X3f + RK + .046, YH3, ZR + .012)]; [h.tulang('panah%d' % (i + 1), 'akar', p) for i, p in enumerate(PA)]
# ---------------------------------------------------------------- bahan
jati = lambda ax, w='#a8683a': kayu(w, '#5e331a', ax, .8, .40); kng, kng2 = logam('#c99a45', .24, .06, kotor=.3), logam('#a87c34', .34, .06, kotor=.35); baja, baja2 = logam('#b3b9be', .27, .06, kotor=.25), logam('#787f85', .40, .08, kotor=.35); krt = karet('#1d1e20')
# ---------------------------------------------------------------- alas, tiang, palang, papan skala
WB, XT = 1.060, .488; h.tambah(balok((WB, .034, .330), .010, 3, (0, YB - .017, .012)), jati(0), kepadatan=1.); h.tambah([silin((x, .0, z), (x, YB - .030, z), .021, .023, bevel=.004, sisi=14) for x in (-.47, .47) for z in (-.115, .140)], krt, kepadatan=.5)
for sg in (-1, 1):
    x = sg * XT; h.tambah(silin((x, YB - .004, -.020), (x, YP + .052, -.020), .0135, bevel=.003, sisi=26), baja, kepadatan=.9); h.tambah(bubut([(.036, YB - .001), (.036, YB + .006), (.032, YB + .009), (.019, YB + .011), (.0165, YB + .034), (.0135, YB + .036)], 32, (x, 0, -.020), tajam=40), baja2, kepadatan=.8); h.tambah([baut((x + np.cos(a) * .0275, YB + .008, -.020 + np.sin(a) * .0275), (0, 1, 0), .0040, cincin=False) for a in (.5, .5 + TAU / 3, .5 + 2 * TAU / 3)], baja2, kepadatan=.5); h.tambah(bola((.0185, .0185, .0185), (x, YP + .062, -.020), 22, 13), kng, kepadatan=.7)
WP = 2 * XT + .070; h.tambah(balok((WP, .086, .034), .007, 3, (0, YP, -.012)), jati(0), kepadatan=1.15); h.tambah([baut((sg * XT, YP, .005), (0, 0, 1), .0075) for sg in (-1, 1)], baja2, kepadatan=.6)
def label(baris_, xc, w, hh, y0):
    """Pelat nama pada palang: judul dan rumus gaya."""
    im = Image.new('L', (900, int(900 * hh / w)), 0); d = ImageDraw.Draw(im); H_ = im.height
    for teks, cy, t in baris_:
        f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', int(t * H_)); a = f.getbbox(teks); d.text((450 - (a[0] + a[2]) / 2, cy * H_ - (a[1] + a[3]) / 2), teks, fill=255, font=f)
    return cap(im, (1, 0, 0), (0, 1, 0), (xc - w / 2, y0 - hh / 2, 0), (w, hh))
WL, HL = .268, .064; TK = ((X1, 'KATROL TETAP', 'F = W', '#c8372d'), (X2, 'KATROL BEBAS', 'F = ½ W', '#2468b0'), ((X3m + X3f) / 2, 'KATROL MAJEMUK', 'F = ½ W', '#2c8a4b'))
for xc, a, b, w in TK:
    f = label(((a, .33, .34), (b, .74, .30)), xc, WL, HL, YP); h.tambah(balok((WL, HL, .004), .0018, 2, (xc, YP, .0068)), polos(w, .35, 0, .03, .02, ((f, '#fbf7ea', .5, 0., 'alfa'), (lambda P, i, xc=xc: np.abs(np.maximum(np.abs(P[:, 0] - xc) - WL / 2 + .005, np.abs(P[:, 1] - YP) - HL / 2 + .005)) - .0007, '#f4e8c4', .4, 0.))), kepadatan=2.6); h.tambah([bola((.0032, .0032, .0022), (xc + sx * (WL / 2 - .010), YP + sy * (HL / 2 - .010), .0090), 10, 7) for sx in (-1, 1) for sy in (-1, 1)], kng, kepadatan=.5)
yb0, yb1, ZT = YB + .026, YP - .060, -.040; ANG = [(cap(tulisan(str(c), 90), (1, 0, 0), (0, 1, 0), (xk - .0170, YB + c / 100. + .0035, 0), (.017 * len(str(c)), .0205))) for c in range(10, 90, 10) for xk in (-.407, -.123, .185)]
def cat_papan(P, N, px, info):
    n = len(P); w = np.tile(lin('#f3efe2'), (n, 1)) * (1 + .02 * fbm(P / .08, 3, 3))[:, None]; dp = N[:, 2] > .5; y = P[:, 1] - YB; x = P[:, 0]; pt = np.zeros(n)
    for kolom, wl in (((-.449, -.172), '#f7e3de'), ((-.166, .136), '#dfe9f4'), ((.142, .449), '#e0f0e2')): w = campur(w, lin(wl), topeng(np.maximum(np.maximum(kolom[0] - x, x - kolom[1]), np.maximum(yb0 + .012 - P[:, 1], P[:, 1] - yb1 + .012)), px, 1.4) * dp)
    d10 = np.abs(y - np.round(y / .10) * .10); d5 = np.abs(y - np.round(y / .05) * .05); d1 = np.abs(y - np.round(y / .01) * .01); g = np.zeros(n)
    for x0, x1 in ((-.449, -.172), (-.166, .136), (.142, .449)): i = (x > x0) & (x < x1); g = np.maximum(g, i * np.maximum(topeng(d10 - .0009, px, 1.2) * .80, topeng(d5 - .0005, px, 1.2) * .45)); g = np.maximum(g, (x > x0) & (x < x0 + .014 + .008 * (np.abs(np.round(y / .01) % 5) < .5)) & True); g = np.where((x > x0) & (x < x0 + .022), np.maximum(topeng(d10 - .0009, px, 1.2) * .8, topeng(np.maximum(d1 - .0005, x - x0 - np.where(np.abs(np.round(y / .01)) % 5 == 0, .020, .012)), px, 1.2) * .8), g)
    w = campur(w, lin('#4a5a66'), np.clip(g, 0, 1) * dp * (P[:, 1] > yb0 + .012) * (P[:, 1] < yb1 - .012)); a = np.zeros(n)
    for f in ANG: a = np.maximum(a, f(P, info))
    w = campur(w, lin('#22303a'), a * dp); return dict(warna=np.clip(w, 0, 1), kasar=np.full(n, .62), logam=np.zeros(n))
h.tambah(balok((2 * XT - .040, yb1 - yb0, .010), .002, 2, (0, (yb0 + yb1) / 2, ZT)), cat_papan, kepadatan=1.7)
for y in (yb0 - .004, yb1 + .004): h.tambah(balok((2 * XT - .026, .022, .020), .004, 2, (0, y, ZT)), jati(0), kepadatan=.8)
for sg in (-1, 1): h.tambah(balok((.022, yb1 - yb0 + .030, .020), .004, 2, (sg * (XT - .026), (yb0 + yb1) / 2, ZT)), jati(1), kepadatan=.8)
# ---------------------------------------------------------------- roda beralur dan blok
def roda_katrol(c, tulang, warna):
    c = np.asarray(c, float); g = RK - .0030; ct = polos(warna, .32, 0., .04, .01, kotor=.25); h.tambah(bubut([(g + .0105, .0088), (g + .0112, .0078), (g + .0035, .0036), (g + .0002, .0016), (g + .0002, -.0016), (g + .0035, -.0036), (g + .0112, -.0078), (g + .0105, -.0088), (g - .0060, -.0088), (g - .0080, -.0070), (g - .0080, .0070), (g - .0060, .0088)], 48, c, (0, 0, 1), tajam=50, tutup=True), ct, tulang, kepadatan=1., bayang=False)
    L = [lingkaran(.0072, 13) + np.array([np.cos(a), np.sin(a)]) * .0215 for a in np.linspace(0, TAU, 7)[:-1]]; h.tambah(ubah(ekstrusi(lingkaran(g - .0055, 40), .0075, .0010, lubang=L, n=1), None, c), ct, tulang, kepadatan=1., bayang=False); h.tambah(bubut([(.0125, -.0075), (.0125, .0075), (.0115, .0086), (.0050, .0086), (.0050, -.0086), (.0115, -.0086)], 28, c, (0, 0, 1), tajam=40, tutup=True), kng, tulang, kepadatan=.8, bayang=False)
    h.tambah(bola((.0030, .0030, .0014), tuple(c + (np.cos(.52) * .0325, np.sin(.52) * .0325, .0042)), 10, 7), polos('#fbf7ea', .4), tulang, kepadatan=.5, bayang=False)
def kait(p, r, kw, buka=1, tulang='akar', cat=baja2, putar_=0.):
    """Kait J terbuka: p = titik atas batang."""
    a = np.linspace(np.pi * .5, np.pi * 1.92, 18); P = [np.array([0, 0, 0]), np.array([0, -.004, 0])] + [np.array([np.cos(q) * r, -.004 - r + np.sin(q) * r, 0]) for q in a[1:]]; P = np.array(P) * (buka, 1, 1); h.tambah(sapu(P @ roty(putar_).T + np.asarray(p, float), lingkaran(kw, 9), skala=np.interp(np.linspace(0, 1, len(P)), [0, .8, 1], [1, 1, .55])), cat, tulang, kepadatan=.7, bayang=False)
def blok(c, tulang, atas=True):
    """Dua pipi baja + poros berbaut + mata/kait. atas = digantung dari palang; bukan atas = kait beban di bawah."""
    c = np.asarray(c, float); s = 1 if atas else -1; q = poli_bulat([(-.013, -.016 * s), (.013, -.016 * s), (.0155, .010 * s), (.0105, .062 * s), (-.0105, .062 * s), (-.0155, .010 * s)][::s], .006, 4)
    for z in (-1, 1): h.tambah(ubah(ekstrusi(q, .0026, .0008, n=1), None, c + (0, 0, z * .0118)), baja, tulang, kepadatan=1., bayang=False)
    h.tambah([silin(c - (0, 0, .0155), c + (0, 0, .0155), .0044, bevel=.0008, sisi=16)] + [baut(c + (0, 0, z * .0130), (0, 0, z), .0062, .0040) for z in (-1, 1)], baja2, tulang, kepadatan=.6, bayang=False); e = c + (0, .056 * s, 0); h.tambah([silin(e - (0, 0, .0142), e + (0, 0, .0142), .0030, bevel=.0006, sisi=12), silin(e + (0, .001 * s, 0), e + (0, .014 * s, 0), .0052, bevel=.001, sisi=16)] + [baut(e + (0, 0, z * .0130), (0, 0, z), .0042, .0026, cincin=False) for z in (-1, 1)], baja2, tulang, kepadatan=.5, bayang=False)
    if atas: h.tambah([ring(e + (0, .0215, 0), (1, 0, 0), .0088, .0024, 22, 7)], baja2, tulang, kepadatan=.6, bayang=False)
    else: kait(e + (0, -.012, 0), .0098, .0026, 1, tulang)
def mata_palang(x, z=ZR): h.tambah([sapu(haluskan_jalur([(x, YP - .046, .004), (x, YP - .047, .030), (x, YP - .0475, z - .012), (x, YP - .0475, z)], 5), persegi(.020, .006, .002, 2), atas=(0, 1, 0)), silin((x, YP - .0475 - .007, z), (x, YP - .0475 + .005, z), .0118, bevel=.0015, sisi=22), baut((x, YP - .0425, z), (0, 1, 0), .0058, .0036)], baja, kepadatan=.7)
for c, r_, w in ((F1, 'roda_tetap', '#c8372d'), (F3, 'roda_majemuk_atas', '#2c8a4b')):
    p = P3(c); roda_katrol(p, r_, w); blok(p, 'akar', True); mata_palang(c[0]); yk = YP - .0545; h.tambah([silin((c[0], yk + .002, ZR), (c[0], YF + .0905, ZR), .0036, bevel=.0008, sisi=12), ring((c[0], YF + .0835, ZR), (0, 0, 1), .0088, .0024, 22, 7)], baja2, kepadatan=.5, bayang=False)
roda_katrol(P3(M2), 'roda_bebas', '#2468b0'); blok(P3(M2), 'blok_bebas', False); roda_katrol(P3(M3), 'roda_majemuk_bawah', '#2c8a4b'); blok(P3(M3), 'blok_majemuk', False)
for x in (X2 - RK, X3m - RK): mata_palang(x); h.tambah(ring((x, YA + .0075, ZR), (0, 0, 1), .0085, .0024, 22, 7), baja2, kepadatan=.6, bayang=False)
# ---------------------------------------------------------------- anak timbangan kuningan
def beban(x, ybawah, r, t, teks, tulang, ykait, mata=True):
    c = np.array([x, ybawah, ZR]); tb = .30 * r; f = cap(tulisan(teks, 90), (1, 0, 0), (0, 1, 0), (x - r * .56, ybawah + t * .34, 0), (r * 1.12, r * .46)); f2 = lambda P, i: f(P, i) * (P[:, 2] > ZR + r * .3); h.tambah(bubut([(0, 0), (r - .003, 0), (r, .003), (r, t - .004), (r - .0015, t - .0012), (r - .005, t), (r * .55, t + .0005), (r * .34, t + .004), (r * .24, t + .012), (r * .22, t + .016), (0, t + .018)], 40, c, tajam=40), logam('#c99a45', .24, .05, 0, ((f2, '#4a3212', .6, .3, 'alfa'), (lambda P, i, y0=ybawah: np.minimum(np.abs(P[:, 1] - y0 - t * .14), np.abs(P[:, 1] - y0 - t * .86)) - .0008, '#6f4f1e', .5, .7)), kotor=.35), tulang, kepadatan=1.5, bayang=False)
    y = ybawah + t + .016; h.tambah([silin((x, y - .004, ZR), (x, ykait - .0075, ZR), .0030, bevel=.0006, sisi=12), ring((x, ykait, ZR), (0, 0, 1), .0092, .0027, 24, 8)], baja2, tulang, kepadatan=.6, bayang=False)
beban(X1 - RK, YB + .0015, .0340, .074, '1 kg', 'beban_tetap', YL1 - .0145); yk = lambda ym: ym - .056 - .012 - .004 - .0098 * 2 + .0035
beban(X2, YB + .0015, .0420, .098, '2 kg', 'blok_bebas', yk(YM2) - .0065); beban(X3m, YB + .0015, .0420, .098, '2 kg', 'blok_majemuk', yk(YM3) - .0065)
xs = np.array([-.205, -.165, -.128, -.096]) - .004; h.tambah(balok((.225, .012, .062), .004, 2, (-.160, YB + .005, .138)), jati(0, '#8a5230'), kepadatan=.8)
for x, r in zip(xs, (.0200, .0160, .0130, .0100)): h.tambah(bubut([(r - .001, .0), (r, .001), (r, r * 1.5), (r - .0015, r * 1.62), (r * .42, r * 1.66), (r * .34, r * 1.95), (r * .55, r * 2.25), (r * .55, r * 2.55), (r * .3, r * 2.75), (0, r * 2.78)], 22, (x, YB + .0105, .138), tajam=45), kng, kepadatan=.9)
# ---------------------------------------------------------------- tali pilin, simpul, pegangan
RT, PL = .0031, .0150; wt = '#e6dcc0'
for k, (S, nm, L, w2) in enumerate(((S1, TL[0], L1, '#c8372d'), (S2, TL[1], L2, '#2468b0'), (S3, TL[2], L3, '#2c8a4b'))):
    xb, y0 = XB[k], .05; m = int(L / .0100); sp = lambda P, xb=xb: np.sin(3 * np.arctan2(P[:, 0] - xb, P[:, 2] - ZB) + (P[:, 1] / PL) * TAU)
    def cat(P, N, px, info, sp=sp, w2=w2): n = len(P); k_ = sp(P); w = np.tile(lin(wt), (n, 1)) * (1 + .12 * derau(P / .0012, 4))[:, None]; st = np.sin(np.arctan2(P[:, 0] - info_x(P), P[:, 2] - ZB) + (P[:, 1] / PL) * TAU / 3 + 1.) > .80; w = campur(w, lin(w2), st * .85); return dict(warna=np.clip(w * (.62 + .42 * ss((k_ + 1) / 1.1))[:, None], 0, 1), kasar=np.full(n, .92), logam=np.zeros(n))
    info_x = lambda P: np.array(XB)[np.argmin(np.abs(P[:, :1] - np.array(XB)), 1)]
    def bobot(V, S=S, nm=nm): s = np.clip(V[:, 1] - .05, 0, S[-1] - 1e-9); i = np.clip(np.searchsorted(S, s, side='right') - 1, 0, len(S) - 2); f = (s - S[i]) / (S[i + 1] - S[i]); W = np.zeros((len(V), len(h.r.nama))); ix = np.array([h.r.idx[n] for n in nm]); r = np.arange(len(V)); W[r, ix[i]] += 1 - f; W[r, ix[i + 1]] += f; return W
    h.b.tambah(sapu([(xb, y0 + s, ZB) for s in np.linspace(0, L, m)], lingkaran(RT, 7)), cat, tulang=bobot, kepadatan=2.2, bayang=False, tinggi=lambda P, sp=sp: .0006 * ss((sp(P) + 1) / 1.2))
tl_ = polos(wt, .92, 0, .14, .003)
def ikatan(p, arah, tulang, cat=tl_): p = np.asarray(p, float); e = satuan(arah); h.tambah([lilitan(p - e * .001, p - e * .019, RT + .0010, .0019, 5, 5, 9), ring(p + e * .0055, (1, 0, 0), .0062, .0024, 14, 6)], cat, tulang, kepadatan=.9, bayang=False)
ikatan((X1 - RK, YL1, ZR), (0, -1, 0), 'beban_tetap'); ikatan((X2 - RK, YA - .004, ZR), (0, 1, 0), 'akar'); ikatan((X3m - RK, YA - .004, ZR), (0, 1, 0), 'akar')
def pegangan(x, y, s, tulang, w):
    """Pegangan kayu bubut melintang; s = arah tali dari pegangan (+1 ke atas)."""
    c = np.array([x, y - s * .004, ZR]); r = .0088; h.tambah(bubut([(0, -.040), (.0062, -.0395), (.0082, -.0365), (.0080, -.032), (.0068, -.0295), (.0086, -.020), (.0092, -.010), (.0070, -.0045), (.0070, .0045), (.0092, .010), (.0086, .020), (.0068, .0295), (.0080, .032), (.0082, .0365), (.0062, .0395), (0, .040)], 20, c, (1, 0, 0), tajam=50), polos(w, .34, 0, .05, .01), tulang, kepadatan=1.1, bayang=False); h.tambah([ring(c, (1, 0, 0), .0080, .0025, 16, 6), lilitan(c + (0, s * .009, 0), c + (0, s * .026, 0), RT + .0010, .0019, 5, 5, 9)], tl_, tulang, kepadatan=.9, bayang=False)
pegangan(X1 + RK, YH1, 1, 'pegangan_tetap', '#c8372d'); pegangan(X2 + RK, YH2, -1, 'pegangan_bebas', '#2468b0'); pegangan(X3f + RK, YH3, 1, 'pegangan_majemuk', '#2c8a4b')
for dx in (-.021, .021): x = X2 + RK + dx; yq = YH2 + .004 - .0088 - .0034; h.tambah([sapu(haluskan_jalur([(x, yq, ZT + .004), (x, yq, ZR - .010), (x, yq + .0005, ZR + .006), (x, yq + .005, ZR + .0135), (x, yq + .013, ZR + .0160)], 5), lingkaran(.0026, 9)), silin((x, yq, ZT + .002), (x, yq, ZT + .0085), .0078, .0060, bevel=.0012, sisi=18)], kng, kepadatan=.6, bayang=False)
# ---------------------------------------------------------------- panah arah gaya tarik
for i, (p, s) in enumerate(zip(PA, (-1, 1, -1))): q = np.array([(-.0060, 0), (.0060, 0), (.0060, .046), (.0175, .046), (0, .076), (-.0175, .046), (-.0060, .046)]) * (1, s); j = ubah(ekstrusi(poli_bulat(q[::s], .0022, 2), .006, .0018, n=2), None, p); h.nyala(j, 'panah%d' % (i + 1), '#ff8a1e', '#b84a00', .4)
h.rakit(1920, 1152)
# ---------------------------------------------------------------- gerak
PBT = [[np.array([XB[k], .05 + s, ZB]) for s in S] for k, S in enumerate((S1, S2, S3))]; SS_ = (S1, S2, S3); nol = np.eye(3) * .001
def pose(u1=0., u2=0., u3=0., a1=0., a3=0., g=(0., 0., 0.), den=0.):
    """u = tinggi angkat beban tiap perangkat (m); a = ayunan ujung tali; g = kemunculan panah 0..1; den = denyut panah."""
    R, T = {}, {}
    for k, r in enumerate((jalur1(u1, a1), jalur2(u2), jalur3(u3, a3))):
        for n, s, p in zip(TL[k], SS_[k], PBT[k]): q, a = jalan(r, s); T[n] = np.array([q[0], q[1], ZR]) - p; R[n] = rotz(a - np.pi / 2)
    e1, _ = jalan(jalur1(u1, a1), L1); e2, _ = jalan(jalur2(u2), L2); e3, _ = jalan(jalur3(u3, a3), L3)
    T['beban_tetap'] = (0, u1, 0); R['roda_tetap'] = rotz(-u1 / RK); T['pegangan_tetap'] = P3(e1) - (X1 + RK, YH1, ZR); R['pegangan_tetap'] = rotz(a1)
    T['blok_bebas'] = (0, u2, 0); R['roda_bebas'] = rotz(u2 / RK); T['pegangan_bebas'] = P3(e2) - (X2 + RK, YH2, ZR)
    T['blok_majemuk'] = (0, u3, 0); R['roda_majemuk_bawah'] = rotz(u3 / RK); R['roda_majemuk_atas'] = rotz(-2 * u3 / RK); T['pegangan_majemuk'] = P3(e3) - (X3f + RK, YH3, ZR); R['pegangan_majemuk'] = rotz(a3)
    for i, n in enumerate(('pegangan_tetap', 'pegangan_bebas', 'pegangan_majemuk')): b = 'panah%d' % (i + 1); R[b] = np.eye(3) * max(g[i] * (1 + .06 * den), .001); T[b] = T[n] * (1, 1, 1) + np.array([0, (-1, 1, -1)[i] * .010 * den * g[i], 0])
    return R, T
klip(h, 'Diam', 4., lambda t, u: pose(a1=.026 * np.sin(TAU * u), a3=.022 * np.sin(TAU * u + 1.3)))
NAIK = PchipInterpolator([0, .5, .8, 3.0, 3.3, 4.6, 4.9, 6.9, 7.2, 8.], [0, 0, .012, .985, 1., 1., .985, .010, 0, 0])
def angkat(k, H):
    def f(t, u):
        a = H * float(NAIK(t)); g = float(ss((t - .15) / .4) * ss((4.75 - t) / .4)); e = float(ss(t / .5) * ss((8 - t) / .8)); v = [0., 0., 0.]; v[k] = a; G = [0., 0., 0.]; G[k] = g; s1_, s3_ = .026 * np.sin(TAU * t / 4.), .022 * np.sin(TAU * t / 4. + 1.3); return pose(*v, a1=s1_ * (1 - e * (k == 0)), a3=s3_ * (1 - e * (k == 2)), g=G, den=np.sin(TAU * t / 1.) * g)
    return f
klip(h, 'Katrol Tetap', 8., angkat(0, H1), False); klip(h, 'Katrol Bebas', 8., angkat(1, H2), False); klip(h, 'Katrol Majemuk', 8., angkat(2, H3), False); h.simpan('katrol')
