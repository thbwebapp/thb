-- Request Guru 1.1.0 - jalankan dengan apply_migration setelah inti keamanan (thb_inti.sql) terpasang. Aman diulang.
select private.thb_pasang('rq_', 'Request Guru');
select private.thb_tabel('rq_', $spek${"nama": "permintaan", "urut": "dibuat", "kolom": [{"nama": "judul", "wajib": true, "maks": 120}, {"nama": "guru", "judul": "Nama guru", "maks": 120}, {"nama": "jenis", "jenis": "pilihan", "isi": ["Dokumen / soal / LKPD", "Presentasi", "Excel", "Gambar / poster", "Video / audio", "Aplikasi / game", "Perubahan aplikasi", "Lainnya"], "wajib": true, "saring": true}, {"nama": "kelas", "maks": 40}, {"nama": "mapel", "judul": "Mata pelajaran", "maks": 60}, {"nama": "uraian", "judul": "Penjelasan", "jenis": "paragraf", "maks": 4000, "wajib": true, "sembunyi": true}, {"nama": "tenggat", "judul": "Dibutuhkan tanggal", "jenis": "tanggal"}, {"nama": "status", "jenis": "pilihan", "isi": ["Menunggu", "Dikerjakan", "Perlu jawaban", "Menunggu izin", "Selesai", "Tidak bisa dibuat", "Dibatalkan"], "bawaan": "Menunggu", "wajib": true, "saring": true}, {"nama": "dahulukan", "jenis": "ya_tidak", "bawaan": false}, {"nama": "aplikasi", "judul": "Folder aplikasi", "maks": 41, "bantuan": "Diisi otomatis bila hasilnya berupa aplikasi di portal."}], "hak": {"admin": "lihat tambah ubah hapus"}}$spek$::jsonb);
-- khusus.sql - alur Request Guru: guru mengirim permintaan, Claude (tugas terjadwal) mengambil dan mengisi hasilnya.
-- Fungsi public.* dipanggil dari web (selalu memeriksa sesi). Fungsi private.* hanya untuk pemilik basis data (dipanggil Claude lewat execute_sql).
alter table public.rq_permintaan add column if not exists antre timestamptz not null default now();
alter table public.rq_permintaan add column if not exists mulai timestamptz;
alter table public.rq_permintaan add column if not exists selesai timestamptz;
alter table public.rq_permintaan add column if not exists percobaan int not null default 0;
alter table public.rq_permintaan add column if not exists izin_oleh text;
create index if not exists rq_permintaan_status on public.rq_permintaan (status, antre);
create index if not exists rq_permintaan_oleh on public.rq_permintaan (oleh);

create table if not exists public.rq_pesan (
  id bigint generated always as identity primary key, permintaan_id bigint not null references public.rq_permintaan(id) on delete cascade,
  dari text not null check (dari in ('guru', 'admin', 'claude')), nama text, teks text not null check (char_length(teks) between 1 and 4000), waktu timestamptz not null default clock_timestamp());
create index if not exists rq_pesan_induk on public.rq_pesan (permintaan_id);
-- lampiran guru disimpan di kolom isi. Hasil disimpan di GitHub dalam keadaan terkunci (AES-256-GCM); kuncinya hanya ada di sini.
create table if not exists public.rq_berkas (
  id bigint generated always as identity primary key, permintaan_id bigint references public.rq_permintaan(id) on delete cascade, arah text not null check (arah in ('lampiran', 'hasil')),
  nama text not null check (char_length(nama) between 1 and 120), tipe text, ukuran int not null default 0, isi bytea, alamat text, kunci text, oleh bigint, dibuat timestamptz not null default clock_timestamp());
create index if not exists rq_berkas_induk on public.rq_berkas (permintaan_id);
create table if not exists public.rq_kerja (
  id bigint generated always as identity primary key, permintaan_id bigint references public.rq_permintaan(id) on delete set null, hari date not null,
  mulai timestamptz not null default clock_timestamp(), akhir timestamptz, hitung boolean not null default true, hasil text);
create index if not exists rq_kerja_hari on public.rq_kerja (hari);
create index if not exists rq_kerja_induk on public.rq_kerja (permintaan_id);
alter table public.rq_pesan enable row level security;
alter table public.rq_berkas enable row level security;
alter table public.rq_kerja enable row level security;
revoke all on public.rq_pesan, public.rq_berkas, public.rq_kerja from public, anon, authenticated;

-- ============================================================ jatah harian menurut pemakaian mingguan Claude
-- di bawah 50% = 3, 50-70% = 2, di atas 70% = 1. Angka lebih tua dari 3 hari (atau belum diisi) dianggap tidak diketahui = 1.
create or replace function private.rq_jatah() returns json language plpgsql stable set search_path = '' as $f$
declare l jsonb; p numeric; w timestamptz; segar boolean; j int; t int;
begin
  select g.lain into l from public.rq_pengaturan g where g.id = 1;
  p := (l->>'pemakaian')::numeric; w := (l->>'pemakaian_waktu')::timestamptz; segar := coalesce(p is not null and w > now() - interval '3 days', false);
  j := case when not segar then 1 when p < 50 then 3 when p <= 70 then 2 else 1 end;
  select count(*) into t from public.rq_kerja k where k.hari = (now() at time zone 'Asia/Jakarta')::date and k.hitung;
  return json_build_object('jatah', j, 'terpakai', t, 'sisa', greatest(j - t, 0), 'pemakaian', p, 'pemakaian_waktu', w, 'segar', segar, 'jeda', coalesce((l->>'jeda')::boolean, false), 'terakhir_cek', l->>'terakhir_cek');
end $f$;

-- ============================================================ fungsi untuk web
create or replace function public.rq_lampir(p_token text, p_nama text, p_tipe text, p_isi text) returns json language plpgsql security definer set search_path = '' as $f$
declare a public.rq_akun := private.rq_sesi(p_token, array['admin','guru']); b bytea; n bigint; nm text := left(regexp_replace(trim(coalesce(p_nama, '')), '[^A-Za-z0-9 ._()-]', '_', 'g'), 120);
begin
  if nm !~* '\.(jpg|jpeg|png|webp|pdf|docx|xlsx|pptx|txt|csv)$' then return json_build_object('ok', false, 'pesan', 'Lampiran harus foto, PDF, Word, Excel, PowerPoint, atau teks.'); end if;
  if char_length(coalesce(p_isi, '')) > 2100000 then return json_build_object('ok', false, 'pesan', 'Ukuran lampiran maksimal 1,5 MB per file.'); end if;
  begin b := decode(p_isi, 'base64'); exception when others then return json_build_object('ok', false, 'pesan', 'File tidak terbaca.'); end;
  if coalesce(octet_length(b), 0) = 0 then return json_build_object('ok', false, 'pesan', 'File kosong.'); end if;
  delete from public.rq_berkas where arah = 'lampiran' and permintaan_id is null and dibuat < now() - interval '1 day';
  if (select count(*) from public.rq_berkas where arah = 'lampiran' and permintaan_id is null and oleh = a.id) >= 12 then return json_build_object('ok', false, 'pesan', 'Terlalu banyak lampiran yang belum dikirim. Coba lagi besok.'); end if;
  insert into public.rq_berkas(arah, nama, tipe, ukuran, isi, oleh) values ('lampiran', nm, left(p_tipe, 100), octet_length(b), b, a.id) returning id into n;
  return json_build_object('ok', true, 'id', n);
end $f$;

create or replace function public.rq_minta(p_token text, p_isi jsonb) returns json language plpgsql security definer set search_path = '' as $f$
declare a public.rq_akun := private.rq_sesi(p_token, array['admin','guru']); r public.rq_permintaan; st text; lp bigint[];
begin
  if a.peran = 'guru' and (select count(*) from public.rq_permintaan where oleh = a.id and status in ('Menunggu','Dikerjakan','Perlu jawaban','Menunggu izin')) >= 5 then return json_build_object('ok', false, 'pesan', 'Masih ada 5 permintaan Anda yang belum selesai. Tunggu atau batalkan salah satunya dulu.'); end if;
  select coalesce(array_agg(v::bigint), '{}') into lp from jsonb_array_elements_text(case when jsonb_typeof(p_isi->'lampiran') = 'array' then p_isi->'lampiran' else '[]' end) v;
  if cardinality(lp) > 3 then return json_build_object('ok', false, 'pesan', 'Lampiran maksimal 3 file.'); end if;
  st := case when p_isi->>'jenis' = 'Perubahan aplikasi' and a.peran = 'guru' then 'Menunggu izin' else 'Menunggu' end;
  insert into public.rq_permintaan(judul, guru, jenis, kelas, mapel, uraian, tenggat, status, dahulukan, oleh, izin_oleh)
    values (trim(coalesce(p_isi->>'judul', '')), a.nama, p_isi->>'jenis', nullif(trim(p_isi->>'kelas'), ''), nullif(trim(p_isi->>'mapel'), ''), trim(coalesce(p_isi->>'uraian', '')), nullif(p_isi->>'tenggat', '')::date, st, false, a.id, case when a.peran = 'admin' then a.nama end) returning * into r;
  update public.rq_berkas set permintaan_id = r.id where id = any (lp) and arah = 'lampiran' and permintaan_id is null and oleh = a.id;
  perform private.rq_catat(a, 'permintaan_dikirim', r.id::text, jsonb_build_object('judul', r.judul, 'jenis', r.jenis));
  return json_build_object('ok', true, 'id', r.id, 'status', r.status);
exception when check_violation or not_null_violation then return json_build_object('ok', false, 'pesan', 'Isi judul, jenis, dan penjelasannya dulu.');
  when invalid_text_representation or invalid_datetime_format or datetime_field_overflow then return json_build_object('ok', false, 'pesan', 'Format tanggal salah.');
end $f$;

create or replace function public.rq_daftar(p_token text, p_semua boolean default false, p_status text default null, p_halaman int default 1) returns json language plpgsql security definer set search_path = '' as $f$
declare a public.rq_akun := private.rq_sesi(p_token, array['admin','guru']); n bigint; j json; semua boolean := coalesce(p_semua, false) and a.peran = 'admin';
begin
  select count(*) into n from public.rq_permintaan r where (semua or r.oleh = a.id) and (nullif(p_status, '') is null or r.status = p_status);
  with urutan as (select id, row_number() over (order by coalesce(dahulukan, false) desc, antre, id) no from public.rq_permintaan where status = 'Menunggu'),
  x as (select r.id, r.judul, r.guru, r.jenis, r.kelas, r.mapel, r.uraian, r.tenggat, r.status, r.dahulukan, r.aplikasi, r.dibuat, r.mulai, r.selesai, r.oleh = a.id milik_saya, u.no posisi,
      (select coalesce(json_agg(json_build_object('dari', p.dari, 'nama', p.nama, 'teks', p.teks, 'waktu', p.waktu) order by p.id), '[]') from public.rq_pesan p where p.permintaan_id = r.id) pesan,
      (select coalesce(json_agg(json_build_object('id', b.id, 'arah', b.arah, 'nama', b.nama, 'ukuran', b.ukuran, 'dibuat', b.dibuat, 'ada', b.isi is not null or b.alamat is not null) order by b.id desc), '[]') from public.rq_berkas b where b.permintaan_id = r.id) berkas
    from public.rq_permintaan r left join urutan u on u.id = r.id where (semua or r.oleh = a.id) and (nullif(p_status, '') is null or r.status = p_status)
    order by case r.status when 'Perlu jawaban' then 0 when 'Menunggu izin' then 1 when 'Dikerjakan' then 2 when 'Menunggu' then 3 else 4 end, case when r.status = 'Menunggu' then u.no end, coalesce(r.selesai, r.dibuat) desc
    limit 20 offset (greatest(coalesce(p_halaman, 1), 1) - 1) * 20)
  select coalesce(json_agg(x), '[]') into j from x;
  return json_build_object('ok', true, 'total', n, 'baris', j);
end $f$;

create or replace function public.rq_unduh(p_token text, p_id bigint) returns json language plpgsql security definer set search_path = '' as $f$
declare a public.rq_akun := private.rq_sesi(p_token, array['admin','guru']); b public.rq_berkas;
begin
  select f.* into b from public.rq_berkas f join public.rq_permintaan r on r.id = f.permintaan_id where f.id = p_id and (a.peran = 'admin' or r.oleh = a.id);
  if not found then raise exception 'TIDAK_BERHAK'; end if;
  if b.arah = 'lampiran' then
    if b.isi is null then return json_build_object('ok', false, 'pesan', 'Lampiran ini sudah dihapus karena permintaannya lama selesai.'); end if;
    return json_build_object('ok', true, 'nama', b.nama, 'tipe', b.tipe, 'isi', replace(encode(b.isi, 'base64'), E'\n', ''));
  end if;
  return json_build_object('ok', true, 'nama', b.nama, 'tipe', b.tipe, 'alamat', b.alamat, 'kunci', b.kunci);
end $f$;

-- guru menjawab pertanyaan, atau meminta perbaikan atas hasil yang sudah selesai
create or replace function public.rq_balas(p_token text, p_id bigint, p_teks text) returns json language plpgsql security definer set search_path = '' as $f$
declare a public.rq_akun := private.rq_sesi(p_token, array['admin','guru']); r public.rq_permintaan;
begin
  select * into r from public.rq_permintaan where id = p_id and (a.peran = 'admin' or oleh = a.id) for update; if not found then raise exception 'TIDAK_BERHAK'; end if;
  if r.status not in ('Perlu jawaban', 'Selesai') then return json_build_object('ok', false, 'pesan', 'Permintaan ini sedang tidak menunggu balasan.'); end if;
  if char_length(trim(coalesce(p_teks, ''))) not between 1 and 2000 then return json_build_object('ok', false, 'pesan', 'Tulis balasannya dulu (maksimal 2000 huruf).'); end if;
  insert into public.rq_pesan(permintaan_id, dari, nama, teks) values (r.id, a.peran, a.nama, trim(p_teks));
  -- izin admin hanya berlaku untuk permintaan semula, bukan untuk perbaikan sesudahnya
  update public.rq_permintaan set status = case when r.status = 'Selesai' and a.peran = 'guru' and r.jenis = 'Perubahan aplikasi' then 'Menunggu izin' else 'Menunggu' end, izin_oleh = case when a.peran = 'admin' then a.nama when r.status = 'Selesai' then null else izin_oleh end,
    antre = case when r.status = 'Selesai' then now() else antre end, percobaan = 0, selesai = null, diubah = now() where id = r.id;
  perform private.rq_catat(a, case when r.status = 'Selesai' then 'minta_perbaikan' else 'permintaan_dijawab' end, r.id::text); return json_build_object('ok', true, 'pesan', 'Terkirim. Permintaan masuk antrean lagi.');
end $f$;

create or replace function public.rq_batal(p_token text, p_id bigint) returns json language plpgsql security definer set search_path = '' as $f$
declare a public.rq_akun := private.rq_sesi(p_token, array['admin','guru']); r public.rq_permintaan;
begin
  select * into r from public.rq_permintaan where id = p_id and (a.peran = 'admin' or oleh = a.id) for update; if not found then raise exception 'TIDAK_BERHAK'; end if;
  if r.status not in ('Menunggu', 'Perlu jawaban', 'Menunggu izin') then return json_build_object('ok', false, 'pesan', 'Permintaan yang sedang dikerjakan atau sudah selesai tidak bisa dibatalkan.'); end if;
  update public.rq_permintaan set status = 'Dibatalkan', diubah = now() where id = r.id; perform private.rq_catat(a, 'permintaan_dibatalkan', r.id::text); return json_build_object('ok', true, 'pesan', 'Permintaan dibatalkan.');
end $f$;

create or replace function public.rq_putuskan(p_token text, p_id bigint, p_setuju boolean, p_teks text default null) returns json language plpgsql security definer set search_path = '' as $f$
declare a public.rq_akun := private.rq_sesi(p_token, array['admin']); r public.rq_permintaan; t text := nullif(left(trim(p_teks), 2000), '');
begin
  select * into r from public.rq_permintaan where id = p_id for update; if not found or r.status <> 'Menunggu izin' then return json_build_object('ok', false, 'pesan', 'Permintaan ini tidak sedang menunggu izin.'); end if;
  if t is not null or not p_setuju then insert into public.rq_pesan(permintaan_id, dari, nama, teks) values (r.id, 'admin', a.nama, coalesce(t, 'Belum disetujui admin.')); end if;
  update public.rq_permintaan set status = case when p_setuju then 'Menunggu' else 'Tidak bisa dibuat' end, izin_oleh = case when p_setuju then a.nama end, percobaan = 0, diubah = now() where id = r.id;
  perform private.rq_catat(a, case when p_setuju then 'permintaan_diizinkan' else 'permintaan_ditolak' end, r.id::text); return json_build_object('ok', true, 'pesan', case when p_setuju then 'Diizinkan dan masuk antrean.' else 'Permintaan ditolak.' end);
end $f$;

create or replace function public.rq_dahulukan(p_token text, p_id bigint, p_ya boolean) returns json language plpgsql security definer set search_path = '' as $f$
declare a public.rq_akun := private.rq_sesi(p_token, array['admin']);
begin
  update public.rq_permintaan set dahulukan = coalesce(p_ya, false), diubah = now() where id = p_id and status = 'Menunggu'; if not found then return json_build_object('ok', false, 'pesan', 'Hanya permintaan yang menunggu yang bisa didahulukan.'); end if;
  perform private.rq_catat(a, 'permintaan_didahulukan', p_id::text, jsonb_build_object('ya', p_ya)); return json_build_object('ok', true);
end $f$;

create or replace function public.rq_antrean(p_token text) returns json language plpgsql security definer set search_path = '' as $f$
declare a public.rq_akun := private.rq_sesi(p_token, array['admin','guru']);
begin
  return json_build_object('ok', true, 'jatah', private.rq_jatah(), 'menunggu', (select count(*) from public.rq_permintaan where status = 'Menunggu'), 'izin', case when a.peran = 'admin' then (select count(*) from public.rq_permintaan where status = 'Menunggu izin') end);
end $f$;

create or replace function public.rq_antrean_atur(p_token text, p_isi jsonb) returns json language plpgsql security definer set search_path = '' as $f$
declare a public.rq_akun := private.rq_sesi(p_token, array['admin']); b jsonb := '{}';
begin
  if p_isi ? 'pemakaian' then
    if coalesce(p_isi->>'pemakaian', '') !~ '^\d{1,3}$' or (p_isi->>'pemakaian')::int > 100 then return json_build_object('ok', false, 'pesan', 'Isi angka 0 sampai 100.'); end if;
    b := b || jsonb_build_object('pemakaian', (p_isi->>'pemakaian')::int, 'pemakaian_waktu', now());
  end if;
  if jsonb_typeof(p_isi->'jeda') = 'boolean' then b := b || jsonb_build_object('jeda', p_isi->'jeda'); end if;
  update public.rq_pengaturan set lain = lain || b where id = 1; perform private.rq_catat(a, 'antrean_diatur', null, b); return json_build_object('ok', true, 'jatah', private.rq_jatah());
end $f$;

-- banyak akun guru sekaligus: [{nama}] maks. 15 per panggilan. Sandi sementara hanya tampil sekali dan wajib diganti
create or replace function public.rq_guru_impor(p_token text, p_baris jsonb, p_sandi text) returns json language plpgsql security definer set search_path = '' as $f$
declare a public.rq_akun := private.rq_sesi(p_token, array['admin']); m text; x jsonb; g text; d text; u text; i int; s text; n int := 0; o jsonb := '[]';
begin
  m := private.rq_konfirmasi(a, p_sandi); if m is not null then return json_build_object('ok', false, 'konfirmasi', true, 'pesan', m); end if;
  if jsonb_typeof(p_baris) <> 'array' or jsonb_array_length(p_baris) > 15 then return json_build_object('ok', false, 'pesan', 'Maksimal 15 guru sekali kirim.'); end if;
  for x in select * from jsonb_array_elements(p_baris) loop
    g := left(trim(coalesce(x->>'nama', '')), 120); if g = '' then continue; end if;
    d := left(regexp_replace(lower(split_part(g, ' ', 1) || coalesce(left(nullif(split_part(g, ' ', 2), ''), 1), '')), '[^a-z0-9]', '', 'g'), 20); if char_length(d) < 3 then d := d || 'guru'; end if;
    u := d; i := 1; while exists (select 1 from public.rq_akun where username = u) loop i := i + 1; u := d || i; end loop;
    s := 'thb-' || encode(extensions.gen_random_bytes(4), 'hex') || '-' || encode(extensions.gen_random_bytes(3), 'hex');
    insert into public.rq_akun(username, nama, peran, hash, wajib_ganti) values (u, g, 'guru', extensions.crypt(s, extensions.gen_salt('bf', 10)), true); o := o || jsonb_build_object('nama', g, 'username', u, 'pin', s); n := n + 1;
  end loop;
  perform private.rq_catat(a, 'akun_diimpor', n || ' guru'); return json_build_object('ok', true, 'jumlah', n, 'baris', o);
end $f$;

-- ============================================================ fungsi untuk Claude (execute_sql saja)
create or replace function private.rq_akhiri(p_id bigint, p_status text, p_teks text, p_hitung boolean, p_hasil text) returns public.rq_permintaan language plpgsql set search_path = '' as $f$
declare r public.rq_permintaan;
begin
  update public.rq_permintaan set status = p_status, diubah = now() where id = p_id and status = 'Dikerjakan' returning * into r; if not found then raise exception 'Permintaan % tidak sedang dikerjakan', p_id; end if;
  if nullif(trim(p_teks), '') is not null then insert into public.rq_pesan(permintaan_id, dari, nama, teks) values (p_id, 'claude', 'Claude', left(trim(p_teks), 4000)); end if;
  update public.rq_kerja set akhir = clock_timestamp(), hitung = p_hitung, hasil = p_hasil where permintaan_id = p_id and akhir is null; return r;
end $f$;

-- kesalahan teknis: kembali ke antrean; setelah 3 kali gagal, admin yang memutuskan
create or replace function private.rq_kembalikan(p_id bigint, p_alasan text) returns text language plpgsql set search_path = '' as $f$
declare n int; st text;
begin
  select percobaan + 1 into n from public.rq_permintaan where id = p_id; st := case when n >= 3 then 'Menunggu izin' else 'Menunggu' end;
  perform private.rq_akhiri(p_id, st, case when n >= 3 then 'Sudah dicoba 3 kali tetapi belum berhasil: ' || p_alasan end, true, 'gagal'); update public.rq_permintaan set percobaan = n where id = p_id; return st;
end $f$;

create or replace function private.rq_ambil() returns json language plpgsql set search_path = '' as $f$
declare j json; r public.rq_permintaan;
begin
  update public.rq_pengaturan set lain = lain || jsonb_build_object('terakhir_cek', now()) where id = 1;
  update public.rq_berkas b set isi = null from public.rq_permintaan q where q.id = b.permintaan_id and b.arah = 'lampiran' and b.isi is not null and q.status in ('Selesai','Tidak bisa dibuat','Dibatalkan') and q.diubah < now() - interval '90 days';
  for r in select * from public.rq_permintaan where status = 'Dikerjakan' and mulai < now() - interval '4 hours' loop perform private.rq_kembalikan(r.id, 'pengerjaan terhenti sebelum selesai.'); end loop;
  j := private.rq_jatah();
  if (j->>'jeda')::boolean then return json_build_object('ada', false, 'alasan', 'Antrean sedang dijeda admin.', 'jatah', j); end if;
  if (j->>'sisa')::int = 0 then return json_build_object('ada', false, 'alasan', 'Jatah hari ini sudah terpakai.', 'jatah', j, 'menunggu', (select count(*) from public.rq_permintaan where status = 'Menunggu')); end if;
  select * into r from public.rq_permintaan where status = 'Menunggu' order by coalesce(dahulukan, false) desc, antre, id limit 1 for update skip locked;
  if not found then return json_build_object('ada', false, 'alasan', 'Tidak ada permintaan yang menunggu.', 'jatah', j); end if;
  update public.rq_permintaan set status = 'Dikerjakan', mulai = now(), diubah = now() where id = r.id;
  insert into public.rq_kerja(permintaan_id, hari) values (r.id, (now() at time zone 'Asia/Jakarta')::date);
  return json_build_object('ada', true, 'jatah', j,
    'permintaan', json_build_object('id', r.id, 'judul', r.judul, 'guru', r.guru, 'jenis', r.jenis, 'kelas', r.kelas, 'mapel', r.mapel, 'uraian', r.uraian, 'tenggat', r.tenggat, 'dibuat', r.dibuat, 'aplikasi_lama', r.aplikasi, 'percobaan', r.percobaan, 'izin_admin', r.izin_oleh),
    'pesan', (select coalesce(json_agg(json_build_object('dari', p.dari, 'teks', p.teks, 'waktu', p.waktu) order by p.id), '[]') from public.rq_pesan p where p.permintaan_id = r.id),
    'lampiran', (select coalesce(json_agg(json_build_object('id', b.id, 'nama', b.nama, 'tipe', b.tipe, 'ukuran', b.ukuran) order by b.id), '[]') from public.rq_berkas b where b.permintaan_id = r.id and b.arah = 'lampiran' and b.isi is not null),
    'hasil_lama', (select coalesce(json_agg(json_build_object('nama', b.nama, 'alamat', b.alamat, 'kunci', b.kunci, 'dibuat', b.dibuat) order by b.id), '[]') from public.rq_berkas b where b.permintaan_id = r.id and b.arah = 'hasil'));
end $f$;

create or replace function private.rq_lampiran(p_id bigint) returns text language sql stable set search_path = '' as $f$ select replace(encode(isi, 'base64'), E'\n', '') from public.rq_berkas where id = p_id and arah = 'lampiran' $f$;

create or replace function private.rq_hasil(p_id bigint, p_nama text, p_tipe text, p_ukuran int, p_alamat text, p_kunci text) returns bigint language plpgsql set search_path = '' as $f$
declare n bigint;
begin
  if p_alamat !~ ('^hasil/' || p_id || '/[0-9a-f]{24}\.bin$') or p_kunci !~ '^[0-9a-f]{64}$' then raise exception 'Alamat atau kunci file tidak sah. Pakai alat/kemas.mjs'; end if;
  if not exists (select 1 from public.rq_permintaan where id = p_id and status = 'Dikerjakan') then raise exception 'Permintaan % tidak sedang dikerjakan', p_id; end if;
  insert into public.rq_berkas(permintaan_id, arah, nama, tipe, ukuran, alamat, kunci) values (p_id, 'hasil', p_nama, p_tipe, p_ukuran, p_alamat, p_kunci) returning id into n; return n;
end $f$;

create or replace function private.rq_selesai(p_id bigint, p_catatan text, p_aplikasi text default null) returns text language plpgsql set search_path = '' as $f$
begin
  if p_aplikasi is not null and p_aplikasi !~ '^[A-Za-z0-9][A-Za-z0-9_-]{1,40}$' then raise exception 'Nama folder aplikasi tidak sah'; end if;
  if p_aplikasi is null and not exists (select 1 from public.rq_berkas b join public.rq_permintaan r on r.id = b.permintaan_id where r.id = p_id and b.arah = 'hasil' and b.dibuat >= r.mulai) then raise exception 'Belum ada file hasil atau folder aplikasi untuk permintaan %', p_id; end if;
  perform private.rq_akhiri(p_id, 'Selesai', p_catatan, true, 'selesai'); update public.rq_permintaan set selesai = now(), aplikasi = coalesce(p_aplikasi, aplikasi), percobaan = 0 where id = p_id; return 'Selesai';
end $f$;
create or replace function private.rq_tanya(p_id bigint, p_teks text) returns text language plpgsql set search_path = '' as $f$ begin perform private.rq_akhiri(p_id, 'Perlu jawaban', p_teks, false, 'bertanya'); return 'Perlu jawaban'; end $f$;
create or replace function private.rq_minta_izin(p_id bigint, p_teks text) returns text language plpgsql set search_path = '' as $f$ begin perform private.rq_akhiri(p_id, 'Menunggu izin', p_teks, false, 'minta izin'); return 'Menunggu izin'; end $f$;
create or replace function private.rq_tolak(p_id bigint, p_teks text) returns text language plpgsql set search_path = '' as $f$ begin perform private.rq_akhiri(p_id, 'Tidak bisa dibuat', p_teks, false, 'ditolak'); return 'Tidak bisa dibuat'; end $f$;

select private.thb_hak('rq_');
