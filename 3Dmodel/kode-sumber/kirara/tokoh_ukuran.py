# tokoh_ukuran.py - letak dan ukuran pedang Sayap Fajar milik Kirara (dipakai bentuk dan gerakan)
from dasar import *
MULUT = A(.150, .838, .104); T_SARUNG = nrm(A(.31, -.62, -.72)); MIRING = 26; BIL = .60; TSU = .088
def rangka_pedang(): y = T_SARUNG; z = nrm(A(0, 1, 0) - y * y[1]); return np.stack([np.cross(y, z), y, z], 1)              # +Y ujung bilah, +Z mata bilah (di atas saat tersarung)
def lengkung_z(y): return 0 * np.asarray(y, float)                       # bilah lurus
