# kostum.py - 5 kostum Rei: pahlawan angin yang gesit
from lemari import *; from tokoh import *
def dasar_(): warna(); kulit(); rambut_rei(); kacamata()
def alat_(): (bahu(), ransel(), sarung(), tangan(warna="tangan"))
def pakai(f): return lambda: (dasar_(), f(), alat_())
KOSTUM = [
    dict(id="langit_senja", nama="Langit Senja", ganti=[("#38465c", "#5e2640"), ("#3b485e", "#66294a"), ("#3a4964", "#6a2a4c"), ("#394861", "#642848"), ("#324159", "#54203a"), ("#293751", "#4a1c36"), ("#253149", "#40182e"), ("#33405b", "#5a2440"), ("#3b475e", "#66294a"), ("#3c4d68", "#6e2c50"), ("#be7b34", "#ffc850"), ("#ae702f", "#eeb03e"), ("#ba7833", "#fcc24a"), ("#b87330", "#f8bc46"), ("#a8642b", "#e09a34")], lebar=0.075),
    dict(id="badai_hijau", nama="Badai Hijau", ganti=[("#38465c", "#1f5244"), ("#3b485e", "#225a4a"), ("#3a4964", "#235e4c"), ("#394861", "#215848"), ("#324159", "#1c4a3c"), ("#293751", "#173e32"), ("#253149", "#14362c"), ("#33405b", "#1e4e40"), ("#3b475e", "#225848"), ("#3c4d68", "#266452"), ("#be7b34", "#c4dc48"), ("#ae702f", "#aac838"), ("#ba7833", "#c0d844"), ("#b87330", "#bcd440"), ("#a8642b", "#98b430")], lebar=0.075),
    dict(id="hoodie_angin", nama="Hoodie Penerbang", bentuk=pakai(lambda: s_hoodie("#7fd0d8", ("panjang", "#2a3a5a"), ("#ffffff", "#ffffff", "#ffb25a"), "#ffffff", True, ("angin", "#2a5a7a", "#ffffff"), None, False, "#f0f6f8", False))),
    dict(id="olahraga_pelari", nama="Seragam Pelari", bentuk=pakai(lambda: s_olahraga("#ffffff", "#2f9ab0", ("pendek", "#24486a"), ("#ffb25a", "#ffffff", "#24486a"), True, ("angin", "#2f9ab0", "#ffb25a"), "#7fd0d8", False, False))),
    dict(id="batik_mega", nama="Batik Mega Mendung", bentuk=pakai(lambda: s_batik("#1f4a78", pola("mega", "#7fc4e8", "#2f6aa8", jarak=.078), "#23304a", True, False, "#ffd27a", tangan_=False))),
]
