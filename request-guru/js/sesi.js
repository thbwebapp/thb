// sesi.js v2.0 - masuk, sesi, dan panggilan server yang aman. Dipakai semua aplikasi sekolah (tanpa pustaka luar).
// Pakai: const S = new Sesi({url, kunci, awalan}); await S.masuk(u, p); await S.panggil('murid_lihat', {p_cari:'a'});
export class Sesi {
  constructor({ url, kunci, awalan, saatHabis = () => {}, saatIngatkan = () => {} }) {
    Object.assign(this, { url: url.replace(/\/$/, ''), kunci, awalan, saatHabis, saatIngatkan, akun: null }); this.n = 'thb_' + awalan;
    ['pointerdown', 'keydown', 'touchstart', 'scroll'].forEach((e) => addEventListener(e, () => this.aktif(), { passive: true, capture: true }));
    setInterval(() => this.#periksa(), 5000); document.addEventListener('visibilitychange', () => document.hidden || this.#periksa());
  }
  // token hanya di sessionStorage: hilang saat tab ditutup, cocok untuk komputer lab bersama
  get token() { try { return sessionStorage.getItem(this.n); } catch { return this._t || null; } }
  set token(v) { this._t = v; try { v ? sessionStorage.setItem(this.n, v) : sessionStorage.removeItem(this.n); } catch {} }
  aktif() { this.terakhir = Date.now(); if (this.diingatkan) { this.diingatkan = false; this.saatIngatkan(0); } }
  #periksa() {
    if (!this.token || !this.akun) return; const sisa = (this.akun.diam_menit * 60e3 - (Date.now() - this.terakhir)) / 1000;
    if (sisa <= 0) this.habis('Anda keluar otomatis karena tidak ada aktivitas.'); else if (sisa < 60 && !this.diingatkan) { this.diingatkan = true; this.saatIngatkan(Math.ceil(sisa)); }
  }
  async rpc(fungsi, isi) {
    let r; try { r = await fetch(`${this.url}/rest/v1/rpc/${this.awalan}${fungsi}`, { method: 'POST', credentials: 'omit', referrerPolicy: 'no-referrer', headers: { apikey: this.kunci, 'Content-Type': 'application/json' }, body: JSON.stringify(isi), signal: AbortSignal.timeout ? AbortSignal.timeout(20000) : undefined }); }
    catch { throw new Error('Tidak bisa terhubung ke server. Periksa internet, lalu coba lagi.'); }
    const d = await r.json().catch(() => null); if (r.ok) return d; const p = d?.message || '';
    if (/SESI_HABIS/.test(p)) { this.habis('Sesi berakhir. Silakan masuk lagi.'); throw new Error('Sesi berakhir.'); }
    if (/WAJIB_GANTI/.test(p)) { this.saatWajibGanti?.(); throw new Error('Ganti kata sandi dulu.'); }
    if (/TIDAK_BERHAK/.test(p)) throw new Error('Anda tidak berhak melakukan ini.');
    if (/^DATA_SEKOLAH: /.test(p)) throw new Error(p.slice(14));
    throw new Error(r.status >= 500 ? 'Server sedang sibuk. Coba lagi sebentar.' : 'Permintaan gagal. ' + (d?.code || r.status));
  }
  panggil(fungsi, isi = {}) { return this.rpc(fungsi, { p_token: this.token, ...isi }); }
  async masuk(user, rahasia) { const r = await this.rpc('masuk', { p_user: user, p_rahasia: rahasia, p_perangkat: perangkat() }); if (r.ok) { this.token = r.token; this.akun = r.akun; this.aktif(); } return r; }
  async pulihkan() { if (!this.token) return null; const r = await this.panggil('saya'); this.akun = r.akun; this.aktif(); return this.akun; }
  async keluar(semua = false) { const t = this.token; this.token = null; this.akun = null; if (t) await this.rpc('keluar', { p_token: t, p_semua: semua }).catch(() => {}); }
  habis(pesan) { const t = this.token; this.token = null; this.akun = null; this.diingatkan = false; if (t) this.rpc('keluar', { p_token: t }).catch(() => {}); this.saatHabis(pesan); }
}
export function perangkat() { const u = navigator.userAgent; const o = /Android/.test(u) ? 'Android' : /iPhone|iPad/.test(u) ? 'iOS' : /Windows/.test(u) ? 'Windows' : /Mac/.test(u) ? 'Mac' : /Linux|CrOS/.test(u) ? 'Linux' : 'Lain'; const b = /Edg\//.test(u) ? 'Edge' : /OPR\//.test(u) ? 'Opera' : /Firefox\//.test(u) ? 'Firefox' : /Chrome\//.test(u) ? 'Chrome' : /Safari\//.test(u) ? 'Safari' : 'Peramban'; return `${o} · ${b}`; }
if (top !== self) { document.documentElement.hidden = true; throw new Error('Halaman ini tidak boleh dibuka di dalam bingkai.'); }
