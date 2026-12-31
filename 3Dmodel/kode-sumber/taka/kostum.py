# kostum.py - 5 kostum Taka: pengelana elang yang lincah
from lemari import *; from tokoh import *
def dasar_(): warna(); kulit(); rambut_taka()
def alat_(): pisau()
def pakai(f): return lambda: (dasar_(), f(), alat_())
KOSTUM = [
    dict(id="elang_salju", nama="Elang Salju", ganti=[("#a67b40", "#e4e2dc"), ("#7b4d2c", "#9aa4b0"), ("#32463d", "#3a5a80"), ("#283832", "#2a4464"), ("#414230", "#4a5462"), ("#513e2e", "#5a6472"), ("#533829", "#8a94a0"), ("#473023", "#6c7682"), ("#523829", "#a4aeb8"), ("#674936", "#c0c8d0"), ("#5f3f2c", "#66707c"), ("#4f3424", "#545e6a"), ("#88764e", "#7a9cc0"), ("#303e35", "#345274"), ("#283731", "#2c486a"), ("#38473a", "#3e6088"), ("#513428", "#4a5462"), ("#5b3b2c", "#56606e"), ("#633e29", "#5a6472")]),
    dict(id="elang_senja", nama="Elang Senja", ganti=[("#a67b40", "#d8642e"), ("#7b4d2c", "#9a3a24"), ("#32463d", "#5a2430"), ("#283832", "#441a26"), ("#414230", "#3e2830"), ("#513e2e", "#4c2a26"), ("#533829", "#6a3a4a"), ("#473023", "#54293a"), ("#523829", "#7a3a2a"), ("#674936", "#9a5034"), ("#88764e", "#e09a4a"), ("#303e35", "#5a2834"), ("#283731", "#4c202c"), ("#38473a", "#6e2c38")]),
    dict(id="batik_elang", nama="Batik Sayap Elang", bentuk=pakai(lambda: s_batik("#6a3f1e", [pola("sayap", "#f0cf8a", "#a8642a", .024, .062, 4, putar=14), pola("titik", "#f0cf8a", None, .004, .031, 9)], "#33402e", False, True, "#f0cf8a"))),
    dict(id="varsity_elang", nama="Varsity Klub Lari", bentuk=pakai(lambda: s_varsity("#2f5a3e", "#e8d8b0", "#e0a04a", "#f4efe2", ("panjang", "#4a3a2a"), ("#e0a04a", "#ffffff", "#2f5a3e"), False, ("sayap", "#ffd98a", "#ffffff")))),
    dict(id="silat_gunung", nama="Silat Angin Gunung", bentuk=pakai(lambda: s_silat("#4a2f1e", "#e0b060", "#2f6a48", ("#23402e", "#d8b058", "#f0dca0"), False, "#3a2a1e", ("bulu", "#f4e2b8", "#c98a3a")))),
]
