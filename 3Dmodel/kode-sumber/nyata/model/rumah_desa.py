"""Rumah desa gaya Tionghoa: alas batu, dinding bata kelabu dan plester putih, rangka kayu, jendela kisi, atap genting kelabu berujung melengkung, lampion merah, pintu dua daun yang bisa dibuka. Klip: Diam, Buka_Pintu."""
import sys; sys.path.insert(0, '..'); sys.path.insert(0, '.')
from mesin import *
from PIL import Image, ImageDraw, ImageFont
h = Mesin('Rumah Desa'); h.tulang('akar', None, (0, 0, 0)); XD, ZD, YA, YW = .56, 1.42, .24, 2.36; LP = np.array([1.30, 2.30, 2.02])
for q, sg in SISI.items(): h.r.tulang('pintu_' + q, 'akar', (sg * XD, YA, ZD))
h.r.tulang('lampion', 'akar', LP); h.r.tulang('rumbai', 'lampion', LP - (0, .50, 0))
batu_ = cat_batu('#a09a8e', .24); h.tambah(balok((4.70, .24, 3.70), .025, 3, c=(0, .12, 0)), batu_[0], kepadatan=.7, tinggi=batu_[1]); h.tambah([balok((1.7, .12, .40), .02, 2, c=(0, .06, 2.0))], batu_[0], kepadatan=.7, tinggi=batu_[1])
# dinding: bata kelabu di bawah, plester putih di atas
def uvd(P): return P[:, 0] + P[:, 2], P[:, 1] - YA
bata = cat_bata(uvd, '#84888a', '#b9b6ad', .25, .068, .010, .22, .005)
def cat_dinding(P, N, px, info): r = bata[0](P, N, px, info); n = len(P); v = fbm(P / .35, 4, 6); s = fbm(np.stack([(P[:, 0] + P[:, 2]) / .07, P[:, 1] / .9, P[:, 0] * 0], 1), 3, 8); w = np.tile(lin('#e9e3d4'), (n, 1)) * (1 + .05 * v - .10 * np.clip(s, 0, 1) * ss((P[:, 1] - 1.2) / 1.2))[:, None]; w = campur(w, lin('#9c8f78'), .55 * ss((1.30 + .10 * v - P[:, 1]) / .32)); k = ss((P[:, 1] - .98 - .012 * v) / .006); r['warna'] = campur(r['warna'], w, k); return r
def tg_dinding(P): k = ss((P[:, 1] - .98) / .006); return bata[1](P) * (1 - k) + k * (.006 + .0012 * fbm(P / .03, 3, 3))
Rk = roty(np.pi / 2); kt = lambda x0, x1, y0, y1: [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
for sg in (-1, 1): h.tambah(ubah(ekstrusi([(-1.42, YA), (1.42, YA), (1.42, YW), (0, 3.44), (-1.42, YW)], .16, .008), Rk, (sg * 1.96, 0, 0)), cat_dinding, kepadatan=.75, tinggi=tg_dinding)
JD = [kt(sg * 1.27 - .36, sg * 1.27 + .36, 1.10, 1.86) for sg in (-1, 1)]; h.tambah(ubah(ekstrusi(kt(-1.90, 1.90, YA, YW), .14, .006, [kt(-XD, XD, YA + .030, 2.03)] + JD), None, (0, 0, ZD)), cat_dinding, kepadatan=.8, tinggi=tg_dinding); h.tambah(balok((3.80, YW - YA, .14), .006, 1, c=(0, (YW + YA) / 2, -ZD)), cat_dinding, kepadatan=.5, tinggi=tg_dinding)
ky, mr, em = kayu('#5b3620', arah=1, kasar=.6), kayu('#8e2a1c', arah=1, kasar=.45, urat=.5), polos('#dba032', .34, 0, .06, .02); kx = kayu('#5b3620', arah=0, kasar=.6)
gl = polos('#1a1410', .95); h.tambah(balok((3.70, 1.95, .02), .002, 1, c=(0, 1.24, .55)), gl, kepadatan=.15, bayang=False)
# rangka kayu depan, kusen, ambang
h.tambah([balok((.15, YW - YA + .06, .15), .012, 2, c=(x, (YW + YA) / 2, ZD + .03)) for x in (-1.93, -.70, .70, 1.93)], ky, kepadatan=.7); h.tambah([balok((4.02, .17, .17), .012, 2, c=(0, YW + .02, ZD + .035)), balok((1.30, .10, .17), .010, 2, c=(0, 2.07, ZD + .03)), balok((1.24, .055, .20), .010, 2, c=(0, YA + .03, ZD + .01))], kx, kepadatan=.7)
for sg in (-1, 1):
    x = sg * 1.27; h.tambah([balok((.86, .065, .19), .010, 2, c=(x, y, ZD + .012)) for y in (1.075, 1.885)], kx, kepadatan=.7); h.tambah([balok((.065, .80, .19), .010, 2, c=(x + s * .385, 1.48, ZD + .012)) for s in (-1, 1)], ky, kepadatan=.7)
    h.tambah(balok((.72, .76, .008), .001, 1, c=(x, 1.48, ZD - .012)), kertas('#f1e6c4', .9), kepadatan=.5, bayang=False); h.tambah([balok((.72, .020, .026), .003, 1, c=(x, 1.48 + d, ZD + .008)) for d in (-.27, -.135, 0, .135, .27)] + [balok((.020, .76, .026), .003, 1, c=(x + d, 1.48, ZD + .012)) for d in (-.24, -.12, 0, .12, .24)], mr, kepadatan=.5)
# pintu dua daun dengan kertas merah
f = ImageFont.truetype('/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc', 210, index=2); im = Image.new('L', (300, 300), 0); bx = f.getbbox('福'); ImageDraw.Draw(im).text((150 - (bx[0] + bx[2]) / 2, 150 - (bx[1] + bx[3]) / 2), '福', fill=255, font=f)
for q, sg in SISI.items():
    c = np.array([sg * XD / 2, YA + .92, ZD]); cp = cap(im, (1, 0, 0), (0, 1, 0), tuple(c + (-.115, .16 - .115, 0)), (.23, .23)); tb = 'pintu_' + q
    def cat_pintu(P, N, px, info, cp=cp, c=c): r = mr(P, N, px, info); d = np.abs(P[:, 0] - c[0]) + np.abs(P[:, 1] - c[1] - .16) - .185; m = topeng(d, px, 1.2) * (N[:, 2] > .5); r['warna'] = campur(r['warna'], lin('#d3231b'), m); r['warna'] = campur(r['warna'], lin('#f3c64a'), cp(P, info) * m); r['kasar'] = r['kasar'] * (1 - m) + .8 * m; return r
    h.tambah(balok((XD - .012, 1.72, .045), .006, 2, c=c), cat_pintu, tb, kepadatan=1.3); h.tambah([balok((XD - .05, .07, .020), .006, 2, c=c + (0, y, .026)) for y in (-.80, -.34, .52, .80)] + [balok((.055, 1.66, .020), .006, 2, c=c + (s * .235, 0, .026)) for s in (-1, 1)], mr, tb, kepadatan=.6)
    p = c + (-sg * .19, -.10, .030); h.tambah([bubut([(0, 0), (.034, 0), (.036, .006), (.016, .016), (0, .018)], 20, p, (0, 0, 1), tajam=40), ring(p + (0, -.030, .012), (0, 0, 1), .032, .005, 24, 8)], logam('#b98a35', .35), tb, kepadatan=.7, bayang=False)
# atap genting melengkung
LX, DP_, YR, TR = 2.52, 2.12, 3.66, 1.42; naik = lambda u: .30 * np.abs(u) ** 6
def atap(sz, m=132, n=30):
    U, S = np.meshgrid(np.linspace(-1, 1, m), np.linspace(0, 1, n), indexing='ij'); w = LX * (1 - .05 * (1 - S)); X = U * w; gl_ = .030 * np.abs(np.sin(X / .180 * np.pi)) ** .7; Y = YR - TR * S ** .84 + naik(U) * S ** 1.3 + .16 * np.abs(U) ** 6 * (1 - S) + gl_ + .012 * (1 - (S * 14) % 1); Z = sz * S * DP_; A_ = np.stack([X, Y, Z], -1); B_ = A_ - np.array([0, .075, 0]); V = np.vstack([A_.reshape(-1, 3), B_.reshape(-1, 3)]); q = np.arange((m - 1) * n).reshape(m - 1, n)[:, :-1].ravel(); F1 = np.vstack([np.stack([q, q + 1, q + n + 1], 1), np.stack([q, q + n + 1, q + n], 1)]); k = m * n; E = [i * n + n - 1 for i in range(m)]; F3 = np.array([f for a, b in zip(E[:-1], E[1:]) for f in ((a, a + k, b + k), (a, b + k, b))]); E1 = list(range(n)); F4 = np.array([f for a, b in zip(E1[:-1], E1[1:]) for f in ((a, a + k, b + k), (a, b + k, b))]); E2 = [(m - 1) * n + i for i in range(n)]; F5 = np.array([f for a, b in zip(E2[:-1], E2[1:]) for f in ((a, b, b + k), (a, b + k, a + k))]); F = np.vstack([F1, F1[:, ::-1] + k]); N = normal_jala(V, F)
    if (N[:k, 1]).mean() < 0: F = F[:, ::-1]; N = -N
    G = np.vstack([F3, F4, F5]); return [Jala(V, F, N, None), Jala(V, G, normal_jala(V, G), None), Jala(V, G[:, ::-1], -normal_jala(V, G), None)]
gen = polos('#565d63', .72, 0, .20, .05, kotor=.4)
def cat_genting(P, N, px, info): r = gen(P, N, px, info); s = np.abs(P[:, 2]) / DP_; t = (s * 14) % 1; a = np.floor(s * 14); b = np.floor(P[:, 0] / .18); k = np.sin(a * 12.9898 + b * 78.233) * 43758.5453 % 1.; r['warna'] = r['warna'] * (1 + .30 * (k - .5) - .42 * np.exp(-((t - .02) / .07) ** 2))[:, None]; r['warna'] = campur(r['warna'], lin('#6c7a55'), .30 * ss((fbm(P / .5, 3, 9) - .18) / .2)); r['warna'] = campur(r['warna'], lin('#6b4128'), ss((-N[:, 1] - .2) / .2) * .9); return r
for sz in (-1, 1): a, b, c = atap(sz); h.tambah(a, cat_genting, kepadatan=.9); h.tambah([b, c], gen, kepadatan=.3, bayang=False)
ux = np.linspace(-1, 1, 60); h.tambah(sapu(np.stack([ux * LX * .95, YR + .06 + .18 * np.abs(ux) ** 6, 0 * ux], 1), persegi(.17, .20, .035, 3), atas=(0, 0, 1)), polos('#474d52', .7, 0, .15, .05), kepadatan=.8); h.tambah([ubah(duri([(0, 0, 0), (.12, .10, 0), (.16, .24, 0), (.10, .36, 0)], .070, .012, 12, 6), None if sg > 0 else roty(np.pi), (sg * (LX * .95 - .06), YR + .24, 0)) for sg in (-1, 1)], polos('#474d52', .7, 0, .15, .05), kepadatan=.6)
h.tambah([balok((.085, .10, .66), .010, 2, c=(x, 2.325, 1.69), R=rotx(.53)) for x in np.linspace(-2.0, 2.0, 11)], kayu('#5b3620', arah=2, kasar=.6), kepadatan=.5)
# lampion
def cat_lampion(P, N, px, info): n = len(P); a = np.arctan2(P[:, 2] - LP[2], P[:, 0] - LP[0]); t = np.abs((a / TAU * 14) % 1 - .5) * 2; y = P[:, 1] - (LP[1] - .28); w = campur(np.tile(lin('#d8261c'), (n, 1)), lin('#f2532f'), ss(t / .9) * np.exp(-(y / .12) ** 2)); w = campur(w, lin('#7c0f0c'), ss((t - .88) / .10) * .7); return dict(warna=np.clip(w * (1 + .05 * fbm(P / .05, 3, 2))[:, None], 0, 1), kasar=np.full(n, .55), logam=np.zeros(n))
c = LP - (0, .28, 0); h.tambah(silin(tuple(LP + (0, .04, 0)), (LP[0], LP[1] - .12, LP[2]), .006, bevel=.001, sisi=10), polos('#3b2414', .7), 'lampion', kepadatan=.4, bayang=False); p = np.linspace(-1, 1, 21); h.tambah(bubut([(.200 * (1 - .96 * np.abs(v) ** 2.6) ** .5 + .022, .145 * v) for v in p], 42, c, tajam=70), cat_lampion, 'lampion', kepadatan=1.1, tinggi=lambda P: .007 * np.sqrt(np.abs(np.cos(np.arctan2(P[:, 2] - LP[2], P[:, 0] - LP[0]) * 7))))
h.tambah([bubut([(0, -.022), (.074, -.022), (.084, -.008), (.084, .016), (.068, .025), (0, .025)], 26, c + (0, s * .150, 0), tajam=40) for s in (-1, 1)], em, 'lampion', kepadatan=.6); T_ = [(LP[0] + .011 * np.cos(k), LP[1] - .505, LP[2] + .011 * np.sin(k)) for k in np.linspace(0, TAU, 21)[:-1]]; h.tambah(bubut([(0, 0), (.022, -.008), (.025, -.036), (.013, -.060), (0, -.064)], 14, LP - (0, .450, 0), tajam=40), em, 'lampion', kepadatan=.5)
h.jala.append(jumbai(T_, [(.10 * np.cos(k), -1, .10 * np.sin(k)) for k in np.linspace(0, TAU, 21)[:-1]], .22, .012, '#c0201a', n=3, lengkung=.4, seed=4, acak=.08, warna2='#d8362a', profil=([0, .2, .8, 1], [.7, 1, 1, .7])).kaku(h.r.idx['rumbai']))
h.rakit(2048, 1024); ay = lambda u, k=1.: {'lampion': euler((.030 * k * np.sin(TAU * u), 0, .038 * k * np.sin(TAU * u + 1))), 'rumbai': euler((.045 * k * np.sin(TAU * u - .6), 0, .055 * k * np.sin(TAU * u + .4)))}
klip(h, 'Diam', 4., lambda t, u: (ay(u), {}))
def buka(t, u): b = ss((t - .3) / 1.5) * (1 - ss((t - 3.6) / 1.5)); return ({**ay(u, 1.2), 'pintu_kiri': roty(1.75 * b), 'pintu_kanan': roty(-1.75 * b)}, {})
klip(h, 'Buka_Pintu', 5.4, buka); h.simpan('rumah_desa')
