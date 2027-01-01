// ringkas.mjs v1.0 - mengecilkan GLB tanpa menyederhanakan bentuk atau gerakan, lalu membandingkan gerakannya dengan berkas asli.
// node ringkas.mjs masuk.glb [keluar.glb]      tanpa keluar = berkasnya sendiri diganti
// Isi: gambar JPEG/PNG -> WebP, titik -> bilangan 14 bit, kompresi meshopt. Pembaca: new GLTFLoader().setMeshoptDecoder(MeshoptDecoder)
// Berkas yang sudah memakai meshopt atau di bawah 200 KB dilewati. Berkas asli tidak disentuh bila pemeriksaan gagal atau hasilnya tidak lebih kecil.
import fs from 'fs'; import path from 'path'; import { createRequire } from 'module'; import { pathToFileURL } from 'url';
const akar = process.env.MODUL ? createRequire(path.join(process.env.MODUL, 'x.js')) : null, muat = (n) => import(akar ? pathToFileURL(akar.resolve(n)).href : n);
const { NodeIO } = await muat('@gltf-transform/core'), { ALL_EXTENSIONS } = await muat('@gltf-transform/extensions'), F = await muat('@gltf-transform/functions'), { MeshoptEncoder, MeshoptDecoder } = await muat('meshoptimizer'), sharp = (await muat('sharp')).default, V = (await muat('gltf-validator')).default;
await MeshoptEncoder.ready; await MeshoptDecoder.ready;
const io = new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({ 'meshopt.encoder': MeshoptEncoder, 'meshopt.decoder': MeshoptDecoder });
const diam = { debug() {}, info() {}, warn() {}, error: console.error };
const kali = (a, b) => { const o = new Array(16).fill(0); for (let i = 0; i < 4; i++) for (let j = 0; j < 4; j++) for (let k = 0; k < 4; k++) o[j * 4 + i] += a[k * 4 + i] * b[j * 4 + k]; return o; };

/** kotak batas pada pose dasar: [[x, y, z], [x, y, z]] dalam meter; disimpan di asset.extras.kotak karena min/max titik sudah bukan meter */
export function kotak(d) {
  const lo = [1e9, 1e9, 1e9], hi = [-1e9, -1e9, -1e9];
  for (const n of d.getRoot().listNodes()) { const m = n.getMesh(); if (!m) continue; let w = n.getWorldMatrix(); const s = n.getSkin();
    if (s && s.getInverseBindMatrices()) w = kali(s.listJoints()[0].getWorldMatrix(), s.getInverseBindMatrices().getElement(0, []));
    for (const p of m.listPrimitives()) { const a = p.getAttribute('POSITION'), e = []; for (let i = 0; i < a.getCount(); i++) { a.getElement(i, e); for (let k = 0; k < 3; k++) { const v = w[k] * e[0] + w[4 + k] * e[1] + w[8 + k] * e[2] + w[12 + k]; if (v < lo[k]) lo[k] = v; if (v > hi[k]) hi[k] = v; } } } }
  return [lo, hi].map((v) => v.map((q) => +q.toFixed(4)));
}
const hitung = (d) => { const r = d.getRoot(); let titik = 0, segitiga = 0, morph = 0; for (const m of r.listMeshes()) for (const p of m.listPrimitives()) { titik += p.getAttribute('POSITION').getCount(); segitiga += (p.getIndices()?.getCount() ?? p.getAttribute('POSITION').getCount()) / 3; morph += p.listTargets().length; } return { titik, segitiga, morph, simpul: r.listNodes().length, jaring: r.listMeshes().length, tulang: r.listSkins().reduce((a, s) => a + s.listJoints().length, 0), bahan: [...new Set(r.listMaterials().map((m) => m.getName()))].sort().join(','), klip: r.listAnimations().map((a) => a.getName()).join(',') }; };

/** selisih terbesar antara dua berkas: putaran (derajat), geseran (meter), ukuran, morph, waktu kunci */
export function banding(a, b) {
  const H = { putar: 0, geser: 0, skala: 0, morph: 0, waktu: 0, hilang: 0 }, A = a.getRoot().listAnimations(), B = b.getRoot().listAnimations(), kunci = (r) => { const N = new Map(r.getRoot().listNodes().map((n, i) => [n, i])); return (c) => N.get(c.getTargetNode()) + '|' + (c.getTargetNode()?.getName() ?? '') + '|' + c.getTargetPath(); }, ka = kunci(a), kb = kunci(b);
  A.forEach((an, i) => { const P = new Map((B[i]?.listChannels() ?? []).map((c) => [kb(c), c])); for (const c of an.listChannels()) { const d = P.get(ka(c)); if (!d) { H.hilang++; continue; } const sa = c.getSampler(), sb = d.getSampler(), x = sa.getOutput(), y = sb.getOutput(), ta = sa.getInput(), tb = sb.getInput(), j = c.getTargetPath(); if (x.getCount() !== y.getCount() || ta.getCount() !== tb.getCount() || sa.getInterpolation() !== sb.getInterpolation()) { H.hilang++; continue; }
    for (let q = 0; q < ta.getCount(); q++) H.waktu = Math.max(H.waktu, Math.abs(ta.getScalar(q) - tb.getScalar(q)));
    for (let q = 0; q < x.getCount(); q++) { const u = x.getElement(q, []), v = y.getElement(q, []); if (j === 'rotation') { const dt = Math.min(1, Math.abs(u.reduce((s, w, z) => s + w * v[z], 0)) / (Math.hypot(...u) * Math.hypot(...v) || 1)); H.putar = Math.max(H.putar, 2 * Math.acos(dt) * 57.2958); } else { const s = Math.hypot(...u.map((w, z) => w - v[z])), n = j === 'translation' ? 'geser' : j === 'scale' ? 'skala' : 'morph'; H[n] = Math.max(H[n], s); } } } });
  return H;
}

export async function ringkas(masuk, keluar = masuk, mutu = 84) {
  const asal = fs.readFileSync(masuk), a = await io.readBinary(new Uint8Array(asal)), pakai = a.getRoot().listExtensionsUsed().map((e) => e.extensionName);
  if (pakai.includes('EXT_meshopt_compression')) return { berkas: masuk, status: 'sudah ringkas', dari: asal.length, jadi: asal.length };
  if (asal.length < 200000) return { berkas: masuk, status: 'sudah kecil', dari: asal.length, jadi: asal.length };
  const d = await io.readBinary(new Uint8Array(asal)); d.setLogger(diam); const sebelum = hitung(a), K = kotak(a), ukur = Math.max(...K[1].map((v, i) => v - K[0][i]));
  const normal = new Set(d.getRoot().listMaterials().map((m) => m.getNormalTexture()).filter(Boolean));
  for (const t of d.getRoot().listTextures()) { if (!/png|jpeg/.test(t.getMimeType())) continue; const g = Buffer.from(t.getImage()), w = await sharp(g).webp({ quality: normal.has(t) ? 90 : mutu, alphaQuality: 95, smartSubsample: true, effort: 5 }).toBuffer(); if (w.length < g.length) { t.setImage(new Uint8Array(w)).setMimeType('image/webp'); const u = t.getURI(); if (u) t.setURI(u.replace(/\.(png|jpe?g)$/i, '.webp')); } }
  if (d.getRoot().listTextures().some((t) => t.getMimeType() === 'image/webp')) { const X = ALL_EXTENSIONS.find((e) => e.EXTENSION_NAME === 'EXT_texture_webp'); d.createExtension(X).setRequired(true); }
  // bahan tembus pandang: urutan segitiga tidak boleh diubah (ubur-ubur, kaca), jadi tanpa reorder; selain itu sama dengan F.meshopt tingkat "high"
  const tembus = d.getRoot().listMaterials().some((m) => m.getAlphaMode() === 'BLEND'), pola = /^(POSITION|TEXCOORD|JOINTS|WEIGHTS|COLOR)(_\d+)?$/, polaT = /^(POSITION|TEXCOORD|JOINTS|WEIGHTS|COLOR|NORMAL|TANGENT)(_\d+)?$/;
  await d.transform(F.dedup({ propertyTypes: ['Accessor', 'Texture'] }), ...(tembus ? [] : [F.reorder({ encoder: MeshoptEncoder, target: 'size' })]), F.quantize({ pattern: pola, patternTargets: polaT, quantizationVolume: 'scene', quantizePosition: 14, quantizeNormal: 8, quantizeTexcoord: 13, quantizeWeight: 8, quantizeColor: 8 }));
  const MO = ALL_EXTENSIONS.find((e) => e.EXTENSION_NAME === 'EXT_meshopt_compression'); d.createExtension(MO).setRequired(true).setEncoderOptions({ method: MO.EncoderMethod.FILTER });
  const as = d.getRoot().getAsset(); as.extras = { ...(as.extras || {}), kotak: K, ringkas: '1.0' };
  const hasil = await io.writeBinary(d), b = await io.readBinary(hasil), sesudah = hitung(b), H = banding(a, b), K2 = kotak(b), masalah = [];
  for (const k of ['segitiga', 'morph', 'tulang', 'bahan', 'klip', 'jaring']) if (sebelum[k] !== sesudah[k]) masalah.push(`${k} ${sebelum[k]} -> ${sesudah[k]}`);
  const gk = Math.max(...[0, 1].flatMap((i) => K[i].map((v, j) => Math.abs(v - K2[i][j]))));
  if (H.hilang) masalah.push(`${H.hilang} saluran gerak hilang`); if (H.putar > .05) masalah.push(`putaran ${H.putar.toFixed(3)} derajat`); if (H.geser > .002 * Math.max(1, ukur)) masalah.push(`geseran ${H.geser.toFixed(5)} m`); if (H.skala > .004) masalah.push(`ukuran ${H.skala.toFixed(4)}`); if (H.morph > .02) masalah.push(`morph ${H.morph.toFixed(3)}`); if (H.waktu > .002) masalah.push(`waktu ${H.waktu.toFixed(4)} s`); if (gk > .002 * ukur) masalah.push(`kotak ${gk.toFixed(4)} m`);
  const v = await V.validateBytes(hasil, { maxIssues: 50 }), galat = v.issues.messages.filter((m) => m.severity === 0); if (galat.length) masalah.push('validator: ' + galat.slice(0, 2).map((m) => m.code + ' ' + m.pointer).join('; '));
  if (hasil.length >= asal.length) masalah.push('tidak lebih kecil');
  if (!masalah.length) { fs.writeFileSync(keluar + '.tmp', hasil); fs.renameSync(keluar + '.tmp', keluar); }
  return { berkas: masuk, status: masalah.length ? 'TIDAK DIGANTI: ' + masalah.join(', ') : 'ok', dari: asal.length, jadi: masalah.length ? asal.length : hasil.length, putar: +H.putar.toFixed(4), geser: +H.geser.toFixed(5), morph: +H.morph.toFixed(4) };
}
if (process.argv[1] && import.meta.url === pathToFileURL(fs.realpathSync(process.argv[1])).href) { const [, , a, b] = process.argv; if (!a) { console.log('node ringkas.mjs masuk.glb [keluar.glb]'); process.exit(2); } const r = await ringkas(a, b || a); console.log(`${path.basename(a)}: ${(r.dari / 1e6).toFixed(2)} MB -> ${(r.jadi / 1e6).toFixed(2)} MB, ${r.status}`); process.exit(r.status.startsWith('TIDAK') ? 1 : 0); }
