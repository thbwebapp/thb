# kostum.py - 5 kostum Kaien: pendekar api yang garang
from lemari import *; from tokoh import *
def dasar_(): warna(); kulit(); rambut_kaien()
def alat_(): katana()
def pakai(f): return lambda: (dasar_(), f(), alat_())
KOSTUM = [
    dict(id="api_biru", nama="Api Biru", ganti=[("#462d2c", "#1e2a48"), ("#884a2d", "#2f7ad8"), ("#884a2e", "#2f7ad8"), ("#3a3132", "#202a40"), ("#5a2b25", "#1f4a8a"), ("#5c2323", "#1c4484"), ("#7c4f34", "#3a6aa8"), ("#654029", "#2a5288"), ("#7a4d31", "#3a68a4"), ("#623c25", "#284e84"), ("#752d2c", "#2a62b0"), ("#672826", "#225298"), ("#3f3f3f", "#2e3644"), ("#4e3a30", "#2b303c"), ("#433129", "#262a35"), ("#634839", "#3a4152"), ("#5f4b3b", "#444a58"), ("#7b6d4f", "#8e8a7a"), ("#9c8c6c", "#aaa690"), ("#75716f", "#7c879c"), ("#5c5856", "#565f70"), ("#b6ac9b", "#c4cad4")], kulit=('dada_kulit',)),
    dict(id="abu_putih", nama="Abu Putih", ganti=[("#462d2c", "#b8b0a8"), ("#884a2d", "#e06a2a"), ("#3a3132", "#a49c94"), ("#3f3f3f", "#5a5652"), ("#484646", "#66625e"), ("#5a2b25", "#8a3a22"), ("#5c2323", "#8c3a26"), ("#2d2927", "#8a847e"), ("#363233", "#98908a"), ("#3d393a", "#a49c96"), ("#363435", "#7a746e"), ("#7c4f34", "#c8bcae"), ("#654029", "#a89a8a")], kulit=('dada_kulit',)),
    dict(id="silat_lahar", nama="Silat Lahar", bentuk=pakai(lambda: s_silat("#5a1a16", "#ff9a3a", "#2a2020", ("#231618", "#ff8a2a", "#ffd27a"), False, "#2a1c1c", ("api", "#ffb04a", "#fff0c0")))),
    dict(id="batik_api", nama="Batik Lidah Api", bentuk=pakai(lambda: s_batik("#2a1a1a", [pola("api", "#ff7a2a", "#ffd27a", .022, .060, 4, putar=18), pola("titik", "#ffd27a", None, .004, .030, 9)], "#1f1a1c", False, True, "#ffb04a"))),
    dict(id="mantel_bara", nama="Mantel Bara", bentuk=pakai(lambda: s_mantel("#8a2a1e", ("#2a2226", "#ff8a2a"), ("longgar", "#2a2628"), ("#3a2a24", "#1c1412"), "#ffc14a", False, "#e8d8c0", lambang=("api", "#ffc14a", "#fff0c0")))),
]
