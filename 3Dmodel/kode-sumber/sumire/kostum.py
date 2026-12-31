# kostum.py - 5 kostum Sumire: pahlawan tumbuhan
from lemari import *; from tokoh import *
def dasar_(): warna(); kulit(); rambut_sumire()
def alat_(): None
def pakai(f): return lambda: (dasar_(), f(), alat_())
KOSTUM = [
    dict(id="kebun_mawar", nama="Kebun Mawar", ganti=[("#38494d", "#5a2038"), ("#39514a", "#662640"), ("#6a815e", "#d06a84"), ("#9cab87", "#f4b8c0"), ("#385549", "#5e2238"), ("#a0ae8a", "#f6c0c4"), ("#84946f", "#dc8a98"), ("#5b6d47", "#9a3a56"), ("#778760", "#cc6a80"), ("#6c7c5b", "#b04c68"), ("#879b72", "#e08ca0"), ("#526243", "#8a2f4a"), ("#7c8f60", "#c85a78"), ("#414f39", "#5a2034"), ("#805fa6", "#e8b04a"), ("#9879ba", "#f4cc70"), ("#34324a", "#4a1c34"), ("#aba8b4", "#fbeef2"), ("#bab1c8", "#fdf2f6"), ("#afa7bd", "#f8e6ec")]),
    dict(id="hutan_jamur", nama="Hutan Musim Gugur", ganti=[("#38494d", "#4e3220"), ("#39514a", "#5a3822"), ("#6a815e", "#b8742e"), ("#9cab87", "#e6b868"), ("#385549", "#54341e"), ("#a0ae8a", "#ecc074"), ("#84946f", "#cc8e40"), ("#5b6d47", "#8a5020"), ("#778760", "#b87c3a"), ("#6c7c5b", "#a4642a"), ("#879b72", "#d09a4e"), ("#526243", "#7a4218"), ("#7c8f60", "#c07c2e"), ("#414f39", "#4e2e18"), ("#805fa6", "#c03a2a"), ("#9879ba", "#dc5a40"), ("#34324a", "#3a2418"), ("#aba8b4", "#f2ead2"), ("#bab1c8", "#f6eed8"), ("#afa7bd", "#ece2c6")]),
    dict(id="hoodie_kebun", nama="Hoodie Tukang Kebun", bentuk=pakai(lambda: s_hoodie("#6aa84f", ("panjang", "#5a4030"), ("#7a5a9a", "#ffffff", "#d8f58a"), "#ffffff", True, ("bunga", "#c9a4f0", "#ffe08a"), None, True, "#f0f4dc", punggung=("daun", "#2f5a3a", "#d8f58a")))),
    dict(id="kebaya_rimba", nama="Kebaya Bunga Hutan", bentuk=pakai(lambda: s_kebaya("#7a5aa8", "#1f4030", [pola("daun", "#7fb86a", "#2f6a40", .022, .060, 4), pola("bunga", "#e0c4ff", "#ffe08a", .011, .060, 11)], "#efe0ff", "#d8e88a", "#2f5a3a"))),
    dict(id="olahraga_hijau", nama="Olahraga Musim Panas", bentuk=pakai(lambda: s_olahraga("#f4f6e6", "#5a9a4a", ("pendek", "#3f7a44"), ("#ffffff", "#ffffff", "#a56fd0"), True, ("daun", "#5a9a4a", "#a56fd0"), "#a56fd0", False))),
]
