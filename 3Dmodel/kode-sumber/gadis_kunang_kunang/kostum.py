# kostum.py - 5 kostum Gadis Kunang-kunang: penjaga kunang-kunang yang pendiam
from lemari import *; from tokoh import *; import tokoh as TKH
def dasar_(): warna(); kulit(topeng=True); topeng(); rambut_dasar(); rambut_belakang(1.196); rambut_atas(); poni("samping"); rambut_samping(); rambut_ikal(); rambut_kepang(); hiasan_rambut()
def alat_(): TKH.ZB = zp(0, .905); lentera()                              # ZB = punggung obi, tempat tali lentera
def pakai(f): return lambda: (dasar_(), f(), alat_())
KOSTUM = [
    dict(id="kunang_mawar", nama="Kunang Merah Jambu", ganti=[("#22617b", "#8a3060"), ("#3c968a", "#e07a9c"), ("#3b3f4b", "#4a2c40"), ("#1b4b54", "#5e1e40"), ("#282955", "#5a1f4a"), ("#4a588c", "#a04a80"), ("#297f77", "#b04a74"), ("#21626c", "#903a62"), ("#2d2962", "#641f4e"), ("#3c3c77", "#7e2c62"), ("#322d63", "#6a2250"), ("#57b2a4", "#f0a0b8"), ("#349187", "#c05880"), ("#68a792", "#e898b0"), ("#5fb2a2", "#f0a4b8")]),
    dict(id="kunang_emas", nama="Kunang Emas", ganti=[("#22617b", "#9a5a1c"), ("#3c968a", "#f0c050"), ("#3b3f4b", "#4a3420"), ("#1b4b54", "#603410"), ("#282955", "#5a2814"), ("#4a588c", "#a8602a"), ("#297f77", "#c08428"), ("#21626c", "#945418"), ("#2d2962", "#642c14"), ("#3c3c77", "#82401c"), ("#322d63", "#6a3016"), ("#57b2a4", "#f8d87a"), ("#349187", "#d09a34"), ("#68a792", "#f0d080"), ("#5fb2a2", "#f6d888")]),
    dict(id="silat_telaga", nama="Silat Telaga", bentuk=pakai(lambda: s_silat("#123a48", "#5fd8c8", "#2f3a78", ("#16284a", "#5fd8c8", "#f4ff8a"), True, "#122a38", ("daun", "#f4ff8a", "#5fd8c8")))),
    dict(id="hoodie_kunang", nama="Hoodie Malam Musim Panas", bentuk=pakai(lambda: s_hoodie("#1f4a6a", ("pendek", "#20304a", None, True, "#d8f4ee", "#2fd0c8"), ("#2fd0c8", "#ffffff", "#f4ff8a"), "#f4ff8a", True, None, pola("titik", "#f4ff8a", None, .007, .052, 4), True, None))),
    dict(id="yukata_kolam", nama="Yukata Kolam", bentuk=pakai(lambda: s_yukata("#1c5a66", [pola("ombak", "#2f8a90", "#1c5a66", jarak=.064, a=.8), pola("titik", "#f4ff8a", None, .008, .056, 5)], ("#2f3a78", "#8ff5ea"), "#d8f4ee", "#ffffff", "#f4ff8a", tali_kaki="#2fd0c8", hem=.400))),
]
