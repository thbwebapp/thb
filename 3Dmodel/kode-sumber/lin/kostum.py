# kostum.py - 5 kostum Lin: petarung tongkat bambu
from lemari import *; from tokoh import *
def dasar_(): warna(); kulit(); rambut_lin()
def alat_(): tongkat_()
def pakai(f): return lambda: (dasar_(), f(), alat_())
KOSTUM = [
    dict(id="bambu_emas", nama="Bambu Emas", ganti=[("#2e5451", "#6a4a1a"), ("#264746", "#563a12"), ("#527a65", "#d8a83a"), ("#497d67", "#c8942c"), ("#40705c", "#b08024"), ("#406555", "#c08e2c"), ("#3f6453", "#b88628"), ("#28463c", "#7a4e18"), ("#2c4a40", "#84561c"), ("#2b4b41", "#6a441a"), ("#385a4c", "#a87a24"), ("#5c7c61", "#d8ac48"), ("#398666", "#d89a2a"), ("#47a27b", "#f0c050")]),
    dict(id="teratai", nama="Teratai Merah Muda", ganti=[("#2e5451", "#6a2a4e"), ("#264746", "#561f40"), ("#527a65", "#e08aa8"), ("#497d67", "#d0708f"), ("#40705c", "#b85a7c"), ("#406555", "#c8688a"), ("#3f6453", "#c06084"), ("#28463c", "#7a2f58"), ("#2c4a40", "#84365f"), ("#2b4b41", "#6a2a4e"), ("#385a4c", "#b05478"), ("#5c7c61", "#e898b4"), ("#398666", "#c85a88"), ("#47a27b", "#f090b4")]),
    dict(id="silat_bambu", nama="Silat Bambu", bentuk=pakai(lambda: s_silat("#f2f0e6", "#3f8a5c", "#2f7a52", ("#1f4a36", "#d8c060", "#f0e6a8"), True, "#f2f0e6", ("bambu", "#3f8a5c", "#8fc46a")))),
    dict(id="olahraga_lin", nama="Seragam Latihan", bentuk=pakai(lambda: s_olahraga("#2f8a62", "#ffffff", None, ("#ffffff", "#ffffff", "#2f8a62"), True, ("bambu", "#ffffff", "#d8f0a0"), "#1f4a3c"))),
    dict(id="hoodie_bambu", nama="Hoodie Kebun Bambu", bentuk=pakai(lambda: s_hoodie("#a8cf9a", ("pendek", "#2f5a4a", None, True, "#ffffff", "#2f8a62"), ("#ffffff", "#ffffff", "#2f8a62"), "#ffffff", True, ("bambu", "#2f7a52", "#4f9a5a"), None, True, "#f4f2e6"))),
]
