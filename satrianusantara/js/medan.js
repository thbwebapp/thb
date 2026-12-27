// medan.js - tanah: tinggi, jenis lahan, potongan jaring bertingkat, dan benda padat (tabrakan)
import { THREE, jepit, ss } from './alat.js';
import { DERAU, tambal, tangga, waktuS } from './bahan.js';
export const L = { LAUT: 0, PASIR: 1, RUMPUT: 2, HUTAN: 3, BATU: 4, JALAN: 5, SAWAH_AIR: 6, SAWAH_PADI: 7, ABU: 8, LANTAI: 9, SAVANA: 10, LAVA: 11 };
const PT = 64;
export class Medan {
  constructor(info, tinggi, lahan, citra) {
    Object.assign(this, info); const n = this.nx * this.nz, H = this.H = new Float32Array(n), k = (this.hi - this.lo) / 65535; for (let i = 0; i < n; i++) H[i] = tinggi[i] * k + this.lo;
    this.J = lahan; this.x1 = this.x0 + (this.nx - 1) * this.res; this.z1 = this.z0 + (this.nz - 1) * this.res; this.grup = new THREE.Group(); this.petak = new Map(); this.kisi = new Map(); this.padat = [];
    const hf = new Uint16Array(n), r = new Uint8Array(n * 2); for (let i = 0; i < n; i++) { hf[i] = THREE.DataUtils.toHalfFloat(H[i]); r[i * 2] = (lahan[i] >> 4) * 17; const j = lahan[i] & 15; r[i * 2 + 1] = j === L.SAWAH_PADI ? 255 : j === L.SAVANA ? 130 : 0; }
    const tx = (d, f, t, lin = true) => { const x = new THREE.DataTexture(d, this.nx, this.nz, f, t); x.minFilter = x.magFilter = lin ? THREE.LinearFilter : THREE.NearestFilter; x.needsUpdate = true; return x; };
    this.texT = tx(hf, THREE.RedFormat, THREE.HalfFloatType); this.texR = tx(r, THREE.RGFormat, THREE.UnsignedByteType); this.texW = new THREE.Texture(citra); this.texW.colorSpace = THREE.SRGBColorSpace; this.texW.flipY = false; this.texW.minFilter = THREE.LinearMipmapLinearFilter; this.texW.anisotropy = 4; this.texW.needsUpdate = true;
    this.uni = { uT: { value: this.texT }, uR: { value: this.texR }, uWn: { value: this.texW }, uKot: { value: new THREE.Vector4(this.x0, this.z0, 1 / (this.nx * this.res), 1 / (this.nz * this.res)) }, uWaktu: waktuS, uSetengah: { value: this.res * .5 } }; this.bahan = this.#bahan();
  }
  #bahan() {
    return tambal(new THREE.MeshToonMaterial({ gradientMap: tangga }), 'medan5', [['awal', 'varying vec3 vWp; varying vec3 vNw;'], ['worldpos_vertex', 'vWp = (modelMatrix * vec4(transformed, 1.)).xyz; vNw = normal;']],
      [['awal', 'varying vec3 vWp; varying vec3 vNw; uniform sampler2D uWn; uniform vec4 uKot; uniform float uWaktu;' + DERAU],
        ['color_fragment', `{ vec2 uv = (vWp.xz - uKot.xy) * uKot.zw; vec2 g = vec2(dr(vWp.xz * .9), dr(vWp.xz * .9 + 31.)) - .5; vec3 c = texture2D(uWn, uv + g * uKot.zw * 1.5).rgb; float dk = smoothstep(70., 8., length(vViewPosition)); float h1 = dq(vWp.xz * .33), h2 = dq(vWp.xz * 1.7), h3 = dq(vWp.xz * 6.5); c *= 1. + ((h1 - .5) * .34 + (h2 - .5) * .24 + (h3 - .5) * .26 * dk); c = mix(c, c * vec3(1.18, 1.02, .72), smoothstep(.55, .75, h1) * .45);
          float t = smoothstep(.80, .62, vNw.y); float gelap = 1. - smoothstep(.10, .22, dot(c, vec3(.33))); if (t > .01) { float lp = dr(vec2(vWp.y * 1.7 + dr(vWp.xz * .4) * 2., (vWp.x + vWp.z) * .16)); float rt = dr(vec2((vWp.x - vWp.z) * 1.3, vWp.y * .5)); float rh = dr(vec2((vWp.x - vWp.z) * 3.1 + vWp.y, vWp.y * 2.6)) * .6 + dr(vec2((vWp.x + vWp.z) * 7., vWp.y * 6.)) * .4; vec3 b = mix(vec3(.235, .20, .17), vec3(.44, .385, .315), lp) * (.78 + .42 * rt) * mix(1., .70 + .60 * rh, dk); b = mix(b, b * vec3(.72, .72, .76), smoothstep(.0, 1., gelap)); b = mix(b, vec3(.17, .27, .09), smoothstep(.55, .8, dr(vWp.xz * .23 + vWp.y * .1)) * .5 * step(1.5, vWp.y)); c = mix(c, b, t); }
          float bs = smoothstep(.9, .15, vWp.y); c *= mix(1., .72, bs * step(-.4, vWp.y)); if (vWp.y < .2) c = mix(c, c * (1. + .5 * smoothstep(.62, .9, dr(vWp.xz * 1.3 + uWaktu * .35) * dr(vWp.xz * 1.9 - uWaktu * .28) * 2.2)), smoothstep(.2, -.6, vWp.y)); diffuseColor.rgb = c; }`]], this.uni);
  }
  // ---- pertanyaan tentang tanah
  tinggi(x, z) { const u = jepit((x - this.x0) / this.res, 0, this.nx - 1.001), v = jepit((z - this.z0) / this.res, 0, this.nz - 1.001), i = u | 0, j = v | 0, a = u - i, b = v - j, H = this.H, o = j * this.nx + i, h00 = H[o], h10 = H[o + 1], h01 = H[o + this.nx], h11 = H[o + this.nx + 1]; return a + b < 1 ? h00 + (h10 - h00) * a + (h01 - h00) * b : h11 + (h01 - h11) * (1 - a) + (h10 - h11) * (1 - b); }
  normal(x, z, o = new THREE.Vector3(), e = 1.2) { return o.set(this.tinggi(x - e, z) - this.tinggi(x + e, z), 2 * e, this.tinggi(x, z - e) - this.tinggi(x, z + e)).normalize(); }
  jenis(x, z) { const i = Math.round((x - this.x0) / this.res), j = Math.round((z - this.z0) / this.res); return i < 0 || j < 0 || i >= this.nx || j >= this.nz ? 0 : this.J[j * this.nx + i] & 15; }
  rapat(x, z) { const i = Math.round((x - this.x0) / this.res), j = Math.round((z - this.z0) / this.res); return i < 0 || j < 0 || i >= this.nx || j >= this.nz ? 0 : (this.J[j * this.nx + i] >> 4) / 15; }
  // ---- jaring bertingkat
  #jaring(px, pz, lod) {
    const n = 32 >> lod, st = PT / n, x0 = this.x0 + px * PT, z0 = this.z0 + pz * PT, m = n + 3, P = new Float32Array(m * m * 3), N = new Float32Array(m * m * 3), I = [], v = new THREE.Vector3(); let k = 0, lo = 1e9, hi = -1e9;
    for (let j = 0; j < m; j++) for (let i = 0; i < m; i++, k += 3) { const ci = jepit(i - 1, 0, n), cj = jepit(j - 1, 0, n), x = x0 + ci * st, z = z0 + cj * st, tepi = i === 0 || j === 0 || i === m - 1 || j === m - 1, y = this.tinggi(Math.min(x, this.x1), Math.min(z, this.z1)); lo = Math.min(lo, y); hi = Math.max(hi, y); P[k] = x; P[k + 1] = y - (tepi ? 1.5 + lod * 2.2 : 0); P[k + 2] = z; this.normal(x, z, v, Math.max(2, st)); N[k] = v.x; N[k + 1] = v.y; N[k + 2] = v.z; }
    if (hi < -9) return null; for (let j = 0; j < m - 1; j++) for (let i = 0; i < m - 1; i++) { const a = j * m + i, b = a + 1, c = a + m, d = c + 1; I.push(a, c, b, b, c, d); }
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(P, 3)); g.setAttribute('normal', new THREE.BufferAttribute(N, 3)); g.setIndex(I); g.boundingSphere = new THREE.Sphere(new THREE.Vector3(x0 + PT / 2, (lo + hi) / 2, z0 + PT / 2), Math.hypot(PT * .71, (hi - lo) / 2 + 2)); const q = new THREE.Mesh(g, this.bahan); q.receiveShadow = true; q.castShadow = false; q.matrixAutoUpdate = false; return q;
  }
  perbarui(x, z, jauh = 620, batas = 5) {                                 // pilih tingkat tiap petak; paling banyak "batas" jaring baru per bingkai
    const a = Math.ceil((this.nx - 1) * this.res / PT), b = Math.ceil((this.nz - 1) * this.res / PT); let baru = 0; const antre = [];
    for (let j = 0; j < b; j++) for (let i = 0; i < a; i++) { const d = Math.max(Math.abs(this.x0 + (i + .5) * PT - x), Math.abs(this.z0 + (j + .5) * PT - z)); let p = this.petak.get(j * a + i); if (!p) this.petak.set(j * a + i, p = { i, j, l: [], kini: -1 }); if (d > jauh) { if (p.kini >= 0 && p.l[p.kini]) p.l[p.kini].visible = false; p.kini = -1; continue; } const w = d < 104 ? 0 : d < 260 ? 1 : 2; if (p.kini !== w) antre.push([d, p, w]); }
    antre.sort((u, v) => u[0] - v[0]); for (const [, p, w] of antre) { if (p.l[w] === undefined) { if (baru >= batas) continue; baru++; p.l[w] = this.#jaring(p.i, p.j, w); if (p.l[w]) this.grup.add(p.l[w]); } if (p.kini >= 0 && p.l[p.kini]) p.l[p.kini].visible = false; if (p.l[w]) p.l[w].visible = true; p.kini = w; } return antre.length;
  }
  // ---- benda padat: kotak {x,z,hx,hz,p(utar),y0,y1,y2?} (y2 = tinggi di ujung +z untuk tangga miring), tabung {x,z,r,y0,y1}
  tambahPadat(b) { if (b.hx) { b.c = Math.cos(b.p || 0); b.s = Math.sin(b.p || 0); b.R = Math.hypot(b.hx, b.hz); } else b.R = b.r; this.padat.push(b); const K = 12; for (let i = Math.floor((b.x - b.R) / K); i <= Math.floor((b.x + b.R) / K); i++) for (let j = Math.floor((b.z - b.R) / K); j <= Math.floor((b.z + b.R) / K); j++) { const k = i + ',' + j; (this.kisi.get(k) || this.kisi.set(k, []).get(k)).push(b); } return b; }
  buangPadat(b) { b.mati = true; }
  sekitar(x, z) { return this.kisi.get(Math.floor(x / 12) + ',' + Math.floor(z / 12)) || KOSONG; }
  atas(b, x, z) { if (!b.hx) return b.y1; if (b.y2 === undefined) return b.y1; const dx = x - b.x, dz = z - b.z, w = -dx * b.s + dz * b.c; return b.y1 + (b.y2 - b.y1) * jepit(w / b.hz * .5 + .5); }
  didalam(b, x, z, r = 0) { const dx = x - b.x, dz = z - b.z; if (!b.hx) return dx * dx + dz * dz < (b.r + r) ** 2; const u = dx * b.c + dz * b.s, w = -dx * b.s + dz * b.c; return Math.abs(u) < b.hx + r && Math.abs(w) < b.hz + r; }
  lantai(x, z, y, naik = .55) { let t = this.tinggi(x, z); for (const b of this.sekitar(x, z)) if (!b.mati && !b.hantu && this.didalam(b, x, z, .12)) { const a = this.atas(b, x, z); if (a <= y + naik && a > t) t = a; } return t; }
}
const KOSONG = [];
