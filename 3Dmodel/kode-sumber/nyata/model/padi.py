"""Padi: serumpun padi matang dengan tujuh anakan berbuku, daun pita berurat, malai merunduk berisi ratusan bulir berbulu, di petak lumpur sawah berair. Klip: Diam, Angin, Dimakan."""
import sys; sys.path.insert(0, '..'); sys.path.insert(0, '.')
from tumbuhan import *
h = Tumbuhan('Padi'); rg = np.random.default_rng(5); h.tulang('akar', None, (0, 0, 0)); N = 7; TN = []
for i in range(N): a = TAU * i / 6 + .3 if i else 0.; r = .030 if i else 0.; p = np.array([r * np.cos(a), .010, r * np.sin(a)]); o = np.array([np.cos(a), 0, np.sin(a)]) * (.30 if i else .04) + rg.normal(size=3) * (.04, 0, .04); d = satuan(o + (0, 1., 0)); L = rg.uniform(.42, .49); TN.append((p, d, L, o)); h.tulang('tunas%d_bawah' % (i + 1), 'akar', p); h.tulang('tunas%d_atas' % (i + 1), 'tunas%d_bawah' % (i + 1), p + d * L * .52)
bd = bahan_helai('daun', 9, .06, .24, .55); bt = Bahan('batang', '#ffffff', .6); bb = Bahan('bulir', '#ffffff', .55)
def bulir(c, d, r, L):
    """Sebutir gabah lonjong bersudut lima."""
    d = satuan(d); s = np.array([0, .30, .74, 1.]); return sapu(c + d * (s * L)[:, None], lingkaran(1., 5, (1., .74)), skala=r * np.array([.40, 1., .84, .08]), ujung=False)
for i, (p, d, L, o) in enumerate(TN):
    nm = ['tunas%d_bawah' % (i + 1), 'tunas%d_atas' % (i + 1)]; f = lambda V, p=p, d=d, L=L, nm=nm: h.bobot_rantai(nm, np.clip((V - p) @ d / L, 0, 1), [0, .52]); P = np.array([p + d * L * t + np.array([0, 0, 0]) for t in np.linspace(0, 1, 17)]); bk = np.linspace(0, 1, 17); sk = .0046 * (1 - .45 * bk) * (1 + .28 * np.exp(-(((bk * 4) % 1 - .5) / .10) ** 2)); h.warna_(sapu(P, lingkaran(1., 8), skala=sk), bt, '#8a9a3f', None if 0 else f(sapu(P, lingkaran(1., 8), skala=sk).V), '#b8b050', np.clip((sapu(P, lingkaran(1., 8), skala=sk).V - p) @ d / L, 0, 1))
    for k in range(6):                                              # daun pita dengan pelepah
        t0 = .08 + .165 * k; c = p + d * L * t0; a = 2.4 * k + i * 1.1; q = np.array([np.cos(a), 0, np.sin(a)]); dd = satuan(d * 1.3 + q * rg.uniform(.35, .62) + satuan(o + (1e-3, 0, 0)) * .15); Lk = rg.uniform(.20, .33) * (1 - .06 * k); PP = lengkung(c, dd, Lk, rg.uniform(.38, .95), 13, 2.0); s = satuan(np.cross(dd, (0, 1, 0))); t = np.linspace(0, 1, 13); w = .0068 * rg.uniform(.85, 1.15) * np.interp(t, [0, .10, .45, .85, 1], [.24, .90, 1., .42, .02]); H = helai(PP, s, w, 5, .34); W = h.bobot_rantai(nm, np.clip(t0 + H[4] * .35, 0, 1), [0, .52]); kn = rg.uniform(); h.daun(H, bd, lin('#5d7c26') * rg.uniform(.85, 1.15), W, lin('#a3a53c' if kn < .6 else '#c9b25a') * rg.uniform(.9, 1.1))
    # malai merunduk
    e = p + d * L; q = satuan(np.array([o[0], 0, o[2]]) + rg.normal(size=3) * (.05, 0, .05) + (1e-3, 0, 0)); Lm = rg.uniform(.185, .215); t = np.linspace(0, 1, 19); PM = np.array([e + d * Lm * .55 * np.sin(x * 1.75) + q * Lm * .62 * x ** 1.15 - np.array([0, 1., 0]) * Lm * 1.00 * x ** 2.3 for x in t]); h.warna_(sapu(PM, lingkaran(1., 5), skala=np.linspace(.0022, .0007, 19)), bt, '#a89a48', nm[1]); TM = satuan_baris(np.gradient(PM, axis=0))
    for c in range(13):
        u = .16 + .80 * c / 12; j = u * 18; k = min(int(j), 17); b0 = lerp(PM[k], PM[k + 1], j - k); tg = TM[k]; a = 2.39996 * c + i; n1 = satuan(np.cross(tg, (.2, .1, 1))); n2 = np.cross(tg, n1); od = n1 * np.cos(a) + n2 * np.sin(a); Lc = .066 * (1 - .55 * u); PC = lengkung(b0, satuan(tg * 1.4 + od * .62), Lc, .55, 6, 1.6); h.warna_(sapu(PC, lingkaran(1., 4), skala=np.linspace(.0008, .0004, 6), ujung=False), bt, '#a89a48', nm[1]); TC = satuan_baris(np.gradient(PC, axis=0)); m = max(4, int(Lc / .0058))
        for z in range(m): v = (z + .6) / m; j = v * 5; k = min(int(j), 4); g = lerp(PC[k], PC[k + 1], j - k); b = 2.2 * z; m1 = satuan(np.cross(TC[k], (.3, 1, .2))); m2 = np.cross(TC[k], m1); h.warna_(bulir(g, TC[k] + (m1 * np.cos(b) + m2 * np.sin(b)) * .42, .0021, .0092), bb, lin('#d9a93a') * rg.uniform(.78, 1.18) * (1, rg.uniform(.92, 1.06), rg.uniform(.7, 1.2)), nm[1])
# petak lumpur berair
h.tanah(.150, .150, .016, '#4a3823', 6, 9, basah=1.); air_ = bubut([(0, .0085), (.139, .0085)][::-1], 40); h.kaca(air_, 'akar', '#5f7a72', .38, .06, dua_sisi=False, nama='air'); h.rakit(512, 512, ukuran_orm=256)
def tiup(t, u, A, mr, k1=2):
    R = {}
    for i, (p, d, L, o) in enumerate(TN): f = 1.7 * i; x = p[0] * 30 + p[2] * 12; a = mr + gab(u, (1, A, -x), (k1, A * .4, f)); b = gab(u, (1, A * .4, f), (2, A * .25, f + 1)); R['tunas%d_bawah' % (i + 1)] = euler((b * .6, 0, -a * .55)); R['tunas%d_atas' % (i + 1)] = euler((b + gab(u, (k1 + 1, A * .22, f)), 0, -a - gab(u, (k1 + 1, A * .3, f * 1.3))))
    return R, {}
h.angin('Diam', 3., lambda t, u: tiup(t, u, .030, 0.)); h.angin('Angin', 3., lambda t, u: tiup(t, u, .115, .10))
def dimakan(t, u):
    s = float(ss(t / .3) * ss((1.2 - t) / .4)); R, T = {}, {}
    for i in range(N): R['tunas%d_atas' % (i + 1)] = euler((.42 * s * np.sin(TAU * 4 * u + i), 0, .20 * s * np.sin(TAU * 4 * u + i + 1))); R['tunas%d_bawah' % (i + 1)] = euler((.07 * s * np.sin(TAU * 4 * u + i + .5), 0, .15 * s * np.sin(TAU * 5 * u + i)))
    return R, T
h.angin('Dimakan', 1.2, dimakan, False); h.simpan('padi')
