// bahan.js - bahan bergaya kartun: tanjakan cahaya halus, sinar tepi, jendela kota, api, batu bara
import { THREE, C } from './alat.js';
export const waktuS = { value: 0 }, anginS = { value: 1 }, tepiS = { value: C('#ffe9c4') }, siangS = { value: 1 };
const D = new Uint8Array(64 * 4); for (let i = 0; i < 64; i++) { const x = i / 63, s = (a, b) => { const t = Math.min(1, Math.max(0, (x - a) / (b - a))); return t * t * (3 - 2 * t); }, v = .34 + .28 * s(.42, .52) + .38 * s(.60, .74); D.set([v * 255, v * 255, v * 255, 255], i * 4); }
export const tangga = new THREE.DataTexture(D, 64, 1); tangga.minFilter = tangga.magFilter = THREE.LinearFilter; tangga.needsUpdate = true;
export const DERAU = `
float hs(vec2 p){ p = fract(p * vec2(123.34, 456.21)); p += dot(p, p + 45.32); return fract(p.x * p.y); }
float dr(vec2 p){ vec2 i = floor(p), f = fract(p); f = f * f * (3. - 2. * f); return mix(mix(hs(i), hs(i + vec2(1, 0)), f.x), mix(hs(i + vec2(0, 1)), hs(i + vec2(1, 1)), f.x), f.y); }
float dq(vec2 p){ return dr(mat2(.80, .60, -.60, .80) * p) * .6 + dr(mat2(.28, .96, -.96, .28) * p * 1.9 + 7.) * .4; }`;
export function tambal(m, kunci, v, f, uni = {}) {            // sisipkan kode sesudah #include <penanda>; '=nama' mengganti, 'awal' di depan
  m.onBeforeCompile = (s) => {
    Object.assign(s.uniforms, uni); const isi = (src, L) => L.reduce((a, [p, k]) => p === 'awal' ? k + '\n' + a : p[0] === '=' ? a.replace(`#include <${p.slice(1)}>`, k) : a.replace(`#include <${p}>`, `#include <${p}>\n${k}`), src);
    s.vertexShader = isi(s.vertexShader, v); s.fragmentShader = isi(s.fragmentShader, f);
  }; m.customProgramCacheKey = () => kunci; return m;
}
// aP: x = pola (0 polos, 1 jendela menyala, 2 bata/batu, 3 papan, 4 genteng, 5 menyala penuh, 6 api, 7 garis neon berjalan), yz = koordinat meter
let mB = null;
export const bahanBangunan = () => mB ||= tambal(new THREE.MeshToonMaterial({ gradientMap: tangga, vertexColors: true, side: THREE.DoubleSide }), 'ssbangunan1',
  [['awal', 'attribute vec3 aP; varying vec3 vQ; varying vec3 vWp;'], ['begin_vertex', 'vQ = aP;'], ['worldpos_vertex', 'vWp = (modelMatrix * vec4(transformed, 1.)).xyz;']],
  [['awal', 'varying vec3 vQ; varying vec3 vWp; uniform float uWaktu, uSiang; uniform vec3 uTepi; vec3 menyala;' + DERAU + `
float sela(vec2 q, vec2 uk, float t){ q.x += step(.5, fract(floor(q.y / uk.y) * .5)) * uk.x * .5; vec2 g = abs(fract(q / uk) - .5) * uk; vec2 w = fwidth(q) + 1e-4; float d = min(uk.x * .5 - g.x, uk.y * .5 - g.y); return smoothstep(t, t + max(w.x, w.y) * 1.2, d); }`],
    ['color_fragment', `{ menyala = vec3(0.); float id = floor(vQ.x + .5); vec2 q = vQ.yz; vec3 c = diffuseColor.rgb; float jauh = smoothstep(130., 30., length(vViewPosition)); float n = dr(vWp.xz * .7 + vWp.y * .9) * .5 + dr((vWp.xy + vWp.z) * 2.3) * .5; c *= .90 + .20 * n;
      if (id == 1.) { vec2 g = q / vec2(1.7, 2.3); vec2 f = abs(fract(g) - .5); float s = hs(floor(g) + floor(vWp.xz * .02)); float k = step(f.x, .33) * step(f.y, .30); vec3 w = mix(vec3(1., .82, .5), vec3(.55, .9, 1.), step(.55, hs(floor(g) * 1.7))); float ny = step(.42, s); c = mix(c, mix(c * .45, w, ny * .5), k); menyala = w * k * ny * mix(.8, .15, uSiang); }
      else if (id == 2.) { vec2 s = vec2(floor(q.x / .9 + step(.5, fract(floor(q.y / .45) * .5)) * .5), floor(q.y / .45)); c *= mix(1., .86 + .24 * hs(s), jauh); c *= mix(mix(1., .72, jauh), 1., sela(q, vec2(.9, .45), .014)); }
      else if (id == 3.) { c *= mix(1., .84 + .22 * dr(vec2(q.x * 1.2, q.y * 14.)), jauh); c *= mix(mix(1., .68, jauh), 1., sela(q, vec2(9., .34), .012)); }
      else if (id == 4.) { float b = fract(q.y / .36); c *= .76 + .34 * b; c *= mix(1., .82 + .18 * abs(sin(q.x * 11.)), jauh); c *= .92 + .16 * hs(floor(vec2(q.x / .28, q.y / .36))); }
      else if (id == 5.) { menyala = diffuseColor.rgb * (1.0 + .12 * sin(uWaktu * 2. + vWp.x + vWp.z)); }
      else if (id == 6.) { menyala = mix(vec3(1., .30, .05), vec3(1., .82, .3), dr(vWp.xy * 3. - vec2(0., uWaktu * 3.))) * 1.25; }
      else if (id == 7.) { float g = smoothstep(.35, .5, sin(q.x * 1.3 - uWaktu * 3.) * .5 + .5); menyala = diffuseColor.rgb * (.55 + .75 * g); }
      diffuseColor.rgb = c; }`],
    ['opaque_fragment', '{ float id = floor(vQ.x + .5); if (id >= 5.) gl_FragColor.rgb = menyala; else { gl_FragColor.rgb += menyala; float tp = pow(1. - abs(dot(normalize(vNormal), normalize(vViewPosition))), 4.); gl_FragColor.rgb += uTepi * tp * .10 * uSiang; } }']], { uWaktu: waktuS, uTepi: tepiS, uSiang: siangS });
export const bahanRata = (warna, o = {}) => new THREE.MeshToonMaterial({ gradientMap: tangga, color: warna, ...o });
// kristal dan benda ajaib: terang di tepi, berkilau mengikuti sudut pandang
export function bahanAjaib(w1, w2, o = {}) {
  const u = { w1: { value: C(w1) }, w2: { value: C(w2) }, uWaktu: waktuS, k: { value: o.kuat ?? 1 }, al: { value: o.alfa ?? 1 } };
  const m = new THREE.ShaderMaterial({ uniforms: u, transparent: !!o.alfa, depthWrite: !o.alfa, side: o.dua ? THREE.DoubleSide : THREE.FrontSide,
    vertexShader: `#include <common>\n#include <skinning_pars_vertex>\nvarying vec3 vN, vV, vP; void main(){ vP = position; vec4 v = modelViewMatrix * vec4(position, 1.); vN = normalMatrix * normal; vV = -v.xyz; gl_Position = projectionMatrix * v; }`,
    fragmentShader: `varying vec3 vN, vV, vP; uniform vec3 w1, w2; uniform float uWaktu, k, al;${DERAU} void main(){ vec3 N = normalize(vN), V = normalize(vV); float f = pow(1. - abs(dot(N, V)), 1.6); float g = dr(vP.xy * 5. + uWaktu * .35) * .5 + dr(vP.zy * 8. - uWaktu * .5) * .5; float ln = smoothstep(.93, .99, sin((vP.y * 2. + vP.x) * 2. - uWaktu * 2.2)); vec3 c = mix(w1, w2, clamp(f * 1.1 + (g - .5) * .8, 0., 1.)); c += vec3(1.) * (smoothstep(.72, .95, f) * .45 + ln * .35 + pow(max(dot(reflect(-V, N), normalize(vec3(.3, .8, .5))), 0.), 18.) * .9); gl_FragColor = vec4(c * k, al);
    #include <colorspace_fragment>
    }` }); m.w = u; return m;
}
