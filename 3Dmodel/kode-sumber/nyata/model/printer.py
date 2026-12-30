"""Printer serbaguna (tanpa merek): mencetak dan memindai. Badan plastik dengan mulut kertas, kepala cetak bertinta empat warna yang bergeser di rel,
rol karet, tangki tinta isi ulang di sisi kanan, tumpukan kertas A4 di belakang, baki keluar, panel berlayar dan bertombol, tutup pemindai berengsel, kaca dan lampu pindai.
Kertas benar-benar keluar dari mulut printer selangkah demi selangkah mengikuti gerak kepala cetak. Klip: Diam, Mencetak, Memindai."""
import sys, os; sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mesin import *
h = Mesin('Printer'); putih, abu, gelap = '#e6e8ea', '#5b6168', '#24272b'
# ---------------------------------------------------------------- tulang
NB, LK, ZT = 18, .297, .112                                                    # jumlah ruas kertas, panjang A4, letak ekor kertas saat selesai
YB = .0226; HG = np.array([0, .1495, -.103])
h.tulang('akar', None, (0, 0, 0)); h.tulang('tutup', 'akar', HG); h.tulang('lampu_pindai', 'akar', (0, .134, -.066)); h.tulang('kepala_cetak', 'akar', (0, .060, .040))
h.tulang('rol', 'akar', (0, .0315, .122)); h.tulang('rol_atas', 'akar', (0, .0515, .122)); h.tulang('tombol', 'akar', (0, .112, .176)); h.tulang('led', 'akar', (0, .112, .176))
al = np.radians(18.); dS = np.array([0, np.cos(al), -np.sin(al)]); nS = np.array([0, np.sin(al), np.cos(al)]); S0 = np.array([0, .128, -.150]); h.tulang('kertas_atas', 'akar', S0)
ZR_ = ZT + np.linspace(0, LK, NB)
for i, z in enumerate(ZR_): h.tulang('kertas_%02d' % i, 'akar', (0, YB, z))
# ---------------------------------------------------------------- bahan
pt, pa, pg = polos(putih, .46, 0, .02, .02, kotor=.10, relief=lambda P: .00006 * fbm(P / .0012, 2, 3)), polos(abu, .50, 0, .03, .02, kotor=.15), polos(gelap, .55, 0, .05, .02, kotor=.10)
kr, krt, hl_ = logam('#c9ced2', .20, .05), karet('#1b1c1e', .8), polos('#101214', .16, 0, .02)
# ---------------------------------------------------------------- badan bawah berongga mulut
KM = lambda P: (np.abs(P[:, 0]) < .1362) & (P[:, 1] > .0172) & (P[:, 1] < .0905) & (P[:, 2] > -.0475)
def cat_badan(P, N, px, info):
    r = pt(P, N, px, info); q = KM(P) & (P[:, 2] < .1690); g = pg(P, N, px, info); r['warna'] = np.where(q[:, None], g['warna'], r['warna']); r['kasar'] = np.where(q, .7, r['kasar'])
    b = topeng(P[:, 1] - .0335, px) * (~q); r['warna'] = campur(r['warna'], pa(P, N, px, info)['warna'], b); return r
def kotak_bulat(x0, x1, y0, y1, r, n=7): return poli_bulat([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], r, n)
def lempeng(P, y0, y1, r, cat, tl='akar', lubang=(), kep=1., tinggi=None): h.tambah(ubah(ekstrusi(np.asarray(P), y1 - y0, r, lubang=lubang, n=3), np.array([[1., 0, 0], [0, 0, 1.], [0, 1., 0]]), (0, (y0 + y1) / 2, 0)), cat, tl, kepadatan=kep, tinggi=tinggi)
U_ = poli_bulat([(-.220, -.180), (.220, -.180), (.220, .170), (.1355, .170), (.1355, -.045), (-.1355, -.045), (-.1355, .170), (-.220, .170)], [.022, .022, .022, .006, .004, .004, .006, .022], 7)
lempeng(U_, .0120, .0865, .0035, cat_badan); lempeng(kotak_bulat(-.220, .220, -.180, .170, .022), .0865, .1205, .0035, cat_badan); lempeng(kotak_bulat(-.220, .220, -.100, .170, .014), .1203, .1475, .0045, cat_badan, lubang=[kotak_bulat(-.165, .165, -.081, .153, .006, 4)])
lempeng(kotak_bulat(-.153, .153, -.1735, -.1265, .010), .1190, .1540, .0040, cat_badan, lubang=[kotak_bulat(-.1135, .1135, -.1600, -.1385, .004, 3)]); lempeng(kotak_bulat(-.140, .140, -.050, .1600, .006, 3), .0120, .0185, .0010, pg)
h.tambah([bubut([(0, 0), (.014, 0), (.0155, .003), (.0150, .016), (0, .016)], 20, (sx * .185, 0, z), tajam=40) for sx in (-1, 1) for z in (-.145, .130)], krt, 'akar', kepadatan=.4)
h.tambah([balok((.0025, .0032, .060), .0009, 1, c=(.2198, y, -.110)) for y in np.linspace(.050, .098, 9)], pg, 'akar', kepadatan=.5)
# bibir mulut dan garis kisi dalam
h.tambah([balok((.262, .0040, .0500), .0012, 1, c=(0, .0210, .1300))], pg, 'akar', kepadatan=.7, tinggi=lambda P: .0012 * (np.cos(P[:, 0] * 420) > .55) * (P[:, 1] > .0225))
# ---------------------------------------------------------------- pemindai: alas gelap, kaca, lampu, tutup
h.tambah(balok((.318, .0020, .222), .0008, 1, c=(0, .1292, .036)), polos('#191b1e', .6, 0, .05), 'akar', kepadatan=.5); h.tambah([silin((x, .1305, -.074), (x, .1305, .146), .0022, bevel=.0004, sisi=10) for x in (-.120, .120)], kr, 'akar', kepadatan=.4)
h.kaca(balok((.3285, .0020, .2325), .0006, 1, c=(0, .1450, .036)), 'akar', '#b9d3da', .30, .03); h.tambah([balok((.300, .0070, .0200), .0020, 2, c=(0, .1345, -.0680))], pg, 'lampu_pindai', kepadatan=.6, bayang=False); h.nyala(balok((.286, .0018, .0055), .0008, 2, c=(0, .1384, -.0660)), 'lampu_pindai', '#f4fffb', '#c8fff0')
h.tambah([balok((.3500, .0009, .0100), .0003, 1, c=(0, .1478, .1580)), balok((.0090, .0009, .2400), .0003, 1, c=(-.1700, .1478, .0360))], polos('#d4d7da', .5, 0, .02, motif=[(lambda P, info: np.maximum(np.abs((P[:, 0] / .010 + .5) % 1 - .5) * .010 - .0005, np.abs(P[:, 2] - .1565) - .0022), '#33373c')]), 'akar', kepadatan=1.2, bayang=False)
BO = 1.12; RO = rotx(-BO); bk_ = lambda c: HG + RO @ (np.asarray(c, float) - HG)          # tutup dibuat pada pose terbuka supaya bantalan putihnya tidak menggelap
h.tambah(balok((.440, .0195, .270), .0085, 4, c=bk_((0, .1582, .035)), R=RO), pt, 'tutup', kepadatan=.9, bayang=False); h.tambah(balok((.372, .0012, .204), .0005, 1, c=bk_((0, .16815, .035)), R=RO), polos('#d9dcdf', .40, 0, .02, .02), 'tutup', kepadatan=.8, bayang=False)
h.tambah(balok((.324, .0030, .2280), .0012, 2, c=bk_((0, .1479, .036)), R=RO), polos('#f6f6f3', .85, 0, .02), 'tutup', kepadatan=.8, bayang=False); h.tambah([silin((x - .018, HG[1] + .003, HG[2] - .001), (x + .018, HG[1] + .003, HG[2] - .001), .0068, bevel=.0012, sisi=18) for x in (-.150, .150)], pa, 'akar', kepadatan=.5); h.tambah(balok((.070, .0040, .0080), .0016, 2, c=bk_((0, .1520, .1705)), R=RO), pa, 'tutup', kepadatan=.6, bayang=False)
# ---------------------------------------------------------------- panel kendali miring
CP, RP = np.array([0, .1120, .1770]), rotx(-.52); W = lambda p: CP + RP @ np.asarray(p, float); u_, v_, n_ = RP[:, 0], RP[:, 1], RP[:, 2]
h.tambah(balok((.296, .048, .018), .0055, 4, c=CP, R=RP), pg, 'akar', kepadatan=1., bayang=False)
def layar():
    im = Image.new('RGB', (600, 270), '#17456b'); d = ImageDraw.Draw(im); f = lambda s: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', s); d.rectangle([0, 0, 600, 52], fill='#0e2f4c'); d.text((18, 9), 'SIAP', font=f(30), fill='#e9f6ff'); [d.rectangle([540 - 22 * i, 36 - 7 * (i + 1) + 6, 554 - 22 * i, 42], fill='#7fe0a0') for i in range(3)]
    for x, w, t in ((24, '#2f9e63', 'Cetak'), (216, '#e08a1e', 'Salin'), (408, '#c23f4e', 'Pindai')):
        d.rounded_rectangle([x, 74, x + 168, 244], 20, fill=w); b = d.textbbox((0, 0), t, font=f(34)); d.text((x + 84 - (b[2] - b[0]) / 2, 194), t, font=f(34), fill='white')
    d.rectangle([84, 118, 132, 172], fill='white'); d.rectangle([68, 136, 148, 164], fill='white'); d.rectangle([92, 150, 124, 184], fill='#dff3e6'); d.rectangle([274, 98, 318, 156], fill='#ffe3bd'); d.rectangle([292, 116, 336, 174], fill='white'); d.rectangle([452, 104, 532, 176], outline='white', width=8); d.rectangle([462, 134, 522, 142], fill='white'); return im
def warna_gambar(im, u, v, o, uk):
    A = lin_im(np.asarray(im.convert('RGB'), float) / 255.); H_, W_ = A.shape[:2]; u, v, o = np.asarray(u, float), np.asarray(v, float), np.asarray(o, float)
    def f(P, info=None): Q = P - o; x = np.clip((Q @ u) / uk[0] * W_ - .5, 0, W_ - 1.01); y = np.clip((1 - (Q @ v) / uk[1]) * H_ - .5, 0, H_ - 1.01); i, j = x.astype(int), y.astype(int); a, b = (x - i)[:, None], (y - j)[:, None]; return (A[j, i] * (1 - a) + A[j, i + 1] * a) * (1 - b) + (A[j + 1, i] * (1 - a) + A[j + 1, i + 1] * a) * b
    return f
def lin_im(c): return np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4)
ly = (.0800, .0360); ol = W((-.040 - ly[0] / 2, -ly[1] / 2, 0)); wl = warna_gambar(layar(), u_, v_, ol, ly)
h.tambah(balok((ly[0] + .006, ly[1] + .006, .0030), .0012, 2, c=W((-.040, 0, .0090)), R=RP), lambda P, N, px, info: (lambda Q: dict(warna=np.where((np.maximum(np.abs(Q[:, 0]) - ly[0] / 2, np.abs(Q[:, 1]) - ly[1] / 2) < 0)[:, None], wl(P), lin('#0b0c0e')), kasar=np.full(len(P), .30), logam=np.zeros(len(P))))((P - W((-.040, 0, 0))) @ RP), 'akar', kepadatan=3.2, bayang=False)
def ikon(k):
    im = Image.new('L', (128, 128), 0); d = ImageDraw.Draw(im)
    if k == 0: d.arc([28, 32, 100, 104], -55, 235, fill=255, width=11); d.rectangle([58, 20, 69, 62], fill=255)
    elif k == 1: d.polygon([(48, 34), (98, 64), (48, 94)], fill=255)
    elif k == 2: d.rectangle([42, 42, 86, 86], fill=255)
    elif k == 3: d.rectangle([34, 28, 76, 82], outline=255, width=8); d.rectangle([54, 46, 96, 100], fill=255)
    return im
def tombol(x, y, r, w, k, tl='akar', wi='#f4f6f8'): q = 1.1 * r; g = cap(ikon(k), u_, v_, W((x - q, y - q, 0)), (2 * q, 2 * q)); h.tambah(ubah(bubut([(0, .0060), (r, .0060), (r, .0106), (r * .93, .0114), (r * .5, .0112), (0, .0110)], 26, tajam=42), RP @ rotx(np.pi / 2), W((x, y, 0))), polos(w, .4, 0, .02, motif=[(lambda P, info: g(P, info) * ((P - CP) @ n_ > .0107), wi, .4, None, 'alfa')]), tl, kepadatan=2.4, bayang=False)
tombol(.128, 0, .0085, '#33383e', 0); tombol(.034, 0, .0085, '#4a5058', 2); tombol(.062, 0, .0085, '#4a5058', 3); tombol(.094, 0, .0115, '#2f9e63', 1, 'tombol')
h.nyala(ubah(bubut([(0, 0), (.0022, 0), (.0020, .0008), (0, .0011)], 12, tajam=60), RP @ rotx(np.pi / 2), W((.128, .0150, .0090))), 'led', '#9dffb4', '#4dff7a'); h.r.pos['led'] = W((.128, .0150, .0090))
# ---------------------------------------------------------------- bagian dalam: rel, sabuk, kepala cetak, rol
h.tambah([silin((-.140, .0740, .0220), (.140, .0740, .0220), .0036, bevel=.0004, sisi=14), silin((-.140, .0740, .0560), (.140, .0740, .0560), .0036, bevel=.0004, sisi=14)], logam('#aeb4b9', .42, .04), 'akar', kepadatan=.6); h.tambah(balok((.274, .0050, .0014), .0004, 1, c=(0, .0650, .0120)), krt, 'akar', kepadatan=.5)
M = Medan().tambah(kotak((0, .0640, .0400), (.0660, .0300, .0560), .0050)); M.tambah(kotak((0, .0490, .0420), (.0500, .0060, .0300), .0020), .002); h.sdf(M, .0032, 520, pa, 'kepala_cetak', kepadatan=1., bayang=False)
for i, w in enumerate(('#1b1c1e', '#1583c4', '#c9267f', '#e9c21c')): x = -.0234 + .0156 * i; h.tambah(balok((.0136, .0220, .0040), .0012, 2, c=(x, .0650, .0690)), polos(w, .32, 0, .02), 'kepala_cetak', kepadatan=1.1, bayang=False)
h.tambah(silin((-.128, .0315, .122), (.128, .0315, .122), .0030, bevel=.0004, sisi=12), kr, 'rol', kepadatan=.4, bayang=False); h.tambah([bubut([(.0030, -.0100), (.0070, -.0100), (.0076, -.0092), (.0076, .0092), (.0070, .0100), (.0030, .0100)], 20, (x, .0315, .122), (1, 0, 0), tajam=40, tutup=True) for x in (-.090, -.030, .030, .090)], krt, 'rol', kepadatan=.6, bayang=False, tinggi=lambda P: .0005 * (np.cos(np.arctan2(P[:, 1] - .0315, P[:, 2] - .122) * 18) > 0))
h.tambah([ubah(gir((0, 0, 0), .0080, 14, .0016, 0), None, (x, .0480, .122)) for x in (-.090, -.030, .030, .090)], pa, 'rol_atas', kepadatan=.5, bayang=False); h.r.pos['rol_atas'] = np.array([0, .0480, .122]); h.tambah([silin((-.128, .0480, .122), (.128, .0480, .122), .0016, bevel=.0003, sisi=10)], kr, 'rol_atas', kepadatan=.3, bayang=False)
# ---------------------------------------------------------------- tangki tinta di sisi kanan
XT, ZC = -.2360, .0700; RX = np.array([[0, 0, 1.], [0, 1., 0], [1., 0, 0]]); h.tambah(ubah(ekstrusi(kotak_bulat(-.088, .088, .0160, .1160, .012), .0520, .0045, lubang=[kotak_bulat(-.075, .075, .0280, .0840, .004, 4)], n=3), RX, (XT, 0, ZC)), pt, 'akar', kepadatan=1.); h.tambah(balok((.0100, .0600, .1540), .001, 1, c=(XT - .0140, .0560, ZC)), pt, 'akar', kepadatan=.8)
TI = (('#24262b', .82), ('#0f7fc6', .66), ('#cc1f78', .74), ('#f0c419', .58))
for i, (w, isi) in enumerate(TI):
    z = ZC + .0555 - .0370 * i; h.tambah(balok((.0050, .0520, .0320), .0012, 1, c=(XT - .0207, .0560, z)), polos('#c9ced2', .25, 0, .02, motif=[(lambda P, info, y=.0300 + .052 * isi: P[:, 1] - y, w)]), 'akar', kepadatan=1.2); h.tambah([balok((.0012, .0006, .0080), .0002, 1, c=(XT - .0232, .0300 + .052 * q, z)) for q in (.12, .90)], pg, 'akar', kepadatan=.4)
    h.tambah(ubah(bubut([(0, 0), (.0090, 0), (.0092, .0030), (.0080, .0052), (0, .0056)], 22, tajam=42), None, (XT, .1155, z)), polos(w, .4, 0, .03), 'akar', kepadatan=.8)
h.kaca(balok((.0016, .0550, .1490), .0005, 1, c=(XT - .0256, .0560, ZC)), 'akar', '#e6f0f3', .22, .04)
# ---------------------------------------------------------------- sandaran dan tumpukan kertas, penahan samping
RS = np.stack([np.array([1., 0, 0]), dS, nS], 1); QS = lambda x, s, d: S0 + np.array([x, 0, 0]) + dS * s + nS * d
h.tambah([ubah(ekstrusi(poli_bulat([(-.112, -.004), (.112, -.004), (.112, .150), (.092, .172), (-.092, .172), (-.112, .150)], .012, 4), .0040, .0012, n=2), RS, QS(0, 0, -.0060))], pg, 'akar', kepadatan=.8, tinggi=lambda P: .0010 * (np.cos(P[:, 0] * 260) > .6)); h.tambah(ubah(ekstrusi(poli_bulat([(-.055, .150), (.055, .150), (.055, .262), (.040, .276), (-.040, .276), (-.055, .262)], .010, 4), .0030, .0010, n=2), RS, QS(0, 0, -.0068)), pa, 'akar', kepadatan=.8)
kz = polos('#fbfbf7', .92, 0, .015, .01); tk = lambda P, N, px, info: (lambda r, Q: dict(r, warna=r['warna'] * (1 - .22 * (np.abs(N @ nS) < .6) * (np.sin(Q * TAU / .00055) > .2))[:, None]))(kz(P, N, px, info), (P - S0) @ nS); h.tambah(balok((.210, LK, .0060), .0004, 1, c=QS(0, LK / 2 - .010, -.0008), R=RS), tk, 'akar', kepadatan=.9); h.tambah(balok((.210, LK - .010, .0004), .0001, 1, c=QS(0, (LK - .010) / 2, .0025), R=RS), kz, 'kertas_atas', kepadatan=.6, bayang=False)
for sg in (-1, 1): h.tambah(ubah(ekstrusi(poli_bulat([(-.008, .000), (.011, .000), (.011, .055), (.004, .066), (-.008, .066)], .003, 3), .0030, .0009, n=1), np.stack([nS, dS, np.array([-1., 0, 0])], 1), QS(sg * .1072, .012, -.0010)), pa, 'akar', kepadatan=.6)
# ---------------------------------------------------------------- baki keluar
h.tambah(ubah(ekstrusi(poli_bulat([(-.126, .060), (.126, .060), (.126, .300), (.112, .322), (-.112, .322), (-.126, .300)], .010, 4), .0046, .0014, n=2), np.array([[1., 0, 0], [0, 0, 1.], [0, 1., 0]]), (0, .0182, 0)), pg, 'akar', kepadatan=.8, tinggi=lambda P: .0009 * (np.cos(P[:, 0] * 200) > .75) * (P[:, 1] > .019)); h.tambah(ubah(ekstrusi(poli_bulat([(-.068, .290), (.068, .290), (.068, .425), (-.068, .425)], .008, 4), .0034, .0010, n=2), np.array([[1., 0, 0], [0, 0, 1.], [0, 1., 0]]), (0, .0154, 0)), pa, 'akar', kepadatan=.8)
h.tambah([balok((.100, .0240, .0034), .0012, 2, c=(0, .0255, .4215), R=rotx(.20)), silin((-.052, .0156, .4230), (.052, .0156, .4230), .0030, bevel=.0006, sisi=12)], pa, 'akar', kepadatan=.7)
# ---------------------------------------------------------------- lembar cetakan bergambar (menempel pada deret tulang kertas)
def cetakan():
    W_, H_ = 840, 1188; im = Image.new('RGB', (W_, H_), '#fdfdfa'); d = ImageDraw.Draw(im); f = lambda s: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', s); x0, y0, x1, y1 = 60, 210, 780, 1010; g = Image.new('RGB', (x1 - x0, y1 - y0)); e = ImageDraw.Draw(g); w, t = g.size
    for y in range(t): q = min(y / 430, 1); e.line([(0, y), (w, y)], fill=tuple(int(a + (b - a) * q) for a, b in zip((92, 178, 232), (232, 244, 250))))
    e.ellipse([470, 60, 600, 190], fill='#ffd23c'); [e.polygon([(535 + np.cos(a - .10) * 78, 125 + np.sin(a - .10) * 78), (535 + np.cos(a + .10) * 78, 125 + np.sin(a + .10) * 78), (535 + np.cos(a) * 112, 125 + np.sin(a) * 112)], fill='#ffb52e') for a in np.arange(12) * TAU / 12]
    for cx, cy, s in ((150, 110, 1.), (310, 180, .7)): [e.ellipse([cx + a * s - r * s, cy + b * s - r * s, cx + a * s + r * s, cy + b * s + r * s], fill='white') for a, b, r in ((-52, 8, 30), (-14, -10, 42), (34, -2, 36), (68, 12, 24))]
    e.polygon([(-40, 470), (190, 210), (420, 470)], fill='#4f77a8'); e.polygon([(190, 210), (143, 263), (170, 256), (190, 275), (212, 254), (237, 263)], fill='white'); e.polygon([(250, 470), (500, 255), (780, 470)], fill='#3f6596'); e.polygon([(500, 255), (452, 296), (482, 290), (502, 308), (526, 288), (553, 296)], fill='white')
    e.polygon([(0, 440)] + [(x, 440 + 22 * np.sin(x / 95.)) for x in range(0, w + 1, 12)] + [(w, t), (0, t)], fill='#57a653')
    for i, (c1, c2) in enumerate((('#8ccc52', '#6db548'), ('#a7d85a', '#7dbf4c'), ('#7cc55a', '#5fa94a'))):
        y = 520 + i * 92; e.polygon([(0, y)] + [(x, y + 16 * np.sin(x / 120. + i)) for x in range(0, w + 1, 12)] + [(w, t), (0, t)], fill=c1); [e.line([(x, y + 16 * np.sin(x / 120. + i) + 18), (x - 34, y + 84)], fill=c2, width=7) for x in range(20, w + 40, 44)]
    e.polygon([(300, t), (420, t), (372, 470), (356, 470)], fill='#e4c083'); e.rectangle([92, 470, 222, 560], fill='#f1dfb4'); e.polygon([(70, 474), (157, 404), (244, 474)], fill='#c14b31'); e.rectangle([142, 506, 174, 560], fill='#7a4a2a'); [e.rectangle([a, 496, a + 24, 522], fill='#6fb7dd', outline='#7a4a2a', width=4) for a in (106, 186)]
    e.rectangle([600, 440, 618, 590], fill='#7a5230'); [e.ellipse([609 + a - r, 410 + b - r, 609 + a + r, 410 + b + r], fill=c) for a, b, r, c in ((-40, 10, 46, '#2f8a43'), (40, 14, 44, '#2f8a43'), (0, -34, 56, '#38994c'), (6, 24, 42, '#43a957'))]; [e.ellipse([609 + a - 8, 410 + b - 8, 609 + a + 8, 410 + b + 8], fill='#e2452f') for a, b in ((-46, 6), (-10, -40), (34, -6), (52, 28), (4, 26))]
    im.paste(g, (x0, y0)); d.rectangle([x0, y0, x1, y1], outline='#2f3a46', width=5)
    for s, y, z, c in (('DESAKU', 62, 96, '#c23a2a'), ('Gunung, sawah, dan rumah', 1040, 40, '#2f3a46')): b = d.textbbox((0, 0), s, font=f(z)); d.text((W_ / 2 - (b[2] - b[0]) / 2, y), s, font=f(z), fill=c)
    return im
wg = warna_gambar(cetakan(), (1, 0, 0), (0, 0, -1), (-.105, 0, ZT + LK), (.210, LK)); zs = np.linspace(0, LK, NB * 2 - 1) + ZT; at_ = YB
def bk(V): s = np.clip((V[:, 2] - ZT) / LK * (NB - 1), 0, NB - 1 - 1e-6); i = s.astype(int); u = s - i; W_ = np.zeros((len(V), len(h.r.nama))); k0 = h.r.idx['kertas_00']; W_[np.arange(len(V)), k0 + i] = 1 - u; W_[np.arange(len(V)), k0 + i + 1] += u; return W_
def cat_cetak(P, N, px, info): n = len(P); a = N[:, 1] > .5; return dict(warna=np.where(a[:, None], wg(P), lin('#f7f7f2')), kasar=np.full(n, .72), logam=np.zeros(n))
nl = len(h.b.L); h.b.tambah(sapu([(0, YB, z) for z in zs], persegi(.210, .0003), atas=(0, 1, 0)), cat_cetak, tulang=bk, kepadatan=1.5, bayang=False)
# ---------------------------------------------------------------- kabel listrik dan steker
kb = haluskan_jalur([(.150, .045, -.180), (.150, .043, -.205), (.152, .022, -.226), (.160, .0050, -.246), (.190, .0032, -.268), (.240, .0032, -.262), (.285, .0032, -.215), (.300, .0032, -.150), (.292, .0036, -.095), (.290, .0110, -.060)], 7); h.tambah(sapu(kb, lingkaran(.0030, 9)), krt, 'akar', kepadatan=.6); h.tambah(balok((.030, .024, .012), .003, 2, c=(.150, .045, -.182)), krt, 'akar', kepadatan=.6)
cs_ = np.array([.290, .0125, -.040]); h.tambah([sapu([cs_ + (0, 0, -.022), cs_ + (0, 0, -.012), cs_ + (0, 0, .004), cs_ + (0, 0, .012)], lingkaran(1., 20), skala=[(.0050, .0050), (.0105, .0090), (.0170, .0115), (.0178, .0120)])], krt, 'akar', kepadatan=.8); h.tambah([silin(cs_ + (x, 0, .011), cs_ + (x, 0, .031), .0024, bevel=.0010, sisi=12) for x in (-.0095, .0095)], kr, 'akar', kepadatan=.5)
h.rakit(1792, 1152, q=84)
j = h.b.jala[nl]; h.jala.append(Jala(j.V - (0, .0004, 0), j.F, j.N, j.bahan, j.UV).kaku(h.r.idx['akar'])); print('segitiga', sum(len(j.F) for j in h.jala))
# ---------------------------------------------------------------- gerak
S_ = lambda u, k=1, f=0.: np.sin(TAU * k * u + f)
def mulus(t, a, b): x = np.clip((t - a) / (b - a), 0, 1); return float(x * x * x * (x * (6 * x - 15) + 10))
XP, ZH = .098, .046                                                            # tempat parkir kepala cetak; letak kepala (garis cetak)
def pose(keluar=0., x=XP, bebas=1., buka=0., pindai=0., tekan=0., led=1., isi=1., rol=0.):
    """keluar = panjang kertas yang sudah melewati kepala cetak (m); bebas 0..1 = kertas lepas dari rol dan rebah di baki; isi = lembar teratas di sandaran."""
    R, T = {}, {}; T['kepala_cetak'] = np.array([x, 0, 0]); R['tutup'] = rotx(BO - buka); T['lampu_pindai'] = np.array([0, 0, .200 * pindai]); T['tombol'] = -n_ * .0016 * tekan; R['led'] = np.eye(3) * max(led, .001)
    R['kertas_atas'] = RS @ np.diag([1., max(isi, .001), 1.]) @ RS.T; R['rol'] = rotx(rol / .0076); R['rol_atas'] = rotx(-rol / .0080)
    zp = np.maximum(ZH + keluar - LK + np.linspace(0, LK, NB), ZH - .006 + .006 * np.linspace(0, 1, NB)); lf = lambda z: YB + (1 - bebas) * .0175 * (1 - ss((z - .118) / .105)); y = np.array([lf(z) for z in zp])
    for i in range(NB):
        a = (lf(zp[i] + .003) - lf(zp[i] - .003)) / .006; n = 'kertas_%02d' % i; T[n] = np.array([0, y[i] + .0002 - YB, zp[i] - ZR_[i]]); R[n] = rotx(-np.arctan(a))
    return R, T
KEL = ZT + LK - ZH                                                             # jarak keluar penuh
klip(h, 'Diam', 4., lambda t, u: pose(-.004, led=.75 + .25 * S_(u, 2)))
NL, D0, TP = 17, 2.6, .52                                                      # jumlah langkah kertas, awal mencetak, lama satu sapuan
def cetak(t, u):
    k = np.clip((t - D0) / TP, 0, NL); i = int(min(k, NL - 1)); f = k - i; s = (i + mulus(f, .52, 1.)) / NL * (LK - .012); x = XP
    if t < D0: x = XP + (-.086 - XP) * mulus(t, 1.7, D0 - .1)
    elif k < NL: q = mulus(f, .0, .92); a = -.086 + .172 * q; x = a if i % 2 == 0 else -a
    else: xe = .086 if NL % 2 else -.086; x = xe + (XP - xe) * mulus(t, D0 + NL * TP + .1, D0 + NL * TP + .9)
    te = D0 + NL * TP; akhir = mulus(t, te + .05, te + 1.55); s = s + (KEL - (LK - .012)) * akhir; b = mulus(t, te + 1.25, te + 1.7); masuk = mulus(t, .7, 2.3); rl_ = .10 * masuk + s
    return pose(s if t > .2 else -.004 + .004 * mulus(t, 0, .2), x, b, 0., 0., jendela(t, .15, .50, .10), 1. if (t < .5 or t > te + 1.5) else .6 + .4 * np.cos(TAU * 2 * (t - .5)), 1 - masuk, rl_)
klip(h, 'Mencetak', 13.6, cetak, False)
def pindai(t, u): b = 1.12 * (mulus(t, .3, 1.7) - mulus(t, 8.0, 9.5)); p = mulus(t, 2.2, 5.4) - mulus(t, 5.8, 7.4); return pose(-.004, buka=b + .012 * np.sin(TAU * 3 * (t - 1.7)) * np.exp(-3 * max(t - 1.7, 0)) * (t > 1.7), pindai=p, tekan=jendela(t, 1.75, 2.1, .1))
klip(h, 'Memindai', 9.8, pindai, False)
h.simpan('printer', 'Printer')
