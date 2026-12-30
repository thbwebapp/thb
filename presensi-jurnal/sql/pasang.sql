-- Presensi dan Jurnal 1.2.0 - jalankan dengan apply_migration setelah inti keamanan (thb_inti.sql) terpasang. Aman diulang.
select private.thb_pasang('pj_', 'Presensi dan Jurnal');
select private.thb_tabel('pj_', $spek${"nama": "siswa", "urut": "nama", "kolom": [{"nama": "nis", "judul": "NIS", "maks": 20, "unik": true, "bantuan": "Boleh kosong. Bila diisi, dipakai untuk mencocokkan dengan Rapor SD"}, {"nama": "nisn", "judul": "NISN", "maks": 20, "unik": true, "sembunyi": true, "bantuan": "Boleh kosong. Dipakai Rapor SD"}, {"nama": "nama", "wajib": true, "maks": 120}, {"nama": "kelas", "wajib": true, "maks": 12, "saring": true, "bantuan": "Misalnya 4A atau 7B"}, {"nama": "agama", "judul": "Agama", "jenis": "pilihan", "isi": ["Islam", "Kristen", "Katolik", "Hindu", "Buddha", "Khonghucu"], "sembunyi": true, "bantuan": "Untuk pelajaran agama di Rapor SD dan Kelas Juara"}, {"nama": "aktif", "jenis": "ya_tidak", "bawaan": true, "bantuan": "Pilih Tidak untuk siswa yang pindah atau lulus"}], "hak": {"admin": "lihat tambah ubah hapus", "guru": "lihat"}, "batas": {"guru": "kelas"}}$spek$::jsonb);
select private.thb_tabel('pj_', $spek${"nama": "jadwal", "urut": "hari", "unik": [["guru_id", "hari", "jam", "kelas"]], "kolom": [{"nama": "guru_id", "judul": "Guru", "jenis": "rujukan", "ke": "akun", "peran": "guru", "wajib": true, "ikut_hapus": true, "saring": true}, {"nama": "hari", "jenis": "pilihan", "isi": ["Senin", "Selasa", "Rabu", "Kamis", "Jumat", "Sabtu"], "wajib": true, "saring": true}, {"nama": "jam", "judul": "Jam ke", "wajib": true, "maks": 12, "bantuan": "Misalnya 1 atau 1-2"}, {"nama": "mulai", "jenis": "waktu"}, {"nama": "selesai", "jenis": "waktu"}, {"nama": "kelas", "wajib": true, "maks": 12}, {"nama": "mapel", "judul": "Mata pelajaran", "wajib": true, "maks": 60}], "hak": {"admin": "lihat tambah ubah hapus"}}$spek$::jsonb);
select private.thb_tabel('pj_', $spek${"nama": "pertemuan", "urut": "tanggal", "unik": [["guru_id", "tanggal", "jam", "kelas"]], "kolom": [{"nama": "tanggal", "jenis": "tanggal", "wajib": true, "bawaan": "hari ini", "saring": true}, {"nama": "guru_id", "judul": "Guru", "jenis": "rujukan", "ke": "akun", "peran": "guru", "wajib": true}, {"nama": "jam", "judul": "Jam ke", "wajib": true, "maks": 12}, {"nama": "kelas", "wajib": true, "maks": 12, "saring": true}, {"nama": "mapel", "judul": "Mata pelajaran", "wajib": true, "maks": 60}, {"nama": "materi", "jenis": "paragraf", "wajib": true, "maks": 1000}, {"nama": "kegiatan", "jenis": "paragraf", "maks": 2000}, {"nama": "catatan", "judul": "Catatan dan tindak lanjut", "jenis": "paragraf", "maks": 2000}], "hak": {"admin": "lihat tambah ubah hapus"}}$spek$::jsonb);
select private.thb_tabel('pj_', $spek${"nama": "presensi", "unik": [["pertemuan_id", "siswa_id"]], "kolom": [{"nama": "pertemuan_id", "judul": "Pertemuan", "jenis": "rujukan", "ke": "pertemuan", "wajib": true, "ikut_hapus": true, "tampil": "tanggal"}, {"nama": "siswa_id", "judul": "Siswa", "jenis": "rujukan", "ke": "siswa", "wajib": true, "tampil": "nama"}, {"nama": "status", "jenis": "pilihan", "isi": ["Hadir", "Terlambat", "Sakit", "Izin", "Alpa"], "wajib": true, "bawaan": "Hadir"}, {"nama": "catatan", "maks": 120}], "hak": {"admin": "lihat tambah ubah hapus"}}$spek$::jsonb);
select private.thb_tabel('pj_', $spek${"nama": "catatan", "urut": "tanggal", "saring": ["siswa_id.kelas"], "kolom": [{"nama": "siswa_id", "judul": "Siswa", "jenis": "rujukan", "ke": "siswa", "wajib": true, "saring": true, "tampil": "nama"}, {"nama": "tanggal", "jenis": "tanggal", "wajib": true, "bawaan": "hari ini", "saring": true}, {"nama": "jenis", "jenis": "pilihan", "isi": ["Prestasi", "Sikap baik", "Perlu bimbingan", "Tata tertib", "Lainnya"], "wajib": true, "saring": true}, {"nama": "isi", "judul": "Catatan", "jenis": "paragraf", "wajib": true, "maks": 1000}, {"nama": "tindak_lanjut", "jenis": "paragraf", "maks": 1000}, {"nama": "selesai", "judul": "Sudah ditindaklanjuti", "jenis": "ya_tidak", "bawaan": false, "saring": true}, {"nama": "penulis", "judul": "Ditulis oleh", "maks": 120, "bantuan": "Kosongkan. Terisi nama Anda secara otomatis"}], "hak": {"admin": "lihat tambah ubah hapus", "guru": "lihat tambah ubah"}, "batas": {"guru": "siswa_id.kelas"}}$spek$::jsonb);
select private.thb_tabel('pj_', $spek${"nama": "libur", "urut": "mulai", "kolom": [{"nama": "nama", "judul": "Keterangan", "wajib": true, "maks": 120}, {"nama": "mulai", "jenis": "tanggal", "wajib": true}, {"nama": "sampai", "jenis": "tanggal", "bantuan": "Kosongkan bila hanya satu hari"}], "hak": {"admin": "lihat tambah ubah hapus", "guru": "lihat"}}$spek$::jsonb);
-- khusus.sql - presensi per pertemuan, jurnal mengajar, dan rekap untuk Rapor. pj_ = awalan aplikasi.
-- ==== BERSAMA (bagian ini sama persis di data-sekolah, presensi-jurnal, dan ujian; akun dan daftar siswa dipakai ketiganya) ====
alter table public.pj_siswa add column if not exists akun_id bigint references public.pj_akun(id) on delete set null;
create unique index if not exists uk_pj_siswa_akun on public.pj_siswa (akun_id);
-- penulisan kelas diseragamkan: "kelas 7 a" menjadi 7A, "IV B" menjadi 4B
create or replace function private.pj_rapi(t text) returns text language plpgsql immutable set search_path = '' as $f$
declare k text := nullif(upper(regexp_replace(regexp_replace(coalesce(t, ''), '^\s*kelas\s*', '', 'i'), '\s+', '', 'g')), ''); m text[];
begin m := regexp_match(k, '^(XII|XI|X|IX|VIII|VII|VI|V|IV|III|II|I)([^IVX].*)?$'); if m is null then return k; end if; return array_position(array['I','II','III','IV','V','VI','VII','VIII','IX','X','XI','XII'], m[1]) || coalesce(m[2], ''); end $f$;
create or replace function private.pj_agama(p text) returns text language sql immutable set search_path = '' as $f$ select case regexp_replace(lower(coalesce(p, '')), '[^a-z]', '', 'g') when 'islam' then 'Islam' when 'kristen' then 'Kristen' when 'protestan' then 'Kristen' when 'kristenprotestan' then 'Kristen' when 'katolik' then 'Katolik' when 'katholik' then 'Katolik' when 'hindu' then 'Hindu' when 'buddha' then 'Buddha' when 'budha' then 'Buddha' when 'khonghucu' then 'Khonghucu' when 'konghucu' then 'Khonghucu' end $f$;
create or replace function private.pj_rapi_kelas() returns trigger language plpgsql set search_path = '' as $f$ begin new.kelas := private.pj_rapi(new.kelas); return new; end $f$;
create or replace function private.pj_rapi_siswa() returns trigger language plpgsql set search_path = '' as $f$ begin new.kelas := private.pj_rapi(new.kelas); new.nama := regexp_replace(trim(new.nama), '\s+', ' ', 'g'); new.agama := coalesce(private.pj_agama(new.agama), nullif(trim(new.agama), '')); return new; end $f$;
create or replace function private.pj_rapi_akun() returns trigger language plpgsql set search_path = '' as $f$ begin new.kelas := private.pj_rapi(new.kelas); if new.cakupan is not null then new.cakupan := (select nullif(array_agg(distinct x), '{}') from (select private.pj_rapi(u) x from unnest(new.cakupan) u) q where x is not null); end if; return new; end $f$;
create or replace trigger rapi_akun before insert or update on public.pj_akun for each row execute function private.pj_rapi_akun();
create or replace trigger rapi_kelas before insert or update on public.pj_siswa for each row execute function private.pj_rapi_siswa();
-- nama, kelas, dan status aktif siswa selalu sama dengan akunnya, dari mana pun diubah
create or replace function private.pj_ikut_akun() returns trigger language plpgsql set search_path = '' as $f$ begin if new.akun_id is not null and (new.nama, new.kelas, new.aktif) is distinct from (old.nama, old.kelas, old.aktif) then update public.pj_akun set nama = new.nama, kelas = new.kelas, aktif = coalesce(new.aktif, true) where id = new.akun_id and (nama, kelas, aktif) is distinct from (new.nama, new.kelas, coalesce(new.aktif, true)); end if; return new; end $f$;
create or replace trigger ikut_akun after update on public.pj_siswa for each row execute function private.pj_ikut_akun();
create or replace function private.pj_ikut_siswa() returns trigger language plpgsql set search_path = '' as $f$ begin if new.peran = 'murid' and new.kelas is not null then update public.pj_siswa set nama = new.nama, kelas = new.kelas, aktif = new.aktif where akun_id = new.id and (nama, kelas, coalesce(aktif, true)) is distinct from (new.nama, new.kelas, new.aktif); end if; return new; end $f$;
create or replace trigger ikut_siswa after update of nama, kelas, aktif on public.pj_akun for each row execute function private.pj_ikut_siswa();
create or replace function private.pj_boleh_kelas(a public.pj_akun, p_kelas text) returns boolean language sql immutable set search_path = '' as $f$ select a.peran = 'admin' or (a.peran = 'guru' and p_kelas is not null and (a.cakupan is null or p_kelas = any (a.cakupan))) $f$;
create or replace function private.pj_tolak_kelas() returns json language sql immutable set search_path = '' as $f$ select json_build_object('ok', false, 'pesan', 'Ini bukan kelas Anda. Minta admin menambahkan kelasnya di menu Akun.') $f$;
-- username baru: nama depan + huruf awal nama kedua. Bila Data Sekolah terpasang, username lama siswa dipakai lagi dan username yang sudah ada di game lain dihindari
create or replace function private.pj_username_baru(p_nama text, p_siswa bigint default null) returns text language plpgsql set search_path = '' as $f$
declare d text; u text; i int := 1; b boolean; h boolean := to_regprocedure('private.pj_dipakai_lain(text,bigint)') is not null;
begin
  if h and p_siswa is not null then execute 'select private.pj_username_lama($1)' into u using p_siswa; if u is not null then return u; end if; end if;
  d := left(regexp_replace(lower(split_part(trim(p_nama), ' ', 1) || coalesce(left(nullif(split_part(trim(p_nama), ' ', 2), ''), 1), '')), '[^a-z0-9]', '', 'g'), 17); if char_length(d) < 3 then d := d || 'thb'; end if;
  loop u := d || case when i > 1 then i::text else '' end; b := exists (select 1 from public.pj_akun where username = u);
    if h and not b then execute 'select private.pj_dipakai_lain($1, $2)' into b using u, p_siswa; end if; if not b then return u; end if; i := i + 1; end loop;
end $f$;
-- data siswa dari akunnya. Akun murid yang dibuat lewat menu Akun disambungkan ke daftar siswa (nama dan kelas sama), atau ditambahkan
create or replace function private.pj_siswa_dari(a public.pj_akun) returns public.pj_siswa language plpgsql set search_path = '' as $f$
declare s public.pj_siswa;
begin
  select * into s from public.pj_siswa where akun_id = a.id; if found then return s; end if; if a.kelas is null then return null; end if;
  update public.pj_siswa set akun_id = a.id where id = (select id from public.pj_siswa where akun_id is null and kelas = a.kelas and lower(trim(nama)) = lower(trim(a.nama)) limit 1) returning * into s; if found then return s; end if;
  insert into public.pj_siswa(nama, kelas, aktif, akun_id) values (a.nama, a.kelas, true, a.id) returning * into s; return s;
end $f$;
create or replace function public.pj_uji_akun(p_token text, p_kelas text) returns json language plpgsql security definer set search_path = '' as $f$
declare a public.pj_akun := private.pj_sesi(p_token, array['admin','guru']); kl text := private.pj_rapi(p_kelas);
begin if not private.pj_boleh_kelas(a, kl) then return private.pj_tolak_kelas(); end if; return json_build_object('ok', true, 'baris', (select coalesce(json_agg(json_build_object('id', s.id, 'nama', s.nama, 'kelas', s.kelas, 'username', k.username, 'terakhir_masuk', k.terakhir_masuk) order by lower(s.nama)), '[]') from public.pj_siswa s left join public.pj_akun k on k.id = s.akun_id where s.kelas = kl and s.aktif is not false)); end $f$;
-- membuat akun (atau PIN baru) untuk siswa yang dipilih, paling banyak 12 sekali panggil. PIN hanya ditampilkan sekali
create or replace function public.pj_uji_akun_buat(p_token text, p_ids jsonb, p_reset boolean default false) returns json language plpgsql security definer set search_path = '' as $f$
declare a public.pj_akun := private.pj_sesi(p_token, array['admin','guru']); s public.pj_siswa; o jsonb := '[]'; u text; p text; k bigint;
begin
  if jsonb_typeof(p_ids) <> 'array' or jsonb_array_length(p_ids) > 12 then return json_build_object('ok', false, 'pesan', 'Paling banyak 12 siswa sekali panggil.'); end if;
  for s in select * from public.pj_siswa where id in (select v::bigint from jsonb_array_elements_text(p_ids) v) and aktif is not false order by lower(nama) for update loop
    if not private.pj_boleh_kelas(a, s.kelas) then raise exception 'TIDAK_BERHAK'; end if; if s.akun_id is not null and not coalesce(p_reset, false) then continue; end if; p := private.pj_pin_acak();
    if s.akun_id is null then u := private.pj_username_baru(s.nama, s.id);
      insert into public.pj_akun(username, nama, peran, kelas, hash) values (u, s.nama, 'murid', s.kelas, extensions.crypt(p, extensions.gen_salt('bf', 10))) returning id into k; update public.pj_siswa set akun_id = k where id = s.id;
    else update public.pj_akun set hash = extensions.crypt(p, extensions.gen_salt('bf', 10)), aktif = true where id = s.akun_id returning username into u; delete from public.pj_sesi where akun_id = s.akun_id; delete from public.pj_coba where kunci = 'u:' || u; end if;
    o := o || jsonb_build_object('id', s.id, 'nama', s.nama, 'kelas', s.kelas, 'username', u, 'pin', p);
  end loop; perform private.pj_catat(a, case when p_reset then 'PIN siswa diganti' else 'akun siswa dibuat' end, jsonb_array_length(o) || ' siswa'); return json_build_object('ok', true, 'baris', o);
end $f$;
-- ==== AKHIR BERSAMA ====

create or replace trigger rapi_kelas before insert or update on public.pj_jadwal for each row execute function private.pj_rapi_kelas();
create or replace trigger rapi_kelas before insert or update on public.pj_pertemuan for each row execute function private.pj_rapi_kelas();
create or replace function private.pj_isi_penulis() returns trigger language plpgsql set search_path = '' as $f$ begin if tg_op = 'INSERT' then new.penulis := (select nama from public.pj_akun where id = new.oleh); else new.penulis := old.penulis; end if; return new; end $f$;
create or replace trigger isi_penulis before insert or update on public.pj_catatan for each row execute function private.pj_isi_penulis();
create index if not exists ix_pj_pertemuan_guru on public.pj_pertemuan (guru_id, tanggal);
create index if not exists ix_pj_pertemuan_kelas on public.pj_pertemuan (kelas, tanggal);

-- ejaan mapel mengikuti yang sudah pernah dipakai, supaya rekap tidak terpecah
create or replace function private.pj_mapel(t text) returns text language sql stable set search_path = '' as $f$
  select coalesce((select m from (select mapel m from public.pj_jadwal union all select mapel from public.pj_pertemuan) x where lower(m) = lower(regexp_replace(trim(coalesce(t, '')), '\s+', ' ', 'g')) limit 1), nullif(regexp_replace(trim(coalesce(t, '')), '\s+', ' ', 'g'), '')) $f$;
create or replace function private.pj_urut_jam(t text) returns int language sql immutable set search_path = '' as $f$ select coalesce(substring(t from '\d{1,4}')::int, 9999) $f$;
create or replace function private.pj_hari(d date) returns text language sql immutable set search_path = '' as $f$ select (array['Senin','Selasa','Rabu','Kamis','Jumat','Sabtu','Minggu'])[extract(isodow from d)::int] $f$;
create or replace function private.pj_libur(d date) returns text language sql stable set search_path = '' as $f$ select nama from public.pj_libur where d between mulai and coalesce(sampai, mulai) limit 1 $f$;

-- daftar pilihan untuk formulir
create or replace function public.pj_pilihan(p_token text) returns json language plpgsql security definer set search_path = '' as $f$
declare a public.pj_akun := private.pj_sesi(p_token, array['admin','guru']);
begin
  return json_build_object('ok', true,
    'kelas', (select coalesce(json_agg(k order by substring(k from '^\d+')::int nulls last, k), '[]') from (select distinct kelas k from public.pj_siswa where aktif is not false and private.pj_boleh_kelas(a, kelas)) x),
    'mapel', (select coalesce(json_agg(m order by m), '[]') from (select distinct mapel m from public.pj_jadwal where a.peran = 'admin' or guru_id = a.id union select distinct mapel from public.pj_pertemuan where private.pj_boleh_kelas(a, kelas)) x),
    'guru', case when a.peran = 'admin' then (select coalesce(json_agg(json_build_object('id', id, 'nama', nama) order by nama), '[]') from public.pj_akun where peran in ('admin','guru')) end);
end $f$;

-- beranda: jadwal hari itu, pertemuan lain hari itu, dan yang belum diisi 14 hari terakhir
create or replace function public.pj_ajar_hari(p_token text, p_tanggal date default null) returns json language plpgsql security definer set search_path = '' as $f$
declare a public.pj_akun := private.pj_sesi(p_token, array['admin','guru']); hi date := (now() at time zone 'Asia/Jakarta')::date; d date := coalesce(p_tanggal, hi);
begin
  return json_build_object('ok', true, 'tanggal', d, 'hari', private.pj_hari(d), 'libur', private.pj_libur(d), 'punya_jadwal', exists (select 1 from public.pj_jadwal where guru_id = a.id),
    'jadwal', (select coalesce(json_agg(json_build_object('jam', j.jam, 'mulai', to_char(j.mulai, 'HH24:MI'), 'selesai', to_char(j.selesai, 'HH24:MI'), 'kelas', j.kelas, 'mapel', j.mapel, 'pertemuan', (select p.id from public.pj_pertemuan p where p.guru_id = a.id and p.tanggal = d and p.kelas = j.kelas and p.jam = j.jam)) order by j.mulai nulls last, private.pj_urut_jam(j.jam)), '[]') from public.pj_jadwal j where j.guru_id = a.id and j.hari = private.pj_hari(d)),
    'lain', (select coalesce(json_agg(json_build_object('pertemuan', p.id, 'jam', p.jam, 'kelas', p.kelas, 'mapel', p.mapel) order by private.pj_urut_jam(p.jam)), '[]') from public.pj_pertemuan p where p.guru_id = a.id and p.tanggal = d and not exists (select 1 from public.pj_jadwal j where j.guru_id = a.id and j.hari = private.pj_hari(d) and j.kelas = p.kelas and j.jam = p.jam)),
    'belum', (select coalesce(json_agg(json_build_object('tanggal', x.t, 'hari', private.pj_hari(x.t), 'jam', j.jam, 'kelas', j.kelas, 'mapel', j.mapel) order by x.t desc, private.pj_urut_jam(j.jam)), '[]') from (select (hi - n) t from generate_series(1, 14) n) x join public.pj_jadwal j on j.guru_id = a.id and j.hari = private.pj_hari(x.t) and (j.dibuat at time zone 'Asia/Jakarta')::date <= x.t where private.pj_libur(x.t) is null and not exists (select 1 from public.pj_pertemuan p where p.guru_id = a.id and p.tanggal = x.t and p.kelas = j.kelas and p.jam = j.jam)));
end $f$;

create or replace function public.pj_jadwalku(p_token text) returns json language plpgsql security definer set search_path = '' as $f$
declare a public.pj_akun := private.pj_sesi(p_token, array['admin','guru']);
begin return json_build_object('ok', true, 'baris', (select coalesce(json_agg(json_build_object('id', id, 'hari', hari, 'jam', jam, 'mulai', to_char(mulai, 'HH24:MI'), 'selesai', to_char(selesai, 'HH24:MI'), 'kelas', kelas, 'mapel', mapel) order by mulai nulls last, private.pj_urut_jam(jam)), '[]') from public.pj_jadwal where guru_id = a.id)); end $f$;
create or replace function public.pj_jadwalku_simpan(p_token text, p_isi jsonb) returns json language plpgsql security definer set search_path = '' as $f$
declare a public.pj_akun := private.pj_sesi(p_token, array['admin','guru']); kl text := private.pj_rapi(p_isi->>'kelas'); i bigint := (p_isi->>'id')::bigint; jm text := regexp_replace(coalesce(p_isi->>'jam', ''), '\s+', '', 'g');
begin
  if not private.pj_boleh_kelas(a, kl) then return private.pj_tolak_kelas(); end if;
  if i is null then insert into public.pj_jadwal(guru_id, hari, jam, mulai, selesai, kelas, mapel, oleh) values (a.id, p_isi->>'hari', jm, nullif(p_isi->>'mulai', '')::time, nullif(p_isi->>'selesai', '')::time, kl, private.pj_mapel(p_isi->>'mapel'), a.id) returning id into i; perform private.pj_catat(a, 'tambah jadwal', i::text);
  else update public.pj_jadwal set hari = p_isi->>'hari', jam = jm, mulai = nullif(p_isi->>'mulai', '')::time, selesai = nullif(p_isi->>'selesai', '')::time, kelas = kl, mapel = private.pj_mapel(p_isi->>'mapel'), diubah = now() where id = i and guru_id = a.id; if not found then raise exception 'TIDAK_BERHAK'; end if; perform private.pj_catat(a, 'ubah jadwal', i::text); end if;
  return json_build_object('ok', true, 'id', i);
exception when unique_violation then return json_build_object('ok', false, 'pesan', 'Jadwal di hari, jam, dan kelas ini sudah ada.');
  when check_violation or not_null_violation then return json_build_object('ok', false, 'pesan', 'Isian jadwal belum lengkap.'); when invalid_datetime_format or invalid_text_representation then return json_build_object('ok', false, 'pesan', 'Jam mulai atau selesai tidak benar.');
end $f$;
create or replace function public.pj_jadwalku_hapus(p_token text, p_id bigint) returns json language plpgsql security definer set search_path = '' as $f$
declare a public.pj_akun := private.pj_sesi(p_token, array['admin','guru']);
begin delete from public.pj_jadwal where id = p_id and guru_id = a.id; if not found then raise exception 'TIDAK_BERHAK'; end if; perform private.pj_catat(a, 'hapus jadwal', p_id::text); return json_build_object('ok', true); end $f$;

-- membuka satu pertemuan: lewat id, atau lewat tanggal + jam + kelas (yang sudah ada otomatis dimuat)
create or replace function public.pj_isi_buka(p_token text, p_isi jsonb) returns json language plpgsql security definer set search_path = '' as $f$
declare a public.pj_akun := private.pj_sesi(p_token, array['admin','guru']); p public.pj_pertemuan; kl text := private.pj_rapi(p_isi->>'kelas'); d date; mp text := private.pj_mapel(p_isi->>'mapel');
begin
  if p_isi->>'id' is not null then select * into p from public.pj_pertemuan where id = (p_isi->>'id')::bigint and (a.peran = 'admin' or guru_id = a.id); if not found then raise exception 'TIDAK_BERHAK'; end if; kl := p.kelas; d := p.tanggal; mp := p.mapel;
  else d := (p_isi->>'tanggal')::date; if not private.pj_boleh_kelas(a, kl) then return private.pj_tolak_kelas(); end if; select * into p from public.pj_pertemuan where guru_id = a.id and tanggal = d and kelas = kl and jam = regexp_replace(coalesce(p_isi->>'jam', ''), '\s+', '', 'g'); mp := coalesce(p.mapel, mp); end if;
  return json_build_object('ok', true, 'pertemuan', case when p.id is not null then json_build_object('id', p.id, 'tanggal', p.tanggal, 'jam', p.jam, 'kelas', p.kelas, 'mapel', p.mapel, 'materi', p.materi, 'kegiatan', p.kegiatan, 'catatan', p.catatan, 'guru', (select nama from public.pj_akun where id = p.guru_id)) end,
    'siswa', (select coalesce(json_agg(json_build_object('id', s.id, 'nama', s.nama, 'nis', s.nis, 'status', r.status, 'catatan', r.catatan) order by lower(s.nama)), '[]') from public.pj_siswa s left join public.pj_presensi r on r.siswa_id = s.id and r.pertemuan_id = p.id where (s.kelas = kl and s.aktif is not false) or r.id is not null),
    'sebelumnya', (select json_build_object('tanggal', q.tanggal, 'materi', q.materi, 'catatan', q.catatan) from public.pj_pertemuan q where q.guru_id = coalesce(p.guru_id, a.id) and q.kelas = kl and q.mapel = mp and q.tanggal <= d and q.id is distinct from p.id order by q.tanggal desc, private.pj_urut_jam(q.jam) desc limit 1),
    -- siswa yang hari itu sudah dicatat tidak hadir oleh guru lain, sebagai pengingat
    'info', (select coalesce(json_object_agg(x.siswa_id, x.t), '{}') from (select r.siswa_id, string_agg(distinct r.status || ' (' || q.mapel || ')', ', ') t from public.pj_presensi r join public.pj_pertemuan q on q.id = r.pertemuan_id where q.tanggal = d and q.kelas = kl and q.id is distinct from p.id and r.status in ('Sakit','Izin','Alpa') group by r.siswa_id) x));
exception when invalid_text_representation or invalid_datetime_format or datetime_field_overflow then return json_build_object('ok', false, 'pesan', 'Tanggal tidak benar.');
end $f$;

create or replace function public.pj_isi_simpan(p_token text, p_isi jsonb) returns json language plpgsql security definer set search_path = '' as $f$
declare a public.pj_akun := private.pj_sesi(p_token, array['admin','guru']); p public.pj_pertemuan; kl text := private.pj_rapi(p_isi->>'kelas'); jm text := regexp_replace(coalesce(p_isi->>'jam', ''), '\s+', '', 'g'); mp text := private.pj_mapel(p_isi->>'mapel'); i bigint := (p_isi->>'id')::bigint; g bigint := a.id; n int; d date := (p_isi->>'tanggal')::date;
begin
  if not private.pj_boleh_kelas(a, kl) then return private.pj_tolak_kelas(); end if;
  if d is null or jm = '' or mp is null then return json_build_object('ok', false, 'pesan', 'Isi dulu tanggal, jam ke, dan mata pelajaran.'); end if;
  if d > (now() at time zone 'Asia/Jakarta')::date + 31 then return json_build_object('ok', false, 'pesan', 'Tanggalnya terlalu jauh ke depan.'); end if;
  if trim(coalesce(p_isi->>'materi', '')) = '' then return json_build_object('ok', false, 'pesan', 'Materi belum diisi.'); end if;
  if jsonb_typeof(coalesce(p_isi->'presensi', '[]')) <> 'array' or jsonb_array_length(coalesce(p_isi->'presensi', '[]')) > 100 then return json_build_object('ok', false, 'pesan', 'Daftar siswa tidak benar.'); end if;
  if i is not null then select * into p from public.pj_pertemuan where id = i and (a.peran = 'admin' or guru_id = a.id) for update; if not found then raise exception 'TIDAK_BERHAK'; end if;
    update public.pj_pertemuan set tanggal = d, jam = jm, kelas = kl, mapel = mp, materi = trim(p_isi->>'materi'), kegiatan = nullif(trim(p_isi->>'kegiatan'), ''), catatan = nullif(trim(p_isi->>'catatan'), ''), diubah = now() where id = i;
  else insert into public.pj_pertemuan(tanggal, guru_id, jam, kelas, mapel, materi, kegiatan, catatan, oleh) values (d, g, jm, kl, mp, trim(p_isi->>'materi'), nullif(trim(p_isi->>'kegiatan'), ''), nullif(trim(p_isi->>'catatan'), ''), a.id) returning id into i; end if;
  -- hanya siswa kelas itu (atau yang memang sudah tercatat di pertemuan ini)
  insert into public.pj_presensi as t (pertemuan_id, siswa_id, status, catatan, oleh)
    select i, s.id, x.status, nullif(trim(x.catatan), ''), a.id from jsonb_to_recordset(coalesce(p_isi->'presensi', '[]')) as x(siswa_id bigint, status text, catatan text) join public.pj_siswa s on s.id = x.siswa_id where s.kelas = kl or exists (select 1 from public.pj_presensi z where z.pertemuan_id = i and z.siswa_id = s.id)
    on conflict (pertemuan_id, siswa_id) do update set status = excluded.status, catatan = excluded.catatan, diubah = now(), oleh = excluded.oleh;
  get diagnostics n = row_count;
  perform private.pj_catat(a, case when p.id is null then 'tambah pertemuan' else 'ubah pertemuan' end, i::text, jsonb_build_object('kelas', kl, 'mapel', mp, 'tanggal', d, 'siswa', n)); return json_build_object('ok', true, 'id', i, 'tercatat', n);
exception when unique_violation then return json_build_object('ok', false, 'pesan', 'Pertemuan di tanggal, jam, dan kelas ini sudah ada. Buka dari daftar jurnal untuk mengubahnya.');
  when check_violation or not_null_violation then return json_build_object('ok', false, 'pesan', 'Isian belum lengkap atau terlalu panjang.'); when invalid_text_representation or invalid_datetime_format or datetime_field_overflow then return json_build_object('ok', false, 'pesan', 'Format isian salah.');
end $f$;
create or replace function public.pj_isi_hapus(p_token text, p_id bigint) returns json language plpgsql security definer set search_path = '' as $f$
declare a public.pj_akun := private.pj_sesi(p_token, array['admin','guru']); p public.pj_pertemuan;
begin
  select * into p from public.pj_pertemuan where id = p_id and (a.peran = 'admin' or guru_id = a.id); if not found then raise exception 'TIDAK_BERHAK'; end if;
  perform private.pj_catat(a, 'hapus pertemuan', p_id::text, to_jsonb(p) || jsonb_build_object('presensi', (select jsonb_object_agg(siswa_id, status) from public.pj_presensi where pertemuan_id = p_id))); delete from public.pj_pertemuan where id = p_id; return json_build_object('ok', true);
end $f$;

create or replace function public.pj_jurnalku(p_token text, p_isi jsonb) returns json language plpgsql security definer set search_path = '' as $f$
declare a public.pj_akun := private.pj_sesi(p_token, array['admin','guru']); g bigint; j json; n int; kl text := private.pj_rapi(p_isi->>'kelas'); mp text := nullif(p_isi->>'mapel', '');
begin
  g := case when a.peran = 'admin' and p_isi->>'guru' = 'semua' then null when a.peran = 'admin' and nullif(p_isi->>'guru', '') is not null then (p_isi->>'guru')::bigint else a.id end;
  select coalesce(json_agg(x order by x.tanggal, x.urut), '[]'), count(*) into j, n from (select p.id, p.tanggal, p.jam, private.pj_urut_jam(p.jam) urut, p.kelas, p.mapel, p.materi, p.kegiatan, p.catatan, k.nama guru, (select count(*) from public.pj_presensi r where r.pertemuan_id = p.id) siswa, (select count(*) from public.pj_presensi r where r.pertemuan_id = p.id and r.status in ('Hadir','Terlambat')) hadir,
      (select string_agg(s.nama || ' (' || left(r.status, 1) || ')', ', ' order by lower(s.nama)) from public.pj_presensi r join public.pj_siswa s on s.id = r.siswa_id where r.pertemuan_id = p.id and r.status in ('Sakit','Izin','Alpa')) absen
    from public.pj_pertemuan p join public.pj_akun k on k.id = p.guru_id where (g is null or p.guru_id = g) and p.tanggal between coalesce((p_isi->>'dari')::date, '2000-01-01') and coalesce((p_isi->>'sampai')::date, '2100-01-01') and (kl is null or p.kelas = kl) and (mp is null or p.mapel = mp) order by p.tanggal desc limit 1000) x;
  return json_build_object('ok', true, 'jumlah', n, 'baris', j);
exception when invalid_text_representation or invalid_datetime_format or datetime_field_overflow then return json_build_object('ok', false, 'pesan', 'Format tanggal salah.');
end $f$;

-- rekap per siswa. cara 'hari' = untuk rapor: hadir di salah satu pertemuan berarti hadir hari itu; bila tidak hadir sama sekali, urutannya Sakit, Izin, lalu Alpa
create or replace function private.pj_rekap_hitung(kl text, mp text, hr boolean, d1 date, d2 date) returns json language plpgsql stable set search_path = '' as $f$
declare j json; t json; n int; m int; z date;
begin
  select count(distinct tanggal), count(*), max(tanggal) into n, m, z from public.pj_pertemuan p where p.kelas = kl and p.tanggal between d1 and d2 and (mp is null or p.mapel = mp);
  with r as (select x.siswa_id, p.id, p.tanggal, x.status from public.pj_presensi x join public.pj_pertemuan p on p.id = x.pertemuan_id join public.pj_siswa s on s.id = x.siswa_id where s.kelas = kl and p.tanggal between d1 and d2 and (mp is null or p.mapel = mp)),
    h as (select siswa_id, case when not hr then min(status) when bool_or(status = 'Hadir') then 'Hadir' when bool_or(status = 'Terlambat') then 'Terlambat' when bool_or(status = 'Sakit') then 'Sakit' when bool_or(status = 'Izin') then 'Izin' else 'Alpa' end st from r group by siswa_id, case when hr then tanggal::text else id::text end),
    b as (select s.id, s.nama, s.nis, count(*) filter (where h.st = 'Hadir') "Hadir", count(*) filter (where h.st = 'Terlambat') "Terlambat", count(*) filter (where h.st = 'Sakit') "Sakit", count(*) filter (where h.st = 'Izin') "Izin", count(*) filter (where h.st = 'Alpa') "Alpa" from public.pj_siswa s left join h on h.siswa_id = s.id where s.kelas = kl and s.aktif is not false group by s.id, s.nama, s.nis)
  select coalesce(json_agg(b order by lower(b.nama)), '[]'), json_build_object('Hadir', coalesce(sum("Hadir"), 0)::int, 'Terlambat', coalesce(sum("Terlambat"), 0)::int, 'Sakit', coalesce(sum("Sakit"), 0)::int, 'Izin', coalesce(sum("Izin"), 0)::int, 'Alpa', coalesce(sum("Alpa"), 0)::int) into j, t from b;
  return json_build_object('ok', true, 'hari', n, 'pertemuan', m, 'terakhir', z, 'baris', j, 'total', t);
end $f$;
create or replace function public.pj_rekap(p_token text, p_isi jsonb) returns json language plpgsql security definer set search_path = '' as $f$
declare a public.pj_akun := private.pj_sesi(p_token, array['admin','guru']); kl text := private.pj_rapi(p_isi->>'kelas');
begin
  if not private.pj_boleh_kelas(a, kl) then return private.pj_tolak_kelas(); end if;
  return private.pj_rekap_hitung(kl, nullif(p_isi->>'mapel', ''), coalesce(p_isi->>'cara', 'hari') <> 'pertemuan', coalesce((p_isi->>'dari')::date, '2000-01-01'), coalesce((p_isi->>'sampai')::date, '2100-01-01'));
exception when invalid_text_representation or invalid_datetime_format or datetime_field_overflow then return json_build_object('ok', false, 'pesan', 'Format tanggal salah.');
end $f$;

-- absensi otomatis di Rapor SD. Rapor masuk dengan akun Firebase, jadi ia memakai kunci baca-saja, bukan sesi guru.
-- Admin membuat kuncinya sekali dari Rapor SD; kunci hanya bisa membaca jumlah sakit, izin, dan alpa per kelas. Di sini hanya sidiknya yang disimpan.
create table if not exists public.pj_kunci_rapor (id int primary key default 1 check (id = 1), hash text not null, dibuat timestamptz not null default now(), oleh bigint, terakhir timestamptz);
alter table public.pj_kunci_rapor enable row level security;
revoke all on public.pj_kunci_rapor from public, anon, authenticated;
create or replace function public.pj_rapor_sambung(p_token text) returns json language plpgsql security definer set search_path = '' as $f$
declare a public.pj_akun := private.pj_sesi(p_token, array['admin']); k text := encode(extensions.gen_random_bytes(32), 'hex');
begin
  insert into public.pj_kunci_rapor(id, hash, oleh) values (1, encode(sha256(convert_to(k, 'UTF8')), 'hex'), a.id) on conflict (id) do update set hash = excluded.hash, oleh = excluded.oleh, dibuat = now(), terakhir = null;
  perform private.pj_catat(a, 'absensi otomatis dinyalakan', 'Rapor SD', null); return json_build_object('ok', true, 'kunci', k);
end $f$;
create or replace function public.pj_rapor_putus(p_token text) returns json language plpgsql security definer set search_path = '' as $f$
declare a public.pj_akun := private.pj_sesi(p_token, array['admin']);
begin delete from public.pj_kunci_rapor where id = 1; perform private.pj_catat(a, 'absensi otomatis dimatikan', 'Rapor SD', null); return json_build_object('ok', true); end $f$;
create or replace function public.pj_rapor_absensi(p_kunci text, p_isi jsonb) returns json language plpgsql security definer set search_path = '' as $f$
declare kl text := private.pj_rapi(p_isi->>'kelas'); r json;
begin
  if not exists (select 1 from public.pj_kunci_rapor where id = 1 and hash = encode(sha256(convert_to(coalesce(p_kunci, ''), 'UTF8')), 'hex')) then return json_build_object('ok', false, 'putus', true, 'pesan', 'Sambungan ke Presensi dan Jurnal sudah dimatikan.'); end if;
  update public.pj_kunci_rapor set terakhir = now() where id = 1 and (terakhir is null or terakhir < now() - interval '10 minutes');
  if kl is null or p_isi->>'dari' is null or p_isi->>'sampai' is null then return json_build_object('ok', false, 'pesan', 'Kelas dan tanggal wajib diisi.'); end if;
  r := private.pj_rekap_hitung(kl, null, true, (p_isi->>'dari')::date, (p_isi->>'sampai')::date);
  return json_build_object('ok', true, 'hari', r->'hari', 'terakhir', r->'terakhir', 'baris', (select coalesce(json_agg(json_build_object('nama', e->'nama', 'nis', e->'nis', 's', e->'Sakit', 'i', e->'Izin', 'a', e->'Alpa')), '[]') from json_array_elements(r->'baris') e));
exception when invalid_text_representation or invalid_datetime_format or datetime_field_overflow then return json_build_object('ok', false, 'pesan', 'Format tanggal salah.');
end $f$;

-- daftar hadir: siswa x pertemuan
create or replace function public.pj_daftar_hadir(p_token text, p_isi jsonb) returns json language plpgsql security definer set search_path = '' as $f$
declare a public.pj_akun := private.pj_sesi(p_token, array['admin','guru']); kl text := private.pj_rapi(p_isi->>'kelas'); mp text := nullif(p_isi->>'mapel', ''); ids bigint[]; d1 date := coalesce((p_isi->>'dari')::date, '2000-01-01'); d2 date := coalesce((p_isi->>'sampai')::date, '2100-01-01');
begin
  if not private.pj_boleh_kelas(a, kl) then return private.pj_tolak_kelas(); end if;
  select array_agg(id order by tanggal, urut) into ids from (select id, tanggal, private.pj_urut_jam(jam) urut from public.pj_pertemuan where kelas = kl and tanggal between d1 and d2 and (mp is null or mapel = mp) order by 2, 3 limit 200) x; ids := coalesce(ids, '{}');
  return json_build_object('ok', true, 'jumlah', cardinality(ids), 'pertemuan', (select coalesce(json_agg(json_build_object('id', id, 'tanggal', tanggal, 'jam', jam, 'mapel', mapel, 'materi', materi) order by tanggal, private.pj_urut_jam(jam)), '[]') from public.pj_pertemuan where id = any (ids)),
    'siswa', (select coalesce(json_agg(json_build_object('nama', s.nama, 'nis', s.nis, 's', (select coalesce(json_object_agg(r.pertemuan_id, r.status), '{}') from public.pj_presensi r where r.siswa_id = s.id and r.pertemuan_id = any (ids))) order by lower(s.nama)), '[]') from public.pj_siswa s where s.kelas = kl and s.aktif is not false));
exception when invalid_text_representation or invalid_datetime_format or datetime_field_overflow then return json_build_object('ok', false, 'pesan', 'Format tanggal salah.');
end $f$;

select private.thb_hak('pj_');
