-- PIN dari Data Sekolah. Bila Data Sekolah belum terpasang, PIN dicocokkan seperti biasa
create schema if not exists private;
do $do$ begin if to_regprocedure('private.pj_pin(text,text,text,text)') is null then
  execute $e$create function private.pj_pin(p_app text, p_user text, p_pin text, p_hash text) returns text language sql security definer set search_path = '' as $s$ select case when extensions.crypt(p_pin, p_hash) = p_hash then 'ya' else 'tidak' end $s$ $e$;
  execute 'revoke all on function private.pj_pin(text,text,text,text) from public';
end if; end $do$;


-- aturan PIN dan kata sandi Data Sekolah untuk akun yang tersambung. Bila Data Sekolah belum terpasang, tidak ada aturan tambahan
create schema if not exists private;
do $do$ begin if to_regprocedure('private.pj_sandi_pusat(text,text,text)') is null then
  execute $e$create function private.pj_sandi_pusat(p_app text, p_user text, p_baru text) returns text language sql stable security definer set search_path = '' as $s$ select null::text $s$ $e$;
  execute 'revoke all on function private.pj_sandi_pusat(text,text,text) from public';
end if; end $do$;


CREATE OR REPLACE FUNCTION public.nb_verifikasi(p_username text, p_pin text)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public', 'extensions'
AS $function$
declare
  s public.nb_siswa%rowtype; c text;
begin
  select * into s from public.nb_siswa
   where username = lower(trim(coalesce(p_username, ''))) for update;

  if not found then
    perform pg_sleep(0.4);
    return jsonb_build_object('ok', false, 'pesan', 'Username atau PIN salah.');
  end if;

  if s.terkunci_sampai = 'infinity' then return jsonb_build_object('ok', false, 'pesan', 'Akun ini sedang tidak aktif. Tanyakan kepada gurumu.'); end if;
  if s.terkunci_sampai is not null and s.terkunci_sampai > now() then
    return jsonb_build_object('ok', false, 'pesan', 'Terlalu banyak salah PIN. Tunggu ' || greatest(1, ceil(extract(epoch from s.terkunci_sampai - now()) / 60)::int) || ' menit, atau minta guru membuat PIN baru.');
  end if;

  c := private.pj_pin('nb', s.username, p_pin, s.pin_hash);
  if c = 'lama' then return jsonb_build_object('ok', false, 'pesan', 'PIN-mu sudah diganti. Pakai username dan PIN di kartu akun sekolah.'); end if;
  if c = 'ya' then
    if s.salah_pin > 0 or s.terkunci_sampai is not null then
      update public.nb_siswa set salah_pin = 0, terkunci_sampai = null where username = s.username;
    end if;
    return jsonb_build_object('ok', true, 'username', s.username, 'nama', s.nama, 'kelas', s.kelas,
                              'kelas_sekolah', s.kelas_sekolah, 'ditempatkan', s.ditempatkan, 'skin', s.skin, 'kostum', s.kostum);
  end if;

  if s.salah_pin + 1 >= 5 then
    update public.nb_siswa set salah_pin = 0, terkunci_sampai = now() + interval '5 minutes'
     where username = s.username;
    return jsonb_build_object('ok', false,
      'pesan', 'Terlalu banyak salah PIN. Tunggu 5 menit, atau minta guru mereset PIN.');
  end if;

  update public.nb_siswa set salah_pin = salah_pin + 1 where username = s.username;
  return jsonb_build_object('ok', false, 'pesan', 'Username atau PIN salah.');
end;
$function$
;
CREATE OR REPLACE FUNCTION public.kg_verifikasi(p_username text, p_pin text)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public', 'extensions'
AS $function$
declare
  s public.kg_siswa%rowtype; c text;
begin
  select * into s from public.kg_siswa
   where username = lower(trim(coalesce(p_username, ''))) for update;

  if not found then
    perform pg_sleep(0.4);
    return jsonb_build_object('ok', false, 'pesan', 'Username atau PIN salah.');
  end if;

  if s.terkunci_sampai = 'infinity' then return jsonb_build_object('ok', false, 'pesan', 'Akun ini sedang tidak aktif. Tanyakan kepada gurumu.'); end if;
  if s.terkunci_sampai is not null and s.terkunci_sampai > now() then
    return jsonb_build_object('ok', false, 'pesan', 'Terlalu banyak salah PIN. Tunggu ' || greatest(1, ceil(extract(epoch from s.terkunci_sampai - now()) / 60)::int) || ' menit, atau minta guru membuat PIN baru.');
  end if;

  c := private.pj_pin('kg', s.username, p_pin, s.pin_hash);
  if c = 'lama' then return jsonb_build_object('ok', false, 'pesan', 'PIN-mu sudah diganti. Pakai username dan PIN di kartu akun sekolah.'); end if;
  if c = 'ya' then
    if s.salah_pin > 0 or s.terkunci_sampai is not null then
      update public.kg_siswa set salah_pin = 0, terkunci_sampai = null where username = s.username;
    end if;
    return jsonb_build_object('ok', true, 'username', s.username, 'nama', s.nama,
                              'kelas', s.kelas, 'avatar', s.avatar);
  end if;

  if s.salah_pin + 1 >= 5 then
    update public.kg_siswa set salah_pin = 0, terkunci_sampai = now() + interval '5 minutes'
     where username = s.username;
    return jsonb_build_object('ok', false,
      'pesan', 'Terlalu banyak salah PIN. Tunggu 5 menit, atau minta guru mereset PIN.');
  end if;

  update public.kg_siswa set salah_pin = salah_pin + 1 where username = s.username;
  return jsonb_build_object('ok', false, 'pesan', 'Username atau PIN salah.');
end;
$function$
;
CREATE OR REPLACE FUNCTION public.cb_verifikasi(p_username text, p_pin text)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public', 'extensions'
AS $function$
declare s public.cb_siswa%rowtype; c text;
begin
  select * into s from public.cb_siswa where username = lower(trim(coalesce(p_username, ''))) for update;
  if not found then
    perform pg_sleep(0.4);
    return jsonb_build_object('ok', false, 'pesan', 'Username atau PIN salah.');
  end if;
  if s.terkunci_sampai = 'infinity' then return jsonb_build_object('ok', false, 'pesan', 'Akun ini sedang tidak aktif. Tanyakan kepada gurumu.'); end if;
  if s.terkunci_sampai is not null and s.terkunci_sampai > now() then
    return jsonb_build_object('ok', false, 'pesan', 'Terlalu banyak salah PIN. Tunggu ' || greatest(1, ceil(extract(epoch from s.terkunci_sampai - now()) / 60)::int) || ' menit, atau minta guru membuat PIN baru.');
  end if;
  c := private.pj_pin('cb', s.username, p_pin, s.pin_hash);
  if c = 'lama' then return jsonb_build_object('ok', false, 'pesan', 'PIN-mu sudah diganti. Pakai username dan PIN di kartu akun sekolah.'); end if;
  if c = 'ya' then
    if s.salah_pin > 0 or s.terkunci_sampai is not null then
      update public.cb_siswa set salah_pin = 0, terkunci_sampai = null where username = s.username;
    end if;
    return jsonb_build_object('ok', true, 'username', s.username, 'nama', s.nama);
  end if;
  if s.salah_pin + 1 >= 5 then
    update public.cb_siswa set salah_pin = 0, terkunci_sampai = now() + interval '5 minutes' where username = s.username;
    return jsonb_build_object('ok', false, 'pesan', 'Terlalu banyak salah PIN. Tunggu 5 menit, atau minta guru mereset PIN.');
  end if;
  update public.cb_siswa set salah_pin = salah_pin + 1 where username = s.username;
  return jsonb_build_object('ok', false, 'pesan', 'Username atau PIN salah.');
end
$function$
;
CREATE OR REPLACE FUNCTION public.tg_verifikasi(p_username text, p_pin text)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public', 'extensions'
AS $function$
declare s public.tg_siswa%rowtype; c text;
begin
  select * into s from public.tg_siswa where username = lower(trim(coalesce(p_username, ''))) for update;
  if not found then
    perform pg_sleep(0.4);
    return jsonb_build_object('ok', false, 'pesan', 'Username atau PIN salah.');
  end if;
  if s.terkunci_sampai = 'infinity' then return jsonb_build_object('ok', false, 'pesan', 'Akun ini sedang tidak aktif. Tanyakan kepada gurumu.'); end if;
  if s.terkunci_sampai is not null and s.terkunci_sampai > now() then
    return jsonb_build_object('ok', false, 'pesan', 'Terlalu banyak salah PIN. Tunggu ' || greatest(1, ceil(extract(epoch from s.terkunci_sampai - now()) / 60)::int) || ' menit, atau minta guru membuat PIN baru.');
  end if;
  c := private.pj_pin('tg', s.username, p_pin, s.pin_hash);
  if c = 'lama' then return jsonb_build_object('ok', false, 'pesan', 'PIN-mu sudah diganti. Pakai username dan PIN di kartu akun sekolah.'); end if;
  if c = 'ya' then
    if s.salah_pin > 0 or s.terkunci_sampai is not null then
      update public.tg_siswa set salah_pin = 0, terkunci_sampai = null where username = s.username;
    end if;
    return jsonb_build_object('ok', true, 'username', s.username, 'nama', s.nama);
  end if;
  if s.salah_pin + 1 >= 5 then
    update public.tg_siswa set salah_pin = 0, terkunci_sampai = now() + interval '5 minutes' where username = s.username;
    return jsonb_build_object('ok', false, 'pesan', 'Terlalu banyak salah PIN. Tunggu 5 menit, atau minta guru mereset PIN.');
  end if;
  update public.tg_siswa set salah_pin = salah_pin + 1 where username = s.username;
  return jsonb_build_object('ok', false, 'pesan', 'Username atau PIN salah.');
end
$function$
;
CREATE OR REPLACE FUNCTION public.lb_verifikasi(p_username text, p_pin text)
 RETURNS text
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public', 'extensions'
AS $function$
declare s public.lb_siswa%rowtype; c text; u text := lower(btrim(coalesce(p_username, '')));
begin
  select * into s from public.lb_siswa where username = u for update;
  if not found then perform pg_sleep(0.5); return 'Username atau PIN salah.'; end if;
  if s.terkunci_sampai = 'infinity' then return 'Akun ini sedang tidak aktif. Tanyakan kepada gurumu.'; end if;
  if s.terkunci_sampai is not null and s.terkunci_sampai > now() then
    return 'Terlalu banyak PIN salah. Coba lagi beberapa menit lagi atau minta guru mengatur ulang PIN.';
  end if;
  c := private.pj_pin('lb', s.username, p_pin, s.pin_hash);
  if c = 'lama' then return 'PIN-mu sudah diganti. Pakai username dan PIN di kartu akun sekolah.'; end if;
  if c = 'ya' then
    update public.lb_siswa set salah_pin = 0, terkunci_sampai = null, terakhir = now() where username = u;
    return null;
  end if;
  if s.salah_pin + 1 >= 5 then
    update public.lb_siswa set salah_pin = 0, terkunci_sampai = now() + interval '5 minutes' where username = u;
  else
    update public.lb_siswa set salah_pin = s.salah_pin + 1 where username = u;
  end if;
  perform pg_sleep(0.5);
  return 'Username atau PIN salah.';
end
$function$
;
CREATE OR REPLACE FUNCTION public.kj_ganti_pin(p_t text, p_lama text, p_baru text)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
declare s public.kj_siswa; sisa int; galat text;
begin
  s := public.kj__siswa(p_t);
  if s.username is null then return public.kj__sesi_habis(); end if;
  if s.pin_hash <> extensions.crypt(coalesce(p_lama, ''), s.pin_hash) then
    sisa := public.kj__gagal('s:' || s.username, 5, interval '30 minutes', array[interval '5 minutes', interval '15 minutes', interval '60 minutes']);
    if sisa = 0 then
      delete from public.kj_sesi where pemilik = s.username and peran = 'siswa';
      perform public.kj__audit(s.username, 'siswa', 'akun_dikunci', s.username, 'PIN lama salah berulang saat ganti PIN');
      return public.kj__sesi_habis();
    end if;
    return jsonb_build_object('ok', false, 'pesan', 'PIN lama salah. Sisa ' || sisa || ' kali percobaan.');
  end if;
  galat := coalesce(public.kj__pin_cek(p_baru), private.pj_sandi_pusat('kj', s.username, p_baru));
  if galat is not null then return jsonb_build_object('ok', false, 'pesan', galat); end if;
  if p_baru = p_lama then return jsonb_build_object('ok', false, 'pesan', 'PIN baru harus berbeda dari PIN lama.'); end if;
  update public.kj_siswa set pin_hash = extensions.crypt(p_baru, extensions.gen_salt('bf', 10)) where username = s.username;
  delete from public.kj_sesi where pemilik = s.username and peran = 'siswa' and token_hash <> public.kj__hash(p_t);
  perform public.kj__berhasil('s:' || s.username);
  perform public.kj__audit(s.username, 'siswa', 'ganti_pin', s.username, 'Sesi di perangkat lain ditutup');
  return jsonb_build_object('ok', true);
end
$function$
;
CREATE OR REPLACE FUNCTION public.kj__sandi_cek(p text, p_username text)
 RETURNS text
 LANGUAGE plpgsql
 IMMUTABLE
AS $function$
declare l text := lower(coalesce(p, ''));
begin
  if char_length(coalesce(p, '')) < 8 then return 'Kata sandi minimal 8 karakter.'; end if;
  if char_length(p) > 72 then return 'Kata sandi maksimal 72 karakter.'; end if;
  if p !~ '[A-Za-z]' or (p !~ '[0-9]' and char_length(p) < 15) then return 'Kata sandi harus memuat huruf dan angka.'; end if;
  if char_length(coalesce(p_username, '')) >= 3 and position(lower(p_username) in l) > 0 then return 'Kata sandi tidak boleh memuat username.'; end if;
  if l ~ '^(password|passw0rd|sandi|katasandi|admin|administrator|guru|sekolah|qwerty|asdf|abc|abcd|bismillah|indonesia|kelasjuara|tunasharum|semarang|rahasia)[0-9!@#.]*$'
     or l ~ '^[0-9]+[a-z]{1,2}$' or l ~ '^[a-z]{1,2}[0-9]+$' or l ~ '^(.)\1+$' then
    return 'Kata sandi terlalu mudah ditebak. Gabungkan beberapa kata dan angka, misalnya: Mangga7Hijau29.';
  end if;
  return null;
end
$function$
;
CREATE OR REPLACE FUNCTION public.kj_g_ganti_sandi(p_t text, p_lama text, p_baru text)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
declare g public.kj_guru; galat text; sisa int;
begin
  g := public.kj__guru_sesi(p_t);
  if g.username is null then return public.kj__sesi_habis(); end if;
  if g.sandi_hash <> extensions.crypt(coalesce(p_lama, ''), g.sandi_hash) then
    galat := public.kj__g_konfirmasi(g, p_lama);
    return jsonb_build_object('ok', false, 'pesan', replace(galat, 'Kata sandi salah', 'Kata sandi lama salah'));
  end if;
  galat := coalesce(public.kj__sandi_cek(p_baru, g.username), private.pj_sandi_pusat('kjg', g.username, p_baru));
  if galat is not null then return jsonb_build_object('ok', false, 'pesan', galat); end if;
  if p_baru = p_lama then return jsonb_build_object('ok', false, 'pesan', 'Kata sandi baru harus berbeda dari yang lama.'); end if;
  update public.kj_guru set sandi_hash = extensions.crypt(p_baru, extensions.gen_salt('bf', 10)), wajib_ganti = false where username = g.username;
  delete from public.kj_sesi where pemilik = g.username and peran = 'guru' and token_hash <> public.kj__hash(p_t);
  perform public.kj__audit(g.username, 'guru', 'ganti_sandi', g.username, 'Sesi di perangkat lain ditutup');
  return jsonb_build_object('ok', true);
end
$function$
;
create schema if not exists private;
do $do$ begin if to_regprocedure('private.pj_fashion(text,text)') is null then   -- diganti fungsi asli saat Data Sekolah dipasang
  execute $e$create function private.pj_fashion(p_user text, p_pin text) returns text language sql security definer set search_path = '' as $s$ select null::text $s$ $e$;
  execute $e$create function private.pj_fashion_baru(p_user text) returns void language sql security definer set search_path = '' as $s$ select null::void $s$ $e$;
  execute 'revoke all on function private.pj_fashion(text,text), private.pj_fashion_baru(text) from public';
end if; end $do$;


CREATE OR REPLACE FUNCTION public.fashion_login(p_user text, p_pin text)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
declare r public.fashion_pemain; u text := lower(trim(p_user)); hs text; c text;
begin
  if u !~ '^[a-z0-9_ .-]{2,24}$' or p_pin !~ '^[0-9]{4,6}$' then
    return jsonb_build_object('status','tidak_valid');
  end if;
  hs := encode(sha256(convert_to(u||':'||p_pin||':fashion','UTF8')),'hex');
  select * into r from public.fashion_pemain where username = u;
  c := private.pj_fashion(u, p_pin);   -- akun sekolah: PIN dari Data Sekolah
  if c = 'kunci' then return jsonb_build_object('status','terkunci'); end if;
  if c = 'salah' then return jsonb_build_object('status','pin_salah'); end if;
  if r.username is null then
    return jsonb_build_object('status','baru','server_now',(extract(epoch from now())*1000)::bigint);
  end if;
  if c is null and r.pin_hash <> hs then return jsonb_build_object('status','pin_salah'); end if;
  return jsonb_build_object('status','ok','data',r.data,'server_now',(extract(epoch from now())*1000)::bigint);
end $function$
;
CREATE OR REPLACE FUNCTION public.fashion_simpan(p_user text, p_pin text, p_data jsonb)
 RETURNS jsonb
 LANGUAGE plpgsql
 SECURITY DEFINER
 SET search_path TO 'public'
AS $function$
declare r public.fashion_pemain; u text := lower(trim(p_user)); hs text; c text;
begin
  if u !~ '^[a-z0-9_ .-]{2,24}$' or p_pin !~ '^[0-9]{4,6}$' then
    return jsonb_build_object('status','tidak_valid');
  end if;
  if pg_column_size(p_data) > 200000 then return jsonb_build_object('status','terlalu_besar'); end if;
  hs := encode(sha256(convert_to(u||':'||p_pin||':fashion','UTF8')),'hex');
  select * into r from public.fashion_pemain where username = u;
  c := private.pj_fashion(u, p_pin);
  if c = 'kunci' then return jsonb_build_object('status','terkunci'); end if;
  if c = 'salah' then return jsonb_build_object('status','pin_salah'); end if;
  if r.username is null then
    insert into public.fashion_pemain(username,pin_hash,data) values (u, case when c = 'ok' then extensions.crypt(p_pin, extensions.gen_salt('bf', 6)) else hs end, p_data);
    if c = 'ok' then perform private.pj_fashion_baru(u); end if;
  elsif c = 'ok' or (c is null and r.pin_hash = hs) then
    update public.fashion_pemain set data = p_data, diubah = now() where username = u;
  else
    return jsonb_build_object('status','pin_salah');
  end if;
  return jsonb_build_object('status','ok','server_now',(extract(epoch from now())*1000)::bigint);
end $function$
;