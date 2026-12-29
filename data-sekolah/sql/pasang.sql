-- Data Sekolah 1.0.0 - jalankan dengan apply_migration setelah inti keamanan (thb_inti.sql) terpasang. Aman diulang.
select private.thb_pasang('pj_', 'Data Sekolah');
select private.thb_tabel('pj_', $spek${"nama": "siswa", "urut": "nama", "kolom": [{"nama": "nis", "judul": "NIS", "maks": 20, "unik": true, "bantuan": "Boleh kosong. Bila diisi, dipakai untuk mencocokkan dengan Rapor SD"}, {"nama": "nisn", "judul": "NISN", "maks": 20, "unik": true, "sembunyi": true, "bantuan": "Boleh kosong. Dipakai Rapor SD"}, {"nama": "nama", "wajib": true, "maks": 120}, {"nama": "kelas", "wajib": true, "maks": 12, "saring": true, "bantuan": "Misalnya 4A atau 7B"}, {"nama": "agama", "judul": "Agama", "jenis": "pilihan", "isi": ["Islam", "Kristen", "Katolik", "Hindu", "Buddha", "Khonghucu"], "sembunyi": true, "bantuan": "Untuk pelajaran agama di Rapor SD dan Kelas Juara"}, {"nama": "aktif", "jenis": "ya_tidak", "bawaan": true, "bantuan": "Pilih Tidak untuk siswa yang pindah atau lulus"}], "hak": {"admin": "lihat tambah ubah hapus", "guru": "lihat"}, "batas": {"guru": "kelas"}}$spek$::jsonb);
-- khusus.sql - Data Sekolah: satu daftar siswa dan guru untuk semua aplikasi. pj_ = awalan aplikasi.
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
-- aplikasi mana memakai akun yang mana. asal 'lama' = akun yang sudah ada sebelum Data Sekolah, lalu disambungkan admin
create table if not exists public.pj_tautan (
  aplikasi text not null, username text not null, akun_id bigint references public.pj_akun(id) on delete set null, siswa_id bigint references public.pj_siswa(id) on delete set null,
  asal text not null default 'pusat' check (asal in ('pusat','lama')), sidik text, hash_lama text, lama jsonb, dibuat timestamptz not null default now(), primary key (aplikasi, username));
create unique index if not exists uk_pj_tautan_akun on public.pj_tautan (aplikasi, akun_id) where akun_id is not null;
create unique index if not exists uk_pj_tautan_siswa on public.pj_tautan (aplikasi, siswa_id) where siswa_id is not null;
create index if not exists ix_pj_tautan_akun on public.pj_tautan (akun_id);
create index if not exists ix_pj_tautan_siswa on public.pj_tautan (siswa_id);
create table if not exists public.pj_kirim_gagal (akun_id bigint not null references public.pj_akun(id) on delete cascade, aplikasi text not null, pesan text not null, waktu timestamptz not null default now(), primary key (akun_id, aplikasi));
alter table public.pj_tautan enable row level security;
alter table public.pj_kirim_gagal enable row level security;
revoke all on public.pj_tautan, public.pj_kirim_gagal from public, anon, authenticated;

-- ==================================================================== DAFTAR APLIKASI
-- untuk: siswa | guru | semua. sd = hanya kelas 1-6. rahasia = kolom PIN atau kata sandi
create or replace function private.pj_aplikasi() returns table (urut int, kode text, nama text, tabel text, untuk text, sd boolean, rahasia text) language sql stable set search_path = '' as $f$
  select * from (values (1, 'kj', 'Kelas Juara', 'kj_siswa', 'siswa', true, 'pin_hash'), (2, 'nb', 'NusaBlok', 'nb_siswa', 'siswa', true, 'pin_hash'), (3, 'kg', 'Penjaga Kode', 'kg_siswa', 'siswa', true, 'pin_hash'), (4, 'lb', 'Lab Blok', 'lb_siswa', 'siswa', false, 'pin_hash'),
    (5, 'cb', 'Crush Bot', 'cb_siswa', 'siswa', false, 'pin_hash'), (6, 'tg', 'Tambang Gua', 'tg_siswa', 'siswa', false, 'pin_hash'), (7, 'fa', '3D Fashion', 'fashion_pemain', 'siswa', false, 'pin_hash'), (8, 'st', 'Satria Nusantara', 'satria_akun', 'semua', false, 'hash'),
    (9, 'kjg', 'Kelas Juara (guru)', 'kj_guru', 'guru', true, 'sandi_hash'), (10, 'rq', 'Request Guru', 'rq_akun', 'guru', false, 'hash')) v(urut, kode, nama, tabel, untuk, sd, rahasia) where to_regclass('public.' || v.tabel) is not null $f$;
-- username sudah ada di aplikasi lain, selain akun milik siswa ini sendiri
create or replace function private.pj_dipakai_lain(p_user text, p_siswa bigint) returns boolean language plpgsql stable set search_path = '' as $f$
declare x record; b boolean;
begin
  for x in select * from private.pj_aplikasi() loop
    execute format('select exists (select 1 from public.%I r where r.username = $1 and not exists (select 1 from public.pj_tautan t where t.aplikasi = $2 and t.username = r.username and t.siswa_id = $3))', x.tabel) into b using p_user, x.kode, p_siswa; if b then return true; end if;
  end loop; return false;
end $f$;
-- username dari akun lama yang sudah disambungkan, supaya siswa tidak perlu menghafal username baru
create or replace function private.pj_username_lama(p_siswa bigint) returns text language sql stable set search_path = '' as $f$
  select t.username from public.pj_tautan t join private.pj_aplikasi() x on x.kode = t.aplikasi where t.siswa_id = p_siswa and t.asal = 'lama' and t.username ~ '^[a-z0-9_.]{3,20}$' and not exists (select 1 from public.pj_akun k where k.username = t.username) and not private.pj_dipakai_lain(t.username, p_siswa) order by x.urut limit 1 $f$;
-- nama dipotong di batas kata; nama yang terlihat pemain lain dipendekkan menjadi "Adelia P."
create or replace function private.pj_potong(t text, n int) returns text language sql immutable set search_path = '' as $f$ select case when char_length(trim(t)) <= n then trim(t) else coalesce(nullif(regexp_replace(left(trim(t), n + 1), '\s+\S*$', ''), left(trim(t), n + 1)), left(trim(t), n)) end $f$;
create or replace function private.pj_nama_pendek(t text) returns text language sql immutable set search_path = '' as $f$ select left(split_part(trim(t), ' ', 1), 26) || case when split_part(regexp_replace(trim(t), '\s+', ' ', 'g'), ' ', 2) <> '' then ' ' || upper(left(split_part(regexp_replace(trim(t), '\s+', ' ', 'g'), ' ', 2), 1)) || '.' else '' end $f$;
create or replace function private.pj_baris_app(p_tabel text, p_user text) returns jsonb language plpgsql stable set search_path = '' as $f$ declare r jsonb; begin execute format('select to_jsonb(r) from public.%I r where username = $1', p_tabel) into r using p_user; return r; end $f$;
-- akun di aplikasi itu belum pernah dipakai masuk
create or replace function private.pj_kosong(r jsonb) returns boolean language sql stable set search_path = '' as $f$ select case when r ? 'terakhir_masuk' then r->>'terakhir_masuk' is null when r ? 'terakhir' then r->>'terakhir' is null or (r->>'terakhir')::timestamptz <= (r->>'dibuat')::timestamptz else false end $f$;
create or replace function private.pj_ubah_baris(p_tabel text, p_user text, p_isi jsonb) returns void language plpgsql set search_path = '' as $f$
declare k text; begin select string_agg(quote_ident(e), ', ') into k from jsonb_object_keys(p_isi) e; if k is null then return; end if; execute format('update public.%1$I set (%2$s) = (select %2$s from jsonb_populate_record(null::public.%1$I, $1)) where username = $2', p_tabel, k) using p_isi, p_user; end $f$;

-- ==================================================================== MENGIRIM SATU AKUN KE SATU APLIKASI
-- hasil null = beres, atau alasan gagal
create or replace function private.pj_kirim_satu(x record, a public.pj_akun, s public.pj_siswa) returns text language plpgsql set search_path = '' as $f$
declare t public.pj_tautan; v public.pj_tautan; r jsonb; isi jsonb; n int := (regexp_match(a.kelas, '^\d{1,2}'))[1]::int; kl int[]; hidup boolean; baru boolean; ganti boolean; pindah boolean;
begin
  hidup := a.aktif and case x.untuk when 'siswa' then a.peran = 'murid' when 'guru' then a.peran in ('admin','guru') else a.peran in ('admin','guru','murid') end;
  if x.kode in ('kj','nb','kg') and coalesce(n, 0) not between 1 and 6 then if x.kode = 'kj' then hidup := false; end if; n := null; end if;
  if x.kode = 'kjg' and a.peran = 'guru' and a.cakupan is not null then select array_agg(distinct q.k order by q.k) into kl from (select (regexp_match(c, '^\d{1,2}'))[1]::int k from unnest(a.cakupan) c) q where q.k between 1 and 6; hidup := hidup and kl is not null; end if;
  select * into t from public.pj_tautan where aplikasi = x.kode and akun_id = a.id;
  if s.id is not null then select * into v from public.pj_tautan where aplikasi = x.kode and siswa_id = s.id and username is distinct from t.username; end if;
  if v.username is not null then   -- akun lama yang menunggu; akun baru yang belum pernah dipakai mengalah
    if t.username is not null then if t.asal = 'pusat' and private.pj_kosong(private.pj_baris_app(x.tabel, t.username)) then execute format('delete from public.%I where username = $1', x.tabel) using t.username; delete from public.pj_tautan where aplikasi = x.kode and username = t.username; else return 'Siswa ini punya dua akun di ' || x.nama || ': ' || t.username || ' dan ' || v.username || '.'; end if; end if; t := v;
  end if;
  baru := t.username is null;
  if baru and (not hidup or x.kode = 'fa' or (x.sd and x.untuk = 'siswa' and n is null)) then return null; end if;
  if (baru or t.username <> a.username) and x.kode not in ('st','rq') and a.username !~ '^[a-z0-9_.]{3,20}$' then return 'Username lebih dari 20 huruf tidak bisa dipakai di ' || x.nama || '. Pendekkan di menu Akun.'; end if;
  if baru or t.username <> a.username then if private.pj_baris_app(x.tabel, a.username) is not null then return 'Username ' || a.username || ' sudah dipakai akun lama di ' || x.nama || '. Buka menu Akun lama: sambungkan bila orangnya sama.'; end if; end if;
  isi := case x.kode when 'kj' then jsonb_build_object('nama', private.pj_potong(a.nama, 60), 'kelas', n, 'rombel', left(regexp_replace(coalesce(a.kelas, ''), '^\d{1,2}', ''), 10), 'status', 'aktif', 'agama', s.agama)
    when 'nb' then jsonb_build_object('nama', private.pj_nama_pendek(a.nama), 'kelas_sekolah', n) when 'kg' then jsonb_build_object('nama', private.pj_potong(a.nama, 30), 'kelas', n) when 'lb' then jsonb_build_object('nama', private.pj_potong(a.nama, 40), 'kelas', left(coalesce(a.kelas, '-'), 12))
    when 'cb' then jsonb_build_object('nama', private.pj_nama_pendek(a.nama)) when 'tg' then jsonb_build_object('nama', private.pj_nama_pendek(a.nama)) when 'fa' then '{}'::jsonb
    when 'kjg' then jsonb_build_object('nama', private.pj_potong(a.nama, 60), 'peran', a.peran, 'kelas', to_jsonb(kl)) else jsonb_build_object('nama', a.nama, 'peran', a.peran, 'kelas', a.kelas, 'cakupan', to_jsonb(a.cakupan), 'aktif', hidup) end;
  if baru then
    isi := isi || jsonb_build_object('username', a.username, x.rahasia, a.hash) || case when x.kode in ('kjg','st','rq') then jsonb_build_object('wajib_ganti', a.wajib_ganti) when x.kode = 'nb' then jsonb_build_object('kelas', n) else '{}' end;
    execute format('insert into public.%1$I (%2$s) select %2$s from jsonb_populate_record(null::public.%1$I, $1)', x.tabel, (select string_agg(quote_ident(e), ', ') from jsonb_object_keys(isi) e)) using isi;
    insert into public.pj_tautan(aplikasi, username, akun_id, siswa_id, sidik) values (x.kode, a.username, a.id, s.id, md5(a.hash)); return null;
  end if;
  pindah := t.username <> a.username; ganti := t.sidik is distinct from md5(a.hash); r := private.pj_baris_app(x.tabel, t.username);
  if r is null then delete from public.pj_tautan where aplikasi = x.kode and username = t.username; return private.pj_kirim_satu(x, a, s); end if;   -- terhapus di aplikasinya: dibuat lagi
  if not hidup and x.kode in ('kj','kjg') then isi := '{}'; end if; if x.sd and n is null then isi := isi - 'kelas' - 'kelas_sekolah'; if x.kode = 'kjg' then isi := isi || jsonb_build_object('kelas', to_jsonb(kl)); end if; end if;
  if x.kode in ('nb','cb','tg') and t.asal = 'lama' then isi := isi - 'nama'; end if;   -- nama panggilan yang dipilih siswa tetap
  if x.kode = 'kj' then isi := isi || jsonb_build_object('status', case when hidup then 'aktif' else 'lulus' end); if s.id is null then isi := isi - 'agama'; end if; end if;
  if x.kode in ('nb','kg','lb','cb','tg') then if not hidup then isi := isi || '{"terkunci_sampai": "infinity"}'; elsif ganti or r->>'terkunci_sampai' = 'infinity' then isi := isi || '{"terkunci_sampai": null, "salah_pin": 0}'; end if; end if;
  if ganti then isi := isi || jsonb_build_object(x.rahasia, a.hash) || case when x.kode in ('kjg','st','rq') then jsonb_build_object('wajib_ganti', a.wajib_ganti) else '{}' end; end if;
  if x.kode = 'kjg' and not hidup then isi := isi || jsonb_build_object('sandi_hash', extensions.crypt(encode(extensions.gen_random_bytes(18), 'hex'), extensions.gen_salt('bf', 4))); end if;
  if pindah then isi := isi || jsonb_build_object('username', a.username); end if;
  perform private.pj_ubah_baris(x.tabel, t.username, isi);
  if pindah then
    if x.kode = 'nb' then delete from public.nb_hadir where username = t.username; update public.nb_langka_win set username = a.username where username = t.username; end if;
    if x.kode = 'kjg' then update public.kj_pr set guru = a.username where guru = t.username; update public.kj_pengumuman set guru = a.username where guru = t.username; end if;
  end if;
  if ganti or pindah or not hidup then
    if x.kode in ('kj','kjg') then delete from public.kj_sesi where pemilik in (t.username, a.username) and peran = case x.kode when 'kj' then 'siswa' else 'guru' end; if ganti then delete from public.kj_percobaan where kunci = case x.kode when 'kj' then 's:' else 'g:' end || a.username; end if; end if;
    if x.kode in ('st','rq') then execute format('delete from public.%I where akun_id = $1', replace(x.tabel, '_akun', '_sesi')) using (r->>'id')::bigint; if ganti then execute format('delete from public.%I where kunci = $1', replace(x.tabel, '_akun', '_coba')) using 'u:' || a.username; end if; end if;
  end if;
  update public.pj_tautan set username = a.username, akun_id = a.id, siswa_id = coalesce(s.id, siswa_id), sidik = case when x.kode = 'kjg' and not hidup then 'tutup' else md5(a.hash) end, hash_lama = case when ganti and x.kode in ('nb','kg','lb','cb','tg') and r->>x.rahasia like '$2%' then r->>x.rahasia else hash_lama end where aplikasi = x.kode and username = t.username;
  return null;
end $f$;
create or replace function private.pj_kirim(p_akun bigint) returns int language plpgsql set search_path = '' as $f$
declare a public.pj_akun; s public.pj_siswa; x record; g text; n int := 0; lalu text := coalesce(current_setting('pj.kirim', true), '');
begin
  select * into a from public.pj_akun where id = p_akun; if not found or a.peran = 'ortu' then return 0; end if; select * into s from public.pj_siswa where akun_id = a.id; perform set_config('pj.kirim', '1', true);
  for x in select * from private.pj_aplikasi() order by urut loop
    begin g := private.pj_kirim_satu(x, a, s); exception when others then g := 'Gagal mengirim ke ' || x.nama || ': ' || sqlerrm; end;   -- satu aplikasi bermasalah tidak menggagalkan yang lain
    if g is null then delete from public.pj_kirim_gagal where akun_id = a.id and aplikasi = x.kode; else n := n + 1; insert into public.pj_kirim_gagal(akun_id, aplikasi, pesan) values (a.id, x.kode, left(g, 300)) on conflict (akun_id, aplikasi) do update set pesan = excluded.pesan, waktu = now(); end if;
  end loop; delete from public.pj_kirim_gagal where akun_id = a.id and aplikasi = 'semua'; perform set_config('pj.kirim', lalu, true); return n;
end $f$;
-- dikirim di akhir transaksi, jadi akun dan daftar siswa sudah lengkap. Perubahan besar (naik kelas) hanya dicatat, lalu dikirim bertahap supaya tidak melewati batas waktu server
create or replace function private.pj_picu(p_akun bigint) returns void language plpgsql set search_path = '' as $f$ begin if current_setting('pj.tunda', true) = '1' then insert into public.pj_kirim_gagal(akun_id, aplikasi, pesan) select id, 'semua', 'Menunggu dikirim. Tekan Kirim ulang semua.' from public.pj_akun where id = p_akun on conflict do nothing; else perform private.pj_kirim(p_akun); end if; end $f$;
create or replace function private.pj_picu_akun() returns trigger language plpgsql security definer set search_path = '' as $f$ begin perform private.pj_picu(new.id); return null; end $f$;
create or replace function private.pj_picu_siswa() returns trigger language plpgsql security definer set search_path = '' as $f$ begin perform private.pj_picu(new.akun_id); return null; end $f$;
drop trigger if exists kirim_baru on public.pj_akun; drop trigger if exists kirim_ubah on public.pj_akun; drop trigger if exists kirim_siswa_baru on public.pj_siswa; drop trigger if exists kirim_siswa_ubah on public.pj_siswa;
create constraint trigger kirim_baru after insert on public.pj_akun deferrable initially deferred for each row execute function private.pj_picu_akun();
create constraint trigger kirim_ubah after update on public.pj_akun deferrable initially deferred for each row when ((old.username, old.nama, old.peran, old.kelas, old.cakupan, old.hash, old.aktif) is distinct from (new.username, new.nama, new.peran, new.kelas, new.cakupan, new.hash, new.aktif)) execute function private.pj_picu_akun();
create constraint trigger kirim_siswa_baru after insert on public.pj_siswa deferrable initially deferred for each row when (new.akun_id is not null) execute function private.pj_picu_siswa();
create constraint trigger kirim_siswa_ubah after update on public.pj_siswa deferrable initially deferred for each row when (new.akun_id is not null and (old.akun_id, old.agama) is distinct from (new.akun_id, new.agama)) execute function private.pj_picu_siswa();

-- ==================================================================== MENGHAPUS
create or replace function private.pj_kunci_app(p_app text, p_user text) returns void language plpgsql set search_path = '' as $f$
begin
  if p_app in ('nb','kg','lb','cb','tg') then perform private.pj_ubah_baris(p_app || '_siswa', p_user, '{"terkunci_sampai": "infinity"}');
  elsif p_app = 'kj' then perform private.pj_ubah_baris('kj_siswa', p_user, '{"status": "lulus"}'); delete from public.kj_sesi where pemilik = p_user and peran = 'siswa';
  elsif p_app = 'kjg' then perform private.pj_ubah_baris('kj_guru', p_user, jsonb_build_object('sandi_hash', extensions.crypt(encode(extensions.gen_random_bytes(18), 'hex'), extensions.gen_salt('bf', 4)))); delete from public.kj_sesi where pemilik = p_user and peran = 'guru';
  elsif p_app = 'st' then update public.satria_akun set aktif = false where username = p_user; elsif p_app = 'rq' then update public.rq_akun set aktif = false where username = p_user;
  elsif p_app = 'fa' then perform private.pj_ubah_baris('fashion_pemain', p_user, '{"pin_hash": "tutup"}'); end if;
end $f$;
-- akun dihapus: di aplikasi lain akunnya dikunci dan kemajuannya disimpan; yang belum pernah dipakai ikut dihapus
create or replace function private.pj_akun_dihapus() returns trigger language plpgsql security definer set search_path = '' as $f$
declare t record; lalu text := coalesce(current_setting('pj.kirim', true), '');
begin
  perform set_config('pj.kirim', '1', true);
  for t in select q.*, x.tabel from public.pj_tautan q join private.pj_aplikasi() x on x.kode = q.aplikasi where q.akun_id = old.id loop
    if t.asal = 'pusat' and private.pj_kosong(private.pj_baris_app(t.tabel, t.username)) then execute format('delete from public.%I where username = $1', t.tabel) using t.username; delete from public.pj_tautan where aplikasi = t.aplikasi and username = t.username;
    else perform private.pj_kunci_app(t.aplikasi, t.username); if t.siswa_id is null then delete from public.pj_tautan where aplikasi = t.aplikasi and username = t.username; else update public.pj_tautan set sidik = 'tutup' where aplikasi = t.aplikasi and username = t.username; end if; end if;
  end loop; delete from public.pj_tautan where aplikasi = 'rapor' and akun_id = old.id; perform set_config('pj.kirim', lalu, true); return old;
end $f$;
create or replace trigger akun_dihapus before delete on public.pj_akun for each row execute function private.pj_akun_dihapus();
create or replace function private.pj_siswa_dihapus() returns trigger language plpgsql security definer set search_path = '' as $f$ begin update public.pj_akun set aktif = false where id = old.akun_id and aktif; return null; end $f$;
create or replace trigger siswa_dihapus after delete on public.pj_siswa for each row execute function private.pj_siswa_dihapus();

-- ==================================================================== PENJAGA DI APLIKASI LAIN
-- PIN sekolah hanya bisa diganti di tempat yang aturannya sama kuat; selain itu ditolak dengan pesan yang jelas
create or replace function private.pj_jaga() returns trigger language plpgsql security definer set search_path = '' as $f$
declare ap text := tg_argv[0]; ra text := tg_argv[1]; o jsonb := to_jsonb(old); n jsonb; k text; c text;
begin
  if current_setting('pj.kirim', true) = '1' or not exists (select 1 from public.pj_tautan where aplikasi = ap and username = old.username and akun_id is not null) then return case when tg_op = 'DELETE' then old else new end; end if;
  if tg_op = 'DELETE' then raise exception 'DATA_SEKOLAH: Akun ini berasal dari Data Sekolah, jadi tidak bisa dihapus di sini. Nonaktifkan orangnya di Data Sekolah.'; end if;
  n := to_jsonb(new); get diagnostics c = pg_context;
  if o->ra is distinct from n->ra then
    if c ~ 'pj_(pin|fashion)\(' then null;   -- PIN sama, hanya disimpan ulang
    elsif c ~ '\y(kj_ganti_pin|kj_g_ganti_sandi|satria_ganti_rahasia|rq_ganti_rahasia)\(' then perform set_config('pj.balik', '1', true);
    else if ap in ('kjg','rq') or coalesce(o->>'peran', 'murid') <> 'murid' then raise exception 'DATA_SEKOLAH: Kata sandi guru dibuat ulang di Data Sekolah, menu Guru.'; else raise exception 'DATA_SEKOLAH: PIN sekolah diganti lewat Ujian THB atau Kelas Juara. Lupa PIN? Minta guru membuat PIN baru di Data Sekolah, menu Kartu akun.'; end if; end if;
  end if;
  foreach k in array string_to_array(tg_argv[2], ',') loop if o->k is distinct from n->k then raise exception 'DATA_SEKOLAH: Nama, kelas, dan status akun ini diubah di Data Sekolah, lalu ikut berubah di sini.'; end if; end loop;
  return new;
end $f$;
-- pemilik akun mengganti sendiri PIN atau kata sandinya di Kelas Juara, Satria Nusantara, atau Request Guru: berlaku untuk semua aplikasi
create or replace function private.pj_balik() returns trigger language plpgsql security definer set search_path = '' as $f$
declare h text := to_jsonb(new)->>tg_argv[1]; k bigint; a public.pj_akun;
begin
  if current_setting('pj.kirim', true) = '1' or coalesce(current_setting('pj.balik', true), '') <> '1' then return null; end if; perform set_config('pj.balik', '', true);
  update public.pj_tautan set sidik = md5(h), hash_lama = to_jsonb(old)->>tg_argv[1] where aplikasi = tg_argv[0] and username = new.username returning akun_id into k; if k is null then return null; end if;
  update public.pj_akun set hash = h, wajib_ganti = false where id = k returning * into a; delete from public.pj_sesi where akun_id = k; perform private.pj_catat(a, 'sandi diganti dari aplikasi lain', (select nama from private.pj_aplikasi() where kode = tg_argv[0])); return null;
end $f$;
-- salah PIN berulang di game: kuncinya makin lama (5, 15, 60 menit), dihitung bersama untuk semua game
create or replace function private.pj_jaga_kunci() returns trigger language plpgsql security definer set search_path = '' as $f$
begin
  if new.terkunci_sampai is null or new.terkunci_sampai = 'infinity' or new.terkunci_sampai is not distinct from old.terkunci_sampai or current_setting('pj.kirim', true) = '1' or not exists (select 1 from public.pj_tautan where aplikasi = tg_argv[0] and username = old.username and akun_id is not null) then return new; end if;
  perform private.pj_gagal('g:' || new.username, 1, array[5, 15, 60]); select sampai into new.terkunci_sampai from public.pj_coba where kunci = 'g:' || new.username; return new;
end $f$;
do $$
declare x record; k text; c record;
begin
  for x in select * from private.pj_aplikasi() loop
    k := case x.kode when 'kj' then 'username,nama,kelas,rombel,status,agama' when 'nb' then 'username,kelas_sekolah' when 'kg' then 'username,nama,kelas' when 'lb' then 'username,nama,kelas' when 'kjg' then 'username,nama,peran,kelas' when 'st' then 'username,nama,peran,kelas,cakupan,aktif' when 'rq' then 'username,nama,peran,kelas,cakupan,aktif' else 'username' end;
    execute format('create or replace trigger pusat_jaga before update of %1$s, %2$s or delete on public.%3$I for each row execute function private.pj_jaga(%4$L, %2$L, %1$L)', k, x.rahasia, x.tabel, x.kode);
    if x.kode in ('kj','kjg','st','rq') then execute format('create or replace trigger pusat_balik after update of %1$s on public.%2$I for each row execute function private.pj_balik(%3$L, %1$L)', x.rahasia, x.tabel, x.kode); end if;
    if x.kode in ('nb','kg','lb','cb','tg') then execute format('create or replace trigger pusat_kunci before update of terkunci_sampai on public.%I for each row execute function private.pj_jaga_kunci(%L)', x.tabel, x.kode); end if;
  end loop;
  -- ganti username ikut ke tabel kemajuan
  for c in select k2.conname, k2.conrelid::regclass::text tabel, pg_get_constraintdef(k2.oid) isi from pg_constraint k2 where k2.contype = 'f' and k2.confupdtype = 'a' and k2.confrelid in (to_regclass('public.nb_siswa'), to_regclass('public.kg_siswa')) loop
    execute format('alter table %s drop constraint %I', c.tabel, c.conname); execute format('alter table %s add constraint %I %s', c.tabel, c.conname, case when c.isi ~ ' ON DELETE ' then replace(c.isi, ' ON DELETE ', ' ON UPDATE CASCADE ON DELETE ') else c.isi || ' ON UPDATE CASCADE' end);
  end loop;
end $$;

-- ==================================================================== DIPANGGIL FUNGSI MASUK DI APLIKASI LAIN
-- mencocokkan PIN: 'ya', 'lama' (PIN sebelum diganti; tidak dihitung salah), atau 'tidak'. Game memeriksa PIN di setiap panggilan, jadi disimpan ulang dengan biaya bcrypt yang sama seperti sebelumnya
create or replace function private.pj_pin(p_app text, p_user text, p_pin text, p_hash text) returns text language plpgsql security definer set search_path = '' as $f$
declare t public.pj_tautan;
begin
  if p_pin is null then return 'tidak'; end if;
  if extensions.crypt(p_pin, p_hash) = p_hash then
    if p_hash !~ '^\$2a\$06\$' then if exists (select 1 from public.pj_tautan where aplikasi = p_app and username = p_user) then perform private.pj_ubah_baris((select tabel from private.pj_aplikasi() where kode = p_app), p_user, jsonb_build_object('pin_hash', extensions.crypt(p_pin, extensions.gen_salt('bf', 6)))); end if; end if; return 'ya';
  end if;
  select * into t from public.pj_tautan where aplikasi = p_app and username = p_user; return case when t.hash_lama like '$2%' and extensions.crypt(p_pin, t.hash_lama) = t.hash_lama then 'lama' else 'tidak' end;
end $f$;
-- aturan PIN dan kata sandi sekolah untuk akun yang tersambung; null = boleh atau akunnya tidak tersambung
create or replace function private.pj_sandi_pusat(p_app text, p_user text, p_baru text) returns text language sql stable security definer set search_path = '' as $f$ select private.pj_cek_rahasia(p_baru, k.peran, k.username) from public.pj_tautan t join public.pj_akun k on k.id = t.akun_id where t.aplikasi = p_app and t.username = p_user $f$;
-- 3D Fashion: null = bukan akun sekolah (pakai cara lama), selain itu 'ok', 'salah', atau 'kunci'
create or replace function private.pj_fashion(p_user text, p_pin text) returns text language plpgsql security definer set search_path = '' as $f$
declare a public.pj_akun; t public.pj_tautan; h text; ku text := 'f:' || p_user;
begin
  select * into t from public.pj_tautan where aplikasi = 'fa' and username = p_user; select pin_hash into h from public.fashion_pemain where username = p_user; if h is not null and t.username is null then return null; end if;
  if t.username is not null and t.akun_id is null and h !~ '^(\$2|tutup)' then return null; end if;   -- akun lama yang kartunya belum dibuat
  select * into a from public.pj_akun where username = p_user and peran = 'murid'; if not found then return case when h is null then null else 'salah' end; end if;
  if private.pj_terkunci(ku) is not null then return 'kunci'; end if;
  if not (t.sidik = md5(a.hash) and h like '$2a$06$%') or h is null then h := a.hash; end if;
  if a.aktif and h = extensions.crypt(coalesce(p_pin, ''), h) then
    delete from public.pj_coba where kunci = ku; if t.username is not null and h = a.hash then perform private.pj_ubah_baris('fashion_pemain', p_user, jsonb_build_object('pin_hash', extensions.crypt(p_pin, extensions.gen_salt('bf', 6)))); update public.pj_tautan set sidik = md5(a.hash) where aplikasi = 'fa' and username = p_user; end if; return 'ok';
  end if;
  if private.pj_gagal(ku, 5, array[5, 15, 60]) = 0 then return 'kunci'; end if; return 'salah';
end $f$;
create or replace function private.pj_fashion_baru(p_user text) returns void language sql security definer set search_path = '' as $f$ insert into public.pj_tautan(aplikasi, username, akun_id, siswa_id, sidik) select 'fa', k.username, k.id, s.id, 'baru' from public.pj_akun k left join public.pj_siswa s on s.akun_id = k.id where k.username = p_user and k.peran = 'murid' on conflict do nothing $f$;

-- ==================================================================== HALAMAN DATA SEKOLAH
create or replace function private.pj_baris_lama(x record) returns jsonb language plpgsql stable set search_path = '' as $f$
declare o jsonb;
begin
  execute format('select coalesce(jsonb_agg(jsonb_build_object(''username'', q.username, ''nama'', q.r->>''nama'', ''kelas'', nullif(coalesce(q.r->>''kelas_sekolah'', q.r->>''kelas'', '''') || coalesce(q.r->>''rombel'', ''''), ''''), ''peran'', case when q.r ? ''peran'' then q.r->>''peran'' end, ''terakhir'', coalesce(q.r->>''terakhir'', q.r->>''terakhir_masuk'', q.r->>''diubah''), ''kosong'', private.pj_kosong(q.r)) order by coalesce(q.r->>''kelas_sekolah'', q.r->>''kelas''), lower(coalesce(q.r->>''nama'', q.username))), ''[]'') from (select r.username, to_jsonb(r) - ''data'' r from public.%I r where not exists (select 1 from public.pj_tautan t where t.aplikasi = $1 and t.username = r.username)) q', x.tabel) into o using x.kode; return o;
end $f$;
create or replace function public.pj_ds_ringkas(p_token text) returns json language plpgsql security definer set search_path = '' as $f$
declare a public.pj_akun := private.pj_sesi(p_token, array['admin','guru']); k public.pj_akun; x record; ap jsonb := '[]'; n int; m int;
begin
  for k in select * from public.pj_akun q where q.peran = 'murid' and q.aktif and q.kelas is not null and not exists (select 1 from public.pj_siswa s where s.akun_id = q.id) limit 200 loop perform private.pj_siswa_dari(k); end loop;   -- murid yang dibuat lewat menu Akun masuk daftar siswa
  if a.peran = 'admin' then
    for x in select * from private.pj_aplikasi() order by urut loop
      execute format('select count(*) from public.%I r where not exists (select 1 from public.pj_tautan t where t.aplikasi = $1 and t.username = r.username)', x.tabel) into n using x.kode;
      m := null; if x.kode in ('kj','nb','kg','lb','cb','tg') then execute format('select case when exists (select 1 from public.%I where kunci = ''pendaftaran'' and btrim(nilai::text, ''"'') in (''tutup'',''false'')) then 0 else 1 end', x.kode || '_pengaturan') into m; end if;
      ap := ap || jsonb_build_object('kode', x.kode, 'nama', x.nama, 'untuk', x.untuk, 'tersambung', (select count(*) from public.pj_tautan where aplikasi = x.kode and akun_id is not null), 'menunggu', (select count(*) from public.pj_tautan where aplikasi = x.kode and akun_id is null), 'lama', n, 'gagal', (select count(*) from public.pj_kirim_gagal where aplikasi = x.kode), 'daftar', case m when 1 then true when 0 then false end);
    end loop;
  end if;
  return json_build_object('ok', true, 'aplikasi', ap, 'guru', case when a.peran = 'admin' then (select count(*) from public.pj_akun where peran in ('guru','admin') and aktif) end,
    'gagal', case when a.peran = 'admin' then (select coalesce(json_agg(json_build_object('nama', k2.nama, 'username', k2.username, 'pesan', g.pesan) order by k2.nama), '[]') from (select * from public.pj_kirim_gagal order by waktu desc limit 100) g join public.pj_akun k2 on k2.id = g.akun_id) end,
    'kelas', (select coalesce(json_agg(json_build_object('kelas', q.kelas, 'siswa', q.n, 'akun', q.b) order by (regexp_match(q.kelas, '^\d+'))[1]::int nulls first, q.kelas), '[]') from (select kelas, count(*) n, count(akun_id) b from public.pj_siswa where aktif is not false and private.pj_boleh_kelas(a, kelas) group by kelas) q));
end $f$;
-- bahan untuk mencocokkan akun lama
create or replace function public.pj_ds_lama(p_token text) returns json language plpgsql security definer set search_path = '' as $f$
declare a public.pj_akun := private.pj_sesi(p_token, array['admin']); x record; ap jsonb := '[]';
begin
  for x in select * from private.pj_aplikasi() order by urut loop
    ap := ap || jsonb_build_object('kode', x.kode, 'nama', x.nama, 'untuk', x.untuk, 'baris', private.pj_baris_lama(x), 'tersambung', (select coalesce(jsonb_agg(jsonb_build_object('username', t.username, 'nama', coalesce(s.nama, k.nama), 'kelas', s.kelas, 'dulu', t.lama->>'username', 'menunggu', t.akun_id is null) order by lower(coalesce(s.nama, k.nama))), '[]') from public.pj_tautan t left join public.pj_siswa s on s.id = t.siswa_id left join public.pj_akun k on k.id = t.akun_id where t.aplikasi = x.kode and t.asal = 'lama'));
  end loop;
  return json_build_object('ok', true, 'aplikasi', ap, 'siswa', (select coalesce(json_agg(json_build_object('id', s.id, 'nama', s.nama, 'kelas', s.kelas, 'nis', s.nis, 'username', k.username, 'punya', (select json_agg(t.aplikasi) from public.pj_tautan t where t.siswa_id = s.id and (t.asal = 'lama' or t.akun_id is null))) order by s.kelas, lower(s.nama)), '[]') from public.pj_siswa s left join public.pj_akun k on k.id = s.akun_id where s.aktif is not false),
    'guru', (select coalesce(json_agg(json_build_object('id', k.id, 'nama', k.nama, 'username', k.username, 'peran', k.peran, 'punya', (select json_agg(t.aplikasi) from public.pj_tautan t where t.akun_id = k.id)) order by lower(k.nama)), '[]') from public.pj_akun k where k.peran in ('guru','admin') and k.aktif));
end $f$;
-- p_isi: [{app, username, siswa_id}] atau [{app, username, akun_id}] (guru, perlu kata sandi)
create or replace function public.pj_ds_sambung(p_token text, p_isi jsonb, p_sandi text default null) returns json language plpgsql security definer set search_path = '' as $f$
declare a public.pj_akun := private.pj_sesi(p_token, array['admin']); e jsonb; x record; r jsonb; s public.pj_siswa; k public.pj_akun; t public.pj_tautan; m text; n int := 0; g jsonb := '[]';
begin
  if jsonb_typeof(p_isi) is distinct from 'array' or jsonb_array_length(p_isi) not between 1 and 20 then return json_build_object('ok', false, 'pesan', 'Pilih 1 sampai 20 akun.'); end if;
  if exists (select 1 from jsonb_array_elements(p_isi) q where nullif(q->>'akun_id', '') is not null) then m := private.pj_konfirmasi(a, p_sandi); if m is not null then return json_build_object('ok', false, 'konfirmasi', true, 'pesan', m); end if; end if;
  for e in select * from jsonb_array_elements(p_isi) loop
    m := null; s := null; k := null; t := null; select * into x from private.pj_aplikasi() where kode = e->>'app';
    if not found then m := 'Aplikasi tidak dikenal.'; else r := private.pj_baris_app(x.tabel, e->>'username');
      if r is null then m := 'Akun tidak ditemukan.'; elsif exists (select 1 from public.pj_tautan where aplikasi = x.kode and username = e->>'username') then m := 'Akun sudah tersambung.';
      elsif nullif(e->>'akun_id', '') is not null then
        select * into k from public.pj_akun where id = (e->>'akun_id')::bigint and peran in ('guru','admin') and aktif; if not found or x.untuk = 'siswa' or r->>'peran' = 'murid' then m := 'Akun guru tidak sesuai.'; else select * into t from public.pj_tautan where aplikasi = x.kode and akun_id = k.id; end if;
      else select * into s from public.pj_siswa where id = nullif(e->>'siswa_id', '')::bigint and aktif is not false; if not found or x.untuk = 'guru' or coalesce(r->>'peran', 'murid') <> 'murid' then m := 'Siswa tidak sesuai.'; else select * into t from public.pj_tautan where aplikasi = x.kode and (siswa_id = s.id or akun_id = s.akun_id) limit 1; end if; end if;
      if m is null and t.username is not null then
        if t.asal = 'pusat' and private.pj_kosong(private.pj_baris_app(x.tabel, t.username)) then perform set_config('pj.kirim', '1', true); execute format('delete from public.%I where username = $1', x.tabel) using t.username; perform set_config('pj.kirim', '', true); delete from public.pj_tautan where aplikasi = x.kode and username = t.username;
        else m := coalesce(s.nama, k.nama) || ' sudah memakai akun ' || t.username || ' di ' || x.nama || '.'; end if;
      end if;
    end if;
    if m is not null then g := g || jsonb_build_object('app', e->>'app', 'username', e->>'username', 'pesan', m); continue; end if;
    insert into public.pj_tautan(aplikasi, username, akun_id, siswa_id, asal, lama) values (x.kode, e->>'username', case when k.id is not null then k.id else s.akun_id end, s.id, 'lama', r - 'data'); n := n + 1; perform private.pj_kirim(coalesce(k.id, s.akun_id));
  end loop;
  perform private.pj_catat(a, 'akun lama disambungkan', n || ' akun', jsonb_build_object('akun', (select jsonb_agg((q->>'app') || ':' || (q->>'username')) from jsonb_array_elements(p_isi) q))); return json_build_object('ok', true, 'jumlah', n, 'gagal', g);
end $f$;
-- batal menyambungkan: nama, username, kelas, dan PIN akun lama kembali seperti sebelumnya
create or replace function public.pj_ds_lepas(p_token text, p_app text, p_username text) returns json language plpgsql security definer set search_path = '' as $f$
declare a public.pj_akun := private.pj_sesi(p_token, array['admin']); t public.pj_tautan; x record; b jsonb;
begin
  select * into t from public.pj_tautan where aplikasi = p_app and username = p_username and asal = 'lama'; if not found then return json_build_object('ok', false, 'pesan', 'Akun ini tidak bisa dilepas.'); end if; select * into x from private.pj_aplikasi() where kode = p_app;
  if t.username <> t.lama->>'username' and private.pj_baris_app(x.tabel, t.lama->>'username') is not null then return json_build_object('ok', false, 'pesan', 'Username lamanya sudah dipakai akun lain.'); end if;
  select jsonb_object_agg(e.key, e.value) into b from jsonb_each(t.lama) e where e.key in ('username','nama','kelas','kelas_sekolah','rombel','status','agama','peran','cakupan','aktif','wajib_ganti','terkunci_sampai', x.rahasia) and not (x.kode = 'nb' and e.key = 'kelas');
  perform set_config('pj.kirim', '1', true); perform private.pj_ubah_baris(x.tabel, t.username, b); if x.kode = 'nb' and t.username <> t.lama->>'username' then update public.nb_langka_win set username = t.lama->>'username' where username = t.username; end if;
  if x.kode in ('kj','kjg') then delete from public.kj_sesi where pemilik = t.username and peran = case x.kode when 'kj' then 'siswa' else 'guru' end; end if; perform set_config('pj.kirim', '', true);
  delete from public.pj_tautan where aplikasi = p_app and username = p_username; if t.akun_id is not null then perform private.pj_kirim(t.akun_id); end if;
  perform private.pj_catat(a, 'sambungan akun dilepas', p_app || ':' || (t.lama->>'username')); return json_build_object('ok', true);
end $f$;
-- mengirim ulang semua akun, atau hanya yang menunggu (p_antre), 40 sekali panggil
create or replace function public.pj_ds_kirim(p_token text, p_mulai bigint default 0, p_antre boolean default false) returns json language plpgsql security definer set search_path = '' as $f$
declare a public.pj_akun := private.pj_sesi(p_token, array['admin']); k bigint; n int := 0; g int := 0; akhir bigint;
begin
  for k in select q.id from public.pj_akun q where q.id > coalesce(p_mulai, 0) and q.peran <> 'ortu' and (not coalesce(p_antre, false) or exists (select 1 from public.pj_kirim_gagal w where w.akun_id = q.id and w.aplikasi = 'semua')) order by q.id limit 40 loop g := g + private.pj_kirim(k); n := n + 1; akhir := k; end loop;
  if n < 40 then perform private.pj_catat(a, 'semua akun dikirim ulang'); end if; return json_build_object('ok', true, 'jumlah', n, 'gagal', g, 'lanjut', case when n = 40 then akhir end, 'semua', (select count(*) from public.pj_akun where peran <> 'ortu'));
end $f$;
create or replace function public.pj_ds_pendaftaran(p_token text, p_app text, p_buka boolean) returns json language plpgsql security definer set search_path = '' as $f$
declare a public.pj_akun := private.pj_sesi(p_token, array['admin']);
begin
  if p_app not in ('kj','nb','kg','lb','cb','tg') or p_buka is null or not exists (select 1 from private.pj_aplikasi() where kode = p_app) then return json_build_object('ok', false, 'pesan', 'Aplikasi ini tidak punya pendaftaran sendiri.'); end if;
  if p_app = 'kj' then update public.kj_pengaturan set nilai = to_jsonb(p_buka) where kunci = 'pendaftaran'; else execute format('insert into public.%I (kunci, nilai) values (''pendaftaran'', $1) on conflict (kunci) do update set nilai = excluded.nilai', p_app || '_pengaturan') using case when p_buka then 'buka' else 'tutup' end; end if;
  perform private.pj_catat(a, 'pendaftaran sendiri ' || case when p_buka then 'dibuka' else 'ditutup' end, p_app); return json_build_object('ok', true);
end $f$;

-- ==================================================================== GURU
create or replace function private.pj_sandi_acak() returns text language sql volatile set search_path = '' as $f$ select 'thb-' || encode(extensions.gen_random_bytes(4), 'hex') || '-' || encode(extensions.gen_random_bytes(3), 'hex') $f$;
create or replace function private.pj_daftar_kelas(p jsonb) returns text[] language sql immutable set search_path = '' as $f$ select nullif(array_agg(distinct k), '{}') from (select private.pj_rapi(v) k from jsonb_array_elements_text(case when jsonb_typeof(p) = 'array' then p else '[]' end) v) q where k is not null and char_length(k) <= 12 $f$;
create or replace function public.pj_ds_guru(p_token text) returns json language plpgsql security definer set search_path = '' as $f$
declare a public.pj_akun := private.pj_sesi(p_token, array['admin']);
begin return json_build_object('ok', true, 'baris', (select coalesce(json_agg(json_build_object('id', k.id, 'nama', k.nama, 'username', k.username, 'peran', k.peran, 'cakupan', k.cakupan, 'aktif', k.aktif, 'sementara', k.wajib_ganti, 'terakhir_masuk', k.terakhir_masuk, 'email', (select t.username from public.pj_tautan t where t.aplikasi = 'rapor' and t.akun_id = k.id)) order by k.aktif desc, lower(k.nama)), '[]') from public.pj_akun k where k.peran in ('guru','admin'))); end $f$;
-- banyak guru sekaligus: [{nama, kelas: ["1A"]}] paling banyak 12. Kelas kosong = semua kelas
create or replace function public.pj_ds_guru_impor(p_token text, p_baris jsonb, p_sandi text) returns json language plpgsql security definer set search_path = '' as $f$
declare a public.pj_akun := private.pj_sesi(p_token, array['admin']); m text; x jsonb; g text; u text; s text; n int := 0; o jsonb := '[]'; l jsonb := '[]';
begin
  m := private.pj_konfirmasi(a, p_sandi); if m is not null then return json_build_object('ok', false, 'konfirmasi', true, 'pesan', m); end if;
  if jsonb_typeof(p_baris) is distinct from 'array' or jsonb_array_length(p_baris) > 12 then return json_build_object('ok', false, 'pesan', 'Paling banyak 12 guru sekali kirim.'); end if;
  for x in select * from jsonb_array_elements(p_baris) loop
    g := left(trim(coalesce(x->>'nama', '')), 120); if g = '' then continue; end if; if exists (select 1 from public.pj_akun where peran in ('guru','admin') and lower(nama) = lower(g)) then l := l || to_jsonb(g); continue; end if;
    u := private.pj_username_baru(g); s := private.pj_sandi_acak(); insert into public.pj_akun(username, nama, peran, cakupan, hash, wajib_ganti) values (u, g, 'guru', private.pj_daftar_kelas(x->'kelas'), extensions.crypt(s, extensions.gen_salt('bf', 10)), true); o := o || jsonb_build_object('nama', g, 'username', u, 'sandi', s); n := n + 1;
  end loop;
  perform private.pj_catat(a, 'akun_diimpor', n || ' guru'); return json_build_object('ok', true, 'jumlah', n, 'baris', o, 'lewat', l);
end $f$;
-- kata sandi sementara baru untuk guru yang dipilih (bukan akun admin yang sedang dipakai)
create or replace function public.pj_ds_guru_sandi(p_token text, p_ids jsonb, p_sandi text) returns json language plpgsql security definer set search_path = '' as $f$
declare a public.pj_akun := private.pj_sesi(p_token, array['admin']); m text; k public.pj_akun; s text; o jsonb := '[]';
begin
  m := private.pj_konfirmasi(a, p_sandi); if m is not null then return json_build_object('ok', false, 'konfirmasi', true, 'pesan', m); end if; if jsonb_typeof(p_ids) is distinct from 'array' or jsonb_array_length(p_ids) > 12 then return json_build_object('ok', false, 'pesan', 'Paling banyak 12 guru sekali panggil.'); end if;
  for k in select * from public.pj_akun where id in (select v::bigint from jsonb_array_elements_text(p_ids) v) and peran in ('guru','admin') and aktif and id <> a.id order by lower(nama) loop
    s := private.pj_sandi_acak(); update public.pj_akun set hash = extensions.crypt(s, extensions.gen_salt('bf', 10)), wajib_ganti = true where id = k.id; delete from public.pj_sesi where akun_id = k.id; delete from public.pj_coba where kunci = 'u:' || k.username; o := o || jsonb_build_object('nama', k.nama, 'username', k.username, 'sandi', s); end loop;
  perform private.pj_catat(a, 'sandi sementara guru dibuat', jsonb_array_length(o) || ' guru'); return json_build_object('ok', true, 'baris', o);
end $f$;

-- ==================================================================== NAIK KELAS
-- p_isi: [{"dari": "1A", "ke": "2A"}, {"dari": "6A", "ke": null}] (null = lulus, akunnya dinonaktifkan). Sesudahnya halaman memanggil ds_kirim dengan p_antre
create or replace function public.pj_ds_naik(p_token text, p_isi jsonb, p_sandi text) returns json language plpgsql security definer set search_path = '' as $f$
declare a public.pj_akun := private.pj_sesi(p_token, array['admin']); m text; n int; l int;
begin
  m := private.pj_konfirmasi(a, p_sandi); if m is not null then return json_build_object('ok', false, 'konfirmasi', true, 'pesan', m); end if;
  if jsonb_typeof(p_isi) is distinct from 'array' or jsonb_array_length(p_isi) not between 1 and 60 or exists (select 1 from jsonb_array_elements(p_isi) e where private.pj_rapi(e->>'dari') is null or char_length(private.pj_rapi(e->>'ke')) > 12) or (select count(*) <> count(distinct private.pj_rapi(e->>'dari')) from jsonb_array_elements(p_isi) e) then return json_build_object('ok', false, 'pesan', 'Daftar kelas belum benar.'); end if; perform set_config('pj.tunda', '1', true);
  with p as (select private.pj_rapi(e->>'dari') dari, private.pj_rapi(e->>'ke') ke from jsonb_array_elements(p_isi) e), u as (update public.pj_siswa s set kelas = coalesce(p.ke, s.kelas), aktif = p.ke is not null from p where s.kelas = p.dari and s.aktif is not false and p.ke is distinct from p.dari returning p.ke) select count(ke), count(*) - count(ke) into n, l from u;
  perform private.pj_catat(a, 'naik kelas', n || ' naik, ' || l || ' lulus', p_isi); return json_build_object('ok', true, 'naik', n, 'lulus', l);
end $f$;

-- ==================================================================== RAPOR SD
-- siswa dan guru dari Rapor: yang belum ada ditambahkan, NIS/NISN/agama yang kosong diisi. Nama dan kelas yang berbeda hanya dilaporkan
create or replace function public.pj_ds_rapor_kirim(p_token text, p_siswa jsonb default '[]', p_guru jsonb default '[]') returns json language plpgsql security definer set search_path = '' as $f$
declare a public.pj_akun := private.pj_sesi(p_token, array['admin']); e jsonb; s public.pj_siswa; k public.pj_akun; g text; kl text; ni text; ns text; ag text; baru int := 0; isi int := 0; gb int := 0; beda jsonb := '[]'; gagal jsonb := '[]'; ada boolean;
begin
  if jsonb_typeof(p_siswa) is distinct from 'array' or jsonb_typeof(p_guru) is distinct from 'array' or jsonb_array_length(p_siswa) > 200 or jsonb_array_length(p_guru) > 12 then return json_build_object('ok', false, 'pesan', 'Terlalu banyak data sekali kirim.'); end if;
  for e in select * from jsonb_array_elements(p_siswa) loop
    g := left(regexp_replace(trim(coalesce(e->>'nama', '')), '\s+', ' ', 'g'), 120); kl := private.pj_rapi(e->>'kelas'); ni := nullif(left(trim(coalesce(e->>'nis', '')), 20), ''); ns := nullif(left(regexp_replace(coalesce(e->>'nisn', ''), '\s', '', 'g'), 20), ''); ag := private.pj_agama(e->>'agama');
    if g = '' or kl is null or char_length(kl) > 12 then gagal := gagal || jsonb_build_object('nama', g, 'pesan', 'nama atau kelas kosong'); continue; end if; s := null;
    if ni is not null then select * into s from public.pj_siswa where nis = ni; end if; if s.id is null and ns is not null then select * into s from public.pj_siswa where nisn = ns; end if;
    if s.id is null then select * into s from public.pj_siswa where kelas = kl and lower(regexp_replace(trim(nama), '\s+', ' ', 'g')) = lower(g) and (nis is null or ni is null) and (nisn is null or ns is null) order by id limit 1; end if;
    begin
      if s.id is null then insert into public.pj_siswa(nama, kelas, nis, nisn, agama, aktif) values (g, kl, ni, ns, ag, true); baru := baru + 1;
      else
        if lower(s.nama) <> lower(g) or s.kelas <> kl then beda := beda || jsonb_build_object('nama', s.nama, 'kelas', s.kelas, 'rapor', g || ' (' || kl || ')'); end if;
        update public.pj_siswa set nis = coalesce(nis, ni), nisn = coalesce(nisn, ns), agama = coalesce(agama, ag) where id = s.id and (nis, nisn, agama) is distinct from (coalesce(nis, ni), coalesce(nisn, ns), coalesce(agama, ag)); if found then isi := isi + 1; end if;
      end if;
    exception when unique_violation or check_violation then gagal := gagal || jsonb_build_object('nama', g, 'pesan', 'NIS atau NISN sudah dipakai siswa lain'); end;
  end loop;
  for e in select * from jsonb_array_elements(p_guru) loop
    g := left(regexp_replace(trim(coalesce(e->>'nama', '')), '\s+', ' ', 'g'), 120); ns := lower(trim(coalesce(e->>'email', ''))); if g = '' or ns !~ '^[^\s@]{1,64}@[^\s@]{1,120}$' or exists (select 1 from public.pj_tautan where aplikasi = 'rapor' and username = ns) then continue; end if;
    select * into k from public.pj_akun q where q.peran in ('guru','admin') and lower(q.nama) = lower(g) and not exists (select 1 from public.pj_tautan t where t.aplikasi = 'rapor' and t.akun_id = q.id) limit 1; ada := found;
    if not ada then insert into public.pj_akun(username, nama, peran, cakupan, hash, wajib_ganti) values (private.pj_username_baru(g), g, 'guru', private.pj_daftar_kelas(e->'kelas'), extensions.crypt(private.pj_sandi_acak(), extensions.gen_salt('bf', 10)), true) returning * into k; gb := gb + 1; end if;
    insert into public.pj_tautan(aplikasi, username, akun_id) values ('rapor', ns, k.id);
  end loop;
  perform private.pj_catat(a, 'data dari Rapor SD', baru || ' siswa baru, ' || isi || ' dilengkapi, ' || gb || ' guru baru'); return json_build_object('ok', true, 'baru', baru, 'dilengkapi', isi, 'guru', gb, 'beda', beda, 'gagal', gagal);
end $f$;
create or replace function public.pj_ds_rapor_ambil(p_token text) returns json language plpgsql security definer set search_path = '' as $f$
declare a public.pj_akun := private.pj_sesi(p_token, array['admin']);
begin return json_build_object('ok', true, 'siswa', (select coalesce(json_agg(json_build_object('nama', nama, 'kelas', kelas, 'nis', nis, 'nisn', nisn, 'agama', agama, 'aktif', aktif is not false) order by kelas, lower(nama)), '[]') from public.pj_siswa),
  'guru', (select coalesce(json_agg(json_build_object('nama', k.nama, 'kelas', k.cakupan) order by lower(k.nama)), '[]') from public.pj_akun k where k.peran in ('guru','admin') and k.aktif and not exists (select 1 from public.pj_tautan t where t.aplikasi = 'rapor' and t.akun_id = k.id))); end $f$;

select private.thb_hak('pj_');
