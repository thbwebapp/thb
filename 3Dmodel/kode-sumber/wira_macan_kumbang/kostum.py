# kostum.py - 5 kostum Wira, Macan Kumbang: pendekar macan kumbang
from lemari import *; from tokoh import *
def dasar_(): warna(); kulit(); rambut_dasar(); rambut_jabrik(panjang=1.15, naik=1.1); poni("acak"); rambut_samping(y=1.250, tebal=.85); telinga()
def alat_(): (ekor(), tangan("cakar", kuku_panjang=True))
def pakai(f): return lambda: (dasar_(), f(), alat_())
KOSTUM = [
    dict(id="macan_salju", nama="Macan Salju", ganti=[("#422218", "#4a5a70"), ("#d7b57b", "#e4ecf4"), ("#23212f", "#343e54"), ("#4a2f25", "#5c6a80"), ("#3f2f51", "#8a9cb8"), ("#be8e3d", "#eef4fa"), ("#792b3f", "#3a5a8a"), ("#17151d", "#28303e"), ("#d95629", "#3a80d0"), ("#32231b", "#4a5668"), ("#dfa73b", "#c4d4e8"), ("#3a251f", "#4a5a70")]),
    dict(id="macan_api", nama="Macan Api", ganti=[("#422218", "#5a1814"), ("#d7b57b", "#ffc868"), ("#23212f", "#3a1a1c"), ("#4a2f25", "#5e2a1c"), ("#3f2f51", "#8a2a20"), ("#be8e3d", "#ffb040"), ("#792b3f", "#c8501e"), ("#17151d", "#2a1012"), ("#d95629", "#ffb42a"), ("#32231b", "#4a2016"), ("#dfa73b", "#ffe07a"), ("#3a251f", "#5a2418")]),
    dict(id="silat_macan", nama="Silat Macan", bentuk=pakai(lambda: s_silat("#1f1a2a", "#e0702a", "#e0702a", ("#2a1c44", "#e8a04a", "#ffd27a"), False, "#1f1a2a", ("tapak", "#e8a04a", "#ffd27a"), False))),
    dict(id="batik_macan", nama="Batik Parang Macan", bentuk=pakai(lambda: s_batik("#4a2c1a", pola("parang", "#e8b060", "#a86a30", jarak=.064), "#241f30", False, False, "#ffd27a", tangan_=False))),
    dict(id="olahraga_macan", nama="Kaos Pelari Rimba", bentuk=pakai(lambda: s_olahraga("#5a3f9a", "#ffa04a", ("pendek", "#26213a"), ("#ffa04a", "#ffffff", "#5a3f9a"), False, ("tapak", "#ffa04a", "#ffd27a"), "#2f2650", False, False))),
]
