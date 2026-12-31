# kostum.py - 5 kostum Talia: ksatria penjaga yang teguh
from lemari import *; from tokoh import *
def dasar_(): warna(); kulit(); rambut_talia()
def alat_(): (pedang_panjang(), perisai())
def pakai(f): return lambda: (dasar_(), f(), alat_())
KOSTUM = [
    dict(id="zirah_perunggu", nama="Zirah Perunggu", ganti=[("#808292", "#8a5a38"), ("#abaebb", "#c89060"), ("#666879", "#7a4a2c"), ("#a8aab6", "#c08a5a"), ("#999ba9", "#b07848"), ("#7b7d8d", "#86583a"), ("#babcc8", "#d09a68"), ("#7f8191", "#8a5a3a"), ("#c0c2ce", "#d49e6c"), ("#868899", "#946040"), ("#c1c3cf", "#d49e6c"), ("#818393", "#8c5c3a"), ("#c3c5d1", "#d8a472"), ("#8e909f", "#a06a44"), ("#212437", "#3a1a1e"), ("#454a68", "#6e3034"), ("#4b4c74", "#7a3436"), ("#37395b", "#5a2428"), ("#393e58", "#5c282c"), ("#2e294b", "#4a1c20"), ("#4a436d", "#7a3438"), ("#2b2934", "#2c1a18"), ("#212338", "#34181a"), ("#303344", "#40221e"), ("#444753", "#5a3a28")]),
    dict(id="zirah_zamrud", nama="Zirah Zamrud", ganti=[("#212437", "#12362c"), ("#454a68", "#2f7a5e"), ("#4b4c74", "#2f7a5c"), ("#37395b", "#1f5a44"), ("#393e58", "#1f5442"), ("#2e294b", "#14402f"), ("#4a436d", "#2c6e54"), ("#212338", "#10302a"), ("#303344", "#1c4436"), ("#9a9ca9", "#b0c4a8"), ("#dedad3", "#f0ecd0"), ("#e8e4df", "#f4f0d8"), ("#6a6d85", "#4f8a70")]),
    dict(id="seragam_penjaga", nama="Seragam Penjaga Gerbang", bentuk=pakai(lambda: s_seragam("#33406e", "#f4f1ea", "#8a2f3f", ("rok", "#8d94b4"), lambang=("perisai", "#cfd6ea", "#33406e"), kotak=("#5a648c", "#e0e4f4"), garis_dasi="#d8c07a"))),
    dict(id="gaun_bulan", nama="Gaun Biru Bulan", bentuk=pakai(lambda: s_gaun("#5a6cb0", "#3a4478", pola("bintang5", "#cfe0ff", None, .009, .050), "#cfd6ea", "#e6ecff", .345, .200, gradasi="#8aa0e8", kerah_="#e6ecff", kancing="#e6ecff"))),
    dict(id="mantel_menara", nama="Mantel Jaga Malam", bentuk=pakai(lambda: s_mantel("#4a4a68", ("#8a3a4a", None), ("panjang", "#26263a"), ("#4a3428", "#1f1612"), "#cfd6ea", True, "#d6d4e0", lambang=("perisai", "#cfd6ea", "#4a4a68")))),
]
