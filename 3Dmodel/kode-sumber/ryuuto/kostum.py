# kostum.py - 5 kostum Ryuuto: naga listrik yang bersemangat
from lemari import *; from tokoh import *
def dasar_(): warna(); kulit(); rambut_ryuuto(); tanduk()
def alat_(): (sarung(), ekor(), tangan(warna="tangan"))
def pakai(f): return lambda: (dasar_(), f(), alat_())
KOSTUM = [
    dict(id="naga_biru", nama="Naga Biru", ganti=[("#7c3f39", "#2f6ac0"), ("#6a292f", "#1e4a92"), ("#723137", "#2658a8"), ("#7b353b", "#2c62b8"), ("#6a2d33", "#224e98"), ("#522225", "#183a74"), ("#b18532", "#5accea"), ("#cd9c3a", "#86e0f4"), ("#b08631", "#58c8e8"), ("#3b3c41", "#27344a"), ("#3f424b", "#2c3c56"), ("#25292f", "#18243a"), ("#3a3b40", "#26334a")]),
    dict(id="naga_zamrud", nama="Naga Zamrud", ganti=[("#7c3f39", "#2a9a68"), ("#6a292f", "#1a6a46"), ("#723137", "#227e54"), ("#7b353b", "#288c5e"), ("#6a2d33", "#1e7048"), ("#522225", "#145236"), ("#b18532", "#e0d850"), ("#cd9c3a", "#f0ec80"), ("#b08631", "#dcd24a"), ("#3b3c41", "#27362f"), ("#3f424b", "#2b4036"), ("#25292f", "#18261f"), ("#3a3b40", "#26342d")]),
    dict(id="varsity_naga", nama="Varsity Naga", bentuk=pakai(lambda: s_varsity("#a82a24", "#26262e", "#ffd23c", "#26262e", ("panjang", "#26262e"), ("#ffd23c", "#ffffff", "#a82a24"), False, ("petir", "#ffd23c", "#ffffff"), False))),
    dict(id="silat_naga", nama="Silat Naga", bentuk=pakai(lambda: s_silat("#1f1d24", "#ffd23c", "#b8302a", ("#6a1a1a", "#ffd23c", "#ffa04a"), False, "#1f1d24", ("petir", "#ffd23c", "#ffffff"), False, motif=pola("sisik", "#2b2832", "#1f1d24", jarak=.044)))),
    dict(id="batik_petir", nama="Batik Sisik Naga", bentuk=pakai(lambda: s_batik("#7a1f1c", [pola("sisik", "#e8a83a", "#7a1f1c", jarak=.046, a=.75), pola("petir", "#ffe68a", None, .013, .062, 7)], "#23222a", False, True, "#ffd23c", tangan_=False))),
]
