# medan.py - pembuat medan (tinggi, jenis lahan, warna) satu wilayah dari garis pantai asli.
# Dipakai oleh peta_<wilayah>.py. Satuan meter dunia game; x = timur, z = selatan, y = atas.
import json, math, os
import numpy as np
from scipy import ndimage as nd
from PIL import Image, ImageDraw
KX, KZ, LON0, LAT0 = 200.0, 240.0, 110.0, -7.3             # sama untuk semua wilayah supaya peta menyambung
def xz(lon, lat): return ((lon - LON0) * KX, -(lat - LAT0) * KZ)
LAUT, PASIR, RUMPUT, HUTAN, BATU, JALAN, SAWAH_AIR, SAWAH_PADI, ABU, LANTAI, SAVANA, LAVA = range(12)
def ss(a, b, x): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)

class Medan:
    def __init__(s, nama, x0, z0, x1, z1, res=2.0, benih=7):
        s.nama, s.x0, s.z0, s.res = nama, x0, z0, res; s.nx, s.nz = int((x1 - x0) / res) + 1, int((z1 - z0) / res) + 1
        s.X, s.Z = np.meshgrid(x0 + np.arange(s.nx) * res, z0 + np.arange(s.nz) * res); s.rng = np.random.default_rng(benih)
        s.H = np.zeros((s.nz, s.nx)); s.J = np.zeros((s.nz, s.nx), np.uint8); s.D = np.zeros((s.nz, s.nx)); s.C = None; s.poi = {}; s.jalan = []
    def bising(s, skala, okt=4, benih=0):
        """Derau halus -1..1; skala = ukuran bukit terbesar (meter)."""
        O = np.zeros_like(s.H); a = 1; tot = 0; r = np.random.default_rng(1000 + benih)
        for _ in range(okt):
            gx, gz = max(4, int(s.nx * s.res / skala) + 4), max(4, int(s.nz * s.res / skala) + 4); G = r.uniform(-1, 1, (gz, gx)); u = (s.X - s.x0) / skala + .5; v = (s.Z - s.z0) / skala + .5
            O += a * nd.map_coordinates(G, [v, u], order=3, mode="reflect"); tot += a; a *= .5; skala /= 2
        return O / tot * 1.6
    def daratan(s, polis, goyang=3.0):
        """polis = daftar poligon (lon, lat). Menghasilkan s.L = jarak bertanda ke pantai (+ = darat)."""
        k = 3; im = Image.new("L", (s.nx * k, s.nz * k), 0); d = ImageDraw.Draw(im)
        for P in polis:
            q = [(((lon - LON0) * KX - s.x0) / s.res * k, (-(lat - LAT0) * KZ - s.z0) / s.res * k) for lon, lat in P]; d.polygon(q, fill=255)
        M = np.asarray(im) > 127; L = (nd.distance_transform_edt(M) - nd.distance_transform_edt(~M)) * s.res / k; L = nd.gaussian_filter(L, 2.0)[k // 2::k, k // 2::k][:s.nz, :s.nx]; s.L = L + s.bising(46, 3, 1) * goyang
    def dasar(s, tinggi=6.0, bukit=3.2):
        L = s.L; darat = 1.0 + ss(2, 46, L) * tinggi + ss(0, 16, L) * 1.1 + s.bising(120, 4, 2) * bukit * ss(14, 60, L); dasar_laut = -1.1 + np.maximum(L, -70) * .17 + s.bising(60, 3, 3) * .8 * ss(-4, -20, L)
        s.H = np.where(L > 0, darat * ss(-1, 7, L) - .7 * (1 - ss(-1, 7, L)), dasar_laut * ss(1, -5, L) - .7 * (1 - ss(1, -5, L)))
    def gunung(s, lon, lat, tinggi, jari, kawah=0, dalam=0, pangkat=1.7, alur=.10, lebar=1.0, benih=0, putar=0):
        x, z = xz(lon, lat); c, q = math.cos(math.radians(putar)), math.sin(math.radians(putar)); u, v = s.X - x, s.Z - z; u, v = (u * c + v * q) / lebar, -u * q + v * c; r = np.hypot(u, v); a = np.arctan2(v, u); w = s.bising(34, 3, 50 + benih); r2 = r * (1 + .10 * w)
        t = np.clip(1 - r2 / jari, 0, 1); h = tinggi * (t ** pangkat * .82 + t * .18); g = np.abs(np.sin(a * (7 + benih % 4) + w * 1.6 + r * .03)); h *= 1 - alur * (1 - g) * ss(.02, .35, t) * ss(1, .75, t)
        if kawah: b = tinggi * ((1 - kawah / jari) ** pangkat * .82 + (1 - kawah / jari) * .18); k = ss(kawah * 1.05, kawah * .62, r2); h = np.where(r2 < kawah * 1.06, b * (1 - k) + (b - dalam) * k, h)
        s.H = np.maximum(s.H, 0) * (s.H > 0) + np.minimum(s.H, 0) + h * ss(0, 24, s.L); s.poi_gunung = getattr(s, "poi_gunung", []) + [(x, z, tinggi, jari, kawah)]
        return x, z
    def pulau(s, lon, lat, r):
        """Pulau kecil tambahan (dipanggil sebelum dasar)."""
        x, z = xz(lon, lat); s.L = np.maximum(s.L, r - np.hypot(s.X - x, s.Z - z) + s.bising(20, 2, 7) * 3)
    def tebing(s, lon, lat, rx, rz, tinggi, benih=0, putar=0, pantai=(4, 26)):
        """Meseta bertebing curam (bisa dipanjat)."""
        x, z = xz(lon, lat); c, q = math.cos(math.radians(putar)), math.sin(math.radians(putar)); u, v = s.X - x, s.Z - z; r = np.hypot((u * c + v * q) / rx, (-u * q + v * c) / rz) + s.bising(22, 3, 80 + benih) * .16; s.H += tinggi * ss(1.0, .80, r) * (ss(*pantai, s.L) if pantai else 1)
    def sungai(s, titik, lebar=5.0, dalam=1.6):
        """Sungai dari hulu ke laut: dasar di bawah permukaan laut supaya terisi air."""
        d = s.jarak_garis([xz(*p) for p in titik])[0] + s.bising(30, 2, 21) * 1.6; t = ss(lebar + 20, lebar - 1.5, d); dasar = -dalam * ss(lebar, lebar * .3, d) - .25; s.H = np.where(s.L > -8, s.H * (1 - t) + np.minimum(s.H, dasar) * t, s.H); s.air = np.maximum(getattr(s, "air", 0), ss(lebar + 6, lebar + 1, d))
    def jarak_garis(s, P, rapat=True):
        """Jarak ke garis halus melalui titik P dan parameter sepanjang garis."""
        T = np.array(P, float); Q = [2 * T[0] - T[1], *T, 2 * T[-1] - T[-2]]; O = []
        for i in range(1, len(Q) - 2):
            a, b, c, d = Q[i - 1:i + 3]; n = max(3, int(np.linalg.norm(c - b) / 6))
            for t in np.arange(n) / n: O.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
        O.append(T[-1]); O = np.array(O); im = Image.new("L", (s.nx * 2, s.nz * 2), 0); ImageDraw.Draw(im).line([((x - s.x0) / s.res * 2, (z - s.z0) / s.res * 2) for x, z in O], fill=255, width=1); D = nd.distance_transform_edt(np.asarray(im) < 128) * s.res / 2; return D[::2, ::2], O
    def tempat(s, id_, lon, lat, r, h=None, lantai=None, tepi=12, dx=0, dz=0):
        """Ratakan tempat untuk desa, candi, dan kota. Mengembalikan pusatnya."""
        x, z = xz(lon, lat); x, z = round(x + dx), round(z + dz); d = np.hypot(s.X - x, s.Z - z); m = d < r; h = float(np.median(s.H[m])) if h is None else h; h = max(h, 2.2); t = ss(r + tepi, r, d + s.bising(20, 2, 33) * 1.5); s.H = s.H * (1 - t) + h * t; s.poi[id_] = dict(x=x, z=z, r=r, h=round(h, 2)); s.rata = np.maximum(getattr(s, "rata", 0), t)
        if lantai is not None: s.lantai = getattr(s, "lantai", []) + [(x, z, lantai)]
        return x, z
    def jalan_raya(s, P, lebar=2.6, rata=.75):
        d, O = s.jarak_garis(P); hh = nd.gaussian_filter(s.H, 5); t = ss(lebar + 7, lebar, d) * rata * (s.L > 3); s.H = np.where(s.H > .4, s.H * (1 - t) + np.maximum(hh, 1.2) * t, s.H); s.jl = np.minimum(getattr(s, "jl", 1e9), d - lebar); s.jalan.append([[round(float(a), 1), round(float(b), 1)] for a, b in O[::3]])
    def terasering(s, lon, lat, rx, rz, langkah=1.1, putar=0):
        x, z = xz(lon, lat); c, q = math.cos(math.radians(putar)), math.sin(math.radians(putar)); u, v = s.X - x, s.Z - z; r = np.hypot((u * c + v * q) / rx, (-u * q + v * c) / rz) + s.bising(26, 2, 60) * .12; m = ss(1.0, .86, r) * (1 - getattr(s, "rata", 0)) * (s.H > 1.6); H = nd.gaussian_filter(s.H, 3) + s.bising(38, 2, 61) * .5; k = H / langkah; f = k - np.floor(k); T = (np.floor(k) + ss(.80, 1.0, f)) * langkah; s.H = s.H * (1 - m) + T * m; s.sawah = np.where(m > .6, np.floor(k) + 1, getattr(s, "sawah", np.zeros_like(s.H))); s.pematang = np.where(m > .6, ss(.70, .82, f), getattr(s, "pematang", np.zeros_like(s.H)))

    # ---- jenis lahan, kerapatan rumput, dan warna
    def lahan(s, zona):
        """zona = daftar (lon, lat, rx, rz, nama): hutan, savana, abu, gundul. Dihitung sesudah semua bentuk selesai."""
        gx, gz = np.gradient(s.H, s.res)[1], np.gradient(s.H, s.res)[0]; s.miring = np.hypot(gx, gz); H, J = s.H, np.full(s.H.shape, RUMPUT, np.uint8); n1, n2 = s.bising(40, 3, 90), s.bising(14, 2, 91); rapat = np.clip(.72 + n1 * .5, 0, 1); hutan = np.clip(s.bising(90, 3, 92) * 1.1 + .05, 0, 1) * ss(14, 40, s.L)
        for lon, lat, rx, rz, n in zona:
            x, z = xz(lon, lat); m = ss(1.1, .8, np.hypot((s.X - x) / rx, (s.Z - z) / rz) + n1 * .14)
            if n == "hutan": hutan = np.maximum(hutan, m)
            elif n == "savana": J[m > .5] = SAVANA; hutan *= 1 - m
            elif n == "abu": s.abu = np.maximum(getattr(s, "abu", 0), m); hutan *= 1 - m
            elif n == "terbuka": hutan *= 1 - m
        J[(hutan > .55) & (J == RUMPUT)] = HUTAN; pasir = (H < 1.15 + n2 * .35) & (s.L < 14); J[pasir] = PASIR; J[s.miring > .95 + n2 * .12] = BATU
        if hasattr(s, "abu"): J[(s.abu > .5) & (J != BATU)] = ABU
        if hasattr(s, "sawah"): w = s.sawah > 0; J[w & (H > 1.2)] = SAWAH_PADI; J[w & (s.sawah % 3 == 1) & (s.pematang < .1) & (H > 1.2) & (s.miring < .35)] = SAWAH_AIR; J[w & (s.pematang > .1) & (H > 1.2)] = RUMPUT
        if hasattr(s, "jl"): J[(s.jl + n2 * .8 < 0) & (H > .5)] = JALAN; rapat *= ss(-.5, 2.2, s.jl)
        for x, z, r in getattr(s, "lantai", []): d = np.hypot(s.X - x, s.Z - z); J[d + n2 * 1.0 < r] = LANTAI; rapat *= ss(r - 1, r + 3, d)
        J[H < -.05] = LAUT; rapat[np.isin(J, [LAUT, PASIR, BATU, JALAN, LANTAI, SAWAH_AIR, ABU])] = 0; rapat[J == HUTAN] *= .7; rapat[J == SAWAH_PADI] = 1; rapat[H < 1.3] = 0; s.J, s.rapat, s.hutan = J, np.clip(rapat, 0, 1), hutan
    def warna(s, subur, faktor=2):
        """Peta warna lukisan. subur(X) -> 0 kering .. 1 hijau basah."""
        P = dict(laut="#c9b98a", pasir="#ecd9a8", rumput="#8bb454", basah="#6fa352", kering="#c9b768", hutan="#58863f", batu="#8c8478", batu2="#6f6a66", jalan="#b98f5e", padi="#a8c94e", padi2="#d6c659", air="#7fb0a8", abu="#857a72", lantai="#b3a48c", savana="#cdb765", lava="#ff7a2a"); w = {k: np.array([int(v[i:i + 2], 16) for i in (1, 3, 5)], float) for k, v in P.items()}
        up = lambda A, o=1: nd.zoom(A.astype(float), faktor, order=o, mode="nearest")[:s.nz * faktor, :s.nx * faktor]; h = up(s.H); m = up(s.miring); r = np.random.default_rng(5); halus = nd.gaussian_filter(r.normal(0, 1, h.shape), 1.1) * 2.2; b1, b2 = up(s.bising(50, 4, 95)), up(s.bising(12, 3, 96)); q = np.clip(up(subur(s.X)) + b1 * .28, 0, 1)[..., None]
        L = lambda a, b, t: a * (1 - t) + b * t; dasar = L(L(w["kering"], w["rumput"], np.clip(q * 2, 0, 1)), w["basah"], np.clip(q * 2 - 1, 0, 1)); M = {}
        W = lambda n, a=1.2: np.clip(nd.gaussian_filter(up(np.isin(s.J, n), 0), a), 0, 1)[..., None]; C = dasar * (1 + (b2 * .05 + halus * .035)[..., None])
        C = L(C, w["hutan"] * (1 + b2[..., None] * .10), W([HUTAN], 3.5) * .85); C = L(C, w["savana"] * (1 + b2[..., None] * .07), W([SAVANA], 4)); C = L(C, np.where((np.sin(h * 3.1) > 0)[..., None], w["padi"], w["padi2"]) * (1 + halus[..., None] * .05), W([SAWAH_PADI], .8)); C = L(C, w["air"], W([SAWAH_AIR], .8)); C = L(C, w["pasir"] * (1 + halus[..., None] * .03), W([PASIR], 1.5)); C = L(C, w["laut"], ss(.1, -1.5, h)[..., None]); C = L(C, w["laut"] * .62, ss(-2, -9, h)[..., None])
        lap = np.sin(h * 1.9 + b2 * 2.5) * .5 + .5; C = L(C, L(w["batu2"], w["batu"], lap[..., None]) * (1 + halus[..., None] * .05), np.maximum(W([BATU], 1.6), ss(.85, 1.25, m)[..., None] * (h > .6)[..., None])); 
        if hasattr(s, "abu"): C = L(C, w["abu"] * (1 + (b2 * .13 + halus * .05)[..., None]), np.clip(up(s.abu), 0, 1)[..., None] * .92)
        C = L(C, w["jalan"] * (1 + (b2 * .08 + halus * .05)[..., None]), W([JALAN], 1.6) * .92); C = L(C, w["lantai"] * (1 + (b2 * .06 + halus * .04)[..., None]), W([LANTAI], 1.4) * .9)
        for x, z, t, j, k in getattr(s, "poi_gunung", []):
            if k and (x, z) in getattr(s, "lava", []): d = np.hypot(up(s.X) - x, up(s.Z) - z); C = L(C, w["lava"], ss(k * .42, k * .2, d)[..., None])
        gz, gx = np.gradient(nd.gaussian_filter(h, 1), s.res / faktor); C *= np.clip(1 + (gx * -.16 + gz * -.10), .74, 1.2)[..., None]; s.C = np.clip(C, 0, 255).astype(np.uint8)
    def tulis(s, folder, info=None):
        lo, hi = float(s.H.min()), float(s.H.max()); (np.round((s.H - lo) / (hi - lo) * 65535).astype("<u2")).tofile(f"{folder}/{s.nama}_tinggi.bin"); (s.J | (np.round(s.rapat * 15).astype(np.uint8) << 4)).tofile(f"{folder}/{s.nama}_lahan.bin"); Image.fromarray(s.C).save(f"{folder}/{s.nama}_warna.jpg", quality=88)
        json.dump(dict(nama=s.nama, x0=s.x0, z0=s.z0, res=s.res, nx=s.nx, nz=s.nz, lo=round(lo, 4), hi=round(hi, 4), tempat=s.poi, jalan=s.jalan, **(info or {})), open(f"{folder}/{s.nama}_medan.json", "w"), separators=(",", ":")); print(s.nama, s.nx, s.nz, "tinggi", round(lo, 1), round(hi, 1), {f: os.path.getsize(f"{folder}/{s.nama}{f}") // 1024 for f in ("_tinggi.bin", "_lahan.bin", "_warna.jpg", "_medan.json")})
