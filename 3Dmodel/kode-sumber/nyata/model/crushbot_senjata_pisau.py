"""Senjata Crush Bot: pisau samping. Dua bilah lebar bermata asah dengan alur dan baut, terentang ke kiri dan kanan, digerakkan gir di tiang berbusing. Klip: Diam, Serang."""
import sys; sys.path.insert(0, '..'); sys.path.insert(0, '.')
from tarung import *
J = np.array([.130, .120, .030]); h = Senjata('Senjata Pisau Samping', ('pisau_kanan', 'akar', J * (-1, 1, 1)), ('pisau_kiri', 'akar', J)); h.dudukan(.30); ak = cat_k('aksen', .34, kotor=.5)
M = Medan().tambah(kotak((0, .046, .034), (.316, .030, .052), .007)); [M.tambah(kapsul((sg * .130, .046, .032), (sg * .130, .088, .030), .024, .021), .012) for sg in (-1, 1)]; [M.kurang(kotak((sg * .064, .058, .034), (.070, .018, .030), .004), .003) for sg in (-1, 1)]; M.tambah(kotak((0, .064, .034), (.040, .026, .044), .005), .004); h.sdf(M, .0052, 1900, ANODA(), 'akar', kepadatan=.9)
h.keras([bubut([(.0100, -.0300), (.0270, -.0290), (.0290, -.0260), (.0290, -.0215), (.0240, -.0195), (.0100, -.0195)], 32, J, tajam=32)], KUNINGAN(), 'akar', .7, True); h.keras([silin(J - (0, .034, 0), J + (0, .036, 0), .0095, bevel=.0012, sisi=16)], BAJA(.22), 'akar', .5, True)
# bilah: penampang menipis ke mata potong
u = satuan(np.array([.9, 0, -.44])); w = np.array([-u[2], 0, u[0]]); w = w if w[2] > 0 else -w; Q = np.stack([u, [0, 1, 0], np.cross(u, [0, 1, 0])], 1)
MT = PchipInterpolator([.030, .070, .14, .22, .30, .352, .372], [.030, .0415, .0440, .0420, .0330, .0140, -.0060]); PG = PchipInterpolator([.030, .070, .14, .22, .30, .352, .372], [-.030, -.0300, -.0290, -.0270, -.0230, -.0150, -.0060])
nx, ny = 56, 15; V = []; X = np.linspace(.034, .3715, nx)
for sisi in (1, -1):
    for x in X:
        a, b = float(PG(x)), float(MT(x))
        for k in range(ny): f = k / (ny - 1); z = a + (b - a) * f; t = min(.0052, (b - z) * .42 + .0002, (z - a) * 1.6 + .0012); t -= .0017 * np.exp(-((z - a - .012) / .0040) ** 2) * ss((x - .075) / .01) * ss((.30 - x) / .02); V.append((x, sisi * t, z))
V = np.array(V); q = (np.arange(nx - 1)[:, None] * ny + np.arange(ny - 1)[None]).ravel(); F1 = np.vstack([np.stack([q, q + 1, q + ny + 1], 1), np.stack([q, q + ny + 1, q + ny], 1)]); Wm = np.stack([u, [0, 1., 0], w], 1); bj = logam('#d5dbe0', .20, .20); m = nx * ny; JB = []
for s_, off in ((1, 0), (-1, m)):
    v = V[off:off + m] @ Wm.T + J; N = normal_jala(v, F1); sg = 1 if N[:, 1].mean() * s_ > 0 else -1; JB.append(Jala(v, F1 if sg > 0 else F1[:, ::-1], N * sg, None))
def pinggir(k):
    i = np.arange(nx) * ny + k; a, b = V[i] @ Wm.T + J, V[i + m] @ Wm.T + J; v = np.vstack([a, b]); j = np.arange(nx - 1); f = np.vstack([np.stack([j, j + 1, j + nx + 1], 1), np.stack([j, j + nx + 1, j + nx], 1)]); N = normal_jala(v, f); d = (w if k else -w); sg = 1 if (N @ d).mean() > 0 else -1; return Jala(v, f if sg > 0 else f[:, ::-1], N * sg, None)
JB += [pinggir(0), pinggir(ny - 1)]; h.keras(JB, bj, 'pisau_%s', 1.4, True, None, False)
# pangkal: penjepit dan baut
pk = poli_bulat([(-.026, -.026), (-.026, .026), (.030, .036), (.118, .0300), (.128, .012), (.118, -.020), (.030, -.0275)], .014); [h.keras(ubah(ubah(ekstrusi(pk * (1, -1), .0052, .0010, lubang=[lingkaran(.0100, 16)], n=1), R_XZ), Wm @ np.diag([1., 1, 1]), J + (0, s_ * .0082, 0)), ak, 'pisau_%s', .9, True, None, False) for s_ in (1, -1)]
h.keras([silin(J - (0, .0190, 0), J + (0, .0190, 0), .0185, bevel=.0015, sisi=26)], ANODA(), 'pisau_%s', .6, True, None, False); h.keras([baut(J + u * a + w * b + (0, s_ * .0104, 0), (0, s_, 0), .0062) for a, b in ((.052, .016), (.052, -.012), (.092, .014), (.092, -.010)) for s_ in (1, -1)] + [baut(J + (0, .0185, 0), (0, 1, 0), .0135)], BAJA(.22), 'pisau_%s', .5, True, None, False)
h.rakit(1024, 768); AN = kunci_((0, 0), (.08, .55), (.5, .55), (.65, 0), (.7, 0)); ps = lambda a: ({'pisau_kanan': roty(a), 'pisau_kiri': roty(-a)}, {}); h.klip2(.7, lambda t, u: ps(.03 * np.sin(TAU * u)), lambda t, u: ps(AN(t))); h.simpan('crushbot_senjata_pisau', info=dict(game='Crush Bot'))
