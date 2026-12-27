// bahan.js - bahan bergaya kartun: tanjakan cahaya halus, sinar tepi, motif kain dan bangunan yang digambar shader
import { THREE } from './alat.js';
export const waktuS = { value: 0 }, anginS = { value: 1 }, tepiS = { value: new THREE.Color('#ffe9c4') }, siangS = { value: 1 };
const D = new Uint8Array(64 * 4); for (let i = 0; i < 64; i++) { const x = i / 63, s = (a, b) => { const t = Math.min(1, Math.max(0, (x - a) / (b - a))); return t * t * (3 - 2 * t); }, v = .30 + .30 * s(.42, .52) + .40 * s(.60, .74); D.set([v * 255, v * 255, v * 255, 255], i * 4); }
export const tangga = new THREE.DataTexture(D, 64, 1); tangga.minFilter = tangga.magFilter = THREE.LinearFilter; tangga.needsUpdate = true;
export const DERAU = `
float hs(vec2 p){ p = fract(p * vec2(123.34, 456.21)); p += dot(p, p + 45.32); return fract(p.x * p.y); }
float dr(vec2 p){ vec2 i = floor(p), f = fract(p); f = f * f * (3. - 2. * f); return mix(mix(hs(i), hs(i + vec2(1, 0)), f.x), mix(hs(i + vec2(0, 1)), hs(i + vec2(1, 1)), f.x), f.y); }
float dq(vec2 p){ return dr(mat2(.80, .60, -.60, .80) * p) * .6 + dr(mat2(.28, .96, -.96, .28) * p * 1.9 + 7.) * .4; }`;
const LIN = `vec3 kl(vec3 c){ return mix(c / 12.92, pow((c + .055) / 1.055, vec3(2.4)), step(.04045, c)); }`;
export function tambal(m, kunci, v, f, uni = {}) {                       // v / f = [[penanda, kode], …] disisipkan sesudah #include <penanda>
  m.onBeforeCompile = (s) => {
    Object.assign(s.uniforms, uni); const isi = (src, L) => L.reduce((a, [p, k]) => p === 'awal' ? k + '\n' + a : p.startsWith('=') ? a.replace(`#include <${p.slice(1)}>`, k) : a.replace(`#include <${p}>`, `#include <${p}>\n${k}`), src);
    s.vertexShader = isi(s.vertexShader, v); s.fragmentShader = isi(s.fragmentShader, f);
  }; m.customProgramCacheKey = () => kunci; return m;
}
// ---- tokoh: warna per titik (_warna, sRGB; a = logam, 1 = menyala) dan motif kain (_pola)
const POLA_KAIN = `
float motif(float id, vec3 p){
  float u = p.x + p.z * .62, v = p.y, w = fwidth(u) + fwidth(v) + 1e-4;
  if (id < 1.5) { float a = (u + v) * 9., b = (v - u * .8) * 17.; float k = abs(fract(a) - .5) - .24 - .10 * sin(b * 6.283); return smoothstep(w * 9., -w * 9., k); }           // parang
  if (id < 2.5) { vec2 q = vec2(u + v, u - v) * 7.5; vec2 g = fract(q) - .5; float k = min(length(g / vec2(.44, .17)), length(g / vec2(.17, .44))); return smoothstep(1. + w * 14., 1. - w * 14., k) * smoothstep(.10, .10 + w * 9., length(g)); }   // kawung
  if (id < 3.5) { float k = abs(fract(u * 26.) - .5) - .36; return smoothstep(-w * 26., w * 26., k); }                                                                                // lurik
  if (id < 4.5) { vec2 q = vec2(u * 5., v * 7.); q.x += floor(q.y) * .5; vec2 g = fract(q) - .5; float r = length(g * vec2(.8, 1.15) + vec2(0, .16)); float k = abs(fract(r * 6.) - .5) - .28; return smoothstep(w * 40., -w * 40., k) * step(r, .52); }   // mega mendung
  if (id < 5.5) { vec2 q = vec2(atan(p.x, p.z) * 4.5, p.y * 24.); q.x += floor(q.y) * .5; return smoothstep(.30, .22, length(fract(q) - .5)); }                                        // titik blangkon
  vec2 q = floor(vec2(u, v) * 11.); return mod(q.x + q.y, 2.);                                                                                                                         // poleng
}`;
export function bahanTokoh() {
  const m = new THREE.MeshToonMaterial({ gradientMap: tangga }); m.kilat = { value: 0 }; m.larut = { value: 0 }; m.warnaKilat = { value: new THREE.Color('#ffffff') }; m.dudukS = { value: 1 }; m.pusatS = { value: new THREE.Vector3() };
  return tambal(m, 'tokoh4', [['awal', 'attribute vec4 _warna; attribute vec4 _pola; varying vec4 vW; varying vec4 vK; varying vec3 vP; uniform float uSk; uniform vec3 uCk;'], ['begin_vertex', 'vW = _warna / 255.; vK = vec4(_pola.rgb / 255., _pola.a); vP = position * uSk + uCk;']],
    [['awal', 'varying vec4 vW; varying vec4 vK; varying vec3 vP; uniform float uKilat, uLarut, uSiang; uniform vec3 uWk, uTepi;' + LIN + DERAU + POLA_KAIN],
      ['color_fragment', 'if (uLarut > 0.) { float n = dr(vP.xy * 14.) * .6 + dr(vP.zy * 31.) * .4; if (n < uLarut) discard; } vec3 wd = kl(vW.rgb); if (vK.a > .5) wd = mix(wd, kl(vK.rgb), motif(vK.a, vP)); diffuseColor.rgb = wd;'],
      ['opaque_fragment', `{ vec3 N = normalize(vNormal), V = normalize(vViewPosition); float nv = max(dot(N, V), 0.), lg = vW.a > .99 ? 0. : vW.a; float tepi = pow(1. - nv, 3.2) * smoothstep(-.2, .7, N.y + .35);
        vec3 c = gl_FragColor.rgb; if (lg > .05) { vec3 R = reflect(-V, N); float k = smoothstep(.55, .62, R.y) * .55 + smoothstep(.80, .84, R.y) * .5 + smoothstep(.1, -.6, R.y) * -.22; c += wd * k * lg * (.35 + .9 * uSiang); } if (vW.a > .99) c = max(c, wd * 1.35);
        c += uTepi * tepi * .34 * (.35 + .65 * uSiang); c = mix(c, uWk, uKilat); if (uLarut > 0.) { float n = dr(vP.xy * 14.) * .6 + dr(vP.zy * 31.) * .4; c = mix(vec3(1., .78, .32) * 1.6, c, smoothstep(uLarut, uLarut + .10, n)); } gl_FragColor.rgb = c; }`]],
    { uKilat: m.kilat, uLarut: m.larut, uWk: m.warnaKilat, uTepi: tepiS, uSiang: siangS, uSk: m.dudukS, uCk: m.pusatS });
}
export function bahanGaris(tebal = .0028) {
  const m = new THREE.MeshBasicMaterial({ color: '#2a1712', side: THREE.BackSide }); m.larut = { value: 0 };
  return tambal(m, 'garis3', [['awal', 'uniform float uT;'], ['project_vertex', 'vec3 nG = normalize(normalMatrix * objectNormal); float jr = clamp(-mvPosition.z, 1.5, 26.); gl_Position.xy += (projectionMatrix * vec4(nG, 0.)).xy * uT * min(jr, 9.) * smoothstep(34., 16., jr);']], [['awal', 'uniform float uLarut;'], ['color_fragment', 'if (uLarut > .02) discard;']], { uT: { value: tebal }, uLarut: m.larut });
}
// ---- bangunan: warna titik + motif batu, bata, genteng, kayu, anyaman (aPola = id, u, v meter)
export const POLA = { polos: 0, bata: 1, candi: 2, genteng: 3, kayu: 4, anyam: 5, ijuk: 6, relief: 7, ubin: 8, kain: 9, emas: 10, api: 11 };
let mBangunan = null;
export function bahanBangunan() {
  return mBangunan ||= tambal(new THREE.MeshToonMaterial({ gradientMap: tangga, vertexColors: true }), 'bangunan4', [['awal', 'attribute vec3 aPola; varying vec3 vQ; varying vec3 vWp;'], ['begin_vertex', 'vQ = aPola;'], ['worldpos_vertex', 'vWp = (modelMatrix * vec4(transformed, 1.)).xyz;']],
    [['awal', 'varying vec3 vQ; varying vec3 vWp; uniform float uWaktu, uSiang; uniform vec3 uTepi;' + DERAU + `
float sela(vec2 q, vec2 uk, float t){ q.x += step(.5, fract(floor(q.y / uk.y) * .5)) * uk.x * .5; vec2 g = abs(fract(q / uk) - .5) * uk; vec2 w = fwidth(q) + 1e-4; float d = min(uk.x * .5 - g.x, uk.y * .5 - g.y); return smoothstep(t, t + max(w.x, w.y) * 1.2, d) ; }`],
      ['color_fragment', `{ float id = floor(vQ.x + .5); vec2 q = vQ.yz; vec3 c = diffuseColor.rgb; float jauh = smoothstep(160., 40., length(vViewPosition)); float n = dr(vWp.xz * .7 + vWp.y * .9) * .5 + dr((vWp.xy + vWp.z) * 2.3) * .5; c *= .90 + .20 * n;
        if (id == 1.) { vec2 s = vec2(floor(q.x / .62 + step(.5, fract(floor(q.y / .24) * .5)) * .5), floor(q.y / .24)); c *= mix(1., .86 + .28 * hs(s), jauh); c = mix(c * mix(1., 1.38, jauh), c, sela(q, vec2(.62, .24), .012)); }
        else if (id == 2.) { vec2 s = vec2(floor(q.x / .95 + step(.5, fract(floor(q.y / .5) * .5)) * .5), floor(q.y / .5)); c *= mix(1., .88 + .22 * hs(s), jauh); c *= mix(mix(1., .66, jauh), 1., sela(q, vec2(.95, .5), .014)); c = mix(c, c * vec3(.78, .92, .62), smoothstep(.62, .85, n) * .55); }
        else if (id == 3.) { float b = fract(q.y / .34); c *= .74 + .36 * b; c *= mix(1., .86 + .14 * abs(sin(q.x * 13.1)), jauh); c *= .92 + .16 * hs(floor(vec2(q.x / .24, q.y / .34))); }
        else if (id == 4.) { c *= mix(1., .82 + .24 * dr(vec2(q.x * 1.2, q.y * 14.)), jauh); c *= mix(mix(1., .62, jauh), 1., smoothstep(.0, .02 + fwidth(q.y), abs(fract(q.y / .30) - .5) * .30 * -1. + .148)); }
        else if (id == 5.) { vec2 g = floor(q / .16); float k = mod(g.x + g.y, 2.); vec2 f = fract(q / .16); c *= mix(1., mix(.80 + .24 * sin(f.x * 3.14), .74 + .24 * sin(f.y * 3.14), k), jauh); }
        else if (id == 6.) { c *= .70 + .44 * dr(vec2(q.x * 16., q.y * 1.6)); }
        else if (id == 7.) { vec2 g = q / vec2(1.5, 1.05); vec2 f = fract(g) - .5; float s = hs(floor(g)); float o = length((f - vec2(-.18 + s * .1, .10)) * vec2(1., 1.1)) - .085; o = min(o, length((f - vec2(-.18 + s * .1, -.12)) * vec2(1., .62)) - .13); o = min(o, length((f - vec2(.19, .06 - s * .08)) * vec2(1., 1.1)) - .08); o = min(o, length((f - vec2(.19, -.15)) * vec2(.9, .7)) - .13); o = min(o, abs(length(f - vec2(.0, -.02)) - .40 - .02 * sin(atan(f.y, f.x) * 9.)) - .012); float w = fwidth(o) + .004; c *= mix(1., mix(1.16, .74, smoothstep(-w, w, o - .012)) * mix(1.12, 1., smoothstep(0., .03, abs(o))), jauh); c *= mix(.62, 1., smoothstep(.0, .03, .5 - max(abs(f.x), abs(f.y)))); }
        else if (id == 8.) { c *= mix(mix(1., .74, jauh), 1., sela(q, vec2(1.0, 1.0), .016)); c *= .92 + .14 * hs(floor(q)); }
        else if (id == 9.) { vec2 g = fract(vec2(q.x + q.y, q.x - q.y) * 2.6) - .5; float k = min(length(g / vec2(.44, .17)), length(g / vec2(.17, .44))); c = mix(c, vec3(.86, .66, .30), smoothstep(1.05, .95, k)); }
        else if (id == 10.) { c *= .8 + .5 * smoothstep(.3, .9, dr(vWp.xy * 3. + vWp.z)); }
        c *= mix(.70, 1., smoothstep(0., 1.1, vQ.x - floor(vQ.x) > .01 ? 1.1 : 1.1)); diffuseColor.rgb = c; }`],
      ['opaque_fragment', 'if (floor(vQ.x + .5) == 11.) { gl_FragColor.rgb = mix(vec3(1., .35, .05), vec3(1., .85, .35), dr(vWp.xy * 4. - vec2(0., uWaktu * 4.))) * 1.3; } else { float tp = pow(1. - max(dot(normalize(vNormal), normalize(vViewPosition)), 0.), 4.); gl_FragColor.rgb += uTepi * tp * .10 * uSiang; }']], { uWaktu: waktuS, uTepi: tepiS, uSiang: siangS });
}
export const bahanRata = (warna, o = {}) => new THREE.MeshToonMaterial({ gradientMap: tangga, color: warna, ...o });
