// gudang.js - patch data: model disimpan di perangkat. Saat versi baru keluar, hanya berkas yang isinya berubah yang diunduh.
import { VERSI, jeda } from './alat.js';
import { BERKAS } from './berkas.js';
export const KOLEKSI = 'https://nikokusuma.github.io/model-3d/models/karakter/';
const NAMA = 'simpul-data', nama = (u) => u.startsWith(KOLEKSI) ? 'k:' + u.slice(KOLEKSI.length) : u, alamat = (n) => n.startsWith('k:') ? KOLEKSI + n.slice(2) : n, kunci = (n) => `${alamat(n)}?h=${BERKAS[n][0]}`, mutlak = (u) => new URL(u, location.href).href;
let janji = null; const buka = () => janji ||= (async () => { try { return await caches.open(NAMA); } catch { return null; } })();
async function jaringan(u) { const r = await fetch(u, { cache: 'no-store' }); if (!r.ok) throw Object.assign(new Error(u + ' ' + r.status), { kode: r.status }); return r.arrayBuffer(); }
const simpan = async (c, k, b) => { try { await c.put(k, new Response(b, { headers: { 'content-type': 'model/gltf-binary', 'content-length': String(b.byteLength) } })); return true; } catch { return false; } };
// satu berkas: dari perangkat bila ada, kalau tidak dari internet lalu disimpan
export async function ambilBerkas(u) {
  const n = nama(u); if (!BERKAS[n]) return jaringan(u); const k = kunci(n), c = await buka(); if (c) { try { const r = await c.match(k); if (r) return await r.arrayBuffer(); } catch {} }
  const b = await jaringan(k); if (c) simpan(c, k, b); return b;
}
async function isi() { const c = await buka(), ada = new Set(), basi = [], PETA = new Map(Object.keys(BERKAS).map((x) => [mutlak(alamat(x)), x])); if (c) for (const q of await c.keys()) { const [u, h] = q.url.split('?h='), n = PETA.get(u); if (n && BERKAS[n][0] === h) ada.add(n); else basi.push({ q, n }); } return { c, ada, basi }; }
async function unduhDaftar(c, L, f) { const total = L.reduce((a, n) => a + BERKAS[n][1], 0); let byte = 0, i = 0, gagal = 0; for (const n of L) { f?.({ i, n: L.length, byte, total }); let b = null; for (let k = 0; k < 3 && !b; k++) { try { b = await jaringan(kunci(n)); } catch { await jeda(900 * (k + 1)); } } if (!b || !await simpan(c, kunci(n), b)) gagal++; byte += BERKAS[n][1]; i++; } f?.({ i, n: L.length, byte, total }); return { jumlah: L.length - gagal, gagal }; }
// patch: berkas tersimpan yang isinya sudah berubah diunduh ulang, yang lama dibuang
export async function perbarui(f) { const { c, ada, basi } = await isi(); if (!c || !basi.length) return { jumlah: 0, gagal: 0 }; const L = [...new Set(basi.map((x) => x.n).filter((n) => n && !ada.has(n)))], r = L.length ? await unduhDaftar(c, L, f) : { jumlah: 0, gagal: 0 }; for (const { q } of basi) await c.delete(q); return r; }
export async function unduhSemua(f) { const { c, ada } = await isi(); if (!c) return { jumlah: 0, gagal: 1 }; try { await navigator.storage?.persist?.(); } catch {} return unduhDaftar(c, Object.keys(BERKAS).filter((n) => !ada.has(n)), f); }
export async function ukuranData() { const { c, ada } = await isi(), j = (L) => L.reduce((a, n) => a + BERKAS[n][1], 0); return { bisa: !!c, ada: j([...ada]), semua: j(Object.keys(BERKAS)), lengkap: ada.size === Object.keys(BERKAS).length }; }
export async function hapusData() { janji = null; try { await caches.delete(NAMA); } catch {} }
export const mb = (b) => (b / 1e6).toLocaleString('id-ID', { maximumFractionDigits: b < 1e7 ? 1 : 0 }) + ' MB';
// versi permainan: nomor di index.html portal dibandingkan dengan yang sedang berjalan
const angka = (v) => v.split('.').reduce((a, x) => a * 1000 + +x, 0); export const lebihBaru = (a, b) => angka(a) > angka(b);
export async function versiBaru() { try { const t = await (await fetch('index.html?cek=' + Date.now(), { cache: 'no-store' })).text(), v = /permainan\.js\?v=(\d+\.\d+\.\d+)/.exec(t)?.[1]; return v && lebihBaru(v, VERSI) ? v : null; } catch { return null; } }
// memuat ulang sekali per versi, supaya tidak berputar terus bila salinan lama masih tersimpan di jalan
export function pasangVersi(v, paksa) { try { const k = 'simpul_muat'; if (!paksa && sessionStorage.getItem(k) === v) return false; sessionStorage.setItem(k, v); } catch { if (!paksa) return false; } location.reload(); return true; }
