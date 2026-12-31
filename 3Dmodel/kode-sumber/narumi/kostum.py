# kostum.py - 5 kostum Narumi: samurai petir yang anggun
from lemari import *; from tokoh import *
def dasar_(): warna(); kulit(); kepang_besar(); rambut_narumi(); hiasan_rambut()
def alat_(): katana()
def pakai(f): return lambda: (dasar_(), f(), alat_())
KOSTUM = [
    dict(id="badai_merah", nama="Badai Merah", ganti=[("#443875", "#5e1a26"), ("#9176ad", "#cf6a4e"), ("#7965af", "#a8343c"), ("#9d8dc6", "#e0957a"), ("#523f8c", "#7a2030"), ("#dbcced", "#f6dcc8"), ("#43344f", "#3a2226"), ("#2f2539", "#241a1c"), ("#6c469d", "#a32c34"), ("#7055a3", "#8e2a34"), ("#262954", "#241519"), ("#6b2b4e", "#8a6a2a"), ("#a88cdf", "#e8a07a"), ("#73529f", "#a03038"), ("#6f509d", "#9c2c36"), ("#46324c", "#4a2a2c"), ("#2b2137", "#2a1719")], kulit=('kulit_bahu',)),
    dict(id="kabut_nila", nama="Kabut Nila", ganti=[("#443875", "#1f4a66"), ("#9176ad", "#7fb4c4"), ("#7965af", "#4a8fa8"), ("#9d8dc6", "#9fcbd6"), ("#523f8c", "#25586e"), ("#dbcced", "#dcecf0"), ("#43344f", "#2a3a44"), ("#2f2539", "#1c272e"), ("#6c469d", "#2f7d96"), ("#7055a3", "#3a7f98"), ("#262954", "#173443"), ("#6b2b4e", "#2b5e6b"), ("#a88cdf", "#8fd0de"), ("#73529f", "#357f97"), ("#6f509d", "#2f7088"), ("#46324c", "#2f414b"), ("#2b2137", "#16262f")], kulit=('kulit_bahu',)),
    dict(id="yukata_kilat", nama="Yukata Kembang Api", bentuk=pakai(lambda: s_yukata("#3a2a6e", [pola("bunga", "#c9a4ff", "#ffe08a", .020, .070, 4), pola("petir", "#ffe08a", None, .010, .070, 9)], ("#e0b84e", "#8a5a1e"), "#efe6ff", "#ffffff", "#6c469d", tabi=True, tali_kaki="#6c469d"))),
    dict(id="kebaya_lembayung", nama="Kebaya Lembayung", bentuk=pakai(lambda: s_kebaya("#8a5cc8", "#2e2350", pola("mega", "#a98be0", "#4a3a80", jarak=.075), "#e6d4ff", "#e8c96a", "#3a2a5e"))),
    dict(id="seragam_akademi", nama="Seragam Akademi", bentuk=pakai(lambda: s_seragam("#4a3a78", "#ffffff", "#d8b04a", ("rok", "#5b4a8c"), lambang=("petir", "#ffe08a", None), pita_=True, kotak=("#8a78c0", "#e8c96a")))),
]
