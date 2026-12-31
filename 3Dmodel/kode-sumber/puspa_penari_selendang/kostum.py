from lemari import *; from tokoh import *
def dasar_(): warna(); kulit(); rambut_p()
def pakai(f): return lambda: (dasar_(), f(), selendang())
KOSTUM = [
    dict(id="merah_saga", nama="Merah Saga", ganti=[("#2566a8", "#a8322c"), ("#8cc4f0", "#f0a08c"), ("#c08a2c", "#3a2a28"), ("#f2d27a", "#d8a53c"), ("#8a2f2a", "#d8a53c"), ("#2f7ac0", "#c8463c"), ("#f6fbff", "#fff4ea"), ("#d8a53c", "#d8a53c")]),
    dict(id="hijau_lontar", nama="Hijau Lontar", ganti=[("#2566a8", "#2f7a4a"), ("#8cc4f0", "#a8e0a0"), ("#c08a2c", "#8a5a2c"), ("#f2d27a", "#e8c98a"), ("#8a2f2a", "#24503a"), ("#2f7ac0", "#4a9a5a"), ("#f6fbff", "#fbfff4"), ("#d8a53c", "#d8a53c")]),
    dict(id="seragam_sanggar", nama="Seragam Sanggar", bentuk=pakai(lambda: s_olahraga("#f4f0e4", "#2566a8", ("panjang", "#2566a8")))),
    dict(id="yukata_laut", nama="Baju Pesta Laut", bentuk=pakai(lambda: s_gaun("#1f4f8a", "#d8a53c"))),
    dict(id="silat_melati", nama="Silat Melati", bentuk=pakai(lambda: s_silat("#f4efe4", "#2566a8"))),
]
