"""Senjata Crush Bot: bor. Mata bor kerucut berulir dengan gigi karbida di sepanjang ulir, cekam berkepala tiga, motor bersirip dan berbaut. Klip: Diam, Serang."""
import sys; sys.path.insert(0, '..'); sys.path.insert(0, '.')
from tarung import *
A = np.array([0, -.030, .090]); h = Senjata('Senjata Bor', ('mata_bor', 'akar', A)); h.dudukan(); ak = cat_k('aksen', .32, motif=[(lambda P, info: np.maximum(np.abs(((np.arctan2(P[:, 1] - A[1], P[:, 0]) / TAU * 9 + (P[:, 2] - A[2]) / .05) % 1) - .5) * .046 - .0105, np.abs(P[:, 2] - .1080) - .0085), '#141517')], kotor=.5)
# badan motor
pr = [(0, .030), (.044, .030), (.050, .036), (.050, .040)] + sum([[(.0500, z), (.0590, z + .0012), (.0590, z + .0036), (.0500, z + .0048)] for z in np.arange(.041, .062, .0074)], []) + [(.050, .064), (.0640, .0655), (.0655, .068), (.0655, .078), (.0640, .080), (.030, .080)]; pr = [(r, z) for r, z in pr]; h.tambah(bubut(pr, 40, (0, A[1], 0), (0, 0, 1), tajam=30), GELAP(), 'akar', kepadatan=1.); h.tambah([baut((np.cos(a) * .0575, A[1] + np.sin(a) * .0575, .0798), (0, 0, 1), .0042) for a in np.arange(8) * TAU / 8 + .39], BAJA(.22), 'akar', kepadatan=.5)
h.tambah([balok((.030, .020, .034), .004, 1, c=(0, .0245, .047))], ANODA(), 'akar', kepadatan=.6); h.tambah(sapu(haluskan_jalur([(0, .026, .062), (0, .030, .074), (.018, .034, .070), (.030, .036, .050), (.032, .030, .032), (.030, .024, .016)], 5), lingkaran(.0046, 8)), HITAM(), 'akar', kepadatan=.5); h.tambah(balok((.060, .012, .040), .003, 1, c=(0, -.0855, .050)), ANODA(), 'akar', kepadatan=.4)
# cekam
h.tambah([bubut([(.026, -.0060), (.0600, -.0060), (.0640, -.0020), (.0640, .0290), (.0600, .0330), (.0480, .0345)], 40, A, (0, 0, 1), tajam=30)], ak, 'mata_bor', kepadatan=1., bayang=False); h.tambah([silin(A + (0, 0, -.014), A + (0, 0, .004), .0240, bevel=.001, sisi=24)], KROM(), 'mata_bor', kepadatan=.5, bayang=False); h.tambah([silin(A + (np.cos(a) * .0560, np.sin(a) * .0560, .0205), A + (np.cos(a) * .0665, np.sin(a) * .0665, .0205), .0052, bevel=.001, sisi=10) for a in np.arange(3) * TAU / 3], BAJA(.2), 'mata_bor', kepadatan=.5, bayang=False)
# ulir: inti kerucut + sirip heliks
nz, nt = 84, 44; Z0, Z1, PC = .0320, .2900, .0560; Z = np.linspace(0, 1, nz) ** .94; T_ = np.linspace(0, TAU, nt + 1)[:-1]; Rk_ = lambda z: np.interp(z, [Z0, Z0 + .02, Z1 - .012, Z1], [.0585, .0570, .0085, .0016]); V = []
for u in Z:
    z = Z0 + (Z1 - Z0) * u
    for a in T_: f = ((z / PC - a / TAU) % 1.); d = min(f, 1 - f) if f > .5 else f * .62; w = np.exp(-(d / .105) ** 2); r = Rk_(z) * (.60 + .40 * w) + .0012; V.append((np.cos(a) * r, np.sin(a) * r, z))
V = np.array(V); q = (np.arange(nz - 1)[:, None] * nt + np.arange(nt)[None]).ravel(); q2 = (np.arange(nz - 1)[:, None] * nt + (np.arange(nt)[None] + 1) % nt).ravel(); F = np.vstack([np.stack([q, q2, q2 + nt], 1), np.stack([q, q2 + nt, q + nt], 1)]); V = np.vstack([V, [(0, 0, Z1 + .003)]]); e = (nz - 1) * nt; F = np.vstack([F, np.stack([e + np.arange(nt), e + (np.arange(nt) + 1) % nt, np.full(nt, len(V) - 1)], 1)]); N = normal_jala(V, F); s = 1 if (N[:, :2] * V[:, :2]).sum() > 0 else -1; F = F if s > 0 else F[:, ::-1]; N = N * s
lt = logam('#cfd5da', .22, .16)
def cat_u(P, N, px, info): r = lt(P, N, px, info); Q = P - A; rr = np.hypot(Q[:, 0], Q[:, 1]) / np.maximum(Rk_(Q[:, 2]), 1e-4); k = ss((rr - .72) / .20); r['warna'] = np.clip(r['warna'] * (.42 + .58 * k)[:, None], 0, 1); r['kasar'] = np.clip(r['kasar'] + .22 * (1 - k), 0, 1); return r
h.tambah(Jala(V + A, F, N, None), cat_u, 'mata_bor', kepadatan=1.3, bayang=False)
gz = np.linspace(.062, .262, 15); J = []
for z in gz: a = TAU * z / PC; r = Rk_(z) * .985 + .0012; er = np.array([np.cos(a), np.sin(a), 0]); et = np.array([-np.sin(a), np.cos(a), 0]); J.append(ubah(ekstrusi([(-.0045, -.003), (.0045, -.003), (.0020, .0085), (-.0012, .0090)], .0060, .0007, n=1), np.stack([et, er, np.cross(et, er)], 1), A + er * r + (0, 0, z)))
h.tambah(J, logam('#8b939b', .22), 'mata_bor', kepadatan=.7, bayang=False)
h.rakit(1024, 768); MJ = kunci_((0, 0), (.15, .035), (.7, .035), (1., 0)); h.klip2(1., lambda t, u: ({'mata_bor': rotz(TAU * u)}, {}), lambda t, u: ({'mata_bor': rotz(TAU * 5 * u)}, {'mata_bor': np.array([0, 0, MJ(t) * .35])}), True); h.simpan('crushbot_senjata_bor', info=dict(game='Crush Bot'))
