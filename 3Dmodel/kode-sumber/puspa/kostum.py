# kostum.py - 5 kostum Puspa: pendekar bunga yang ceria
from lemari import *; from tokoh import *
def dasar_(): warna(); kulit(); [kepang(j, sd) for j in ("depan", "blk") for sd in (-1, 1)]; rambut_puspa(); hiasan_rambut()
def alat_(): katana()
def pakai(f): return lambda: (dasar_(), f(), alat_())
KOSTUM = [
    dict(id="peoni_biru", nama="Peoni Biru", ganti=[("#4e202d", "#1f3560"), ("#703443", "#2f4f86"), ("#d5778f", "#7aa6dc"), ("#e4baae", "#a9c8ee"), ("#abc7a0", "#a8c0dc"), ("#c99589", "#8fb0d8"), ("#27493f", "#3a2f5e"), ("#325b4d", "#4a3f78"), ("#2d5447", "#43386c"), ("#dc8198", "#86b4e8"), ("#2f584b", "#463a70"), ("#5a2b3b", "#243a64"), ("#b85a67", "#4a7ac0"), ("#9ab77a", "#9f8fd0"), ("#97b577", "#9f8fd0"), ("#94bb7d", "#9c8cd0"), ("#9d3759", "#3a5aa0")]),
    dict(id="senja_persik", nama="Senja Persik", ganti=[("#4e202d", "#8a4a1e"), ("#703443", "#b86a2e"), ("#d5778f", "#f0a060"), ("#e4baae", "#f8cf9a"), ("#abc7a0", "#e8d49a"), ("#c99589", "#e8a070"), ("#27493f", "#7a2f2a"), ("#325b4d", "#96403a"), ("#2d5447", "#8a3a34"), ("#dc8198", "#f4a868"), ("#2f584b", "#8a3a34"), ("#5a2b3b", "#7a3e1e"), ("#b85a67", "#d8703a"), ("#9ab77a", "#e0b84e"), ("#97b577", "#dcb04a"), ("#94bb7d", "#e6bc50"), ("#9d3759", "#b04a2a")]),
    dict(id="yukata_sakura", nama="Yukata Sakura", bentuk=pakai(lambda: s_yukata("#f7dfe6", pola("sakura", "#e87a9c", "#ffe08a", .019, .064), ("#7fae6a", "#3f7048"), "#c9446a", "#ffffff", "#e87a9c", tali_kaki="#c9446a"))),
    dict(id="kebaya_melati", nama="Kebaya Melati", bentuk=pakai(lambda: s_kebaya("#6fa886", "#5a2434", pola("kawung", "#f0b8a0", "#a04a58", jarak=.044), "#ffffff", "#f0d488", "#8a2f4a"))),
    dict(id="pelaut_semi", nama="Pelaut Musim Semi", bentuk=pakai(lambda: s_pelaut("#fff8f6", "#d9688a", "#ffffff", "#4f9a6a", ("rok", "#d9688a"), ("#7a3a4a", "#4a2430", None, None, None)))),
]
