# kostum.py - 5 kostum Rasi: peramal bintang yang tenang
from lemari import *; from tokoh import *
def dasar_(): warna(); kulit(); rambut_rasi(); ikat_kepala(); kacamata()
def alat_(): None
def pakai(f): return lambda: (dasar_(), f(), alat_())
KOSTUM = [
    dict(id="fajar_jingga", nama="Fajar Jingga", ganti=[("#474859", "#7a3f28"), ("#343644", "#4e281c"), ("#5f4382", "#e08a3a"), ("#3d3d47", "#4a3228"), ("#35353f", "#3c2820"), ("#604b76", "#d8782e"), ("#796292", "#f0a85a"), ("#373548", "#5e3222"), ("#543d73", "#b86428"), ("#292a2f", "#30201a"), ("#292942", "#7a3a1e"), ("#40404a", "#50362a"), ("#8f7cc4", "#f4b868"), ("#23232b", "#2a1c18")], kulit=('perut',)),
    dict(id="aurora", nama="Aurora", ganti=[("#474859", "#2a6468"), ("#343644", "#173e44"), ("#5f4382", "#3fb08a"), ("#3d3d47", "#26444a"), ("#35353f", "#1d363c"), ("#604b76", "#2f9a7c"), ("#796292", "#6cd0a8"), ("#373548", "#1c4a50"), ("#543d73", "#2a8a72"), ("#292a2f", "#16282c"), ("#292942", "#1a5a5a"), ("#40404a", "#2a4a50"), ("#8f7cc4", "#8fe8c0")], kulit=('perut',)),
    dict(id="varsity_rasi", nama="Varsity Rasi Bintang", bentuk=pakai(lambda: s_varsity("#4a3a86", "#ece8f6", "#38b8e8", "#1d1b2a", ("panjang", "#24232f"), ("#ece8f6", "#ffffff", "#7a5cf0"), False, ("bintang", "#a8f4ff", "#ffffff")))),
    dict(id="jas_observatorium", nama="Jas Observatorium", bentuk=pakai(lambda: s_jas("#23264a", "#5a48a0", "#ffffff", "#38b8e8", "#1c1d33", False, "#c9d6ff", .540, pola("bintang", "#a8b4ff", "#ffffff", .008, .034), ("bintang", "#ffffff", "#a8f4ff"), "#3a3f78"))),
    dict(id="mantel_salju", nama="Mantel Malam Bersalju", bentuk=pakai(lambda: s_mantel("#565a78", ("#7a5cf0", "#c9b8ff"), ("panjang", "#24232f"), ("#2a2833", "#16151c"), "#d6ccff", False, "#eef0fa", pola("es", "#8a90b8", None, .012, .070, 3, .8), lambang=("bintang", "#d6ccff", "#ffffff")))),
]
