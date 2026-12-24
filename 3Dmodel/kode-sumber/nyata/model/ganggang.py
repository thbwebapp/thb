"""Ganggang: ganggang hijau kolam (karofita) dengan sumbu beruas, lingkaran cabang halus di tiap buku, dan gelembung oksigen, tumbuh dari dasar lumpur berbatu. Klip: Diam, Gelombang, Dimakan."""
import sys; sys.path.insert(0, '..'); sys.path.insert(0, '.')
from tumbuhan import *
h = Tumbuhan('Ganggang'); rg = np.random.default_rng(4); h.tulang('akar', None, (0, 0, 0)); N = 9; HL = []
for i in range(N):
    a = 2.39996 * i; r = .085 * np.sqrt((i + .3) / N); p = np.array([r * np.cos(a), .012, r * np.sin(a)]); L = rg.uniform(.27, .43) * (1.0 if i else 1.02); o = np.array([np.cos(a), 0, np.sin(a)]) * r * 2.4; t = np.linspace(0, 1, 25); P = p + np.stack([o[0] * t ** 1.4 * L + .016 * np.sin(t * 5 + i) * t, L * t, o[2] * t ** 1.4 * L + .016 * np.cos(t * 4.4 + 2 * i) * t], 1); nm = ['helai%d_%s' % (i + 1, q) for q in ('bawah', 'tengah', 'ujung')]
    for k, (n, e) in enumerate(zip(nm, (0, 8, 16))): h.tulang(n, 'akar' if k == 0 else nm[k - 1], P[e])
    HL.append((P, L, nm))
bg = Bahan('ganggang', '#ffffff', .42)
for i, (P, L, nm) in enumerate(HL):
    po = cKDTree(P); wf = lambda V, po=po, nm=nm: h.bobot_rantai(nm, po.query(V)[1] / 24., [0, 1 / 3, 2 / 3]); t = np.linspace(0, 1, 25); T = satuan_baris(np.gradient(P, axis=0)); nb = int(L / .0265); us = (np.arange(nb) + .8) / (nb + .3); r = .0030 * (1 - .55 * t); j = sapu(P, lingkaran(1., 6), skala=r); g = rg.uniform(.85, 1.15); h.warna_(j, bg, lin('#4c7d2a') * g, wf(j.V), lin('#9ccb4a') * g, po.query(j.V)[1] / 24.)
    for b, u in enumerate(us):
        k = min(int(u * 24), 23); c = lerp(P[k], P[k + 1], u * 24 - k); d = T[k]; s = satuan(np.cross(d, (.3, .1, 1.))); q = np.cross(d, s); m = 8 if u < .9 else 6; Lc = .047 * (1 - .62 * u ** 1.4) * rg.uniform(.88, 1.1); W = wf(c[None]); h.warna_(bola((.0040 * (1 - .4 * u),) * 3, c, 8, 5), bg, lin('#6c9a34') * g, np.repeat(W, 200, 0)[:len(bola((.0040,) * 3, c, 8, 5).V)])
        for e in range(m): a = TAU * e / m + b * .5; o = s * np.cos(a) + q * np.sin(a); x = np.array([0, .30, .65, 1.]); up = .30 + .75 * u; PC = c + o * (Lc * np.sin(x * 1.25) / .95)[:, None] + d * (Lc * (up * x ** 1.5 - .06 * x))[:, None]; jj = sapu(PC, lingkaran(1., 4), skala=np.array([.0015, .0014, .0011, .0003]) * (1 - .25 * u), ujung=False); f = np.linalg.norm(jj.V - c, axis=1) / Lc; h.warna_(jj, bg, lin('#5c9330') * g, np.repeat(W, len(jj.V), 0), lin('#c0df6e') * g, np.clip(f, 0, 1))
gl = Bahan('gelembung', '#e6fbff', .05, 0., tembus=.35)
for k in range(12): i = k % N; P, L, nm = HL[i]; e = int(rg.integers(6, 23)); c = P[e] + rg.normal(size=3) * (.012, .004, .012); jb = bola(rg.uniform(.0022, .0042), c, 8, 6); jb.tulang = nm[min(e // 8, 2)]; jb.bahan = gl; h.b.bening.append(Jala(jb.V, jb.F, jb.N, gl)); h.b.bening[-1].tulang = jb.tulang
h.tanah(.165, .165, .020, '#4d4630', 14, 12, basah=.9, lumut='#5a6b2c'); h.rakit(512, 512, ukuran_orm=256)
def ombak(u, A, k1=1):
    R = {}
    for i, (P, L, nm) in enumerate(HL):
        f = P[0][0] * 9 + P[0][2] * 6 + .5 * i
        for k, n in enumerate(nm): a = A * (.55 + .45 * k); R[n] = euler((gab(u, (k1, a * .6, f - k * .8), (2 * k1, a * .25, f * 2 - k)), 0, gab(u, (k1, a, f + 1.2 - k * .8), (k1 + 1, a * .25, f - k))))
    return R, {}
h.angin('Diam', 3., lambda t, u: ombak(u, .055)); h.angin('Gelombang', 3., lambda t, u: ombak(u, .20))
def dimakan(t, u):
    s = float(ss(t / .3) * ss((1.2 - t) / .4)); R = {}
    for i, (P, L, nm) in enumerate(HL): R[nm[0]] = rotx(.06 * s * np.sin(TAU * 3 * u + i + 2)); R[nm[1]] = rotz(.33 * s * np.sin(TAU * 3 * u + i)); R[nm[2]] = rotx(.42 * s * np.sin(TAU * 3 * u + i + 1))
    return R, {}
h.angin('Dimakan', 1.2, dimakan, False); h.simpan('ganggang')
