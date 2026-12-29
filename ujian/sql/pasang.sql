-- Ujian THB 1.1.0 - jalankan dengan apply_migration setelah inti keamanan (thb_inti.sql) terpasang. Aman diulang.
select private.thb_pasang('pj_', 'Ujian THB');
select private.thb_tabel('pj_', $spek${"nama": "siswa", "urut": "nama", "kolom": [{"nama": "nis", "judul": "NIS", "maks": 20, "unik": true, "bantuan": "Boleh kosong. Bila diisi, dipakai untuk mencocokkan dengan Rapor SD"}, {"nama": "nisn", "judul": "NISN", "maks": 20, "unik": true, "sembunyi": true, "bantuan": "Boleh kosong. Dipakai Rapor SD"}, {"nama": "nama", "wajib": true, "maks": 120}, {"nama": "kelas", "wajib": true, "maks": 12, "saring": true, "bantuan": "Misalnya 4A atau 7B"}, {"nama": "agama", "judul": "Agama", "jenis": "pilihan", "isi": ["Islam", "Kristen", "Katolik", "Hindu", "Buddha", "Khonghucu"], "sembunyi": true, "bantuan": "Untuk pelajaran agama di Rapor SD dan Kelas Juara"}, {"nama": "aktif", "jenis": "ya_tidak", "bawaan": true, "bantuan": "Pilih Tidak untuk siswa yang pindah atau lulus"}], "hak": {"admin": "lihat tambah ubah hapus", "guru": "lihat"}, "batas": {"guru": "kelas"}}$spek$::jsonb);
-- khusus.sql - Ujian THB: ujian berwaktu dari Bank Soal atau soal sendiri. pj_ = awalan aplikasi (sama dengan Presensi dan Jurnal).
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

-- ==================================================================== TABEL
create table if not exists public.pj_ujian (
  id bigint generated always as identity primary key, judul text not null check (char_length(trim(judul)) between 1 and 160), jenis text not null default 'Ulangan' check (jenis in ('Latihan','Ulangan','Tengah semester','Akhir semester','Simulasi TKA')),
  mapel text not null check (char_length(trim(mapel)) between 1 and 60), kelas text[] not null default '{}', durasi int not null default 60 check (durasi between 5 and 240), mulai timestamptz, selesai timestamptz,
  acak_soal boolean not null default true, acak_opsi boolean not null default true, bs_sebagian boolean not null default false, nilai_tampil text not null default 'tutup' check (nilai_tampil in ('tutup','langsung','tidak')), pembahasan boolean not null default false,
  token text, kktp int not null default 70 check (kktp between 0 and 100), petunjuk text check (char_length(petunjuk) <= 2000), terbit boolean not null default false,
  oleh bigint not null references public.pj_akun(id) on delete restrict, dibuat timestamptz not null default now(), diubah timestamptz not null default now());
alter table public.pj_ujian enable row level security;
create index if not exists ix_pj_ujian_oleh on public.pj_ujian (oleh);
create table if not exists public.pj_ujian_soal (
  id bigint generated always as identity primary key, ujian_id bigint not null references public.pj_ujian(id) on delete cascade, urutan int not null default 0, jenis text not null check (jenis in ('pg','bs','isian','uraian')),
  soal text not null check (char_length(trim(soal)) between 1 and 6000), opsi jsonb not null default '[]', kunci text not null default '' check (char_length(kunci) <= 2000), bobot numeric not null default 1 check (bobot between 0.25 and 20),
  materi text, gambar text check (gambar is null or gambar ~ '^web-[A-Za-z0-9-]{1,36}$' or (gambar ~ '^data:image/(png|jpeg|webp);base64,[A-Za-z0-9+/=]+$' and char_length(gambar) <= 260000)), bacaan_judul text, bacaan text check (char_length(bacaan) <= 12000), bacaan_gambar text, asal text);
alter table public.pj_ujian_soal enable row level security;
create index if not exists ix_pj_ujian_soal on public.pj_ujian_soal (ujian_id, urutan);
create table if not exists public.pj_ujian_kerja (
  id bigint generated always as identity primary key, ujian_id bigint not null references public.pj_ujian(id) on delete cascade, siswa_id bigint not null references public.pj_siswa(id) on delete restrict, mulai timestamptz not null default now(), batas timestamptz not null, kumpul timestamptz, cara text,
  urutan bigint[] not null, opsi_urut jsonb not null default '{}', jawaban jsonb not null default '{}', ragu jsonb not null default '[]', pindah int not null default 0, terakhir timestamptz not null default now(), manual jsonb not null default '{}', skor jsonb not null default '{}', nilai numeric, perlu_nilai boolean not null default false,
  unique (ujian_id, siswa_id));
alter table public.pj_ujian_kerja enable row level security;
create index if not exists ix_pj_ujian_kerja_siswa on public.pj_ujian_kerja (siswa_id);
revoke all on public.pj_ujian, public.pj_ujian_soal, public.pj_ujian_kerja from public, anon, authenticated;

-- ==================================================================== PENILAIAN (aturan sama dengan Kelas Juara)
create or replace function private.pj_norm(s text) returns text language plpgsql immutable set search_path = '' as $f$
declare r text := coalesce(s, ''); r2 text;
begin
  r := regexp_replace(r, '\[([^\[\]|]+)\|[^\[\]|]+\]', '\1', 'g'); r := regexp_replace(r, '(\d)\s*\{', '\1 {', 'g'); r := regexp_replace(r, '\{\s*([^{}/]+?)\s*/\s*([^{}/]+?)\s*\}', '\1/\2', 'g'); r := translate(r, '−–—×÷' || chr(160) || chr(8201), '---x:  ');
  r := lower(btrim(r)); r := regexp_replace(r, '\s+', ' ', 'g'); r := regexp_replace(r, '\s*/\s*', '/', 'g');
  r2 := regexp_replace(r, '^["''“”‘’«»]+|["''“”‘’«»]+$', '', 'g'); if btrim(r2) <> '' then r := r2; end if; r2 := regexp_replace(r, '[\s.!?。！？,，]+$', ''); if btrim(r2) <> '' then r := r2; end if; return btrim(r);
end $f$;
create or replace function private.pj_angka(s text) returns numeric language plpgsql immutable set search_path = '' as $f$
declare r text := regexp_replace(replace(coalesce(s, ''), ' ', ''), '^rp\.?', '');
begin
  if r ~ '^-?\d{1,3}(\.\d{3})+(,\d+)?$' then r := replace(replace(r, '.', ''), ',', '.'); elsif r ~ '^-?\d+,\d+$' then r := replace(r, ',', '.'); elsif r !~ '^-?\d+(\.\d+)?$' then return null; end if; return r::numeric;
exception when others then return null; end $f$;
create or replace function private.pj_sama(p_kunci text, p_jawab text) returns boolean language plpgsql immutable set search_path = '' as $f$
declare x text := private.pj_norm(p_kunci); y text := private.pj_norm(p_jawab); mx text[]; my text[]; nx numeric; ny numeric; lx text[]; ly text[];
begin
  if x = '' or y = '' then return false; end if; if x = y then return true; end if; if x ~ '[一-鿿]' and replace(x, ' ', '') = replace(y, ' ', '') then return true; end if;
  mx := regexp_match(x, '^(rp\.? ?)?(-?[0-9][0-9.,]*)\s*([a-z%°²³][a-z0-9²³]*)?$'); my := regexp_match(y, '^(rp\.? ?)?(-?[0-9][0-9.,]*)\s*([a-z%°²³][a-z0-9²³]*)?$');
  if mx is not null and my is not null then nx := private.pj_angka(mx[2]); ny := private.pj_angka(my[2]); if nx is not null and ny is not null and nx = ny and (mx[3] is null or my[3] is null or mx[3] = my[3]) then return true; end if; end if;
  if x ~ ', ' then
    lx := regexp_split_to_array(regexp_replace(x, ',?\s+dan\s+', ', ', 'g'), '\s*,\s*');
    if not exists (select 1 from unnest(lx) t where private.pj_angka(t) is null) then ly := regexp_split_to_array(regexp_replace(y, '\s+dan\s+', ' ', 'g'), '[,;\s]+'); return (select array_agg(private.pj_angka(t) order by private.pj_angka(t)) from unnest(lx) t) = (select array_agg(private.pj_angka(t) order by private.pj_angka(t)) from unnest(ly) t where t <> '');
    else ly := regexp_split_to_array(regexp_replace(y, ',?\s+dan\s+', ', ', 'g'), '\s*[,;]\s*'); return (select array_agg(btrim(t) order by btrim(t)) from unnest(lx) t) = (select array_agg(btrim(t) order by btrim(t)) from unnest(ly) t where btrim(t) <> ''); end if;
  end if; return false;
end $f$;
create or replace function private.pj_sama_alt(p_kunci text, p_jawab text) returns boolean language plpgsql immutable set search_path = '' as $f$
declare alts text[] := '{}'; m text[]; a text; b text; jw text[] := array[p_jawab];
begin
  alts := alts || btrim(regexp_replace(p_kunci, '\s*\([^()]*\)', '', 'g')) || btrim(p_kunci); for m in select regexp_matches(p_kunci, '\(([^()]*)\)', 'g') loop alts := alts || btrim(regexp_replace(m[1], '^\s*(sama dengan|atau|yaitu|=)\s*', '', 'i')); end loop;
  if p_jawab ~ '\([^()]*\)' then jw := jw || btrim(regexp_replace(p_jawab, '\s*\([^()]*\)', '', 'g')); end if;
  foreach a in array alts loop foreach b in array regexp_split_to_array(a, '\s+atau\s+', 'i') loop if btrim(b) <> '' and (private.pj_sama(b, jw[1]) or (cardinality(jw) > 1 and private.pj_sama(b, jw[2]))) then return true; end if; end loop; end loop; return false;
end $f$;
-- "(1) Benar, (2) Tidak Sesuai" atau "B;S" -> {B,S}
create or replace function private.pj_kode_bs(t text) returns text[] language plpgsql immutable set search_path = '' as $f$
begin
  if t ~* '^\s*[bs]\s*([;,]\s*[bs]\s*)*$' then return regexp_split_to_array(upper(regexp_replace(t, '\s', '', 'g')), '[;,]'); end if;
  return (select coalesce(array_agg(case when (m[1] is not null) = (lower(m[2]) = 'salah') then 'B' else 'S' end order by o), '{}') from regexp_matches(coalesce(t, ''), '\y(?:(tidak|bukan)\s+)?(benar|salah|sesuai|fakta)\y', 'gi') with ordinality x(m, o));
end $f$;
-- 0..1; null = uraian yang belum dinilai guru
create or replace function private.pj_skor(p_jenis text, p_kunci text, p_jawab text, p_sebagian boolean) returns numeric language plpgsql immutable set search_path = '' as $f$
declare k text; ks text[]; js text[]; n int; bn int := 0; i int;
begin
  if coalesce(btrim(regexp_replace(p_jawab, '[;\s]+', '', 'g')), '') = '' then return 0; end if;
  if p_jenis = 'pg' then return case when lower(btrim(p_jawab)) = lower(btrim(p_kunci)) then 1 else 0 end; end if;
  if p_jenis = 'uraian' then return null; end if;
  if p_jenis = 'bs' then ks := private.pj_kode_bs(p_kunci); js := string_to_array(p_jawab, ';'); n := cardinality(ks); if n = 0 then return 0; end if; for i in 1..n loop if js[i] = ks[i] then bn := bn + 1; end if; end loop; return case when p_sebagian then round(bn::numeric / n, 4) when bn = n then 1 else 0 end; end if;
  k := btrim(regexp_replace(p_kunci, '\s*\([^()]*\)', '', 'g'));
  if position(';' in k) > 0 then ks := regexp_split_to_array(k, '\s*;\s*'); js := regexp_split_to_array(btrim(p_jawab), '\s*;\s*'); if cardinality(js) <> cardinality(ks) then js := regexp_split_to_array(btrim(p_jawab), '\s*[,;]\s*'); end if; if cardinality(js) <> cardinality(ks) then return 0; end if;
    for i in 1..cardinality(ks) loop if not private.pj_sama_alt(ks[i], js[i]) then return 0; end if; end loop; return 1; end if;
  return case when private.pj_sama_alt(p_kunci, p_jawab) then 1 else 0 end;
end $f$;
create or replace function private.pj_hitung(p_kerja bigint) returns void language plpgsql set search_path = '' as $f$
declare w public.pj_ujian_kerja; u public.pj_ujian; s record; o jsonb := '{}'; v numeric; a numeric := 0; b numeric := 0; perlu boolean := false;
begin
  select * into w from public.pj_ujian_kerja where id = p_kerja; select * into u from public.pj_ujian where id = w.ujian_id;
  for s in select id, jenis, kunci, bobot from public.pj_ujian_soal where ujian_id = u.id loop
    v := case when s.jenis = 'uraian' and w.manual ? s.id::text then (w.manual->>s.id::text)::numeric else private.pj_skor(s.jenis, s.kunci, w.jawaban->>s.id::text, u.bs_sebagian) end;
    if v is null then perlu := true; end if; o := o || jsonb_build_object(s.id::text, v); a := a + coalesce(v, 0) * s.bobot; b := b + s.bobot;
  end loop;
  update public.pj_ujian_kerja set skor = o, nilai = case when b > 0 then round(a / b * 100, 1) else 0 end, perlu_nilai = perlu where id = p_kerja;
end $f$;
-- menutup pekerjaan yang waktunya habis (siswa menutup peramban, listrik mati, dan sebagainya)
create or replace function private.pj_tutup(p_ujian bigint default null, p_siswa bigint default null) returns void language plpgsql set search_path = '' as $f$
declare r record; begin
  for r in update public.pj_ujian_kerja set kumpul = batas, cara = 'waktu' where kumpul is null and batas < clock_timestamp() - interval '45 seconds' and (p_ujian is null or ujian_id = p_ujian) and (p_siswa is null or siswa_id = p_siswa) returning id loop perform private.pj_hitung(r.id); end loop; end $f$;

-- ==================================================================== GURU: UJIAN
create or replace function private.pj_milik(a public.pj_akun, p_id bigint) returns public.pj_ujian language plpgsql stable set search_path = '' as $f$
declare u public.pj_ujian; begin select * into u from public.pj_ujian where id = p_id and (a.peran = 'admin' or oleh = a.id); if not found then raise exception 'TIDAK_BERHAK'; end if; return u; end $f$;
create or replace function private.pj_dipakai(p_id bigint) returns boolean language sql stable set search_path = '' as $f$ select exists (select 1 from public.pj_ujian_kerja where ujian_id = p_id) $f$;
create or replace function private.pj_ujian_json(u public.pj_ujian) returns jsonb language sql stable set search_path = '' as $f$
  select to_jsonb(u) || jsonb_build_object('guru', (select nama from public.pj_akun where id = u.oleh), 'jumlah', (select count(*) from public.pj_ujian_soal s where s.ujian_id = u.id), 'dipakai', private.pj_dipakai(u.id), 'mengerjakan', (select count(*) from public.pj_ujian_kerja k where k.ujian_id = u.id and k.kumpul is null), 'selesai_kerja', (select count(*) from public.pj_ujian_kerja k where k.ujian_id = u.id and k.kumpul is not null), 'perlu_nilai', (select count(*) from public.pj_ujian_kerja k where k.ujian_id = u.id and k.kumpul is not null and k.perlu_nilai),
    'peserta', (select count(*) from public.pj_siswa s where s.aktif is not false and s.kelas = any (u.kelas)), 'keadaan', case when not u.terbit then 'Draf' when now() < u.mulai then 'Terjadwal' when now() <= u.selesai then 'Berlangsung' else 'Selesai' end) $f$;

create or replace function public.pj_uji_pilihan(p_token text) returns json language plpgsql security definer set search_path = '' as $f$
declare a public.pj_akun := private.pj_sesi(p_token, array['admin','guru']); mp json := '[]';
begin
  if to_regclass('bank.soal') is not null then execute 'select coalesce(json_agg(m order by m), ''[]'') from (select distinct mapel m from bank.soal) x' into mp; end if;
  return json_build_object('ok', true, 'kelas', (select coalesce(json_agg(json_build_object('nama', k, 'siswa', n, 'akun', c) order by substring(k from '^\d+')::int nulls last, k), '[]') from (select kelas k, count(*) n, count(akun_id) c from public.pj_siswa where aktif is not false and private.pj_boleh_kelas(a, kelas) group by kelas) x),
    'mapel_bank', mp, 'mapel', (select coalesce(json_agg(m order by m), '[]') from (select distinct mapel m from public.pj_ujian where a.peran = 'admin' or oleh = a.id) x), 'sekarang', now());
end $f$;
create or replace function public.pj_uji_daftar(p_token text) returns json language plpgsql security definer set search_path = '' as $f$
declare a public.pj_akun := private.pj_sesi(p_token, array['admin','guru']);
begin perform private.pj_tutup(); return json_build_object('ok', true, 'baris', (select coalesce(json_agg(private.pj_ujian_json(u) order by coalesce(u.mulai, u.dibuat) desc), '[]') from (select * from public.pj_ujian where a.peran = 'admin' or oleh = a.id order by coalesce(mulai, dibuat) desc limit 300) u)); end $f$;
create or replace function public.pj_uji_buka(p_token text, p_id bigint) returns json language plpgsql security definer set search_path = '' as $f$
declare a public.pj_akun := private.pj_sesi(p_token, array['admin','guru']); u public.pj_ujian := private.pj_milik(a, p_id);
begin perform private.pj_tutup(u.id); return json_build_object('ok', true, 'ujian', private.pj_ujian_json(u), 'soal', (select coalesce(json_agg(to_jsonb(s) order by s.urutan, s.id), '[]') from public.pj_ujian_soal s where s.ujian_id = u.id)); end $f$;

create or replace function public.pj_uji_simpan(p_token text, p_isi jsonb) returns json language plpgsql security definer set search_path = '' as $f$
declare a public.pj_akun := private.pj_sesi(p_token, array['admin','guru']); u public.pj_ujian; r public.pj_ujian; ks text[]; x text; n int; bs boolean; baru boolean := p_isi->>'id' is null;
begin
  if baru then r.jenis := 'Ulangan'; r.durasi := 60; r.acak_soal := true; r.acak_opsi := true; r.bs_sebagian := false; r.nilai_tampil := 'tutup'; r.pembahasan := false; r.kktp := 70; r.terbit := false; r.kelas := '{}'; else u := private.pj_milik(a, (p_isi->>'id')::bigint); r := u; end if;
  bs := u.bs_sebagian; r := jsonb_populate_record(r, p_isi - array['id','oleh','dibuat','diubah','kelas','token']);
  if p_isi ? 'kelas' then select coalesce(array_agg(distinct k), '{}') into ks from (select private.pj_rapi(v) k from jsonb_array_elements_text(p_isi->'kelas') v) q where k is not null; foreach x in array ks loop if not private.pj_boleh_kelas(a, x) and not coalesce(x = any (u.kelas), false) then return private.pj_tolak_kelas(); end if; end loop; r.kelas := ks; end if;
  if p_isi ? 'pakai_token' then r.token := case when (p_isi->>'pakai_token')::boolean then coalesce(u.token, (select string_agg(substr('ABCDEFGHJKLMNPQRSTUVWXYZ', 1 + get_byte(extensions.gen_random_bytes(1), 0) % 24, 1), '') from generate_series(1, 5))) end; end if;
  if r.selesai <= r.mulai then return json_build_object('ok', false, 'pesan', 'Waktu selesai harus sesudah waktu mulai.'); end if;
  if r.terbit then
    select count(*) into n from public.pj_ujian_soal where ujian_id = u.id; if coalesce(n, 0) = 0 then return json_build_object('ok', false, 'pesan', 'Belum ada soal. Isi soalnya dulu, lalu terbitkan.'); end if;
    if cardinality(r.kelas) = 0 then return json_build_object('ok', false, 'pesan', 'Pilih kelas pesertanya dulu.'); end if; if r.mulai is null or r.selesai is null then return json_build_object('ok', false, 'pesan', 'Isi waktu mulai dan selesai dulu.'); end if;
  elsif u.terbit and private.pj_dipakai(u.id) then return json_build_object('ok', false, 'pesan', 'Ujian yang sudah dikerjakan siswa tidak bisa dijadikan draf lagi.'); end if;
  if baru then insert into public.pj_ujian(judul, jenis, mapel, kelas, durasi, mulai, selesai, acak_soal, acak_opsi, bs_sebagian, nilai_tampil, pembahasan, token, kktp, petunjuk, terbit, oleh) values (trim(r.judul), r.jenis, trim(r.mapel), r.kelas, r.durasi, r.mulai, r.selesai, r.acak_soal, r.acak_opsi, r.bs_sebagian, r.nilai_tampil, r.pembahasan, r.token, r.kktp, nullif(trim(r.petunjuk), ''), false, a.id) returning * into u; perform private.pj_catat(a, 'ujian dibuat', u.id::text, jsonb_build_object('judul', u.judul));
  else update public.pj_ujian set judul = trim(r.judul), jenis = r.jenis, mapel = trim(r.mapel), kelas = r.kelas, durasi = r.durasi, mulai = r.mulai, selesai = r.selesai, acak_soal = r.acak_soal, acak_opsi = r.acak_opsi, bs_sebagian = r.bs_sebagian, nilai_tampil = r.nilai_tampil, pembahasan = r.pembahasan, token = r.token, kktp = r.kktp, petunjuk = nullif(trim(r.petunjuk), ''), terbit = r.terbit, diubah = now() where id = u.id;
    perform private.pj_catat(a, case when r.terbit and not u.terbit then 'ujian diterbitkan' else 'ujian diubah' end, u.id::text); if r.bs_sebagian is distinct from bs then perform private.pj_hitung(id) from public.pj_ujian_kerja where ujian_id = u.id and kumpul is not null; end if; end if;
  return json_build_object('ok', true, 'id', u.id);
exception when check_violation or not_null_violation then return json_build_object('ok', false, 'pesan', 'Isian belum lengkap: periksa judul, mata pelajaran, dan durasi (5 sampai 240 menit).'); when invalid_text_representation or invalid_datetime_format or datetime_field_overflow or numeric_value_out_of_range then return json_build_object('ok', false, 'pesan', 'Format angka atau waktu salah.');
end $f$;
create or replace function public.pj_uji_hapus(p_token text, p_id bigint, p_sandi text default null) returns json language plpgsql security definer set search_path = '' as $f$
declare a public.pj_akun := private.pj_sesi(p_token, array['admin','guru']); u public.pj_ujian := private.pj_milik(a, p_id); m text;
begin
  if private.pj_dipakai(u.id) then m := private.pj_konfirmasi(a, p_sandi); if m is not null then return json_build_object('ok', false, 'konfirmasi', true, 'pesan', m); end if; end if;
  perform private.pj_catat(a, 'ujian dihapus', u.id::text, jsonb_build_object('judul', u.judul, 'nilai', (select jsonb_object_agg(s.nama || ' ' || s.kelas, k.nilai) from public.pj_ujian_kerja k join public.pj_siswa s on s.id = k.siswa_id where k.ujian_id = u.id))); delete from public.pj_ujian where id = u.id; return json_build_object('ok', true);
end $f$;
create or replace function public.pj_uji_salin(p_token text, p_id bigint) returns json language plpgsql security definer set search_path = '' as $f$
declare a public.pj_akun := private.pj_sesi(p_token, array['admin','guru']); u public.pj_ujian := private.pj_milik(a, p_id); i bigint;
begin
  insert into public.pj_ujian(judul, jenis, mapel, kelas, durasi, acak_soal, acak_opsi, bs_sebagian, nilai_tampil, pembahasan, kktp, petunjuk, oleh) values (left('Salinan ' || u.judul, 160), u.jenis, u.mapel, '{}', u.durasi, u.acak_soal, u.acak_opsi, u.bs_sebagian, u.nilai_tampil, u.pembahasan, u.kktp, u.petunjuk, a.id) returning id into i;
  insert into public.pj_ujian_soal(ujian_id, urutan, jenis, soal, opsi, kunci, bobot, materi, gambar, bacaan_judul, bacaan, bacaan_gambar, asal) select i, urutan, jenis, soal, opsi, kunci, bobot, materi, gambar, bacaan_judul, bacaan, bacaan_gambar, asal from public.pj_ujian_soal where ujian_id = u.id;
  perform private.pj_catat(a, 'ujian disalin', i::text); return json_build_object('ok', true, 'id', i);
end $f$;

-- ==================================================================== GURU: SOAL
create or replace function private.pj_buka_soal(u public.pj_ujian) returns json language sql stable set search_path = '' as $f$ select case when private.pj_dipakai(u.id) then json_build_object('ok', false, 'pesan', 'Ujian ini sudah dikerjakan siswa, jadi soalnya terkunci. Kunci jawaban dan bobot masih bisa diperbaiki.') when (select count(*) from public.pj_ujian_soal where ujian_id = u.id) >= 150 then json_build_object('ok', false, 'pesan', 'Paling banyak 150 soal dalam satu ujian.') end $f$;
-- memeriksa dan merapikan satu soal; mengembalikan pesan kesalahan atau null
create or replace function private.pj_cek_soal(s public.pj_ujian_soal) returns text language plpgsql immutable set search_path = '' as $f$
declare n int := case when jsonb_typeof(s.opsi) = 'array' then jsonb_array_length(s.opsi) else 0 end; b int;
begin
  if coalesce(trim(s.soal), '') = '' then return 'Soal belum ditulis.'; end if;
  if s.jenis = 'pg' then if n not between 2 and 5 or exists (select 1 from jsonb_array_elements_text(s.opsi) x where trim(x) = '') then return 'Pilihan ganda perlu 2 sampai 5 pilihan yang terisi.'; end if; if s.kunci !~ '^[a-e]$' or ascii(s.kunci) - 96 > n then return 'Kunci harus huruf pilihan yang ada, misalnya B.'; end if;
  elsif s.jenis = 'bs' then select count(*) into b from regexp_matches(s.soal, '^\s*\(\d{1,2}\)\s*\S', 'gn'); if b = 0 then return 'Tulis pernyataan Benar/Salah di baris yang diawali (1), (2), dan seterusnya.'; end if; if cardinality(private.pj_kode_bs(s.kunci)) <> b then return 'Kunci Benar/Salah harus sebanyak pernyataannya, misalnya B;S;B.'; end if;
  elsif s.jenis = 'isian' and trim(s.kunci) = '' then return 'Kunci isian belum diisi.'; elsif s.jenis is null then return 'Jenis soal belum dipilih.'; end if;
  return null;
end $f$;
create or replace function public.pj_uji_soal_simpan(p_token text, p_isi jsonb) returns json language plpgsql security definer set search_path = '' as $f$
declare a public.pj_akun := private.pj_sesi(p_token, array['admin','guru']); s public.pj_ujian_soal; u public.pj_ujian; m text; kunci_saja boolean; j json; n int := 0;
begin
  if p_isi->>'id' is not null then select * into s from public.pj_ujian_soal where id = (p_isi->>'id')::bigint; if not found then raise exception 'TIDAK_BERHAK'; end if; u := private.pj_milik(a, s.ujian_id); kunci_saja := private.pj_dipakai(u.id);
  else u := private.pj_milik(a, (p_isi->>'ujian_id')::bigint); j := private.pj_buka_soal(u); if j is not null then return j; end if; kunci_saja := false; s.bobot := 1; s.opsi := '[]'; s.kunci := ''; end if;
  s := jsonb_populate_record(s, case when kunci_saja then (select coalesce(jsonb_object_agg(key, value), '{}') from jsonb_each(p_isi) where key in ('kunci','bobot')) else p_isi - array['id','ujian_id','urutan','asal'] end);
  s.kunci := trim(coalesce(s.kunci, '')); if s.jenis = 'pg' then s.kunci := lower(s.kunci); else s.opsi := '[]'; end if; s.gambar := nullif(s.gambar, ''); s.bacaan := nullif(trim(s.bacaan), ''); s.bacaan_judul := case when s.bacaan is not null then left(nullif(trim(s.bacaan_judul), ''), 200) end; s.materi := left(nullif(trim(s.materi), ''), 120);
  m := private.pj_cek_soal(s); if m is not null then return json_build_object('ok', false, 'pesan', m); end if;
  if s.id is null then insert into public.pj_ujian_soal(ujian_id, urutan, jenis, soal, opsi, kunci, bobot, materi, gambar, bacaan_judul, bacaan) values (u.id, (select coalesce(max(urutan), 0) + 1 from public.pj_ujian_soal where ujian_id = u.id), s.jenis, trim(s.soal), s.opsi, s.kunci, s.bobot, s.materi, s.gambar, s.bacaan_judul, s.bacaan) returning id into s.id;
  else update public.pj_ujian_soal set jenis = s.jenis, soal = trim(s.soal), opsi = s.opsi, kunci = s.kunci, bobot = s.bobot, materi = s.materi, gambar = s.gambar, bacaan_judul = s.bacaan_judul, bacaan = s.bacaan where id = s.id; end if;
  if kunci_saja then select count(*) into n from (select private.pj_hitung(id) from public.pj_ujian_kerja where ujian_id = u.id and kumpul is not null) x; perform private.pj_catat(a, 'kunci diperbaiki', s.id::text, jsonb_build_object('ujian', u.id, 'kunci', s.kunci, 'bobot', s.bobot, 'dinilai_ulang', n)); end if;
  return json_build_object('ok', true, 'id', s.id, 'dinilai_ulang', n);
exception when check_violation or not_null_violation then return json_build_object('ok', false, 'pesan', 'Soal belum lengkap, terlalu panjang, atau gambarnya terlalu besar.'); when invalid_text_representation or numeric_value_out_of_range then return json_build_object('ok', false, 'pesan', 'Format isian salah.');
end $f$;
create or replace function public.pj_uji_soal_impor(p_token text, p_ujian bigint, p_baris jsonb) returns json language plpgsql security definer set search_path = '' as $f$
declare x jsonb; h json; n int := 0; no int := 0; g jsonb := '[]';
begin
  perform private.pj_sesi(p_token, array['admin','guru']); if jsonb_typeof(p_baris) <> 'array' or jsonb_array_length(p_baris) > 100 then return json_build_object('ok', false, 'pesan', 'Paling banyak 100 soal sekali impor.'); end if;
  for x in select * from jsonb_array_elements(p_baris) loop no := no + 1; h := public.pj_uji_soal_simpan(p_token, (x - 'id') || jsonb_build_object('ujian_id', p_ujian)); if (h->>'ok')::boolean then n := n + 1; else g := g || jsonb_build_object('baris', no, 'pesan', h->>'pesan'); end if; end loop; return json_build_object('ok', true, 'masuk', n, 'gagal', g);
end $f$;
create or replace function public.pj_uji_soal_hapus(p_token text, p_ujian bigint, p_ids jsonb) returns json language plpgsql security definer set search_path = '' as $f$
declare a public.pj_akun := private.pj_sesi(p_token, array['admin','guru']); u public.pj_ujian := private.pj_milik(a, p_ujian); n int;
begin if private.pj_dipakai(u.id) then return private.pj_buka_soal(u); end if; delete from public.pj_ujian_soal where ujian_id = u.id and id in (select v::bigint from jsonb_array_elements_text(p_ids) v); get diagnostics n = row_count; if u.terbit and not exists (select 1 from public.pj_ujian_soal where ujian_id = u.id) then update public.pj_ujian set terbit = false where id = u.id; end if; return json_build_object('ok', true, 'jumlah', n); end $f$;
create or replace function public.pj_uji_soal_urut(p_token text, p_ujian bigint, p_ids jsonb) returns json language plpgsql security definer set search_path = '' as $f$
declare a public.pj_akun := private.pj_sesi(p_token, array['admin','guru']); u public.pj_ujian := private.pj_milik(a, p_ujian);
begin update public.pj_ujian_soal s set urutan = x.o from jsonb_array_elements_text(p_ids) with ordinality x(i, o) where s.id = x.i::bigint and s.ujian_id = u.id; return json_build_object('ok', true); end $f$;
create or replace function public.pj_uji_soal_salin(p_token text, p_dari bigint, p_ke bigint) returns json language plpgsql security definer set search_path = '' as $f$
declare a public.pj_akun := private.pj_sesi(p_token, array['admin','guru']); d public.pj_ujian := private.pj_milik(a, p_dari); u public.pj_ujian := private.pj_milik(a, p_ke); j json := private.pj_buka_soal(u); n int; m int;
begin
  if j is not null then return j; end if; select coalesce(max(urutan), 0) into m from public.pj_ujian_soal where ujian_id = u.id;
  insert into public.pj_ujian_soal(ujian_id, urutan, jenis, soal, opsi, kunci, bobot, materi, gambar, bacaan_judul, bacaan, bacaan_gambar, asal) select u.id, m + row_number() over (order by urutan, id), jenis, soal, opsi, kunci, bobot, materi, gambar, bacaan_judul, bacaan, bacaan_gambar, asal from public.pj_ujian_soal s where ujian_id = d.id and not exists (select 1 from public.pj_ujian_soal z where z.ujian_id = u.id and z.soal = s.soal) order by urutan, id limit 150; get diagnostics n = row_count; return json_build_object('ok', true, 'jumlah', n);
end $f$;

create or replace function private.pj_larik(j jsonb) returns text[] language sql immutable set search_path = '' as $f$ select case when jsonb_typeof(j) = 'array' then (select array_agg(v) from jsonb_array_elements_text(j) v) end $f$;
-- Bank Soal SD (skema bank). Soal disalin ke ujian, jadi perubahan di Bank Soal tidak mengubah ujian yang sudah dibuat
create or replace function public.pj_uji_bank(p_token text, p_kelas int, p_mapel text) returns json language plpgsql security definer set search_path = '' as $f$
begin perform private.pj_sesi(p_token, array['admin','guru']); if to_regclass('bank.soal') is null then return json_build_object('ok', false, 'pesan', 'Bank Soal belum terpasang.'); end if;
  return json_build_object('ok', true, 'topik', (select coalesce(json_agg(x order by x.materi), '[]') from (select materi, count(*) n, count(*) filter (where jenis = 'pg') pg, count(*) filter (where jenis = 'bs') bs, count(*) filter (where jenis = 'isian') isian, count(*) filter (where jenis = 'uraian') uraian from bank.soal where kelas = p_kelas and mapel = p_mapel group by materi) x)); end $f$;
create or replace function public.pj_uji_bank_cari(p_token text, p_isi jsonb) returns json language plpgsql security definer set search_path = '' as $f$
declare mt text[]; jn text[]; h int := greatest(coalesce((p_isi->>'halaman')::int, 1), 1); c text := lower(nullif(trim(p_isi->>'cari'), '')); n int; j json;
begin
  perform private.pj_sesi(p_token, array['admin','guru']); mt := private.pj_larik(p_isi->'materi'); jn := private.pj_larik(p_isi->'jenis');
  select count(*) into n from bank.soal s where s.kelas = (p_isi->>'kelas')::int and s.mapel = p_isi->>'mapel' and (mt is null or s.materi = any (mt)) and (jn is null or s.jenis = any (jn)) and (c is null or position(c in lower(s.soal)) > 0);
  select coalesce(json_agg(x), '[]') into j from (select s.id, s.jenis, s.materi, s.soal, s.opsi, s.kunci, s.gambar, b.judul bacaan_judul, b.teks bacaan, b.gambar bacaan_gambar from bank.soal s left join bank.bacaan b on b.id = nullif(s.bacaan, '') where s.kelas = (p_isi->>'kelas')::int and s.mapel = p_isi->>'mapel' and (mt is null or s.materi = any (mt)) and (jn is null or s.jenis = any (jn)) and (c is null or position(c in lower(s.soal)) > 0) order by s.materi, s.bacaan, s.jenis, s.id limit 20 offset (h - 1) * 20) x;
  return json_build_object('ok', true, 'total', n, 'baris', j);
end $f$;
-- memilih acak, merata per topik. Soal berbacaan: beberapa teks dipilih dulu (rata-rata 3-4 soal per teks), lalu soalnya dibagi merata antar topik.
-- Soal tanpa bacaan: kalimat yang sama dengan angka berbeda tidak diambil dua kali, kecuali soalnya memang kurang
create or replace function private.pj_bank_acak(p_kelas int, p_mapel text, p_materi text[], p_jenis text[], p_jumlah int, p_kecuali text[]) returns text[] language plpgsql volatile set search_path = '' as $f$
declare o text[] := '{}'; r record; tahap int; nb int; nt int; ambil int; calon text[] := '{}';
begin
  select count(*) filter (where coalesce(s.bacaan, '') <> ''), count(*) filter (where coalesce(s.bacaan, '') = '') into nb, nt from bank.soal s where s.kelas = p_kelas and s.mapel = p_mapel and (p_materi is null or s.materi = any (p_materi)) and s.jenis = any (p_jenis) and not s.id = any (p_kecuali);
  ambil := case when nb = 0 then 0 when nt = 0 then p_jumlah else least(nb, greatest(round(p_jumlah::numeric * nb / (nb + nt))::int, p_jumlah - nt)) end;
  if ambil > 0 then
    for r in select array_agg(s.id) ids from bank.soal s where s.kelas = p_kelas and s.mapel = p_mapel and (p_materi is null or s.materi = any (p_materi)) and s.jenis = any (p_jenis) and not s.id = any (p_kecuali) and s.bacaan <> '' group by s.bacaan order by random() loop calon := calon || r.ids; exit when cardinality(calon) >= ceil(ambil * 1.3); end loop;
    select coalesce(array_agg(x.id), '{}') into o from (select z.id from (select s.id, row_number() over (partition by s.materi order by random()) giliran from bank.soal s where s.id = any (calon)) z order by z.giliran, random() limit ambil) x;
  end if;
  for tahap in 1..2 loop exit when cardinality(o) >= p_jumlah;
    select o || coalesce(array_agg(x.id), '{}') into o from (select g.id from (select w.id, row_number() over (partition by w.materi order by random()) giliran from (select s.id, s.materi, row_number() over (partition by case when tahap = 1 then left(regexp_replace(lower(s.soal), '\{[^}]*\}|[0-9]+|\s+', '', 'g'), 70) || s.jenis || left(coalesce(s.gambar, ''), 7) else s.id end order by random()) kembar from bank.soal s where s.kelas = p_kelas and s.mapel = p_mapel and (p_materi is null or s.materi = any (p_materi)) and s.jenis = any (p_jenis) and not s.id = any (p_kecuali || o) and coalesce(s.bacaan, '') = '') w where w.kembar = 1) g order by g.giliran, random() limit p_jumlah - cardinality(o)) x;
  end loop; return o;
end $f$;
create or replace function public.pj_uji_bank_ambil(p_token text, p_isi jsonb) returns json language plpgsql security definer set search_path = '' as $f$
declare a public.pj_akun := private.pj_sesi(p_token, array['admin','guru']); u public.pj_ujian := private.pj_milik(a, (p_isi->>'ujian_id')::bigint); j json := private.pj_buka_soal(u); ids text[]; mt text[]; jn text[]; ada text[]; n int; m int; jml int := least(coalesce((p_isi->>'jumlah')::int, 0), 100);
begin
  if j is not null then return j; end if; select coalesce(array_agg(asal), '{}'), coalesce(max(urutan), 0) into ada, m from public.pj_ujian_soal where ujian_id = u.id; ada := array_remove(ada, null);
  if jsonb_typeof(p_isi->'ids') = 'array' then select array_agg(v) into ids from jsonb_array_elements_text(p_isi->'ids') v where not v = any (ada);
  else mt := private.pj_larik(p_isi->'materi'); jn := private.pj_larik(p_isi->'jenis'); if jml < 1 then return json_build_object('ok', false, 'pesan', 'Isi jumlah soalnya.'); end if; ids := private.pj_bank_acak((p_isi->>'kelas')::int, p_isi->>'mapel', mt, coalesce(jn, array['pg','bs','isian']), jml, ada); end if;
  if coalesce(cardinality(ids), 0) = 0 then return json_build_object('ok', false, 'pesan', 'Tidak ada soal baru yang cocok. Tambah topik atau jenis soalnya.'); end if;
  insert into public.pj_ujian_soal(ujian_id, urutan, jenis, soal, opsi, kunci, materi, gambar, bacaan_judul, bacaan, bacaan_gambar, asal)
    select u.id, m + row_number() over (order by k.awal, x.o), s.jenis, s.soal, case when s.jenis = 'pg' then s.opsi else '[]' end, s.kunci, s.materi, case when s.gambar ~ '^web-[A-Za-z0-9-]{1,36}$' then s.gambar end, b.judul, b.teks, case when b.gambar ~ '^web-[A-Za-z0-9-]{1,36}$' then b.gambar end, s.id
    from unnest(ids[1:150]) with ordinality x(i, o) join bank.soal s on s.id = x.i left join bank.bacaan b on b.id = nullif(s.bacaan, '') join lateral (select min(y.o) awal from unnest(ids) with ordinality y(i, o) join bank.soal t on t.id = y.i where coalesce(nullif(t.bacaan, ''), t.id) = coalesce(nullif(s.bacaan, ''), s.id)) k on true;
  get diagnostics n = row_count; return json_build_object('ok', true, 'jumlah', n, 'diminta', case when jsonb_typeof(p_isi->'ids') = 'array' then n else jml end);
end $f$;

-- ==================================================================== GURU: PANTAU, HASIL, AKUN SISWA
create or replace function public.pj_uji_pantau(p_token text, p_id bigint) returns json language plpgsql security definer set search_path = '' as $f$
declare a public.pj_akun := private.pj_sesi(p_token, array['admin','guru']); u public.pj_ujian := private.pj_milik(a, p_id);
begin
  perform private.pj_tutup(u.id);
  return json_build_object('ok', true, 'ujian', private.pj_ujian_json(u), 'baris', (select coalesce(json_agg(json_build_object('siswa_id', s.id, 'nama', s.nama, 'nis', s.nis, 'kelas', s.kelas, 'punya_akun', s.akun_id is not null, 'kerja_id', k.id, 'mulai', k.mulai, 'kumpul', k.kumpul, 'cara', k.cara, 'sisa', case when k.kumpul is null then greatest(0, extract(epoch from k.batas - clock_timestamp()))::int end, 'dijawab', (select count(*) from jsonb_each_text(k.jawaban) v where btrim(replace(v.value, ';', '')) <> ''), 'pindah', k.pindah, 'aktif', k.terakhir > clock_timestamp() - interval '100 seconds', 'nilai', k.nilai, 'perlu_nilai', k.perlu_nilai) order by s.kelas, lower(s.nama)), '[]')
    from public.pj_siswa s left join public.pj_ujian_kerja k on k.siswa_id = s.id and k.ujian_id = u.id where (s.aktif is not false and s.kelas = any (u.kelas)) or k.id is not null));
end $f$;
create or replace function public.pj_uji_tindak(p_token text, p_isi jsonb) returns json language plpgsql security definer set search_path = '' as $f$
declare a public.pj_akun := private.pj_sesi(p_token, array['admin','guru']); u public.pj_ujian := private.pj_milik(a, (p_isi->>'ujian_id')::bigint); s bigint[]; ak text := p_isi->>'aksi'; mn int := coalesce((p_isi->>'menit')::int, 0); m text; n int := 0; r record;
begin
  s := private.pj_larik(p_isi->'siswa')::bigint[];
  if ak = 'tambah_waktu' then if mn not between 1 and 120 then return json_build_object('ok', false, 'pesan', 'Tambahan waktu 1 sampai 120 menit.'); end if; update public.pj_ujian_kerja set batas = batas + make_interval(mins => mn) where ujian_id = u.id and kumpul is null and (s is null or siswa_id = any (s)); get diagnostics n = row_count;
  elsif ak = 'kumpulkan' then for r in update public.pj_ujian_kerja set kumpul = clock_timestamp(), cara = 'guru' where ujian_id = u.id and kumpul is null and (s is null or siswa_id = any (s)) returning id loop perform private.pj_hitung(r.id); n := n + 1; end loop;
  elsif ak = 'buka_lagi' then if mn not between 1 and 240 then return json_build_object('ok', false, 'pesan', 'Isi waktu pengerjaannya, 1 sampai 240 menit.'); end if; update public.pj_ujian_kerja set kumpul = null, cara = null, nilai = null, batas = clock_timestamp() + make_interval(mins => mn) where ujian_id = u.id and kumpul is not null and siswa_id = any (s); get diagnostics n = row_count;
  elsif ak = 'ulang' then m := private.pj_konfirmasi(a, p_isi->>'sandi'); if m is not null then return json_build_object('ok', false, 'konfirmasi', true, 'pesan', m); end if; perform private.pj_catat(a, 'pekerjaan dihapus', u.id::text, (select jsonb_agg(jsonb_build_object('siswa', siswa_id, 'nilai', nilai, 'jawaban', jawaban)) from public.pj_ujian_kerja where ujian_id = u.id and siswa_id = any (s))); delete from public.pj_ujian_kerja where ujian_id = u.id and siswa_id = any (s); get diagnostics n = row_count;
  else return json_build_object('ok', false, 'pesan', 'Tindakan tidak dikenal.'); end if;
  perform private.pj_catat(a, 'ujian ' || replace(ak, '_', ' '), u.id::text, jsonb_build_object('siswa', s, 'menit', mn, 'jumlah', n)); return json_build_object('ok', true, 'jumlah', n);
end $f$;
create or replace function public.pj_uji_hasil(p_token text, p_id bigint) returns json language plpgsql security definer set search_path = '' as $f$
declare a public.pj_akun := private.pj_sesi(p_token, array['admin','guru']); u public.pj_ujian := private.pj_milik(a, p_id);
begin
  perform private.pj_tutup(u.id); return json_build_object('ok', true, 'ujian', private.pj_ujian_json(u), 'soal', (select coalesce(json_agg(to_jsonb(s) order by s.urutan, s.id), '[]') from public.pj_ujian_soal s where s.ujian_id = u.id),
    'baris', (select coalesce(json_agg(json_build_object('siswa_id', s.id, 'nama', s.nama, 'nis', s.nis, 'kelas', s.kelas, 'kerja_id', k.id, 'mulai', k.mulai, 'kumpul', k.kumpul, 'cara', k.cara, 'pindah', k.pindah, 'nilai', k.nilai, 'perlu_nilai', k.perlu_nilai, 'skor', k.skor, 'jawaban', k.jawaban) order by s.kelas, lower(s.nama)), '[]') from public.pj_siswa s left join public.pj_ujian_kerja k on k.siswa_id = s.id and k.ujian_id = u.id and k.kumpul is not null where (s.aktif is not false and s.kelas = any (u.kelas)) or k.id is not null));
end $f$;
create or replace function public.pj_uji_nilai(p_token text, p_kerja bigint, p_soal bigint, p_skor numeric) returns json language plpgsql security definer set search_path = '' as $f$
declare a public.pj_akun := private.pj_sesi(p_token, array['admin','guru']); k public.pj_ujian_kerja; u public.pj_ujian;
begin
  select * into k from public.pj_ujian_kerja where id = p_kerja; if not found then raise exception 'TIDAK_BERHAK'; end if; u := private.pj_milik(a, k.ujian_id); if k.kumpul is null then return json_build_object('ok', false, 'pesan', 'Siswa ini masih mengerjakan.'); end if;
  if p_skor is null or p_skor not between 0 and 1 or not exists (select 1 from public.pj_ujian_soal where id = p_soal and ujian_id = u.id and jenis = 'uraian') then return json_build_object('ok', false, 'pesan', 'Nilai uraian harus 0 sampai 100.'); end if;
  update public.pj_ujian_kerja set manual = manual || jsonb_build_object(p_soal::text, round(p_skor, 4)) where id = k.id; perform private.pj_hitung(k.id); select * into k from public.pj_ujian_kerja where id = k.id; return json_build_object('ok', true, 'nilai', k.nilai, 'perlu_nilai', k.perlu_nilai);
end $f$;

-- ==================================================================== SISWA
create or replace function private.pj_boleh_nilai(u public.pj_ujian, k public.pj_ujian_kerja) returns boolean language sql stable set search_path = '' as $f$ select k.kumpul is not null and (u.nilai_tampil = 'langsung' or (u.nilai_tampil = 'tutup' and now() > u.selesai)) $f$;
create or replace function public.pj_ku_daftar(p_token text) returns json language plpgsql security definer set search_path = '' as $f$
declare a public.pj_akun := private.pj_sesi(p_token, array['murid']); s public.pj_siswa := private.pj_siswa_dari(a);
begin
  perform private.pj_tutup(null, s.id);
  return json_build_object('ok', true, 'sekarang', now(), 'baris', (select coalesce(json_agg(json_build_object('id', u.id, 'judul', u.judul, 'jenis', u.jenis, 'mapel', u.mapel, 'durasi', u.durasi, 'mulai', u.mulai, 'selesai', u.selesai, 'petunjuk', u.petunjuk, 'guru', (select nama from public.pj_akun where id = u.oleh), 'token', u.token is not null, 'jumlah', (select count(*) from public.pj_ujian_soal x where x.ujian_id = u.id),
      'keadaan', case when k.kumpul is not null then 'selesai' when k.id is not null then 'lanjut' when now() < u.mulai then 'nanti' when now() <= u.selesai then 'buka' else 'lewat' end, 'kumpul', k.kumpul, 'nilai', case when private.pj_boleh_nilai(u, k) then k.nilai end, 'perlu_nilai', case when private.pj_boleh_nilai(u, k) then k.perlu_nilai end, 'pembahasan', private.pj_boleh_nilai(u, k) and u.pembahasan, 'nilai_tampil', u.nilai_tampil) order by case when k.kumpul is null and now() between u.mulai and u.selesai then 0 when now() < u.mulai then 1 else 2 end, case when now() < u.mulai then u.mulai end, u.mulai desc), '[]')
    from public.pj_ujian u left join public.pj_ujian_kerja k on k.ujian_id = u.id and k.siswa_id = s.id where u.terbit and (s.kelas = any (u.kelas) or k.id is not null) and u.selesai > now() - interval '120 days'));
end $f$;
create or replace function private.pj_naskah(u public.pj_ujian, k public.pj_ujian_kerja, p_kunci boolean) returns json language sql stable set search_path = '' as $f$
  select coalesce(json_agg(jsonb_build_object('id', s.id, 'jenis', s.jenis, 'soal', s.soal, 'materi', case when p_kunci then s.materi end, 'gambar', s.gambar, 'bacaan_judul', s.bacaan_judul, 'bacaan', s.bacaan, 'bacaan_gambar', s.bacaan_gambar, 'kotak', case when s.jenis = 'isian' then cardinality(regexp_split_to_array(btrim(regexp_replace(s.kunci, '\([^()]*\)', '', 'g')), '\s*;\s*')) end,
    'opsi', case when s.jenis = 'pg' then (select jsonb_agg(jsonb_build_object('k', chr(97 + p.i::int), 't', s.opsi->>p.i::int) order by p.o) from jsonb_array_elements_text(coalesce(k.opsi_urut->s.id::text, (select jsonb_agg(g) from generate_series(0, jsonb_array_length(s.opsi) - 1) g))) with ordinality p(i, o)) end) || case when p_kunci then jsonb_build_object('kunci', s.kunci, 'skor', k.skor->s.id::text) else '{}' end order by array_position(k.urutan, s.id)), '[]') from public.pj_ujian_soal s where s.ujian_id = u.id $f$;
create or replace function public.pj_ku_mulai(p_token text, p_id bigint, p_kode text default null) returns json language plpgsql security definer set search_path = '' as $f$
declare a public.pj_akun := private.pj_sesi(p_token, array['murid']); s public.pj_siswa := private.pj_siswa_dari(a); u public.pj_ujian; k public.pj_ujian_kerja; m text; ur bigint[]; op jsonb := '{}';
begin
  perform private.pj_tutup(p_id, s.id); select * into u from public.pj_ujian where id = p_id and terbit; if not found then raise exception 'TIDAK_BERHAK'; end if; select * into k from public.pj_ujian_kerja where ujian_id = u.id and siswa_id = s.id;
  if k.id is null and not coalesce(s.kelas = any (u.kelas), false) then raise exception 'TIDAK_BERHAK'; end if;
  if k.kumpul is not null then return json_build_object('ok', false, 'selesai', true, 'pesan', 'Ujian ini sudah kamu kumpulkan.'); end if;
  if k.id is null then
    if now() < u.mulai then return json_build_object('ok', false, 'pesan', 'Ujian belum dibuka.'); end if; if now() > u.selesai then return json_build_object('ok', false, 'pesan', 'Ujian sudah ditutup.'); end if;
    if u.token is not null then m := private.pj_terkunci('t:' || a.id); if m is not null then return json_build_object('ok', false, 'pesan', m); end if; if upper(trim(coalesce(p_kode, ''))) <> u.token then perform private.pj_gagal('t:' || a.id, 8, array[2, 5, 15]); return json_build_object('ok', false, 'pesan', 'Kode ujian salah. Tanyakan kepada pengawas.'); end if; end if;
    select array_agg(id order by g, urutan, id) into ur from (select q.id, q.urutan, case when u.acak_soal then min(q.r) over (partition by q.b) else min(q.urutan) over (partition by q.b) end g from (select id, urutan, coalesce(md5(bacaan), id::text) b, random() r from public.pj_ujian_soal where ujian_id = u.id) q) x;
    if u.acak_opsi then select coalesce(jsonb_object_agg(x.id::text, x.o), '{}') into op from (select q.id, (select jsonb_agg(g order by random()) from generate_series(0, jsonb_array_length(q.opsi) - 1) g where q.id is not null) o from public.pj_ujian_soal q where q.ujian_id = u.id and q.jenis = 'pg' and not exists (select 1 from jsonb_array_elements_text(q.opsi) t where t ~* '\y(semua|kedua|jawaban)\M.*\y(benar|salah|di atas|a|b|c|d)\y')) x; end if;
    insert into public.pj_ujian_kerja(ujian_id, siswa_id, batas, urutan, opsi_urut) values (u.id, s.id, least(clock_timestamp() + make_interval(mins => u.durasi), u.selesai), ur, op) on conflict (ujian_id, siswa_id) do nothing returning * into k; if k.id is null then select * into k from public.pj_ujian_kerja where ujian_id = u.id and siswa_id = s.id; end if; perform private.pj_catat(a, 'mulai ujian', u.id::text);
  end if;
  update public.pj_ujian_kerja set terakhir = clock_timestamp() where id = k.id;
  return json_build_object('ok', true, 'ujian', json_build_object('id', u.id, 'judul', u.judul, 'jenis', u.jenis, 'mapel', u.mapel), 'soal', private.pj_naskah(u, k, false), 'jawaban', k.jawaban, 'ragu', k.ragu, 'pindah', k.pindah, 'sisa', greatest(0, extract(epoch from k.batas - clock_timestamp()))::int);
end $f$;
-- menyimpan jawaban (boleh beberapa sekaligus) dan mengembalikan sisa waktu menurut server
create or replace function public.pj_ku_jawab(p_token text, p_id bigint, p_isi jsonb default '{}', p_ragu jsonb default null, p_pindah int default 0, p_kumpul boolean default false) returns json language plpgsql security definer set search_path = '' as $f$
declare a public.pj_akun := private.pj_sesi(p_token, array['murid']); k public.pj_ujian_kerja; u public.pj_ujian; j jsonb;
begin
  select w.* into k from public.pj_ujian_kerja w join public.pj_siswa s on s.id = w.siswa_id where w.ujian_id = p_id and s.akun_id = a.id for update of w; if not found then raise exception 'TIDAK_BERHAK'; end if; select * into u from public.pj_ujian where id = p_id;
  if k.kumpul is null then
    if clock_timestamp() <= k.batas + interval '45 seconds' then
      if jsonb_typeof(p_isi) = 'object' then select coalesce(jsonb_object_agg(e.key, left(e.value, 5000)), '{}') into j from jsonb_each_text(p_isi) e where e.key ~ '^\d{1,18}$' and e.key::bigint = any (k.urutan); else j := '{}'; end if;
      update public.pj_ujian_kerja set jawaban = jawaban || j, ragu = case when jsonb_typeof(p_ragu) = 'array' and jsonb_array_length(p_ragu) <= 200 then p_ragu else ragu end, pindah = pindah + least(greatest(coalesce(p_pindah, 0), 0), 50), terakhir = clock_timestamp() where id = k.id returning * into k;
    end if;
    if coalesce(p_kumpul, false) or clock_timestamp() > k.batas + interval '45 seconds' then update public.pj_ujian_kerja set kumpul = least(clock_timestamp(), k.batas), cara = case when clock_timestamp() >= k.batas - interval '2 seconds' then 'waktu' else 'siswa' end where id = k.id; perform private.pj_hitung(k.id); select * into k from public.pj_ujian_kerja where id = k.id; perform private.pj_catat(a, 'kumpulkan ujian', p_id::text); end if;
  end if;
  return json_build_object('ok', true, 'selesai', k.kumpul is not null, 'cara', k.cara, 'sisa', greatest(0, extract(epoch from k.batas - clock_timestamp()))::int, 'nilai', case when private.pj_boleh_nilai(u, k) then k.nilai end, 'perlu_nilai', case when private.pj_boleh_nilai(u, k) then k.perlu_nilai end, 'pembahasan', private.pj_boleh_nilai(u, k) and u.pembahasan);
end $f$;
create or replace function public.pj_ku_hasil(p_token text, p_id bigint) returns json language plpgsql security definer set search_path = '' as $f$
declare a public.pj_akun := private.pj_sesi(p_token, array['murid']); k public.pj_ujian_kerja; u public.pj_ujian;
begin
  select w.* into k from public.pj_ujian_kerja w join public.pj_siswa s on s.id = w.siswa_id where w.ujian_id = p_id and s.akun_id = a.id; if not found then raise exception 'TIDAK_BERHAK'; end if; select * into u from public.pj_ujian where id = p_id;
  if not private.pj_boleh_nilai(u, k) or not u.pembahasan then return json_build_object('ok', false, 'pesan', 'Pembahasan belum dibuka guru.'); end if; return json_build_object('ok', true, 'ujian', json_build_object('id', u.id, 'judul', u.judul, 'mapel', u.mapel, 'kktp', u.kktp), 'nilai', k.nilai, 'perlu_nilai', k.perlu_nilai, 'soal', private.pj_naskah(u, k, true), 'jawaban', k.jawaban);
end $f$;

select private.thb_hak('pj_');
