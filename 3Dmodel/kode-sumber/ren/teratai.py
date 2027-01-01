# teratai.py - gerak mandiri ransel teratai Ren: kelopak bernapas dan mekar, roda gigi berputar. Dipisah supaya bisa disimpan bersama kerangka.
import math, numpy as np
from dasar import sst, A, nrm
from scipy.interpolate import PchipInterpolator as _P
TAU, sin, cos = math.tau, math.sin, math.cos; _LB = _P([0, .12, .38, .62, .82, .94, 1], [.44, .76, 1.0, .88, .50, .18, .012])          # setengah lebar kelopak dari pangkal ke ujung
NL_, ND_ = 8, 6; MEKAR = ("Kelopak_Terbang", "Teratai_Raksasa"); PUTARAN = {"Kelopak_Terbang": 5, "Teratai_Raksasa": 7}
def buka(i, lapis, klip_, t, lama):
    """derajat tambahan kelopak ke-i: bernapas saat diam, mekar saat jurus; kelopak yang mengarah ke kepala membuka lebih sedikit"""
    az = math.tau * i / (NL_ if lapis == 0 else ND_) + (0 if lapis == 0 else .5); k = (1 - .78 * max(0, math.cos(az))) * (1 if lapis == 0 else .72); u = t / max(lama, 1e-6)
    if klip_ in MEKAR: q = float(sst(t, .12 + .03 * i, .55 + .03 * i)) * (1 - float(sst(t, lama - .75, lama - .15))); return 40 * k * q + 2.5 * k * q * math.sin(9 * t + i)
    if klip_ == "Lari": return 3 * k * math.sin(math.tau * 2 * u + i)
    if klip_ in ("Lompat", "Tendang", "Pukul"): return -6 * k * math.sin(math.pi * u) ** 2
    return 5 * k * (.5 - .5 * math.cos(math.tau * u)) if klip_ in ("Diam", "Bicara", "Siaga", "Melambai") else 0
def putar_roda(klip_, t, lama): return 360 * PUTARAN.get(klip_, max(1, round(lama / 4))) * t / lama
def kelopak_(pj, lb, tebal=.0052, lk=.24):
    """sehelai kelopak kuningan: pangkal di titik nol, ujung ke +Y, muka luar ke +Z; melengkung menutup"""
    def f(u, v):
        w = lb * float(_LB(v)) * (1 if v < .999 else .02); z = pj * lk * (sin(math.pi * v * .92) * .55) - pj * .05 * v ** 3; c = (1 - u * u) * w * .36; return A(u * w, pj * v, z + c - w * .30), nrm(A(u * .85, .25 * (v - .4), 1))
    return f
def gigi(r, n, h=.008, d=.0055, lubang=.35):
    """roda gigi pada bidang XY lokal, sumbu +Z: (V, T, uv)"""
    Q = []
    for i in range(n):
        for a, k in ((-.30, 0), (-.17, 1), (.17, 1), (.30, 0)): t = TAU * (i + a) / n; Q.append((r * (1 + h / r * k) * cos(t), r * (1 + h / r * k) * sin(t)))
    m = len(Q); I = [(x * lubang, y * lubang) for x, y in [(r * cos(TAU * k / m), r * sin(TAU * k / m)) for k in range(m)]]; V = [(x, y, z) for z in (d, -d) for L_ in (Q, I) for x, y in L_]; V = np.array(V, float); T = []
    for i in range(m): k = (i + 1) % m; T += [(i, k, m + i), (k, m + k, m + i), (2 * m + i, 3 * m + i, 2 * m + k), (2 * m + k, 3 * m + i, 3 * m + k), (i, 2 * m + i, k), (k, 2 * m + i, 2 * m + k), (m + i, m + k, 3 * m + i), (m + k, 3 * m + k, 3 * m + i)]
    return V, np.array(T), np.zeros((len(V), 2))
def kelopak_mesin(pj, lb, w=("#b98a3c", "#f2cf78", "#2c8f80", "#86e6c6"), tebal=.012, garis=.0060, nu=15, nv=21, tutup=.30):
    """kelopak kuningan berbingkai dengan lajur enamel, untuk efek padat: pangkal di titik nol, ujung ke +Y, muka luar ke +Z"""
    from burung import padatkan, lin
    f = kelopak_(pj, lb, lk=tutup); K = [f(u, v) for v in np.linspace(0, 1, nv) for u in np.linspace(-1, 1, nu)]; P, N = np.array([k[0] for k in K]), np.array([k[1] for k in K]); u = np.tile(np.linspace(-1, 1, nu), nv); v = np.repeat(np.linspace(0, 1, nv), nu); T = np.array([t for i in range(nv - 1) for j in range(nu - 1) for a in [i * nu + j] for t in ((a, a + 1, a + nu), (a + 1, a + nu + 1, a + nu))]); c0, c1, c2, c3 = (lin(x) for x in w)
    br = c0 * (1 - .45 * v[:, None]) + c1 * .45 * v[:, None]; en = c2 * (1 - v[:, None]) + c3 * v[:, None]; bt = np.minimum((1 - np.abs(u)) * 1.0, (1 - v) * 2.2); m = np.clip((bt - .16) / .07, 0, 1) * np.clip((v - .12) / .05, 0, 1); rs = (np.abs(u) < .05)[:, None]; c = br * (1 - m[:, None]) + np.where(rs, br * 1.1, en) * m[:, None]; gl = np.exp(-((bt - .17) / .035) ** 2) * (v > .1); c = c * (1 - .55 * gl[:, None]); m0 = T.copy()
    n_ = len(P); nn = np.cross(P[T[:, 1]] - P[T[:, 0]], P[T[:, 2]] - P[T[:, 0]]); T = T if (nn * N[T[:, 0]]).sum() > 0 else T[:, ::-1]; ed = [i for i in range(nu)] + [i * nu + nu - 1 for i in range(1, nv)] + [(nv - 1) * nu + i for i in range(nu - 2, -1, -1)] + [i * nu for i in range(nv - 2, 0, -1)]; V = np.concatenate([P + N * tebal / 2, P - N * tebal / 2]); S = [t for a, b in zip(ed, ed[1:] + ed[:1]) for t in ((a, b, a + n_), (b, b + n_, a + n_))]; S = np.array(S); q = np.cross(V[S[:, 1]] - V[S[:, 0]], V[S[:, 2]] - V[S[:, 0]]); S = S if (q * (V[S[:, 0]] - P.mean(0))).sum() > 0 else S[:, ::-1]
    return padatkan([(V, np.concatenate([T, T[:, ::-1] + n_, S]), np.concatenate([c, c * .92]))], garis, "#2a1a10", kuat_=.34)
