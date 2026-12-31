# kostum.py - 5 kostum Mirei: penari kipas musim gugur
from lemari import *; from tokoh import *
def dasar_(): warna(); kulit(); [kepang_mirei(sd) for sd in (-1, 1)]; rambut_mirei()
def alat_(): kipas()
def pakai(f): return lambda: (dasar_(), f(), alat_())
KOSTUM = [
    dict(id="musim_semi", nama="Musim Semi", ganti=[("#bb713c", "#e890a8"), ("#9a442d", "#c25a80"), ("#33201a", "#2c4a34"), ("#533329", "#4a7a54"), ("#bc5a32", "#d8688a"), ("#c9692d", "#e07a9a"), ("#a54b18", "#b84a72"), ("#503728", "#4a6a4c"), ("#81653e", "#a8c088"), ("#39271c", "#34503a"), ("#5e492c", "#84a070"), ("#4f3627", "#46664a"), ("#7d613b", "#a4bc84"), ("#5b3a33", "#3f6a48"), ("#38231f", "#2a4430"), ("#302924", "#5a2f48"), ("#847247", "#a8b478"), ("#4f4330", "#5a7050")]),
    dict(id="musim_dingin", nama="Musim Dingin", ganti=[("#bb713c", "#8fb8e0"), ("#9a442d", "#4f7ab8"), ("#33201a", "#1f2a4a"), ("#533329", "#34467a"), ("#bc5a32", "#4a78c0"), ("#c9692d", "#5a8ad0"), ("#a54b18", "#345ea0"), ("#503728", "#34406a"), ("#81653e", "#a8b8d8"), ("#39271c", "#242e50"), ("#5e492c", "#7a8cb8"), ("#4f3627", "#323e66"), ("#7d613b", "#a0b0d4"), ("#5b3a33", "#2f4070"), ("#38231f", "#1c2644"), ("#302924", "#1c2848"), ("#847247", "#9fb0cc"), ("#4f4330", "#4a5a80")]),
    dict(id="yukata_maple", nama="Yukata Festival Maple", bentuk=pakai(lambda: s_yukata("#7a2a22", [pola("maple", "#ffb04a", "#e0582a", .021, .072, 6), pola("daun", "#ffe08a", "#c9782a", .010, .072, 12)], ("#2f3a4a", "#ffd45a"), "#ffe9c0", "#ffffff", "#ff8a3c", tabi=True, tali_kaki="#ff8a3c"))),
    dict(id="kebaya_jati", nama="Kebaya Daun Jati", bentuk=pakai(lambda: s_kebaya("#e0a03c", "#4a2418", pola("parang", "#d8924a", "#8a4a26", jarak=.066), "#fff0c8", "#fff0c8", "#8a3a22"))),
    dict(id="mantel_gugur", nama="Mantel Jalan-jalan", bentuk=pakai(lambda: s_mantel("#a8623a", ("#e8c96a", "#8a3a22"), ("rok", "#4a2c22", None, True, "#3a2620"), ("#5a3526", "#2a1a14"), "#ffe3b0", True, None, pola("kotak", "#7a3e22", "#e8b060", jarak=.060)))),
]
