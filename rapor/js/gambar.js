/* gambar.js: bentuk halaman sampul, identitas sekolah, identitas peserta didik, dan mutasi (F4, 215 x 330 mm).
   Dipindahkan apa adanya dari aplikasi Cetak Sampul (folder sampul) supaya hasil cetaknya sama.
   Dipakai oleh sampul.js lewat window.SPG. */
(function () {
'use strict';

/* ================= util ================= */
function norm(s) { return String(s == null ? '' : s).toLowerCase().replace(/[^a-z0-9]/g, ''); }
function clean(v) {
  if (v == null) return '';
  if (typeof v === 'number') return String(v);
  return String(v).replace(/\s+/g, ' ').trim();
}
function tick() { return new Promise(function (r) { setTimeout(r, 0); }); }
function slug(s) { return String(s || '').normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/[^A-Za-z0-9]+/g, '-').replace(/^-+|-+$/g, '').slice(0, 40) || 'siswa'; }

/* ================= data schema ================= */
var MONTHS = ['Januari', 'Februari', 'Maret', 'April', 'Mei', 'Juni', 'Juli', 'Agustus', 'September', 'Oktober', 'November', 'Desember'];
var AGAMA = ['Islam', 'Kristen', 'Katolik', 'Hindu', 'Buddha', 'Konghucu', 'Kepercayaan'];
var GROUPS = { siswa: 'Peserta didik', ortu: 'Orang tua', wali: 'Wali peserta didik', mutasi: 'Mutasi (opsional)' };

var FIELDS = [
  { k: 'nama', x: 'Nama Peserta Didik', l: 'Nama peserta didik', g: 'siswa', span: 2, a: ['nama', 'namasiswa', 'namalengkap'] },
  { k: 'nis', x: 'NIS', l: 'NIS', g: 'siswa', a: ['nomorinduksiswa', 'noinduk'] },
  { k: 'nisn', x: 'NISN', l: 'NISN', g: 'siswa' },
  { k: 'tempat_lahir', x: 'Tempat Lahir', l: 'Tempat lahir', g: 'siswa', a: ['tempat'] },
  { k: 'tanggal_lahir', x: 'Tanggal Lahir', l: 'Tanggal lahir', g: 'siswa', ph: '12 Mei 2015', a: ['tgllahir', 'tanggal'] },
  { k: 'jk', x: 'Jenis Kelamin', l: 'Jenis kelamin', g: 'siswa', opts: ['Laki-laki', 'Perempuan'], a: ['jk', 'lp', 'kelamin'] },
  { k: 'agama', x: 'Agama', l: 'Agama', g: 'siswa', opts: AGAMA },
  { k: 'pendidikan', x: 'Pendidikan Sebelumnya', l: 'Pendidikan sebelumnya', g: 'siswa', ph: 'TK, PAUD, atau sekolah asal', a: ['sekolahasal', 'pendidikan'] },
  { k: 'alamat', x: 'Alamat Peserta Didik', l: 'Alamat peserta didik', g: 'siswa', span: 2, a: ['alamatsiswa', 'alamat'] },
  { k: 'ayah', x: 'Nama Ayah', l: 'Nama ayah', g: 'ortu', a: ['ayah'] },
  { k: 'ibu', x: 'Nama Ibu', l: 'Nama ibu', g: 'ortu', a: ['ibu'] },
  { k: 'kerja_ayah', x: 'Pekerjaan Ayah', l: 'Pekerjaan ayah', g: 'ortu' },
  { k: 'kerja_ibu', x: 'Pekerjaan Ibu', l: 'Pekerjaan ibu', g: 'ortu' },
  { k: 'ortu_jalan', x: 'Alamat Orang Tua - Jalan', l: 'Alamat orang tua: jalan', g: 'ortu', span: 2, a: ['jalan', 'alamatortujalan', 'alamatorangtua'] },
  { k: 'ortu_kel', x: 'Alamat Orang Tua - Kelurahan/Desa', l: 'Kelurahan / desa', g: 'ortu', a: ['kelurahandesa', 'kelurahan', 'desa', 'alamatortukelurahandesa'] },
  { k: 'ortu_kec', x: 'Alamat Orang Tua - Kecamatan', l: 'Kecamatan', g: 'ortu', a: ['kecamatan', 'alamatortukecamatan'] },
  { k: 'ortu_kab', x: 'Alamat Orang Tua - Kabupaten/Kota', l: 'Kabupaten / kota', g: 'ortu', a: ['kabupatenkota', 'kabupaten', 'kota', 'alamatortukabupatenkota'] },
  { k: 'ortu_prov', x: 'Alamat Orang Tua - Provinsi', l: 'Provinsi', g: 'ortu', a: ['provinsi', 'alamatortuprovinsi'] },
  { k: 'wali_nama', x: 'Nama Wali', l: 'Nama wali', g: 'wali', a: ['wali'] },
  { k: 'wali_kerja', x: 'Pekerjaan Wali', l: 'Pekerjaan wali', g: 'wali' },
  { k: 'wali_alamat', x: 'Alamat Wali', l: 'Alamat wali', g: 'wali', span: 2 },
  { k: 'mut_tanggal', x: 'Mutasi - Tanggal Pindah', l: 'Tanggal pindah', g: 'mutasi', ph: '12 Mei 2026', a: ['tanggalpindah'] },
  { k: 'mut_kelas', x: 'Mutasi - Kelas yang Ditinggalkan', l: 'Kelas yang ditinggalkan', g: 'mutasi', ph: 'IV (Empat)', a: ['kelasyangditinggalkan'] },
  { k: 'mut_alasan', x: 'Mutasi - Alasan Pindah', l: 'Alasan pindah', g: 'mutasi', span: 2, a: ['alasanpindah', 'alasan'] }
];
var ALIAS = new Map();
FIELDS.forEach(function (f) {
  [f.x, f.l].concat(f.a || []).forEach(function (a) { var n = norm(a); if (!ALIAS.has(n)) ALIAS.set(n, f.k); });
});

var SCHOOL_FIELDS = [
  { k: 'nama', l: 'Nama sekolah', span: 2 },
  { k: 'npsn', l: 'NPSN' },
  { k: 'kodepos', l: 'Kode pos' },
  { k: 'alamat', l: 'Alamat sekolah', span: 2 },
  { k: 'desa', l: 'Desa / kelurahan' },
  { k: 'kecamatan', l: 'Kecamatan' },
  { k: 'kabupaten', l: 'Kabupaten / kota' },
  { k: 'provinsi', l: 'Provinsi' },
  { k: 'website', l: 'Website' },
  { k: 'email', l: 'E-mail' }
];
var SIGN_FIELDS = [
  { k: 'kepsek', l: 'Nama kepala sekolah', span: 2 },
  { k: 'nip', l: 'NIP (opsional)', span: 2 },
  { k: 'kota', l: 'Kota penandatanganan' },
  { k: 'tanggal', l: 'Tanggal rapor', type: 'date' }
];
var TEXT_FIELDS = [
  { k: 'kemen1', l: 'Teks bawah sampul, baris 1', span: 2 },
  { k: 'kemen2', l: 'Teks bawah sampul, baris 2', span: 2 },
  { k: 'font', l: 'Jenis huruf', span: 2, opts: [['helvetica', 'Arial (tanpa serif)'], ['times', 'Times New Roman (serif)']] }
];

/* ================= format helpers ================= */
function fmtDate(y, m, d) { return d + ' ' + MONTHS[m - 1] + ' ' + y; }
function parseDate(v) {
  if (v == null || v === '') return '';
  if (v instanceof Date && !isNaN(v)) return fmtDate(v.getUTCFullYear(), v.getUTCMonth() + 1, v.getUTCDate());
  if (typeof v === 'number') {
    if (v > 59 && v < 90000) { var dt = new Date(Math.floor(v - 25569) * 86400000); return fmtDate(dt.getUTCFullYear(), dt.getUTCMonth() + 1, dt.getUTCDate()); }
    return String(v);
  }
  var s = clean(v), m;
  if ((m = s.match(/^(\d{1,2})[\/\-.](\d{1,2})[\/\-.](\d{4})$/))) { if (+m[2] >= 1 && +m[2] <= 12 && +m[1] >= 1 && +m[1] <= 31) return fmtDate(+m[3], +m[2], +m[1]); }
  if ((m = s.match(/^(\d{4})[\/\-.](\d{1,2})[\/\-.](\d{1,2})/))) { if (+m[2] >= 1 && +m[2] <= 12 && +m[3] >= 1 && +m[3] <= 31) return fmtDate(+m[1], +m[2], +m[3]); }
  return s;
}
function fmtJK(v) {
  var s = clean(v), l = s.toLowerCase();
  if (['l', 'laki', 'laki-laki', 'laki laki', 'lakilaki', 'pria'].indexOf(l) >= 0) return 'Laki-laki';
  if (['p', 'perempuan', 'wanita'].indexOf(l) >= 0) return 'Perempuan';
  return s;
}
function nisLine(st) { return st.nis && st.nisn ? st.nis + ' / ' + st.nisn : (st.nis || st.nisn || ''); }
function ttl(st) { return st.tempat_lahir && st.tanggal_lahir ? st.tempat_lahir + ', ' + st.tanggal_lahir : (st.tempat_lahir || st.tanggal_lahir || ''); }
function signDate(s) {
  var d = new Date();
  if (s.tanggal) { var m = String(s.tanggal).match(/^(\d{4})-(\d{2})-(\d{2})$/); if (m) return fmtDate(+m[1], +m[2], +m[3]); }
  return fmtDate(d.getFullYear(), d.getMonth() + 1, d.getDate());
}
function signLine(s) { var d = signDate(s); return s.kota ? s.kota + ', ' + d : d; }

/* ================= drawing backends (satuan: mm) ================= */
var SANS = 'Arial, "Liberation Sans", Helvetica, sans-serif';
var SERIF = '"Times New Roman", "Liberation Serif", Times, serif';
var PT = 0.352778;
function safe(s) {
  return String(s == null ? '' : s)
    .replace(/[‘’‛]/g, "'").replace(/[“”]/g, '"')
    .replace(/[–—−]/g, '-').replace(/…/g, '...').replace(/[   ]/g, ' ')
    .replace(/[^ -~¡-ÿ]/g, '?');
}
var PW = 215, PH = 330; // ukuran halaman F4 (mm)
function CanvasG(cv, family) {
  this.cv = cv; this.x = cv.getContext('2d'); this.k = cv.width / PW;
  this.fam = family === 'times' ? SERIF : SANS; this.size = 12; this.style = 'normal';
}
CanvasG.prototype.clear = function () { this.x.fillStyle = '#fff'; this.x.fillRect(0, 0, this.cv.width, this.cv.height); };
CanvasG.prototype.setFont = function (style, size) {
  this.style = style; this.size = size;
  this.x.font = (style === 'bold' ? 'bold ' : '') + (size * PT * this.k) + 'px ' + this.fam;
};
CanvasG.prototype.w = function (s) { return this.x.measureText(safe(s)).width / this.k; };
CanvasG.prototype.text = function (s, x, y, o) {
  o = o || {}; var c = o.color || [0, 0, 0];
  this.x.fillStyle = 'rgb(' + c[0] + ',' + c[1] + ',' + c[2] + ')';
  this.x.textAlign = o.align || 'left'; this.x.textBaseline = 'alphabetic';
  this.x.fillText(safe(s), x * this.k, y * this.k);
};
CanvasG.prototype.line = function (x1, y1, x2, y2, o) {
  o = o || {}; var c = o.color || [0, 0, 0], k = this.k, ctx = this.x;
  ctx.save(); ctx.lineWidth = (o.width || 0.3) * k; ctx.strokeStyle = 'rgb(' + c[0] + ',' + c[1] + ',' + c[2] + ')';
  ctx.setLineDash((o.dash || []).map(function (d) { return d * k; }));
  ctx.beginPath(); ctx.moveTo(x1 * k, y1 * k); ctx.lineTo(x2 * k, y2 * k); ctx.stroke(); ctx.restore();
};
CanvasG.prototype.rect = function (x, y, w, h, o) {
  o = o || {}; var c = o.color || [0, 0, 0], k = this.k, ctx = this.x, r = (o.radius || 0) * k;
  x *= k; y *= k; w *= k; h *= k;
  ctx.save(); ctx.lineWidth = (o.width || 0.3) * k; ctx.strokeStyle = 'rgb(' + c[0] + ',' + c[1] + ',' + c[2] + ')';
  ctx.setLineDash((o.dash || []).map(function (d) { return d * k; }));
  ctx.beginPath();
  if (r) { ctx.moveTo(x + r, y); ctx.arcTo(x + w, y, x + w, y + h, r); ctx.arcTo(x + w, y + h, x, y + h, r); ctx.arcTo(x, y + h, x, y, r); ctx.arcTo(x, y, x + w, y, r); ctx.closePath(); }
  else ctx.rect(x, y, w, h);
  ctx.stroke(); ctx.restore();
};
CanvasG.prototype.image = function (e, x, y, w, h) { if (e && e.el) this.x.drawImage(e.el, x * this.k, y * this.k, w * this.k, h * this.k); };

function PdfG(doc, family) { this.d = doc; this.fam = family === 'times' ? 'times' : 'helvetica'; this.size = 12; this.style = 'normal'; }
PdfG.prototype.setFont = function (style, size) { this.style = style; this.size = size; this.d.setFont(this.fam, style); this.d.setFontSize(size); };
PdfG.prototype.w = function (s) { return this.d.getTextWidth(safe(s)); };
PdfG.prototype.text = function (s, x, y, o) {
  o = o || {}; var c = o.color || [0, 0, 0];
  this.d.setTextColor(c[0], c[1], c[2]);
  this.d.text(safe(s), x, y, { align: o.align || 'left', baseline: 'alphabetic' });
};
PdfG.prototype.line = function (x1, y1, x2, y2, o) {
  o = o || {}; var c = o.color || [0, 0, 0], d = this.d;
  d.setDrawColor(c[0], c[1], c[2]); d.setLineWidth(o.width || 0.3); d.setLineDashPattern(o.dash || [], 0);
  d.line(x1, y1, x2, y2); d.setLineDashPattern([], 0);
};
PdfG.prototype.rect = function (x, y, w, h, o) {
  o = o || {}; var c = o.color || [0, 0, 0], d = this.d;
  d.setDrawColor(c[0], c[1], c[2]); d.setLineWidth(o.width || 0.3); d.setLineDashPattern(o.dash || [], 0);
  if (o.radius) d.roundedRect(x, y, w, h, o.radius, o.radius, 'S'); else d.rect(x, y, w, h, 'S');
  d.setLineDashPattern([], 0);
};
PdfG.prototype.image = function (e, x, y, w, h) { if (e) this.d.addImage(e.data, 'PNG', x, y, w, h, e.alias, 'FAST'); };

/* ================= page drawing ================= */
function wrap(g, str, maxW) {
  str = safe(str);
  if (!str) return [''];
  var words = str.split(' '), lines = [], cur = '';
  words.forEach(function (w) {
    var t = cur ? cur + ' ' + w : w;
    if (g.w(t) <= maxW) { cur = t; return; }
    if (cur) lines.push(cur);
    cur = '';
    if (g.w(w) > maxW) {
      var part = '';
      for (var i = 0; i < w.length; i++) {
        if (g.w(part + w[i]) > maxW && part) { lines.push(part); part = ''; }
        part += w[i];
      }
      cur = part;
    } else cur = w;
  });
  if (cur) lines.push(cur);
  return lines.length ? lines : [''];
}
function fitSize(g, str, maxW, start, min, style) {
  var s = start; g.setFont(style, s);
  while (g.w(str) > maxW && s > min) { s -= 0.5; g.setFont(style, s); }
  return s;
}
function fitLines(g, str, maxW, style, size, minSize) {
  // perkecil huruf sampai minSize; bila masih terlalu lebar, pecah menjadi beberapa baris
  var s = fitSize(g, safe(str), maxW, size, minSize, style);
  return { size: s, lines: g.w(safe(str)) > maxW ? wrap(g, str, maxW) : [safe(str)] };
}
function placeImage(g, e, bx, by, bw, bh, labels) {
  if (!e) {
    g.rect(bx, by, bw, bh, { dash: [1.2, 1.2], color: [165, 165, 165], width: 0.25 });
    g.setFont('normal', 8);
    labels.forEach(function (t, i) { g.text(t, bx + bw / 2, by + bh / 2 + (i - (labels.length - 1) / 2) * 3.6 + 1, { align: 'center', color: [140, 140, 140] }); });
    return;
  }
  var r = Math.min(bw / e.w, bh / e.h), w = e.w * r, h = e.h * r;
  g.image(e, bx + (bw - w) / 2, by + (bh - h) / 2, w, h);
}
function bigBox(g, cx, y, w, h, text) {
  g.rect(cx - w / 2, y, w, h, { width: 0.5, radius: 2.2 });
  text = clean(text); if (!text) return;
  var maxW = w - 12;
  var size = fitSize(g, safe(text), maxW, 19, 11, 'bold');
  var lines = [safe(text)];
  if (g.w(lines[0]) > maxW) { lines = wrap(g, text, maxW); }
  var lh = size * PT * 1.2, cap = size * PT * 0.72;
  var total = (lines.length - 1) * lh + cap;
  var base = y + (h - total) / 2 + cap;
  lines.forEach(function (ln, i) { g.text(ln, cx, base + i * lh, { align: 'center' }); });
}

var DOT = { dash: [0.5, 0.9], color: [110, 110, 110], width: 0.2 };

function drawCover(c) {
  var g = c.g, s = c.school, st = c.st, cx = PW / 2;
  placeImage(g, c.imgs.twh, cx - 23, 22, 46, 46, ['Logo Tut Wuri', 'Handayani']);
  g.setFont('bold', 36); g.text('RAPOR', cx, 98, { align: 'center' });
  g.setFont('bold', 23);
  g.text('PESERTA DIDIK', cx, 112, { align: 'center' });
  g.text('SEKOLAH DASAR', cx, 125.5, { align: 'center' });
  g.text('(SD)', cx, 139, { align: 'center' });
  placeImage(g, c.imgs.sch, cx - 25, 150, 50, 50, ['Logo Sekolah']);
  g.setFont('normal', 13); g.text('Nama Peserta Didik:', cx, 216, { align: 'center' });
  bigBox(g, cx, 220, 160, 18, st.nama);
  g.setFont('normal', 13); g.text('NIS / NISN:', cx, 250, { align: 'center' });
  bigBox(g, cx, 254, 160, 18, nisLine(st));
  var k1 = clean(s.kemen1), k2 = clean(s.kemen2);
  var sz = Math.min(fitSize(g, safe(k1), 180, 13, 9, 'bold'), fitSize(g, safe(k2), 180, 13, 9, 'bold'));
  g.setFont('bold', sz);
  g.text(k1, cx, 300, { align: 'center' });
  g.text(k2, cx, 300 + sz * PT * 1.35, { align: 'center' });
}

function layoutRows(g, rows, H, lh, size, maxW) {
  g.setFont('normal', size);
  return rows.map(function (r) {
    if (r.value === undefined) return H;
    var n = wrap(g, r.value, maxW).length;
    return H + (n - 1) * lh;
  });
}
function drawRows(g, rows, hs, y, G, size, lh) {
  rows.forEach(function (r, i) {
    var H0 = G.H, H = hs[i], base = y + H0 * 0.68;
    g.setFont(r.head ? 'bold' : 'normal', size);
    if (r.num) g.text(r.num, G.numX, base);
    g.text(r.label, r.sub ? G.subX : G.labelX, base);
    if (r.value !== undefined) {
      g.setFont('normal', size);
      g.text(':', G.colonX, base);
      var lines = wrap(g, r.value, G.right - G.valueX);
      lines.forEach(function (ln, j) { g.text(ln, G.valueX, base + j * lh); });
      g.line(G.valueX, y + H - 1.3, G.right, y + H - 1.3, DOT);
    }
    y += H;
  });
  return y;
}

function drawSekolah(c) {
  var g = c.g, s = c.school, cx = PW / 2;
  g.setFont('bold', 22); g.text('RAPOR', cx, 42, { align: 'center' });
  g.setFont('bold', 17);
  g.text('PESERTA DIDIK', cx, 52, { align: 'center' });
  g.text('SEKOLAH DASAR (SD)', cx, 61.5, { align: 'center' });
  var rows = [
    { label: 'Nama Sekolah', value: s.nama }, { label: 'NPSN', value: s.npsn },
    { label: 'Alamat Sekolah', value: s.alamat }, { label: 'Kode Pos', value: s.kodepos },
    { label: 'Desa / Kelurahan', value: s.desa }, { label: 'Kecamatan', value: s.kecamatan },
    { label: 'Kabupaten / Kota', value: s.kabupaten }, { label: 'Provinsi', value: s.provinsi },
    { label: 'Website', value: s.website }, { label: 'E-mail', value: s.email }
  ];
  rows.forEach(function (r) { r.value = clean(r.value); });
  var G = { H: 14.5, numX: 0, labelX: 25, subX: 25, colonX: 76, valueX: 79, right: 195 };
  var size = 12, lh = size * PT * 1.3;
  var hs = layoutRows(g, rows, G.H, lh, size, G.right - G.valueX);
  drawRows(g, rows, hs, 90, G, size, lh);
}

function drawSiswa(c) {
  var g = c.g, s = c.school, st = c.st, cx = PW / 2;
  g.setFont('bold', 15); g.text('IDENTITAS PESERTA DIDIK', cx, 30, { align: 'center' });
  var R = [
    { num: 'a.', label: 'Nama Peserta Didik', value: st.nama },
    { num: 'b.', label: 'NIS / NISN', value: nisLine(st) },
    { num: 'c.', label: 'Tempat, Tanggal Lahir', value: ttl(st) },
    { num: 'd.', label: 'Jenis Kelamin', value: st.jk },
    { num: 'e.', label: 'Agama', value: st.agama },
    { num: 'f.', label: 'Pendidikan Sebelumnya', value: st.pendidikan },
    { num: 'g.', label: 'Alamat Peserta Didik', value: st.alamat },
    { num: 'h.', label: 'Nama Orang Tua', head: true },
    { sub: 1, label: 'Ayah', value: st.ayah }, { sub: 1, label: 'Ibu', value: st.ibu },
    { num: 'i.', label: 'Pekerjaan Orang Tua', head: true },
    { sub: 1, label: 'Ayah', value: st.kerja_ayah }, { sub: 1, label: 'Ibu', value: st.kerja_ibu },
    { num: 'j.', label: 'Alamat Orang Tua', head: true },
    { sub: 1, label: 'Jalan', value: st.ortu_jalan }, { sub: 1, label: 'Kelurahan / Desa', value: st.ortu_kel },
    { sub: 1, label: 'Kecamatan', value: st.ortu_kec }, { sub: 1, label: 'Kabupaten / Kota', value: st.ortu_kab },
    { sub: 1, label: 'Provinsi', value: st.ortu_prov },
    { num: 'k.', label: 'Wali Peserta Didik', head: true },
    { sub: 1, label: 'Nama', value: st.wali_nama }, { sub: 1, label: 'Pekerjaan', value: st.wali_kerja },
    { sub: 1, label: 'Alamat', value: st.wali_alamat }
  ];
  R.forEach(function (r) { if (r.value !== undefined) r.value = clean(r.value); });
  var size = 11, lh = size * PT * 1.3, top = 40, limit = 262;
  var G = { H: 9.5, numX: 24, labelX: 31, subX: 38, colonX: 83, valueX: 86, right: 195 };
  var hs = layoutRows(g, R, G.H, lh, size, G.right - G.valueX);
  var total = hs.reduce(function (a, b) { return a + b; }, 0);
  if (top + total > limit) {
    var extra = total - R.length * G.H;
    G.H = Math.max(6.2, (limit - top - extra) / R.length);
    hs = layoutRows(g, R, G.H, lh, size, G.right - G.valueX);
    total = hs.reduce(function (a, b) { return a + b; }, 0);
  }
  var yEnd = drawRows(g, R, hs, top, G, size, lh);

  var by = Math.max(yEnd + 6, 266);
  if (by + 42 > 318) by = 318 - 42;
  // foto 3x4: di tengah halaman, tepat di kiri tanda tangan, supaya satu stempel bisa mengenai foto dan tanda tangan sekaligus
  var px = 90, sx = 158;
  g.rect(px, by, 30, 40, { width: 0.35 });
  g.setFont('normal', 9);
  g.text('Foto', px + 15, by + 19, { align: 'center', color: [150, 150, 150] });
  g.text('3 x 4', px + 15, by + 23.5, { align: 'center', color: [150, 150, 150] });
  // tanda tangan (lebar teks dibatasi 70 mm agar tidak menabrak foto atau tepi kanan; teks yang lebih panjang turun ke baris berikutnya)
  var sl = fitLines(g, signLine(s), 70, 'normal', 11, 8);
  g.setFont('normal', sl.size);
  sl.lines.forEach(function (ln, i) { g.text(ln, sx, by + 4 + i * 4.6, { align: 'center' }); });
  g.setFont('normal', 11);
  g.text('Kepala Sekolah,', sx, by + 10 + (sl.lines.length - 1) * 4.6, { align: 'center' });
  var nm = clean(s.kepsek);
  if (nm) {
    var nl = fitLines(g, nm, 70, 'bold', 11, 9), lhN = nl.size * PT * 1.25;
    g.setFont('bold', nl.size);
    nl.lines.forEach(function (ln, i) {
      var yy = by + 37 - (nl.lines.length - 1 - i) * lhN, wN = g.w(ln);
      g.text(ln, sx, yy, { align: 'center' });
      g.line(sx - wN / 2, yy + 0.8, sx + wN / 2, yy + 0.8, { width: 0.3 });
    });
  } else {
    g.line(sx - 30, by + 37.5, sx + 30, by + 37.5, DOT);
  }
  var nip = clean(s.nip);
  if (nip) {
    var pl = fitLines(g, 'NIP. ' + nip, 70, 'normal', 10.5, 8.5);
    g.setFont('normal', pl.size);
    pl.lines.forEach(function (ln, i) { g.text(ln, sx, by + 42.5 + i * 4.4, { align: 'center' }); });
  }
}

function drawMutasi(c) {
  var g = c.g, st = c.st, cx = PW / 2, x0 = 20;
  g.setFont('bold', 16); g.text('KETERANGAN PINDAH SEKOLAH', cx, 36, { align: 'center' });
  // nama peserta didik
  g.setFont('normal', 12); g.text('Nama Peserta Didik', x0, 56);
  g.text(':', 66, 56);
  g.setFont('bold', 12); g.text(clean(st.nama), 69, 56);
  g.line(69, 57.6, 195, 57.6, DOT);

  var cols = [29, 31, 46, 69], hdr = ['Tanggal', 'Kelas yang Ditinggalkan', 'Alasan', 'Tanda Tangan Kepala Sekolah, Stempel Sekolah, dan Tanda Tangan Orang Tua'];
  var y0 = 68, hH = 24, rH = 42, rows = 5, W = cols.reduce(function (a, b) { return a + b; }, 0);
  // garis
  g.rect(x0, y0, W, hH + rows * rH, { width: 0.5 });
  g.line(x0, y0 + hH, x0 + W, y0 + hH, { width: 0.5 });
  for (var r = 1; r < rows; r++) g.line(x0, y0 + hH + r * rH, x0 + W, y0 + hH + r * rH, { width: 0.3 });
  var cx2 = x0;
  for (var i = 0; i < cols.length; i++) {
    if (i > 0) g.line(cx2, y0, cx2, y0 + hH + rows * rH, { width: 0.4 });
    g.setFont('bold', 10);
    var lines = wrap(g, hdr[i], cols[i] - 5), lh = 4.7;
    var startBase = y0 + (hH - lines.length * lh) / 2 + lh * 0.78;
    lines.forEach(function (ln, j) { g.text(ln, cx2 + cols[i] / 2, startBase + j * lh, { align: 'center' }); });
    cx2 += cols[i];
  }
  // baris pertama bila ada data mutasi
  var vals = [clean(st.mut_tanggal), clean(st.mut_kelas), clean(st.mut_alasan)];
  if (vals.some(Boolean)) {
    var xx = x0;
    g.setFont('normal', 10.5);
    for (var j = 0; j < 3; j++) {
      var ls = wrap(g, vals[j], cols[j] - 5);
      ls.slice(0, 6).forEach(function (ln, q) { g.text(ln, xx + 2.5, y0 + hH + 6.5 + q * 4.9); });
      xx += cols[j];
    }
  }
}

var DOCS = [
  { id: 'cover', name: 'Sampul', note: 'Logo, nama, NIS / NISN', draw: drawCover },
  { id: 'sekolah', name: 'Identitas Sekolah', note: 'NPSN, alamat, website, e-mail', draw: drawSekolah },
  { id: 'siswa', name: 'Identitas Peserta Didik', note: 'Data diri, orang tua, wali, foto 3x4, tanda tangan', draw: drawSiswa },
  { id: 'mutasi', name: 'Mutasi', note: 'Tabel keterangan pindah sekolah', draw: drawMutasi }
];
/* ================= logo ================= */
var imgReady = new Map();
function loadImg(data) {
  if (!imgReady.has(data)) {
    imgReady.set(data, new Promise(function (res) { var i = new Image(); i.onload = function () { res(i); }; i.onerror = function () { res(null); }; i.src = data; }));
  }
  return imgReady.get(data);
}
function getImages(s) {
  function one(logo, alias) {
    if (!logo || !logo.data) return Promise.resolve(null);
    return loadImg(logo.data).then(function (im) { return im ? { data: logo.data, w: logo.w, h: logo.h, alias: alias, el: im } : null; });
  }
  return Promise.all([one(s.logoTWH, 'logo-twh'), one(s.logoSekolah, 'logo-sekolah')]).then(function (r) { return { twh: r[0], sch: r[1] }; });
}
function processLogo(file) {
  return new Promise(function (resolve, reject) {
    var url = URL.createObjectURL(file), im = new Image();
    im.onload = function () {
      var w = im.naturalWidth || 400, h = im.naturalHeight || 400, m = 600, r = Math.min(1, m / Math.max(w, h));
      var cw = Math.max(1, Math.round(w * r)), ch = Math.max(1, Math.round(h * r));
      var cv = document.createElement('canvas'); cv.width = cw; cv.height = ch;
      cv.getContext('2d').drawImage(im, 0, 0, cw, ch);
      URL.revokeObjectURL(url);
      resolve({ data: cv.toDataURL('image/png'), w: cw, h: ch });
    };
    im.onerror = function () { URL.revokeObjectURL(url); reject(new Error('Gambar tidak bisa dibaca.')); };
    im.src = url;
  });
}
/* ================= impor excel ================= */
function parseRows(rows) {
  var hi = -1, map = null, i;
  for (i = 0; i < Math.min(rows.length, 15); i++) {
    var m = {};
    rows[i].forEach(function (cell, j) { var key = ALIAS.get(norm(cell)); if (key && !(key in m)) m[key] = j; });
    if (m.nama !== undefined) { hi = i; map = m; break; }
  }
  if (hi < 0) return { error: 'Kolom "Nama Peserta Didik" tidak ditemukan di 15 baris pertama. Pakai template dari tombol Unduh template dan jangan ubah judul kolomnya.' };
  var out = [], skipped = 0, examples = 0;
  for (i = hi + 1; i < rows.length; i++) {
    var r = rows[i], s = {}, any = false;
    FIELDS.forEach(function (f) {
      var j = map[f.k], v = j === undefined ? '' : r[j];
      if (f.k === 'tanggal_lahir' || f.k === 'mut_tanggal') v = parseDate(v);
      else if (f.k === 'jk') v = fmtJK(v);
      else v = clean(v);
      s[f.k] = v; if (v) any = true;
    });
    if (!any) continue;
    if (!s.nama) { skipped++; continue; }
    if (/^\(?contoh\)?\s*[-:–]/i.test(s.nama)) { examples++; continue; }
    out.push(s);
  }
  var missing = FIELDS.filter(function (f) { return f.g !== 'mutasi' && map[f.k] === undefined; }).map(function (f) { return f.x; });
  return { students: out, skipped: skipped, examples: examples, missing: missing };
}

window.SPG = { FIELDS: FIELDS, GROUPS: GROUPS, SCHOOL_FIELDS: SCHOOL_FIELDS, SIGN_FIELDS: SIGN_FIELDS, TEXT_FIELDS: TEXT_FIELDS, DOCS: DOCS,
  PW: PW, PH: PH, CanvasG: CanvasG, PdfG: PdfG, getImages: getImages, processLogo: processLogo, parseRows: parseRows, parseDate: parseDate, fmtJK: fmtJK,
  norm: norm, clean: clean, tick: tick, slug: slug, nisLine: nisLine, ttl: ttl };
})();
