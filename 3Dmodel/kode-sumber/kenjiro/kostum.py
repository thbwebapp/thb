# kostum.py - 5 kostum Kenjiro: petarung jalanan bersyal
from lemari import *; from tokoh import *
def dasar_(): warna(); kulit(); rambut_kenjiro()
def alat_(): golok()
def pakai(f): return lambda: (dasar_(), f(), alat_())
KOSTUM = [
    dict(id="baja_biru", nama="Bayangan Biru", ganti=[("#84342e", "#2f6aa8"), ("#662723", "#1f4a80"), ("#511d1e", "#1c3a62"), ("#5c2525", "#1f4470"), ("#642727", "#234a78"), ("#742d28", "#2c62a0"), ("#5d2221", "#1f4878"), ("#392223", "#1f3048"), ("#40302a", "#2c3440"), ("#46352e", "#343e4c"), ("#3b2e28", "#2a3240"), ("#42332c", "#323c4a")]),
    dict(id="pasir_gurun", nama="Pasir Gurun", ganti=[("#312f32", "#7a6648"), ("#2b292c", "#66543a"), ("#333132", "#8a7250"), ("#4b3c3b", "#9c8260"), ("#353233", "#84694a"), ("#2d2c31", "#4a3c2c"), ("#373233", "#8f7a58"), ("#2a2527", "#5c4a34"), ("#84342e", "#c8783a"), ("#662723", "#a05a28"), ("#511d1e", "#8a4a22"), ("#5c2525", "#9a5a2c"), ("#2d292a", "#4c3a28"), ("#424043", "#8a7a62"), ("#504e51", "#a08e74"), ("#3b3738", "#86704e"), ("#393536", "#806a4a"), ("#27262b", "#4a3a2a")], kulit=()),
    dict(id="silat_bara", nama="Silat Bara", bentuk=pakai(lambda: s_silat("#1c1a1f", "#e0582a", "#c8302a", ("#5a1a1c", "#e88a3a", "#ffd27a"), False, None, ("api", "#ff5a2a", "#ffd27a")))),
    dict(id="hoodie_jalanan", nama="Hoodie Jalanan", bentuk=pakai(lambda: s_hoodie("#8a2428", ("panjang", "#26252b"), ("#26252b", "#e6e2dc", "#e0482e"), "#f2ece2", False, ("api", "#ffb02e", "#fff0c8"), None, True, "#26252b", punggung=("api", "#ffb02e", "#fff0c8")))),
    dict(id="jas_malam", nama="Jas Malam", bentuk=pakai(lambda: s_jas("#25232b", "#a02a2e", "#1d1b22", "#ffb02e", "#1d1b22", False, "#c8483a", .560, None, ("api", "#ffb02e", "#fff0c8"), "#4a2a2e"))),
]
