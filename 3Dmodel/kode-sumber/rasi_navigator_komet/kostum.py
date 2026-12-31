from lemari import *; from tokoh import *
def dasar_(): warna(); kulit(); rambut_r()
def pakai(f): return lambda: (dasar_(), f(), astrolab())
KOSTUM = [
    dict(id="laut_dalam", nama="Laut Dalam", ganti=[("#efe4cc", "#2c4a78"), ("#1f7a6c", "#e8b64a"), ("#1f6a60", "#f0e8d8"), ("#e0d0ae", "#24406a"), ("#3a3f4a", "#22283a"), ("#e8873a", "#4ac8d8"), ("#6a4630", "#3a2c28")]),
    dict(id="fajar_mars", nama="Fajar Mars", ganti=[("#efe4cc", "#a83c2c"), ("#1f7a6c", "#2a2c36"), ("#1f6a60", "#f0dcc0"), ("#e0d0ae", "#8a2e22"), ("#3a3f4a", "#2a2c36"), ("#e8873a", "#f2d08a"), ("#6a4630", "#4a3028")]),
    dict(id="seragam_observasi", nama="Seragam Klub Antariksa", bentuk=pakai(lambda: s_seragam("#f2ede0", "#1f6a60", "#e8873a", ("panjang", "#2f3a48"), ("#3a2c24", "#1c1612", None, None, None), P_=False, lis="#1f7a6c", lambang=("bintang5", "#e8873a", "#1f7a6c")))),
    dict(id="hoodie_komet", nama="Hoodie Komet", bentuk=pakai(lambda: s_hoodie("#2f8a7c", ("panjang", "#3a3f4a"), ("#f4f0e4", "#e8873a", None), "#ffe0a0", False, ("bintang5", "#ffd45a", "#ffffff"), punggung=("bintang5", "#ffd45a", "#ffffff")))),
    dict(id="mantel_pelaut", nama="Mantel Pelaut Bintang", bentuk=pakai(lambda: s_mantel("#22506a", ("#e8873a", "#f4e4c0"), ("panjang", "#2a2f3a"), ("#4a3226", "#241a14"), "#e8c06a", False))),
]
