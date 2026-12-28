"""Gong gamelan: gong perunggu besar berpencu yang tergantung dengan dua tali pilin pada gayor (rangka kayu berukir merah dan emas),
bermahkota gunungan dengan ukiran sulur ukel, tiang bubutan, kaki berujung gulung, dan tabuh berbalut kain pada dudukannya. Klip: Diam, Berayun, Dipukul."""
import sys; sys.path.insert(0, '..'); sys.path.insert(0, '.')
from mesin import *
h = Mesin('Gong'); XP, YB, HB = .600, 1.300, .090                         # letak tiang, tengah blandar, tinggi blandar
YG, RG = .700, .400; XT, YT = .150, YG + np.sqrt(RG ** 2 - .150 ** 2)                             # pusat dan jari-jari gong, lubang tali
ST = np.array([.455, 0, .400]); PT = ST + (0, .330, 0)                       # dudukan tabuh dan pusat kepala tabuh saat disimpan
h.tulang('akar', None, (0, 0, 0)); h.tulang('tali', 'akar', (0, YB - HB / 2 - .018, 0)); h.tulang('gong', 'tali', (0, YT, 0)); h.tulang('tabuh', 'akar', PT)
em, mr_ = lin('#c9962f'), lin('#7d1a16')
emas = logam('#d3a03a', .27, .05, kotor=.45); merah = polos('#7d1a16', .34, 0, .06, .03, kotor=.45)
def bercat(topeng_emas, dasar=mr_, kasar=.34):
    """Kayu bercat merah tua dengan hiasan emas (prada). topeng_emas(P, N) = jarak bertanda, negatif = emas."""
    f0 = polos(dasar, kasar, 0, .06, .03, kotor=.45)
    def f(P, N, px, info): r = f0(P, N, px, info); a = topeng(topeng_emas(P, N), px, 1.6); r['warna'] = campur(r['warna'], em * (1 + .10 * fbm(P / .01, 2, 3))[:, None], a); r['kasar'] = campur(r['kasar'], .28, a); r['logam'] = campur(r['logam'], .95, a); return r
    return f
relf = lambda tp, d=.0016: (lambda P: d * ss(-tp(P, None) / .002 + .5))
# ---------------------------------------------------------------- pola ukir berulang pada balok
def pola_balok(L, H, p):
    """Deret belah ketupat berkelopak dan titik, dengan dua lis tepi. L arah panjang (x), H tinggi, p jarak ulang. Hasil fungsi (u, v) -> jarak."""
    def f(u, v):
        q = (u / p) % 1 - .5; x, y = q * p, v; k = np.abs(x) / (p * .36) + np.abs(y) / (H * .30); d1 = np.abs(k - 1) * p * .17 - .0022; a = np.arctan2(y, x); r = np.hypot(x, y); d2 = r - (.0105 + .0050 * np.cos(4 * a)); x2 = (np.abs(q) - .5) * p; d3 = np.hypot(x2, np.abs(y) - H * .17) - .0050; d4 = np.abs(np.abs(v) - H * .415) - .0030; d5 = np.hypot(x2, y) - .0062; d = np.minimum(np.minimum(np.minimum(d1, d2), d3), d5); return np.minimum(np.where(np.abs(v) < H * .36, d, 9.), d4)
    return f
pb = pola_balok(1.4, HB, .105); tb = lambda P, N: np.where(np.abs(P[:, 0]) < .77, pb(P[:, 0], P[:, 1] - YB), 9.); LB = 1.560
h.tambah(balok((LB, HB, .078), .008, 3, c=(0, YB, 0)), bercat(tb), 'akar', kepadatan=1.3, tinggi=relf(tb)); h.tambah([balok((LB + .010, .014, .092), .005, 2, c=(0, YB + s * (HB / 2 + .002), 0)) for s in (-1, 1)], emas, kepadatan=.8)
pw = pola_balok(1.0, .100, .1125); YW = .205; tw = lambda P, N: pw(P[:, 0], P[:, 1] - YW); h.tambah(balok((2 * XP - .060, .100, .050), .007, 3, c=(0, YW, 0)), bercat(tw), kepadatan=1.2, tinggi=relf(tw)); h.tambah([balok((2 * XP - .060, .012, .060), .004, 2, c=(0, YW + s * .052, 0)) for s in (-1, 1)], emas, kepadatan=.7)
# ---------------------------------------------------------------- tiang bubutan
pr = [(.036, 0), (.036, .012), (.046, .020), (.046, .032), (.034, .042), (.030, .060), (.036, .095), (.043, .150), (.044, .195), (.038, .260), (.029, .330), (.026, .370), (.034, .380), (.040, .392), (.034, .404), (.026, .414), (.029, .470), (.036, .545), (.039, .600), (.036, .660), (.029, .720), (.027, .745), (.040, .756), (.046, .768), (.046, .780), (.036, .790), (.036, .800)]
YP0, YP1 = .335, 1.160; sk = (YP1 - YP0) / .800; pr = [(r, y * sk) for r, y in haluskan_jalur([(r, y) for r, y in pr], 2)]; gel_ = [y * sk for y in (.026, .392, .774)]; tkp = lambda P, N: (lambda v, a: np.minimum(np.min([np.abs(v - y) - .012 for y in gel_], 0), np.where((v > .080 * sk) & (v < .300 * sk), np.abs(np.abs(((a / TAU * 8) % 1) - .5) - .25 * np.sin(np.pi * (v / sk - .080) / .220)) * .030 - .0016, np.where((v > .450 * sk) & (v < .710 * sk), np.abs(np.abs(((a / TAU * 8) % 1) - .5) - .25 * np.sin(np.pi * (v / sk - .450) / .260)) * .026 - .0014, 9.))))(P[:, 1] - YP0, np.arctan2(P[:, 2], np.abs(P[:, 0]) - XP))
for sg in (-1, 1):
    h.tambah(bubut(pr, 32, (sg * XP, YP0, 0), tajam=60), bercat(tkp), kepadatan=1.2)
    for y0, y1 in ((.120, YP0 + .004), (YP1 - .004, YB - HB / 2)):
        ym, H_ = (y0 + y1) / 2, y1 - y0
        def tk(P, N, ym=ym, H_=H_, sg=sg): x, z, v = P[:, 0] - sg * XP, P[:, 2], P[:, 1] - ym; u = np.where(np.abs(x) > np.abs(z), z, x); dk = np.maximum(np.abs(u) - .030, np.abs(v) - H_ / 2 + .016); a = np.arctan2(v, u); r = np.hypot(u, v); return np.minimum(np.abs(dk) - .0022, r - (.0135 + .0060 * np.cos(4 * a)) * min(1, H_ / .1))
        h.tambah(balok((.086, H_, .086), .007, 3, c=(sg * XP, ym, 0)), bercat(tk), kepadatan=1.2, tinggi=relf(tk))
# ---------------------------------------------------------------- ukiran sulur ukel (spiral meruncing) dan daun
def sulur(p, a0, L, k0, k1, n=24, pangkat=2.2):
    """Kurva 2D yang makin melengkung: sudut awal a0, panjang L, lengkung k0 ke k1 (1/m)."""
    s = np.linspace(0, 1, n * 4); k = k0 + (k1 - k0) * s ** pangkat; a = a0 + np.concatenate([[0], np.cumsum((k[1:] + k[:-1]) / 2) * L / (len(s) - 1)]); P = np.asarray(p, float) + np.concatenate([[(0, 0)], np.cumsum(np.stack([np.cos(a[:-1]), np.sin(a[:-1])], 1) * L / (len(s) - 1), 0)]); w = np.concatenate([[0], np.cumsum(.6 / len(s) + np.abs(np.diff(a)) / 6.)]); i = np.unique(np.searchsorted(w, np.linspace(0, w[-1], n)).clip(0, len(s) - 1)); return P[i], a[i]
def ukel(P2, r0, r1, z, bidang=lambda P: P, sisi=7, bulat=True):
    """Batang ukiran bulat meruncing sepanjang kurva 2D, setengah terbenam pada bidang z, dengan bulatan di ujung gulungan."""
    t = np.linspace(0, 1, len(P2)); r = (r0 + (r1 - r0) * t) * np.minimum(1, .45 + t * 7); P3 = np.column_stack([P2, np.full(len(P2), z)]); J = [sapu(bidang(P3), lingkaran(1., sisi), skala=r)]
    if bulat: J.append(bola(r1 * 2.0, tuple(bidang(np.array([[*P2[-1], z]]))[0]), 12, 7))
    return J
def daun(p, a, L, w, z, lengkung=0., tebal=.5):
    """Daun runcing berurat tengah pada bidang xy."""
    t = np.linspace(0, 1, 7); u = a + lengkung * t; P = np.asarray(p, float) + np.concatenate([[(0, 0)], np.cumsum(np.stack([np.cos(u[:-1]), np.sin(u[:-1])], 1) * L / 6, 0)]); b = np.sin(np.pi * np.clip(t, 0, 1) ** .75) * w / 2 + .0006; return sapu(np.column_stack([P, np.full(7, z)]), lingkaran(1., 6), skala=np.stack([b, b * tebal], 1), atas=(0, 0, 1))
def cermin_x(J): return list(J) + [cermin(j) for j in J]
def dua_muka(J): return list(J) + [ubah(j, s=(1, 1, -1)) for j in J]
# ---- mahkota gunungan di atas blandar
Y1 = YB + HB / 2 + .008; ht = np.array([(.560, .000), (.572, .022), (.545, .048), (.500, .058), (.470, .092), (.415, .104), (.385, .140), (.325, .150), (.290, .188), (.235, .198), (.200, .242), (.150, .254), (.115, .300), (.068, .318), (.030, .362), (0, .400)]); kn_ = haluskan_jalur(ht, 4); GN = np.vstack([kn_, kn_[::-1][1:] * (-1, 1)]) + (0, Y1 - .004); TBL = .030
dt = lambda P, N: np.abs(d_poli(P[:, 0], P[:, 1], GN) + .0085) - .0030; h.tambah(ubah(ekstrusi(GN, TBL, .006, n=2), None, (0, 0, 0)), bercat(dt), kepadatan=1.1, tinggi=relf(dt))
zf = TBL / 2 - .001; U = []
for p, a0, L, k0, k1, r0, r1 in (((.012, .030), 1.18, .420, -2., -46., .0100, .0050), ((.050, .020), .62, .500, -1.0, -44., .0100, .0050), ((.150, .016), .30, .420, .5, -52., .0090, .0045), ((.300, .016), .22, .300, 1., -66., .0080, .0040), ((.090, .118), 1.25, .190, 3., 84., .0070, .0036), ((.235, .088), 1.05, .170, 2., 90., .0065, .0034), ((.390, .050), .95, .110, 2., 120., .0055, .0030)):
    P2, a = sulur((p[0], p[1] + Y1), a0, L, k0, k1); U += ukel(P2, r0, r1, zf); U += [daun(P2[i], a[i] + s * .85, .040 * m, .017 * m, zf + .001, -s * .9) for i, s, m in ((5, 1, 1.), (8, -1, .9))]
U += [daun((0, Y1 + .110), np.pi / 2, .230, .046, zf, 0, .30)]; h.tambah(dua_muka(cermin_x(U[:-1])) + dua_muka(U[-1:]), emas, kepadatan=.6)
h.tambah([ubah(bola((.026, .026, .010), sisi=20, baris=9), None, (0, Y1 + .070, z)) for z in (zf, -zf)], polos('#1f6a4a', .10, 0, .02), kepadatan=.7); h.tambah([sapu(np.column_stack([np.cos(t) * .031, Y1 + .070 + np.sin(t) * .031, np.full(28, z)]), lingkaran(.0048, 8), tutup=True) for t in (np.linspace(0, TAU, 29)[:-1],) for z in (zf + .001, -zf - .001)], emas, kepadatan=.6)
h.tambah(bubut([(0, -.012), (.013, -.010), (.013, .004), (.022, .012), (.022, .020), (.012, .028), (.012, .034), (.026, .052), (.029, .068), (.023, .090), (.010, .120), (.003, .150), (0, .156)], 26, (0, GN[:, 1].max() - .006, 0), tajam=60), emas, kepadatan=.8)
# ---- ujung blandar bergulung, siku penyangga di bawah blandar, puncak tiang
for sg in (1,):
    P2, _ = sulur((LB / 2 - .030, YB - .012), -.10, .520, 2.2, 32., 40, 1.6); W = np.column_stack([P2, np.zeros(len(P2))]); t = np.linspace(0, 1, len(P2)); b = .036 - .021 * t; j = [sapu(W, persegi(2., 2., .55, 3), skala=np.stack([b, .034 - .012 * t], 1), atas=(0, 0, 1)), silin((*P2[-1], -.026), (*P2[-1], .026), .021, bevel=.005, sisi=22)]; h.tambah([x for x in cermin_x(j)], merah, kepadatan=.8)
    q = [sapu(np.column_stack([P2, np.full(len(P2), s * 1.) * (.034 - .012 * t + .0005)]), lingkaran(1., 8), skala=.0075 - .0030 * t) for s in (-1, 1)] + [ubah(bola((.015, .015, .008), sisi=16, baris=9), None, (*P2[-1], s * .026)) for s in (-1, 1)]; h.tambah(cermin_x(q), emas, kepadatan=.6)
    P2, a = sulur((XP - .012, YP1 - .110), 2.02, .325, -1.0, 40., 26, 2.0); t = np.linspace(0, 1, len(P2)); j = [sapu(np.column_stack([P2, 0 * t]), persegi(2., 2., .6, 3), skala=np.stack([.0175 - .0085 * t, .020 - .006 * t], 1) * np.minimum(1, .35 + t * 5)[:, None], atas=(0, 0, 1)), silin((*P2[-1], -.016), (*P2[-1], .016), .0135, bevel=.004, sisi=18)] + [daun(P2[i], a[i] - .9, .070, .026, 0., 1.0, .55) for i in (8, 13)]; h.tambah(cermin_x(j), emas, kepadatan=.7)
    h.tambah(cermin_x([bubut([(.036, 0), (.036, .008), (.022, .016), (.018, .026), (.034, .046), (.037, .062), (.030, .084), (.012, .110), (.004, .132), (0, .136)], 30, (XP + .105, Y1 - .006, 0), tajam=60)]), emas, kepadatan=.7)
# ---------------------------------------------------------------- kaki berujung gulung
kk = haluskan_jalur([(0, .175), (.055, .172), (.085, .150), (.125, .118), (.190, .100), (.245, .098), (.275, .112), (.300, .130), (.330, .126), (.350, .100), (.350, .060), (.335, .020), (.310, .002)], 4); kk = np.vstack([kk, [(.200, .0)], [(.150, .018)], [(0, .024)]]); KK = np.vstack([kk, kk[::-1][1:-1] * (-1, 1)]); Rk = np.stack([(0, 0, 1.), (0, 1., 0), (-1., 0, 0)], 1)
tkk = lambda P, N: np.abs(d_poli(P[:, 2], P[:, 1], KK) + .012) - .0024
for sg in (-1, 1):
    h.tambah(ubah(ekstrusi(KK, .078, .008, n=2), Rk, (sg * XP, 0, 0)), bercat(tkk), kepadatan=1., tinggi=relf(tkk)); J = []
    for zz in (-1, 1):
        for e in (-1, 1): c = np.array([sg * XP + e * .038, .076, zz * .305]); J += [ring(c, (1, 0, 0), .026, .0045, 24, 7), ring(c, (1, 0, 0), .0145, .0030, 18, 6), bola((.0050, .0085, .0085), tuple(c), 14, 9)] + [daun((zz * .262 * e * -1, .062), np.pi / 2, .001, .001, 0)] * 0
    h.tambah(J, emas, kepadatan=.6)
# ---------------------------------------------------------------- gong perunggu
def cat_gong(P, N, px, info):
    Q = P - (0, YG, 0); r = np.hypot(Q[:, 0], Q[:, 1]); n = len(P); v, f = fbm(P / .06, 4, 3), fbm(P / .012, 3, 7); a = np.arctan2(Q[:, 1], Q[:, 0]); g = derau(np.stack([r / .0011, a * 1.5, 0 * r], 1), 5); c = np.tile(lin('#6d4a23'), (n, 1)) * (1 + .22 * v + .10 * f + .10 * g)[:, None]; k = .40 + .08 * v + .05 * g
    kl = np.maximum(ss((.098 - r) / .004), ss((r - .300) / .004) * ss((.352 - r) / .004)) * (N[:, 2] > -.2); c = campur(c, lin('#e2a552') * (1 + .06 * g + .06 * v)[:, None], kl); k = campur(k, .24 + .04 * g, kl); gr = np.minimum(np.minimum(np.abs(r - .104), np.abs(r - .294)), np.abs(r - .358)); c = campur(c, lin('#2c1b0c'), .75 * ss((.0030 - gr) / .002) * (N[:, 2] > 0)); tp = ss((np.abs(Q[:, 2]) * 0 + r - .385) / .006); c = campur(c, lin('#a5762f') * (1 + .15 * v + .08 * g)[:, None], tp * .8)
    pt = .35 * ss((v - .12) / .3) * (1 - kl); c = campur(c, lin('#3f4a36'), pt); k = campur(k, .62, pt); c = c * (1 - .35 * (N[:, 2] < -.5))[:, None]; return dict(warna=np.clip(c, 0, 1), kasar=np.clip(k, .08, 1), logam=np.full(n, 1.) - .3 * pt)
def tg_gong(P): r = np.hypot(P[:, 0], P[:, 1] - YG); d1, d2, c = voronoi(P / .017, 4, .8); return .0011 * np.clip(d1, 0, 1) * ss((r - .110) / .01) * ss((.290 - r) / .01) - .0014 * np.exp(-((r - .104) / .0025) ** 2) - .0014 * np.exp(-((r - .294) / .0025) ** 2) - .0012 * np.exp(-((r - .358) / .0025) ** 2)
lr = haluskan_jalur([(RG - .030, -.085), (RG - .014, -.045), (RG - .003, -.005), (RG, .022), (RG - .008, .042), (RG - .030, .055), (RG - .070, .060), (.250, .064), (.140, .068), (.100, .070), (.086, .074), (.078, .086), (.066, .104), (.046, .118), (.022, .125), (0, .127)], 3); T_ = np.gradient(lr, axis=0); T_ /= np.linalg.norm(T_, axis=1, keepdims=True); dl = lr - np.stack([T_[:, 1], -T_[:, 0]], 1) * .007; dl[-1, 0] = 0; dl = dl[(dl[:, 0] >= 0)]
lr2 = np.vstack([[(dl[0, 0], dl[0, 1])], [(lr[0] + dl[0]) / 2 - (0, .002)], lr]); h.tambah([bubut(lr2, 72, (0, YG, 0), (0, 0, 1), tajam=50)], cat_gong, 'gong', kepadatan=1.25, tinggi=tg_gong, bayang=False); D_ = bubut(dl[::2] if dl[::2][-1, 0] == 0 else np.vstack([dl[::2], dl[-1:]]), 48, (0, YG, 0), (0, 0, 1), tajam=60); h.tambah(balik(D_), cat_gong, 'gong', kepadatan=.6, bayang=False)
# ---- lubang tali, tali pilin, dan gelang gantungan
rgong = np.hypot(XT, YT - YG); zt = -.022
def pilin(jalur, r, putaran, n_untai=3, sisi=6):
    """Tali pilin n untai sepanjang jalur 3D."""
    P = np.asarray(jalur, float); T = satuan_baris(np.gradient(P, axis=0)); a0 = satuan(np.cross(T[0], (0, 0, 1.) if abs(T[0][2]) < .9 else (1., 0, 0))); A = [a0]
    for i in range(1, len(P)): x = A[-1] - (A[-1] @ T[i]) * T[i]; A.append(x / np.linalg.norm(x))
    A = np.array(A); B = np.cross(T, A); s = np.linspace(0, 1, len(P)); return [sapu(P + (A * np.cos(TAU * (putaran * s + k / n_untai))[:, None] + B * np.sin(TAU * (putaran * s + k / n_untai))[:, None]) * r * .55, lingkaran(r * .56, sisi)) for k in range(n_untai)]
tl = polos('#b08a55', .9, 0, .16, .006, kotor=.5)
for sg in (-1, 1):
    a = np.linspace(0, TAU, 27); R1, yt_ = .0600, YB; q = [np.array([sg * XT, YB + np.cos(b) * .0640, np.sin(b) * .0560]) for b in np.linspace(-2.35, 2.35, 22)]; h.tambah(pilin(q, .0085, 4), tl, 'akar', kepadatan=.7, bayang=False)
    y0, y1 = YB - .058, YT + .012; jal = [np.array([sg * XT, y, zt * (y0 + .010 - y) / (y0 + .010 - y1)]) for y in np.linspace(y0 + .010, y1, 22)]; h.tambah(pilin(jal, .0095, (y0 - y1) / .040), tl, 'tali', kepadatan=.7, bayang=False); h.tambah([bola((.018, .015, .018), (sg * XT, y0 + .006, 0), 16, 10)], tl, 'tali', kepadatan=.6, bayang=False)
    h.tambah(pilin([np.array([sg * XT, y, zt]) for y in np.linspace(YT + .016, YT - .036, 6)], .0095, 1.3), tl, 'gong', kepadatan=.7, bayang=False); h.tambah([bola((.019, .017, .019), (sg * XT, YT - .044, zt), 16, 10)], tl, 'gong', kepadatan=.6, bayang=False); nn = satuan((sg * XT, YT - YG, .03)); h.tambah([ring(np.array([0, YG, zt]) + satuan((sg * XT, YT - YG, 0)) * (RG - .001), nn, .0165, .0042, 24, 8)], logam('#d9a94c', .2, .05), 'gong', kepadatan=.6, bayang=False)
# ---------------------------------------------------------------- tabuh dan dudukannya
RK, HK = .062, .074; h.tambah(bubut([(0, -HK / 2), (RK * .70, -HK / 2), (RK * .92, -HK / 2 + .008), (RK, -HK * .22), (RK, HK * .22), (RK * .92, HK / 2 - .008), (RK * .70, HK / 2), (0, HK / 2 + .004)], 40, PT, tajam=70), polos('#a3231d', .92, 0, .10, .008, kotor=.4), 'tabuh', kepadatan=1., tinggi=lambda P: .0007 * derau(P / .0022, 3) + .0010 * fbm(P / .02, 2, 6), bayang=False)
t = np.linspace(0, 1, 25)[:-1] * TAU; J = [sapu(np.stack([PT[0] + np.cos(t) * RK * q, np.full(24, PT[1] + y), PT[2] + np.sin(t) * RK * q], 1), lingkaran(.0036, 7), tutup=True) for y, q in ((HK * .24, 1.01), (-HK * .24, 1.01))]; zz = np.linspace(0, TAU, 49)[:-1]; tri = np.abs(((zz / TAU * 12) % 1) * 2 - 1) * 2 - 1; J.append(sapu(np.stack([PT[0] + np.cos(zz) * RK * 1.015, PT[1] + tri * HK * .23, PT[2] + np.sin(zz) * RK * 1.015], 1), lingkaran(.0024, 5), tutup=True)); h.tambah(J, polos('#e5cf9a', .85, 0, .08), 'tabuh', kepadatan=.6, bayang=False)
h.tambah(bubut([(0, -.270), (.0120, -.268), (.0165, -.258), (.0165, -.244), (.0125, -.232), (.0125, -.150), (.0150, -.100), (.0135, -.060), (.0190, -.048), (.0190, -.034), (0, -.034)], 28, PT, tajam=60), kayu('#8a4a22', '#4a2410', 1, .5, .35), 'tabuh', kepadatan=.8, bayang=False); h.tambah(bubut([(.0195, -.052), (.0215, -.049), (.0215, -.040), (.0195, -.037)], 28, PT, tajam=60, tutup=False), emas, 'tabuh', kepadatan=.6, bayang=False)
h.tambah(bubut([(.080, 0), (.084, .006), (.084, .016), (.076, .024), (.050, .030), (.034, .042), (.030, .062), (.034, .094), (.046, .112), (.050, .124), (.047, .134), (.0215, .134), (.0200, .126), (.0200, .055), (0, .055)], 40, ST, tajam=48), bercat(lambda P, N: np.minimum(np.abs(P[:, 1] - .011) - .0045, np.minimum(np.abs(P[:, 1] - .120) - .0060, np.abs(P[:, 1] - .058) - .0030))), kepadatan=1.)
if __name__ == '__main__':
    h.rakit(1536, 1024)
    def pose(a=0., b=0., gz=0., tabuh=None):
        """a = ayunan tali, b = ayunan tambahan gong, gz = getar; tabuh = (letak, R)."""
        R, T = {'tali': rotx(a), 'gong': rotx(b)}, {'gong': np.array([0, 0, gz])}
        if tabuh is not None: T['tabuh'], R['tabuh'] = tabuh[0] - PT, tabuh[1]
        return R, T
    klip(h, 'Diam', 4., lambda t, u: pose(.0035 * np.sin(TAU * u), .002 * np.sin(TAU * u - .6)))
    klip(h, 'Berayun', 4., lambda t, u: pose(.085 * np.sin(TAU * 2 * u), .022 * np.sin(TAU * 2 * u - .5)))
    TP = 1.30; HIT = [2.0, 2.0 + 2 * TP, 2.0 + 4 * TP]; D = 12.; akh = lambda t: float(ss((D - .3 - t) / 2.2))
    def ayun(t):
        a = b = g = 0.
        for q in HIT:
            if t > q: e = t - q; a += .060 * np.exp(-e / 2.4) * np.sin(TAU * e / TP); b += .020 * np.exp(-e / 1.6) * np.sin(TAU * e / TP * 1.0 - .4 * min(1, e * 4)); g += .0022 * np.exp(-e / .55) * np.sin(TAU * 11 * e)
        return a * akh(t), b * akh(t), g * akh(t)
    zk = .127 + RK - .003; KT = np.array([0, YG, zk])                          # letak kepala tabuh saat menyentuh pencu
    Rs = bingkai(satuan((-.62, .52, -.42)), (0, 0, 1)); Rt = bingkai(satuan((-.58, .42, .32)), (0, 0, 1)); AT_ = KT + (.150, .020, .300)
    kf = [(0, PT, np.eye(3)), (.35, PT, np.eye(3)), (.95, PT + (0, .175, .02), rotz(.05)), (1.65, AT_, Rt)]
    for i, q in enumerate(HIT): kf += [(q, KT, Rs), (q + .42, KT + (.110, .010, .210), slerp(Rs, Rt, .7))] + ([(q + 1.75, AT_, Rt)] if i < 2 else [])
    kf += [(HIT[-1] + 1.5, PT + (0, .175, .02), rotz(.05)), (HIT[-1] + 2.2, PT, np.eye(3)), (D, PT, np.eye(3))]; tk_ = np.array([k[0] for k in kf]); fp = PchipInterpolator(tk_, np.array([k[1] for k in kf]))
    def tab(t): i = int(np.clip(np.searchsorted(tk_, t, side='right') - 1, 0, len(kf) - 2)); u = (t - tk_[i]) / (tk_[i + 1] - tk_[i]); u = u ** 2 * (3 - 2 * u) if not any(abs(tk_[i + 1] - q) < 1e-6 for q in HIT) else u ** 1.8; return fp(t), slerp(kf[i][2], kf[i + 1][2], float(u))
    klip(h, 'Dipukul', D, lambda t, u: pose(*ayun(t), tabuh=tab(t)), loop=False)
    h.simpan('gong')
