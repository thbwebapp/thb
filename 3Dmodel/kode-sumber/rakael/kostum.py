# kostum.py - 5 kostum Rakael: pengembara hutan yang sabar
from lemari import *; from tokoh import *
def dasar_(): warna(); kulit(); rambut_rakael()
def alat_(): pedang_panjang()
def pakai(f): return lambda: (dasar_(), f(), alat_())
KOSTUM = [
    dict(id="rimba_gugur", nama="Rimba Gugur", ganti=[("#2c322b", "#3a2418"), ("#333931", "#4a2e1e"), ("#353529", "#4a2a1a"), ("#585843", "#8a5230"), ("#55634f", "#a85a2a"), ("#445042", "#86441f"), ("#4d4e3b", "#7a4426"), ("#4a543f", "#8e4c24"), ("#847c64", "#b08a50"), ("#4a4b39", "#74401f"), ("#4f513d", "#7e482a"), ("#3f3c32", "#4a3222")]),
    dict(id="rimba_salju", nama="Rimba Salju", ganti=[("#2c322b", "#34404e"), ("#333931", "#3e4c5c"), ("#353529", "#4a5a6c"), ("#585843", "#8a9eb2"), ("#55634f", "#c4d4e2"), ("#445042", "#9cb2c6"), ("#4d4e3b", "#6a8096"), ("#4a543f", "#a4b8ca"), ("#847c64", "#d8dce0"), ("#4a4b39", "#647a90"), ("#4f513d", "#70889e"), ("#3f3c32", "#4c5662"), ("#a1937b", "#c8ccd0"), ("#866e3d", "#6a94b8"), ("#6c552b", "#4c7498")]),
    dict(id="batik_daun", nama="Batik Daun Jati", bentuk=pakai(lambda: s_batik("#2f4a34", [pola("daun", "#d8b868", "#5a8a4a", .020, .058, 4), pola("titik", "#e8d49a", None, .004, .029, 9)], "#2e2820", True, True, "#e8d49a"))),
    dict(id="silat_rimba", nama="Silat Rimba", bentuk=pakai(lambda: s_silat("#2c3a2a", "#c9a45a", "#8a5a2a", ("#3a2a1a", "#c9a45a", "#e8d49a"), True, "#23241c", ("daun", "#8fc47a", "#e8d49a")))),
    dict(id="mantel_kelana", nama="Mantel Musim Dingin", bentuk=pakai(lambda: s_mantel("#6a5a3e", ("#4f7a50", "#d8c89a"), ("panjang", "#3a3a2c"), ("#4a3424", "#221812"), "#d8c89a", True, "#e8dcc4"))),
]
