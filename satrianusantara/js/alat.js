// alat.js - fungsi kecil yang dipakai di mana-mana
import * as THREE from '../lib/three.module.js';
export { THREE };
export const jepit = (x, a = 0, b = 1) => x < a ? a : x > b ? b : x, campur = (a, b, t) => a + (b - a) * t, ss = (a, b, x) => { const t = jepit((x - a) / (b - a)); return t * t * (3 - 2 * t); };
export const TAU = Math.PI * 2, rad = (d) => d * Math.PI / 180;
export const sudut = (a) => { a = (a + Math.PI) % TAU; return (a < 0 ? a + TAU : a) - Math.PI; };           // ke rentang -PI..PI
export const putarKe = (a, b, k) => a + sudut(b - a) * k, redam = (k, dt) => 1 - Math.exp(-k * dt);
export const jarak2 = (a, b) => Math.hypot(a.x - b.x, a.z - b.z);
export const acakBenih = (s) => () => { s |= 0; s = s + 0x6D2B79F5 | 0; let t = Math.imul(s ^ s >>> 15, 1 | s); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; };
export const hash2 = (x, z, k = 0) => { let h = Math.imul(x | 0, 374761393) + Math.imul(z | 0, 668265263) + Math.imul(k | 0, 1274126177) | 0; h = Math.imul(h ^ h >>> 13, 1274126177); return ((h ^ h >>> 16) >>> 0) / 4294967296; };
export const pilih = (A, r = Math.random()) => A[Math.floor(r * A.length)];
// elemen DOM aman: h('div', {kelas, gaya, saatClick}, anak…). Teks selalu lewat textContent.
export function h(tag, o = {}, ...anak) {
  const svg = tag === 'svg' || o.svg, e = svg ? document.createElementNS('http://www.w3.org/2000/svg', tag) : document.createElement(tag);
  for (const [k, v] of Object.entries(o)) { if (v == null || k === 'svg') continue; if (k === 'kelas') e.setAttribute('class', v); else if (k === 'gaya') Object.entries(v).forEach(([a, b]) => e.style.setProperty(a, b)); else if (k.startsWith('saat')) e.addEventListener(k.slice(4).toLowerCase(), v); else if (v === true) e.setAttribute(k, ''); else if (v !== false) e.setAttribute(k, v); }
  e.append(...anak.flat(9).filter((x) => x != null && x !== false)); return e;
}
export const kanvas = (w, hh, f) => { const c = document.createElement('canvas'); c.width = w; c.height = hh; f(c.getContext('2d'), w, hh); return c; };
export const teks = (n) => Math.round(n).toLocaleString('id-ID');
export const jeda = (ms) => new Promise((r) => setTimeout(r, ms));
