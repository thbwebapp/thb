# kostum.py - 5 kostum Yuna: penjaga lentera yang lembut
from lemari import *; from tokoh import *
def dasar_(): warna(); kulit(); rambut_yuna()
def alat_(): (jimat_kertas(), lentera(tali_pinggang()))
def pakai(f): return lambda: (dasar_(), f(), alat_())
KOSTUM = [
    dict(id="lentera_biru", nama="Lentera Biru", ganti=[("#3f3331", "#26304a"), ("#682f2c", "#2a5a9a"), ("#78332f", "#2c60a4"), ("#702f2b", "#28589c"), ("#793330", "#2f64a8"), ("#873532", "#3a78c4"), ("#732a27", "#285a9c"), ("#37332f", "#262e40"), ("#352d2b", "#242c3e"), ("#3d3533", "#2c364a"), ("#3b3535", "#28324a"), ("#393333", "#26304a"), ("#3b3331", "#28324a"), ("#cda697", "#a8c0e0"), ("#ecd6c2", "#d6e6f8"), ("#5c4f47", "#4a5a78")]),
    dict(id="lentera_zamrud", nama="Lentera Zamrud", ganti=[("#3f3331", "#24382e"), ("#682f2c", "#2a7a54"), ("#78332f", "#2c7e58"), ("#702f2b", "#287650"), ("#793330", "#2f845c"), ("#873532", "#3a9a6c"), ("#732a27", "#257048"), ("#37332f", "#24332c"), ("#352d2b", "#22302a"), ("#3d3533", "#2a3c33"), ("#3b3535", "#26392f"), ("#393333", "#24372d"), ("#3b3331", "#26392f"), ("#cda697", "#a8d8b8"), ("#ecd6c2", "#daf2dc"), ("#5c4f47", "#4a6a58")]),
    dict(id="yukata_lentera", nama="Yukata Malam Lentera", bentuk=pakai(lambda: s_yukata("#2a2238", [pola("lentera", "#ff7a4a", "#ffe0a0", .020, .076, 5, putar=10), pola("titik", "#ffe0a0", None, .005, .038, 9)], ("#c23a32", "#ffd88a"), "#c23a32", "#ffffff", "#ffd88a", tabi=True, tali_kaki="#c23a32"))),
    dict(id="kebaya_putih", nama="Kebaya Putih Merah", bentuk=pakai(lambda: s_kebaya("#f6efe8", "#6a1f1e", pola("kawung", "#e8b88a", "#a8443a", jarak=.044), "#e8a090", "#d8b25a", "#a8302c"))),
    dict(id="pelaut_merah", nama="Pelaut Senja", bentuk=pakai(lambda: s_pelaut("#fbf6f0", "#8a2a2c", "#ffffff", "#2a2428", ("rok", "#8a2a2c"), ("#3a2620", "#1f1512", None, None, None)))),
]
