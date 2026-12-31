# tokoh_ukuran.py - letak dan ukuran pedang serta perisai Talia (dipakai bentuk dan gerakan)
from dasar import *
MULUT = A(.150, .836, .104); T_SARUNG = nrm(A(.29, -.68, -.67)); MIRING = 26; BIL = .54; TSU = .088
def rangka_pedang(): y = T_SARUNG; z = nrm(A(0, 1, 0) - y * y[1]); return np.stack([np.cross(y, z), y, z], 1)              # +Y ujung bilah, +Z mata bilah (di atas saat tersarung)
def lengkung_z(y): return 0 * np.asarray(y, float)                       # bilah lurus
R_PERISAI = .205
def perisai_lokal(): d, o = ARAH["kiri"], NORM["kiri"]; return d * (-.050) + o * .066, np.stack([np.cross(d, o) * -1, -d, o], 1)          # pusat terhadap pergelangan kiri; kolom: samping, atas, luar
