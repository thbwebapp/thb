# kostum.py - 5 kostum Chika: pahlawan suara yang riang
from lemari import *; from tokoh import *
def dasar_(): warna(); kulit(); rambut_chika(); headphone()
def alat_(): (meriam(), tangan(warna="tangan"))
def pakai(f): return lambda: (dasar_(), f(), alat_())
KOSTUM = [
    dict(id="neon_biru", nama="Neon Biru", ganti=[("#ad577e", "#3a86d8"), ("#6d294b", "#1c4a86"), ("#3b3946", "#22304c"), ("#474555", "#2a3a5a"), ("#84819f", "#6a92c8"), ("#8481a0", "#6e96cc"), ("#625f7e", "#46689c"), ("#585072", "#2f6ab0"), ("#585272", "#345a90"), ("#4a4561", "#2a4a7a"), ("#ad557d", "#3a84d4"), ("#5a497e", "#2468b0"), ("#433464", "#184a86"), ("#534d6d", "#30588e"), ("#575062", "#34527c")]),
    dict(id="neon_jeruk", nama="Neon Jeruk", ganti=[("#ad577e", "#f08430"), ("#6d294b", "#8a3a14"), ("#3b3946", "#43301f"), ("#474555", "#543a24"), ("#84819f", "#d8a060"), ("#8481a0", "#dca464"), ("#625f7e", "#a87038"), ("#585072", "#d8641e"), ("#585272", "#8a5a30"), ("#4a4561", "#704622"), ("#ad557d", "#ee8230"), ("#5a497e", "#c8501a"), ("#433464", "#963a10"), ("#534d6d", "#8a5628"), ("#575062", "#6e4a2c")]),
    dict(id="varsity_konser", nama="Varsity Konser", bentuk=pakai(lambda: s_varsity("#3a2f78", "#ff8ac0", "#62d6ff", "#ffffff", ("rok", "#23203a", None, True, "#23203a", "#ff6fb4"), ("#ff6fb4", "#ffffff", "#62d6ff"), True, ("nada", "#ffe0f2", "#62d6ff"), False))),
    dict(id="pelaut_gema", nama="Pelaut Panggung", bentuk=pakai(lambda: s_pelaut("#ffffff", "#ff6fb4", "#ffffff", "#62d6ff", ("rok", "#62b4e8"), ("#ff6fb4", "#ffffff", None, None, "#ffffff"), True, True, False))),
    dict(id="hoodie_nada", nama="Hoodie Nada", bentuk=pakai(lambda: s_hoodie("#ffd84a", ("pendek", "#3a3a5a", None, True, "#ffffff", "#ff6fb4"), ("#62d6ff", "#ffffff", "#ff6fb4"), "#ffffff", True, ("nada", "#ff4f9a", "#3a3a5a"), None, True, None, False, ("nada", "#ff4f9a", "#3a3a5a")))),
]
