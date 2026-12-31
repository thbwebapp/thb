# kostum.py - 5 kostum Aurelia: ksatria cahaya bersayap
from lemari import *; from tokoh import *
def dasar_(): warna(); kulit(); rambut_aurelia(); hiasan_kepala()
def alat_(): pedang_panjang()
def pakai(f): return lambda: (dasar_(), f(), alat_())
KOSTUM = [
    dict(id="zirah_mawar", nama="Zirah Mawar", ganti=[("#37558d", "#8e2f4a"), ("#3a5a94", "#9a3450"), ("#29426f", "#6a2038"), ("#2e3350", "#4a2230"), ("#3c4264", "#5e2c3e"), ("#23253a", "#381a26"), ("#395993", "#a03a56"), ("#333646", "#4a2632"), ("#bb9352", "#d8a878"), ("#cbc9d4", "#f0dce0")]),
    dict(id="zirah_malam", nama="Zirah Tengah Malam", ganti=[("#9998a4", "#3a3d50"), ("#c3c5d0", "#5a5f78"), ("#b4b5c2", "#4c5068"), ("#afb1be", "#484c62"), ("#b8bac7", "#50556c"), ("#aaaab7", "#464a60"), ("#a8a9b7", "#464a60"), ("#7b7b8b", "#2c2f40"), ("#b3b1b7", "#4c5068"), ("#868899", "#363a4c"), ("#b6b8c4", "#4e526a"), ("#8a8c9c", "#383c50"), ("#c1c2ce", "#565b74"), ("#37558d", "#5a3f9a"), ("#3a5a94", "#5f45a0"), ("#29426f", "#3a2a70"), ("#395993", "#6348a8"), ("#cbc9d4", "#8a86a8"), ("#f3f2f0", "#b8b4d0"), ("#a4a1b2", "#4a4668"), ("#efeeee", "#7a7698"), ("#a9a6b7", "#4e4a6e")]),
    dict(id="gaun_fajar", nama="Gaun Pesta Fajar", bentuk=pakai(lambda: s_gaun("#f6f0e6", None, pola("bintang", "#e0b04a", "#ffffff", .012, .052), "#e0b04a", "#e0b04a", .115, .200, gradasi="#7fa8e0", kancing="#e0b04a"))),
    dict(id="zirah_latihan", nama="Seragam Latihan Ksatria", bentuk=pakai(lambda: s_zirah("#f0ece2", "#c9b27a", "#8a6a2a", "#3a4a78", "#3a5a94", True, ("sayap", "#ffffff", "#8a6a2a"), ("#6a4a32", "#2c2018"), "#6a4a32", True, "#6a4a32"))),
    dict(id="mantel_utara", nama="Mantel Benteng Utara", bentuk=pakai(lambda: s_mantel("#3f64a8", ("#f2e6c8", "#c9a24a"), ("panjang", "#e6e2da"), ("#6a4a32", "#2c2018"), "#ffd98a", True, "#ffffff", lambang=("sayap", "#ffd98a", "#ffffff")))),
]
