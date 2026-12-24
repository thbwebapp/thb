"""Rumput: rumpun rumput lebat dengan helai pipih berurat sejajar, helai kering, dan bulir bunga, tumbuh di gundukan tanah berkerikil. Klip: Diam, Angin."""
import sys; sys.path.insert(0, '..'); sys.path.insert(0, '.')
from tumbuhan import *
h = Tumbuhan('Rumput'); rg = np.random.default_rng(11); h.tulang('akar', None, (0, 0, 0)); N = 14; pg = []
for i in range(N): a = 2.39996 * i; r = .092 * np.sqrt((i + .5) / N); p = np.array([r * np.cos(a), .012, r * np.sin(a)]); o = np.array([np.cos(a), 0, np.sin(a)]) * (.35 + 2.2 * r); pg.append((p, o)); h.tulang('bilah_%d' % (i + 1), 'akar', p); h.tulang('bilah_%d_ujung' % (i + 1), 'bilah_%d' % (i + 1), p + (o * .16 + (0, .150, 0)))
bh = bahan_helai('daun', 7, .05, .20, .50); bk = Bahan('tangkai', '#ffffff', .7)
for i, (p, o) in enumerate(pg):
    for k in range(7):
        q = p + np.array([rg.normal() * .013, -.006, rg.normal() * .013]); L = rg.uniform(.17, .33) * (1. if k else 1.08); d = satuan(np.array([o[0] * rg.uniform(.5, 1.5) + rg.normal() * .16, 1.25, o[2] * rg.uniform(.5, 1.5) + rg.normal() * .16])); P = lengkung(q, d, L, rg.uniform(.16, .52), 11, 2.2); s = np.cross(d, (0, 1, 0)); s = satuan(s) if np.linalg.norm(s) > .05 else np.array([1., 0, 0]); s = putar(d, rg.uniform(-.6, .6)) @ s; t = np.linspace(0, 1, 11); w = .0042 * rg.uniform(.75, 1.25) * np.interp(t, [0, .15, .5, .85, 1], [.75, 1., .92, .42, .02]); H = helai(P, s, w, 3, .55); kr = rg.uniform() < .10; a, b = (('#8d7a3c', '#c2a95e') if kr else (lin('#3f6b1e') * rg.uniform(.75, 1.15), lin('#86b23a') * rg.uniform(.75, 1.15))); h.daun(H, bh, a, h.bobot_rantai(['bilah_%d' % (i + 1), 'bilah_%d_ujung' % (i + 1)], H[4], [0, .50]), b)
for i in (0, 3, 6, 9, 12):                                          # tangkai bulir
    p, o = pg[i]; d = satuan(o * .55 + np.array([rg.normal() * .1, 1.2, rg.normal() * .1])); L = rg.uniform(.300, .345); P = lengkung(p, d, L, .10, 9, 2.4); nm = ['bilah_%d' % (i + 1), 'bilah_%d_ujung' % (i + 1)]; f = lambda V, p=p, d=d, L=L, nm=nm: h.bobot_rantai(nm, np.clip((V - p) @ d / L, 0, 1), [0, .50]); h.warna_(sapu(P, lingkaran(1., 5), skala=np.linspace(.0014, .0008, 9)), bk, '#8fa04a', f)
    for m in range(22): u = .74 + .26 * m / 21; j = u * 8; k = min(int(j), 7); c = P[k] + (P[k + 1] - P[k]) * (j - k); e = 2.4 * m; dd = satuan(d + .55 * np.array([np.cos(e), 0, np.sin(e)])); h.warna_(sapu([c, c + dd * .0040, c + dd * .0085], lingkaran(1., 5, (1., .7)), skala=[.0006, .0017, .0003]), bk, '#b9a05a', f)
h.tanah(.198, .198, .020, '#59432a', 12, 5); h.rakit(512, 512, ukuran_orm=256)
def tiup(t, u, A, k1, mr):
    R = {}
    for i, (p, o) in enumerate(pg): f = 2.1 * i; x = p[0] * 9 + p[2] * 4; a = mr + gab(u, (1, A, -x), (k1, A * .5, f)); b = gab(u, (1, A * .35, f), (2, A * .3, f + 1)); R['bilah_%d' % (i + 1)] = euler((b, 0, -a * .55)); R['bilah_%d_ujung' % (i + 1)] = euler((b * 1.2 + gab(u, (k1 + 1, A * .3, f)), 0, -a * .9 - gab(u, (k1 + 1, A * .35, f * 1.3))))
    return R, {}
h.angin('Diam', 3., lambda t, u: tiup(t, u, .045, 2, 0.)); h.angin('Angin', 1.2, lambda t, u: tiup(t, u, .17, 2, .20)); h.simpan('rumput')
