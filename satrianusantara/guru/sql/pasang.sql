-- Satria Nusantara - Guru 1.0.0 - jalankan dengan apply_migration setelah inti keamanan (thb_inti.sql) terpasang. Aman diulang.
select private.thb_pasang('satria_', 'Satria Nusantara - Guru');
select private.thb_tabel('satria_', $spek${"nama": "jurnal", "urut": "tanggal", "kolom": [{"nama": "tanggal", "jenis": "tanggal", "bawaan": "hari ini", "wajib": true}, {"nama": "kelas", "wajib": true, "maks": 12, "saring": true}, {"nama": "catatan", "judul": "Catatan guru", "jenis": "paragraf", "maks": 600, "wajib": true}], "hak": {"admin": "lihat tambah ubah hapus", "guru": "lihat tambah ubah hapus"}, "batas": {"guru": "kelas"}}$spek$::jsonb);
-- khusus.sql - simpanan petualangan per akun + kemajuan murid untuk guru
create table if not exists public.satria_progres (
  akun_id bigint primary key references public.satria_akun(id) on delete cascade,
  isi jsonb not null, lahir bigint not null default 0, main int not null default 0, tingkat int not null default 1,
  misi text[] not null default '{}', catatan int not null default 0, aksara int not null default 0, diperbarui timestamptz not null default now());
alter table public.satria_progres enable row level security;
revoke all on public.satria_progres from public, anon, authenticated;

create or replace function public.satria_muat(p_token text) returns json language plpgsql security definer set search_path = '' as $f$
declare a public.satria_akun := private.satria_sesi(p_token, array['murid','guru','admin']); d jsonb;
begin
  select isi into d from public.satria_progres where akun_id = a.id;
  return json_build_object('ok', true, 'isi', d);
end $f$;

-- Simpanan lama tidak boleh menimpa yang lebih baru (misalnya dibuka di dua perangkat). "lahir" = waktu petualangan dimulai.
create or replace function public.satria_simpan(p_token text, p_isi jsonb) returns json language plpgsql security definer set search_path = '' as $f$
declare a public.satria_akun := private.satria_sesi(p_token, array['murid','guru','admin']); l public.satria_progres; b bigint; m int; t int; ms text[];
begin
  if p_isi is null or jsonb_typeof(p_isi) <> 'object' or octet_length(p_isi::text) > 60000 or jsonb_typeof(p_isi->'main') is distinct from 'number' or jsonb_typeof(p_isi->'lv') is distinct from 'number' then
    return json_build_object('ok', false, 'pesan', 'Data simpanan tidak sesuai.'); end if;
  b := case when jsonb_typeof(p_isi->'lahir') = 'number' then least(greatest((p_isi->>'lahir')::numeric, 0), 9e15)::bigint else 0 end;
  m := least(greatest((p_isi->>'main')::numeric, 0), 1e8)::int; t := least(greatest((p_isi->>'lv')::numeric, 1), 200)::int;
  select coalesce(array_agg(left(x, 24)), '{}') into ms from (select x from jsonb_array_elements_text(case when jsonb_typeof(p_isi->'misi'->'selesai') = 'array' then p_isi->'misi'->'selesai' else '[]'::jsonb end) x limit 300) q;
  select * into l from public.satria_progres where akun_id = a.id for update;
  if found and (b < l.lahir or (b = l.lahir and m < l.main - 30)) then return json_build_object('ok', false, 'usang', true, 'pesan', 'Ada simpanan yang lebih baru di akunmu.'); end if;
  insert into public.satria_progres as p (akun_id, isi, lahir, main, tingkat, misi, catatan, aksara) values (a.id, p_isi, b, m, t, ms,
    case when jsonb_typeof(p_isi->'catatan') = 'array' then jsonb_array_length(p_isi->'catatan') else 0 end, case when jsonb_typeof(p_isi->'aksara') = 'array' then jsonb_array_length(p_isi->'aksara') else 0 end)
  on conflict (akun_id) do update set isi = excluded.isi, lahir = excluded.lahir, main = excluded.main, tingkat = excluded.tingkat, misi = excluded.misi, catatan = excluded.catatan, aksara = excluded.aksara, diperbarui = now();
  return json_build_object('ok', true);
end $f$;

-- Guru hanya melihat kelas yang diajar; isi simpanan tidak ikut dikirim.
create or replace function public.satria_kemajuan(p_token text) returns json language plpgsql security definer set search_path = '' as $f$
declare a public.satria_akun := private.satria_sesi(p_token, array['guru','admin']);
begin
  return json_build_object('ok', true, 'baris', coalesce((select json_agg(json_build_object('nama', k.nama, 'username', k.username, 'kelas', k.kelas, 'tingkat', p.tingkat, 'menit', p.main / 60, 'misi', coalesce(p.misi, '{}'), 'catatan', p.catatan, 'aksara', p.aksara, 'terakhir', p.diperbarui) order by k.kelas nulls last, k.nama)
    from public.satria_akun k left join public.satria_progres p on p.akun_id = k.id where k.peran = 'murid' and (a.peran = 'admin' or a.cakupan is null or k.kelas = any (a.cakupan))), '[]'::json));
end $f$;

select private.thb_hak('satria_');
