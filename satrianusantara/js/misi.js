// misi.js - mesin misi: menjalankan langkah-langkah dari berkas cerita wilayah
import { THREE, jarak2, putarKe, redam } from './alat.js';
import { BARANG, G, HERO, beri, hpMaks, kabar, pada, pakai, punya } from './inti.js';
import { DIALOG, GRUP, MISI } from './wilayah/jawa_cerita.js';
import { KEMAH, PETI } from './wilayah/jawa_dunia.js';
import { bentukBarang } from './dunia.js';
import { Aktor } from './tokoh.js';
export class Misi {
  constructor(T) {
    this.T = T; this.benda = {}; this.tunda = []; this.tB = 0; G.musuh.daftarkan(GRUP.map((g) => { if (KEMAH[g.id]) return { ...g, x: KEMAH[g.id][0], z: KEMAH[g.id][1] }; const t = T[g.di]; return { ...g, x: t.x + g.x, z: t.z + g.z }; }));
    pada('grupKalah', (id) => this.#tiap((L, q, m, i) => L.t === 'kalah' && L.grup === id && this.#selesai(m, i))); pada('peti', (id) => this.#tiap((L, q, m, i) => L.t === 'peti' && L.peti === id && this.#selesai(m, i))); pada('pamungkas', (id) => this.#tiap((L, q, m) => { if (L.t === 'hitung' && L.ev === 'pamungkas:' + id && ++q.n >= L.n) this.nanti(1.6, () => this.maju(m)); }));
  }
  get D() { return G.data.misi; }
  langkah(id) { const q = this.D.aktif[id]; return q ? MISI[id].langkah[q.l] : null; }
  #tiap(f) { for (const m in { ...this.D.aktif }) { const q = this.D.aktif[m], L = this.langkah(m); if (!L) continue; if (L.t === 'banyak') L.sub.forEach((s, i) => { if (!q.sub?.[i]) f(s, q, m, i); }); else f(L, q, m, null); } }
  nanti(d, f) { this.tunda.push([d, f]); }
  sudah(id) { return this.D.selesai.includes(id); }
  // ---- alur
  mulai(id) { if (this.D.aktif[id] || this.sudah(id)) return; this.D.aktif[id] = { l: 0, n: 0 }; if (MISI[id].j === 'utama' || !this.D.lacak) this.D.lacak = id; if (id !== 'u1') G.ui.pita(MISI[id].j === 'utama' ? 'Misi utama baru' : 'Misi sampingan baru', MISI[id].n); G.suara?.main('misi'); this.#masuk(id); kabar('misi'); G.simpan?.(); }
  lanjutkan() { for (const id in this.D.aktif) { if (!MISI[id] || !this.langkah(id)) { delete this.D.aktif[id]; continue; } this.#masuk(id); } const A = Object.keys(this.D.aktif); if (!A.some((k) => MISI[k].j === 'utama')) { let id = 'u1'; while (id && this.sudah(id)) id = MISI[id].lanjut; if (id) this.mulai(id); } if (!this.D.aktif[this.D.lacak]) this.D.lacak = Object.keys(this.D.aktif)[0] || null; }
  #masuk(id) {
    const L = this.langkah(id), q = this.D.aktif[id]; this.#buangBenda(id); if (!L) return; const satu = (s) => { if (s.t === 'kalah') { const k = G.musuh.grup[s.grup]; if (k) { k.aktif = true; k.bersih = 0; k.tamat = 0; } } }; if (L.t === 'banyak') { q.sub ||= {}; L.sub.forEach((s, i) => q.sub[i] || satu(s)); } else satu(L);
    if (L.t === 'adegan') this.nanti(.1, () => G.adegan.main(L.id).then(() => this.maju(id))); if (L.t === 'dialog') q.siap = .7; if (L.t === 'kumpul') { q.ambil ||= []; this.benda[id] = L.titik.map(([x, z], i) => { if (q.ambil.includes(i)) return null; const o = bentukBarang(L.b); o.scale.setScalar(1.3); o.position.set(x, G.medan.lantai(x, z, 999), z); G.scene.add(o); return { o, x, z, i }; }).filter(Boolean); } if (L.t === 'antar') { const a = new Aktor('hewan/' + L.hewan, { skala: L.skala, garis: false }); a.pos.set(L.dari[0], G.medan.lantai(L.dari[0], L.dari[1], 999), L.dari[1]); G.scene.add(a.grup); this.benda[id] = [{ o: a.grup, a, antar: 1 }]; } if (L.t === 'periksa') G.dunia.zirah.visible = L.titik.some((t) => t.benda === 'zirah'); else if (id === 'u5') G.dunia.zirah.visible = q.l < 3; if (L.isiTenaga) { G.data.tenaga.gatotkaca = HERO.gatotkaca.pamungkas.e; kabar('tenaga'); } if (L.bantu) this.nanti(1.2, () => G.ui.bantu(L.bantu)); kabar('misi');
  }
  #buangBenda(id) { for (const b of this.benda[id] || []) b.a ? b.a.buang() : b.o.removeFromParent(); delete this.benda[id]; }
  #selesai(id, i) { const q = this.D.aktif[id]; if (!q) return; if (i === null || i === undefined) return this.maju(id); q.sub[i] = true; const L = this.langkah(id); G.suara?.main('langkah'); kabar('misi'); G.simpan?.(); if (L.sub.every((_, k) => q.sub[k])) this.maju(id); }
  maju(id) {
    const q = this.D.aktif[id], M = MISI[id]; if (!q) return; const L = M.langkah[q.l]; if (L.t === 'kalah') { const k = G.musuh.grup[L.grup]; if (k?.khusus) k.aktif = L.grup === 'k_pantai'; } this.#buangBenda(id); if (L.kuasa) this.kuasa(L.kuasa); if (L.gabung) this.gabung(L.gabung); q.l++; q.n = 0; delete q.sub; delete q.ambil; delete q.siap; if (q.l < M.langkah.length) { G.suara?.main('langkah'); this.#masuk(id); G.simpan?.(); return; }
    delete this.D.aktif[id]; this.D.selesai.push(id); G.ui.selesaiMisi(M, M.hadiah); for (const [b, n] of Object.entries(M.hadiah || {})) beri(b, n, true); G.suara?.main('selesai'); if (this.D.lacak === id) this.D.lacak = Object.keys(this.D.aktif)[0] || null; kabar('misi'); kabar('misiSelesai', id); G.simpan?.(); if (M.lanjut) this.nanti(3.2, () => this.mulai(M.lanjut));
  }
  kuasa(k) { if (G.data.kuasa.includes(k)) return; G.data.kuasa.push(k); G.ui.kekuatan(k); G.suara?.main('kuasa'); if (k === 'brajamusti') { G.efek.tiang(G.pemain.pos, '#ffd76a', 1.8, 1.4, 18); G.efek.gelombang(G.pemain.pos, 8, '#ffd76a', 1); G.dunia.zirah.visible = false; } }
  gabung(h) { const D = G.data; if (D.regu.includes(h)) return; D.regu.push(h); D.hp[h] = hpMaks(h); G.pemain.tambah(h).then(() => { kabar('ganti'); G.ui.bergabung(h); }); }
  // ---- setiap bingkai
  tik(dt) {
    for (let i = this.tunda.length - 1; i >= 0; i--) { const t = this.tunda[i]; if (G.mode === 'main' || t[0] > .2) t[0] -= dt; if (t[0] <= 0 && G.mode === 'main') { this.tunda.splice(i, 1); t[1](); } } if (G.mode !== 'main') return; const P = G.pemain, p = P.pos;
    this.#tiap((L, q, id, i) => {
      if (L.t === 'pergi') { const [x, z] = this.titik(L.ke); if (Math.hypot(x - p.x, z - p.z) < L.ke.r && !(L.ke.tinggi && p.y < L.ke.tinggi) && P.st !== 'melayang') this.#selesai(id, i); }
      if (L.t === 'dialog' && P.st === 'tanah' && !this.dg) { q.siap = (q.siap ?? .7) - dt; if (q.siap <= 0 && !G.musuh.L.some((m) => m.hidup && m.st !== 'diam' && m.st !== 'pulang' && jarak2(m.pos, p) < 16)) { this.dg = true; G.dialog.mulai(DIALOG[L.d], { misi: id }).then(() => { this.dg = false; this.#selesai(id, i); }); } }
      if (L.t === 'teka' && L.langsung && P.st === 'tanah' && !this.dg) { const [x, z] = L.npc ? this.npc(L.npc) : this.titik(L.ke); if (Math.hypot(x - p.x, z - p.z) < (L.ke?.r || 5)) { this.dg = true; G.teka.buka(L.id).then((ok) => { this.nanti(ok ? 0 : 2.5, () => { this.dg = false; }); if (ok) this.#selesai(id, i); }); } }
      if (L.t === 'hitung' && L.ev === 'melayang') { if (P.st === 'melayang') { q.n += dt; if (Math.floor(q.n) !== this.tB) { this.tB = Math.floor(q.n); kabar('misi'); } if (q.n >= L.n) this.#selesai(id, i); } } if (L.t === 'hitung' && L.isiTenaga && (G.data.tenaga.gatotkaca || 0) < HERO.gatotkaca.pamungkas.e && !G.pemain.serang.sibuk && q.n < 1) { G.data.tenaga.gatotkaca = HERO.gatotkaca.pamungkas.e; G.pemain.serang.cd.Pgatotkaca = 0; kabar('tenaga'); }
      if (L.t === 'punya' && Object.entries(L.b).every(([b, n]) => punya(b) >= n)) this.#selesai(id, i);
      if (L.t === 'antar') { const b = this.benda[id]?.[0]; if (!b?.a.mixer) return; const a = b.a, d = jarak2(a.pos, p); let s = 0; if (d < 11 && d > 2.2) { s = Math.min(3.4, .7 + d * .42); a.arah = putarKe(a.arah, Math.atan2(p.x - a.pos.x, p.z - a.pos.z), redam(3, dt)); a.pos.x += Math.sin(a.arah) * s * dt; a.pos.z += Math.cos(a.arah) * s * dt; } const t = G.medan.lantai(a.pos.x, a.pos.z, a.pos.y + 1); a.pos.y += (Math.max(t, -.5) - a.pos.y) * redam(10, dt); a.main(s ? (s > 1.6 ? 'Lari' : 'Jalan') : d < 11 ? 'Diam' : 'Makan', { laju: s ? Math.max(1, s / 1.1) : 1 }); a.tik(dt, true); if (Math.hypot(a.pos.x - L.ke.x, a.pos.z - L.ke.z) < L.ke.r) { G.efek.semprot(a.pos.clone().setY(a.pos.y + 1), 20, { warna: ['#a8f06a', '#fff'], laju: 2, naik: 3, berat: 2, uk: .12 }); this.#selesai(id, i); } }
    });
  }
  titik(k) { if (k.x !== undefined) return [k.x, k.z]; const t = this.T[k.di]; return [t.x + (k.dx || 0), t.z + (k.dz || 0)]; }
  npc(id) { const n = G.dunia.npc[id]; return [n.wx, n.wz]; }
  // ---- hubungan dengan penduduk
  #tawaran(npc) { for (const id in MISI) { const M = MISI[id]; if (M.pemberi === npc && !this.D.aktif[id] && !this.sudah(id) && (!M.syarat || this.sudah(M.syarat))) return id; } return null; }
  npcPunya(npc) { let r = null; this.#tiap((L, q, id) => { if ((L.t === 'bicara' || (L.t === 'teka' && !L.langsung)) && L.npc === npc) r = MISI[id].j; }); return r || (this.#tawaran(npc) ? 'tawar' : null); }
  bicara(npc) {
    let ada = null; this.#tiap((L, q, id, i) => { if (!ada && L.npc === npc && (L.t === 'bicara' || (L.t === 'teka' && !L.langsung))) ada = [L, id, i]; });
    if (ada) { const [L, id, i] = ada; if (L.ambil && !Object.entries(L.ambil).every(([b, n]) => punya(b) >= n)) { G.dialog.mulai([[npc, 'Bahannya belum lengkap, Nak. Pelan-pelan saja.']], { npc }); return true; } G.dialog.mulai(DIALOG[L.d], { npc }).then(async () => { if (L.ambil) for (const [b, n] of Object.entries(L.ambil)) pakai(b, n); if (L.t === 'teka') { if (await G.teka.buka(L.id)) this.#selesai(id, i); } else this.#selesai(id, i); }); return true; }
    const t = this.#tawaran(npc); if (t) { G.dialog.mulai(DIALOG[MISI[t].d], { npc }).then(() => this.mulai(t)); return true; } return false;
  }
  titikMisi() {
    const O = []; this.#tiap((L, q, id, i) => {
      if (L.t === 'periksa') L.titik.forEach((t, k) => { if (q['p' + k]) return; let x, z; if (t.kemah) { const K = KEMAH[t.kemah], c = Math.cos(K[2]), s = Math.sin(K[2]); x = K[0] + t.dx * c + t.dz * s; z = K[1] - t.dx * s + t.dz * c; } else [x, z] = this.titik(t); O.push({ x, z, l: t.l, i: 'periksa', r: 2.6, f: () => { q['p' + k] = 1; G.dialog.mulai(DIALOG[t.d]).then(() => { if (L.titik.every((_, n) => q['p' + n])) this.#selesai(id, i); }); } }); });
      if (L.t === 'kumpul') for (const b of this.benda[id] || []) if (!q.ambil.includes(b.i)) O.push({ x: b.x, z: b.z, l: 'Ambil ' + (BARANG[L.b]?.n || { bambu: 'bambu', bilah: 'bilah saron' }[L.b]), i: 'ambil', f: () => { q.ambil.push(b.i); b.o.removeFromParent(); G.suara?.main('ambil'); G.efek.semprot(b.o.position.clone().setY(b.o.position.y + .5), 14, { warna: ['#ffe08a', '#fff'], laju: 2, naik: 2, uk: .1 }); kabar('misi'); if (q.ambil.length >= L.n) this.#selesai(id, i); } });
      if (L.t === 'teka' && !L.langsung && L.ke) { const [x, z] = this.titik(L.ke); O.push({ x, z, r: L.ke.r, l: L.k, i: 'teka', f: () => G.teka.buka(L.id).then((ok) => ok && this.#selesai(id, i)) }); }
    }); return O;
  }
  // ---- penanda untuk peta dan layar
  penanda(id = this.D.lacak) {
    const O = [], q = this.D.aktif[id]; if (!q) return O; const L = this.langkah(id), satu = (s) => { const a = (x, z, y) => O.push({ x, z, y: y ?? G.medan.lantai(x, z, 999) + 1.4, j: MISI[id].j }); if (s.t === 'pergi' || (s.t === 'teka' && s.ke && !s.npc)) a(...this.titik(s.ke)); else if (s.npc) a(...this.npc(s.npc)); else if (s.t === 'kalah') { const k = G.musuh.grup[s.grup], h = k.ada ? k.L.find((m) => m.hidup) : null; h ? a(h.pos.x, h.pos.z, h.pos.y + h.t) : a(k.x, k.z); } else if (s.t === 'peti') a(PETI[s.peti][0], PETI[s.peti][1]); else if (s.t === 'periksa' || s.t === 'kumpul') for (const t of this.titikMisi()) a(t.x, t.z); else if (s.t === 'antar') a(s.ke.x, s.ke.z); };
    if (L.t === 'banyak') L.sub.forEach((s, i) => q.sub[i] || satu(s)); else satu(L); return O;
  }
  uraian(id) { const q = this.D.aktif[id], L = this.langkah(id); if (!L) return []; const teks = (s) => (s.k || 'Lanjutkan cerita') + (s.t === 'kumpul' ? ` (${q.ambil?.length || 0}/${s.n})` : s.t === 'hitung' && s.ev === 'melayang' ? ` (${Math.floor(q.n)}/${s.n})` : s.t === 'punya' ? ' · ' + Object.entries(s.b).map(([b, n]) => `${BARANG[b].n} ${Math.min(n, punya(b))}/${n}`).join(', ') : ''); return L.t === 'banyak' ? L.sub.map((s, i) => [teks(s), !!q.sub[i]]) : [[teks(L), false]]; }
}
export { MISI };
