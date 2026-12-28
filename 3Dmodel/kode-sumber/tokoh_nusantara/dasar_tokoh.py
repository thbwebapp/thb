# dasar_tokoh.py - pembantu untuk tokoh orisinal: perlengkapan menempel di badan, alat yang menggantung tegak, kain berjuntai, dan pose lengan hasil hitungan.
import glob, os, sys
S = os.environ.get("RIG3D") or os.path.dirname(sorted(glob.glob(os.path.expanduser("~/.claude/skills/**/model-3d-rig/SKILL.md"), recursive=True))[0]); sys.path.insert(0, S + "/scripts")
from halus3d import *; import buat_model as BM; from gerak3d import pose, SISI; from aksesori3d import _lapis, _depan, _gelap, _bintang; from numpy.linalg import inv
LENGAN = lambda n: (f"bahu_{n}", f"lengan_atas_{n}", f"lengan_bawah_{n}", f"tangan_{n}")


def bungkus(m, f, hanya=None):
    """Ubah tiap klip: f(nama, t, lama, O) mengubah kamus matriks O di tempat."""
    for i, (nm, lama, fn, ul) in enumerate(m.klip):
        if hanya and nm not in hanya: continue
        def g(t, fn=fn, nm=nm, lama=lama):
            r = fn(t); O, d = r if isinstance(r, tuple) else (r, None); O = dict(O); f(nm, t, lama, O); return (O, d) if d else O
        m.klip[i] = (nm, lama, g, ul)


def bawa(m, sisi, sudut, siku, ayun=2.5, kecuali=(), khusus=None):
    """Lengan yang membawa alat: sikap membawa di semua klip kecuali klip aksi."""
    khusus = khusus or {}
    def f(nm, t, lama, O):
        if nm in kecuali: return
        a, k = khusus.get(nm, (sudut, siku)); u = lama / max(1, round(lama / 2.0)) if lama > 1.5 else lama; w = ayun * (2.2 if nm == "Lari" else 1.4 if nm == "Jalan" else .6); b = gel(t, u)
        P = pose(m, {f"lengan_{sisi}": (a[0] + w * b, a[1], a[2]), f"siku_{sisi}": k + w * .5 * b}); [O.__setitem__(n, P[n]) for n in LENGAN(sisi)]
    bungkus(m, f)


def gantung(m, tulang, ayun=5):
    """Tulang yang selalu tegak lurus ke bawah (lentera, gong, nampan), dengan ayunan kecil."""
    def f(nm, t, lama, O):
        W = m.fk({k: v for k, v in O.items() if k != tulang}); D = W[m.induk[tulang]] @ m._r[tulang]; u = lama / max(1, round(lama / 1.4)); w = ayun * (1.7 if nm in ("Jalan", "Lari", "Lompat") else .5 if nm in ("Diam", "Duduk") else 1); R = rx(w * gel(t, u)) @ rz(w * .6 * gel(t, u, .25)); O[tulang] = M4(D[:3, :3].T @ R)
    bungkus(m, f)


def juntai(m, nama, induk, titik, bentuk, warna, ayun=7, depan=0, h=.007, segitiga=1500):
    """Kain berjuntai: rantai tulang di sepanjang titik; bentuk(a, b, i) = potongan kain antara dua titik."""
    T = [A(*p) for p in titik]; q = induk; L = []; P = m.permukaan(h=h, segitiga=segitiga, nama=nama)
    for i in range(len(T) - 1): b = m.tulang(f"{nama}{i + 1}", q, T[i]); q = b; L.append(b); P.tambah(bentuk(T[i], T[i + 1], i), b, warna, .012)
    def f(nm, t, lama, O):
        u = lama / max(1, round(lama / (1.6 if nm in ("Diam", "Duduk") else .9))); w = ayun * (.35 if nm in ("Diam", "Duduk") else 1.0); k = 14 if nm == "Lari" else 6 if nm == "Jalan" else 0
        for i, b in enumerate(L): O[b] = E(depan + k * (1 if i == 0 else .4) + w * gel(t, u, -.14 * i), 0, w * .5 * gel(t, u, .2 - .14 * i))
    bungkus(m, f); return P


def kain_pita(lebar, tebal=.006, melebar=1.0):
    """Potongan kain pipih selebar 2*lebar (sumbu X) dari a ke b."""
    return lambda a, b, i: kapsul(a, b, lebar * melebar ** i, lebar * melebar ** (i + 1), pipih=(1.0, tebal / lebar))


def cari_pose(m, sisi, titik, arah_, awal=(40, 10, 0, 90), bebas_tangan=14, W_badan=None, berat=.06):
    """Cari sudut lengan agar titik (posisi istirahat pada tangan) tiba di sasaran dan arah alat menghadap benar. titik=[(p_istirahat, sasaran)], arah_=[(v_istirahat, sasaran)]."""
    from scipy.optimize import minimize
    m.siap(); t = f"tangan_{sisi}"; W0 = inv(m.W0[t]); wb = dict(W_badan or {})
    def k_(x): return {**wb, f"lengan_{sisi}": tuple(x[:3]), f"siku_{sisi}": x[3], f"tangan_{sisi}": tuple(x[4:7])}
    lo = A(-60, -28, -80, 0, -bebas_tangan, -60, -bebas_tangan); hi = A(170, 120, 80, 145, bebas_tangan, 60, bebas_tangan)
    def f(x):
        x_ = np.clip(x, lo, hi); W = m.fk(pose(m, k_(x_)))[t] @ W0; e = sum(np.sum((W @ A(*p, 1))[:3] - A(*q)) ** 2 * 0 + np.sum(((W @ A(*p, 1))[:3] - A(*q)) ** 2) for p, q in titik); a = sum(np.sum((W[:3, :3] @ A(*v) - A(*w)) ** 2) for v, w in arah_); return e * 100 + a * berat * 10 + 2e-6 * np.sum((x_ - A(*awal, 0, 0, 0)) ** 2) + np.sum((x - x_) ** 2) * .01
    r = min((minimize(f, A(*aw, 0, 0, 0), method="Nelder-Mead", options=dict(maxiter=5000, maxfev=5000, xatol=.02, fatol=1e-9, adaptive=True)) for aw in (awal, (awal[0] + 25, awal[1] - 10, awal[2] + 15, awal[3] - 20), (awal[0] - 20, awal[1] + 12, awal[2] - 20, awal[3] + 20))), key=lambda r: r.fun); x = np.clip(r.x, lo, hi); W = m.fk(pose(m, k_(x)))[t] @ W0; print("   pose", m.nama, sisi, np.round(x, 0), "meleset cm:", [round(float(np.linalg.norm((W @ A(*p, 1))[:3] - A(*q))) * 100, 1) for p, q in titik], "arah:", [round(float(np.degrees(np.arccos(np.clip((W[:3, :3] @ A(*v)) @ A(*w), -1, 1))))) for v, w in arah_])
    return {f"lengan_{sisi}": tuple(x[:3]), f"siku_{sisi}": float(x[3]), f"tangan_{sisi}": tuple(x[4:7])}


def aksi(m, nama, lama, K, ek="biasa", ulang=True):
    from gerak3d import dari_kunci; from wajah3d import mimik_diam
    m.klip = [k for k in m.klip if k[0] != nama]; m.gerak(nama, lama, dari_kunci(m, K, lama), ulang, mimik_diam(lama, (lama * .15,), ek))
def lambai(m, sisi):
    """Lambaian wajar: siku tidak lebih tinggi dari bahu, telapak menghadap depan."""
    a, k = f"lengan_{sisi}", f"siku_{sisi}"; aksi(m, "Lambai", 2.0, [(0, {}), (.4, {a: (0, 60, -90), k: 120}), (.65, {a: (0, 62, -90), k: 98}), (.9, {a: (0, 58, -90), k: 140}), (1.15, {a: (0, 62, -90), k: 98}), (1.4, {a: (0, 58, -90), k: 140}), (1.65, {a: (0, 60, -90), k: 120}), (2.0, {})], "senang")
def hapus(m, nama): m.klip = [k for k in m.klip if k[0] != nama]
def genggam(m, n):
    """Titik genggam dan fungsi X(jari, jempol, telapak) di sekitar kepalan."""
    p, d, dp, pn, tg = m.pegang[n]; z = np.cross(d, dp); return p, (lambda x, y, w=0: p + d * x + dp * y + z * w), np.stack([d, dp, z], 1), tg
def ukur(m): U = m.U; return tuple(U[k] for k in ("s", "g", "bw", "L", "T", "yb", "lp")) + (.112 * U["g"],)
KUDA = {"paha_kanan": (30, 22, 0), "paha_kiri": (30, 22, 0), "lutut_kanan": 58, "lutut_kiri": 58, "kaki_kanan": 26, "kaki_kiri": 26}
def kuda(**k): return {**KUDA, **k}


def pita(titik, w0, w1, t):
    """Pita kain halus mengikuti jalur yang menurun (sumbu Y): w0, w1 = setengah lebar atas dan bawah, t = setengah tebal."""
    C = lengkung(titik, 40); y = C[::-1, 1]; cx, cz = C[::-1, 0], C[::-1, 2]; mir = 1 / np.sqrt(1 + np.gradient(cz, y) ** 2); a, b = y[0], y[-1]; r = t * .9; w = max(w0, w1)
    def f(P): Y = np.clip(P[..., 1], a, b); u = (b - Y) / (b - a); q = np.stack([np.abs(P[..., 0] - np.interp(Y, y, cx)) - (w0 + (w1 - w0) * u) + r, np.abs(P[..., 2] - np.interp(Y, y, cz)) * np.interp(Y, y, mir) - t + r, np.abs(P[..., 1] - (a + b) / 2) - (b - a) / 2 + r], -1); return np.linalg.norm(np.maximum(q, 0), axis=-1) + np.minimum(q.max(-1), 0) - r
    return Bentuk(f, C.min(0) - w - t, C.max(0) + w + t)
def juntai(m, nama, induk, titik, w0, w1, t, warna, ayun=7, h=.006, segitiga=1600):
    """Kain berjuntai satu lembar mulus dengan rantai tulang di sepanjang jalurnya."""
    T = [A(*p) for p in titik]; q = induk; L = []; P = m.permukaan(h=h, segitiga=segitiga, nama=nama); B = pita(titik, w0, w1, t); n = len(T) - 1
    for i in range(n):
        b = m.tulang(f"{nama}{i + 1}", q, T[i]); q = b; L.append(b); y0 = 9 if i == 0 else T[i][1]; y1 = -9 if i == n - 1 else T[i + 1][1]; P.tambah(Bentuk(lambda X, y0=y0, y1=y1: np.maximum(B(X), np.maximum(X[..., 1] - y0, y1 - X[..., 1]) - .002), B.lo, B.hi), b, warna, 0)
    def f(nm, t_, lama, O):
        u = lama / max(1, round(lama / (1.6 if nm in ("Diam", "Duduk") else .9))); w = ayun * (.35 if nm in ("Diam", "Duduk") else 1.0); k = 14 if nm == "Lari" else 6 if nm == "Jalan" else 0
        for i, b in enumerate(L): O[b] = E(k * (1 if i == 0 else .4) + w * gel(t_, u, -.14 * i), 0, w * .5 * gel(t_, u, .2 - .14 * i))
    bungkus(m, f); return P
def garis2(P, dasar, warna, jarak, l, tebal, geser=0.0, lo=(-1, 0, -1), hi=(1, 1, 1)):
    """Garis-garis tipis berulang yang tajam dan hemat segitiga: pita lebar dicat, lalu sebagian dikembalikan. jarak(X) = koordinat; l = jarak antargaris; tebal = lebar garis."""
    n = f"{warna}__{len(P.C)}"; P.tmp = getattr(P, "tmp", []) + [(n, warna)]; g = lambda s_: Bentuk(lambda X: (lambda d: (np.abs(d - np.round(d)) - .25) * l)(jarak(X) / l - .25 - geser - s_ / l), lo, hi); P.cat(g(0), n, [dasar], 0); P.cat(g(tebal), dasar, [n], 0)
def rapikan(m):
    """Penghalusan akhir: mata tidak menyilaukan, kumis dan rompi lebih rapat, bahan garis disatukan."""
    for b in ("mata_putih", "iris", "pupil"): m.bahan[b]["kasar"] = .55
    for P in m.P:
        for n, w in getattr(P, "tmp", []): m.bahan[n] = dict(m.bahan[w])
        if P.nama in ("rompi", "kumis"): P.h *= .62; P.nt = int(P.nt * 1.5)
def pangkas_kepala(m, y):
    """Bagian kepala di dalam topi dipotong rata supaya tidak menembus puncak topi."""
    hk = m.K["hk"]; c = m.K["c"]; next(p for p in m.P if p.nama == "kepala").potong(kotak((0, c[1] + hk * (y + .5), c[2]), (hk, hk * .5, hk), .004), .002)
def tegakkan(m, sisa=.3):
    """Kepala tetap hampir tegak di semua klip (untuk membawa nampan)."""
    from scipy.spatial.transform import Rotation as Q
    def f(nm, t, lama, O): W = m.fk(O); R = W["kepala"][:3, :3]; yw = math.degrees(math.atan2(R[0, 2], R[2, 2])); T = ry(yw); e = Q.from_matrix(T.T @ R).as_rotvec() * sisa; D = W["badan"] @ m._r["kepala"]; O["kepala"] = M4(D[:3, :3].T @ T @ Q.from_rotvec(e).as_matrix())
    bungkus(m, f)
def kain_teratur(m, ya, yb_, kolom=36, baris=15):
    """Jaring kain (rok, sarung) dari kisi teratur: jauh lebih ringan dan motif garisnya bersih."""
    P = m.Pbawah
    def jaring():
        th = np.arange(kolom) * TAU / kolom if np.isscalar(kolom) else np.asarray(kolom); Y = np.linspace(ya, yb_, baris) if np.isscalar(baris) else np.array([ya, *[y for y in sorted(baris) if ya + .004 < y < yb_ - .004], yb_]); K = len(th); D = np.stack([np.sin(th), 0 * th, np.cos(th)], 1)
        def jari(y):
            r = np.linspace(.45, .0, 451); X = D[:, None] * r[None, :, None] + A(0, y, 0); d = P.medan(X) < 0; i = d.argmax(1); a, b = r[np.maximum(i - 1, 0)], r[i]
            for _ in range(14): c = (a + b) / 2; n = P.medan(D * c[:, None] + A(0, y, 0)) < 0; b, a = np.where(n, c, b), np.where(n, a, c)
            return b
        R = [jari(max(y, ya + .004)) for y in Y]; C = [D * (R[0] - .013)[:, None] + A(0, ya + .10, 0), D * (R[0] - .010)[:, None] + A(0, ya, 0)] + [D * r[:, None] + A(0, y, 0) for r, y in zip(R, Y)]; V = np.concatenate(C); T = []
        for j in range(len(C) - 1):
            for i in range(K): a, b, c, d = j * K + i, j * K + (i + 1) % K, (j + 1) * K + (i + 1) % K, (j + 1) * K + i; T += [(a, b, c), (a, c, d)]
        return V, np.array(T)
    P.jaring = jaring

def sarung_kotak(m, ya, yb_, kolom, kt, tebal, tebal2, geser2, warna, warna2):
    """Motif kotak sarung: titik jaring tepat di tepi garis, jadi garisnya lurus dan jumlah segitiganya sedikit."""
    f = np.array([0, tebal / kt, (tebal / kt + geser2) / 2, geser2, geser2 + tebal2 / kt, (geser2 + tebal2 / kt + 1) / 2]); kain_teratur(m, ya, yb_, np.concatenate([(i + f) * TAU / kolom for i in range(kolom)]), [(i + g) * kt for i in range(40) for g in f])
    def cat(jalur):
        n = [0]
        def b(X):
            n[0] += 1
            if n[0] == 1: return np.ones(len(X))                                                   # tahap pemotongan: tepi sudah pas, tidak perlu dibelah
            u = (np.arctan2(X[:, 0], X[:, 2]) / TAU * kolom) % 1; v = (X[:, 1] / kt) % 1; return np.where(jalur(u) | jalur(v), -1.0, 1.0)
        return Bentuk(b, (-1, 0, -1), (1, 2, 1))
    m.Pbawah.cat(cat(lambda q: (q > geser2) & (q < geser2 + tebal2 / kt)), warna2, None, 0); m.Pbawah.cat(cat(lambda q: q < tebal / kt), warna, None, 0)
def tegak_tulang(m, tulang, ikut=0.0):
    """Tulang pangkal kain dibuat menggantung ke bawah walau induknya berputar (pita di pergelangan)."""
    def f(nm, t, lama, O): W = m.fk({k: v for k, v in O.items() if k != tulang}); D = W[m.induk[tulang]] @ m._r[tulang]; O[tulang] = M4(D[:3, :3].T @ O.get(tulang, np.eye(4))[:3, :3])
    bungkus(m, f)
def pangkas_rambut(m, y0, y1, depan=-.3, jarak=.052):
    """Rambut di bawah ikat kepala dirapikan (y0..y1 dalam satuan tinggi kepala dari pusat)."""
    hk = m.K["hk"]; c = m.K["c"]; rx_, ry_, rz_ = m.K["r"]; next(p for p in m.P if p.nama == "rambut").potong(Bentuk(lambda X: np.maximum(-(np.sqrt((X[..., 0] / (rx_ + hk * jarak)) ** 2 + ((X[..., 1] - c[1] - ry_ * .13) / (ry_ * .92 + hk * jarak)) ** 2 + ((X[..., 2] - c[2] + rz_ * .03) / (rz_ + hk * jarak)) ** 2) - 1) * hk * .45, np.maximum(np.maximum(c[1] + y0 * hk - X[..., 1], X[..., 1] - c[1] - y1 * hk), -X[..., 2] + c[2] + rz_ * depan)), c - hk * .8, c + hk * .8), hk * .012)
def gelang_kepala(m, warna, y=.29, tinggi=.05, miring=.12, jarak=.060, tebal=.016, nama="ikat"):
    """Ikat atau lingkar kepala yang mengikuti bentuk rambut."""
    hk = m.K["hk"]; c = m.K["c"]; rx_, ry_, rz_ = m.K["r"]; yk = c[1] + hk * y; I = m.permukaan(h=hk * .017, segitiga=2200, kaku="kepala", nama=nama); I.tambah(Bentuk(lambda X: np.maximum(np.abs((np.sqrt((X[..., 0] / (rx_ + hk * jarak)) ** 2 + ((X[..., 1] - c[1] - ry_ * .13) / (ry_ * .92 + hk * jarak)) ** 2 + ((X[..., 2] - c[2] + rz_ * .03) / (rz_ + hk * jarak)) ** 2) - 1) * hk * .45) - hk * tebal, np.abs(X[..., 1] - yk + (c[2] - X[..., 2]) * miring) - hk * tinggi), c - hk * .7, c + hk * .7), None, warna, 0); return I
def tas_tali(m, warna, lebar=.016, bawah=.72, letak=.60):
    s, g, bw, L, T, yb, lp, dd = ukur(m); Q = m.permukaan(h=.0080 * s, segitiga=1600, nama="tali"); Q.ikut = m.Pbaju; f = _lapis(m.Pbaju, .010 * s, .006 * s); [Q.tambah(f.dan(Bentuk(lambda X, sd=sd: np.maximum.reduce([np.abs(X[..., 0] - sd * bw * letak) - lebar * s, yb - T * bawah - X[..., 1]]), (-1, yb - T * bawah, -1), (1, yb + .1, 1))), "badan", warna, 0) for sd in (-1, 1)]
def selempang(m, warna, lebar=.038, jarak=.012, tebal=.007, h=.0060, nt=5000, kiri=True):
    """Kain menyilang dari bahu ke pinggang."""
    s, g, bw, L, T, yb, lp, dd = ukur(m); q = 1 if kiri else -1; Q = m.permukaan(h=h * s, segitiga=nt, nama="selempang"); Q.ikut = m.Pbaju; Q.tambah(_lapis(m.Pbaju, jarak * s, tebal * s).dan(Bentuk(lambda X: np.maximum(np.abs(q * X[..., 0] + (yb - X[..., 1]) * .62 - bw * .52) * .85 - lebar * s, L + T * .02 - X[..., 1]), (-1, L, -1), (1, yb + .05, 1))), "badan", warna, 0); return Q
def ikat_pinggang(m, warna, y=.13, tinggi=.026, jarak=.022, tebal=.010):
    s, g, bw, L, T, yb, lp, dd = ukur(m); Z = m.permukaan(h=.0080 * s, segitiga=2200, nama="ikat_pinggang"); Z.ikut = m.Pbaju; yy = L + T * y; Z.tambah(_lapis(m.Pbaju, jarak * s, tebal * s).dan(kotak((0, yy, 0), (lp + .17 * g, tinggi * s, .5), .004)), "pinggul", warna, 0); return Z, yy
def bintik(P, titik, warna, r, hanya=None, hl=1):
    """Bintik bulat pada permukaan di titik-titik 3D."""
    C = np.array(titik, float); r = np.full(len(C), r) if np.isscalar(r) else np.asarray(r); P.cat(Bentuk(lambda X: np.min([np.linalg.norm(X - c, axis=-1) - q for c, q in zip(C, r)], 0), C.min(0) - r.max(), C.max(0) + r.max()), warna, hanya, hl)
def di_permukaan(P, arah_dari, n, lo, hi, seed=1):
    """Titik acak pada permukaan: tembak dari sumbu tubuh ke luar pada tinggi lo..hi."""
    import random; r = random.Random(seed); T = []
    while len(T) < n:
        a = r.uniform(*arah_dari); y = r.uniform(lo, hi); d = A(math.sin(math.radians(a)), 0, math.cos(math.radians(a))); s_ = np.linspace(.45, .0, 300); X = d * s_[:, None] + A(0, y, 0); i = (P.medan(X) < 0).argmax(); i and T.append(X[i])
    return T
def alat_di(m, n, h=.0055, nt=2200, nama="alat"):
    p, X, R, tg = genggam(m, n); s = m.U["s"]; m.P = [q for q in m.P if not (q.nama == "alat_khusus" and q.kaku == f"tangan_{n}")]; return m.permukaan(h=h * s, segitiga=nt, kaku=f"tangan_{n}", nama=nama), (lambda x, y, z=0: X(x * s, y * s, z * s)), R, s
def telanjang_kaki(m, w): m.bahan["sepatu"]["w"] = w; m.bahan["sol"]["w"] = _gelap(w, .86)
def buka_paha(m, y=.36): U = m.U; next(p for p in m.P if p.nama == "kaki").potong(kotak((0, U["yl"] + (U["L"] - U["yl"]) * y + .5, 0), (1, .5, 1), .002), .003)
def kilat_poli(k): return np.array([(.02, .10), (-.05, .00), (-.008, .00), (-.03, -.10), (.055, .022), (.012, .022), (.045, .10)]) * k
