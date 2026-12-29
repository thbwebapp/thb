"""Dongkrak ulir model gunting (tanpa merek) sebagai alat peraga pesawat sederhana: empat lengan baja berpenampang U dengan gigi sektor yang saling mengait,
batang ulir trapesium asli yang memutar mur di siku kanan, bantalan dorong di siku kiri, engkol bergagang putar, dudukan berpad karet, beban besi, dan mistar tinggi dengan penunjuk.
Gerak dihitung dari putaran ulir: 12 putaran engkol mengangkat beban sekitar 14 cm. Klip: Diam, Mengangkat, Menurunkan."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mesin import *
from benda import _luas
h = Mesin('Dongkrak')
# ---------------------------------------------------------------- ukuran (meter)
L, B, YP, Y0 = .170, .028, .022, .058                                        # panjang lengan antar pin, letak pin, tebal papan, tinggi pin bawah
A0, A1, NP = np.radians(28), np.radians(62), 12                              # sudut lengan rendah dan tinggi, jumlah putaran engkol
XL = lambda a: B + L * np.cos(a)
YM = lambda a: Y0 + L * np.sin(a)
YA = lambda a: Y0 + 2 * L * np.sin(a)
KISAR = 2 * (XL(A0) - XL(A1)) / NP                                           # jarak maju ulir tiap putaran
X0, YM0, YA0 = XL(A0), YM(A0), YA(A0)
XU = X0 + .030; XR = -(X0 + .034)                                            # ujung kiri (kepala) dan kanan batang ulir pada pose Diam
RU, RI = .0088, .0066                                                        # jari-jari ulir luar dan dalam
JE = .068                                                                    # jari-jari engkol
# ---------------------------------------------------------------- tulang
h.tulang('akar', None, (0, 0, 0))
for q, sg in SISI.items():
    h.tulang('lengan_bawah_' + q, 'akar', (sg * B, Y0, 0)); h.tulang('siku_' + q, 'akar', (sg * X0, YM0, 0))
h.tulang('dudukan', 'akar', (0, YA0, 0)); h.tulang('beban', 'dudukan', (0, YA0 + .036, 0))
for q, sg in SISI.items(): h.tulang('lengan_atas_' + q, 'dudukan', (sg * B, YA0, 0))
h.tulang('ulir', 'siku_kiri', (X0, YM0, 0)); XG = XU + .062; h.tulang('gagang', 'ulir', (XG + .045, YM0 - JE, 0))
# ---------------------------------------------------------------- bahan
def cat_aus(warna, kasar=.34, aus=.5, seed=3):
    """Cat baja yang terkelupas halus di beberapa tempat, debu di celah."""
    a, b = lin(warna), lin('#8f8c88')
    def f(P, N, px, info):
        n = len(P); v, g, k = fbm(P / .018, 4, seed), fbm(P / .0035, 3, seed + 5), fbm(P / .060, 3, seed + 9); w = np.tile(a, (n, 1)) * (1 + .06 * v + .03 * g)[:, None]; m = ss((v + .55 * g + .35 * k - .52) / .05) * aus; w = campur(w, np.tile(lin('#4d1a12') if warna != '#2b2f34' else b * .5, (n, 1)), ss((v + .55 * g + .35 * k - .46) / .05) * aus); w = campur(w, np.tile(b, (n, 1)), m)
        d = .55 * np.clip((.90 - info['ao']) * 1.7 + .2 * v, 0, 1); w = campur(w, lin('#3c3128'), d * .8); return dict(warna=np.clip(w, 0, 1), kasar=np.clip(kasar + .05 * g + .12 * m + .4 * d, .05, 1), logam=np.clip(.8 * m, 0, 1))
    return f
merah, hitam = cat_aus('#c5341f'), polos('#2b2f34', .5, .15, .06, .01, kotor=.4)
seng, baja, oli = logam('#c9cdd0', .27, .06, kotor=.35), logam('#8f959b', .36, .08, kotor=.4), logam('#a3a7aa', .20, .04, kotor=.55); krt = karet('#1c1d1f', .85)
# ---------------------------------------------------------------- lengan: pelat sisi berujung gigi sektor + badan U
MG = 16
def profil_lengan(fase):
    """Garis luar pelat lengan: roda gigi di pangkal (0, 0), membulat di siku (L, 0). fase = pergeseran gigi (bagian dari satu gigi)."""
    P = []; a0 = np.radians(48); n = MG * 6
    for i in range(n + 1):
        a = a0 + (TAU - 2 * a0) * i / n; u = ((a - np.pi) / TAU * MG + fase) % 1.; k = np.clip((abs(u - .5) - .25) / .10, -1, 1); P.append((np.cos(a) * (B - .0002 + .0021 * k), np.sin(a) * (B - .0002 + .0021 * k)))     # puncak gigi di u = 0
    P += [(.045, -.0175), (.085, -.0205), (.125, -.0195), (L - .004, -.0165)] + [(L + .0165 * np.sin(t), -.0165 * np.cos(t)) for t in np.linspace(.25, np.pi - .25, 9)] + [(L - .004, .0165), (.125, .0195), (.085, .0205), (.045, .0175)]
    return np.array(P)
def lubang(c, r, n=18): return np.array([(c[0] + np.cos(t) * r, c[1] + np.sin(t) * r) for t in np.arange(n) * TAU / n])
def lengan(tl, sg, atas, z, fase):
    """Satu lengan U. sg = sisi (+1 kiri), atas = lengan atas (menurun ke siku)."""
    a = -A0 if atas else A0; p = profil_lengan(fase); lj = poli_bulat([(.058, -.0075), (.108, -.0085), (.108, .0085), (.058, .0075)], .0070, 4); s = -1 if atas else 1
    J = [ubah(ekstrusi(p, .0042, .0011, lubang=[lj], n=2), None, (0, 0, k * z)) for k in (-1, 1)] + [balok((.092, .0036, 2 * z + .001), .0012, 1, c=(.092, -s * .0190, 0))]      # badan U: pelat punggung di sisi luar
    J += [ubah(bubut([(.0100, 0), (.0100, .0010), (.0086, .0016), (.0086, 0)], 24, tajam=40, tutup=True), rotx(k * np.pi / 2), (0, 0, k * (z + .0018))) for k in (-1, 1)]
    if sg < 0: J = [cermin(j) for j in J]
    h.tambah([ubah(j, rotz(a * sg), (sg * B, YA0 if atas else Y0, 0)) for j in J], merah, tl, kepadatan=1.3, bayang=False)
ZB, ZA = .0300, .0238
for q, sg in SISI.items(): f = 0. if sg > 0 else .5; lengan('lengan_bawah_' + q, sg, False, ZB, f); lengan('lengan_atas_' + q, sg, True, ZA, f)
# ---------------------------------------------------------------- pin berkepala + cincin
def pin(c, z, r, tl, kep=1.55):
    c = np.asarray(c, float); h.tambah([silin(c - (0, 0, z), c + (0, 0, z), r, bevel=.0008, sisi=18)] + [bubut([(0, 0), (r * kep, 0), (r * kep, .0016), (r * (kep - .25), .0030), (0, .0034)], 22, c + (0, 0, k * z), (0, 0, k), tajam=38) for k in (-1, 1)], seng, tl, kepadatan=.8, bayang=False)
# ---------------------------------------------------------------- alas baja dan dudukan atas (telinga ganda)
def telinga(y0, y1, w0, w1, z, tl): J = poli_bulat([(-w0, y0), (w0, y0), (w1, y1), (-w1, y1)], [.003, .003, .016, .016], 5); J = J if _luas(J) > 0 else J[::-1]; h.tambah([ubah(ekstrusi(J, .0040, .0010, n=2), None, (0, 0, k * z)) for k in (-1, 1)], hitam, tl, kepadatan=1.)
telinga(YP + .003, Y0 + .0205, .066, .044, ZB + .0052, 'akar'); [pin((sg * B, Y0, 0), ZB + .0074, .0070, 'akar') for sg in (-1, 1)]
rs = poli_bulat([(-.098, -.056), (.098, -.056), (.098, .056), (-.098, .056)], .012, 4); lb = [lubang((sx * .083, sz * .041), .0052) for sx in (-1, 1) for sz in (-1, 1)]
al = lambda P: .0014 * np.exp(-((np.abs(np.abs(P[:, 0]) - .076)) / .0035) ** 2) * (np.abs(P[:, 2]) < .030); h.tambah(ubah(ekstrusi(rs, .0045, .0012, lubang=lb, n=2), rotx(-np.pi / 2), (0, YP + .00225, 0)), hitam, 'akar', tinggi=al, kepadatan=1.); h.tambah([baut((sx * .083, YP + .0045, sz * .041), (0, 1, 0), .0058) for sx in (-1, 1) for sz in (-1, 1)], seng, 'akar', kepadatan=.8)
telinga(YA0 + .023, YA0 - .0185, .050, .042, ZA + .0050, 'dudukan'); [pin((sg * B, YA0, 0), ZA + .0072, .0066, 'dudukan') for sg in (-1, 1)]
h.tambah([balok((.112, .0050, .070), .0016, 2, c=(0, YA0 + .0245, 0))] + [balok((.112, .0060, .0050), .0014, 1, c=(0, YA0 + .0290, k * .0325)) for k in (-1, 1)], hitam, 'dudukan', kepadatan=1.); h.tambah(balok((.108, .0085, .058), .0020, 2, c=(0, YA0 + .0312, 0)), krt, 'dudukan', kepadatan=1., tinggi=lambda P: -.0010 * (np.abs((P[:, 0] / .0090) % 1 - .5) < .16) * (P[:, 1] > YA0 + .034))
# ---------------------------------------------------------------- blok siku: mur (kanan) dan bantalan dorong (kiri)
for q, sg in SISI.items():
    c = np.array([sg * X0, YM0, 0]); pts = poli_bulat([(-.0145, -.0140), (.0145, -.0140), (.0145, .0140), (-.0145, .0140)], .0050, 4); h.tambah([ubah(ekstrusi(pts, .0400, .0012, lubang=None or (), n=2), None, c)], baja, 'siku_' + q, kepadatan=1., bayang=False)
    h.tambah([silin(c - (0, 0, .0372), c + (0, 0, .0372), .0092, bevel=.0010, sisi=22)] + [bubut([(.0092, 0), (.0148, 0), (.0148, .0014), (.0140, .0022), (.0092, .0022)], 26, c + (0, 0, k * .0325), (0, 0, k), tajam=36, tutup=True) for k in (-1, 1)] + [bubut([(0, 0), (.0072, 0), (.0072, .0012), (.0058, .0020), (0, .0020)], 20, c + (0, 0, k * .0372), (0, 0, k), tajam=36) for k in (-1, 1)], seng, 'siku_' + q, kepadatan=.8, bayang=False)
    if sg > 0: h.tambah([bubut([(.0090, 0), (.0135, 0), (.0138, .0004), (.0138, .0048), (.0135, .0052), (.0090, .0052)], 30, c + (.0145, 0, 0), (1, 0, 0), tajam=36, tutup=True)], oli, 'siku_kiri', kepadatan=.9, bayang=False)
    else: h.tambah([ubah(ekstrusi(lingkaran(.0135, 6), .0095, .0012, n=1), ke_sumbu((-1, 0, 0), (0, 1, 0)), c - (.0188, 0, 0))], seng, 'siku_kanan', kepadatan=.9, bayang=False)
# ---------------------------------------------------------------- batang ulir trapesium, kepala mata, engkol
XT0 = XR + .004; XT1 = X0 - .030; nt = int(round((XT1 - XT0) / KISAR * 20)); t = np.linspace(0, 1, nt + 1); xs = XT0 + (XT1 - XT0) * t; an = -TAU * xs / KISAR; hel = np.stack([xs, YM0 + (RI + .0007) * np.cos(an), (RI + .0007) * np.sin(an)], 1); rad = np.stack([0 * an, np.cos(an), np.sin(an)], 1); w = KISAR
sk = np.minimum(1, np.minimum(t, 1 - t) * nt / 14.); h.tambah(sapu(hel, np.array([(-w * .30, -.0016), (w * .30, -.0016), (w * .17, RU - RI - .0007), (-w * .17, RU - RI - .0007)]), skala=np.stack([.35 + .65 * sk, .2 + .8 * sk], 1), atas=rad, tajam=25), oli, 'ulir', kepadatan=.9, bayang=False)
h.tambah([silin((XR, YM0, 0), (XT1 + .004, YM0, 0), RI, bevel=.0018, sisi=20), silin((XT1, YM0, 0), (XU - .001, YM0, 0), RU, bevel=.0010, sisi=22), silin((XU - .0095, YM0, 0), (XU - .0020, YM0, 0), .0125, bevel=.0012, sisi=26)], oli, 'ulir', kepadatan=.9, bayang=False)
ce = np.array([XU + .0125, YM0, 0]); h.tambah([sapu([ce + (np.cos(a) * .0115, 0, np.sin(a) * .0115) for a in np.arange(28) * TAU / 28], lingkaran(.0042, 9), tutup=True, atas=(0, 1, 0))], oli, 'ulir', kepadatan=.8, bayang=False)
xk = ce[0] + .0115; eng = haluskan_jalur([(xk - .0135, YM0, 0), (xk + .004, YM0, 0), (xk + .020, YM0, 0), (xk + .0265, YM0 - .0040, 0), (xk + .0305, YM0 - .0120, 0), (xk + .0305, YM0 - JE + .012, 0), (xk + .0345, YM0 - JE + .004, 0), (xk + .042, YM0 - JE, 0), (xk + .060, YM0 - JE, 0), (xk + .150, YM0 - JE, 0)], 5)
h.tambah(sapu(eng, lingkaran(.0050, 14)), seng, 'ulir', kepadatan=.9, bayang=False); h.tambah([ubah(bubut([(.0030, -.004), (.0098, -.003), (.0104, .001), (.0098, .005), (.0050, .006)], 20, tajam=40), rotz(-np.pi / 2), (xk + .002, YM0, 0))], seng, 'ulir', kepadatan=.7, bayang=False)
xg0, xg1 = xk + .055, xk + .146; gp = [(.0053, 0), (.0115, 0), (.0128, .0015), (.0133, .006), (.0118, .014), (.0124, .045), (.0118, .076), (.0133, .085), (.0128, .0895), (.0115, .091), (.0053, .091)]; h.tambah(bubut([(a, b) for a, b in gp], 26, (xg0, YM0 - JE, 0), (1, 0, 0), tajam=50), karet('#202226', .7), 'gagang', kepadatan=1., tinggi=lambda P: -.0007 * (np.abs(((P[:, 0] - xg0) / .0075) % 1 - .5) < .14) * (P[:, 0] > xg0 + .014) * (P[:, 0] < xg0 + .078), bayang=False); h.tambah(bubut([(0, 0), (.0085, 0), (.0085, .0022), (.0060, .0040), (0, .0044)], 20, (xg1 + .0005, YM0 - JE, 0), (1, 0, 0), tajam=40), seng, 'ulir', kepadatan=.7, bayang=False)
# ---------------------------------------------------------------- beban besi bergagang
YB = YA0 + .0358; ub = (.200, .112, .120); tb = tulisan('BEBAN', 120); tk = tulisan('20 kg', 120); cb = [cap(tb, (1, 0, 0), (0, 1, 0), (-.030 * tb.width / tb.height / 2, YB + .056, .058), (.030 * tb.width / tb.height, .030)), cap(tk, (1, 0, 0), (0, 1, 0), (-.026 * tk.width / tk.height / 2, YB + .020, .058), (.026 * tk.width / tk.height, .026))]; hr = lambda P: np.maximum(cb[0](P, None), cb[1](P, None)) * (P[:, 2] > .05)
M = Medan().tambah(kotak((0, YB + ub[1] / 2, 0), ub, .010)); M.kurang(kotak((0, YB + .056, ub[2] / 2 + .001), (.158, .084, .0060), .004), .002); M.kurang(kotak((0, YB + .056, -ub[2] / 2 - .001), (.158, .084, .0060), .004), .002)
def cat_beban(P, N, px, info): n = len(P); v, g = fbm(P / .025, 4, 6), fbm(P / .004, 3, 2); w = np.tile(lin('#2f5d7c'), (n, 1)) * (1 + .08 * v + .06 * g)[:, None]; k = hr(P); w = campur(w, lin('#f0ead8'), k); d = .5 * np.clip((.92 - info['ao']) * 1.8 + .25 * v, 0, 1); w = campur(w, lin('#2e261f'), d); return dict(warna=np.clip(w, 0, 1), kasar=np.clip(.52 + .1 * g, 0, 1), logam=np.full(n, .1))
h.sdf(M, .0045, 2600, cat_beban, 'beban', tinggi=lambda P: .0010 * hr(P) + .00010 * fbm(P / .004, 3, 2), kepadatan=1.1, h_normal=.0012, bayang=False)
yg = YB + ub[1]; h.tambah([sapu(haluskan_jalur([(-.050, yg - .004, 0), (-.050, yg + .018, 0), (-.044, yg + .032, 0), (-.028, yg + .037, 0), (.028, yg + .037, 0), (.044, yg + .032, 0), (.050, yg + .018, 0), (.050, yg - .004, 0)], 5), lingkaran(.0062, 12))] + [bubut([(.0062, 0), (.0125, 0), (.0120, .0030), (.0062, .0045)], 22, (sg * .050, yg - .0003, 0), tajam=36) for sg in (-1, 1)], baja, 'beban', kepadatan=.8, bayang=False)
# ---------------------------------------------------------------- papan alas, mistar tinggi, penunjuk
kj = kayu('#b07a42', arah=0, kasar=.42); h.tambah(balok((.640, .018, .300), .005, 3, c=(-.010, YP - .009, 0)), kj, 'akar', kepadatan=.75); h.tambah([bubut([(0, 0), (.013, 0), (.0145, .002), (.0145, .005), (0, .005)], 20, (-.010 + sx * .285, 0, sz * .118), tajam=40) for sx in (-1, 1) for sz in (-1, 1)], krt, 'akar', kepadatan=.5)
XM, ZM, HM, WM = -.262, -.088, .500, .062
def gambar_mistar():
    k = 3000; W, H = int(WM * k), int(HM * k); a = Image.new('L', (W, H), 0); d = ImageDraw.Draw(a); f = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', int(.0135 * k)); f2 = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', int(.0095 * k))
    for i in range(0, 47):
        y = H - i * .01 * k - 3; p = .022 if i % 10 == 0 else .017 if i % 5 == 0 else .010; d.line([(W - p * k, y), (W, y)], fill=255, width=5 if i % 5 == 0 else 3)
        if i % 5 == 0 and i: t = str(i); b = d.textbbox((0, 0), t, font=f); d.text((W - .027 * k - (b[2] - b[0]), y - (b[3] + b[1]) / 2), t, font=f, fill=255)
    d.text((.012 * k, .006 * k), 'cm', font=f2, fill=255); return a
gm = cap(gambar_mistar(), (1, 0, 0), (0, 1, 0), (XM - WM / 2, YP, 0), (WM, HM)); GM = lambda P, info: gm(P, info) * (P[:, 2] > ZM)
h.tambah(balok((WM, HM, .0060), .0016, 2, c=(XM, YP + HM / 2, ZM)), polos('#f3e9c6', .38, 0, .03, .03, motif=[(GM, '#1d1a17', .5, None, 'alfa')], kotor=.2), 'akar', kepadatan=1.5)
h.tambah([balok((WM + .012, .026, .0150), .003, 2, c=(XM, YP + .013, ZM - .0090)), balok((WM + .010, .010, .0120), .0025, 2, c=(XM, YP + HM + .003, ZM))], kj, 'akar', kepadatan=.7); h.tambah([baut((XM + k * .020, YP + .013, ZM + .0030), (0, 0, 1), .0035, segi=0) for k in (-1, 1)], seng, 'akar', kepadatan=.7)
yt = YB - .0005; zp = ZM + .0105; h.tambah([sapu([(-.046, YA0 + .0245, -.034), (-.066, YA0 + .0245, -.045), (-.100, YA0 + .0285, zp + .003), (-.140, yt, zp), (XM + .062, yt, zp)], persegi(.0050, .0030, .0008, 1), atas=(0, 1, 0))], seng, 'dudukan', kepadatan=.7, bayang=False); h.tambah(ubah(ekstrusi(np.array([(0, 0), (.026, -.0075), (.026, .0075)]), .0022, .0005, n=1), None, (XM + .034, yt, zp)), polos('#d8261c', .4), 'dudukan', kepadatan=1.3, bayang=False)
im = tulisan('DONGKRAK ULIR', 110); tw = .0135 * im.width / im.height; cn = cap(im, (1, 0, 0), (0, 0, -1), (-.010 - tw / 2, 0, .1305), (tw, .0135)); h.tambah(balok((tw + .026, .0030, .0250), .0010, 1, c=(-.010, YP + .0012, .124)), polos('#c9a24a', .3, .85, .05, .01, motif=[(lambda P, info: cn(P, info) * (P[:, 1] > YP), '#1a1510', .6, 0., 'alfa')]), 'akar', kepadatan=2.4)
h.rakit(1536, 1280, q=82); print('segitiga', sum(len(j.F) for j in h.jala), 'kisar mm', round(KISAR * 1000, 2))
# ---------------------------------------------------------------- gerak: semua bagian dihitung dari sudut putar ulir
def pose(ph, goyang=0.):
    """ph = putaran engkol (rad) sejak posisi rendah."""
    x = XL(A0) - KISAR * ph / TAU / 2; a = np.arccos(np.clip((x - B) / L, -1, 1)); d = a - A0; R, T = {}, {}
    for q, sg in SISI.items(): R['lengan_bawah_' + q] = rotz(sg * d); R['lengan_atas_' + q] = rotz(-sg * d); T['siku_' + q] = np.array([sg * (x - X0), YM(a) - YM0, 0])
    T['dudukan'] = np.array([0, YA(a) - YA0, 0]); R['ulir'] = rotx(ph); R['gagang'] = rotx(-ph); R['beban'] = rotz(goyang); return R, T
klip(h, 'Diam', 4., lambda t, u: pose(.10 * np.sin(TAU * u)))
def engkol(t, t0, t1, n):
    """Putaran engkol halus: percepatan di awal dan akhir, sedikit tersendat tiap putaran seperti diputar tangan."""
    r = .9; u = np.clip(t - t0, 0, t1 - t0); D = t1 - t0; v = 1 / (D - r); s = np.where(u < r, .5 * v * u * u / r, np.where(u > D - r, 1 - .5 * v * (D - u) ** 2 / r, v * (u - r / 2))); p = TAU * n * s; return float(p - .10 * np.sin(p))
PM = TAU * NP
klip(h, 'Mengangkat', 10., lambda t, u: pose(engkol(t, .4, 9.4, NP), .0025 * np.sin(engkol(t, .4, 9.4, NP)) * jendela(t, .5, 9.3, .6)), False)
klip(h, 'Menurunkan', 10., lambda t, u: pose(PM - engkol(t, .4, 9.4, NP), .0025 * np.sin(engkol(t, .4, 9.4, NP)) * jendela(t, .5, 9.3, .6)), False)
h.simpan('dongkrak', 'Dongkrak Ulir')
