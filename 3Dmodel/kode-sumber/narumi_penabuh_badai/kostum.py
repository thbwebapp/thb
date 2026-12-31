from lemari import *; from tokoh import *
def dasar_(): warna(); kulit(); rambut_n()
def pakai(f): return lambda: (dasar_(), f(), pemukul())
KOSTUM = [
    dict(id="ombak_biru", nama="Ombak Biru", ganti=[("#c4583a", "#2f6fae"), ("#b04a34", "#2c5a94"), ("#7f3022", "#1c3a66"), ("#efe3c6", "#e6f0f6"), ("#dcc692", "#a9cfe6"), ("#1f7a68", "#e8b64a"), ("#26463f", "#22344e")]),
    dict(id="malam_festival", nama="Malam Festival", ganti=[("#c4583a", "#e8a23c"), ("#b04a34", "#2b2a3a"), ("#7f3022", "#17161f"), ("#efe3c6", "#3c3a52"), ("#dcc692", "#56537a"), ("#1f7a68", "#d8583a"), ("#26463f", "#e8dcc0")]),
    dict(id="silat_guntur", nama="Silat Guntur", bentuk=pakai(lambda: s_silat("#1f4a40", "#e8b64a"))),
    dict(id="hoodie_studio", nama="Hoodie Studio", bentuk=pakai(lambda: s_hoodie("#e0b03a", ("panjang", "#2a4a44"), ("#f2ead8", "#c4583a", None), "#1f5a4a", True, ("petir", "#1f5a4a", "#ffffff"), punggung=("petir", "#1f5a4a", "#fff3c0")))),
    dict(id="batik_parade", nama="Batik Parade", bentuk=pakai(lambda: s_batik("#8a3a2a", pola("mega", "#e8c27a", "#2f8a78", jarak=.070), "#2a2622", True, False, "#e8c96a"))),
]
