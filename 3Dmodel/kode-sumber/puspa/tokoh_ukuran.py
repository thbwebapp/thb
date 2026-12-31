# tokoh_ukuran.py - letak dan ukuran katana Puspa (dipakai bentuk dan gerakan)
from dasar import *
MULUT = A(.142, .838, .104); T_SARUNG = nrm(A(.30, -.62, -.725)); MIRING = 55; BIL = .61; TSU = .088
def rangka_pedang(): y = T_SARUNG; z = nrm(A(0, 1, 0) - y * y[1]); return np.stack([np.cross(y, z), y, z], 1)              # +Y ujung bilah, +Z mata bilah (di atas saat tersarung)
def lengkung_z(y): t = np.clip((np.asarray(y, float) - TSU) / .68, 0, 1.1); return -.036 * t ** 2
