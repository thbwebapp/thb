# baju.py - pakaian: atasan, kimono + kerah, kain tipis terbuka (haori, jaket, jubah), rok, celana, sabuk, syal, tali, pelindung
from bagian import *; from halus3d import potong_di
import scipy.sparse as sp

# ================================================================= tali kepang, cincin badan, lempeng kain
def kepang_tali(P, r, acuan, lilit=80, m=5, tutup=False, ujung=True):
    """tali dua untai saling melilit sepanjang jalur P; r = jari-jari; acuan(p) = arah luar; lilit = putaran per meter"""
    m = min(m, 4) if RINGAN else m
    J = []; P = np.asarray(P, float); q = np.r_[P, P[:1]] if tutup else P; pj = np.r_[0, np.cumsum(np.linalg.norm(np.diff(q, axis=0), axis=1))]; L_ = pj[-1]; k = max(2, round(L_ * lilit)); t = np.gradient(q, axis=0); t /= np.linalg.norm(t, axis=1, keepdims=True); o = np.array([acuan(p) for p in q]); s = np.cross(t, o); s /= np.linalg.norm(s, axis=1, keepdims=True); o = np.cross(s, t)
    nn_ = int(k * (1.7 if RINGAN else 2.6)); u = np.linspace(0, L_, nn_ + 1); f = lambda M: np.stack([np.interp(u, pj, M[:, i]) for i in range(3)], 1); Q, S_, O_ = f(q), f(s), f(o)
    for h in (0, math.pi): a = TAU * k * u / L_ / 2 + h; X = Q + (S_ * np.cos(a)[:, None] + O_ * np.sin(a)[:, None]) * r * .62; J.append(pipa(X[:-1] if tutup else X, r * .66, m=m, acuan=acuan, tutup=tutup, halus=False, ujung=ujung))
    return gabung(*J)
keluar = lambda p: A(p[0], 0, p[2]) / max(np.hypot(p[0], p[2]), 1e-9)
def cari_luar(f, c, d, lo=.005, hi=.30):
    """jarak dari c searah d sampai permukaan bentuk f"""
    for _ in range(26): md = (lo + hi) / 2; lo, hi = (md, hi) if f((c + d * md)[None])[0] < 0 else (lo, md)
    return lo
def keliling(f, y, g=0.0, n=48, c=(0, 0), dari=0, sampai=TAU, tutup=True):
    """titik mengelilingi bentuk f pada tinggi y (angka atau fungsi(sudut)), berjarak g dari permukaannya; sudut 0 = depan"""
    return np.array([(lambda C, d: C + d * (cari_luar(f, C, d) + g))(A(c[0], y(t) if callable(y) else y, c[1]), A(math.sin(t), 0, math.cos(t))) for t in np.linspace(dari, sampai, n, endpoint=not tutup)])
def cincin(f, ys, gs, nt=56, **k):
    """pita melingkar bentuk f: ys = tinggi tiap baris (atas ke bawah), gs = jarak dari permukaan; baris pertama dan terakhir dengan gs negatif menutup tepinya"""
    V = np.array([keliling(f, y, g, nt, **k) for y, g in zip(ys, gs)]).reshape(-1, 3); T = kisi(len(ys), nt, True); th = np.linspace(0, TAU, nt, endpoint=False); return V, pal(V - V.mean(0), T), np.stack([np.tile(th / TAU, len(ys)), np.repeat(ys, nt)], 1)
def lempeng(poli, z, tebal, bulat=.004, halus=2, simpul=0):
    """lempeng dari garis luar 2D (x, y) pada bidang z (angka atau fungsi(x, y)): simpul pita, hiasan, lencana"""
    q0 = np.array(poli, float); g = poli2(halus2(q0, halus) if halus else q0); zf = z if callable(z) else (lambda x, y: z)
    def f(P): x, y = P[..., 0], P[..., 1]; q = g(x, y) + bulat; u = np.abs(P[..., 2] - zf(x, y)) - (tebal / 2 - bulat); return np.minimum(np.maximum(q, u), 0) + np.hypot(np.maximum(q, 0), np.maximum(u, 0)) - bulat
    a, b = q0.min(0) - .01, q0.max(0) + .01; Z = [zf(*p) for p in (a, b, (a[0], b[1]), (b[0], a[1]), (a + b) / 2)]; return Bentuk(f, (a[0], a[1], min(Z) - tebal - .02), (b[0], b[1], max(Z) + tebal + .02))

# ================================================================= bobot baju
def w_atasan(V, sampai_kain=False, pinggang=(.815, .955)):
    """badan + kedua lengan; lengan hanya berpengaruh di dekat lengan supaya sisi badan tidak ikut tertarik"""
    W = np.where((V[:, 0] <= 0)[:, None], w_lengan(V, -1), w_lengan(V, 1)); ln = np.min([kapsul(SENDI[n][0], SENDI[n][0] + ARAH[n] * .38, .048, .040)(V) for n, _ in SISI], 0); return campur(w_kain(V) if sampai_kain else w_batang(V, *pinggang), W, sst(np.abs(V[:, 0]), .05, .09) * sst(torso(V) - ln, -.030, .012))
def lengan_bentuk(sd, sampai=.36, r0=.050, r1=.040, dari=-.02):
    """tabung lengan: sampai = panjang dari bahu (.12 pendek, .205 siku, .36 pergelangan)"""
    n = "kanan" if sd < 0 else "kiri"; b = SENDI[n][0]; d = ARAH[n]; return kapsul(b + d * dari, b + d * sampai, r0, r1).dan(medan(lambda P: (P - b) @ d - sampai, tuple(b - .5), tuple(b + .5)))

# ================================================================= atasan sederhana: kaus, kemeja, tunik
def atasan(warna="atasan", perempuan=True, longgar=.002, lengan=.36, r0=.050, r1=.040, y_bawah=.80, y_leher=1.150, leher="bulat", nt=5200, pinggang=0.0):
    """Baju menempel badan. lengan = panjang lengan baju (0 = tanpa, .12 pendek, .36 panjang); leher: "bulat" | "v" | "tegak"."""
    b = dada_(perempuan, longgar)
    if pinggang: b = b.atau(kerucut([(y_bawah - .01, .128 + pinggang, .110 + pinggang, .004), (.90, .114, .100, .008)]), .03)
    if lengan:
        for n, sd in SISI: b = b.atau(lengan_bentuk(sd, lengan, r0, r1, 0 if perempuan else .015), .03)
    if leher == "tegak": b = b.atau(kapsul((0, 1.12, -.006), (0, 1.190, -.010), .058, .054), .02); y_leher = max(y_leher, 1.196)
    atas_ = (lambda P: P[..., 1] - (y_leher + .012 * sst(-P[..., 2], -.03, .05) - (.060 * np.clip(1 - np.abs(P[..., 0]) / .050, 0, 1) * (P[..., 2] > .02) if leher == "v" else 0) + .10 * sst(np.abs(P[..., 0]), .070, .095))); lub = kapsul((0, 1.10, -.008), (0, 1.32, -.012), .0455 if leher != "tegak" else .0470)
    b = b.dan(medan(lambda P: mx(atas_(P), y_bawah - P[..., 1]), (-1, y_bawah, -1), (1, 1.25, 1))).kurang(lub); V, T, N = sdf(b, .0046, nt, .021); return bagian(warna if not TK.POLOS.get(warna) else "atasan", V, T, N, rapikan(w_atasan(V), T, 5), warna, rapat=1.1)
def bentuk_atasan(**k): return dada_(k.get("perempuan", True), k.get("longgar", .002))
def manset(warna, s=.345, r=.043, lebar=.030):
    """gelang kain di ujung lengan; s = jarak dari bahu"""
    for n, sd in SISI: b, d = SENDI[n][0], ARAH[n]; p = b + d * s; o = NORM[n]; jaring("manset", putar_jaring([(r - .010, -lebar / 2), (r, -lebar / 2), (r + .0015, -lebar / 4), (r + .0015, lebar / 4), (r, lebar / 2), (r - .010, lebar / 2)], p, 22, arah(d)), lambda V, sd=sd: w_lengan(V, sd), warna, 40, garis=.0012)

# ================================================================= kimono: kerah silang + kain dalam
def jarak_garis(P, a, b):                                                 # jarak bertanda (kiri +) ke garis a->b di bidang XY
    a, b = A(*a), A(*b); d = (b - a) / np.linalg.norm(b - a); return (P[..., 0] - a[0]) * -d[1] + (P[..., 1] - a[1]) * d[0]
XV = 1.103                                                              # titik silang kerah
L_ats = ((.041, 1.168), (0, XV), (-.068, .975))                       # kerah luar (sisi kiri tokoh, menutup di atas)
def d_ats(P): return np.where(P[..., 1] > XV, jarak_garis(P, (.041, 1.168), (0, XV)), jarak_garis(P, (0, XV), (-.068, .975)))        # + = sisi kain (kiri tokoh)
def d_bwh(P): return -jarak_garis(P, (-.041, 1.168), (.030, 1.0555))                                                                     # + = sisi kanan tokoh
def buka_v(P, ins=0.0): return mn(d_ats(P), d_bwh(P)) - ins                # < 0 = di luar kain (bukaan V): kain ada bila salah satu > 0
def buka_V(P, ins=0.0): return -mx(d_ats(P) + ins, d_bwh(P) + ins)          # < 0 = ada kain
dada = dada_(True, datar=True)
leher_lubang = kapsul((0, 1.10, -.008), (0, 1.30, -.010), .0455)
def depan(P): return sst(P[..., 2], -.015, .035)
def tinggi_kerah(P, t): return t + .022 * sst(-P[..., 2], -.03, .06)
def kimono_f(P): v = np.where(P[..., 2] > .0, buka_V(P, -.004), -1); return mx(dada(P), v, P[..., 1] - 1.166, .80 - P[..., 1])
def kerah(ofs, d_, lebar, y0, tk, ins):
    def f(P):
        x, y, z = P[..., 0], P[..., 1], P[..., 2]; g = d_(P) + ins; dp = mx(-g, g - lebar); bk = mx(1.140 - (.010 if ins else 0) - y - .02 * 0, -1); m = np.where(z > .012, dp, np.where(z > -.02, mn(mx(dp, -1), mx(1.150 - y, -d_(P) - .02)), bk)); s = 1 if d_ is d_ats else -1; sisi_ = np.where(z > -.02, -s * x - (.075 if 1 else 0), -1); m = (mx(m, np.where((z > .0) & (y < XV + .01), d_bwh(P) - .006, -1)) if ins else m) if d_ is d_ats else mx(m, np.where(z > .0, d_ats(P) - .012, -1)); m = np.where(z < .020, mx(m, np.abs(x) - .076), m); return mx(dada(P) - ofs, m, y - tinggi_kerah(P, tk), y0 - y, np.where((z > .0) & (y > XV + .002), -s * x, -1))
    return medan(f, (-.12, y0, -.10), (.12, 1.215, .16)).kurang(leher_lubang)
def kimono(warna="kimono_atas", warna_kerah="kerah", warna_dalam="juban", lengan=(.115, .03)):
    """atasan kimono berkerah silang (kiri di atas kanan). lengan = panjang lengan dalam (kiri, kanan) dari bahu; pakai (.36, .36) bila tidak memakai haori"""
    kim = medan(kimono_f, (-.17, .80, -.12), (.17, 1.18, .15))
    for (n, sd), l in zip(SISI, (lengan[1], lengan[0])): b1 = SENDI[n][0]; d = ARAH[n]; kim = kim.atau(kapsul(b1 - d * .02, b1 + d * l, .048, .046), .03)
    V, T, N = sdf(kim.kurang(leher_lubang), .0046, 4600, .021); bagian("kimono_atas", V, T, N, rapikan(w_atasan(V), T, 5), warna, rapat=1.15)
    for nm, ofs, d_, lb, y0, tk, ins, w in (("juban_kanan", .0012, d_bwh, .030, 1.086, 1.178, .0105, warna_dalam), ("juban_kiri", .0030, d_ats, .030, 1.086, 1.178, .0105, warna_dalam), ("kerah_kanan", .0050, d_bwh, .034, 1.02, 1.170, 0, warna_kerah), ("kerah_kiri", .0085, d_ats, .036, .975, 1.170, 0, warna_kerah)):
        V, T, N = sdf(kerah(ofs, d_, lb, y0, tk, ins), .0023, 2600); W = campur(satu(len(V), "badan"), satu(len(V), "kepala"), sst(V[:, 1], 1.15, 1.23) * .30); bagian(nm, V, T, N, W, w, rapat=1.6, sisi=d_, ins=ins, garis=.0013)

# ================================================================= kain melingkar: rok, bawahan kimono, jubah bawah
def tabung_kain(Y0, hem, prof, tebal, nt=72, ny=11, lipat=None, tajam=180):
    """kain melingkar badan dua lapis (luar + dalam); hem(th) = tinggi ujung; prof = [(y, a, b, zc)]"""
    th = np.linspace(0, TAU, nt, endpoint=False); Y, a_, b_, z_ = map(list, zip(*prof)); V, U = [], []
    for s in (0, 1):
        for v in np.linspace(0, 1, ny):
            y = Y0 + (np.array([hem(t) for t in th]) - Y0) * v; a, b, z = interp(y, Y, a_), interp(y, Y, b_), interp(y, Y, z_); g = (lipat(th, y, v) if lipat else 0) - s * tebal; V.append(np.stack([(a + g) * np.sin(th), y, z + (b + g) * np.cos(th)], 1)); U.append(np.stack([th / TAU, np.full(nt, v + 2 * s)], 1))
    V = np.concatenate(V); U = np.concatenate(U); a = kisi(ny, nt, True); b = a + ny * nt; k = (ny - 1) * nt; rim = [(k + j, k + (j + 1) % nt, k + ny * nt + (j + 1) % nt) for j in range(nt)] + [(k + j, k + ny * nt + (j + 1) % nt, k + ny * nt + j) for j in range(nt)]
    f = np.cross(V[a[:, 1]] - V[a[:, 0]], V[a[:, 2]] - V[a[:, 0]]); m = V[a].mean(1) * [1, 0, 1]; ok = np.einsum("ij,ij->i", f, m).sum() > 0; a, b = (a, b[:, ::-1]) if ok else (a[:, ::-1], b); T = np.concatenate([a, b, np.array(rim) if not ok else np.array(rim)[:, ::-1]])
    # arah pinggir: samakan dengan normal ke bawah
    r = np.arange(len(a) + len(b), len(T)); fr = np.cross(V[T[r, 1]] - V[T[r, 0]], V[T[r, 2]] - V[T[r, 0]]); T[r] = T[r] if fr[:, 1].sum() < 0 else T[r][:, ::-1]; V2, T2, N, as_ = normal_halus(V, T, tajam); return V2, T2, N, U[as_]
PR = [(.80, .110, .095, .004), (.72, .136, .122, .002), (.62, .160, .148, .002), (.52, .186, .170, .002), (.44, .205, .188, .002), (.20, .235, .216, .002)]
def rok(warna="rok", y_atas=.79, y_bawah=.447, lipit=20, mekar=1.0, tebal=.0035, gelombang=.0, nama="rok"):
    """rok melingkar. lipit = jumlah lipatan (0 = polos), mekar = pengali lebar ujung, gelombang = tinggi gelombang kain (.006)"""
    pr = [(y, a + (a - .110) * (mekar - 1), b + (b - .095) * (mekar - 1), z) for y, a, b, z in PR]
    def lp(th, y, v): u = (th / TAU * lipit + .5) % 1; return .0125 * v * np.where(u < .86, (u / .86 - .5), (.5 - (u - .86) / .14))
    V, T, N, U = tabung_kain(y_atas, (lambda t: y_bawah - .004 * math.cos(t)), pr, tebal, lipit * 6 if lipit else 72, 7 if lipit else 11, lp if lipit else (lambda th, y, v: gelombang * v * np.sin(9 * th + .8)), 50 if lipit else 180); return bagian(nama, V, T, N, w_kain(V, y_atas - .035, y_atas - .19), warna, uv2=U, rapat=.8 if lipit else 1.15)
def kain_bawah(warna, hem, y_atas=.86, prof=None, tebal=.0045, gelombang=.0025, nama="kain_bawah"):
    """bawahan kimono / tunik: hem(sudut) = tinggi ujung di tiap arah (0 = depan)"""
    prof = prof or [(.88, .112, .096, .010), (.82, .122, .106, .008), (.76, .143, .128, .004), (.70, .160, .144, .002), (.62, .178, .160, .002), (.54, .190, .172, .002), (.30, .225, .205, .002)]
    V, T, N, U = tabung_kain(y_atas, hem, prof, tebal, 84, 11, lambda th, y, v: gelombang * v * np.sin(9 * th + .8)); return bagian(nama, V, T, N, w_kain(V), warna, uv2=U, rapat=1.15)

# ================================================================= celana
def celana(warna="celana", y_bawah=.13, longgar=.010, ujung=None, nt=5200):
    """celana panjang/pendek: y_bawah = tinggi ujung (.13 panjang, .42 pendek), longgar = kelonggaran, ujung = kelonggaran ujung kaki"""
    u = longgar if ujung is None else ujung; g = longgar; b = kerucut([(.70, .120 + g * .6, .104 + g * .6, .002), (.76, .126 + g * .5, .108 + g * .5, .003), (.83, .120 + g * .3, .102 + g * .3, .005)])
    for n, sd in SISI: X = titik_kaki(sd); b = b.atau(kapsul(X(-.002, .73, 0), X(0, .52, .003), .066 + g * .8, .058 + g).atau(kapsul(X(0, .52, .003), X(0, .385, .004), .058 + g, .046 + g), .03).atau(kapsul(X(0, .385, .004), X(0, .27, -.006), .046 + g, .044 + (g + u) / 2), .03).atau(kapsul(X(0, .27, -.006), X(0, min(.24, y_bawah - .02), -.004), .044 + (g + u) / 2, .034 + u), .03), .008)
    b = b.dan(medan(lambda P: mx(y_bawah - P[..., 1], P[..., 1] - .83), (-1, y_bawah, -1), (1, .83, 1)))
    for n, sd in SISI: b = b.kurang(kapsul(titik_kaki(sd)(0, y_bawah - .03, -.004), titik_kaki(sd)(0, y_bawah + .010, -.004), .030 + u, .024 + u)) if y_bawah < .33 else b
    V, T, N = sdf(b, .0048, nt, .023); W = np.where((V[:, 0] <= 0)[:, None], w_kaki(V, -1), w_kaki(V, 1)); tg = sst(np.abs(V[:, 0]), 0, .03); W = campur(satu(len(V), "pinggul"), W, np.where(V[:, 1] > .62, tg, 1)); return bagian("celana", V, T, N, rapikan(W, T, 6), warna, rapat=.9)

# ================================================================= kain tipis yang dipotong: haori, jaket, jubah, rompi
def _grad(f, P, e=8e-4): return np.stack([f(P + A(*(np.eye(3)[k] * e))) - f(P - A(*(np.eye(3)[k] * e))) for k in range(3)], -1) / (2 * e)
def kain_tipis(nama, bentuk, potong, W, warna, warna_dalam, h=.0126, tebal=.0062, rapat=1.25, garis=.0018, halus_bobot=14):
    """Kain tipis dari kulit luar bentuk SDF yang dipotong rapi.
    potong = daftar fungsi(P) -> jarak; bagian dengan nilai < 0 DIBUANG (bukaan depan, leher, ujung bawah, lubang lengan).
    W = fungsi(V) -> bobot. Dibuat dari jaring kisi seragam yang rapat, jadi tepi potongan tidak retak. Mengembalikan (bagian luar, bagian dalam)."""
    from skimage.measure import marching_cubes
    h = h * 1.34 if RINGAN else h; lo = bentuk.lo - 2 * h; nn = np.ceil((bentuk.hi + 2 * h - lo) / h).astype(int) + 1; Q = np.stack(np.meshgrid(*[lo[q] + np.arange(nn[q]) * h for q in range(3)], indexing="ij"), -1); V, T, _, _ = marching_cubes(bentuk(Q).astype(np.float32), 0.0, spacing=(h,) * 3); V = V.astype(float) + lo; T = pal(V - V.mean(0), T.astype(int))
    E_ = np.concatenate([T[:, [0, 1]], T[:, [1, 2]], T[:, [2, 0]]]); M = sp.coo_matrix((np.ones(len(E_) * 2), (np.r_[E_[:, 0], E_[:, 1]], np.r_[E_[:, 1], E_[:, 0]])), shape=(len(V),) * 2).tocsr(); M.data[:] = 1; M = sp.diags(1 / np.asarray(M.sum(1)).ravel()) @ M
    def tempel(V, n=2):
        for _ in range(n): g = _grad(bentuk, V); V = V - g / np.maximum((g ** 2).sum(1, keepdims=True), .1) * np.clip(bentuk(V), -.006, .006)[:, None]
        return V
    for _ in range(6): V = tempel(V * .45 + (M @ V) * .55, 1)             # segitiga merata, tetap menempel pada bentuk
    V = tempel(V, 3)
    for f in potong: V, T = potong_di(V, T, f); T = T[f(V[T].mean(1)) > 0]
    u, r = np.unique(T, return_inverse=True); V, T = V[u], r.reshape(-1, 3)
    def tepi(T): E1 = np.concatenate([T[:, [0, 1]], T[:, [1, 2]], T[:, [2, 0]]]); q = np.sort(E1, 1); _, iv, ct = np.unique(q, axis=0, return_inverse=True, return_counts=True); return E1[ct[iv.ravel()] == 1]
    bt = np.unique(tepi(T)); bt = bt[np.min(np.abs(np.stack([f(V[bt]) for f in potong], 1)), 1) < .004]; pil = np.abs(np.stack([f(V[bt]) for f in potong], 1)).argmin(1)
    for _ in range(6):                                                    # titik tepi ditarik tepat ke garis potong dan ke permukaan
        for k, f in enumerate(potong):
            q = bt[pil == k]
            if len(q): g = _grad(f, V[q]); V[q] -= g * np.clip(f(V[q]) / np.maximum((g ** 2).sum(1), .05), -.004, .004)[:, None]
        g = _grad(bentuk, V[bt]); V[bt] -= g / np.maximum(np.linalg.norm(g, axis=1, keepdims=True), 1e-9) * np.clip(bentuk(V[bt]), -.004, .004)[:, None]
    et = tepi(T); et = et[np.isin(et, bt).all(1)]; tet = {}; [(tet.setdefault(a, []).append(b), tet.setdefault(b, []).append(a)) for a, b in et]
    for _ in range(5): X = V.copy(); [X.__setitem__(a, V[a] * .5 + V[q].mean(0) * .5) for a, q in tet.items() if len(q) == 2]; V = X
    n0 = len(V); Np = _grad(bentuk, V); Np /= np.maximum(np.linalg.norm(Np, axis=1, keepdims=True), 1e-9); Vd = V - Np * tebal; rim = np.concatenate([np.stack([et[:, 1], et[:, 0], et[:, 0] + n0], 1), np.stack([et[:, 1], et[:, 0] + n0, et[:, 1] + n0], 1)]); V = np.concatenate([V, Vd]); T = np.concatenate([T, T[:, ::-1] + n0, rim]); _, _, N, _ = normal_halus(V, T); N[:n0], N[n0:] = N[:n0] * .35 + Np * .65, N[n0:] * .35 - Np * .65; N /= np.linalg.norm(N, axis=1, keepdims=True)
    b = dict(nama=nama, V=V, T=T, N=N, W=(lambda w: w / w.sum(1, keepdims=True))(rapikan(W(V), T, halus_bobot)), warna=warna, uv=None, tex="kain", garis=garis, rapat=rapat); m = (np.arange(len(V)) >= n0)[T].sum(1) == 3; a, d = ambil(b, ~m), ambil(b, m, nama=nama + "_dalam", warna=warna_dalam, garis=0); TK.B += [a, d]; return a, d
def buang_ketiak(d, r=.088):
    """lapisan dalam di sekitar ketiak dibuang supaya tidak menyembul ke luar saat lengan diangkat (dari luar tidak pernah terlihat)"""
    buang(d, np.min([np.linalg.norm(d["V"][d["T"]].mean(1) - (SENDI[n][0] + A(-sd * .012, -.050, 0)), axis=1) for n, sd in SISI], 0) < r)
def w_jubah(V, lengan_f=None, badan_f=None, kantong=False, y=(.80, .60), kuat_=.95, ketiak=0):
    """bobot untuk kain luar: badan -> tulang kain di bawah pinggang; titik lengan dipilih dari jarak ke bentuk lengan. ketiak = .02-.03: sisi badan sejauh itu dari lengan tidak ikut tertarik saat lengan ke belakang atau ke atas; pada haori berkantong (kantong=True) ketiak = .09: punggung tetap di tempatnya saat lengan ditarik ke belakang"""
    Wk = w_kain(V, y[0], y[1], kuat_, .8); W = np.zeros((len(V), len(TL)))
    if lengan_f is None: return Wk
    if kantong: tulang_lengan_baju(); Wk, W = lebarkan(Wk), np.zeros((len(V), len(TL)))
    for n, sd in SISI:
        b1 = SENDI[n][0]; s = (V - b1) @ ARAH[n]; nn = (V - b1) @ NORM[n]; bdn = campur(w_batang(V), satu(len(V), f"bahu_{n}"), sst(sd * V[:, 0], .03, .10) * sst(V[:, 1], 1.02, 1.12) * .7); w = w_lengan(V, sd, bdn, (-.060, .075), .045, .02); w[:, IX[f"lengan_bawah_{n}"]] += w[:, IX[f"tangan_{n}"]]; w[:, IX[f"tangan_{n}"]] = 0
        if kantong: w = campur(w, satu(len(V), f"lengan_baju_{n}"), sst(-nn, .052, .135) * sst(s, .10, .22) * .92)
        mk = sst(badan_f(V) - lengan_f(sd)(V), -.012, .030); q = (V[:, 0] * sd > 0) if sd > 0 else (V[:, 0] <= 0); jr = np.linalg.norm(np.cross(V - b1, ARAH[n]), axis=1); dekat = sst(sd * V[:, 0], .060, .125) * (1 - sst(jr, .070, .120))          # panel dada tidak ikut tertarik lengan
        dekat = dekat * (1 - sst(lengan_f(sd)(V), .0, ketiak)) if ketiak else dekat; dekat = sst(V[:, 1], .93, 1.06) * (sst(sd * V[:, 0], .045, .045 + ketiak) if ketiak else 1) if kantong else dekat; W[q] = campur(campur(Wk if kantong else campur(Wk, bdn, sst(V[:, 1], .93, 1.06)), w, dekat), w, mk)[q]          # lengan berkantong lebar: seluruh bahu haori ikut lengan
    return W
def jaket(warna="jaket", warna_dalam="jaket_dalam", y_bawah=.80, lengan=.345, r0=.060, r1=.052, longgar=.016, buka=(.030, .060), leher=.066, mekar=0.0, perempuan=False, gelombang=0.0, kerah=None, nama="jaket"):
    """Jaket / jas / rompi terbuka di depan. y_bawah .80 pinggang, .50 paha, .22 betis (jubah); lengan 0 = rompi; buka = setengah lebar bukaan depan di (atas, bawah); mekar = pelebaran ujung bawah; kerah = warna kerah tegak."""
    pr = [(1.175, .052, .062, -.014), (1.14, .094, .086, -.010), (1.10, .124, .104, -.004), (1.04, .132, .116, .004), (.97, .130, .112, .006), (.90, .130, .112, .006), (.80, .142, .124, .002)] + [(y, .142 + (.80 - y) * (.22 + mekar), .124 + (.80 - y) * (.20 + mekar), 0) for y in (.60, .40, .20) if y > y_bawah - .22]; bd = kerucut([(y, a + longgar, b + longgar, z) for y, a, b, z in pr]).atau(dada_(perempuan, longgar), .02).atau(kapsul((0, 1.120, -.006), (-.108, 1.090, -.004), .044 + longgar), .03).atau(kapsul((0, 1.120, -.006), (.108, 1.090, -.004), .044 + longgar), .03); lg = lambda sd: lengan_bentuk(sd, lengan + .06, r0, r1, .022); f = bd
    if lengan: f = f.atau(lg(1), .015).atau(lg(-1), .015)
    if gelombang: f0 = f; f = Bentuk(lambda P: f0(P) - gelombang * sst(-P[..., 1], -.80, -.45) * np.sin(8 * np.arctan2(P[..., 0], P[..., 2]) + .6) * (np.abs(P[..., 0]) < .30), f0.lo - .01, f0.hi + .01)
    xb = lambda y: np.interp(y, [y_bawah, .95, 1.12], [buka[1], (buka[0] + buka[1]) / 2, buka[0]]); pt = [lambda P: mx(np.abs(P[..., 0]) - xb(P[..., 1]), -P[..., 2]), lambda P: P[..., 1] - y_bawah, lambda P: mx(np.hypot(P[..., 0] / 1.1, P[..., 2] + .012) - leher, 1.09 - P[..., 1]), lambda P: 1.150 + .022 * sst(-P[..., 2], -.02, .05) + .10 * sst(np.abs(P[..., 0]), .072, .095) - P[..., 1]]
    if lengan: pt += [lambda P, sd=sd, n=n: mx(lengan - (P - SENDI[n][0]) @ ARAH[n], np.linalg.norm(np.cross(P - SENDI[n][0], ARAH[n]), axis=-1) - r0 - .030) for n, sd in SISI]          # hanya di sekitar lengan
    r = kain_tipis(nama, f, pt, lambda V: w_jubah(V, lg if lengan else None, bd), warna, warna_dalam); TK.jaket = f; TK.jaket_buka = pt[0]
    if lengan: buang_ketiak(r[1], .104)
    if kerah:
        a = np.linspace(-math.pi + .55, math.pi - .55, 41) + math.pi; g = lambda y, k: np.array([(math.sin(t) * (.070 + k) * 1.08, y + .010 * math.cos(t) * -1 - (.018 if abs(math.sin(t / 2)) < .5 else 0), -.012 + math.cos(t) * (.070 + k)) for t in a]); V = np.concatenate([g(1.128, .010), g(1.165, .008), g(1.192, .012), g(1.196, .010), g(1.190, .006), g(1.128, .004)]); T = kisi(6, 41); fr = np.cross(V[T[:, 1]] - V[T[:, 0]], V[T[:, 2]] - V[T[:, 0]]); q = V[T].mean(1)[:80] * [1, 0, 1]; T = T if np.einsum("ij,ij->i", fr[:80], q).sum() > 0 else T[:, ::-1]; jaring("kerah", (V, T, np.zeros((len(V), 2))), lambda V: campur(w_batang(V), satu(len(V), "kepala"), .15 * sst(V[:, 1], 1.14, 1.2)), kerah, garis=.0013)
    return r
def sembunyikan(bentuk, buka_f, nama, jarak=.004, dorong=.020, y_min=.84, tepi=.032):
    """Buang bagian baju dalam yang tertutup kain luar dan tarik sisanya sedikit ke dalam, supaya tidak menembus saat lengan bergerak. buka_f = fungsi bukaan depan (< 0 = terbuka)."""
    for b in TK.B:
        if b["nama"] in nama: c = b["V"][b["T"]].mean(1); buang(b, (bentuk(c) < jarak) & (buka_f(c) > tepi) & (c[:, 1] > y_min)); d = bentuk(b["V"]); t = np.clip(d + dorong + .002, 0, dorong) * sst(buka_f(b["V"]), -.006, .008) * (b["V"][:, 1] > y_min); b["V"] = b["V"] - b["N"] * t[:, None]

# ================================================================= aksesori kain
def sabuk(warna="sabuk", y=.82, lebar=.036, bentuk=None, tebal=.006, gesper=None, nama="sabuk"):
    f = bentuk or kerucut(TORSO).tebal(.004); a, b = y + lebar / 2, y - lebar / 2; jaring(nama, cincin(f, [a, a, a - .003, y, b + .003, b, b], [-.010, tebal * .6, tebal, tebal, tebal, tebal * .6, -.010]), lambda V: w_batang(V, .84, .905), warna, 60, garis=.0013)
    if gesper: p = A(0, y, cari_luar(f, A(0, y, 0), A(0, 0, 1)) + tebal); padat("gesper", kotak(p, (.020, lebar * .62, .004), .003).kurang(kotak(p + A(0, 0, .004), (.012, lebar * .36, .004), .002)), .0024, 500, lambda V: w_batang(V, .84, .905), gesper, garis=.0011)
def syal(warna="syal", r=.034, y=1.150, ekor=((1, .34), (1, .26)), arah_ekor=-1, warna_ujung=None):
    """syal melilit leher dengan ekor berpegas. ekor = ((sisi, panjang), ...) sisi 1 = kiri tokoh; arah_ekor -1 = jatuh di punggung, 1 = di dada"""
    J = []
    for dy, dr, mr in ((0, .062, 7), (.026, .056, -6)): a = np.linspace(0, TAU, 40, endpoint=False); P = np.stack([np.sin(a) * dr * 1.18, y + dy + .010 * np.cos(a + .5) * (1 if mr > 0 else -1) - .012 * np.cos(a), -.008 + np.cos(a) * dr * 1.10], 1); J.append(pipa(P, r * (1 + .10 * np.sin(5 * a + dy * 90)), m=10, acuan=lambda p: A(0, 1, 0), tutup=True, pipih=.72))
    jaring("syal", gabung(*J), lambda V: campur(satu(len(V), "badan"), satu(len(V), "kepala"), sst(V[:, 1], 1.14, 1.21) * .45), warna, garis=.0015)
    for k, (sd, pj) in enumerate(ekor):
        z = arah_ekor; p0 = A(sd * (.030 + .034 * k), y - .010, z * .078 - .010); nm = f"syal_{k + 1}"; q0 = p0 + A(sd * .01, -.02, z * .030); tulang(nm + "a", "badan", q0, (sd * .01, -pj * .45, z * .05), 30, 3.4, .8, 60, batas=("badan", -.02, -1) if z < 0 else None); p1 = q0 + A(sd * .012, -pj * .46, z * .040); tulang(nm + "b", nm + "a", p1, (sd * .01, -pj * .45, z * .03), 22, 2.8, .8, 60); n = 15; t = np.linspace(0, 1, n); P = kurva([p0 + A(0, .012, -z * .012), q0, (q0 + p1) / 2 + A(0, 0, z * .012), p1, p1 + A(sd * .010, -pj * .30, z * .022), p1 + A(sd * .016, -pj * .52, z * .030)], n); w = .030 + .016 * t; e = helai(P, w, np.full(n, .0072), lambda p, z=z: A(.12, .10, z), n, 9, 1.0); f = lambda V, nm=nm, q0=q0, p1=p1: campur(campur(satu(len(V), "badan"), satu(len(V), nm + "a"), sst(-V[:, 1], -q0[1] - .010, -q0[1] + .035)), satu(len(V), nm + "b"), sst(-V[:, 1], -p1[1] - .045, -p1[1] + .045)); jaring("syal_ekor", e, f, warna, 60, garis=.0015)
def pelindung_kaki(warna="pelindung", y=(.11, .336), tebal=.006, warna_lis=None):
    for n, sd in SISI:
        X = titik_kaki(sd); g = kapsul(X(0, .40, 0), X(.002, .29, -.009), .0485, .0490).atau(kapsul(X(.002, .29, -.009), X(0, .08, -.003), .0480, .0300), .02).tebal(tebal - .004); padat("pelindung", medan(lambda P, g=g: mx(np.abs(g(P) + .003) - .003, P[..., 1] - y[1], y[0] - P[..., 1]), g.lo, g.hi), .0034, 2000, lambda V, sd=sd: w_kaki(V, sd), warna, rapat=.9)
        if warna_lis: [jaring("lis", pipa(keliling(g, yy, .001, 26, (sd * LP, -.005)), .0040, m=6, acuan=lambda p, sd=sd: nrm(A(p[0] - sd * LP, 0, p[2])), tutup=True), lambda V, sd=sd: w_kaki(V, sd), warna_lis, garis=.0010) for yy in (y[0] + .004, y[1] - .004)]
def pelindung_lengan(warna="pelindung", s=(.235, .372), r=(.040, .031), warna_lis=None):
    """pelindung lengan bawah; s = rentang jarak dari bahu"""
    for n, sd in SISI:
        b, d = SENDI[n][0], ARAH[n]; L_ = s[1] - s[0]; R = arah(d); jaring("pelindung_lengan", putar_jaring([(r[0] - .010, 0), (r[0], 0), (r[0] + .001, .006), ((r[0] + r[1]) / 2 + .001, L_ / 2), (r[1] + .001, L_ - .006), (r[1], L_), (r[1] - .008, L_)], b + d * s[0], 22, R), lambda V, sd=sd: w_lengan(V, sd), warna, 40, garis=.0013)
        if warna_lis: [jaring("lis", pipa([b + d * (s[0] + q) + (NORM[n] * math.cos(t) + A(0, 0, 1) * math.sin(t)) * (rr + .001) for t in np.linspace(0, TAU, 20, endpoint=False)], .0036, m=6, acuan=lambda p, d=d: d, tutup=True), lambda V, sd=sd: w_lengan(V, sd), warna_lis, garis=.0010) for q, rr in ((.004, r[0]), (L_ - .004, r[1]))]
def pita(warna="pita", p=(0, .90, -.135), ukuran=1.0, ekor=True, hadap=-1):
    """pita kupu-kupu (punggung, dada, rambut) dengan sayap dan ekor berpegas. hadap -1 = ke belakang, 1 = ke depan"""
    p = A(*p); u = ukuran; h = hadap; padat("pita_simpul", kotak(p + A(0, 0, h * .012), (.016 * u, .021 * u, .012 * u), .008 * u), .0030, 500, "badan", warna, rapat=1.0)
    for n, sd in SISI:
        t = tulang(f"pita_{n}", "badan", p + A(sd * .012 * u, 0, h * .010), (sd * .09 * u, -.02 * u, 0), 150, 6, .3, 28); z = lambda x, y, h=h, sd=sd: p[2] + h * (.012 - .10 * np.abs(x - p[0]) ** 1.5 / max(u, .1) ** .5); L_ = [(sd * x * u + p[0], y * u + p[1]) for x, y in ((.008, .012), (.050, .040), (.104, .046), (.112, .020), (.106, -.026), (.060, -.032), (.008, -.012))]
        padat("pita_sayap", lempeng(L_, z, .018 * u, .006 * u), .0034, 1200, lambda V, sd=sd, t=t: campur(satu(len(V), "badan"), satu(len(V), t), sst(sd * (V[:, 0] - p[0]), .010 * u, .05 * u)), warna, rapat=1.1)
        if ekor: e = tulang(f"pita_ekor_{n}", "badan", p + A(sd * .008 * u, -.012 * u, h * .008), (sd * .03 * u, -.16 * u, 0), 40, 3.6, .8, 60, batas=("badan", -.02, -1) if h < 0 else None); L_ = [(sd * x * u + p[0], y * u + p[1]) for x, y in ((.004, -.004), (.026, -.004), (.074, -.150), (.050, -.160), (.028, -.166))]; padat("pita_ekor", lempeng(L_, lambda x, y, h=h: p[2] + h * .008, .009 * u, .004 * u, 0), .0032, 800, lambda V, e=e: campur(satu(len(V), "badan"), satu(len(V), e), sst(p[1] - V[:, 1], .006 * u, .04 * u)), warna, rapat=1.1)

# ================================================================= alat yang dipegang
GENGGAM = (.88, .92, .90)
def pegang(nama, J, n="kanan", warna="alat", miring=55, sudut=40, **x):
    """Pasang jaring J di genggaman. J dibuat di koordinat lokal: titik genggam = (0, 0, 0), sumbu alat = +Y (ke arah ibu jari), sisi tajam / depan = +Z.
    miring = 0: tegak lurus lengan bawah; 90: segaris lengan bawah. 55 cocok untuk pedang, tongkat pendek, payung; 0 untuk tombak dan tongkat panjang. Jari otomatis menggenggam di semua gerakan, pergelangan tidak perlu ditekuk."""
    d, pn, z = ARAH[n], JARI[n]["pn"], A(0, 0, 1); m = math.radians(miring); y = z * math.cos(m) + d * math.sin(m); f = d * math.cos(m) - z * math.sin(m); R = np.stack([np.cross(y, f), y, f], 1); c = SENDI[n][2] + d * TG * .41 + pn * TG * .165; V, T, u = J; TK.GENGGAM[n] = GENGGAM; return jaring(nama, (V @ R.T + c, T, u), f"tangan_{n}", warna, sudut, **x)
def pedang(n="kanan", panjang=.60, lebar=.017, lengkung_=.030, bilah="bilah", gagang="gagang", pelindung="logam", miring=55):
    """pedang ramping melengkung. Gerakan pasangannya: Tebas"""
    k = 16; t = np.linspace(0, 1, k); y = .062 + panjang * t; zc = -lengkung_ * t ** 2; w = lebar * np.where(t < .90, 1, np.sqrt(np.clip((1 - t) / .10, 0, 1))) + .0004; V = []
    for i in range(k): V += [(0, y[i] + (.012 * (w[i] / lebar) if i == k - 2 else 0), zc[i] + w[i]), (.0028, y[i], zc[i] + w[i] * .25), (.0022, y[i], zc[i] - w[i]), (-.0022, y[i], zc[i] - w[i]), (-.0028, y[i], zc[i] + w[i] * .25)]
    V = np.array(V); T = np.concatenate([kisi(k, 5, True), [(0, 2, 1), (0, 3, 2), (0, 4, 3)], [((k - 1) * 5 + a, (k - 1) * 5 + b, (k - 1) * 5 + c) for a, b, c in ((0, 1, 2), (0, 2, 3), (0, 3, 4))]]); T = pal(V - V.mean(0), T); pegang("bilah", (V, T, np.zeros((len(V), 2))), n, bilah, miring, 25, garis=.0011)
    pegang("gagang", putar_jaring([(0, -.075), (.0095, -.074), (.0105, -.070), (.0090, -.030), (.0090, .030), (.0100, .056), (0, .057)], (0, 0, 0), 12), n, gagang, miring, garis=.0010); pegang("pelindung_pedang", putar_jaring([(0, .054), (.030, .054), (.033, .057), (.033, .061), (.030, .064), (0, .064)], (0, 0, 0), 20), n, pelindung, miring, garis=.0011)
def tongkat(n="kanan", bawah=.62, atas=.72, r=.0085, warna="kayu", miring=0):
    """tongkat panjang / gagang tombak; tambah kepala alat dengan pegang(...) memakai miring yang sama"""
    pegang("tongkat", pipa([(0, -bawah, 0), (0, 0, 0), (0, atas, 0)], r, 9, 10), n, warna, miring, 60, garis=.0011)
