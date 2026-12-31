from lemari import *; from tokoh import *
def dasar_(): warna(); kulit(); rambut_n()
def pakai(f, ekor=None): return lambda: (dasar_(), f(), ekor and (cat_ekor(*ekor), ekor_mantel()), sabit_())
KOSTUM = [
    dict(id="pagi_buta", nama="Pagi Buta", ganti=[("#f3f0ea", "#2c3a52"), ("#e8873a", "#46c8e0"), ("#e07a30", "#2f9ab8"), ("#22242c", "#e8ecf2"), ("#24262f", "#161c2a"), ("#e08a34", "#c8d0dc"), ("#f0ece4", "#22304a")]),
    dict(id="merah_isyarat", nama="Merah Isyarat", ganti=[("#f3f0ea", "#b8302e"), ("#e8873a", "#f2ece0"), ("#e07a30", "#7a1c20"), ("#22242c", "#1c1c22"), ("#24262f", "#24262f"), ("#e08a34", "#d8b25a"), ("#f0ece4", "#2a2a32")]),
    dict(id="seragam_akademi", nama="Seragam Akademi", bentuk=pakai(lambda: s_seragam("#24485a", "#ffffff", "#e8873a", ("rok", "#5a7a8a"), ("#2a2c36", "#1c1c22", None, None, None), lis="#e8873a", lambang=("petir", "#ffffff", "#2fd6c6")))),
    dict(id="kota_malam", nama="Jaket Kota Malam", bentuk=pakai(lambda: s_varsity("#1f2430", "#2fb8ac", "#ff9a3c", "#f4f4f4", ("ketat", "#22242c"), ("#ffffff", "#2fd6c6", None), lambang=("petir", "#ff9a3c", "#ffffff")))),
    dict(id="zirah_badai", nama="Zirah Badai", bentuk=pakai(lambda: s_zirah("#1f4a56", "#dfe6ee", "#ff9a3c", "#22242c", "#2a6a76", True, ("petir", "#2fd6c6", "#ffffff"), sabuk_="#3a2c28"), ("#2a6a76", "#ff9a3c"))),
]
