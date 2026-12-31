from lemari import *; from tokoh import *
def dasar_(): warna(); kulit(); rambut_p()
def pakai(f): return lambda: (dasar_(), f(), pedang_())
KOSTUM = [
    dict(id="mawar_salju", nama="Mawar Salju", ganti=[("#f7efe2", "#eef4fb"), ("#26202a", "#3a5a8a"), ("#d8364e", "#7ab0e8"), ("#b8263e", "#4a86c8"), ("#ec5a70", "#b8dcf8"), ("#e0b04a", "#c8d4e4")]),
    dict(id="mawar_hitam", nama="Mawar Hitam", ganti=[("#f7efe2", "#2a2430"), ("#26202a", "#b8263e"), ("#d8364e", "#e8b64a"), ("#b8263e", "#3a2c3a"), ("#ec5a70", "#6a4a5a"), ("#e0b04a", "#e0b04a")]),
    dict(id="seragam_teater", nama="Seragam Klub Teater", bentuk=pakai(lambda: s_seragam("#7a2434", "#fff8ee", "#e0b04a", ("rok", "#8a6a5a"), ("#3a2026", "#241418", None, None, None), lis="#e0b04a", lambang=("bunga", "#ffd0d8", "#e0b04a"), pita_=True))),
    dict(id="gaun_gala", nama="Gaun Gala", bentuk=pakai(lambda: s_gaun("#c22e48", "#e2566c", pola("bunga", "#ffd0d8", "#ffe8b0", .020, .070), "#f0c860", "#fff0f0", gradasi="#8a1f36", hem=.30))),
    dict(id="hoodie_latihan", nama="Hoodie Latihan", bentuk=pakai(lambda: s_hoodie("#f4e4dc", ("ketat", "#3a2c36"), ("#d8364e", "#ffffff", None), "#d8364e", True, ("bunga", "#d8364e", "#e0b04a"), punggung=("bunga", "#d8364e", "#e0b04a")))),
]
