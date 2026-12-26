-- thb_inti.sql v2.0.1 - inti keamanan semua aplikasi sekolah. Dipasang SEKALI per proyek Supabase (aman dijalankan ulang).
-- Sesudah itu tiap aplikasi baru cukup:  select private.thb_pasang('pr_', 'Presensi');  select private.thb_tabel('pr_', '{...}'::jsonb);
create extension if not exists pgcrypto with schema extensions;
create schema if not exists private;
create table if not exists private.thb_aplikasi (awalan text primary key, nama text not null, inti text not null, dipasang timestamptz not null default now());
create table if not exists private.thb_spek (awalan text not null, nama text not null, urutan int not null, spek jsonb not null, primary key (awalan, nama));

create or replace function private.thb_pasang(p_awalan text, p_nama text) returns text language plpgsql set search_path = '' as $pasang$
declare s text; f text; kode text;
begin
  if p_awalan !~ '^[a-z][a-z0-9]{1,5}_$' then raise exception 'Awalan harus 2-6 huruf kecil diakhiri garis bawah, misalnya pr_'; end if;
  s := $inti$
create table if not exists public.{{p}}pengaturan (
  id int primary key default 1 check (id = 1), nama text not null default '', pin_min int not null default 6 check (pin_min between 4 and 8),
  sandi_min int not null default 15 check (sandi_min between 8 and 40), diam_menit int not null default 30 check (diam_menit between 5 and 60),
  sesi_jam int not null default 8 check (sesi_jam between 1 and 12), maks_perangkat int not null default 3 check (maks_perangkat between 1 and 10),
  log_hari int not null default 180, kode_hash text, lain jsonb not null default '{}');
create table if not exists public.{{p}}akun (
  id bigint generated always as identity primary key, username text not null unique check (username ~ '^[a-z0-9_.]{3,30}$'), nama text not null check (char_length(nama) between 1 and 120),
  peran text not null check (peran in ('admin','guru','murid','ortu')), kelas text, cakupan text[], hash text not null, wajib_ganti boolean not null default false,
  aktif boolean not null default true, dibuat timestamptz not null default now(), terakhir_masuk timestamptz);
create table if not exists public.{{p}}sesi (
  hash text primary key, akun_id bigint not null references public.{{p}}akun(id) on delete cascade, dibuat timestamptz not null default clock_timestamp(),
  terakhir timestamptz not null default clock_timestamp(), perangkat text, ip text);
create index if not exists {{p}}sesi_akun on public.{{p}}sesi (akun_id);
create table if not exists public.{{p}}coba (kunci text primary key, gagal int not null default 0, tahap int not null default 0, mulai timestamptz not null default now(), sampai timestamptz);
create table if not exists public.{{p}}log (
  id bigint generated always as identity primary key, waktu timestamptz not null default now(), akun_id bigint, username text, peran text, aksi text not null,
  sasaran text, detail jsonb, ip text, perangkat text);
create index if not exists {{p}}log_waktu on public.{{p}}log (waktu desc);
do $d$ declare t text; begin
  foreach t in array array['pengaturan','akun','sesi','coba','log'] loop
    execute format('alter table public.%I enable row level security', '{{p}}' || t);
    execute format('revoke all on public.%I from public, anon, authenticated', '{{p}}' || t);
  end loop;
end $d$;

create or replace function private.{{p}}ip() returns text language sql stable set search_path = '' as $f$
  select nullif(trim(split_part(coalesce(h->>'cf-connecting-ip', h->>'x-real-ip', h->>'x-forwarded-for', ''), ',', 1)), '')
  from (select nullif(current_setting('request.headers', true), '')::json h) x $f$;

create or replace function private.{{p}}catat(a public.{{p}}akun, p_aksi text, p_sasaran text default null, p_detail jsonb default null) returns void language sql set search_path = '' as $f$
  insert into public.{{p}}log(akun_id, username, peran, aksi, sasaran, detail, ip) values (a.id, a.username, a.peran, p_aksi, left(p_sasaran, 200), p_detail, private.{{p}}ip()) $f$;

create or replace function private.{{p}}cek_rahasia(p text, p_peran text, p_user text) returns text language plpgsql stable set search_path = '' as $f$
declare g public.{{p}}pengaturan; i int; naik boolean := true; turun boolean := true; d int;
begin
  select * into g from public.{{p}}pengaturan;
  if p_peran = 'murid' then
    if p !~ ('^[0-9]{' || g.pin_min || ',8}$') then return 'PIN harus ' || g.pin_min || ' angka.'; end if;
    for i in 2..char_length(p) loop d := substr(p, i, 1)::int - substr(p, i - 1, 1)::int; naik := naik and d = 1; turun := turun and d = -1; end loop;
    if naik or turun or p ~ '^(\d)\1+$' or p ~ '^(\d\d)\1+$' or p ~ '^(\d{3})\1$' or p ~ '^(\d)\1(\d)\2(\d)\3$' or p ~ '^(\d)\1\1(\d)\2\2$' or p = '123450' then return 'PIN terlalu mudah ditebak.'; end if;
  else
    if char_length(p) < g.sandi_min then return 'Kata sandi minimal ' || g.sandi_min || ' karakter. Kalimat dengan spasi boleh.'; end if;
    if char_length(p) > 72 then return 'Kata sandi maksimal 72 karakter.'; end if;
    if char_length(p_user) >= 4 and position(lower(p_user) in lower(p)) > 0 or lower(p) ~ '(password|katasandi|kata sandi|12345678|qwerty|tunasharum|tunas harum|semarang)' or p ~ '^(.)\1+$' then return 'Kata sandi terlalu mudah ditebak.'; end if;
    if g.sandi_min < 15 and not (p ~ '[A-Za-z]' and p ~ '[0-9]') then return 'Kata sandi harus memuat huruf dan angka.'; end if;
  end if;
  return null;
end $f$;

-- catat satu kegagalan; 5 kali dalam 30 menit = terkunci dengan lama yang makin panjang. Hasil: sisa percobaan (0 = terkunci)
create or replace function private.{{p}}gagal(p_kunci text, p_batas int, p_menit int[]) returns int language plpgsql set search_path = '' as $f$
declare c public.{{p}}coba;
begin
  insert into public.{{p}}coba as x (kunci, gagal) values (p_kunci, 1) on conflict (kunci) do update set
    gagal = case when x.mulai < now() - interval '30 minutes' then 1 else x.gagal + 1 end, mulai = case when x.mulai < now() - interval '30 minutes' then now() else x.mulai end,
    tahap = case when x.mulai < now() - interval '1 day' then 0 else x.tahap end returning * into c;
  if c.gagal >= p_batas then
    update public.{{p}}coba set gagal = 0, mulai = now(), tahap = tahap + 1, sampai = now() + make_interval(mins => p_menit[least(tahap + 1, array_length(p_menit, 1))]) where kunci = p_kunci; return 0;
  end if;
  return p_batas - c.gagal;
end $f$;
create or replace function private.{{p}}terkunci(p_kunci text) returns text language sql stable set search_path = '' as $f$
  select 'Terlalu banyak percobaan. Coba lagi pukul ' || to_char(sampai at time zone 'Asia/Jakarta', 'HH24:MI') || ' WIB.' from public.{{p}}coba where kunci = p_kunci and sampai > now() $f$;

-- dipanggil di baris pertama SETIAP fungsi data
create or replace function private.{{p}}sesi(p_token text, p_peran text[] default null, p_boleh_wajib boolean default false) returns public.{{p}}akun language plpgsql set search_path = '' as $f$
declare a public.{{p}}akun; g public.{{p}}pengaturan; h text := encode(sha256(convert_to(coalesce(p_token, ''), 'UTF8')), 'hex'); s public.{{p}}sesi;
begin
  select * into g from public.{{p}}pengaturan;
  select * into s from public.{{p}}sesi where hash = h and terakhir > clock_timestamp() - make_interval(mins => g.diam_menit) and dibuat > clock_timestamp() - make_interval(hours => g.sesi_jam);
  if not found then raise exception 'SESI_HABIS'; end if;
  select * into a from public.{{p}}akun where id = s.akun_id and aktif;
  if not found then raise exception 'SESI_HABIS'; end if;
  if a.wajib_ganti and not p_boleh_wajib then raise exception 'WAJIB_GANTI'; end if;
  if p_peran is not null and not (a.peran = any (p_peran)) then raise exception 'TIDAK_BERHAK'; end if;
  if s.terakhir < clock_timestamp() - interval '20 seconds' then update public.{{p}}sesi set terakhir = clock_timestamp() where hash = h; end if;
  return a;
end $f$;

-- konfirmasi ulang kata sandi untuk tindakan berisiko. null = benar, selain itu pesan kesalahan (kegagalan ikut dihitung ke penguncian)
create or replace function private.{{p}}konfirmasi(a public.{{p}}akun, p_sandi text) returns text language plpgsql set search_path = '' as $f$
declare k text := 'u:' || a.username; m text := private.{{p}}terkunci('u:' || a.username); n int;
begin
  if m is not null then return m; end if;
  if a.hash = extensions.crypt(coalesce(p_sandi, ''), a.hash) then return null; end if;
  n := private.{{p}}gagal(k, 5, array[15, 60, 240]); perform private.{{p}}catat(a, 'konfirmasi_salah'); return 'Kata sandi Anda salah. Sisa ' || n || ' percobaan.';
end $f$;

create or replace function private.{{p}}profil(a public.{{p}}akun) returns json language sql stable set search_path = '' as $f$
  select json_build_object('id', a.id, 'username', a.username, 'nama', a.nama, 'peran', a.peran, 'kelas', a.kelas, 'cakupan', a.cakupan, 'wajib_ganti', a.wajib_ganti,
    'terakhir_masuk', a.terakhir_masuk, 'diam_menit', g.diam_menit, 'pin_min', g.pin_min, 'sandi_min', g.sandi_min) from public.{{p}}pengaturan g $f$;

create or replace function public.{{p}}masuk(p_user text, p_rahasia text, p_perangkat text default null) returns json language plpgsql security definer set search_path = '' as $f$
declare u text := lower(trim(coalesce(p_user, ''))); a public.{{p}}akun; g public.{{p}}pengaturan; ip text := private.{{p}}ip(); m text; t text; n int; ada boolean;
begin
  if char_length(u) > 40 or char_length(coalesce(p_rahasia, '')) > 100 then return json_build_object('ok', false, 'pesan', 'Username atau PIN/kata sandi salah.'); end if;
  select * into g from public.{{p}}pengaturan;
  m := coalesce(private.{{p}}terkunci('u:' || u), case when ip is not null then private.{{p}}terkunci('ip:' || ip) end);
  if m is not null then return json_build_object('ok', false, 'terkunci', true, 'pesan', m); end if;
  select * into a from public.{{p}}akun where username = u; ada := found;
  -- bcrypt tetap dihitung untuk username yang tidak ada, supaya lama prosesnya sama
  if extensions.crypt(coalesce(p_rahasia, ''), case when ada then a.hash else '$2a$10$C6UzMDM.H6dfI/f/IKcEeO7ZQpZ7x5W2Yg0Yw3nq0m3Q1b6b0eK2e' end) = a.hash and ada and a.aktif then
    delete from public.{{p}}coba where kunci = 'u:' || u;
    delete from public.{{p}}sesi where hash in (select hash from public.{{p}}sesi where akun_id = a.id order by terakhir desc offset g.maks_perangkat - 1);
    t := encode(extensions.gen_random_bytes(32), 'hex');
    insert into public.{{p}}sesi(hash, akun_id, perangkat, ip) values (encode(sha256(convert_to(t, 'UTF8')), 'hex'), a.id, left(p_perangkat, 80), ip);
    update public.{{p}}akun set terakhir_masuk = now() where id = a.id;
    insert into public.{{p}}log(akun_id, username, peran, aksi, ip, perangkat) values (a.id, a.username, a.peran, 'masuk', ip, left(p_perangkat, 80));
    if random() < .03 then
      delete from public.{{p}}sesi where dibuat < now() - interval '1 day'; delete from public.{{p}}coba where mulai < now() - interval '2 days' and coalesce(sampai, now()) <= now(); delete from public.{{p}}log where waktu < now() - make_interval(days => g.log_hari);
    end if;
    return json_build_object('ok', true, 'token', t, 'akun', private.{{p}}profil(a));
  end if;
  n := private.{{p}}gagal('u:' || u, 5, case when a.peran in ('admin','guru') then array[15, 60, 240] else array[5, 15, 60] end);
  if ip is not null then perform private.{{p}}gagal('ip:' || ip, 150, array[15, 30, 60]); end if;
  insert into public.{{p}}log(akun_id, username, peran, aksi, ip, perangkat) values (a.id, left(u, 30), a.peran, case when n = 0 then 'terkunci' else 'gagal_masuk' end, ip, left(p_perangkat, 80));
  return json_build_object('ok', false, 'terkunci', n = 0, 'pesan', case when n = 0 then private.{{p}}terkunci('u:' || u) else 'Username atau PIN/kata sandi salah. Sisa ' || n || ' percobaan.' end);
end $f$;

create or replace function public.{{p}}saya(p_token text) returns json language plpgsql security definer set search_path = '' as $f$
declare a public.{{p}}akun := private.{{p}}sesi(p_token, null, true); begin return json_build_object('ok', true, 'akun', private.{{p}}profil(a)); end $f$;

create or replace function public.{{p}}keluar(p_token text, p_semua boolean default false) returns json language plpgsql security definer set search_path = '' as $f$
declare h text := encode(sha256(convert_to(coalesce(p_token, ''), 'UTF8')), 'hex'); a public.{{p}}akun;
begin
  select k.* into a from public.{{p}}sesi s join public.{{p}}akun k on k.id = s.akun_id where s.hash = h;
  if found then
    if p_semua then delete from public.{{p}}sesi where akun_id = a.id; else delete from public.{{p}}sesi where hash = h; end if;
    perform private.{{p}}catat(a, case when p_semua then 'keluar_semua' else 'keluar' end);
  end if;
  return json_build_object('ok', true);
end $f$;

create or replace function public.{{p}}ganti_rahasia(p_token text, p_lama text, p_baru text) returns json language plpgsql security definer set search_path = '' as $f$
declare a public.{{p}}akun := private.{{p}}sesi(p_token, null, true); m text;
begin
  m := coalesce(private.{{p}}konfirmasi(a, p_lama), private.{{p}}cek_rahasia(p_baru, a.peran, a.username)); if m is not null then return json_build_object('ok', false, 'pesan', m); end if;
  if p_lama = p_baru then return json_build_object('ok', false, 'pesan', 'Yang baru harus berbeda dari yang lama.'); end if;
  update public.{{p}}akun set hash = extensions.crypt(p_baru, extensions.gen_salt('bf', 10)), wajib_ganti = false where id = a.id;
  delete from public.{{p}}sesi where akun_id = a.id and hash <> encode(sha256(convert_to(p_token, 'UTF8')), 'hex');
  perform private.{{p}}catat(a, 'ganti_rahasia'); return json_build_object('ok', true, 'pesan', 'Berhasil diganti. Perangkat lain sudah dikeluarkan.');
end $f$;

-- admin pertama: hanya dengan kode penyiapan, sekali pakai
create or replace function public.{{p}}admin_pertama(p_kode text, p_user text, p_nama text, p_rahasia text) returns json language plpgsql security definer set search_path = '' as $f$
declare g public.{{p}}pengaturan; m text; u text := lower(trim(p_user)); a public.{{p}}akun;
begin
  select * into g from public.{{p}}pengaturan for update; m := private.{{p}}terkunci('kode'); if m is not null then return json_build_object('ok', false, 'pesan', m); end if;
  if g.kode_hash is null or exists (select 1 from public.{{p}}akun where peran = 'admin') then return json_build_object('ok', false, 'pesan', 'Admin sudah ada. Silakan masuk.'); end if;
  if g.kode_hash <> extensions.crypt(coalesce(p_kode, ''), g.kode_hash) then perform private.{{p}}gagal('kode', 5, array[60, 240, 1440]); return json_build_object('ok', false, 'pesan', 'Kode penyiapan salah.'); end if;
  m := private.{{p}}cek_rahasia(p_rahasia, 'admin', u); if m is not null then return json_build_object('ok', false, 'pesan', m); end if;
  if u !~ '^[a-z0-9_.]{3,30}$' then return json_build_object('ok', false, 'pesan', 'Username 3-30 huruf kecil, angka, titik, atau garis bawah.'); end if;
  insert into public.{{p}}akun(username, nama, peran, hash) values (u, trim(p_nama), 'admin', extensions.crypt(p_rahasia, extensions.gen_salt('bf', 10))) returning * into a;
  update public.{{p}}pengaturan set kode_hash = null where id = 1; perform private.{{p}}catat(a, 'admin_pertama'); return json_build_object('ok', true, 'pesan', 'Admin dibuat. Silakan masuk.');
end $f$;
create or replace function public.{{p}}perlu_admin() returns boolean language sql security definer set search_path = '' as $f$ select kode_hash is not null and not exists (select 1 from public.{{p}}akun where peran = 'admin') from public.{{p}}pengaturan $f$;

create or replace function public.{{p}}akun_daftar(p_token text, p_cari text default null, p_peran text default null, p_kelas text default null, p_halaman int default 1) returns json language plpgsql security definer set search_path = '' as $f$
declare a public.{{p}}akun := private.{{p}}sesi(p_token, array['admin','guru']); r json; n bigint;
begin
  with x as (select k.id, k.username, k.nama, k.peran, k.kelas, k.cakupan, k.aktif, k.wajib_ganti, k.terakhir_masuk, (select c.sampai from public.{{p}}coba c where c.kunci = 'u:' || k.username and c.sampai > now()) terkunci
    from public.{{p}}akun k where (a.peran = 'admin' or (k.peran in ('murid','ortu') and (a.cakupan is null or k.kelas = any (a.cakupan))))
      and (nullif(p_peran, '') is null or k.peran = p_peran) and (nullif(p_kelas, '') is null or k.kelas = p_kelas) and (nullif(p_cari, '') is null or position(lower(p_cari) in lower(k.nama || ' ' || k.username)) > 0))
  select (select count(*) from x), (select coalesce(json_agg(y), '[]') from (select * from x order by peran, kelas nulls first, nama limit 50 offset (greatest(p_halaman, 1) - 1) * 50) y) into n, r;
  return json_build_object('ok', true, 'total', n, 'baris', r);
end $f$;

create or replace function private.{{p}}boleh_kelola(a public.{{p}}akun, p_peran text, p_kelas text) returns boolean language sql immutable set search_path = '' as $f$
  select a.peran = 'admin' or (a.peran = 'guru' and p_peran in ('murid','ortu') and (a.cakupan is null or p_kelas = any (a.cakupan))) $f$;

create or replace function private.{{p}}pin_acak() returns text language plpgsql set search_path = '' as $f$
declare p text; n int; begin select pin_min into n from public.{{p}}pengaturan;
  loop p := ''; for i in 1..n loop p := p || (get_byte(extensions.gen_random_bytes(1), 0) % 10); end loop; exit when private.{{p}}cek_rahasia(p, 'murid', '') is null; end loop; return p; end $f$;

-- buat/ubah/reset akun. p_isi: {id?, username, nama, peran, kelas, cakupan, aktif, rahasia?, reset?}. Mengubah akun guru/admin perlu p_sandi (kata sandi pelaku)
create or replace function public.{{p}}akun_simpan(p_token text, p_isi jsonb, p_sandi text default null) returns json language plpgsql security definer set search_path = '' as $f$
declare a public.{{p}}akun := private.{{p}}sesi(p_token, array['admin','guru']); k public.{{p}}akun; m text; r text := nullif(p_isi->>'rahasia', ''); baru text; pr text; kl text; u text; ck text[];
begin
  if p_isi->>'id' is not null then select * into k from public.{{p}}akun where id = (p_isi->>'id')::bigint; if not found or not private.{{p}}boleh_kelola(a, k.peran, k.kelas) then raise exception 'TIDAK_BERHAK'; end if; end if;
  pr := coalesce(p_isi->>'peran', k.peran, 'murid'); kl := case when p_isi ? 'kelas' then nullif(p_isi->>'kelas', '') else k.kelas end; u := lower(trim(coalesce(p_isi->>'username', k.username)));
  ck := case when p_isi ? 'cakupan' then (select nullif(array_agg(x), '{}') from jsonb_array_elements_text(case when jsonb_typeof(p_isi->'cakupan') = 'array' then p_isi->'cakupan' else '[]' end) x) else k.cakupan end;
  if not private.{{p}}boleh_kelola(a, pr, kl) then raise exception 'TIDAK_BERHAK'; end if;
  if pr in ('admin','guru') or k.peran in ('admin','guru') then m := private.{{p}}konfirmasi(a, p_sandi); if m is not null then return json_build_object('ok', false, 'konfirmasi', true, 'pesan', m); end if; end if;
  if k.peran = 'admin' and (pr <> 'admin' or coalesce((p_isi->>'aktif')::boolean, true) = false) and (select count(*) from public.{{p}}akun where peran = 'admin' and aktif) <= 1 then return json_build_object('ok', false, 'pesan', 'Harus ada minimal satu admin aktif.'); end if;
  if u is null or u !~ '^[a-z0-9_.]{3,30}$' then return json_build_object('ok', false, 'pesan', 'Username 3-30 huruf kecil, angka, titik, atau garis bawah.'); end if;
  if r is not null then m := private.{{p}}cek_rahasia(r, pr, u); if m is not null then return json_build_object('ok', false, 'pesan', m); end if; end if;
  if r is null and (k.id is null or coalesce((p_isi->>'reset')::boolean, false)) then baru := case when pr in ('murid','ortu') then private.{{p}}pin_acak() else 'thb-' || encode(extensions.gen_random_bytes(6), 'hex') || '-' || encode(extensions.gen_random_bytes(3), 'hex') end; r := baru; end if;
  if k.id is null then
    insert into public.{{p}}akun(username, nama, peran, kelas, cakupan, hash, wajib_ganti) values (u, trim(p_isi->>'nama'), pr, kl, ck, extensions.crypt(r, extensions.gen_salt('bf', 10)), pr in ('admin','guru')) returning * into k;
    perform private.{{p}}catat(a, 'akun_dibuat', k.username, jsonb_build_object('peran', pr, 'kelas', kl));
  else
    update public.{{p}}akun set username = u, nama = coalesce(nullif(trim(p_isi->>'nama'), ''), nama), peran = pr, kelas = kl, cakupan = ck, aktif = coalesce((p_isi->>'aktif')::boolean, aktif),
      hash = case when r is null then hash else extensions.crypt(r, extensions.gen_salt('bf', 10)) end, wajib_ganti = case when r is null then wajib_ganti else pr in ('admin','guru') and k.id <> a.id end where id = k.id;
    if r is not null or coalesce((p_isi->>'aktif')::boolean, true) = false then delete from public.{{p}}sesi where akun_id = k.id; delete from public.{{p}}coba where kunci = 'u:' || k.username; end if;
    perform private.{{p}}catat(a, case when r is not null then 'akun_direset' else 'akun_diubah' end, u, p_isi - 'rahasia');
  end if;
  return json_build_object('ok', true, 'id', k.id, 'username', u, 'rahasia_baru', baru);
exception when unique_violation then return json_build_object('ok', false, 'pesan', 'Username sudah dipakai.'); when not_null_violation or check_violation then return json_build_object('ok', false, 'pesan', 'Nama belum diisi atau isian tidak sah.');
end $f$;

-- impor banyak murid: [{nama, kelas, username?}] maks. 40 per panggilan (klien memecahnya). Username dan PIN dibuat otomatis, PIN hanya ditampilkan sekali
create or replace function public.{{p}}akun_impor(p_token text, p_baris jsonb) returns json language plpgsql security definer set search_path = '' as $f$
declare a public.{{p}}akun := private.{{p}}sesi(p_token, array['admin','guru']); x jsonb; o jsonb := '[]'; g text; u text; d text; i int; p text; kl text; n int := 0;
begin
  if jsonb_typeof(p_baris) <> 'array' or jsonb_array_length(p_baris) > 40 then return json_build_object('ok', false, 'pesan', 'Maksimal 40 murid sekali kirim.'); end if;
  for x in select * from jsonb_array_elements(p_baris) loop
    kl := nullif(trim(x->>'kelas'), ''); g := trim(coalesce(x->>'nama', ''));
    if g = '' or not private.{{p}}boleh_kelola(a, 'murid', kl) then o := o || jsonb_build_object('nama', g, 'kelas', kl, 'gagal', case when g = '' then 'nama kosong' else 'di luar kelas Anda' end); continue; end if;
    d := lower(trim(coalesce(x->>'username', ''))); if d !~ '^[a-z0-9_.]{3,30}$' then d := left(regexp_replace(lower(split_part(g, ' ', 1) || coalesce(left(nullif(split_part(g, ' ', 2), ''), 1), '')), '[^a-z0-9]', '', 'g'), 20); if char_length(d) < 3 then d := d || 'thb'; end if; end if;
    u := d; i := 1; while exists (select 1 from public.{{p}}akun where username = u) loop i := i + 1; u := d || i; end loop;
    p := private.{{p}}pin_acak(); insert into public.{{p}}akun(username, nama, peran, kelas, hash) values (u, left(g, 120), 'murid', kl, extensions.crypt(p, extensions.gen_salt('bf', 10))); o := o || jsonb_build_object('nama', g, 'kelas', kl, 'username', u, 'pin', p); n := n + 1;
  end loop;
  perform private.{{p}}catat(a, 'akun_diimpor', n || ' murid'); return json_build_object('ok', true, 'jumlah', n, 'baris', o);
end $f$;

create or replace function public.{{p}}akun_hapus(p_token text, p_id bigint, p_sandi text) returns json language plpgsql security definer set search_path = '' as $f$
declare a public.{{p}}akun := private.{{p}}sesi(p_token, array['admin','guru']); k public.{{p}}akun; m text;
begin
  select * into k from public.{{p}}akun where id = p_id; if not found or not private.{{p}}boleh_kelola(a, k.peran, k.kelas) or k.id = a.id then raise exception 'TIDAK_BERHAK'; end if;
  m := private.{{p}}konfirmasi(a, p_sandi); if m is not null then return json_build_object('ok', false, 'konfirmasi', true, 'pesan', m); end if;
  delete from public.{{p}}akun where id = k.id; perform private.{{p}}catat(a, 'akun_dihapus', k.username, jsonb_build_object('nama', k.nama, 'peran', k.peran, 'kelas', k.kelas)); return json_build_object('ok', true);
end $f$;

create or replace function public.{{p}}buka_kunci(p_token text, p_id bigint) returns json language plpgsql security definer set search_path = '' as $f$
declare a public.{{p}}akun := private.{{p}}sesi(p_token, array['admin','guru']); k public.{{p}}akun;
begin
  select * into k from public.{{p}}akun where id = p_id; if not found or not private.{{p}}boleh_kelola(a, k.peran, k.kelas) then raise exception 'TIDAK_BERHAK'; end if;
  delete from public.{{p}}coba where kunci = 'u:' || k.username; perform private.{{p}}catat(a, 'kunci_dibuka', k.username); return json_build_object('ok', true);
end $f$;

create or replace function public.{{p}}keamanan(p_token text) returns json language plpgsql security definer set search_path = '' as $f$
declare a public.{{p}}akun := private.{{p}}sesi(p_token);
begin
  return json_build_object('ok', true,
    'perangkat', (select coalesce(json_agg(x), '[]') from (select k.nama, k.username, s.perangkat, s.ip, s.dibuat, s.terakhir from public.{{p}}sesi s join public.{{p}}akun k on k.id = s.akun_id where a.peran = 'admin' or k.id = a.id order by s.terakhir desc limit 100) x),
    'terkunci', (select coalesce(json_agg(x), '[]') from (select k.id, k.nama, k.username, k.kelas, c.sampai from public.{{p}}coba c join public.{{p}}akun k on c.kunci = 'u:' || k.username where c.sampai > now() and private.{{p}}boleh_kelola(a, k.peran, k.kelas)) x),
    'log', (select coalesce(json_agg(x), '[]') from (select waktu, username, peran, aksi, sasaran, ip, perangkat from public.{{p}}log l where a.peran = 'admin' or l.akun_id = a.id order by l.id desc limit 200) x),
    'pengaturan', case when a.peran = 'admin' then (select json_build_object('nama', nama, 'pin_min', pin_min, 'sandi_min', sandi_min, 'diam_menit', diam_menit, 'sesi_jam', sesi_jam, 'maks_perangkat', maks_perangkat) from public.{{p}}pengaturan) end);
end $f$;

create or replace function public.{{p}}atur(p_token text, p_isi jsonb, p_sandi text) returns json language plpgsql security definer set search_path = '' as $f$
declare a public.{{p}}akun := private.{{p}}sesi(p_token, array['admin']); m text := private.{{p}}konfirmasi(a, p_sandi);
begin
  if m is not null then return json_build_object('ok', false, 'konfirmasi', true, 'pesan', m); end if;
  if coalesce((p_isi->>'keluarkan_semua')::boolean, false) then delete from public.{{p}}sesi where akun_id <> a.id; perform private.{{p}}catat(a, 'keluarkan_semua'); return json_build_object('ok', true, 'pesan', 'Semua pengguna lain sudah dikeluarkan.'); end if;
  update public.{{p}}pengaturan set pin_min = coalesce((p_isi->>'pin_min')::int, pin_min), sandi_min = coalesce((p_isi->>'sandi_min')::int, sandi_min), diam_menit = coalesce((p_isi->>'diam_menit')::int, diam_menit), sesi_jam = coalesce((p_isi->>'sesi_jam')::int, sesi_jam), maks_perangkat = coalesce((p_isi->>'maks_perangkat')::int, maks_perangkat) where id = 1;
  perform private.{{p}}catat(a, 'pengaturan_diubah', null, p_isi); return json_build_object('ok', true, 'pesan', 'Pengaturan disimpan.');
exception when check_violation then return json_build_object('ok', false, 'pesan', 'Nilai pengaturan di luar batas aman.');
end $f$;
$inti$;
  execute replace(s, '{{p}}', p_awalan);
  execute format('insert into public.%I(id, nama) values (1, %L) on conflict (id) do update set nama = excluded.nama', p_awalan || 'pengaturan', p_nama);
  insert into private.thb_aplikasi(awalan, nama, inti) values (p_awalan, p_nama, '2.0') on conflict (awalan) do update set nama = excluded.nama, inti = excluded.inti;
  perform private.thb_hak(p_awalan);
  execute format('select case when exists (select 1 from public.%I where peran = ''admin'') then null else ''THB-'' || upper(encode(extensions.gen_random_bytes(5), ''hex'')) end', p_awalan || 'akun') into kode;
  if kode is not null then execute format('update public.%I set kode_hash = extensions.crypt(%L, extensions.gen_salt(''bf'', 10)) where id = 1', p_awalan || 'pengaturan', kode); return 'Terpasang ' || p_awalan || '. Kode penyiapan admin pertama (sekali pakai): ' || kode; end if;
  return 'Inti ' || p_awalan || ' diperbarui.';
end $pasang$;

-- hanya fungsi public berawalan aplikasi yang boleh dipanggil dari web; fungsi private tidak pernah
create or replace function private.thb_hak(p_awalan text) returns void language plpgsql set search_path = '' as $f$
declare r record; begin
  for r in select p.oid::regprocedure f, n.nspname s from pg_catalog.pg_proc p join pg_catalog.pg_namespace n on n.oid = p.pronamespace where (n.nspname = 'public' and left(p.proname, length(p_awalan)) = p_awalan) or (n.nspname = 'private' and (left(p.proname, length(p_awalan)) = p_awalan or left(p.proname, 4) = 'thb_')) loop
    execute format('revoke all on function %s from public, anon, authenticated', r.f);
    if r.s = 'public' then execute format('grant execute on function %s to anon, authenticated', r.f); end if;
  end loop;
end $f$;

-- ===================================================================== TABEL DATA DARI SPESIFIKASI
-- spek: {"nama":"nilai","kolom":[{"nama":"murid_id","jenis":"rujukan","ke":"murid","wajib":true}, ...],
--        "hak":{"admin":"lihat tambah ubah hapus","guru":"lihat tambah ubah","murid":"lihat"},
--        "batas":{"guru":"murid_id.kelas","murid":"murid_id.akun_id"}, "unik":[["murid_id","tanggal"]], "urut":"tanggal", "saring":["murid_id.kelas"]}
-- jenis kolom: teks, paragraf, angka, bulat, uang, tanggal, waktu, ya_tidak, pilihan, rujukan
-- kunci urut: pilihan menurut urutan daftarnya, rujukan menurut namanya, teks tanpa membedakan huruf besar
create or replace function private.thb_urut(d jsonb, u text, pl text[]) returns jsonb language sql immutable set search_path = '' as $f$
  select case when array_position(pl, d->>u) is not null then to_jsonb(array_position(pl, d->>u)) else (select case jsonb_typeof(v) when 'string' then to_jsonb(lower(v #>> '{}')) when 'null' then null else v end from (select coalesce(d->(u || '_teks'), d->u) v) t) end $f$;
create or replace function private.thb_syarat(p_awalan text, p_spek jsonb, r text) returns text language plpgsql immutable set search_path = '' as $f$
declare pr text; b text; o text[] := '{}'; e text; ujung text; ke text;
begin
  for pr in select jsonb_object_keys(p_spek->'hak') loop
    if coalesce(p_spek->'hak'->>pr, '') = '' then continue; end if;
    b := p_spek->'batas'->>pr;
    if b is null then o := o || format('a.peran = %L', pr); continue; end if;
    ujung := split_part(b || '.', '.', case when position('.' in b) > 0 then 2 else 1 end);
    if position('.' in b) > 0 then
      select k->>'ke' into ke from jsonb_array_elements(p_spek->'kolom') k where k->>'nama' = split_part(b, '.', 1);
      if ke is null then raise exception 'batas %: kolom % bukan rujukan', pr, split_part(b, '.', 1); end if;
      e := format('(select x.%I from public.%I x where x.id = %s.%I)', ujung, p_awalan || ke, r, split_part(b, '.', 1));
    else e := format('%s.%I', r, b); end if;
    if ujung = 'kelas' then
      o := o || case when pr = 'guru' then format('(a.peran = ''guru'' and (a.cakupan is null or %s = any (a.cakupan)))', e) else format('(a.peran = %L and %s = a.kelas)', pr, e) end;
    else o := o || format('(a.peran = %L and %s = a.id)', pr, e); end if;
  end loop;
  return coalesce(nullif(array_to_string(o, ' or '), ''), 'false');
end $f$;

create or replace function private.thb_tabel(p_awalan text, p_spek jsonb) returns text language plpgsql set search_path = '' as $tabel$
declare
  t text := p_spek->>'nama'; n text := p_awalan || (p_spek->>'nama'); k jsonb; nk text; jn text; tp text; c text[] := '{}'; ck text; cari text[] := '{}'; saring text[] := '{}'; label text[] := '{}'; bawaan text := ''; u jsonb; x text; ke text;
  boleh jsonb := '{}'; aksi text; urut text := coalesce(p_spek->>'urut', 'id'); s text; tampil text;
begin
  if t !~ '^[a-z][a-z0-9_]{1,25}$' or t in ('akun','sesi','coba','log','pengaturan') then raise exception 'Nama tabel % tidak boleh', t; end if;
  if not exists (select 1 from private.thb_aplikasi where awalan = p_awalan) then raise exception 'Jalankan private.thb_pasang(%) dulu', p_awalan; end if;
  execute format('create table if not exists public.%I (id bigint generated always as identity primary key, dibuat timestamptz not null default now(), diubah timestamptz not null default now(), oleh bigint)', n);
  execute format('alter table public.%I enable row level security', n); execute format('revoke all on public.%I from public, anon, authenticated', n);
  foreach aksi in array array['lihat','tambah','ubah','hapus'] loop
    select boleh || jsonb_build_object(aksi, coalesce(jsonb_agg(h.key) filter (where h.value ~ ('\m' || aksi || '\M')), '[]')) into boleh from jsonb_each_text(p_spek->'hak') h;
  end loop;
  for k in select * from jsonb_array_elements(p_spek->'kolom') loop
    nk := k->>'nama'; jn := coalesce(k->>'jenis', 'teks'); if nk !~ '^[a-z][a-z0-9_]{0,30}$' or nk in ('id','dibuat','diubah','oleh') then raise exception 'Nama kolom % tidak boleh', nk; end if;
    tp := case jn when 'teks' then 'text' when 'paragraf' then 'text' when 'pilihan' then 'text' when 'angka' then 'numeric' when 'uang' then 'numeric(14,0)' when 'bulat' then 'integer' when 'tanggal' then 'date' when 'waktu' then 'time' when 'ya_tidak' then 'boolean' when 'rujukan' then 'bigint' end;
    if tp is null then raise exception 'Jenis kolom % tidak dikenal', jn; end if;
    execute format('alter table public.%I add column if not exists %I %s', n, nk, tp); c := c || nk;
    ck := case when coalesce((k->>'wajib')::boolean, false) then format('%I is not null', nk) || case when tp = 'text' then format(' and trim(%I) <> ''''', nk) else '' end else 'true' end;
    if jn in ('teks','paragraf') then ck := ck || format(' and (%I is null or char_length(%I) <= %s)', nk, nk, coalesce((k->>'maks')::int, case when jn = 'teks' then 200 else 4000 end)); end if;
    if jn = 'pilihan' then ck := ck || format(' and (%I is null or %I = any (%L))', nk, nk, (select array_agg(v) from jsonb_array_elements_text(k->'isi') v)); end if;
    if jn in ('angka','bulat','uang') then ck := ck || coalesce(format(' and (%I is null or %I >= %s)', nk, nk, (k->>'min')::numeric), '') || coalesce(format(' and (%I is null or %I <= %s)', nk, nk, (k->>'maks')::numeric), ''); end if;
    x := left('cek_' || n || '_' || nk, 63); execute format('alter table public.%I drop constraint if exists %I', n, x); execute format('alter table public.%I add constraint %I check (%s) not valid', n, x, ck);
    if jn = 'rujukan' then ke := p_awalan || (k->>'ke'); tampil := coalesce(k->>'tampil', 'nama'); x := left('ruj_' || n || '_' || nk, 63);
      if k->>'ke' = 'akun' then ke := p_awalan || 'akun'; end if;
      execute format('alter table public.%I drop constraint if exists %I', n, x); execute format('alter table public.%I add constraint %I foreign key (%I) references public.%I(id) on delete %s not valid', n, x, nk, ke, case when coalesce((k->>'ikut_hapus')::boolean, false) then 'cascade' else 'restrict' end);
      execute format('create index if not exists %I on public.%I (%I)', left('ix_' || n || '_' || nk, 63), n, nk); label := label || format('%L, (select x.%I from public.%I x where x.id = r.%I)', nk || '_teks', tampil, ke, nk); cari := cari || format('(select x.%I::text from public.%I x where x.id = r.%I)', tampil, ke, nk);
    end if;
    if jn = 'tanggal' then execute format('create index if not exists %I on public.%I (%I)', left('ix_' || n || '_' || nk, 63), n, nk); saring := saring || format('(p_saring->>%L is null or r.%I >= (p_saring->>%L)::date) and (p_saring->>%L is null or r.%I <= (p_saring->>%L)::date)', nk || '_dari', nk, nk || '_dari', nk || '_sampai', nk, nk || '_sampai'); end if;
    if coalesce((k->>'cari')::boolean, false) or jn = 'teks' then cari := cari || format('r.%I::text', nk); end if;
    saring := saring || format('(p_saring->>%L is null or r.%I::text = p_saring->>%L)', nk, nk, nk);
    if coalesce((k->>'unik')::boolean, false) then execute format('create unique index if not exists %I on public.%I (%I)', left('uk_' || n || '_' || nk, 63), n, nk); end if;
    if k ? 'bawaan' then bawaan := bawaan || case when k->>'bawaan' = 'hari ini' then format('r.%I := coalesce(r.%I, (now() at time zone ''Asia/Jakarta'')::date); ', nk, nk) else format('r.%I := coalesce(r.%I, %L); ', nk, nk, k->>'bawaan') end; end if;
  end loop;
  for u in select * from jsonb_array_elements(coalesce(p_spek->'unik', '[]')) loop select string_agg(format('%I', v), ', ') into x from jsonb_array_elements_text(u) v; execute format('create unique index if not exists %I on public.%I (%s)', left('uk_' || n || '_' || (select string_agg(v, '_') from jsonb_array_elements_text(u) v), 63), n, x); end loop;
  for x in select * from jsonb_array_elements_text(coalesce(p_spek->'saring', '[]')) loop
    if position('.' in x) > 0 then select q->>'ke' into ke from jsonb_array_elements(p_spek->'kolom') q where q->>'nama' = split_part(x, '.', 1); saring := saring || format('(p_saring->>%L is null or (select y.%I::text from public.%I y where y.id = r.%I) = p_saring->>%L)', x, split_part(x, '.', 2), p_awalan || ke, split_part(x, '.', 1), x); end if;
  end loop;

  -- LIHAT
  s := $q$create or replace function public.__N___lihat(p_token text, p_cari text default null, p_saring jsonb default '{}', p_urut text default null, p_turun boolean default false, p_halaman int default 1, p_per int default 50) returns json language plpgsql security definer set search_path = '' as $f$
declare a public.__P__akun := private.__P__sesi(p_token, __LIHAT__); j json; n bigint; u text := case when p_urut = any (__KOLOM__) then p_urut else __URUT__ end; pl text[] := coalesce((select array_agg(x.v order by x.o) from jsonb_array_elements_text(__ISI__::jsonb -> u) with ordinality x(v, o)), '{}'); per int := least(greatest(coalesce(p_per, 50), 1), 1000); hl int := greatest(coalesce(p_halaman, 1), 1);
begin
  p_cari := nullif(trim(p_cari), ''); p_saring := coalesce((select jsonb_object_agg(key, value) from jsonb_each(p_saring) where value not in ('""', 'null')), '{}');
  select count(*) into n from public.__N__ r where (__SYARAT_R__) and (p_cari is null or position(lower(p_cari) in lower(concat_ws(' ', __CARI__))) > 0) and __SARING__;
  select coalesce(json_agg(q.d), '[]') into j from (select x.d from (select to_jsonb(r) || jsonb_build_object(__LABEL__) d, r.id from public.__N__ r where (__SYARAT_R__) and (p_cari is null or position(lower(p_cari) in lower(concat_ws(' ', __CARI__))) > 0) and __SARING__) x
    order by case when not p_turun then private.thb_urut(x.d, u, pl) end nulls last, case when p_turun then private.thb_urut(x.d, u, pl) end desc nulls last, x.id desc limit per offset (hl - 1) * per) q;
  return json_build_object('ok', true, 'total', n, 'baris', j);
exception when invalid_text_representation or invalid_datetime_format or datetime_field_overflow then return json_build_object('ok', false, 'pesan', 'Format saringan salah.');
end $f$$q$;
  s := replace(s, '__LIHAT__', format('%L::text[]', (select array_agg(v) from jsonb_array_elements_text(boleh->'lihat') v))); s := replace(s, '__KOLOM__', format('%L::text[]', c || array['id','dibuat','diubah'])); s := replace(s, '__URUT__', quote_literal(urut)); s := replace(s, '__ISI__', quote_literal(coalesce((select jsonb_object_agg(q->>'nama', q->'isi') from jsonb_array_elements(p_spek->'kolom') q where jsonb_typeof(q->'isi') = 'array'), '{}'))); s := replace(s, '__SYARAT_R__', private.thb_syarat(p_awalan, p_spek, 'r'));
  s := replace(s, '__CARI__', coalesce(nullif(array_to_string(cari, ', '), ''), '''''')); s := replace(s, '__SARING__', coalesce(nullif(array_to_string(saring, ' and '), ''), 'true')); s := replace(s, '__LABEL__', array_to_string(label, ', ')); execute replace(replace(s, '__N__', n), '__P__', p_awalan);

  -- SIMPAN (tanpa id = tambah, dengan id = ubah kolom yang dikirim saja)
  s := $q$create or replace function public.__N___simpan(p_token text, p_isi jsonb) returns json language plpgsql security definer set search_path = '' as $f$
declare a public.__P__akun := private.__P__sesi(p_token, __TULIS__); r public.__N__; l public.__N__; i jsonb; b jsonb; kn text;
begin
  i := coalesce((select jsonb_object_agg(key, case when value = '""' then 'null'::jsonb else value end) from jsonb_each(p_isi) where key = any (__KOLOM__)), '{}');
  if p_isi->>'id' is null then
    if not (a.peran = any (__TAMBAH__)) then raise exception 'TIDAK_BERHAK'; end if;
    r := jsonb_populate_record(null::public.__N__, i); __BAWAAN__
    if not coalesce((__SYARAT_R__), false) then raise exception 'TIDAK_BERHAK'; end if;
    insert into public.__N__(__DAFTAR__, oleh) values (__ISI__, a.id) returning * into r; perform private.__P__catat(a, 'tambah __T__', r.id::text);
  else
    if not (a.peran = any (__UBAH__)) then raise exception 'TIDAK_BERHAK'; end if;
    select * into l from public.__N__ where id = (p_isi->>'id')::bigint for update; if not found or not coalesce((__SYARAT_L__), false) then raise exception 'TIDAK_BERHAK'; end if;
    r := jsonb_populate_record(l, i); if not coalesce((__SYARAT_R__), false) then raise exception 'TIDAK_BERHAK'; end if;
    update public.__N__ set (__DAFTAR__, diubah) = row(__ISI__, now()) where id = l.id;
    select jsonb_object_agg(x.key, jsonb_build_array(x.value, y.value)) into b from jsonb_each(to_jsonb(l)) x join jsonb_each(to_jsonb(r)) y using (key) where x.value is distinct from y.value; if b is not null then perform private.__P__catat(a, 'ubah __T__', l.id::text, b); end if;
  end if;
  return json_build_object('ok', true, 'id', r.id);
exception when unique_violation then return json_build_object('ok', false, 'pesan', 'Data ini sudah ada.');
  when check_violation then get stacked diagnostics kn = constraint_name; return json_build_object('ok', false, 'kolom', substr(kn, length('cek___N___') + 1), 'pesan', 'Isian belum lengkap atau di luar batas.');
  when foreign_key_violation then return json_build_object('ok', false, 'pesan', 'Pilihan yang dirujuk tidak ditemukan.');
  when invalid_text_representation or invalid_datetime_format or datetime_field_overflow or numeric_value_out_of_range then return json_build_object('ok', false, 'pesan', 'Format angka atau tanggal salah.');
end $f$$q$;
  s := replace(s, '__TULIS__', format('%L::text[]', (select array_agg(distinct v) from (select jsonb_array_elements_text(boleh->'tambah') v union select jsonb_array_elements_text(boleh->'ubah')) z))); s := replace(s, '__TAMBAH__', format('%L::text[]', coalesce((select array_agg(v) from jsonb_array_elements_text(boleh->'tambah') v), '{}'))); s := replace(s, '__UBAH__', format('%L::text[]', coalesce((select array_agg(v) from jsonb_array_elements_text(boleh->'ubah') v), '{}')));
  s := replace(s, '__KOLOM__', format('%L::text[]', c)); s := replace(s, '__SYARAT_R__', private.thb_syarat(p_awalan, p_spek, 'r')); s := replace(s, '__SYARAT_L__', private.thb_syarat(p_awalan, p_spek, 'l')); s := replace(s, '__BAWAAN__', bawaan);
  s := replace(s, '__DAFTAR__', (select string_agg(format('%I', v), ', ') from unnest(c) v)); s := replace(s, '__ISI__', (select string_agg(format('r.%I', v), ', ') from unnest(c) v));
  if jsonb_array_length(boleh->'tambah') + jsonb_array_length(boleh->'ubah') > 0 then execute replace(replace(replace(s, '__N__', n), '__P__', p_awalan), '__T__', t);
    -- IMPOR banyak baris; baris yang salah dilaporkan, yang benar tetap masuk
    execute replace(replace($q$create or replace function public.__N___impor(p_token text, p_baris jsonb) returns json language plpgsql security definer set search_path = '' as $f$
declare x jsonb; h json; n int := 0; no int := 0; g jsonb := '[]';
begin
  perform private.__P__sesi(p_token); if jsonb_typeof(p_baris) <> 'array' or jsonb_array_length(p_baris) > 1000 then return json_build_object('ok', false, 'pesan', 'Maksimal 1000 baris sekali impor.'); end if;
  for x in select * from jsonb_array_elements(p_baris) loop no := no + 1; h := public.__N___simpan(p_token, x); if (h->>'ok')::boolean then n := n + 1; else g := g || jsonb_build_object('baris', no, 'pesan', h->>'pesan', 'kolom', h->>'kolom'); end if; end loop;
  return json_build_object('ok', true, 'masuk', n, 'gagal', g);
end $f$$q$, '__N__', n), '__P__', p_awalan);
  end if;

  -- HAPUS
  if jsonb_array_length(boleh->'hapus') > 0 then
    s := $q$create or replace function public.__N___hapus(p_token text, p_id bigint) returns json language plpgsql security definer set search_path = '' as $f$
declare a public.__P__akun := private.__P__sesi(p_token, __HAPUS__); r public.__N__;
begin
  select * into r from public.__N__ where id = p_id; if not found or not coalesce((__SYARAT_R__), false) then raise exception 'TIDAK_BERHAK'; end if;
  delete from public.__N__ where id = p_id; perform private.__P__catat(a, 'hapus __T__', p_id::text, to_jsonb(r)); return json_build_object('ok', true);
exception when foreign_key_violation then return json_build_object('ok', false, 'pesan', 'Tidak bisa dihapus karena masih dipakai di data lain.');
end $f$$q$;
    s := replace(replace(s, '__HAPUS__', format('%L::text[]', (select array_agg(v) from jsonb_array_elements_text(boleh->'hapus') v))), '__SYARAT_R__', private.thb_syarat(p_awalan, p_spek, 'r')); execute replace(replace(replace(s, '__N__', n), '__P__', p_awalan), '__T__', t);
  else execute format('drop function if exists public.%I(text, bigint)', n || '_hapus'); end if;
  insert into private.thb_spek(awalan, nama, urutan, spek) values (p_awalan, t, (select count(*) from private.thb_spek where awalan = p_awalan), p_spek) on conflict (awalan, nama) do update set spek = excluded.spek;
  perform private.thb_hak(p_awalan); return 'Tabel ' || n || ' siap: ' || array_length(c, 1) || ' kolom.';
end $tabel$;

create or replace function private.thb_perbarui_semua() returns text language plpgsql set search_path = '' as $f$
declare r record; o text := ''; begin
  for r in select * from private.thb_aplikasi loop o := o || private.thb_pasang(r.awalan, r.nama) || E'\n'; end loop;
  for r in select * from private.thb_spek order by awalan, urutan loop o := o || private.thb_tabel(r.awalan, r.spek) || E'\n'; end loop; return o; end $f$;

do $d$ declare r record; begin   -- fungsi pabrik hanya untuk pemilik basis data
  for r in select p.oid::regprocedure f from pg_catalog.pg_proc p join pg_catalog.pg_namespace n on n.oid = p.pronamespace where n.nspname = 'private' and left(p.proname, 4) = 'thb_' loop execute format('revoke all on function %s from public, anon, authenticated', r.f); end loop;
  execute 'revoke all on private.thb_aplikasi, private.thb_spek from public, anon, authenticated';
end $d$;
