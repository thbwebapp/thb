"""Fitoplankton: delapan jenis sel di bawah mikroskop - Volvox, diatom bundar, diatom perahu, rantai Chaetoceros berduri, Ceratium bertanduk, Scenedesmus, kokolitofor berkeping, dan Pediastrum - tembus cahaya dengan kloroplas hijau. Klip: Diam, Melayang, Dimakan."""
import sys; sys.path.insert(0, '..'); sys.path.insert(0, '.')
from tumbuhan import *
h = Tumbuhan('Fitoplankton'); rg = np.random.default_rng(3); SEL = [(0, .30, 0, .095), (.180, .385, .060, .064), (-.175, .405, -.050, .078), (.085, .150, -.150, .070), (-.125, .165, .140, .072), (.020, .520, -.100, .055), (.255, .225, -.120, .048), (-.262, .285, .100, .050)]; h.tulang('akar', None, (0, 0, 0))
for i, (x, y, z, r) in enumerate(SEL): h.tulang('sel%d' % (i + 1), 'akar', (x, y, z))
kaca_ = Bahan('dinding_sel', '#d5f2c4', .06, 0., tembus=.26, pancar='#0c1c0a'); silika = Bahan('silika', '#e4f1ea', .08, 0., tembus=.34, pancar='#0c1612'); hj = Bahan('kloroplas', '#4fae3a', .45, 0., pancar='#123c0c'); km = Bahan('kloroplas_emas', '#b9a032', .45, 0., pancar='#3a2e06'); dn = Bahan('rusuk', '#a9cf8a', .4, 0., pancar='#1a2a10'); dk = Bahan('kapur', '#eef0e4', .7, 0.)
def b_(j, i, bh):
    for q in (j if isinstance(j, (list, tuple)) else [j]): k = Jala(q.V, q.F, q.N, bh); k.tulang = 'sel%d' % i; h.b.bening.append(k)
P = lambda i: np.array(SEL[i - 1][:3], float); R = lambda i: SEL[i - 1][3]
def arah_bola(n): i = np.arange(n) + .5; f = np.arccos(1 - 2 * i / n); t = np.pi * (1 + 5 ** .5) * i; return np.stack([np.cos(t) * np.sin(f), np.cos(f), np.sin(t) * np.sin(f)], 1)
# 1. Volvox: koloni bola berisi sel-sel kecil di permukaan dan koloni anak di dalam
c, r = P(1), R(1); [b_(bola(.0040, c + d * r * .965, 6, 4), 1, hj) for d in arah_bola(190)]; [b_([bola(q, c + np.array(d) * r, 16, 10)] + [bola(.0024, c + np.array(d) * r + e * q, 5, 3) for e in arah_bola(26)], 1, hj) for d, q in (((.30, -.25, .22), .021), ((-.32, .12, -.18), .024), ((.02, .30, .30), .017), ((-.05, -.38, -.10), .018))]; b_(bola(r, c, 34, 20), 1, kaca_)
# 2. diatom bundar: dua cawan silika berusuk jari-jari
c, r = P(2), R(2); Q = ke_sumbu((.35, .75, .55)) @ rotx(np.pi / 2); b_([ubah(bubut([(0, .0155), (r * .55, .0145), (r * .90, .0110), (r * .985, .0060), (r, 0), (r * .985, -.0060), (r * .90, -.0110), (r * .55, -.0145), (0, -.0155)][::-1], 44, tajam=60), Q, c)], 2, silika); b_([ubah(ring((0, s * .0115, 0), (0, 1, 0), r * .90, .0016, 44, 5), Q, c) for s in (-1, 1)] + [ubah(ring((0, 0, 0), (0, 1, 0), r * 1.0, .0022, 48, 5), Q, c)] + [ubah(sapu([(np.cos(a) * r * .30, s * .0152, np.sin(a) * r * .30), (np.cos(a) * r * .89, s * .0118, np.sin(a) * r * .89)], lingkaran(.0010, 4), ujung=False), Q, c) for a in np.arange(28) * TAU / 28 for s in (-1, 1)] + [ubah(ring((0, s * .0150, 0), (0, 1, 0), r * .30, .0012, 26, 5), Q, c) for s in (-1, 1)], 2, dn); b_([ubah(bola((.0085, .0050, .0062), (np.cos(a) * r * q, 0, np.sin(a) * r * q), 9, 6), Q, c) for q, m in ((.72, 13), (.42, 7), (.12, 2)) for a in np.arange(m) * TAU / m + q], 2, km)
# 3. diatom perahu: cangkang lonjong berusuk dengan garis tengah
c, r = P(3), R(3); Q = roty(.6) @ rotz(.5) @ rotx(.4); u = np.linspace(0, 1, 23); w = np.sin(np.pi * np.clip(u, .012, .988)) ** .72; L = r * 2.05; b_(ubah(sapu(np.stack([(u - .5) * L, 0 * u, 0 * u], 1), lingkaran(1., 18, (1., .62)), skala=.0225 * w, atas=(0, 0, 1), tajam=70), Q, c), 3, silika); b_([ubah(sapu([((x - .5) * L, .0225 * .62 * np.sin(np.pi * x) ** .72 * s * np.cos(a) * 1.01, .0225 * np.sin(np.pi * x) ** .72 * np.sin(a) * 1.01) for a in np.linspace(.22, 1.30, 5) * q], lingkaran(.00085, 4), ujung=False), Q, c) for x in np.linspace(.07, .93, 27) for s in (-1, 1) for q in (-1, 1)] + [ubah(sapu([((x - .5) * L, .0225 * .62 * np.sin(np.pi * x) ** .72 * s * 1.02, 0) for x in np.linspace(.04, .96, 13)], lingkaran(.0011, 5)), Q, c) for s in (-1, 1)], 3, dn); b_([ubah(sapu([((x - .5) * L, 0, s * .0085 * np.sin(np.pi * x)) for x in np.linspace(.12, .88, 11)], lingkaran(1., 7, (.6, 1.)), skala=.0060 * np.sin(np.pi * np.linspace(.12, .88, 11)) ** .6), Q, c) for s in (-1, 1)] + [ubah(bola((.0085, .0065, .0065), (0, 0, 0), 10, 7), Q, c)], 3, km)
# 4. Chaetoceros: rantai sel tabung dengan duri panjang melengkung
c, r = P(4), R(4); Q = rotz(.9) @ roty(.4)
for k in range(5):
    y = (k - 2) * .0235; b_(ubah(bubut([(0, y + .0098), (.0100, y + .0098), (.0118, y + .0080), (.0118, y - .0080), (.0100, y - .0098), (0, y - .0098)][::-1], 16, tajam=40, elips=(1.25, .85)), Q, c), 4, silika); b_(ubah(bola((.0088, .0058, .0062), (0, y, 0), 10, 7), Q, c), 4, km)
    for s in (-1, 1):
        for q in (-1, 1): b_(ubah(sapu(haluskan_jalur([(s * .0120, y + q * .0088, 0), (s * .026, y + q * .0125 + (k - 2) * .002, s * q * .006), (s * .048, y + q * .0150 + (k - 2) * .008, s * q * .012), (s * .072, y + q * .0150 + (k - 2) * .016, s * q * .016)], 3), lingkaran(1., 4), skala=np.linspace(.0013, .0004, 10)), Q, c), 4, dn)
# 5. Ceratium: dinoflagelata berzirah dengan tiga tanduk, sabuk tengah, cambuk
c, r = P(5), R(5); Q = rotz(-.35) @ roty(-.5); M = Medan().tambah(elips((0, 0, 0), (.0290, .0220, .0200))); M.tambah(rantai([(0, .010, 0), (.001, .034, 0), (.004, .078, 0)], [.0185, .0068, .0022]), .010); M.tambah(rantai([(-.012, -.010, 0), (-.020, -.032, 0), (-.021, -.062, .002)], [.0140, .0068, .0020]), .009); M.tambah(rantai([(.014, -.008, 0), (.028, -.026, 0), (.040, -.046, -.002)], [.0130, .0060, .0020]), .009); Mb = pindah_medan(M, Q, c); jz = dari_medan(M, .0030, 1500); b_(ubah(jz, Q, c), 5, Bahan('zirah', '#c9a55a', .25, 0., tembus=.62, pancar='#241604')); b_([ubah(sapu([(np.cos(a) * .0298, -.001 + .0016 * np.sin(a), np.sin(a) * .0208) for a in np.linspace(0, TAU, 33)[:-1]], lingkaran(.0016, 5), tutup=True), Q, c)] + [ubah(sapu(di_kulit(M, [(x, .003 + .020 * t, z * (1 - .6 * t)) for t in np.linspace(0, 1, 6)]), lingkaran(.0008, 4), ujung=False), Q, c) for x, z in ((-.016, .014), (0, .020), (.016, .014), (-.016, -.014), (0, -.020), (.016, -.014))], 5, dn); b_([ubah(bola((.0060, .0050, .0046), (.014 * np.cos(a) * q, .006 * np.sin(2.2 * a), .009 * np.sin(a) * q), 8, 5), Q, c) for q, m in ((1., 8), (.35, 3)) for a in np.arange(m) * TAU / m], 5, km); b_(ubah(sapu(haluskan_jalur([(0, -.012, .016), (.004, -.034, .024), (-.004, -.056, .026), (.004, -.078, .022)], 4), lingkaran(1., 4), skala=np.linspace(.0010, .0004, 13)), Q, c), 5, dn)
# 6. Scenedesmus: empat sel berjajar dengan duri di ujung
c, r = P(6), R(6); Q = rotz(.3) @ roty(.7)
for k in range(4): x = (k - 1.5) * .0215; L = .0300 if k in (1, 2) else .0275; b_(ubah(sapu([(x + (.0022 if k == 3 else -.0022 if k == 0 else 0) * (4 * q * q), q * L * 2, 0) for q in np.linspace(-.5, .5, 11)], lingkaran(1., 12), skala=.0108 * np.sqrt(np.clip(1 - np.linspace(-.985, .985, 11) ** 4, 0, 1))), Q, c), 6, kaca_); b_(ubah(sapu([(x, q * L * 1.5, 0) for q in np.linspace(-.5, .5, 9)], lingkaran(1., 9), skala=.0078 * np.sqrt(np.clip(1 - np.linspace(-.98, .98, 9) ** 4, 0, 1))), Q, c), 6, hj)
b_([ubah(sapu(haluskan_jalur([(s * .034, q * .024, 0), (s * .044, q * .040, 0), (s * .060, q * .052, .003)], 3), lingkaran(1., 4), skala=np.linspace(.0012, .0003, 7)), Q, c) for s in (-1, 1) for q in (-1, 1)], 6, dn)
# 7. kokolitofor: bola berselimut keping kapur
c, r = P(7), R(7); b_(bola(r * .74, c, 18, 11), 7, hj); [b_(ubah(bubut([(.0040, .0010), (.0062, .0026), (.0140, .0012), (.0158, -.0012), (.0140, -.0014), (.0060, .0004), (.0040, -.0004)], 13, tajam=45, tutup=True, elips=(1., .80)), ke_sumbu(d, (.2, .3, .9)) @ rotx(np.pi / 2), c + d * r * .90), 7, dk) for d in arah_bola(26)]
# 8. Pediastrum: koloni pipih seperti bintang
c, r = P(8), R(8); Q = ke_sumbu((-.4, .5, .75)); sel = [(0, 0, .0092)] + [(.0170 * np.cos(a), .0170 * np.sin(a), .0088) for a in np.arange(5) * TAU / 5] + [(.0345 * np.cos(a), .0345 * np.sin(a), .0090) for a in np.arange(11) * TAU / 11]
for k, (x, y, q) in enumerate(sel):
    a = np.arctan2(y, x)
    if k < 6: pl = np.array([(np.cos(b) * q, np.sin(b) * q) for b in np.arange(6) * TAU / 6 + a])
    else: pl = np.array([(-q * .85, -q * .80), (q * .2, -q * 1.0), (q * 1.75, -q * .62), (q * .75, 0), (q * 1.75, q * .62), (q * .2, q * 1.0), (-q * .85, q * .80)]) @ np.array([[np.cos(a), np.sin(a)], [-np.sin(a), np.cos(a)]])
    pl = np.asarray(poli_bulat(list(pl), q * .22, 2)); b_(ubah(ekstrusi(pl, .0088, .0022, n=1), Q, c + Q @ np.array([x, y, 0])), 8, kaca_); b_(ubah(ekstrusi(pl * .70, .0058, .0016, n=1), Q, c + Q @ np.array([x, y, 0])), 8, hj)
def rakit_():
    for j in h.b.bening: j.kaku(h.r.idx[j.tulang])
    h.jala = h.b.bening
rakit_()
def apung(u, A, B):
    R_, T_ = {}, {}
    for i in range(8): f = 1.9 * i; n = 'sel%d' % (i + 1); T_[n] = np.array([gab(u, (1, A, f), (2, A * .3, f * 2)), gab(u, (1, A * .9, f + 1.4)), gab(u, (1, A, f + 2.6))]); R_[n] = euler((gab(u, (1, B, f + .5)), gab(u, (1, B * 1.6, f + 1.2)), gab(u, (1, B, f + 2.))))
    return R_, T_
h.angin('Diam', 4., lambda t, u: apung(u, .006, .12))
def layang(t, u):
    R_, T_ = apung(u, .022, .28); R_['sel1'] = roty(TAU * u) @ R_['sel1']; R_['sel2'] = R_['sel2'] @ putar(satuan(np.array([.35, .75, .55])), TAU * u); R_['sel7'] = roty(-TAU * u); R_['sel5'] = R_['sel5'] @ putar(satuan(np.array([.35, 1, 0])), TAU * u); return R_, T_
h.angin('Melayang', 4., layang)
def dimakan(t, u): s = float(ss(t / .25) * ss((1. - t) / .4)); return {'sel%d' % (i + 1): roty(.45 * s * np.sin(TAU * 2 * u + i)) for i in range(8)}, {'sel%d' % (i + 1): s * np.array([.05 * np.sin(TAU * 2 * u + i), .02 * np.sin(TAU * 4 * u + 2 * i), .05 * np.sin(TAU * 2 * u + i + 1)]) for i in range(8)}
h.angin('Dimakan', 1., dimakan, False); h.simpan('fitoplankton')
