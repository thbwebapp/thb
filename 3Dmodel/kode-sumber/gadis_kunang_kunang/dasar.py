# dasar.py - alat bantu: kerangka, jaring parametrik (helai rambut, pita, tabung), bobot tulang
import sys, glob, os, math
import numpy as np
S = os.path.dirname(glob.glob('/root/.claude/skills/synced/*/model-3d-rig/SKILL.md')[0]) + '/scripts'
sys.path.insert(0, S)
from halus3d import (A, rx, ry, rz, rot, M4, E, arah, Bentuk, smin, bola, elips, kapsul, kotak, silinder, torus, bubut, pelat, tabung, lengkung, halus2, Permukaan, _poli2, kuat, linear, _jarang, inv, TAU)

PX = 0.0022624
def sst(x, a=0.0, b=1.0):
    t = np.clip((np.asarray(x, float) - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
def interp(x, xs, ys):
    """interpolasi halus (monotone) untuk profil"""
    from scipy.interpolate import PchipInterpolator
    xs, ys = np.asarray(xs, float), np.asarray(ys, float); o = np.argsort(xs); xs, ys = xs[o], ys[o]
    return PchipInterpolator(xs, ys, extrapolate=False)(np.clip(x, xs[0], xs[-1]))

# ------------------------------------------------------------------ kerangka
SP = 38; H = 1.50; L = .70; YL = .385; YA = .085; LP = .082
SISI = (("kanan", -1), ("kiri", 1))
TL, INDUK, POS = [], {}, {}
def tulang(n, induk, p): TL.append(n); INDUK[n] = induk; POS[n] = A(*p); return n
tulang("akar", None, (0, 0, 0)); tulang("pinggul", "akar", (0, .72, 0)); tulang("badan", "pinggul", (0, .86, 0)); tulang("kepala", "badan", (0, 1.175, -.008))
LA, LB = .205, .185; SENDI = {}; ARAH = {}; NORM = {}
for n, sd in SISI:
    d = A(sd * math.sin(math.radians(SP)), -math.cos(math.radians(SP)), 0); ARAH[n] = d; NORM[n] = A(sd * math.cos(math.radians(SP)), math.sin(math.radians(SP)), 0)   # NORM = sisi atas/luar lengan
    b1 = A(sd * .116, 1.112, 0); b2 = b1 + d * LA; b3 = b2 + d * LB; SENDI[n] = (b1, b2, b3)
    tulang(f"bahu_{n}", "badan", (sd * .042, 1.128, 0)); tulang(f"lengan_atas_{n}", f"bahu_{n}", b1); tulang(f"lengan_bawah_{n}", f"lengan_atas_{n}", b2); tulang(f"tangan_{n}", f"lengan_bawah_{n}", b3)
for n, sd in SISI: tulang(f"paha_{n}", "pinggul", (sd * LP, L, 0)); tulang(f"betis_{n}", f"paha_{n}", (sd * LP, YL, .004)); tulang(f"kaki_{n}", f"betis_{n}", (sd * LP, YA, -.004))
TG = .118                                                    # panjang tangan
JARI = {}
for n, sd in SISI:
    b3, d = SENDI[n][2], ARAH[n]; pn = -NORM[n]                # pn = arah telapak (menghadap badan)
    k = b3 + d * TG * .50
    JARI[n] = dict(pangkal=b3 + d * TG * .49, buku=b3 + d * TG * .70, ibu=b3 + d * TG * .14 + A(0, 0, TG * .20) + pn * .004, pn=pn, d=d)
    for g, z in (("telunjuk", .013), ("manis", -.013)):
        tulang(f"{g}1_{n}", f"tangan_{n}", JARI[n]["pangkal"] + A(0, 0, z)); tulang(f"{g}2_{n}", f"{g}1_{n}", JARI[n]["buku"] + A(0, 0, z))
    tulang(f"ibu_jari_{n}", f"tangan_{n}", JARI[n]["ibu"])
tulang("rahang", "kepala", (0, 1.272, -.004))
for n, sd in SISI: tulang(f"rambut_{n}", "kepala", (sd * .088, 1.300, .045)); 
for n, sd in SISI: tulang(f"rambut_blk_{n}", "kepala", (sd * .072, 1.320, -.075))
tulang("jepit", "kepala", (.138, 1.386, -.070))
for n, sd in SISI: tulang(f"lengan_baju_{n}", f"lengan_bawah_{n}", SENDI[n][1] + ARAH[n] * .06 - NORM[n] * .03)
for n, sd in SISI: tulang(f"kain_depan_{n}", "pinggul", (sd * LP, L, .02))
for n, sd in SISI: tulang(f"kain_belakang_{n}", "pinggul", (sd * LP, L, -.03))
tulang("rumbai", "pinggul", (.077, .893, .125))
for n, sd in SISI: tulang(f"pita_{n}", "badan", (sd * .035, .925, -.165))
tulang("lentera_1", "badan", (.088, .960, -.222)); tulang("lentera_2", "lentera_1", (.088, .765, -.232))
IX = {n: i for i, n in enumerate(TL)}; NB = len(TL)

# ------------------------------------------------------------------ bobot
def bobot(n, **w):
    W = np.zeros((n, NB)); 
    for k, v in w.items(): W[:, IX[k]] = v
    return W
def satu(n, t): W = np.zeros((n, NB)); W[:, IX[t]] = 1; return W
def campur(Wa, Wb, t): t = np.asarray(t)[:, None]; return Wa * (1 - t) + Wb * t
def w_batang(V, a=.845, b=.90):
    """pinggul -> badan menurut tinggi"""
    return campur(satu(len(V), "pinggul"), satu(len(V), "badan"), sst(V[:, 1], a, b))
def w_leher(V): return campur(satu(len(V), "badan"), satu(len(V), "kepala"), sst(V[:, 1], 1.135, 1.195))
def w_lengan(V, sd, dalam=None, l0=(-.045, .055), siku=.034, prg=.014):
    """badan/bahu -> lengan atas -> lengan bawah -> tangan menurut jarak sepanjang lengan"""
    n = "kanan" if sd < 0 else "kiri"; b1 = SENDI[n][0]; s = (V - b1) @ ARAH[n]; N = len(V)
    base = campur(satu(N, "badan"), satu(N, f"bahu_{n}"), sst(sd * V[:, 0], .035, .11) * sst(V[:, 1], 1.02, 1.12) * .8) if dalam is None else dalam
    W = campur(base, satu(N, f"lengan_atas_{n}"), sst(s, *l0)); W = campur(W, satu(N, f"lengan_bawah_{n}"), sst(s, LA - siku, LA + siku)); return campur(W, satu(N, f"tangan_{n}"), sst(s, LA + LB - prg, LA + LB + prg))
def w_kain(V, y0=.755, y1=.60, kuat_=.97, pangkat=.75):
    """bagian bawah baju: empat tulang kain (depan/belakang x kanan/kiri)"""
    N = len(V); u = np.clip((y0 - V[:, 1]) / (y0 - y1), 0, 1); u = kuat_ * sst(u) ** pangkat; k = sst(V[:, 0], -.085, .085); dp = sst(V[:, 2], -.10, .085)
    W = bobot(N, kain_depan_kiri=k * dp, kain_depan_kanan=(1 - k) * dp, kain_belakang_kiri=k * (1 - dp), kain_belakang_kanan=(1 - k) * (1 - dp)); return campur(w_batang(V), W, u)
def w_rambut(V, y0=1.345, y1=1.215):
    N = len(V); u = sst(-V[:, 1], -y0, -y1) ** 1.15; k = sst(V[:, 0], -.05, .05); dp = sst(V[:, 2], -.035, .035)
    W = bobot(N, rambut_kiri=k * dp, rambut_kanan=(1 - k) * dp, rambut_blk_kiri=k * (1 - dp), rambut_blk_kanan=(1 - k) * (1 - dp)); return campur(satu(N, "kepala"), W, u)
def rapikan(W, T, n=4, k=.5):
    import scipy.sparse as sp
    N = len(W); E_ = np.concatenate([T[:, [0, 1]], T[:, [1, 2]], T[:, [2, 0]]]); G = sp.coo_matrix((np.ones(2 * len(E_)), (np.r_[E_[:, 0], E_[:, 1]], np.r_[E_[:, 1], E_[:, 0]])), shape=(N, N)).tocsr(); G.data[:] = 1; dg = np.asarray(G.sum(1)).ravel(); G = sp.diags(1 / np.maximum(dg, 1)) @ G
    for _ in range(n): W = (1 - k) * W + k * (G @ W)
    return W

# ------------------------------------------------------------------ jaring
def las(V, eps=1e-5):
    q = np.round(V / eps).astype(np.int64); _, i, b = np.unique(q, axis=0, return_index=True, return_inverse=True); return i, b.ravel()
def normal_halus(V, T, sudut=180):
    """normal per titik (dilas menurut posisi). sudut < 180: tepi tajam dipisah. Hasil V, T, N, asal"""
    i, b = las(V); F = np.cross(V[T[:, 1]] - V[T[:, 0]], V[T[:, 2]] - V[T[:, 0]]); fn = F / np.maximum(np.linalg.norm(F, axis=1, keepdims=True), 1e-20)
    if sudut >= 180:
        N = np.zeros((len(i), 3)); [np.add.at(N, b[T[:, k]], F) for k in range(3)]; N = N[b]; N /= np.maximum(np.linalg.norm(N, axis=1, keepdims=True), 1e-20); return V, T, N, np.arange(len(V))
    from collections import defaultdict
    D = defaultdict(list); c = math.cos(math.radians(sudut))
    for t in range(len(T)):
        for k in range(3): D[b[T[t, k]]].append(t)
    NC = np.zeros((len(T), 3, 3))
    for t in range(len(T)):
        for k in range(3): q = D[b[T[t, k]]]; m = [j for j in q if fn[j] @ fn[t] > c] or [t]; v = F[m].sum(0); NC[t, k] = v / max(np.linalg.norm(v), 1e-20)
    K = np.concatenate([T.reshape(-1, 1).astype(float), np.round(NC.reshape(-1, 3), 3)], 1); _, u, r = np.unique(K, axis=0, return_index=True, return_inverse=True); as_ = T.reshape(-1)[u]; return V[as_], r.reshape(-1, 3), NC.reshape(-1, 3)[u], as_
def kisi(nu, nv, tutup_u=False):
    """nu baris x nv kolom -> segitiga; tutup_u = kolom melingkar"""
    T = []; m = nv if tutup_u else nv - 1
    for i in range(nu - 1):
        for j in range(m): a, b = i * nv + j, i * nv + (j + 1) % nv; c, d = a + nv, b + nv; T += [(a, b, d), (a, d, c)]
    return np.array(T)
def kurva(titik, n): return lengkung([A(*p) for p in titik], n)
def rangka(P, acuan):
    """tangen, sisi, normal sepanjang jalur; acuan(P) = arah 'luar' kira-kira"""
    t = np.gradient(P, axis=0); t /= np.maximum(np.linalg.norm(t, axis=1, keepdims=True), 1e-12); o = acuan if isinstance(acuan, np.ndarray) else np.array([acuan(p) for p in P]); s = np.cross(t, o); s /= np.maximum(np.linalg.norm(s, axis=1, keepdims=True), 1e-12); return t, s, np.cross(s, t)
def pal(V, T):
    """arahkan segitiga keluar (volume positif)"""
    a, b, c = V[T[:, 0]], V[T[:, 1]], V[T[:, 2]]; return T if np.einsum("ij,ij->i", a, np.cross(b, c)).sum() > 0 else T[:, ::-1]
RINGAN = bool(os.environ.get('RINGAN'))
def helai(titik, w, d, acuan, n=11, m=7, lipat=.35):
    """Helai rambut: jalur titik, w = lebar(t) setengah, d = tebal(t); penampang lensa dengan punggung. Hasil V, T, (u, v)"""
    if RINGAN: n0 = n; n, m = max(5, round(n * .72)), max(4, m - 2); acuan = acuan[:1].repeat(n, 0) if isinstance(acuan, np.ndarray) and n != n0 else acuan
    P = kurva(titik, n); t, s, o = rangka(P, acuan); v = np.linspace(0, 1, n); W = np.interp(v, np.linspace(0, 1, len(w)), w) if np.ndim(w) else np.full(n, w); W = interp(v, np.linspace(0, 1, len(w)), w); D = interp(v, np.linspace(0, 1, len(d)), d)
    up = m; th = np.linspace(0, math.pi, up); ang = np.concatenate([th, math.pi + np.array([.33, .67]) * math.pi]); cs, sn = np.cos(ang), np.sin(ang); sn = np.where(sn < 0, sn * lipat, sn); K = len(ang)
    V = P[:, None] + s[:, None] * (W[:, None] * cs)[..., None] + o[:, None] * (D[:, None] * sn)[..., None]; V = V.reshape(-1, 3); T = kisi(n, K, True); uv = np.stack([np.tile((1 - np.where(ang <= math.pi, cs, cs)) / 2, n), np.repeat(v, K)], 1)
    a = len(V); V = np.concatenate([V, [P[0], P[-1]]]); uv = np.concatenate([uv, [[.5, 0], [.5, 1]]]); tt = []
    for j in range(K): k = (j + 1) % K; tt += [(a, k, j), (a + 1, (n - 1) * K + j, (n - 1) * K + k)]
    T = np.concatenate([T, tt]); return V, pal(V - V.mean(0), T), uv
def pipa(titik, r, n=24, m=8, acuan=None, tutup=False, halus=True, pipih=1.0, ujung=True):
    """tabung sepanjang jalur; r angka/daftar; tutup = jalur melingkar"""
    P = kurva(titik, n) if halus and not tutup else np.asarray(titik, float); n = len(P); r = np.full(n, float(r)) if np.isscalar(r) else interp(np.linspace(0, 1, n), np.linspace(0, 1, len(r)), r)
    if tutup: t = np.roll(P, -1, 0) - np.roll(P, 1, 0); t /= np.linalg.norm(t, axis=1, keepdims=True); o = np.array([acuan(p) for p in P]); s = np.cross(t, o); s /= np.linalg.norm(s, axis=1, keepdims=True); o = np.cross(s, t)
    elif acuan is not None: t, s, o = rangka(P, acuan)
    else:
        t = np.gradient(P, axis=0); t /= np.linalg.norm(t, axis=1, keepdims=True); s0 = np.cross(t[0], (0, 1, 0) if abs(t[0][1]) < .9 else (1, 0, 0)); s = [s0 / np.linalg.norm(s0)]
        for i in range(1, n): q = s[-1] - t[i] * (s[-1] @ t[i]); s.append(q / np.linalg.norm(q))
        s = np.array(s); o = np.cross(s, t)
    a = np.linspace(0, TAU, m, endpoint=False); V = (P[:, None] + s[:, None] * (r[:, None] * np.cos(a))[..., None] + o[:, None] * (r[:, None] * np.sin(a) * pipih)[..., None]).reshape(-1, 3); Q = np.concatenate([np.arange(n), [0]]) if tutup else np.arange(n); T = []
    for i in range(len(Q) - 1):
        for j in range(m): a1, b1, c1, d1 = Q[i] * m + j, Q[i] * m + (j + 1) % m, Q[i + 1] * m + j, Q[i + 1] * m + (j + 1) % m; T += [(a1, b1, d1), (a1, d1, c1)]
    pj = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; uv = np.stack([np.tile(np.arange(m) / m, n), np.repeat(pj, m)], 1)
    if ujung and not tutup:
        c = len(V); V = np.concatenate([V, [P[0], P[-1]]]); uv = np.concatenate([uv, [[0, 0], [0, pj[-1]]]])
        for j in range(m): T += [(c, (j + 1) % m, j), (c + 1, (n - 1) * m + j, (n - 1) * m + (j + 1) % m)]
    T = np.array(T); i = len(T) // 2; f = np.cross(V[T[:, 1]] - V[T[:, 0]], V[T[:, 2]] - V[T[:, 0]]); g = V[T].mean(1) - P[np.argmin(np.linalg.norm(V[T].mean(1)[:, None] - P[None], axis=2), 1)]; T = T if np.einsum("ij,ij->i", f, g).sum() > 0 else T[:, ::-1]; return V, T, uv
def elip_jaring(c, r, R=None, n=8, m=10):
    th = np.linspace(0, math.pi, n); ph = np.linspace(0, TAU, m, endpoint=False); V = np.stack([np.outer(np.sin(th), np.cos(ph)), np.outer(np.cos(th), np.ones(m)), np.outer(np.sin(th), np.sin(ph))], -1).reshape(-1, 3) * A(*r); V = V @ (np.eye(3) if R is None else R).T + A(*c); T = kisi(n, m, True); T = T[[len(set(map(tuple, np.round(V[t], 7)))) == 3 for t in T]]; return V, pal(V - A(*c), T), np.zeros((len(V), 2))
def putar_jaring(profil, c, seg=6, R=None, mulai=0.0):
    """benda putar bersegi (lentera, permata)"""
    a = np.linspace(0, TAU, seg, endpoint=False) + mulai; P = np.array(profil, float); V = np.stack([np.outer(P[:, 0], np.sin(a)), np.outer(P[:, 1], np.ones(seg)), np.outer(P[:, 0], np.cos(a))], -1).reshape(-1, 3); T = kisi(len(P), seg, True); V = V @ (np.eye(3) if R is None else R).T; q = [len(set(map(tuple, np.round(V[t], 7)))) == 3 for t in T]; T = T[q]; return V + A(*c), pal(V - V.mean(0), T), np.zeros((len(V), 2))
def gabung(*J):
    V, T, U, o = [], [], [], 0
    for v, t, u in J: V.append(v); T.append(np.asarray(t) + o); U.append(u); o += len(v)
    return np.concatenate(V), np.concatenate(T), np.concatenate(U)
def sdf(b, h, nt, haluskan=0):
    """bentuk SDF -> jaring (V, T, N)"""
    nt = int(nt * .42) if RINGAN else nt; p = Permukaan(h, nt, None, "x"); p.tambah(b, "x", "x", 0); V, T = p.jaring(); ar = np.linalg.norm(np.cross(V[T[:, 1]] - V[T[:, 0]], V[T[:, 2]] - V[T[:, 0]]), axis=1); T = T[ar > 1e-12]; u, r = np.unique(T, return_inverse=True); V, T = V[u], r.reshape(-1, 3); N = p.gradien(V, h * .25); _, _, N2, _ = normal_halus(V, T); bd = (np.linalg.norm(N, axis=1) < .5) | (np.einsum("ij,ij->i", N, N2) < .3); N[bd] = N2[bd]; return V, T, N
