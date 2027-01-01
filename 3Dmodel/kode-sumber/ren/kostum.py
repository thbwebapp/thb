# kostum.py - 5 kostum Ren: penemu muda yang ramah dan penasaran
from lemari import *; from tokoh import *
def dasar_(): warna(); kepala_()
def alat_(f): (ransel(f), tali_ransel(f), tangan_ren())                         # ransel teratai dipakai semua jurus, alat ukur di pergelangan
def kaus_(w):
    """kaus kaki di antara ujung celana dan sepatu"""
    for n, sd in SISI: X = titik_kaki(sd); padat("kaus_kaki", kapsul(X(0, .062, -.008), X(0, .200, -.008), .0275, .0350), .0042, 420, lambda V, sd=sd: w_kaki(V, sd), "kaus_bawah", garis=.0012)
    cat_polos(kaus_bawah=w)
def pakai(f, badan=None, kaus="#efe6d2"): return lambda: (dasar_(), f(), kaus_(kaus), alat_(badan() if badan else TK.jaket))
def kemeja_luar(): return dada_(False, .0105).atau(kerucut([(.74, .147, .128, .003), (.82, .138, .122, .006), (.90, .130, .116, .009), (.97, .132, .118, .008)]), .03)
def baju_kodok():
    """kaos bergaris lengan pendek, celana kodok denim bertali, saku alat di dada, sepatu kanvas"""
    k_atasan(False, .0080, .150, .0560, .0550, .790, .014); kain("k_atas", "#f3ead4", pola("garis", "#c8553f", "#f3ead4", jarak=.0001), [])
    garis_k = lambda P, N, b, c: np.where((np.floor((P[:, 1] if False else np.where(np.abs(P[:, 0]) > .15, P[:, 1] * .8 + np.abs(P[:, 0]) * .6, P[:, 1])) / .0150) % 2 < 1)[:, None], rgb("#c8553f"), rgb("#f3ead4")) * (1 + .05 * N[:, 1:2]) * (1 - .10 * sst(-P[:, 1:2], -.95, -.80)); kain("k_atas", "#f3ead4", None, [garis_k])
    k_dalaman(); k_celana(.150, .009, .012); D_ = "#41618c"; kain("k_celana", D_, None, [h_strip_celana("#e0b25a", .0016, 2, .004), h_lis_bawah(.150, .026, gelap(D_, 1.25))]); k_sepatu(.120, "#c8553f", "#f6f2ea", None, "#f6f2ea", "#f6f2ea")
    f = dada_(False, .0110).atau(kerucut([(.74, .146, .128, .003), (.82, .136, .120, .006), (.90, .129, .115, .009), (.97, .131, .117, .008)]), .03); TK.kodok = f
    def jahit(P, N, b): u, v = b["uvp"].T; v = v % 2; hw, hh = b["uk"]; c = np.tile(rgb(D_), (len(P), 1)) * (1.06 - .12 * v)[:, None]; d = np.minimum((1 - np.abs(u)) * hw, np.minimum(v, 1 - v) * hh); c = c * (1 - .05 * (np.sin((P[:, 0] + P[:, 1]) * 2400) > .2))[:, None]; return np.where(((np.abs(d - .0052) < .0009) & (np.floor((P[:, 0] + P[:, 1]) / .0042) % 2 < 1))[:, None], rgb("#e0b25a"), c)
    cat_fungsi("k_kodok", jahit); W = lambda V: w_batang(V, .815, .955)
    pelat_badan("kodok_dada", f, -.70, .70, lambda u: 1.040 - .006 * abs(u) ** 3, .790, "k_kodok", g=.0010, tonjol=.0015, tebal=.0060, W=W, nu=25, nv=19, rapat=1.9); pelat_badan("kodok_saku", f, -.36, .36, 1.000, .925, "k_kodok", g=.0068, tonjol=.0030, tebal=.0060, W=W, nu=15, nv=11, rapat=1.9)
    pelat_badan("kodok_belakang", f, math.pi - .95, math.pi + .95, lambda u: .930 + .050 * (1 - abs(u)), .790, "k_kodok", g=.0010, tonjol=.0012, tebal=.0060, W=W, nu=25, nv=11, rapat=1.7); lilit("kodok_pinggang", f, lambda t: .806, .0300, .0016, .0062, "k_pinggang", W, 72, rapat=1.4); cat_polos(k_pinggang=gelap(D_, .86))
    for sd in (-1, 1): x = sd * .072; p = A(x, 1.028, permukaan_z(f, x, 1.028) + .0095); jaring("kancing", putar_jaring([(0, -.003), (.0095, -.003), (.0100, .0010), (.0070, .0030), (0, .0024)], p, 16, arah(nrm(A(x * 4, .1, 1)))), BADAN, "kuningan", 45, garis=.0009)
    for i, (x, w_, h) in enumerate(((-.022, "pensil", .034), (.004, "kuningan", .026), (.024, "baja_kunci", .030))): z = permukaan_z(f, x, 1.004) + .0095; jaring("alat_saku", pipa([(x, .985, z), (x, 1.004 + h * .6, z + .001), (x, 1.004 + h, z)], (.0046, .0046, .0030)[i], 6, 9, halus=False), BADAN, w_, garis=.0008)
KOSTUM = [
    dict(id="teratai_senja", nama="Teratai Senja", ganti=[("#2e4d4c", "#74283e"), ("#1d2d2d", "#451a28"), ("#20403f", "#5e2134"), ("#123a39", "#4a1a2c"), ("#2c8f80", "#cf4a68"), ("#4fb39e", "#ee7c8c"), ("#7fe0c0", "#ffb3b0"), ("#d08f38", "#f2dcc0"), ("#a8722c", "#d2b294"), ("#76553b", "#47465a"), ("#5d422f", "#363546"), ("#a9805a", "#77768c"), ("#573827", "#4e2f2c"), ("#6c4731", "#64403a"), ("#8a6141", "#84564a"), ("#4a3023", "#42292a"), ("#794e34", "#6e4238"), ("#b98a3c", "#cf8d6e"), ("#8a6227", "#965a42"), ("#c99740", "#dc9c7c"), ("#b06b44", "#b8586a"), ("#eee6d1", "#f6ece4"), ("#4a78a9", "#b0506c")], lebar=.050, kecuali=("pensil", "kayu_pensil", "penghapus", "tangan")),
    dict(id="bengkel_malam", nama="Bengkel Malam", ganti=[("#2e4d4c", "#2c3766"), ("#1d2d2d", "#1a2140"), ("#20403f", "#232c54"), ("#123a39", "#182250"), ("#2c8f80", "#4b5fd0"), ("#4fb39e", "#7f97ee"), ("#7fe0c0", "#bcd0ff"), ("#d08f38", "#9cc0e2"), ("#a8722c", "#7398bc"), ("#76553b", "#4b5162"), ("#5d422f", "#383d4c"), ("#a9805a", "#7a8296"), ("#573827", "#34343f"), ("#6c4731", "#444552"), ("#8a6141", "#62657a"), ("#4a3023", "#2c2c38"), ("#794e34", "#464858"), ("#895b3b", "#50536a"), ("#b98a3c", "#a9b0bd"), ("#8a6227", "#767d8c"), ("#c99740", "#bac2d0"), ("#b06b44", "#8c93a6"), ("#eee6d1", "#e4e9f2"), ("#4a78a9", "#4a78a9")], lebar=.050, kecuali=("pensil", "kayu_pensil", "penghapus", "tangan")),
    dict(id="baju_kodok", nama="Baju Kodok Bengkel", bentuk=pakai(baju_kodok, lambda: TK.kodok.tebal(.0050))),
    dict(id="batik_teratai", nama="Batik Teratai", bentuk=pakai(lambda: s_batik("#1f4a4c", [pola("melati", "#f3c6b4", "#c9973f", .019, .058, 6), pola("truntum", "#c9973f", "#f2dca0", jarak=.046, a=.55)], "#3a2c26", False, False, "#e0b25a", ("#4a3022", "#241712", None, None, "#d8c49a"), tangan_=False), kemeja_luar, "#2a1e1a")),
    dict(id="jas_pameran", nama="Jas Pameran Penemu", bentuk=pakai(lambda: s_jas("#4a3550", "#c08a3a", "#f6f0e2", "#2f8f80", "#3a3040", False, "#e0b25a", lambang=("gerigi", "#e0b25a", "#fff0c0"), tangan_=False, sepatu_=("#3a261c", "#1c1210", None, None, None)), kaus="#2f8f80")),
]
