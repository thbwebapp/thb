// simpan.js - simpan di perangkat dan di akun (Supabase). Data dengan waktu main terlama yang dipakai.
import { G, dataBaru, kabar } from './inti.js';
const K = 'satria_nusantara', baca = (k) => { try { return JSON.parse(localStorage.getItem(k)); } catch { return null; } }, tulis = (k, v) => { try { localStorage.setItem(k, JSON.stringify(v)); return true; } catch { return false; } };
export function muatSet() { Object.assign(G.set, baca(K + '_set') || {}); G.simpanSet = () => tulis(K + '_set', G.set); }
const rapikan = (d) => { if (!d || d.v !== 1 || !Array.isArray(d.regu)) return null; const b = dataBaru(); for (const k in b) if (d[k] === undefined || d[k] === null) d[k] = b[k]; return d; };
export const lokal = () => rapikan(baca(kunci()));
const kunci = () => K + (G.awan ? '_' + G.awan.user : '');
let kotor = 0, sibuk = false, akhir = 0, usang = false;
export async function muatAwan() { if (!G.awan) return null; const r = await G.awan.S.panggil('muat'); return rapikan(r?.isi); }
export async function dataTerbaik() { const l = lokal(); let a = null; if (G.awan) { try { a = await muatAwan(); } catch { a = null; } } return a && (!l || (a.lahir || 0) > (l.lahir || 0) || (a.lahir === l.lahir && (a.main || 0) >= (l.main || 0))) ? a : l; }
export const tamu = () => (G.awan ? rapikan(baca(K)) : null);                      // petualangan tanpa akun di perangkat ini
export const hapusTamu = () => { try { localStorage.removeItem(K); } catch {} };
export function pasangSimpan() {
  G.simpan = async (paksa = false) => { if (!G.data || !G.mulai) return; G.data.jam = +G.langit.jam.toFixed(2); G.data.simpan = Date.now(); tulis(kunci(), G.data); kotor = 1; if (paksa && G.awan) return kirim(); return true; };
  setInterval(() => { if (G.mulai && G.mode === 'main') G.simpan(); }, 12000); setInterval(() => { if (kotor && G.awan && Date.now() - akhir > 45000) kirim(); }, 15000);
  addEventListener('pagehide', () => { G.simpan(); if (G.awan) kirim(); }); document.addEventListener('visibilitychange', () => { if (document.hidden) { G.simpan(); if (G.awan && Date.now() - akhir > 5000) kirim(); } });
}
async function kirim() { if (sibuk || usang || !G.awan) return false; sibuk = true; akhir = Date.now(); try { const r = await G.awan.S.panggil('simpan', { p_isi: G.data }); kotor = 0; sibuk = false; if (r?.usang) { usang = true; G.ui?.kabar('Akunmu punya petualangan yang lebih baru dari perangkat lain. Buka ulang game untuk memakainya.'); } return !!r?.ok; } catch { sibuk = false; return false; } }
export function hapusLokal() { try { localStorage.removeItem(kunci()); } catch {} }
