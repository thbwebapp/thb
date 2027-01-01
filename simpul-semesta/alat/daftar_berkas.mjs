// membuat sumber/berkas.js: sidik isi dan ukuran setiap model. Sidik berubah = HP pemain mengunduh ulang berkas itu saja.
// model karakter dibaca dari salinan repo nikokusuma/model-3d (MODEL_3D=<folder>, bawaan: folder model-3d di sebelah repo ini)
import fs from 'fs'; import { createHash } from 'crypto'; import { TOKOH, MUSUH, BOS } from '../sumber/data.js'; import { ORANG } from '../sumber/cerita.js';
const sini = (p) => new URL(p, import.meta.url).pathname, KAR = (process.env.MODEL_3D || sini('../../../model-3d')) + '/models/karakter/', lama = fs.existsSync(sini('../sumber/berkas.js')) ? (await import('../sumber/berkas.js')).BERKAS : {};
const L = new Map(); for (const f of fs.readdirSync(sini('../model')).sort()) if (f.endsWith('.glb')) L.set('model/' + f, sini('../model/' + f));
for (const T of Object.values(TOKOH)) { const f = T.berkas + (T.ssr ? '_kostum' : '') + '.glb'; L.set('k:' + f, KAR + f); }
for (const [f] of Object.values(ORANG)) if (!f.startsWith('m:')) { const n = (TOKOH[f] ? TOKOH[f].berkas + (TOKOH[f].ssr ? '_kostum' : '') : f) + '.glb'; L.set('k:' + n, KAR + n); }
const B = {}; let hilang = 0; for (const [n, p] of [...L].sort(([a], [b]) => a < b ? -1 : 1)) { if (!fs.existsSync(p)) { hilang++; if (lama[n]) B[n] = lama[n]; else console.log('BELUM ADA SIDIK', n); continue; } const d = fs.readFileSync(p); B[n] = [createHash('sha1').update(d).digest('hex').slice(0, 10), d.length]; }
fs.writeFileSync(sini('../sumber/berkas.js'), '// dibuat oleh alat/daftar_berkas.mjs. Jangan diubah dengan tangan.\nexport const BERKAS = {\n' + Object.entries(B).map(([n, [h, u]]) => `  '${n}': ['${h}', ${u}]`).join(',\n') + '\n};\n');
const beda = Object.keys(B).filter((n) => lama[n]?.[0] !== B[n][0]); console.log(`${Object.keys(B).length} berkas, ${(Object.values(B).reduce((a, b) => a + b[1], 0) / 1e6).toFixed(1)} MB, ${beda.length} berubah${hilang ? `, ${hilang} memakai sidik lama karena salinan repo model-3d tidak ditemukan` : ''}`);
