# kostum.py - 5 kostum Selene: pemanah bulan yang anggun
from lemari import *; from tokoh import *
def dasar_(): warna(); kulit(); rambut_selene()
def alat_(): (tempat_panah(), busur())
def pakai(f): return lambda: (dasar_(), f(), alat_())
KOSTUM = [
    dict(id="bulan_merah", nama="Bulan Merah", ganti=[("#54628a", "#9a3a4a"), ("#343959", "#561a2a"), ("#8f94bc", "#c89aa4"), ("#989dc4", "#d4a8b0"), ("#323856", "#521a2a"), ("#878eb3", "#c88a90"), ("#737ba0", "#a86a74"), ("#59668c", "#9a4454"), ("#373d5c", "#5a2030"), ("#23253a", "#30121c"), ("#232539", "#30121c"), ("#6e779f", "#a85a68"), ("#3f476a", "#6a2436"), ("#363b5a", "#561e2c"), ("#606b89", "#8a4a54"), ("#d4d7ea", "#f4dcd8"), ("#c5c9e1", "#e8c4c0"), ("#cfcfdb", "#f0d8d4"), ("#b7b8ca", "#dcb4b0")]),
    dict(id="aurora_hijau", nama="Bulan Aurora", ganti=[("#54628a", "#2f8a80"), ("#343959", "#123f48"), ("#8f94bc", "#9acac4"), ("#989dc4", "#a8d6ce"), ("#323856", "#123c46"), ("#878eb3", "#7ac0b8"), ("#737ba0", "#5a9e9a"), ("#59668c", "#34867e"), ("#373d5c", "#16444c"), ("#23253a", "#0e2a32"), ("#232539", "#0e2a32"), ("#6e779f", "#4a9a92"), ("#3f476a", "#1c5a5c"), ("#363b5a", "#14424a"), ("#606b89", "#3f7a78")]),
    dict(id="gaun_purnama", nama="Gaun Purnama", bentuk=pakai(lambda: s_gaun("#eef0fb", "#dfe4f8", pola("bulan", "#8a9ae0", "#c9a4f5", .017, .066, 4, putar=16), "#9db4ff", "#b8c4f4", .345, .190, gradasi="#8a9ad8", lebar=1.26))),
    dict(id="kebaya_bulan", nama="Kebaya Sinar Bulan", bentuk=pakai(lambda: s_kebaya("#a8b4e8", "#2a3056", pola("ombak", "#4a5488", "#8a98d0", jarak=.060), "#ffffff", "#eef0ff", "#4a5488"))),
    dict(id="mantel_kutub", nama="Mantel Malam Kutub", bentuk=pakai(lambda: s_mantel("#dfe4f4", ("#6a7cc0", "#dfe4f4"), ("panjang", "#3a4268"), ("#8a90ac", "#4a4e66"), "#8a9ae0", True, "#ffffff", pola("es", "#b0bce4", None, .013, .072), lambang=("bulan", "#8a9ae0", "#c9a4f5")))),
]
