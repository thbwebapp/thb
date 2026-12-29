-- 3D Fashion: tabel dan fungsi simpan progres (project thb). Aman dijalankan ulang.
-- Siswa yang punya akun di Data Sekolah masuk dengan username dan PIN sekolahnya; akun lama tetap memakai PIN lama sampai disambungkan admin.
create table if not exists public.fashion_pemain (username text primary key, pin_hash text not null, data jsonb not null default '{}', dibuat timestamptz not null default now(), diubah timestamptz not null default now());
alter table public.fashion_pemain enable row level security;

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
revoke all on function public.fashion_login(text,text), public.fashion_simpan(text,text,jsonb) from public;
grant execute on function public.fashion_login(text,text), public.fashion_simpan(text,text,jsonb) to anon, authenticated;
