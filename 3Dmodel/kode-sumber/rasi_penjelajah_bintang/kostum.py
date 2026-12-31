from lemari import *; from tokoh import *
def dasar_(): warna(); kulit(); rambut_r()
def pakai(f): return lambda: (dasar_(), f())
KOSTUM = [
    dict(id="padang_pasir", nama="Padang Pasir", ganti=[("#d99a2a", "#c8683a"), ("#c4861f", "#ae5428"), ("#9a6418", "#7a3a1c"), ("#2c5a72", "#8a7048"), ("#1f4256", "#66512f"), ("#2f9c8c", "#e8c46a"), ("#3fa294", "#d8b05a"), ("#f4ead2", "#f4ead2"), ("#8a5630", "#8a5630")]),
    dict(id="kutub_utara", nama="Kutub Utara", ganti=[("#d99a2a", "#dfe8ee"), ("#c4861f", "#bccad6"), ("#9a6418", "#8a9cb0"), ("#2c5a72", "#3a4a7a"), ("#1f4256", "#283458"), ("#2f9c8c", "#d8583a"), ("#3fa294", "#c84a34"), ("#f4ead2", "#f4ead2"), ("#8a5630", "#6b5648")]),
    dict(id="varsity_peta", nama="Varsity Klub Peta", bentuk=pakai(lambda: s_varsity("#2f7a6c", "#f3e6c4", "#e8a83a", "#f8f2e2", ("panjang", "#4a3a2c"), ("#e8a83a", "#ffffff", None), False, ("bintang5", "#e8a83a", "#ffffff")))),
    dict(id="batik_bintang", nama="Batik Bintang Laut", bentuk=pakai(lambda: s_batik("#1f5a6a", [pola("kawung", "#3f8a94", "#3f8a94", jarak=.060), pola("bintang5", "#ffd87a", "#ffffff", .012, .066, 5)], "#3a2c20", False, False))),
    dict(id="mantel_ekspedisi", nama="Mantel Ekspedisi", bentuk=pakai(lambda: s_mantel("#6a7a3a", ("#e8b64a", "#7a4a1e"), ("panjang", "#4a3a28"), ("#5a3a22", "#2a1a10"), "#e8d8a0", False))),
]
