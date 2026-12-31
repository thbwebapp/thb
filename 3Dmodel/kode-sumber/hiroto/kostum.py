# kostum.py - 5 kostum Hiroto: petarung baja yang kokoh
from lemari import *; from tokoh import *
def dasar_(): warna(); kulit(); rambut_hiroto()
def alat_(): (sarung(), tangan(warna="tangan"))
def pakai(f): return lambda: (dasar_(), f(), alat_())
KOSTUM = [
    dict(id="baja_merah", nama="Baja Merah", ganti=[("#3b434e", "#4a2224"), ("#2f3741", "#381a1c"), ("#2d353f", "#3c1c1e"), ("#1b232b", "#2a1214"), ("#767983", "#a04a40"), ("#666972", "#8a3a34"), ("#60636b", "#843834"), ("#6f737c", "#984640"), ("#787b84", "#a24c42"), ("#747781", "#9c4840"), ("#656870", "#883a34"), ("#70737d", "#98443c"), ("#5e616a", "#82362f"), ("#757882", "#a04a40"), ("#61646c", "#86382f"), ("#404a56", "#5a2a2a"), ("#363e48", "#4a2022"), ("#72757f", "#b05a4a"), ("#696c74", "#8a3c36")]),
    dict(id="baja_rimba", nama="Baja Rimba", ganti=[("#3b434e", "#3e4a34"), ("#2f3741", "#2e3a26"), ("#2d353f", "#323c2a"), ("#1b232b", "#1e281a"), ("#767983", "#8a9468"), ("#666972", "#747e54"), ("#60636b", "#6c764e"), ("#6f737c", "#7e885e"), ("#787b84", "#8c966a"), ("#747781", "#88926a"), ("#656870", "#727c56"), ("#70737d", "#808a60"), ("#5e616a", "#6a744c"), ("#757882", "#8a9468"), ("#61646c", "#6e7850"), ("#404a56", "#4c5a3c"), ("#363e48", "#404c30"), ("#72757f", "#98a274"), ("#696c74", "#76805a")]),
    dict(id="olahraga_baja", nama="Seragam Gim", bentuk=pakai(lambda: s_olahraga("#e0862e", "#2a2e3a", ("pendek", "#2a2e3a"), ("#2a2e3a", "#ffffff", "#ffb04a"), False, ("gerigi", "#2a2e3a", "#ffd27a"), "#2a2e3a", False, False))),
    dict(id="batik_baja", nama="Batik Roda Besi", bentuk=pakai(lambda: s_batik("#2c3444", [pola("gerigi", "#ffb04a", "#8a94a8", .019, .058, 4), pola("belah", "#c9d0de", "#2c3444", .010, .058, 9)], "#23262e", False, False, "#ffd27a", tangan_=False))),
    dict(id="silat_besi", nama="Silat Besi", bentuk=pakai(lambda: s_silat("#3a3f4c", "#ffb04a", "#c86a1e", ("#2a2e38", "#c9d0de", "#ffb04a"), False, "#2a2e38", ("gerigi", "#ffb04a", "#fff0d0"), False))),
]
