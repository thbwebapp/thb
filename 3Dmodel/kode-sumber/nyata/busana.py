"""busana.py v3.2.3 - kelengkapan pakaian: kerah, kancing, saku, sabuk, dasi, jas, rompi, rok, celemek, kerudung, kacamata, sarung tangan,
tempelan kain mengikuti badan, dan pita (tali) yang menempel pada permukaan pakaian."""
from pakaian import *
from benda import *
from benda import _luas, _pecah
from scipy.spatial import Delaunay
from scipy.ndimage import gaussian_filter1d as _g1

def luar(o, tanpa=(), kepala=True, tempel=False):
    """Medan permukaan terluar (tubuh + pakaian yang sudah dipasang), dari kisi tembolok."""
    B = o.B; gs = [kisi_garmen(o, g) for g in o.garmen if 'medan' in g and not any(g['nama'].startswith(t) for t in tanpa)]; D_ = Medan().tambah(B.kisi)
    if kepala: D_.tambah(tengkorak(o))
    tp = [(cKDTree(b['j'].V), b['j'].N) for g in o.garmen if 'medan' not in g and not g['nama'].startswith(('rambut', 'janggut', 'manset')) and not any(g['nama'].startswith(t) for t in tanpa) for b in g['jala']] if tempel else []
    def f(P):
        P = np.ascontiguousarray(P, float); d = D_.nilai(P)
        for K_ in gs: d = np.minimum(d, nilai_kisi(K_, P))
        for T_, N_ in tp: r, i = T_.query(P, distance_upper_bound=.05); m = np.isfinite(r); q = P[m] - T_.data[i[m]]; dn = (q * N_[i[m]]).sum(1); dt = np.sqrt(np.maximum((q * q).sum(1) - dn * dn, 0)); d[m] = np.minimum(d[m], np.where(dt < .011 * B.k, np.maximum(dn, -.004), 1.))
        return d
    return f
def badan_saja(o, f):
    """Medan f tanpa lengan (untuk sabuk, tali pinggang)."""
    return lambda P: np.where(o.B.aw(P) > .30, .06, f(P))
def lereng(f, P, h=.0012):
    k = np.array([[1, -1, -1], [-1, -1, 1], [-1, 1, -1], [1, 1, 1.]]); return satuan_baris(sum(e * f(P + e * h)[:, None] for e in k))
def sinar(f, O, D, jauh=.6, n=70, laju=.75):
    """Lacak sinar dari O ke arah D sampai permukaan f = 0. Mengembalikan (titik, kena)."""
    O = np.asarray(O, float); D = np.broadcast_to(satuan_baris(np.atleast_2d(D)), O.shape); t = np.zeros(len(O))
    for _ in range(n): d = f(O + D * t[:, None]); t += np.clip(d * laju, -.02, .05)
    return O + D * t[:, None], (np.abs(d) < .004) & (t < jauh)

def _daftar(o, nama, j, cat, **kw): g = dict(nama=nama, sembunyi=None, jala=[dict(j=j, cat=cat, **kw)]); o.garmen.append(g); return g
def tempelan(o, poli, warna='#ffffff', tebal=.0022, kasar=.88, motif=(), jahit=True, arah=(0, 0, 1), u=(1, 0, 0), v=(0, 1, 0), asal=(0, 0, 0), f=None, kepadatan=1.2, halus=4, jarak=.011, bobot=None, nama='tempelan', angkat=0., cat=None, tepi=.0026, bulat=0., tulang=None, dalam=.004, cembung=0., mundur=.45):
    """Kain/lembar datar berbentuk poligon (koordinat a, b pada sumbu u, v dalam meter) yang ditempel mengikuti permukaan pakaian."""
    B = o.B; k = B.k; f = f or luar(o); u, v, w = satuan(u), satuan(v), satuan(arah); K = poli_bulat(poli, bulat) if bulat else np.asarray(poli, float); K = K if _luas(K) > 0 else K[::-1]; L = np.linalg.norm(np.roll(K, -1, 0) - K, axis=1); T = []
    for i in range(len(K)): m = max(1, int(np.ceil(L[i] / (jarak * k)))); T += [K[i] + (K[(i + 1) % len(K)] - K[i]) * t for t in np.arange(m) / m]
    T = np.array(T); lo, hi = T.min(0), T.max(0); s_ = jarak * k; gx, gy = np.meshgrid(np.arange(lo[0], hi[0], s_), np.arange(lo[1], hi[1], s_ * .866)); gx = gx + (np.arange(gx.shape[0]) % 2)[:, None] * s_ / 2; G = np.stack([gx.ravel(), gy.ravel()], 1); G = G[d_poli(G[:, 0], G[:, 1], T) < -.5 * s_]; A = np.vstack([T, G]); tri = Delaunay(A).simplices; c = A[tri].mean(1); F = tri[d_poli(c[:, 0], c[:, 1], T) < -1e-5]; q = A[F]; F = np.where((((q[:, 1, 0] - q[:, 0, 0]) * (q[:, 2, 1] - q[:, 0, 1]) - (q[:, 2, 0] - q[:, 0, 0]) * (q[:, 1, 1] - q[:, 0, 1])) < 0)[:, None], F[:, ::-1], F)
    if np.cross(u, v) @ w < 0: F = F[:, ::-1]
    P0 = np.asarray(asal, float) + A[:, :1] * u + A[:, 1:] * v; S, kena = sinar(f, P0 + w * mundur, -w[None]); h = (S - P0) @ w
    if (~kena).any() and kena.any(): _, i = cKDTree(A[kena]).query(A[~kena]); h[~kena] = h[kena][i]
    from scipy import sparse
    e = np.vstack([F[:, [0, 1]], F[:, [1, 2]], F[:, [2, 0]]]); M = sparse.coo_matrix((np.ones(len(e)), (e[:, 0], e[:, 1])), shape=(len(A),) * 2); M = ((M + M.T) > 0).astype(float); M = sparse.diags(1 / np.maximum(np.asarray(M.sum(1)).ravel(), 1)) @ M; h0 = h.copy()
    for _ in range(halus): h = np.maximum(.4 * h + .6 * (M @ h), h0 - .0004)
    if cembung: h = h + cembung * k * np.clip(-d_poli(A[:, 0], A[:, 1], T) / (.02 * k), 0, 1) ** .6
    V = P0 + w * h[:, None]; N = normal_jala(V, F); V = V + N * (tebal + angkat) * k; N = normal_jala(V, F); V2, F2, N2, asl = keliman(V, F, N, tebal * k, dalam * k)
    if tulang: Wb = np.zeros((len(V), len(o.r.nama))); Wb[:, o.r.idx[tulang]] = 1
    else: Wb = haluskan_bobot((bobot or B.bobot)(V), F, 3)
    J, W = empat(Wb); n0 = len(V); ek = dict(V=V2[n0:], N=N2[n0:], J=J[asl[n0:]], W=W[asl[n0:]], F=F2[len(F):], asal=asl[n0:]); jl = (lambda P, i: (np.abs(d_poli(i['ab'][:, 0], i['ab'][:, 1], T) + tepi * k), i['ab'].sum(1)),) if jahit else ()
    return _daftar(o, nama, Jala(V, F, N, None, None, J, W), cat or kain(warna, kasar, motif, jl, .05, k), uv=A * (1, 1), info=dict(ab=A), kepadatan=kepadatan, ekor=ek, tutup=False)

def pita(o, titik, lebar=.03, tebal=.0025, warna='#222222', kasar=.7, cat=None, f=None, naik=0., tutup=False, halus=8, langkah=.012, bobot=None, nama='pita', bulat=.45, kepadatan=1., tulang=None, proyek=True, bahan=None, motif=(), sisi=None, rapat=1, jepit=None, sinari=False, pusat_z=-.01):
    """Tali/pita/sabuk mengikuti permukaan. titik = titik perkiraan; tiap titik ditarik ke permukaan f lalu diangkat 'naik'."""
    B = o.B; k = B.k; P = haluskan_jalur(titik, halus, tutup) if halus else np.asarray(titik, float); d = np.linalg.norm(np.diff(np.vstack([P, P[:1]]) if tutup else P, axis=0), axis=1); s_ = np.concatenate([[0], np.cumsum(d)]); n = max(6, int(s_[-1] / (langkah * k))); Q = np.vstack([P, P[:1]]) if tutup else P; t = np.linspace(0, s_[-1], n + (0 if tutup else 1), endpoint=not tutup); P = np.stack([np.interp(t, s_, Q[:, i]) for i in range(3)], 1)
    if proyek:
        f = f or luar(o)
        if sinari:
            c = np.column_stack([P[:, 0] * .35, P[:, 1], np.full(len(P), pusat_z)]); D_ = P - c; D_ = satuan_baris(D_); S, kn = sinar(f, P + D_ * .06, -D_); P = np.where(kn[:, None], S, P)
        for _ in range(3): g = lereng(f, P, .003); P = P - g * np.clip(f(P), -.04, .04)[:, None]
        md = 'wrap' if tutup else 'nearest'
        for r_ in (rapat * 2.2, rapat * 1.6, rapat):
            for i in range(3): P[:, i] = _g1(P[:, i], r_, mode=md)
            g = lereng(f, P, .003); P = P + g * np.maximum(-f(P), 0)[:, None]
        for i in range(3): P[:, i] = _g1(P[:, i], .7, mode=md)
        N = lereng(f, P, .006 * k); N = np.stack([_g1(N[:, i], 1.5, mode='wrap' if tutup else 'nearest') for i in range(3)], 1); N = satuan_baris(N); P = P + N * (naik + tebal * .5) * k
    else: N = None
    if jepit: P, N = jepit(P, N)
    j = sapu(P, persegi(lebar * k, tebal * k, min(tebal, lebar) * bulat * k, 2) if sisi is None else lingkaran(lebar * k / 2, sisi), atas=N if sisi is None else None, tutup=tutup)
    if tulang: Wb = np.zeros((len(j.V), len(o.r.nama))); Wb[:, o.r.idx[tulang]] = 1
    else: _, i = cKDTree(P).query(j.V); Wb = (bobot or B.bobot)(P)[i]
    j.J, j.W = empat(Wb); j.jalur = (P, N)
    if bahan is not None: j.bahan = bahan; o.jala.append(j); return j
    _daftar(o, nama, j, cat or kain(warna, kasar, motif, (), .04, k), kepadatan=kepadatan, tutup=lebar > .04); return j # tali tipis tidak ikut menggelapkan kain di bawahnya: AO per titik pada jala kasar menjadi bercak
def keliling(o, c, w, f=None, acuan=(0, 0, 1), n=56, jauh=.34, haluskan=1.5):
    """Titik-titik permukaan mengelilingi sumbu w di pusat c."""
    f = f or luar(o); w = satuan(w); a = satuan(np.asarray(acuan, float) - (np.asarray(acuan, float) @ w) * w); b = np.cross(w, a); t = 2 * np.pi * np.arange(n) / n; D_ = np.cos(t)[:, None] * a + np.sin(t)[:, None] * b; O = np.asarray(c, float) + D_ * jauh; S, kn = sinar(f, O, -D_); r = ((S - c) * D_).sum(1); rs = _g1(r, haluskan, mode='wrap'); rs = np.maximum(rs, r - .002); return np.asarray(c, float) + D_ * rs[:, None]
def sabuk(o, y=None, lebar=.034, tebal=.0035, warna='#2a1a12', gesper='#c4a14a', cat=None, f=None, naik=.0015, miring=0., nama='sabuk', jahit=True, bentuk_gesper='kotak', z=None):
    """Sabuk melingkari pinggang + gesper."""
    B = o.B; k = B.k; y = (B.y_pinggang - .012 * k) if y is None else y; c = np.array([0, y, .0 if z is None else z]); f = badan_saja(o, f or luar(o)); P = keliling(o, c, (0, 1, miring), f); h = lebar * k / 2 - .0035 * k
    ct = cat or kulit(warna, .45, jahit=[lambda P_, i: (np.abs(np.abs(P_[:, 1] - np.interp(P_[:, 2], np.sort(P[:, 2]), P[np.argsort(P[:, 2]), 1])) - h), np.arctan2(P_[:, 0], P_[:, 2]) * .15)] if jahit else ()); j = pita(o, P, lebar, tebal, cat=ct, f=f, naik=naik, tutup=True, halus=2, nama=nama)
    if gesper:
        q, n = j.jalur; i = np.argmax(q[:, 2] - 3 * np.abs(q[:, 0])); R = bingkai((0, 1, 0), n[i] * (0, 1, 1)); b = Benda('gesper'); L = lebar * k
        if bentuk_gesper == 'kotak': K_ = poli_bulat([(-.62 * L, -.62 * L), (.62 * L, -.62 * L), (.62 * L, .62 * L), (-.62 * L, .62 * L)], .12 * L); l = K_ * (.70, .70); js = [ekstrusi(K_, .0050 * k, .0012 * k, [l]), ubah(balok((.60 * L, .0032 * k, .0034 * k), .001 * k), t=(.02 * L, 0, .0024 * k))]
        else: js = [ubah(bola((.60 * L, .52 * L, .0040 * k), sisi=20, baris=7), t=(0, 0, 0))]
        benda_tempel(o, js, Bahan('gesper', gesper, .28, 1.), q[i] + n[i] * tebal * k * .6, R)
    return j
def benda_tempel(o, js, bahan, c, R=None, tulang=None, bobot=None):
    """Pasang jala kecil (kancing, lencana, gesper) pada titik permukaan c; ikut kulit di titik itu."""
    R = np.eye(3) if R is None else R
    for j in (js if isinstance(js, (list, tuple)) else [js]):
        v = np.asarray(c) + j.V @ R.T; q = Jala(v, j.F, j.N @ R.T, bahan, j.UV)
        if tulang: q.kaku(o.r.idx[tulang])
        else: J, W = empat((bobot or o.B.bobot)(np.asarray(c, float)[None])); q.J, q.W = np.tile(J, (len(v), 1)), np.tile(W, (len(v), 1))
        o.jala.append(q)
def isi_kerah(o, f=None, nama='kerah', longgar=.0015):
    """Medan luar + kerah tegak yang dianggap padat dan mulus (celah antara kerah dan baju terisi), untuk syal yang melingkari leher."""
    f = f or luar(o); k = o.B.k; zn = o.J['joint-neck'][2]; V = np.vstack([b['j'].V for g in o.garmen if g['nama'].startswith(nama) for b in g['jala']]); a = np.arctan2(V[:, 0], V[:, 2] - zn); r = np.hypot(V[:, 0], V[:, 2] - zn); n = 60; i = np.clip(((a + np.pi) / (2 * np.pi) * n).astype(int), 0, n - 1); R, Y = np.full(n, np.nan), np.full(n, np.nan)
    for q in range(n):
        m = i == q
        if m.any(): R[q], Y[q] = r[m].max(), V[m, 1].max()
    x = np.arange(n); ok = np.isfinite(R); R, Y = [_g1(np.interp(x, x[ok], A[ok], period=n), 1.6, mode='wrap') for A in (R, Y)]; c = (x + .5) / n * 2 * np.pi - np.pi
    def fk(P): a = np.arctan2(P[:, 0], P[:, 2] - zn); return np.minimum(f(P), np.maximum(np.hypot(P[:, 0], P[:, 2] - zn) - np.interp(a, c, R, period=2 * np.pi) - longgar * k, P[:, 1] - np.interp(a, c, Y, period=2 * np.pi)))
    return fk
def muka(o, f, xy, arah=(0, 0, 1)):
    """Titik tepat di permukaan f dilihat dari arah (depan bawaan; (0, 0, -1) = belakang; (0, 1, 0) = atas, xy = (x, z)). Untuk jalur lilit() yang tidak bergeser."""
    w = np.asarray(arah, float); P = np.atleast_2d(np.asarray(xy, float)); O = np.column_stack([P, np.zeros(len(P))]) if abs(w[1]) < .5 else np.column_stack([P[:, 0], np.full(len(P), o.B.y_bahu), P[:, 1]]); S, _ = sinar(f, O + w * .45, -w[None]); return [tuple(q) for q in S]
def isi_kerah_lipat(o, f=None, nama='kerah', longgar=.001, tingkat=16):
    """Medan luar + kerah lipat yang dianggap padat mengikuti lerengnya (tanpa celah di bawah daun kerah), untuk tali/meteran yang melintasi kerah."""
    f = f or luar(o); k = o.B.k; zn = o.J['joint-neck'][2]; V = np.vstack([b['j'].V for g in o.garmen if g['nama'].startswith(nama) for b in g['jala']]); a = np.arctan2(V[:, 0], V[:, 2] - zn); r = np.hypot(V[:, 0], V[:, 2] - zn); n = 60; i = np.clip(((a + np.pi) / (2 * np.pi) * n).astype(int), 0, n - 1); ys = np.linspace(V[:, 1].min(), V[:, 1].max(), tingkat); R = np.full((n, tingkat), np.nan); Y0, Y1 = np.full(n, np.nan), np.full(n, np.nan)
    for q in range(n):
        m = (np.abs((i - q + n // 2) % n - n // 2) <= 1)
        if (i == q).any(): Y0[q], Y1[q] = V[i == q, 1].min(), V[i == q, 1].max()
        if m.any():
            for t, y in enumerate(ys): h = m & (V[:, 1] >= y - .004 * k); R[q, t] = r[h].max() if h.any() else r[m][np.argmax(V[m, 1])]
    x = np.arange(n); ok = np.isfinite(R[:, 0]); oy = np.isfinite(Y0); R = np.stack([np.interp(x, x[ok], R[ok, t], period=n) for t in range(tingkat)], 1); R = _g1(_g1(R, 1.2, axis=0, mode='wrap'), .8, axis=1, mode='nearest'); Y0, Y1 = [_g1(np.interp(x, x[oy], A[oy], period=n), 1.2, mode='wrap') for A in (Y0, Y1)]
    def fk(P):
        a = ((np.arctan2(P[:, 0], P[:, 2] - zn) + np.pi) / (2 * np.pi) * n - .5) % n; i0 = np.floor(a).astype(int); u = a - i0; i1 = (i0 + 1) % n; i0 = i0 % n; t = np.clip((P[:, 1] - ys[0]) / (ys[-1] - ys[0]) * (tingkat - 1), 0, tingkat - 1 - 1e-6); t0 = t.astype(int); w = t - t0
        L = lambda A: A[i0] * (1 - u) + A[i1] * u; Rr = (R[i0, t0] * (1 - w) + R[i0, t0 + 1] * w) * (1 - u) + (R[i1, t0] * (1 - w) + R[i1, t0 + 1] * w) * u; d = (np.hypot(P[:, 0], P[:, 2] - zn) - Rr - longgar * k) * .72; return np.minimum(f(P), np.maximum(np.maximum(d, P[:, 1] - L(Y1)), L(Y0) - P[:, 1]))
    return fk
def tepi_leher(o, nama='baju'):
    """Garis tepi lubang leher sebuah pakaian (melingkar, berurutan), untuk bisban/lis yang menutup tepi kain."""
    V, F, o_ = [], [], 0
    for g in o.garmen:
        if g['nama'] == nama:
            for b in g['jala']: V.append(b['j'].V); F.append(b['j'].F + o_); o_ += len(b['j'].V)
    V, F = np.vstack(V), np.vstack(F); T = cKDTree(V); q = T.query_ball_point(V, 2e-5); w = np.array([min(x) for x in q]); F = w[F]; F = F[(F[:, 0] != F[:, 1]) & (F[:, 1] != F[:, 2]) & (F[:, 2] != F[:, 0])]; e = np.vstack([F[:, [0, 1]], F[:, [1, 2]], F[:, [2, 0]]]); u, c = np.unique(np.sort(e, 1), axis=0, return_counts=True); E = u[c == 1]; tg = {}
    for a, b in E: tg.setdefault(a, []).append(b); tg.setdefault(b, []).append(a)
    sisa, L = set(tg), []
    while sisa:
        a = min(sisa); r = [a]; sisa.discard(a)
        while True:
            n = [x for x in tg[r[-1]] if x in sisa]
            if not n: break
            r.append(n[0]); sisa.discard(n[0])
        if len(r) > 20: L.append(V[r])
    c = np.array([0, o.J['joint-neck'][1], o.J['joint-neck'][2] - .07 * o.B.k]); return min(L, key=lambda q: np.linalg.norm(q - c, axis=1).min())
def jalur_tengkuk(o, nama, geser=.010, turun=.5, depan=.02, n=9):
    """Jalur dari bahu kanan lewat tengkuk ke bahu kiri, sejajar tepi lubang leher pakaian dan bergeser 'geser' ke luar (di atas kainnya)."""
    k = o.B.k; zn = o.J['joint-neck'][2]; L = tepi_leher(o, nama); L = L[(L[:, 2] < zn + depan * k) & (np.abs(L[:, 0]) < .125 * k) & (L[:, 1] > o.B.y_bahu - .02 * k)]; a = np.arctan2(L[:, 0], -(L[:, 2] - zn)); L = L[np.argsort(a)]; a = np.sort(a); t = np.linspace(a[0], a[-1], n); P = np.stack([np.interp(t, a, _g1(L[:, c], 1.5, mode='nearest')) for c in range(3)], 1); d = P - (0, 0, zn); d[:, 1] = 0; d = satuan_baris(d); d[:, 1] = -turun; return [tuple(q) for q in P + d * geser * k]
def lilit(o, titik, lebar, cat, nama='lilit', f=None, n=13, tebal=.003, angkat=.003, tutup=True, kepadatan=1.1, pusat_z=-.01, bobot=None, langkah=.012, mulus=1.2, bayang=None, tepat=False, benam=None, sinari=True):
    """Kain (syal, selempang) yang jatuh mengikuti lekuk badan: garis tengah dari pita(), lalu SETIAP titik melintang didorong ke luar permukaan, jadi tidak pernah tertembus.
    benam = (jarak, dalam): ujung akhir menyelam ke bawah kain sepanjang jarak terakhir (mis. masuk ke bawah kerah). tepat = kedua ujung (jalur terbuka) jatuh persis di titik pertama dan terakhir, tanpa melebar. lebar = angka, atau fungsi u (0..1 sepanjang jalur) -> lebar (untuk ujung syal yang melebar). tutup = melingkar penuh; jika tidak, kedua ujung ditutup rapat."""
    B = o.B; k = B.k; f = f or luar(o, tempel=True); P, N = pita(o, titik, .02, tebal, '#ffffff', f=f, sinari=sinari, pusat_z=pusat_z, naik=.002, tutup=tutup, langkah=langkah).jalur; o.garmen.pop(); m = len(P)
    if tepat: s_ = np.arange(m)[:, None]; P = P + (np.asarray(titik[0]) + N[0] * .002 * k - P[0]) * np.exp(-(s_ / 2.6) ** 2) + (np.asarray(titik[-1]) + N[-1] * .002 * k - P[-1]) * np.exp(-((m - 1 - s_) / 2.6) ** 2)
    T = satuan_baris(np.roll(P, -1, 0) - np.roll(P, 1, 0) if tutup else np.gradient(P, axis=0)); Bn = satuan_baris(np.cross(N, T)); u = np.linspace(0, 1, m); L = np.array([lebar(x) for x in u]) if callable(lebar) else np.full(m, float(lebar)); v = np.linspace(-.5, .5, n); G = P[:, None] + Bn[:, None] * (v[None] * L[:, None] * k)[:, :, None]; h_ = angkat * k; md = 'wrap' if tutup else 'nearest'
    def dorong(G, tarik, h_=h_): q = G.reshape(-1, 3); d = f(q); g = lereng(f, q, .004); return (q + g * (np.maximum(h_ - d, 0) + tarik * np.clip(h_ - d, -.010 * k, 0))[:, None]).reshape(G.shape)
    for r in range(16):
        U = [G[0].copy(), G[-1].copy()]; G = dorong(G, .35 if r < 6 else .1)
        for c in range(3): G[:, :, c] = _g1(_g1(G[:, :, c], mulus if r < 7 else mulus * .6 if r < 12 else .6, axis=0, mode=md), .7 if r < 12 else .45, axis=1, mode='nearest')
        if not tutup: G[0], G[-1] = [G[q] + (V_.mean(0) - G[q].mean(0)) for q, V_ in ((0, U[0]), (-1, U[1]))] if tepat else U
    for r in range(3): G = dorong(G, 0., h_ * .45)
    du = np.roll(G, -1, 0) - np.roll(G, 1, 0) if tutup else np.gradient(G, axis=0); nn = satuan_baris(np.cross(du, np.gradient(G, axis=1)).reshape(-1, 3)).reshape(G.shape); nn = nn * np.sign((nn * N[:, None]).sum(-1).mean()); e = tebal * k * np.sqrt(np.clip(1 - (2 * np.abs(v)) ** 6, .12, 1))[None, :, None]
    if not tutup: e = e * np.sqrt(np.clip(1 - (2 * np.abs(u - .5)) ** 24, .12, 1))[:, None, None]
    if benam: s_ = np.r_[0, np.cumsum(np.linalg.norm(np.diff(G.mean(1), axis=0), axis=1))]; G = G - nn * (benam[1] * k * ss((s_ - s_[-1] + benam[0] * k) / (benam[0] * k * .7)))[:, None, None]
    R = np.concatenate([G + nn * e, (G - nn * .0004)[:, ::-1]], 1); w = 2 * n; V = R.reshape(-1, 3); a, b = np.meshgrid(np.arange(m if tutup else m - 1), np.arange(w), indexing='ij'); a, b = a.ravel(), b.ravel(); a2, b2 = (a + 1) % m, (b + 1) % w; F = np.vstack([np.stack([a * w + b, a * w + b2, a2 * w + b2], 1), np.stack([a * w + b, a2 * w + b2, a2 * w + b], 1)]); M_ = np.concatenate([nn, -nn[:, ::-1]], 1).reshape(-1, 3)
    if not tutup: # tutup ujung: jembatani sisi luar dan sisi dalam
        i = np.arange(n - 1); q = w - 1 - i
        for r, s_ in ((0, 1), (m - 1, -1)): t = np.vstack([np.stack([r * w + i, r * w + q, r * w + i + 1], 1), np.stack([r * w + i + 1, r * w + q, r * w + q - 1], 1)]); F = np.vstack([F, t if s_ > 0 else t[:, ::-1]])
    fn = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]); nb = 2 * len(a); F[:nb] = F[:nb] if (fn[:nb] * M_[F[:nb, 0]]).sum() > 0 else F[:nb, ::-1]
    if not tutup:
        for r, s_, x in ((0, -1, slice(nb, nb + 2 * (n - 1))), (m - 1, 1, slice(nb + 2 * (n - 1), None))): F[x] = F[x] if (fn[x] @ T[r]).sum() * s_ > 0 else F[x][:, ::-1]
    j = Jala(V, F, M_, None); j.J, j.W = empat((bobot or B.bobot)(V)); j.jalur = (P, N); _daftar(o, nama, j, cat, kepadatan=kepadatan, tutup=L.max() > .04 if bayang is None else bayang); return j
def di_depan(o, xy, f=None, arah=(0, 0, 1)):
    """Titik permukaan dan normal untuk (x, y) dilihat dari depan."""
    f = f or luar(o); P = np.atleast_2d(np.asarray(xy, float)); w = satuan(arah); O = np.column_stack([P, np.zeros(len(P))]) + w * .45; S, _ = sinar(f, O, -w[None]); return S, lereng(f, S, .004)
def kancing(o, xy, r=.0058, warna='#f2efe6', logam_=0., kasar=.35, tinggi=.0026, f=None, bahan=None, bobot=None, angkat=.0004):
    k = o.B.k; S, N = di_depan(o, xy, f); b = bahan or Bahan('kancing' + ('' if isinstance(warna, str) else ''), warna, kasar, logam_); r, h = r * k, tinggi * k; pr = [(0, 0), (r, 0), (r, h * .55), (r * .88, h), (r * .70, h * .82), (0, h * .74)]
    for s_, n in zip(S, N): benda_tempel(o, bubut(pr, 14, sumbu=(0, 0, 1), tajam=60), b, s_ + n * angkat * k, bingkai((0, 1, 0), n), bobot=bobot)
    return b

# ---------------------------------------------------------------- kerah
def kerah(o, warna='#ffffff', tinggi=.030, jatuh=(.007, .036), melebar=(.011, .020), sebar=20., buka=5., kasar=.86, depan=0., cat=None, f=None, nama='kerah', kolom=46, tebal=.0024, kepadatan=1.3, renggang=.0055, motif=(), pita_=None, sudut=1., rebah=0.):
    """Kerah kemeja (jatuh = panjang daun belakang & depan) atau kerah tegak (jatuh=None). buka = setengah bukaan depan (derajat)."""
    B = o.B; k = B.k; f = f or luar(o); zn = o.J['joint-neck'][2]; a = np.array([0, o.J['joint-l-clavicle'][1] + (.028 - depan) * k, zn + .075 * k]); b = np.array([0, B.y_leher + .006 * k, zn - .072 * k]); m = (a + b) / 2; ef = satuan(a - b); up = np.array([0, ef[2], -ef[1]]); up = up if up[1] > 0 else -up; ex = np.array([1., 0, 0]); D0 = Medan().tambah(B.kisi).tambah(tengkorak(o)); ph0 = np.radians(buka); ph = np.concatenate([np.linspace(ph0, np.radians(48), 12, endpoint=False), np.linspace(np.radians(48), np.radians(312), kolom - 24), np.linspace(np.radians(312), 2 * np.pi - ph0, 13)[1:]]); n = len(ph)
    def jari(p, h): d = np.sin(p)[:, None] * ex + np.cos(p)[:, None] * ef; O = m + up * h + d * .16 * k; S, _ = sinar(lambda X: D0.nilai(X), O, -d); r = ((S - m - up * h) * d).sum(1); return _g1(np.minimum(r, .085 * k), 1.5), d
    ht = tinggi * k; r0, _ = jari(ph, .0); r1, _ = jari(ph, ht); r0 = np.maximum(r0, r1 - .004 * k) + renggang * k; r1 = np.minimum(r1 + renggang * k * 1.0, r0 + .004 * k); t = tebal * k; dp = np.exp(-(np.degrees(np.minimum(ph, 2 * np.pi - ph)) / 34.) ** 2); arahp = np.where(ph < np.pi, 1., -1.); s_e = np.exp(-np.maximum(np.degrees(np.minimum(ph, 2 * np.pi - ph) - ph0) / 30., 0) ** 1.6); hf = ht * (1 - .22 * dp)
    titik = lambda p, r, h: m + (np.sin(p)[:, None] * ex + np.cos(p)[:, None] * ef) * r[:, None] + up * np.asarray(h * np.ones(n))[:, None]; baris = [titik(ph, r0, -.004 * k), titik(ph, r0 * .5 + r1 * .5, hf * .5), titik(ph, r1, hf)]
    def dorong(X):
        for _ in range(4): d = f(X); g = lereng(f, X, .005); g = satuan_baris(g + satuan_baris(X - m) * .5); X = X + g * np.clip(.0038 * k - d, 0, .008 * k)[:, None]
        return X
    if jatuh is None: baris += [titik(ph, r1 + t * .5, hf + t * .5), titik(ph, r1 + t, hf), titik(ph, r0 * .5 + r1 * .5 + t, hf * .5), titik(ph, r0 + t, -.004 * k)]
    else:
        jt = (jatuh[0] + (jatuh[1] - jatuh[0]) * dp) * k; lb = (melebar[0] + (melebar[1] - melebar[0]) * dp) * k; vs = [.06, .22, .45, .70, .90, 1.]; dl = []
        for v in vs: p = ph + arahp * np.radians(sebar) * v * s_e; h = hf + .0035 * k * np.sin(min(v * 5, 1) * np.pi) * (v < .2) - (hf + jt) * v; r = r1 + t * 1.2 + (r0 - r1 + lb) * v ** .8 + .003 * k * np.sin(np.pi * v); X = dorong(titik(p, r, h)); dl.append(X)
        baris += [titik(ph, r1 + t * .55, hf + .0032 * k)] + dl; g = [lereng(f, X, .003) for X in dl]; e = dl[-1] - dl[-2]; e = satuan_baris(e); baris += [dl[-1] + e * t * .5 - g[-1] * t * .5] + [X - q * np.clip(f(X) * 1.05, t, .009 * k)[:, None] for X, q in zip(dl[::-1][:4], g[::-1][:4])] + [titik(ph, r1 + t * .9, hf * .72), titik(ph, r0 + t, -.004 * k)]
    X = np.array(baris); _daun(o, X, m, up, warna, kasar, cat, nama, kepadatan, motif, tebal * k, dl if jatuh is not None else None, 6 if jatuh is not None else 4); o.titik_kerah = (X[2][0], X[2][-1], X[0][0], X[0][-1])
    if jatuh is not None: kk = o.garmen[-1]['jala'][0]['j']; gk_ = lereng(f, kk.V, .003); lk_ = (kk.N * gk_).sum(1) > .2; kk.V = kk.V + gk_ * (np.clip(.0052 * k - f(kk.V), 0, .004 * k) * lk_)[:, None]; kk.V = kk.V + gk_ * (np.clip(.0052 * k - f(kk.V), 0, .004 * k) * lk_)[:, None] # daun kerah selalu di atas baju
    return X

def _daun(o, X, m, up, warna, kasar, cat, nama, kepadatan, motif, t, dl, acu):
    """Baris-baris tertutup (q x n x 3) -> jala kerah bertutup ujung."""
    B = o.B; k = B.k; q, n = X.shape[:2]; V = X.reshape(-1, 3); i, j_ = np.meshgrid(np.arange(q - 1), np.arange(n - 1), indexing='ij'); a_ = (i * n + j_).ravel(); F = np.vstack([np.stack([a_, a_ + 1, a_ + n + 1], 1), np.stack([a_, a_ + n + 1, a_ + n], 1)]); N = normal_jala(V, F); i0 = acu * n + n // 2; rad = V[i0] - m; rad = rad - (rad @ up) * up
    if N[i0] @ rad < 0: F = F[:, ::-1].copy(); N = -N
    asl = np.arange(len(V)); uvt = []
    for e, e2 in ((0, 1), (n - 1, n - 2)):                        # tutup kedua ujung daun
        c_ = []; l, h = 0, q - 1
        while h - l > 1: c_ += [(l * n + e, (l + 1) * n + e, h * n + e), ((l + 1) * n + e, (h - 1) * n + e, h * n + e)]; l += 1; h -= 1
        c_ = np.array(c_); u_, r_ = np.unique(c_, return_inverse=True); r_ = r_.reshape(-1, 3); fn = np.cross(V[c_[:, 1]] - V[c_[:, 0]], V[c_[:, 2]] - V[c_[:, 0]]).sum(0); luar_ = X[acu, e] - X[acu, e2]
        if fn @ luar_ < 0: fn = -fn; r_ = r_[:, ::-1]
        F = np.vstack([F, r_ + len(asl)]); asl = np.concatenate([asl, u_]); fn = satuan(fn); N = np.vstack([N, np.tile(fn, (len(u_), 1))]); a1 = satuan(np.cross(fn, (.3, .5, .8))); a2 = np.cross(fn, a1); uvc = np.column_stack([V[u_] @ a1, V[u_] @ a2]); uvt.append(uvc - uvc.min(0) + (3 + 2 * len(uvt), 0))
    X_ = np.array([X[0]] * q).reshape(-1, 3)[asl]; V = V[asl]; Wb = B.bobot(X_ * .4 + V * .6); J, W = empat(Wb); s_ = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(X[acu], axis=0), axis=1))]); uvb = np.column_stack([np.tile(s_, q), np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(X, axis=0), axis=2).mean(1))]).repeat(n)]); uvb = np.vstack([uvb] + uvt); jl = []
    if dl is not None: tr = cKDTree(np.vstack([dl[-1], np.array([x[0] for x in dl]), np.array([x[-1] for x in dl])])); jl = [lambda P, i: (np.abs(tr.query(P)[0] - .0050 * k), P[:, 0] + P[:, 1])]
    _daftar(o, nama, Jala(V, F, N, None, None, J, W), cat or kain(warna, kasar, motif, tuple(jl), .04, k), uv=uvb, kepadatan=kepadatan, tutup=False)

def kerah_jas(o, tepi, lebar=.046, tinggi=.030, warna='#ffffff', f=None, kasar=.86, tebal=.0030, nama='kerah_jas', renggang=.012, belakang=.034, motif=(), atas_t=.80, n_depan=12, n_leher=26):
    """Kerah jas menyambung: dari takik kelepak kiri, naik di tepi V, berdiri mengelilingi leher, turun ke kanan. tepi(t, sisi) -> (x, y) tepi V (t 0 bawah..1 atas)."""
    B = o.B; k = B.k; f = f or luar(o); D0 = luar(o); zn = o.J['joint-neck'][2]; a = np.array([0, o.J['joint-l-clavicle'][1] + .028 * k, zn + .075 * k]); b = np.array([0, B.y_leher + .004 * k, zn - .072 * k]); m = (a + b) / 2; ef = satuan(a - b); up = np.array([0, ef[2], -ef[1]]); up = up if up[1] > 0 else -up; ex = np.array([1., 0, 0]); t = tebal * k; w = lebar * k
    ph = np.linspace(np.radians(78), np.radians(282), n_leher); d = np.sin(ph)[:, None] * ex + np.cos(ph)[:, None] * ef; DB = Medan().tambah(B.kisi).tambah(tengkorak(o))
    def jari(h): O = m + up * h + d * .17 * k; S, _ = sinar(DB.nilai, O, -d); return _g1(np.minimum(((S - m - up * h) * d).sum(1), .088 * k), 1.5)
    r0 = jari(0.) + renggang * k; r1 = np.minimum(jari(tinggi * k) + (renggang + .001) * k, r0 + .003 * k); P = lambda r, h: m + d * r[:, None] + up * h; E0, R0, O0 = P(r0, -.004 * k), P(r1, tinggi * k), P(r0 + belakang * .62 * k, -.010 * k)
    tt = np.linspace(atas_t - .02, 1.02, n_depan); L = {}
    for sg in (1, -1):
        xy = np.array([tepi(x, sg) for x in tt]); S, N_ = di_depan(o, xy, f); T_ = np.gradient(S, axis=0); T_ = satuan_baris(T_); out = np.cross(T_, N_) * sg; out = satuan_baris(out - N_ * (out * N_).sum(1, keepdims=True)); out = np.where((out[:, :1] * sg) < 0, -out, out); L[sg] = (S - out * .002 * k + N_ * .001 * k, S + N_ * .0065 * k, S + out * w * np.linspace(1.05, .96, n_depan)[:, None] + N_ * .004 * k)
    gab = lambda i, X_: np.vstack([L[1][i], X_, L[-1][i][::-1]]); hal = lambda X_: np.stack([_g1(X_[:, i], 1.6, mode='nearest') for i in range(3)], 1); E1, R1, O1 = hal(gab(0, E0)), hal(gab(1, R0)), hal(gab(2, O0)); n = len(E1); dl = []
    for v in (.08, .25, .5, .75, .92, 1.): X_ = R1 * (1 - v) + O1 * v + np.array([0, 1, 0]) * .004 * k * np.sin(np.pi * v) + (R1 - E1) * .10 * np.sin(np.pi * min(v * 2, 1)); dd = D0(X_); g = lereng(D0, X_, .004); X_ = X_ + g * np.maximum(.0042 * k - dd, 0)[:, None]; dl.append(hal(X_) if v < 1 else X_)
    g = [lereng(D0, X_, .004) for X_ in dl]; e = satuan_baris(dl[-1] - dl[-2]); X = np.array([E1, (E1 + R1) / 2, R1] + dl + [dl[-1] + e * t * .5 - g[-1] * t * .5] + [x - q * np.clip(D0(x) * 1.05, t, .009 * k)[:, None] for x, q in zip(dl[::-1][:4], g[::-1][:4])] + [(R1 * .7 + E1 * .3) + (dl[1] - R1) * .25, E1 + (dl[1] - R1) * .2]); _daun(o, X, m, up, warna, kasar, None, nama, 1.3, motif, t, dl, 5); return X

def saku(o, x, y, lebar=.105, tinggi=.115, warna='#ffffff', tutup=False, f=None, lancip=.012, nama='saku', bobot=None, kasar=.88, lipit=False, motif=(), cembung=.0015):
    """Saku tempel dada/celemek; (x, y) = tengah tepi atas. tutup = pakai lidah."""
    k = o.B.k; a, b = lebar * k / 2, tinggi * k; f = f or luar(o); P = poli_bulat([(x - a, y), (x - a, y - b + lancip * k), (x, y - b), (x + a, y - b + lancip * k), (x + a, y)], .006 * k); tempelan(o, P, warna, .0016, kasar, motif=motif, f=f, nama=nama, bobot=bobot, cembung=cembung)
    if tutup: h = .042 * k; tempelan(o, poli_bulat([(x - a - .002 * k, y + .012 * k), (x - a - .002 * k, y - h + .016 * k), (x, y - h + .006 * k), (x + a + .002 * k, y - h + .016 * k), (x + a + .002 * k, y + .012 * k)], .005 * k), warna, .0024, kasar, f=f, nama=nama + '_lidah', angkat=.0026, bobot=bobot)

def dasi(o, warna='#1d2a4d', panjang=None, motif=(), f=None, kasar=.55, lebar=.078, nama='dasi', di_bawah='jas'):
    """Dasi panjang: simpul + bilah yang menempel di dada."""
    B = o.B; k = B.k; f = f or luar(o); ya = (o.titik_kerah[0][1] + o.titik_kerah[1][1]) / 2 if hasattr(o, 'titik_kerah') else o.J['joint-l-clavicle'][1] + .03 * k; yb = panjang or (B.y_pinggang + .01 * k); a = lebar * k / 2; ys = ya - .034 * k; P = poli_bulat([(-.013 * k, ys), (-a, yb + .042 * k), (0, yb), (a, yb + .042 * k), (.013 * k, ys)], .002 * k); tempelan(o, P, warna, .003, kasar, motif=motif, jahit=False, f=f, halus=26, nama=nama, cembung=.003, jarak=.013); K_ = poli_bulat([(-.020 * k, ya + .004 * k), (-.012 * k, ya - .040 * k), (.012 * k, ya - .040 * k), (.020 * k, ya + .004 * k)], .004 * k); tempelan(o, K_, warna, .004, kasar, motif=motif, jahit=False, f=f, halus=8, nama=nama + '_simpul', cembung=.0075, jarak=.007, angkat=.003)
    for g in o.garmen[-2:]: g['di_bawah'] = di_bawah

def rok(o, warna='#2c3e63', y_hem=.30, y_atas=None, kembang=.09, lipit=0, dalam_lipit=.010, motif=(), kasar=.88, segitiga=3000, tebal=.006, longgar=.006, nama='rok', p=2.15, seed=8, relief=None, betis=1., lipat=1., tenun=.05, kepadatan=1., mulai=0., turun=.35):
    """turun = untuk rok/kain sempit: seberapa jauh (m) di bawah selangkangan kain masih mengikuti paha, agar paha tidak menembus. Rok: mengikuti pinggang dan pinggul lalu jatuh mengembang. lipit = jumlah lipit keliling (0 = polos bergelombang)."""
    B = o.B; k = B.k; ya = B.y_pinggang + .012 * k if y_atas is None else y_atas; yh = y_hem * k if y_hem < 3 else y_hem; betis = 0. if yh > B.pk['kiri'][1][1] - .12 * k else betis; Y = B.Y; m = Y <= ya + .03 * k; yy = Y[m]; X, A, C = B.rx[m], B.zf[m], -B.zb[m]; yp = B.y_pinggul - .03 * k; mx = lambda a: np.where(yy < yp, np.max(a[(yy > B.y_sela - .03 * k) & (yy < B.y_pinggang)]), np.maximum.accumulate(a[::-1])[::-1]); X, A, C = [_g1(mx(a), 1.5) for a in (X, A, C)]; y1 = yp - .02 * k; M = Medan()
    def badan(P):
        yv = P[:, 1]; q = np.clip((y1 - yv) / max(y1 - yh, .05), 0, 1.2); e = (longgar + kembang * q ** .85) * k; Rx = np.interp(yv, yy, X) + e; a_ = np.interp(yv, yy, A) + e; c_ = np.interp(yv, yy, C) + e; zc = (a_ - c_) / 2; rz = (a_ + c_) / 2; u = np.abs(P[:, 0]) / Rx; w = np.abs(P[:, 2] - zc) / rz; rho = (u ** p + w ** p) ** (1 / p); g = np.sqrt((u ** (p - 1) / Rx) ** 2 + (w ** (p - 1) / rz) ** 2) * np.maximum(rho, 1e-6) ** (1 - p); return np.maximum((rho - 1) / np.maximum(g, 1e-6), np.maximum(yv - ya - .02 * k, yh - .02 * k - yv))
    rr = max(X.max(), A.max(), C.max()) + kembang * k + .03; M.tambah(bebas(badan, (-rr, yh - .03, -rr), (rr, ya + .025 * k, rr))).tambah(bebas(lambda P: np.maximum(Medan().tambah(B.kisi).nilai(P) - (tebal - (.030 * ss((B.y_sela + .05 * k - P[:, 1]) / (turun * k)) ** 2 if turun else 0.)) * k, P[:, 1] - ya - .02 * k), (-rr, B.y_sela - max(.02, turun) * k, -rr), (rr, ya + .025 * k, rr)), .012 * k)
    def gel(P):
        ph = np.arctan2(P[:, 0], P[:, 2]); q = np.clip((ya - P[:, 1]) / max(ya - yh, .05), 0, 1); w = .35 * derau(P / (.10 * k), seed)
        if lipit: t = ph * lipit / (2 * np.pi); g = np.abs(((t + .15 * np.sin(6 * ph)) % 1.) - .5) * 2; return dalam_lipit * k * (g - .5) * (.25 + .75 * ss(q * 1.7))
        return lipat * k * (.027 * ss((q - .05) / .8) * min(1., kembang / .06) * (np.sin(ph * 7 + 1.2 * np.sin(ph * 2) + w) * .5) + .0065 * (bukit(np.stack([ph * 2.4 + w, P[:, 1] / (.5 * k), ph * 0], 1), 2, seed) - .5) * ss(q * 3))
    M.geser(gel); M.geser(lambda P: .0013 * k * np.clip((P[:, 1] - (ya - .032 * k)) / (.0025 * k), 0, 1))
    if relief: M.geser(lambda P: relief(P, B))
    def g(P): return np.maximum(np.maximum(P[:, 1] - ya, yh - P[:, 1]), np.where(B.aw(P) > .5, .05, -1.))
    jh = [lambda P, i: (np.abs(P[:, 1] - yh - .024 * k), P[:, 0] + P[:, 2]), lambda P, i: (np.abs(P[:, 1] - (ya - .033 * k)), P[:, 0] + P[:, 2])]
    gm = pasang_kain(o, nama, M, g, segitiga, kain(warna, kasar, motif, tuple(jh), tenun, k), B, res=.0066, dalam=.02, hilang=.03, bobot=lambda P: B.bobot_rok(P, betis=betis, mulai=mulai), kepadatan=kepadatan, halus_bobot=3)
    if yh < B.pk['kiri'][1][1] - .12 * k: sm = gm['sembunyi']; gm['sembunyi'] = lambda V: sm(V) | ((V[:, 1] > yh + .09 * k) & (V[:, 1] < B.y_pinggul) & (B.aw(V) < .3)) # rok panjang: kaki di dalamnya tidak pernah terlihat
    return gm

def celemek(o, warna='#c8322c', y_atas=None, y_bawah=None, lebar=.40, lebar_dada=.22, saku_=True, tali='#c8322c', motif=(), dada=True, kasar=.9, f=None, nama='celemek', tebal=.0026, cat=None, warna_saku=None, leher=True):
    """Celemek depan: dada + pinggang + tali leher dan tali pinggang."""
    B = o.B; k = B.k; ya = B.y_dada + .055 * k if y_atas is None else y_atas; yb = B.y_sela - .22 * k if y_bawah is None else y_bawah; yp = B.y_pinggang + .01 * k; f0 = f or luar(o); sel = B.selubung(yb - .02, yp + .02 * k, .022 * k, .15, kembang=.030 * k); f1 = lambda P: np.minimum(f0(P), Medan().tambah(sel).nilai(P)); a, c = lebar * k / 2, lebar_dada * k / 2
    K_ = [(-c, ya), (-c * 1.02, ya - .10 * k), (-a * .92, yp + .01 * k), (-a, yp - .06 * k), (-a, yb), (a, yb), (a, yp - .06 * k), (a * .92, yp + .01 * k), (c * 1.02, ya - .10 * k), (c, ya)] if dada else [(-a * .9, yp + .012 * k), (-a, yp - .06 * k), (-a, yb), (a, yb), (a, yp - .06 * k), (a * .9, yp + .012 * k)]
    bw = lambda P: B.bobot_rok(P); g = tempelan(o, poli_bulat(K_, [.012 * k] * 2 + [.09 * k] + [.02 * k] * 4 + [.09 * k] + [.012 * k] * 2 if dada else .02 * k), warna, tebal, kasar, motif=motif, f=f1, halus=14, jarak=.016, bobot=bw, nama=nama, cat=cat, kepadatan=1., angkat=.0028); g['f'] = f1
    if saku_: saku(o, 0, yp - .055 * k, .22, .13, warna_saku or warna, f=lambda P: f1(P) - tebal * k, bobot=bw, lancip=.0, nama=nama + '_saku')
    ft = lambda P: f0(P); fb = badan_saja(o, ft); P = keliling(o, (0, yp - .006 * k, 0), (0, 1, 0), fb, acuan=(0, 0, -1)); P = P[~((np.abs(P[:, 0]) < a * .84) & (P[:, 2] > 0))]; i0 = np.argmax(np.linalg.norm(P - np.roll(P, 1, 0), axis=1)); P = np.roll(P, -i0, 0); pita(o, P, .022, .0018, tali, f=fb, halus=2, nama=nama + '_tali', naik=.0008)
    if dada and leher:
        yl = o.J['joint-neck'][1]; zn = o.J['joint-neck'][2]; fd = luar(o, tanpa=('kerah',), tempel=True); kr = [b['j'].V for q in o.garmen if q['nama'].startswith('kerah') for b in q['jala']]; dp = lambda sg: muka(o, fd, [(sg * c * .84, ya - .016 * k), (sg * c * .82, ya + .02 * k), (sg * .080 * k, B.y_bahu + .020 * k)]); ct = kain(tali, kasar, (), (), .04, k); kw = dict(f=fd, angkat=.0008, tebal=.0016, tutup=False, pusat_z=zn, langkah=.009, bayang=False, tepat=True)
        if kr: # kemeja berkerah: tiap tali masuk ke bawah daun kerah dan berhenti di sana (tidak bisa menembus kerah)
            kr = np.vstack(kr)
            for sg in (-1, 1):
                a_ = sg * np.radians(72); m = np.abs(np.arctan2(kr[:, 0], kr[:, 2] - zn) - a_) < .16; q = kr[m]; q = q[q[:, 1] > q[:, 1].min() + .006 * k]; q = q[np.argmax(np.hypot(q[:, 0], q[:, 2] - zn))]; S = muka(o, fd, [(q[0] * .95, zn + (q[2] - zn) * .95)], (0, 1, 0)); lilit(o, dp(sg) + [tuple(S[0])], .018, ct, nama + '_leher', benam=(.020, .0055), **kw)
        else: T = [(-.080 * k, B.y_bahu + .060 * k, zn + .012 * k), (-.066 * k, yl + .012 * k, zn - .040 * k)]; lilit(o, dp(-1) + T + [(0, yl + .010 * k, zn - .085 * k)] + [(-x, y, z) for x, y, z in T[::-1]] + dp(1)[::-1], .018, ct, nama + '_leher', **kw)
    return g

def kerudung(o, warna='#e2b84a', motif=(), panjang=.13, kasar=.86, dahi=2.05, dagu=-3.30, segitiga=4200, nama='kerudung', seed=4, f=None, renggang=.0085, ciput=None):
    """Hijab: membungkus kepala, leher, bahu; bukaan wajah oval alami, lipatan dari dagu ke dada."""
    B = o.B; k = B.k; K = Kepala(o); jm = K.jm; o.K = K; f0 = f or luar(o, kepala=False); tk = tengkorak(o); yd = B.y_dada + .05 * k - panjang * k; J = o.J; yl = J['joint-neck'][1]; zn = J['joint-neck'][2]; M = Medan(); lo, hi = np.array([-.30 * k, yd - .05, -.24 * k]), np.array([.30 * k, o.puncak + .04, .28 * k])
    M.tambah(bebas(lambda P: Medan().tambah(tk).nilai(P) - (.010 + .004 * ss((P[:, 1] - K.ye) / (2 * jm))) * k, tk.lo + .02, tk.hi)); M.tambah(elips(K.titik(0, .55, -.35), np.array([2.62, 3.15, 3.05]) * jm), .012 * k); M.tambah(rantai([K.titik(0, -1.6, -.30), (0, yl + .01 * k, zn + .012 * k), (0, B.y_bahu + .040 * k, zn + .002 * k)], [2.15 * jm, 2.42 * jm, .104 * k]), .035 * k)
    M.tambah(bebas(lambda P: f0(P) - renggang * k + .055 * k * ss((P[:, 1] - B.y_bahu - .080 * k) / (.050 * k)), lo, (hi[0], B.y_bahu + .16 * k, hi[2])), .030 * k)
    def lp(P):
        x, y, z = P[:, 0], P[:, 1], P[:, 2]; ph = np.arctan2(x, z - zn); q = ss((K.ye - 2.3 * jm - y) / (.10 * k)); w = .35 * derau(P / (.10 * k), seed); yy = (y - yl) / (.10 * k); rad = np.sin(ph * 6.2 + 1.3 * np.sin(ph * 2 + seed) + .5 * yy + 2 * w); ay = np.exp(-(ph / .55) ** 2) * np.sin((y - K.ye) / (.0125 * k) * 1.0 + 3.2 * np.cos(ph * 1.7) + 2 * w) * np.exp(-((y - yl - .012 * k) / (.045 * k)) ** 2)
        t = q * (.0042 * rad * ss((yl + .02 * k - y) / (.10 * k)) + .0030 * ay); a = (1 - q) * .0012 * np.sin((y - K.ye) / (.016 * k) + 2.4 * np.cos(ph) + 2 * w) * ss((np.abs(ph) - .8) / .5); return k * (t + a)
    M.geser(lp); cy = (dahi + dagu) / 2; ry = (dahi - dagu) / 2
    def muka(P): x, y = P[:, 0] / jm, K.y(P); e = (y - cy) / ry; rx = 1.94 - .42 * np.clip(-e, 0, 1) ** 1.6 - .16 * np.clip(e, 0, 1) ** 2; r = (np.abs(x / rx) ** 2.3 + np.abs(e) ** 2.3) ** (1 / 2.3); return np.where(P[:, 2] > K.zt - .1 * jm, (1 - r) * 1.7 * jm, -.05)
    def g(P): ph = np.arctan2(P[:, 0], P[:, 2] - zn); D_ = (B.y_bahu - yd) * (1 - .22 * np.sin(ph) ** 2 - .10 * (np.cos(ph) < 0) * np.cos(ph) ** 2) + .004 * k * np.sin(3 * ph + 1); return np.maximum(muka(P), (B.y_bahu - P[:, 1]) + 1.15 * np.sqrt(np.maximum(np.abs(P[:, 0]) - .15 * k, 0) ** 2 + (.02 * k) ** 2) - .023 * k - D_)
    def bw(P): W = B.bobot(P); r = o.r.idx; t = ss((P[:, 1] - yl + .01 * k) / (.07 * k)); u = ss((P[:, 1] - B.y_bahu - .025 * k) / (.055 * k)) * (1 - t); H = np.zeros_like(W); H[:, r['kepala']] = t; H[:, r['leher']] = u; return W * (1 - t - u)[:, None] + H
    def smb(V): return (g(V) < -.045 * k) & ((V[:, 1] > o.J['joint-neck'][1] - .02 * k) | (M.nilai(V, detail=False) < .002))
    gm = pasang_kain(o, nama, M, g, segitiga, kain(warna, kasar, motif, (lambda P, i: (np.abs(muka(P) + .008 * k), P.sum(1)), lambda P, i: (np.abs(g(P) + .012 * k), P[:, 0])), .05, k), B, res=.0058, tebal=.003, dalam=.014, bobot=bw, sembunyi=smb, lo=lo, hi=hi, halus_bobot=3)
    gm['menutupi'] = [x for x in o.garmen[:-1] if 'medan' in x and x['nama'] in ('baju', 'jas', 'rompi')]
    # ciput (dalaman) menutup celah di dahi
    if ciput:
        C = Medan().tambah(bebas(lambda P: Medan().tambah(tk).nilai(P) - .0035 * k, tk.lo + .02, tk.hi)); pasang_kain(o, 'ciput', C, lambda P: np.maximum(np.maximum(dahi - .42 - .10 * (P[:, 0] / jm) ** 2 - K.y(P), 0 - 1.) * jm, np.maximum((K.y(P) - dahi - 1.) * jm, (K.zt + .3 * jm - P[:, 2]))), 500, kain(ciput, .9, (), (), .04, k), B, res=.005, bobot=lambda P: np.eye(len(o.r.nama))[np.full(len(P), o.r.idx['kepala'])], kepadatan=.8)
    return gm

def kacamata(o, jenis='bulat', warna='#20201f', logam_=.0, tebal=.0016, lensa='#dfeaf0', tembus=.14, maju=.0, naik=.0, kasar=.35):
    """Kacamata: bingkai mengikuti letak mata, tangkai sampai telinga, lensa tipis bening."""
    K = getattr(o, 'K', None) or Kepala(o); jm = K.jm; k = o.mm * 1000; b = Bahan('kacamata', warna, kasar, logam_); L = Bahan('lensa', lensa, .04, 0., tembus=tembus, dua_sisi=True); tk = tengkorak(o); f = lambda P: Medan().tambah(tk).nilai(P); y0 = o.y_mata - .10 * jm + naik * jm; S, _ = sinar(f, np.array([[0, y0 + .15 * jm, .4], [jm, y0 - .8 * jm, .4], [jm * 1.9, y0, .4], [jm, y0 + .9 * jm, .4]]), np.array([[0, 0, -1.]])); zf = max(S[1, 2], S[3, 2] - .002, S[0, 2] - .010 * k, o.pusat_mata['kiri'][2] + o.r_mata * 1.08 + .004 * k) + (.0055 + maju) * k; P = {'bulat': lingkaran(.78 * jm, 28), 'oval': lingkaran(1, 28, (.88 * jm, .64 * jm)), 'kotak': poli_bulat([(-.86 * jm, -.52 * jm), (.80 * jm, -.58 * jm), (.90 * jm, .54 * jm), (-.84 * jm, .54 * jm)], .30 * jm, 6)}[jenis]; r = tebal * k; js = []; kp = o.r.idx['kepala']
    for sg in (1, -1):
        c = np.array([sg * 1.02 * jm, y0, zf]); lk = lambda q: np.column_stack([c[0] + sg * q[:, 0], c[1] + q[:, 1], c[2] - .035 * jm * (q[:, 0] / jm + .3) ** 2 * 4 * .35 - .06 * q[:, 1] ** 2 / jm]); R_ = lk(P); js.append(sapu(R_, lingkaran(r, 7), tutup=True)); m = np.vstack([R_, R_.mean(0)[None]]); n = len(R_); i = np.arange(n); FL = np.stack([i, (i + 1) % n, np.full(n, n)], 1); FL = FL if sg > 0 else FL[:, ::-1]; o.jala.append(Jala(m, FL, normal_jala(m, FL), L).kaku(kp)); eng = R_[np.argmax(R_[:, 0] * sg)] + (0, .16 * jm, 0); tl = K.telinga; te = np.array([sg * (tl[0][0] + .0035 * k), K.ye + (K.yt - .42) * jm, K.zt + .05 * jm]); g1 = np.array([sg * max(abs(eng[0]) + .004 * k, tl[0][0] * .985), eng[1] + .02 * jm, eng[2] - .012 * k]); T = [eng, eng * .3 + g1 * .7 + (sg * .002 * k, 0, .003 * k), g1, (g1 + te) / 2 + (sg * .002 * k, 0, 0), te, te + (0, -.35 * jm, -.40 * jm), te + (-sg * .001, -.95 * jm, -.55 * jm)]; T = T if not any(g['nama'] == 'kerudung' for g in o.garmen) else [eng, eng + (-sg * .0015 * k, 0, -.014 * k), eng + (-sg * .004 * k, 0, -.034 * k)]; js.append(pipa(T, r * .9, 6, 5))
    B1 = [(-.30 * jm, y0 + .12 * jm, zf - .002 * k), (0, y0 + .26 * jm, zf + .002 * k), (.30 * jm, y0 + .12 * jm, zf - .002 * k)]; js.append(pipa(B1, r, 7, 6)); q = gabung(js); q.bahan = b; o.jala.append(q.kaku(kp)); return b

def sarung_tangan(o, warna='#f2f0ea', sisi=('kanan', 'kiri'), panjang=.0, tebal=.0014, kasar=.8, manset=None, motif=None):
    """Sarung tangan: kulit tangan dicat dan digembungkan sedikit; manset menutup pergelangan."""
    B = o.B; k = B.k; w = lin(warna)
    if not hasattr(o, 'cat_tangan'): o.cat_tangan = {}
    for q in sisi:
        o.cat_tangan[q] = (w, kasar, motif); a, b, c = B.p[q]; u0 = 1.86 - panjang; W0 = o.Wb[:, [o.r.idx[n] for n in o.r.nama if n.endswith('_' + q) and n.startswith(('tangan', 'ibu', 'telunjuk', 'jari_', 'keling'))]].sum(1); NV = normal_jala(o.V, np.vstack([o.d['F'][o.d['G'] == 0][:, [0, 1, 2]], o.d['F'][o.d['G'] == 0][:, [0, 2, 3]]])); o.V = o.V + NV * (W0 * tebal * k)[:, None]; w_ = satuan(c - b); P0 = b + (c - b) * (u0 - 1); L = np.linalg.norm(c - b); f0 = luar(o, kepala=False)
        ps = []; ac = np.cross(w_, (0, 0, 1.))
        for t, e in ((u0 - 1, .0052), (u0 - 1 + .02, .0058), (.92, .0050), (1.0, .0040), (1.055, .0030)): r = keliling(o, b + (c - b) * t, w_, f0, acuan=ac, n=26, jauh=.09 * k, haluskan=1.6); cc = b + (c - b) * t; d = r - cc; rr = np.linalg.norm(d, axis=1, keepdims=True); ps.append(cc + d / rr * (rr + e * k))
        X = np.array(ps); n = X.shape[1]; V = X.reshape(-1, 3); i, j = np.meshgrid(np.arange(len(X) - 1), np.arange(n), indexing='ij'); a_, b_ = (i * n + j).ravel(), (i * n + (j + 1) % n).ravel(); F = np.vstack([np.stack([a_, b_, b_ + n], 1), np.stack([a_, b_ + n, a_ + n], 1)]); N = normal_jala(V, F); c0 = np.repeat(np.array([b + (c - b) * t for t in (u0 - 1, u0 - .98, .92, 1., 1.055)]), n, 0)
        if ((V - c0) * N).sum() < 0: F = F[:, ::-1].copy(); N = -N
        m, f_, uv = uv_buka(V, F, N); J, W = empat(B.bobot(V)); ek = keliman_uv(V, F, N, m, f_, .003 * k, .010 * k, pilih=lambda C: np.linalg.norm(C - P0, axis=1) < .06 * k); ek['J'], ek['W'] = J[m][ek['asal']], W[m][ek['asal']]; ct = polos(manset or warna, kasar, 0., .05, .01)
        o.garmen.append(dict(nama='manset_' + q, sembunyi=None, jala=[dict(j=Jala(V[m], f_, N[m], None, None, J[m], W[m]), cat=ct, uv=uv, ekor=ek)]))

def tekan_lapis(o, atas, V, dalam=.012, lebar=.040):
    """Tekan titik V (lapisan dalam) agar selalu berada 'dalam' di bawah permukaan pakaian atas; melandai dari 0 di tepi pakaian sampai penuh sejauh 'lebar', jadi tepinya tidak berubah."""
    k = o.B.k; gv = atas['g'](V); m = gv < 0
    if not m.any(): return V
    q = V[m]; d = atas['medan'].nilai(q, detail=False); a = np.maximum(d + dalam * k * ss(-gv[m] / (lebar * k)), 0) * (d < .03 * k); V = V.copy(); V[m] = q - atas['medan'].normal(q, detail=False) * np.minimum(a, dalam * k * 1.5)[:, None]; return V
def rapikan_lapis(o):
    """Beri jarak antarlapisan (baju di bawah jas, celana di bawah baju, kaus kaki di bawah sepatu, baju di bawah kerudung, kulit di bawah semuanya) supaya tidak saling menembus saat bergerak."""
    k = o.B.k; M = [g for g in o.garmen if 'medan' in g and 'g' in g]; pas = []
    for g in M:
        pas += [(g, d, .012, .040) for d in g.get('menutupi', []) if d.get('jala')]
        if g['nama'] == 'sepatu': pas += [(g, d, .0045, .010) for d in M if d['nama'] == 'kaus_kaki']
    for g, d, dl, lb in pas:
        for b in d['jala']:
            b['j'].V = tekan_lapis(o, g, b['j'].V, dl, lb)
            if b.get('ekor'): b['ekor']['V'] = tekan_lapis(o, g, b['ekor']['V'], dl, lb)
    for g in o.garmen:                                            # baju di bawah daun kerah ditekan supaya tidak muncul di atas kerah
        if not g['nama'].startswith('kerah') or 'medan' in g: continue
        for d in M:
            if d['nama'] not in ('baju', 'jas'): continue
            K_ = g['jala'][0]['j']; dk = d['medan'].nilai(K_.V, detail=False); m = (dk > .0008 * k) & ((K_.N * d['medan'].normal(K_.V, detail=False)).sum(1) > .2) & (np.abs(np.arctan2(K_.V[:, 0], K_.V[:, 2] - o.J['joint-neck'][2])) > np.radians(48)) # bukaan depan kerah dibiarkan
            if not m.any(): continue
            T_, N_ = cKDTree(K_.V[m]), K_.N[m]
            for b in d['jala']:
                V = b['j'].V; r, i = T_.query(V, distance_upper_bound=.016 * k); q = np.isfinite(r); e = V[q] - T_.data[i[q]]; dn = (e * N_[i[q]]).sum(1); dt = np.sqrt(np.maximum(r[q] ** 2 - dn ** 2, 0)); a = np.clip(dn + .0095 * k, 0, .012 * k) * (dt < .0075 * k); V = V.copy(); V[q] -= N_[i[q]] * a[:, None]; b['j'].V = V
    V0 = o.V.copy(); hm = np.minimum(np.abs(o.V[:, None] - np.array([o.r.pos['tangan_' + q] for q in SISI])[None]).max(2).min(1) / (.10 * k), 1) # tangan tidak diubah
    for g in M:
        if not g['nama'].startswith(('sarung', 'kerudung', 'rambut', 'janggut', 'topi')): V1 = tekan_lapis(o, g, V0, .0085 if g['nama'] in ('baju', 'jas', 'rompi') else .002 if g['nama'] == 'kaus_kaki' else .0045, .024 if g['nama'] in ('baju', 'jas', 'rompi') else .016); o.V = o.V + (V1 - V0) * ((hm > .99) & (o.V[:, 1] < o.J['joint-neck'][1] - .005 * k))[:, None] # kepala, wajah, dan tangan tidak pernah diubah
def kerah_rebah(o, nama_baju, y_ujung, lebar=.046, warna='#ffffff', kasar=.86, nama='kerah_rebah', tebal=.0042, angkat=.0042, tutup_tepi=.009):
    """Kerah jas yang rebah mengelilingi leher: satu lembar mengikuti tepi leher pakaian dari takik kelepak kanan, lewat tengkuk, ke takik kiri."""
    k = o.B.k; zn = o.J['joint-neck'][2]; L = tepi_leher(o, nama_baju); L = np.roll(L, -int(np.argmin(L[:, 1] - .3 * L[:, 2])), 0); m = np.flatnonzero((L[:, 1] > y_ujung) | (L[:, 2] < zn)); P = L[m[0]:m[-1] + 1]; s_ = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; t = np.linspace(0, s_[-1], 40); P = np.stack([_g1(np.interp(t, s_, P[:, c]), 1.3, mode='nearest') for c in range(3)], 1); M = next(g for g in o.garmen if g['nama'] == nama_baju)['medan']; T = satuan_baris(np.gradient(P, axis=0)); r = satuan_baris((P - (0, 0, zn)) * (1, 0, 1)); N = M.normal(P + r * .012 * k, h=.004, detail=False); D = satuan_baris(np.cross(N, T)); D = D * np.sign((D * r).sum(1))[:, None]; D = np.stack([_g1(D[:, c], 2., mode='nearest') for c in range(3)], 1)
    return lilit(o, P + D * (lebar / 2 - tutup_tepi) * k, lebar, kain(warna, kasar, (), (), .04, k), nama, f=luar(o), angkat=angkat, tebal=tebal, tutup=False, pusat_z=zn, langkah=.008, mulus=1.1, bayang=False, sinari=False)
def pangkas_rambut(o, jala, sela=.0022):
    """Tekan rambut yang berada di balik topi ke dalam topi (dan tepat di bawah tepinya dirampingkan) supaya tidak menembus."""
    from embreex import rtcore_scene as rs; from embreex.mesh_construction import TriangleMesh
    K = o.K; k = o.mm * 1000; c = np.array([0, K.ye + 1.0 * K.jm, K.zt]); sc = rs.EmbreeScene(); [TriangleMesh(sc, j.V[j.F].astype(np.float32)) for j in jala]; tk = Medan().tambah(tengkorak(o))
    def batas(V): D_ = satuan_baris(V - c); q = np.asarray(sc.run(np.tile(c, (len(V), 1)).astype(np.float32), D_.astype(np.float32), dists=np.full(len(V), .16 * k, np.float32), query='DISTANCE')); return np.where((q > 0) & (q < .159 * k), q, 9.)
    def tekan(V):
        r = np.linalg.norm(V - c, axis=1); b = batas(V) - sela * k
        for h in (.003, .006, .009, .012, .015): b = np.minimum(b, batas(V + (0, h * k, 0)) - sela * k + h * k * .45)
        s = np.minimum(r, b) / r; return np.where((s < 1)[:, None], c + (V - c) * s[:, None], V)
    for g in o.garmen:
        if g['nama'] == 'rambut':
            for b in g['jala']:
                b['j'].V = tekan(b['j'].V)
                if b.get('ekor'): b['ekor']['V'] = tekan(b['ekor']['V'])
def buang_tertutup(o):
    """Buang segitiga pakaian dalam yang sepenuhnya tertutup lapisan luar."""
    rapikan_lapis(o)
    for g in o.garmen:
        ig = next(i for i, x in enumerate(o.garmen) if x is g)
        for d in (list(g['menutupi']) + [dict(x, di_bawah=1) for x in o.garmen[:ig] if 'medan' not in x and not x['nama'].startswith(('rambut', 'kerudung', 'manset'))] if g.get('menutupi') else []):
            for b in d.get('jala', []):
                j = b['j']
                if 'di_bawah' in d:                               # tekan bagian yang masuk ke bawah lapisan luar
                    for Q in [j] + ([b['ekor']] if b.get('ekor') else []):
                        V_ = Q.V if hasattr(Q, 'V') else Q['V']; mk = g['g'](V_) < .001 * o.B.k; dd = g['medan'].nilai(V_, detail=False); mk &= dd < .015 * o.B.k
                        if mk.any(): V2 = V_.copy(); V2[mk] -= g['medan'].normal(V_[mk], detail=False) * np.maximum(dd[mk] + .0045 * o.B.k, 0)[:, None]; (setattr(Q, 'V', V2) if hasattr(Q, 'V') else Q.__setitem__('V', V2))
                t = (g['g'](j.V) < -(.030 if 'di_bawah' not in d else .004) * o.B.k) & (g['medan'].nilai(j.V, detail=False) < (.0005 if 'di_bawah' not in d else .012)); F = j.F[~t[j.F].all(1)]
                if len(F) == len(j.F) or len(F) == 0: continue
                pk = np.zeros(len(j.V), bool); pk[F] = True; b['j'] = Jala(j.V, F, j.N, j.bahan, j.UV, j.J, j.W, j.C)
                if b.get('ekor'): e = b['ekor']; n0 = len(j.V); H = e['F']; ok = np.where(H < n0, pk[np.minimum(H, n0 - 1)], pk[e['asal'][np.maximum(H - n0, 0)]]).all(1); e = dict(e); e['F'] = H[ok]; b['ekor'] = e

def kemeja(o, warna='#5d8fd0', lengan=.62, dalam=.006, masuk=True, saku_=('kiri',), kancing_='#f2efe6', kerah_=True, warna_kerah=None, warna_plaket=None, tutup_saku=False, buka=6., pundak=None, motif=(), manset=None, jatuh=(.007, .036), y_hem=None, nama='baju', kasar=.88, logam_kancing=0., tinggi_kerah=.028, jahit=(), jarak_kancing=.078, relief=None, **kw):
    """Kemeja lengkap: plaket depan, kancing, kerah, saku dada, manset, tali pundak."""
    B = o.B; k = B.k; pl = lambda P, B_: .0013 * k * np.clip((.0165 * k - np.abs(P[:, 0])) / (.002 * k), 0, 1) * (P[:, 2] > 0) + (relief(P, B_) if relief else 0.); L = np.linalg.norm(B.p['kiri'][1] - B.p['kiri'][0]); mt = list(motif)
    if warna_plaket: mt.append((lambda P, i: np.where(P[:, 2] > 0, np.abs(P[:, 0]) - .0165 * k, 1.), warna_plaket))
    if manset: mt.append((lambda P, i: np.where(B.aw(P) > .5, (lengan - .045 / L * k - B.lengan(P)[0]) * L, 1.), manset))
    j = [lambda P, i: (np.abs(np.abs(P[:, 0]) - .0130 * k) + 9 * (P[:, 2] < 0), P[:, 1])] + list(jahit)
    if lengan > 1.5: j.append(lambda P, i: (np.where(B.aw(P) > .5, np.abs((B.lengan(P)[0] - lengan) * L + .052 * k), 1.), P[:, 1]))
    g = atasan(o, warna, lengan=lengan, leher=('bulat', dalam), masuk=masuk, ujung_lengan=kw.pop('ujung_lengan', .010 if lengan < 1 else .0), motif=mt, jahit=j, relief=pl, y_hem=y_hem, nama=nama, kasar=kasar, **kw); yk = o.J['joint-l-clavicle'][1] + .02 * k - dalam * k
    if kerah_: kerah(o, warna_kerah or warna, tinggi=tinggi_kerah, jatuh=jatuh, depan=dalam + .004, buka=buka, kasar=kasar); yk = o.titik_kerah[2][1]
    y0 = B.y_pinggang + .05 * k if masuk else (y_hem or B.y_pinggul - .055 * k) + .07 * k; ys = np.arange(yk - .042 * k, y0, -jarak_kancing * k); f = luar(o)
    if kancing_: kancing(o, [(0, y) for y in ys], warna=kancing_, logam_=logam_kancing, f=f)
    for q in saku_: saku(o, SISI[q] * .078 * k, B.y_dada + .045 * k, warna=warna_kerah if False else warna, tutup=tutup_saku, f=f, kasar=kasar)
    if tutup_saku and kancing_: kancing(o, [(SISI[q] * .078 * k, B.y_dada + .045 * k - .022 * k) for q in saku_], r=.005, warna=kancing_, logam_=logam_kancing)
    if pundak:                                                    # tali pundak (epolet): (warna, [(jarak, lebar, warna), ...])
        for sg in (-1, 1): lencana_pundak(o, sg, pundak[0], pundak[1] if len(pundak) > 1 else (), f)
    return g
def lencana_pundak(o, sg, warna, garis_=(), f=None):
    """Tali pundak (epolet) dari tepi luar kerah sampai ujung bahu, jatuh mengikuti bahu."""
    B = o.B; k = B.k; f = f or luar(o); zc = B.p['kiri'][0][2] + .002 * k; V = [b['j'].V for g in o.garmen if g['nama'].startswith('kerah') for b in g['jala']]; V = np.vstack(V) if V else np.zeros((0, 3)); m = (np.abs(V[:, 2] - zc) < .024 * k) & (V[:, 0] * sg > 0) if len(V) else []; xa = max(.068 * k, np.abs(V[m, 0]).max() + .002 * k) if np.any(m) else .068 * k; xb = max(.150 * k, xa + .060 * k)
    mt = [(lambda P_, i, a=a, h=h: np.abs(np.abs(P_[:, 0]) - xb + a * k) - h * k / 2, w_, .35, .8) for a, h, w_ in garis_]; T = muka(o, f, [(sg * x, zc) for x in np.linspace(xa, xb, 7)], (0, 1, 0)); return lilit(o, T, lambda u: .036 + .008 * u, kain(warna, .8, mt, (), .05, k), 'pundak', f=f, angkat=.0012, tebal=.0032, tutup=False, pusat_z=zc, langkah=.006, mulus=.9, bayang=False, tepat=True)

def lapel(o, yv, x_atas=.066, y_atas=None, lebar=.056, warna='#ffffff', f=None, takik=.62, nama='lapel', lereng_=None, kasar=.86, motif=(), tebal=.0030, jahit=True):
    """Kelepak jas di kedua sisi bukaan V. yv = tinggi ujung V."""
    B = o.B; k = B.k; f = f or luar(o); yt = (B.y_bahu + .045 * k) if y_atas is None else y_atas; xa = x_atas * k; w = lebar * k; H = yt - yv; yn = yv + H * takik
    for sg in (-1, 1):
        e = lambda t: np.array([-.004 * k + (xa + .004 * k) * t ** 1.08, yv + H * t]); T = (yn - yv) / H; dalam_ = [e(t) for t in np.linspace(0, T + .12, 7)]; lu = [e(T + .10) + (w * .30, 0), e(T + .06) + (w * .64, 0), e(T) + (w * 1.24, .012 * k), e(T * .72) + (w * .98, 0), e(T * .38) + (w * .55, 0)]; K_ = np.array(dalam_ + lu) * (sg, 1); tempelan(o, K_, warna, tebal, kasar, motif=motif, f=f, nama=nama, angkat=.0016, halus=7, jarak=.010, jahit=jahit)

def jas(o, warna='#f4f3ee', y_hem=None, yv=None, lengan=1.9, lapis=(), jarak=.006, longgar=.022, kembang=.02, lebar_lapel=.052, kancing_='#d8d4c8', saku_=True, saku_dada=True, buka=0., nama='jas', ikut=.35, belah_belakang=True, kasar=.86, motif=(), segitiga=4200, lapel_=True, ujung_lengan=.008, relief=None, logam_kancing=0., tebal=.0125, tumpang=.012, warna_lapel=None, n_kancing=3, **kw):
    """Jas/jas laboratorium terbuka-V dengan kelepak, saku, kancing. buka > 0 = bagian depan terbuka selebar itu di bawah V."""
    B = o.B; k = B.k; yh = B.pk['kiri'][1][1] + .10 * k if y_hem is None else y_hem; yv = B.y_dada - .03 * k if yv is None else yv; ys = B.y_bahu + .05 * k; sl = (ys - yv) / (.066 * k)
    def ptl(P, B_):
        x, y, z = P[:, 0], P[:, 1], P[:, 2]; d = np.full(len(P), -1.)
        if buka: w = (buka * ss((yv - y) / (.25 * k)) + .004) * k; d = np.where((z > 0) & (y < yv + .02 * k), w - np.abs(x), -1.)
        if belah_belakang and y_hem is None: d = np.maximum(d, np.where((z < 0) & (y < B.y_sela - .02 * k), .003 * k + .010 * k * ss((B.y_sela - y) / (.3 * k)) - np.abs(x), -1.))
        return d
    pl = lambda P, B_: .0022 * k * np.clip((P[:, 0] + tumpang * k) / (.0025 * k), 0, 1) * (1 - ss((P[:, 0] - .012 * k) / (.05 * k))) * (P[:, 2] > 0) * ss((yv - .005 * k - P[:, 1]) / (.03 * k)) * (0. if buka else 1.) + (relief(P, B_) if relief else 0.)
    g = atasan(o, warna, lengan=lengan, leher=('v', o.J['joint-l-clavicle'][1] / k - yv / k, sl), y_hem=yh, tebal=tebal, longgar=longgar, ikut=ikut, kembang=kembang, ujung_lengan=ujung_lengan, motif=motif, lapis=lapis, jarak_lapis=jarak, bobot=B.bobot_rok, potong_lain=ptl, nama=nama, segitiga=segitiga, relief=pl, kasar=kasar, tinggi_leher=.0, **kw); f = luar(o)
    if lapel_: lapel(o, yv, .064, ys - .006 * k, lebar_lapel, warna_lapel or warna, f, nama=nama + '_lapel', kasar=kasar); H_ = ys - .006 * k - yv; kerah_rebah(o, nama, yv + H_ * .70, warna=warna_lapel or warna, nama=nama + '_kerah', kasar=kasar)
    if kancing_ and n_kancing: kancing(o, [(.002 * k if buka == 0 else -(buka + .016) * k, yv - .028 * k - i * .105 * k) for i in range(n_kancing)], r=.0080, warna=kancing_, f=f, logam_=logam_kancing)
    if saku_: [saku(o, sg * .125 * k, B.y_pinggang - .075 * k, .135, .155, warna, f=f, bobot=B.bobot_rok, lancip=.0, nama=nama + '_saku', kasar=kasar) for sg in (-1, 1)]
    if saku_dada: saku(o, .092 * k, B.y_dada + .055 * k, .095, .105, warna, f=f, lancip=.0, nama=nama + '_saku2', kasar=kasar)
    return g

def rompi(o, warna='#e8641c', lapis=(), v=.13, y_hem=None, buka=.0, tebal=.013, motif=(), jahit=(), kasar=.86, longgar=.018, ikut=.3, nama='rompi', segitiga=2600, relief=None, resleting='#33363b', jarak=.006, lereng_v=1.7, ketiak=.30, **kw):
    """Rompi tanpa lengan di atas baju, leher V, belahan depan beresleting atau terbuka (buka = setengah lebar)."""
    B = o.B; k = B.k; yv = o.J['joint-l-clavicle'][1] - v * k; mt = list(motif)
    if resleting and not buka: mt.append((lambda P, i: np.where(P[:, 2] > 0, np.abs(P[:, 0]) - .0042 * k, 1.), resleting, .5, .3))
    rl = lambda P, B_: (-.0014 * k * np.exp(-(P[:, 0] / (.006 * k)) ** 2) * (P[:, 2] > 0) if not buka else 0.) + (relief(P, B_) if relief else 0.); pt = (lambda P, B_: np.where((P[:, 2] > 0) & (P[:, 1] < yv + .10 * k), buka * k * (.4 + .6 * ss((yv + .02 * k - P[:, 1]) / (.12 * k))) - np.abs(P[:, 0]), -1.)) if buka else None
    return atasan(o, warna, lengan=0., leher=('v', v, lereng_v), y_hem=y_hem, tebal=tebal, longgar=longgar, ikut=ikut, kembang=.004, motif=mt, jahit=jahit, lapis=lapis, jarak_lapis=jarak, nama=nama, segitiga=segitiga, relief=rl, potong_lain=pt, kasar=kasar, ketiak=ketiak, **kw)

def reflektor(o, garis_, warna='#d9dde0', kasar=.28):
    """Motif pita pantul untuk rompi: garis_ = [(y, tinggi)] datar + dua pita tegak di pundak bila ada ('tegak', x, lebar)."""
    k = o.B.k; out = []
    for g in garis_:
        if g[0] == 'tegak': out.append((lambda P, i, x=g[1], w=g[2]: np.abs(np.abs(P[:, 0]) - x * k) - w * k / 2, warna, kasar, .35))
        else: out.append((lambda P, i, y=g[0], h=g[1]: np.abs(P[:, 1] - y) - h * k / 2, warna, kasar, .35))
    return out

def tali_leher(o, warna='#b5322c', lebar=.014, y_bawah=None, kartu=('#ffffff', .062, .088), f=None, gambar=None, tebal=.0016, melingkar=None, pita_=True):
    """Tali kartu pengenal/peluit di leher dengan kartu di ujungnya."""
    B = o.B; k = B.k; f = f or luar(o, tempel=True); yb = (B.y_dada - .03 * k) if y_bawah is None else y_bawah; zn = o.J['joint-neck'][2]; yl = o.J['joint-neck'][1]; T = [(-.004 * k, yb, .2), (-.036 * k, (yb + B.y_bahu) / 2, .17), (-.070 * k, B.y_bahu + .035 * k, zn + .060 * k), (-.072 * k, yl + .012 * k, zn - .025 * k), (0, yl + .010 * k, zn - .085 * k)]; T = T + [(-x, y, z) for x, y, z in T[:-1][::-1]]; pita_ and pita(o, T, lebar, tebal, warna, f=f, naik=.0014, nama='tali_leher', rapat=1.5, sinari=True, pusat_z=zn)
    if kartu: S, N = di_depan(o, [(0, yb - kartu[2] * k * .5)], f); w, h = kartu[1] * k, kartu[2] * k; a = kartu[0]; tempelan(o, poli_bulat([(-w / 2, yb - h), (w / 2, yb - h), (w / 2, yb + .004 * k), (-w / 2, yb + .004 * k)], .005 * k), a, .002, .3, motif=gambar(yb, h, w) if gambar else [(lambda P, i: np.maximum(np.abs(i['ab'][:, 0]) - w * .22, np.abs(i['ab'][:, 1] - yb + h * .40) - h * .16), '#9fb3c4'), (lambda P, i: np.maximum(np.abs(i['ab'][:, 0]) - w * .34, np.abs(i['ab'][:, 1] - yb + h * .72) - h * .025), '#5b6670'), (lambda P, i: np.maximum(np.abs(i['ab'][:, 0]) - w * .24, np.abs(i['ab'][:, 1] - yb + h * .82) - h * .02), '#8b959d')], jahit=False, f=f, halus=30, angkat=.003, nama='kartu')
