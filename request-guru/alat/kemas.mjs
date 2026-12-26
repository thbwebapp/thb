// kemas.mjs - mengunci file hasil (AES-256-GCM) sebelum disimpan di repo publik, lalu menulis SQL untuk mencatat kuncinya di database.
// Pakai: node alat/kemas.mjs ID_PERMINTAAN "file hasil.docx" ["file kedua.pdf" ...]
// Cek:   node alat/kemas.mjs --buka alamat.bin KUNCI keluaran
import { createCipheriv, createDecipheriv, randomBytes } from 'node:crypto'; import fs from 'node:fs'; import path from 'node:path'; import { fileURLToPath } from 'node:url';
const AKAR = path.join(path.dirname(fileURLToPath(import.meta.url)), '..'); const [a, ...B] = process.argv.slice(2);
const TIPE = { docx: 'application/vnd.openxmlformats-officedocument.wordprocessingml.document', xlsx: 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet', pptx: 'application/vnd.openxmlformats-officedocument.presentationml.presentation', pdf: 'application/pdf', png: 'image/png', jpg: 'image/jpeg', jpeg: 'image/jpeg', webp: 'image/webp', svg: 'image/svg+xml', mp4: 'video/mp4', mp3: 'audio/mpeg', wav: 'audio/wav', zip: 'application/zip', txt: 'text/plain', csv: 'text/csv', glb: 'model/gltf-binary', apk: 'application/vnd.android.package-archive' };
if (a === '--buka') { const d = fs.readFileSync(path.join(AKAR, B[0])), k = createDecipheriv('aes-256-gcm', Buffer.from(B[1], 'hex'), d.subarray(0, 12)); k.setAuthTag(d.subarray(-16)); fs.writeFileSync(B[2], Buffer.concat([k.update(d.subarray(12, -16)), k.final()])); console.log('LULUS: file terbuka'); process.exit(0); }
if (!/^\d+$/.test(a || '') || !B.length) { console.error('Pakai: node alat/kemas.mjs ID_PERMINTAAN file [file ...]'); process.exit(1); }
for (const f of B) {
  const isi = fs.readFileSync(f), nama = path.basename(f), e = path.extname(f).slice(1).toLowerCase(); if (!TIPE[e]) { console.error(`PERBAIKI: jenis file .${e} belum dikenal`); process.exit(1); } if (isi.length > 45e6) { console.error(`PERBAIKI: ${nama} lebih dari 45 MB. Kecilkan dulu.`); process.exit(1); }
  const iv = randomBytes(12), kunci = randomBytes(32), k = createCipheriv('aes-256-gcm', kunci, iv), x = Buffer.concat([iv, k.update(isi), k.final(), k.getAuthTag()]), alamat = `hasil/${a}/${randomBytes(12).toString('hex')}.bin`;
  fs.mkdirSync(path.join(AKAR, 'hasil', a), { recursive: true }); fs.writeFileSync(path.join(AKAR, alamat), x); console.log(`select private.rq_hasil(${a}, '${nama.replace(/'/g, "''")}', '${TIPE[e]}', ${isi.length}, '${alamat}', '${kunci.toString('hex')}');`);
}
