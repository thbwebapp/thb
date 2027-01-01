// alat.js - fungsi kecil yang dipakai di mana-mana
import * as THREE from 'three';
export { THREE };
export const V3 = THREE.Vector3, TAU = Math.PI * 2;
export const jepit = (x, a = 0, b = 1) => x < a ? a : x > b ? b : x, campur = (a, b, t) => a + (b - a) * t, ss = (a, b, x) => { const t = jepit((x - a) / (b - a)); return t * t * (3 - 2 * t); };
export const sudut = (a) => { a = (a + Math.PI) % TAU; return (a < 0 ? a + TAU : a) - Math.PI; }, putarKe = (a, b, k) => a + sudut(b - a) * k, redam = (k, dt) => 1 - Math.exp(-k * dt);
export const jarak2 = (a, b) => Math.hypot(a.x - b.x, a.z - b.z), arahKe = (a, b) => Math.atan2(b.x - a.x, b.z - a.z);
export const acakBenih = (s) => () => { s |= 0; s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
export const hash2 = (x, z, k = 0) => { let h = Math.imul(x | 0, 374761393) + Math.imul(z | 0, 668265263) + Math.imul(k | 0, 1274126177) | 0; h = Math.imul(h ^ h >>> 13, 1274126177); return ((h ^ h >>> 16) >>> 0) / 4294967296; };
export const derau = (x, z, k = 0) => { const i = Math.floor(x), j = Math.floor(z); let a = x - i, b = z - j; a = a * a * (3 - 2 * a); b = b * b * (3 - 2 * b); return campur(campur(hash2(i, j, k), hash2(i + 1, j, k), a), campur(hash2(i, j + 1, k), hash2(i + 1, j + 1, k), a), b); };
export const fbm = (x, z, n = 4, k = 0) => { let s = 0, a = .5; for (let i = 0; i < n; i++) { s += a * derau(x, z, k + i); const t = x * .8 - z * .6; z = (x * .6 + z * .8) * 2.03; x = t * 2.03; a *= .5; } return s; };
export const pilih = (A, r = Math.random()) => A[Math.floor(r * A.length)];
export const C = (s) => new THREE.Color(s);
// elemen DOM aman: teks selalu lewat textContent
export function h(tag, o = {}, ...anak) {
  const e = document.createElement(tag);
  for (const [k, v] of Object.entries(o || {})) { if (v == null || v === false) continue; if (k === 'kelas') e.className = v; else if (k === 'gaya') Object.entries(v).forEach(([a, b]) => e.style.setProperty(a, b)); else if (k.startsWith('saat')) e.addEventListener(k.slice(4).toLowerCase(), v); else if (v === true) e.setAttribute(k, ''); else e.setAttribute(k, v); }
  e.append(...anak.flat(9).filter((x) => x != null && x !== false)); return e;
}
export const angka = (n) => Math.round(n).toLocaleString('id-ID');
export const jeda = (ms) => new Promise((r) => setTimeout(r, ms));
export const $ = (s, a = document) => a.querySelector(s);
// siaran kabar antarmodul
const P = {}; export const saat = (n, f) => { (P[n] ||= []).push(f); }, kabar = (n, ...a) => { for (const f of P[n] || []) f(...a); };
// keadaan bersama
export const VERSI = '1.1.1';
export const G = { mode: 'judul', set: { mutu: 'auto', musik: .6, suara: .8, otomatis: true, kecepatan: 1, tenang: false, getar: true }, waktu: 0 };
try { Object.assign(G.set, JSON.parse(localStorage.getItem('simpul_setelan') || '{}')); } catch {}
export const simpanSetelan = () => { try { localStorage.setItem('simpul_setelan', JSON.stringify(G.set)); } catch {} };
