// masukan.js - papan ketik, tetikus, dan sentuhan menjadi satu bentuk masukan
import { h, jepit } from './alat.js';
import { G, kabar } from './inti.js';
import { ikon } from './ikon.js';
export const I = { x: 0, y: 0, lari: false, tekan: new Set(), tahan: new Set(), kx: 0, ky: 0, zum: 0, sentuh: false, diamKamera: 9 };
const PETA = { Space: 'lompat', ShiftLeft: 'kelit', ShiftRight: 'kelit', KeyE: 'jurus', KeyQ: 'pamungkas', KeyF: 'aksi', Enter: 'aksi', KeyZ: 'serang', KeyK: 'serang', Digit1: 'ganti0', Digit2: 'ganti1', Digit3: 'ganti2', Digit4: 'ganti3', KeyM: 'peta', KeyJ: 'misi', KeyB: 'tas', KeyT: 'regu', KeyV: 'lacak', Escape: 'menu' };
const T = new Set(); export const tekan = (n) => { I.tekan.add(n); I.tahan.add(n); }, lepas = (n) => I.tahan.delete(n), ambil = (n) => I.tekan.delete(n);
export function pasangMasukan(kanvas, lapis) {
  const diKetik = (e) => /INPUT|TEXTAREA|SELECT/.test(e.target.tagName || '');
  addEventListener('keydown', (e) => { if (diKetik(e)) return; T.add(e.code); const n = PETA[e.code]; if (n && !e.repeat) { tekan(n); kabar('tombol', n); } if (/Arrow|Space/.test(e.code) && G.mode === 'main') e.preventDefault(); arah(); });
  addEventListener('keyup', (e) => { T.delete(e.code); const n = PETA[e.code]; if (n) lepas(n); arah(); }); addEventListener('blur', () => { T.clear(); I.tahan.clear(); arah(); });
  function arah() { if (J.id !== null) return; const x = (T.has('KeyD') || T.has('ArrowRight') ? 1 : 0) - (T.has('KeyA') || T.has('ArrowLeft') ? 1 : 0), y = (T.has('KeyW') || T.has('ArrowUp') ? 1 : 0) - (T.has('KeyS') || T.has('ArrowDown') ? 1 : 0), l = Math.hypot(x, y) || 1; I.x = x / l; I.y = y / l; }
  // tetikus: klik = kunci penunjuk lalu serang; tanpa kunci, seret untuk memutar kamera
  let seret = null; kanvas.addEventListener('pointerdown', (e) => { if (e.pointerType === 'touch') return sentuh(e); I.sentuh = false; document.body.classList.remove('sentuh'); if (G.mode !== 'main') return; if (document.pointerLockElement === kanvas) { if (e.button === 0) tekan('serang'); if (e.button === 2) tekan('kelit'); return; } if (e.button === 0) { seret = [e.clientX, e.clientY, 0]; try { const p = kanvas.requestPointerLock?.(); p?.catch?.(() => {}); } catch {} } });
  addEventListener('pointerup', (e) => { if (e.pointerType === 'touch') return; if (e.button === 0) { lepas('serang'); if (seret && seret[2] < 6 && document.pointerLockElement !== kanvas) { tekan('serang'); lepas('serang'); } seret = null; } if (e.button === 2) lepas('kelit'); });
  addEventListener('pointermove', (e) => { if (e.pointerType === 'touch' || G.mode !== 'main') return; if (document.pointerLockElement === kanvas) { I.kx += e.movementX * .0026; I.ky += e.movementY * .0022; I.diamKamera = 0; } else if (seret) { const dx = e.clientX - seret[0], dy = e.clientY - seret[1]; seret[0] = e.clientX; seret[1] = e.clientY; seret[2] += Math.abs(dx) + Math.abs(dy); I.kx += dx * .005; I.ky += dy * .004; I.diamKamera = 0; } });
  kanvas.addEventListener('wheel', (e) => { e.preventDefault(); I.zum += Math.sign(e.deltaY); }, { passive: false }); addEventListener('contextmenu', (e) => e.preventDefault());
  // sentuh: kiri = tongkat, kanan = kamera
  const J = { id: null, x: 0, y: 0 }, K = { id: null, x: 0, y: 0 }, tongkat = h('div', { kelas: 'tongkat' }, h('i')), titik = tongkat.firstChild; lapis.append(tongkat);
  function sentuh(e) { I.sentuh = true; document.body.classList.add('sentuh'); if (G.mode !== 'main') return; if (e.clientX < innerWidth * .42 && J.id === null) { J.id = e.pointerId; J.x = e.clientX; J.y = e.clientY; tongkat.style.left = J.x + 'px'; tongkat.style.top = J.y + 'px'; tongkat.classList.add('ada'); } else if (K.id === null) { K.id = e.pointerId; K.x = e.clientX; K.y = e.clientY; } }
  addEventListener('pointermove', (e) => { if (e.pointerId === J.id) { let dx = e.clientX - J.x, dy = e.clientY - J.y; const l = Math.hypot(dx, dy), m = 52; if (l > m) { dx *= m / l; dy *= m / l; } titik.style.transform = `translate(${dx}px,${dy}px)`; const k = jepit((l - 8) / 40); I.x = l > 8 ? dx / Math.max(1, Math.min(l, m)) * k : 0; I.y = l > 8 ? -dy / Math.max(1, Math.min(l, m)) * k : 0; } else if (e.pointerId === K.id) { I.kx += (e.clientX - K.x) * .0062; I.ky += (e.clientY - K.y) * .005; K.x = e.clientX; K.y = e.clientY; I.diamKamera = 0; } });
  const selesai = (e) => { if (e.pointerId === J.id) { J.id = null; I.x = I.y = 0; titik.style.transform = ''; tongkat.classList.remove('ada'); } if (e.pointerId === K.id) K.id = null; }; addEventListener('pointerup', selesai); addEventListener('pointercancel', selesai);
  const tombol = (n, i, k, label) => { const b = h('button', { type: 'button', kelas: 'tb ' + k, 'aria-label': label, 'data-n': n }, ikon(i)); b.addEventListener('pointerdown', (e) => { e.preventDefault(); e.stopPropagation(); tekan(n); if (G.set.getar) navigator.vibrate?.(8); }); for (const v of ['pointerup', 'pointercancel', 'pointerleave']) b.addEventListener(v, () => lepas(n)); return b; };
  const kotak = h('div', { kelas: 'tombol-sentuh' }, tombol('serang', 'kepal', 'besar', 'Serang'), tombol('lompat', 'lompat', 'lompat', 'Lompat'), tombol('kelit', 'lari', 'kelit', 'Berkelit dan lari')); lapis.append(kotak);
  if (matchMedia('(pointer: coarse)').matches) { I.sentuh = true; document.body.classList.add('sentuh'); }
}
export function bersihkan() { I.tekan.clear(); I.kx = I.ky = I.zum = 0; }
