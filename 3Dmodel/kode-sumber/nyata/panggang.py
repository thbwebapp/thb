"""panggang.py v3.0 - membuka UV (xatlas), mengemas satu atlas, lalu memanggang tekstur: warna, normal, dan ORM (AO, kasar, logam).

Pakai:
    A = Atlas(1536)
    A.bagian(jala, medan=..., cat=fn, tinggi=fn, kepadatan=1.0)      # cat(P, N, px, info) -> dict(warna=(n,3) linear, kasar=(n,), logam=(n,))
    A.panggang('kulit')  -> Bahan + daftar Jala siap tulis
"""
import numpy as np, xatlas
from numba import njit, prange
from scipy import ndimage as nd
from medan import *

@njit(cache=True, fastmath=True)
def _raster(UV, F, W, H, tepi=2.2):
    tid = np.full((H, W), -1, np.int32); ba = np.zeros((H, W, 2), np.float32)
    for t in range(len(F)):
        ax, ay = UV[F[t, 0], 0] * W - .5, UV[F[t, 0], 1] * H - .5; bx, by = UV[F[t, 1], 0] * W - .5, UV[F[t, 1], 1] * H - .5; cx, cy = UV[F[t, 2], 0] * W - .5, UV[F[t, 2], 1] * H - .5; den = (bx - ax) * (cy - ay) - (cx - ax) * (by - ay)
        if abs(den) < 1e-9: continue
        for y in range(max(0, int(np.floor(min(ay, by, cy)))), min(H - 1, int(np.ceil(max(ay, by, cy)))) + 1):
            for x in range(max(0, int(np.floor(min(ax, bx, cx)))), min(W - 1, int(np.ceil(max(ax, bx, cx)))) + 1):
                v = ((x - ax) * (cy - ay) - (cx - ax) * (y - ay)) / den; w = ((bx - ax) * (y - ay) - (x - ax) * (by - ay)) / den
                if v >= -1e-4 and w >= -1e-4 and v + w <= 1 + 1e-4: tid[y, x] = t; ba[y, x, 0] = v; ba[y, x, 1] = w
    # lintasan kedua: teksel kosong di sekitar segitiga (chart tipis dan pinggiran) memakai titik terdekat pada segitiga
    D = np.full((H, W), np.float32(1e9))
    for t in range(len(F)):
        px = (UV[F[t, 0], 0] * W - .5, UV[F[t, 1], 0] * W - .5, UV[F[t, 2], 0] * W - .5); py = (UV[F[t, 0], 1] * H - .5, UV[F[t, 1], 1] * H - .5, UV[F[t, 2], 1] * H - .5)
        for y in range(max(0, int(np.floor(min(py[0], py[1], py[2]) - tepi))), min(H - 1, int(np.ceil(max(py[0], py[1], py[2]) + tepi))) + 1):
            for x in range(max(0, int(np.floor(min(px[0], px[1], px[2]) - tepi))), min(W - 1, int(np.ceil(max(px[0], px[1], px[2]) + tepi))) + 1):
                if tid[y, x] >= 0 and D[y, x] > 1e8: continue
                best = 1e9; bv = 0.; bw = 0.
                for e in range(3):
                    i, j = e, (e + 1) % 3; ex, ey = px[j] - px[i], py[j] - py[i]; q = max(ex * ex + ey * ey, 1e-12); s = ((x - px[i]) * ex + (y - py[i]) * ey) / q; s = 0. if s < 0 else (1. if s > 1 else s); d = (x - px[i] - s * ex) ** 2 + (y - py[i] - s * ey) ** 2
                    if d < best:
                        best = d
                        if e == 0: bv, bw = s, 0.
                        elif e == 1: bv, bw = 1 - s, s
                        else: bv, bw = 0., 1 - s
                if best < D[y, x] and best < tepi * tepi: D[y, x] = best; tid[y, x] = t; ba[y, x, 0] = bv; ba[y, x, 1] = bw
    return tid, ba

def uv_buka(V, F, N=None, tumpuk=2., lurus=6., bulat=.01, seam=4., iterasi=2):
    """Buka UV otomatis; hasil UV dalam satuan meter. Mengembalikan (peta_titik, F baru, UV)."""
    a = xatlas.Atlas(); a.add_mesh(V.astype(np.float32), F.astype(np.uint32), None if N is None else N.astype(np.float32)); o = xatlas.ChartOptions(); o.max_cost = tumpuk; o.straightness_weight = lurus; o.roundness_weight = bulat; o.normal_seam_weight = seam; o.max_iterations = iterasi; p = xatlas.PackOptions(); p.resolution = 1024; p.bilinear = True
    a.generate(o, p); m, f, uv = a[0]; uv = uv.astype(float) * (a.width, a.height) / a.texels_per_unit; return m.astype(np.int64), f.astype(np.int64), uv

class Atlas:
    def __init__(s, ukuran=1536, jarak=4): s.S, s.jarak, s.B = ukuran, jarak, []
    def bagian(s, jala, cat, medan=None, tinggi=None, kepadatan=1., uv=None, nama='', info=None, buka=None, tutup=True, terbit=1., ekor=None):
        """uv: None = buka otomatis, atau (n,2) dalam satuan meter. medan = medan rinci untuk normal; tinggi(P, N) = relief halus (m). tutup = ikut dihitung sebagai penghalang cahaya.
        ekor = dict(V, N, J, W, F, asal): titik keliman yang menyalin UV titik 'asal' (F memakai indeks jala lalu ekor)."""
        if uv is None:
            m, f, u = uv_buka(jala.V, jala.F, jala.N, **(buka or {})); jala = Jala(jala.V[m], f, jala.N[m], jala.bahan, None, None if jala.J is None else jala.J[m], None if jala.W is None else jala.W[m]); info = {k: (v[m] if isinstance(v, np.ndarray) and len(v) == len(m) or (isinstance(v, np.ndarray) and len(v) >= m.max() + 1) else v) for k, v in (info or {}).items()}
        else: u = np.asarray(uv, float)
        s.B.append(dict(j=jala, uv=u * kepadatan, kp=kepadatan, cat=cat, medan=medan, tinggi=tinggi, nama=nama, info=info or {}, terbit=terbit, ekor=ekor, tutup=tutup)); return jala
    def _pecah_panjang(s, b, A, batas=.60, bagi=.42):
        """Potong pulau UV yang jauh lebih panjang dari sisi atlas (badan ular, buaya, ikan) agar atlas terisi penuh."""
        from scipy.sparse import coo_matrix
        from scipy.sparse.csgraph import connected_components
        j, u = b['j'], b['uv']; F = j.F; n = len(j.V)
        if b['ekor'] is not None or not len(F): return
        c = connected_components(coo_matrix((np.ones(len(F) * 2), (F[:, [0, 1]].ravel(), F[:, [1, 2]].ravel())), (n, n)), False)[1]; urut = np.argsort(c, kind='stable'); awal = np.searchsorted(c[urut], np.arange(c.max() + 2)); bg = np.zeros(len(F), int); cf = c[F[:, 0]]; ada = False
        for k in range(c.max() + 1):
            q = u[urut[awal[k]:awal[k + 1]]]
            if len(q) < 12 or np.hypot(*np.ptp(q, 0)) < batas * A: continue
            m = q.mean(0); ev, ec = np.linalg.eigh(np.cov((q - m).T)); d = ec[:, 1]; p = (q - m) @ d; e = np.ptp(p)
            if e < batas * A: continue
            nb = int(np.ceil(e / (bagi * A))); i = np.flatnonzero(cf == k); bg[i] = np.clip(((u[F[i]].mean(1) - m) @ d - p.min()) / e * nb, 0, nb - 1).astype(int); ada = True
        if not ada: return
        kunci = F * (bg.max() + 1) + bg[:, None]; uq, inv = np.unique(kunci.ravel(), return_inverse=True); m = uq // (bg.max() + 1); g = uq % (bg.max() + 1); b['uv'] = u[m] + np.stack([g * 12. * A, 0. * g], 1); b['j'] = Jala(j.V[m], inv.reshape(-1, 3).astype(np.int64), j.N[m], j.bahan, None, None if j.J is None else j.J[m], None if j.W is None else j.W[m]); b['info'] = {k: (v[m] if isinstance(v, np.ndarray) and len(v) == n else v) for k, v in b['info'].items()}
    def kemas(s):
        luas = 0.
        for b in s.B: q = b['uv'][b['j'].F]; luas += .5 * np.abs((q[:, 1, 0] - q[:, 0, 0]) * (q[:, 2, 1] - q[:, 0, 1]) - (q[:, 2, 0] - q[:, 0, 0]) * (q[:, 1, 1] - q[:, 0, 1])).sum()
        for b in s.B: s._pecah_panjang(b, np.sqrt(luas / .66))
        sc = 100.; tpu = s.S * np.sqrt(.66 / luas) / sc; a = xatlas.Atlas()
        simpan = [((b['uv'] * sc).astype(np.float32), b['j'].F.astype(np.uint32)) for b in s.B]                # larik harus tetap hidup: xatlas mengenali jala dari alamat memorinya
        for uv_, f_ in simpan: a.add_uv_mesh(uv_, f_)
        p = xatlas.PackOptions(); p.resolution = 0; p.texels_per_unit = float(tpu); p.padding = s.jarak; p.bilinear = True; p.bruteForce = False; p.rotate_charts = True; a.generate(pack_options=p)
        if a.atlas_count > 1: raise RuntimeError('atlas lebih dari satu: %d' % a.atlas_count)
        lebar = max(a.width, a.height); s.guna = a.utilization * min(a.width, a.height) / lebar if np.ndim(a.utilization) == 0 else float(a.utilization[0]) * min(a.width, a.height) / lebar
        for i, b in enumerate(s.B):
            m, f, uv = a[i]; m = m.astype(np.int64); j = b['j']; uv = uv.astype(float) * (a.width, a.height) / lebar; b['j'] = Jala(j.V[m], f.astype(np.int64), j.N[m], j.bahan, uv, None if j.J is None else j.J[m], None if j.W is None else j.W[m]); b['info'] = {k: (v[m] if isinstance(v, np.ndarray) and len(v) >= m.max() + 1 else v) for k, v in b['info'].items()}
            if b['ekor'] is not None:                              # sambungkan keliman setelah dikemas
                e = b['ekor']; n0 = len(j.V); J = b['j']; wk = np.zeros(n0, int); wk[m] = np.arange(len(m)); a_ = wk[e['asal']]; H = np.where(e['F'] < n0, wk[np.minimum(e['F'], n0 - 1)], e['F'] - n0 + len(m)); b['info'] = {k: (np.concatenate([v, v[a_]]) if isinstance(v, np.ndarray) and len(v) == len(m) else v) for k, v in b['info'].items()}
                b['j'] = Jala(np.vstack([J.V, e['V']]), np.vstack([J.F, H]), np.vstack([J.N, e['N']]), J.bahan, np.vstack([J.UV, J.UV[a_]]), np.vstack([J.J, e['J']]), np.vstack([J.W, e['W']]))
        # ukuran teksel (m) tiap bagian
            J = b['j']; A3 = np.linalg.norm(np.cross(J.V[J.F[:, 1]] - J.V[J.F[:, 0]], J.V[J.F[:, 2]] - J.V[J.F[:, 0]]), axis=1).sum(); q = J.UV[J.F] * s.S; A2 = np.abs((q[:, 1, 0] - q[:, 0, 0]) * (q[:, 2, 1] - q[:, 0, 1]) - (q[:, 2, 0] - q[:, 0, 0]) * (q[:, 1, 1] - q[:, 0, 1])).sum(); b['px'] = np.sqrt(A3 / max(A2, 1e-9))
        return s
    def panggang(s, nama='tubuh', ao=None, ao_kuat=.55, q=83, qn=88, ukuran_normal=None, ukuran_orm=512, normal=True, kasar_dasar=1., tambahan_ao=(), alas=None, ao_teksel=0):
        S = s.S; W = np.zeros((S, S, 3)); K = np.full((S, S), .8); L = np.zeros((S, S)); Nm = np.zeros((S, S, 3)); Nm[..., 2] = 1; Ao = np.ones((S, S)); isi = np.zeros((S, S), bool)
        petaAO = s._ao_teksel(ao_teksel, tambahan_ao, alas) if ao_teksel else None
        if petaAO is not None: ao = [np.ones(len(b['j'].V)) for b in s.B]
        if ao is None: ao = ao_titik([b['j'] for b in s.B], tambahan=tambahan_ao, alas=alas, halang=[b['tutup'] for b in s.B])
        for b, av in zip(s.B, ao):
            J = b['j']; tid, ba = _raster(J.UV, J.F, S, S); m = tid >= 0; t = tid[m]; v, w = ba[m][:, 0].astype(float), ba[m][:, 1].astype(float); u = 1 - v - w; f = J.F[t]; bw = np.stack([u, v, w], 1)
            P = np.einsum('nk,nkd->nd', bw, J.V[f]); N = np.einsum('nk,nkd->nd', bw, J.N[f]); N /= np.maximum(np.linalg.norm(N, axis=1), 1e-9)[:, None]; info = {k: np.einsum('nk,nk...->n...', bw, x[f]) if isinstance(x, np.ndarray) and len(x) == len(J.V) else x for k, x in b['info'].items()}; px = b['px']; info['px'] = px; info['uv'] = np.einsum('nk,nkd->nd', bw, J.UV[f]); info['ao'] = (bw * av[f]).sum(1) if petaAO is None else petaAO(info['uv'])
            Nh = N
            if b['medan'] is not None:
                M = b['medan']; Nh = M.normal(P, h=max(getattr(M, 'h_normal', 6e-4), px * .7)); jelek = (Nh * N).sum(1) < .3; Nh[jelek] = N[jelek]
            info['N0'] = N; c = b['cat'](P, Nh, px, info)
            tg = b['tinggi'] or c.get('tinggi')
            if normal:
                e1, e2, e3 = J.V[J.F[:, 1]] - J.V[J.F[:, 0]], J.V[J.F[:, 2]] - J.V[J.F[:, 0]], None; q1, q2 = J.UV[J.F[:, 1]] - J.UV[J.F[:, 0]], J.UV[J.F[:, 2]] - J.UV[J.F[:, 0]]; r = q1[:, 0] * q2[:, 1] - q2[:, 0] * q1[:, 1]; r = np.where(np.abs(r) < 1e-14, 1e-14, r)[:, None]
                Tt = (e1 * q2[:, 1:] - e2 * q1[:, 1:]) / r; Bt = (e2 * q1[:, :1] - e1 * q2[:, :1]) / r; T, Bb = Tt[t], Bt[t]; T = T - N * (T * N).sum(1, keepdims=True); Bb = Bb - N * (Bb * N).sum(1, keepdims=True); sk = np.maximum(np.maximum(np.linalg.norm(T, axis=1), np.linalg.norm(Bb, axis=1)), 1e-9)[:, None]; T /= sk; Bb /= sk
                Nq = Nh
                if tg is not None:
                    h = max(px * .6, 2e-4); a1 = satuan_baris(np.cross(Nh, np.where(np.abs(Nh[:, :1]) < .8, [[1., 0, 0]], [[0., 1, 0]]))); a2 = np.cross(Nh, a1); g1 = (tg(P + a1 * h) - tg(P - a1 * h)) / (2 * h); g2 = (tg(P + a2 * h) - tg(P - a2 * h)) / (2 * h); Nq = satuan_baris(Nh - a1 * np.clip(g1, -1.2, 1.2)[:, None] - a2 * np.clip(g2, -1.2, 1.2)[:, None])
                n_ts = np.stack([(Nq * T).sum(1), -(Nq * Bb).sum(1), np.maximum((Nq * N).sum(1), .15)], 1); n_ts = satuan_baris(n_ts); Nm[m] = n_ts           # V tekstur turun -> sumbu hijau dibalik
            aa = info['ao']; W[m] = np.clip(c['warna'], 0, 1) * (1 - ao_kuat * (1 - aa))[:, None]; K[m] = c.get('kasar', .8); L[m] = c.get('logam', 0.); Ao[m] = aa; isi |= m
        if (~isi).any():
            i = nd.distance_transform_edt(~isi, return_distances=False, return_indices=True); i = tuple(i)
            for X in (W, Nm): X[:] = X[i]
            for X in (K, L, Ao): X[:] = X[i]
        s.gambar = dict(warna=ke_srgb(W), normal=Nm, orm=np.stack([Ao, K, L], -1))
        def kecil(X, n):
            if n == S: return X
            z = S // n if S % n == 0 else None
            if z: return X.reshape(n, z, n, z, -1).mean((1, 3))
            from PIL import Image
            return np.stack([np.asarray(Image.fromarray(X[..., k].astype(np.float32)).resize((n, n), Image.LANCZOS)) for k in range(X.shape[-1])], -1)
        tw = jpeg(s.gambar['warna'], q); tn = None
        if normal: n_ = kecil(Nm, ukuran_normal or S); n_ = n_ / np.maximum(np.linalg.norm(n_, axis=-1, keepdims=True), 1e-9); tn = jpeg(n_ * .5 + .5, qn, 0)
        to = jpeg(kecil(s.gambar['orm'], ukuran_orm), 80, 0); bh = Bahan(nama, '#ffffff', kasar_dasar, 1., t_warna=tw, t_normal=tn, t_orm=to); out = []
        for b in s.B: j = b['j']; j.UV = j.UV; j.bahan = bh; out.append(j)
        s.ukuran = dict(warna=len(tw) // 1024, normal=len(tn) // 1024 if tn else 0, orm=len(to) // 1024); return out, bh

    def _ao_teksel(s, R, tambahan, alas, n=40):
        """AO dihitung per teksel pada peta R x R (untuk benda bersisi lebar), lalu dihaluskan sedikit."""
        A = np.ones((R, R)); isi = np.zeros((R, R), bool); js = []; ms = []
        for b in s.B:
            J = b['j']; tid, ba = _raster(J.UV, J.F, R, R); m = tid >= 0; f = J.F[tid[m]]; v, w = ba[m][:, 0].astype(float), ba[m][:, 1].astype(float); bw = np.stack([1 - v - w, v, w], 1); P = np.einsum('nk,nkd->nd', bw, J.V[f]); N = satuan_baris(np.einsum('nk,nkd->nd', bw, J.N[f])); js.append(Jala(P, np.zeros((0, 3), int), N, None)); ms.append(m)
        uk = np.linalg.norm(np.ptp(np.vstack([b['j'].V for b in s.B]), axis=0)); ao = ao_titik(js, n=n, jauh=min(.35, uk * .45), tambahan=[b['j'] for b in s.B if b['tutup']] + list(tambahan), alas=alas, bias=max(uk * 8e-4, 2e-4))
        for m, a in zip(ms, ao): A[m] = a; isi |= m
        if (~isi).any(): i = nd.distance_transform_edt(~isi, return_distances=False, return_indices=True); A = A[tuple(i)]
        A = nd.gaussian_filter(A, .7)
        def f(uv): return nd.map_coordinates(A, [uv[:, 1] * R - .5, uv[:, 0] * R - .5], order=1, mode='nearest')
        return f

# ---------------------------------------------------------------- oklusi (AO)
def ao_titik(jala, n=48, jauh=.35, tambahan=(), alas=None, seed=0, bias=None, halang=None):
    """AO per titik dengan pelacakan sinar (embree). Mengembalikan daftar larik 0..1 untuk setiap jala."""
    from embreex import rtcore_scene as rs; from embreex.mesh_construction import TriangleMesh
    sc = rs.EmbreeScene(); semua = [(j.V, j.F) for i, j in enumerate(jala) if halang is None or halang[i]] + [(j.V, j.F) for j in tambahan]; V = np.vstack([v for v, _ in semua]); o = 0; Fs = []
    for v, f in semua:
        if len(f): Fs.append(f + o)
        o += len(v)
    if alas is not None: e = 5.; Fs.append(np.array([[o, o + 1, o + 2], [o, o + 2, o + 3]])); V = np.vstack([V, [[-e, alas, -e], [e, alas, -e], [e, alas, e], [-e, alas, e]]])
    TriangleMesh(sc, V[np.vstack(Fs)].astype(np.float32)); rng = np.random.default_rng(seed); i = np.arange(n) + .5; ph = np.pi * (1 + 5 ** .5) * i; r = np.sqrt(i / n); D = np.stack([r * np.cos(ph), r * np.sin(ph), np.sqrt(np.maximum(1 - r * r, 0))], 1); out = []; uk = np.linalg.norm(np.ptp(np.vstack([j.V for j in jala]), axis=0)); bias = bias or max(uk * 6e-4, 3e-4)
    for j in jala:
        N = j.N; a = satuan_baris(np.cross(N, np.where(np.abs(N[:, :1]) < .8, [[1., 0, 0]], [[0., 1, 0]]))); b = np.cross(N, a); th = rng.random(len(N)) * 2 * np.pi; ca, sa = np.cos(th)[:, None], np.sin(th)[:, None]; a, b = a * ca + b * sa, b * ca - a * sa; hit = np.zeros(len(N)); O_ = (j.V + N * bias)
        for d in D:
            dr = a * d[0] + b * d[1] + N * d[2]; q = sc.run(O_.astype(np.float32), dr.astype(np.float32), dists=np.full(len(N), jauh, np.float32), query='DISTANCE'); q = np.asarray(q); k = (q < jauh * .999) & (q > 0); hit += np.where(k, 1 - q / jauh, 0.)
        A = 1 - hit / n; out.append(np.clip(A * 1.08, 0, 1))
    return out
def topeng(d, px, lunak=1.): return np.clip(.5 - d / (px * lunak), 0, 1)
def campur(a, b, t):
    t = np.asarray(t); return a + (np.asarray(b) - a) * (t[:, None] if t.ndim == 1 and np.ndim(a) == 2 else t)
def warna_isi(h, n): return np.tile(lin(h) if isinstance(h, str) else h, (n, 1))
