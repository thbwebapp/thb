-- Simpul Semesta: simpanan akun sekolah dan aturan permainan di server.
-- Dibuat otomatis oleh alat/buat_sql.mjs. Jangan diubah langsung; ubah data.js lalu jalankan lagi.
-- Login memakai akun bersama (pj_akun, private.pj_sesi). Koin Kelas Juara lewat pj_tautan aplikasi 'kj'.
create table if not exists public.ss_simpan (
  akun_id bigint primary key references public.pj_akun(id) on delete cascade,
  data jsonb not null default '{}'::jsonb,
  prog jsonb,
  dibuat timestamptz not null default now(),
  diubah timestamptz not null default now()
);
alter table public.ss_simpan enable row level security;
revoke all on public.ss_simpan from public, anon, authenticated;

create or replace function private.ss_katalog() returns jsonb language sql immutable set search_path = '' as $f$ select $k${"tokoh":{"narumi":{"s":true,"j":"tombak"},"rasi":{"s":true,"j":"cakram"},"puspa":{"s":true,"j":"pedang"},"kaien":{"s":true,"j":"pedang"},"mirei":{"s":true,"j":"kipas"},"lin":{"s":true,"j":"tombak"},"kaizen":{"s":true,"j":"palu"},"saburo":{"s":true,"j":"pedang"},"hiroto":{"s":true,"j":"palu"},"sumire":{"s":true,"j":"tombak"},"rei":{"s":true,"j":"cakram"},"ryuuto":{"s":true,"j":"pedang"},"chika":{"s":true,"j":"kitab"},"kenjiro":{"s":true,"j":"pedang"},"chiaki":{"s":true,"j":"cakram"},"kaiya":{"s":true,"j":"busur"},"aurelia":{"s":true,"j":"pedang"},"talia":{"s":true,"j":"tombak"},"rei_nol":{"s":true,"j":"palu"},"soraia":{"s":true,"j":"kitab"},"selene":{"s":true,"j":"busur"},"rakael":{"s":true,"j":"pedang"},"taka":{"s":true,"j":"busur"},"kirara":{"s":true,"j":"pedang"},"wira":{"s":true,"j":"cakram"},"yuna":{"s":true,"j":"kitab"},"kunang":{"s":true,"j":"kipas"},"kazumi":{"s":true,"j":"tombak"},"ren":{"s":true,"j":"palu"},"damar":{"s":false,"j":"tombak"},"laras":{"s":false,"j":"kitab"},"bimo":{"s":false,"j":"palu"},"ratri":{"s":false,"j":"busur"},"ki_wungkal":{"s":false,"j":"palu"},"jagat":{"s":false,"j":"palu"},"mpu_gendis":{"s":false,"j":"kipas"},"sagara":{"s":false,"j":"kipas"},"tirta_baja":{"s":false,"j":"tombak"},"wulung":{"s":false,"j":"cakram"},"nala":{"s":false,"j":"tombak"},"rimau":{"s":false,"j":"cakram"},"karang":{"s":false,"j":"palu"},"pipit":{"s":false,"j":"busur"},"togar":{"s":false,"j":"cakram"},"pak_rt_baja":{"s":false,"j":"palu"},"kapten_kerupuk":{"s":false,"j":"cakram"},"mbak_kilat":{"s":false,"j":"cakram"},"dokter_kabel":{"s":false,"j":"kitab"},"si_mager":{"s":false,"j":"kitab"},"lintang":{"s":false,"j":"kitab"},"gentala":{"s":false,"j":"pedang"},"suri":{"s":false,"j":"tombak"},"kakek_panca":{"s":false,"j":"kitab"},"arang":{"s":false,"j":"pedang"}},"senjata":{"fajar_abadi":{"r":5,"j":"pedang"},"taring_guntur":{"r":5,"j":"tombak"},"busur_sembilan_bulan":{"r":5,"j":"busur"},"kitab_tak_berujung":{"r":5,"j":"kitab"},"kipas_seribu_musim":{"r":5,"j":"kipas"},"cakram_simpul":{"r":5,"j":"cakram"},"palu_jantung_gunung":{"r":5,"j":"palu"},"pedang_lautan_sunyi":{"r":5,"j":"pedang"},"bilah_senja":{"r":4,"j":"pedang"},"tombak_pinus":{"r":4,"j":"tombak"},"busur_pengintai":{"r":4,"j":"busur"},"kitab_kabut":{"r":4,"j":"kitab"},"kipas_merak":{"r":4,"j":"kipas"},"cakram_kota":{"r":4,"j":"cakram"},"palu_penempa":{"r":4,"j":"palu"},"pedang_garda":{"r":4,"j":"pedang"},"pedang_latih":{"r":3,"j":"pedang"},"tombak_bambu":{"r":3,"j":"tombak"},"busur_rotan":{"r":3,"j":"busur"},"kitab_catatan":{"r":3,"j":"kitab"},"kipas_lontar":{"r":3,"j":"kipas"},"cakram_besi":{"r":3,"j":"cakram"},"palu_kayu":{"r":3,"j":"palu"}},"barang":{"nasi_kepal":{"h":60,"p":true},"sup_hangat":{"h":180,"p":true},"jamu_semangat":{"h":150,"p":true},"buku":{"h":120,"p":false},"batu":{"h":100,"p":false},"ramuan_energi":{"h":400,"p":true}},"dunia":["nusa","kagari","voltara","argentia","nokturna","cakarangin","lentera"],"jp":{"k":10,"s":6,"b":2},"ip":{"k":5,"s":10,"b":30}}$k$::jsonb $f$;

create or replace function private.ss_gagal(p text) returns void language plpgsql set search_path = '' as $f$ begin raise exception using errcode = 'SS001', message = p; end $f$;

create or replace function private.ss_acak(p text[]) returns text language sql volatile set search_path = '' as $f$ select p[1 + floor(random() * array_length(p, 1))::int] $f$;

-- jumlah kembar yang masih berguna
create or replace function private.ss_sisa_tokoh(t jsonb) returns int language sql immutable set search_path = '' as $f$ select coalesce((select sum(b) from generate_series((t->>'b')::int, 4) b), 0)::int - (t->>'d')::int $f$;
create or replace function private.ss_sisa_senjata(s jsonb) returns int language sql immutable set search_path = '' as $f$ select coalesce((select sum(x + 1) from generate_series((s->>'t')::int, 3) x), 0)::int + case when (s->>'r')::int = 3 then 3 else 0 end - (s->>'d')::int $f$;

create or replace function private.ss_dapat(inout d jsonb, p_jenis text, p_id text, out hasil jsonb) language plpgsql set search_path = '' as $f$
declare k jsonb := private.ss_katalog(); x jsonb := d->p_jenis->p_id; n int; r int;
begin
  if p_jenis = 'tokoh' then
    if x is null then d := jsonb_set(d, array['tokoh', p_id], '{"b":1,"d":0,"l":1,"k":0}'); hasil := jsonb_build_object('jenis', 'tokoh', 'id', p_id, 'baru', true);
    elsif private.ss_sisa_tokoh(x) <= 0 then n := case when (k->'tokoh'->p_id->>'s')::boolean then 600 else 200 end; d := jsonb_set(d, '{keping}', to_jsonb((d->>'keping')::int + n)); hasil := jsonb_build_object('jenis', 'tokoh', 'id', p_id, 'keping', n);
    else d := jsonb_set(d, array['tokoh', p_id, 'd'], to_jsonb((x->>'d')::int + 1)); hasil := jsonb_build_object('jenis', 'tokoh', 'id', p_id, 'kembar', true); end if;
  else
    r := (k->'senjata'->p_id->>'r')::int;
    if x is null then d := jsonb_set(d, array['senjata', p_id], jsonb_build_object('r', r, 't', 0, 'd', 0, 'l', 1)); hasil := jsonb_build_object('jenis', 'senjata', 'id', p_id, 'baru', true);
    elsif private.ss_sisa_senjata(x) <= 0 then n := case r when 3 then 40 when 4 then 120 else 400 end; d := jsonb_set(d, '{keping}', to_jsonb((d->>'keping')::int + n)); hasil := jsonb_build_object('jenis', 'senjata', 'id', p_id, 'keping', n);
    else d := jsonb_set(d, array['senjata', p_id, 'd'], to_jsonb((x->>'d')::int + 1)); hasil := jsonb_build_object('jenis', 'senjata', 'id', p_id, 'kembar', true); end if;
  end if;
end $f$;

create or replace function private.ss_tambah(d jsonb, p text[], n int) returns jsonb language sql immutable set search_path = '' as $f$ select jsonb_set(d, p, to_jsonb(coalesce((d #>> p)::int, 0) + n), true) $f$;

create or replace function private.ss_segar(d jsonb) returns jsonb language plpgsql set search_path = '' as $f$
declare t text := to_char(now() at time zone 'Asia/Jakarta', 'YYYY-MM-DD'); kini bigint := floor(extract(epoch from now()) * 1000); e int; et bigint; n int;
begin
  d := '{"v":1,"awal":null,"koin":0,"keping":0,"energi":120,"pity":0,"tarikan":0,"tokoh":{},"senjata":{},"tas":{},"klaim":{},"harian":{}}'::jsonb || d;
  if not d ? 'tiket' then d := jsonb_set(d, '{tiket}', to_jsonb(case when d->>'awal' is null then 0 else 50 end)); end if;
  if d->'harian'->>'tgl' is distinct from t then d := jsonb_set(d, '{harian}', jsonb_build_object('tgl', t, 'lawan', 0, 'peti', 0, 'ruang', 0, 'kisah', 0, 'hadir', 1, 'ramuan', 0, 'tukar', 0, 'ambil', '{}'::jsonb)); end if;
  e := (d->>'energi')::int; et := coalesce((d->>'energiT')::numeric::bigint, kini); n := floor((kini - et) / 360000.0);
  if e >= 120 then et := kini; elsif n > 0 then e := least(120, e + n); et := case when e >= 120 then kini else et + n * 360000::bigint end; end if;
  return d || jsonb_build_object('energi', e, 'energiT', et);
end $f$;

create or replace function private.ss_kj(a_id bigint, d jsonb) returns jsonb language sql stable set search_path = '' as $f$
  select coalesce((select jsonb_build_object('ada', true, 'koin', s.koin, 'sisa', greatest(0, 100 - coalesce((d->'harian'->>'tukar')::int, 0))) from public.pj_tautan t join public.kj_siswa s on s.username = t.username where t.aplikasi = 'kj' and t.akun_id = a_id limit 1), '{"ada":false}'::jsonb) $f$;

create or replace function public.ss_main(p_token text, p_aksi text, p_isi jsonb default '{}'::jsonb) returns jsonb language plpgsql security definer set search_path = '' as $f$
declare a public.pj_akun; d jsonb; pg jsonb; k jsonb := private.ss_katalog(); x jsonb := coalesce(p_isi, '{}'::jsonb); h jsonb := '{}'::jsonb; q jsonb; L jsonb := '[]'::jsonb; id text := left(p_isi->>'id', 80); p text[]; n int; m int; i int; r double precision; kn int := 0; kp int := 0; bk int := 0; bt int := 0; b int; v_kp int; v_bh int; s text; u text; ks jsonb; sdh boolean;
begin
  a := private.pj_sesi(p_token);
  if length(coalesce(p_isi::text, '')) > 40000 then return jsonb_build_object('ok', false, 'pesan', 'Data terlalu besar.'); end if;
  insert into public.ss_simpan(akun_id) values (a.id) on conflict do nothing;
  select z.data, z.prog into d, pg from public.ss_simpan z where z.akun_id = a.id for update;
  d := private.ss_segar(d);
  begin
    if p_aksi = 'muat' then null;
    elsif p_aksi = 'mulai' then
      s := x->>'tokoh'; if d->>'awal' is not null then perform private.ss_gagal('Karakter pertama sudah dipilih.'); end if; if coalesce((k->'tokoh'->s->>'s')::boolean, false) is not true then perform private.ss_gagal('Pilih salah satu karakter SSR.'); end if;
      d := jsonb_set(d, '{awal}', to_jsonb(s)); select z.d into d from private.ss_dapat(d, 'tokoh', s) z; select e.key into u from jsonb_each(k->'senjata') e where (e.value->>'r')::int = 3 and e.value->>'j' = k->'tokoh'->s->>'j' limit 1; select z.d into d from private.ss_dapat(d, 'senjata', u) z;
      d := private.ss_tambah(private.ss_tambah(private.ss_tambah(private.ss_tambah(private.ss_tambah(d, '{koin}', 100), '{keping}', 300), '{tas,nasi_kepal}', 5), '{tas,buku}', 4), '{tas,batu}', 4) || '{"tiket":50}'::jsonb; perform private.pj_catat(a, 'ss_mulai', s);
    elsif p_aksi = 'gacha' then
      n := case when x->>'n' = '10' then 10 else 1 end; if d->>'awal' is null then perform private.ss_gagal('Pilih karakter pertama dulu.'); end if; m := least((d->>'tiket')::int, n); if (d->>'koin')::int < (n - m) * 10 then perform private.ss_gagal('Koin Simpul belum cukup.'); end if; d := private.ss_tambah(private.ss_tambah(d, '{tiket}', -m), '{koin}', -(n - m) * 10);
      for i in 1..n loop
        d := private.ss_tambah(private.ss_tambah(d, '{tarikan}', 1), '{pity}', 1); r := random();
        if (d->>'pity')::int >= 70 or r < 0.01 then d := jsonb_set(d, '{pity}', '0'); s := 'tokoh'; u := private.ss_acak(array(select e.key from jsonb_each(k->'tokoh') e where (e.value->>'s')::boolean));
        elsif r < 0.04 then s := 'senjata'; u := private.ss_acak(array(select e.key from jsonb_each(k->'senjata') e where e.value->>'r' = '5'));
        elsif r < 0.2 then s := 'tokoh'; u := private.ss_acak(array(select e.key from jsonb_each(k->'tokoh') e where not (e.value->>'s')::boolean));
        elsif r < 0.4 then s := 'senjata'; u := private.ss_acak(array(select e.key from jsonb_each(k->'senjata') e where e.value->>'r' = '4'));
        else s := 'senjata'; u := private.ss_acak(array(select e.key from jsonb_each(k->'senjata') e where e.value->>'r' = '3')); end if;
        select z.d, z.hasil into d, q from private.ss_dapat(d, s, u) z; L := L || jsonb_build_array(q);
      end loop; h := jsonb_build_object('hasil', L);
    elsif p_aksi = 'klaim' then
      p := string_to_array(id, ':'); if d->'klaim' ? id then h := '{"sudah":true}';
      else
        if p[1] = 'peti' then s := left(p[3], 1); if p[2] is null or p[3] is null or not (k->'dunia' ? p[2]) or not (k->'jp' ? s) or p[3] !~ '^[ksb][0-9]{1,2}$' or substr(p[3], 2)::int >= (k->'jp'->>s)::int then perform private.ss_gagal('Peti tidak dikenal.'); end if; kn := (k->'ip'->>s)::int; kp := case s when 'k' then 30 when 's' then 80 else 200 end; u := 'peti';
        elsif p[1] = 'utama' then if coalesce(p[2], '') !~ '^[0-8]$' or (p[2] <> '0' and not (d->'klaim' ? ('utama:' || (p[2]::int - 1)))) then perform private.ss_gagal('Bab sebelumnya belum selesai.'); end if; kn := case when p[2] = '8' then 160 else 40 end; kp := 400; bk := 4; bt := 4; u := 'kisah';
        elsif p[1] = 'kisah' then if not (d->'tokoh' ? coalesce(p[2], '-')) then perform private.ss_gagal('Karakter ini belum kamu miliki.'); end if; sdh := (k->'tokoh'->p[2]->>'s')::boolean; if coalesce(p[3], '') !~ '^[1-3]$' or p[3]::int > (case when sdh then 3 else 2 end) or (p[3] <> '1' and not (d->'klaim' ? ('kisah:' || p[2] || ':' || (p[3]::int - 1)))) then perform private.ss_gagal('Bab sebelumnya belum selesai.'); end if; kn := case when sdh then 20 else 15 end; kp := 200; bk := 2; bt := 2; u := 'kisah';
        elsif p[1] = 'tempat' then if not (k->'dunia' ? coalesce(p[2], '-')) or coalesce(p[3], '') !~ '^[a-z]{3,14}$' or (select count(*) from jsonb_object_keys(d->'klaim') z(n) where z.n like 'tempat:' || p[2] || ':%') >= 8 then perform private.ss_gagal('Tempat tidak dikenal.'); end if; kn := 2; kp := 30; u := 'peti';
        else perform private.ss_gagal('Hadiah tidak dikenal.'); end if;
        d := private.ss_tambah(d, array['harian', u], 1); d := jsonb_set(d, array['klaim', array_to_string(p, ':')], '1'); d := private.ss_tambah(private.ss_tambah(d, '{koin}', kn), '{keping}', kp); if bk > 0 then d := private.ss_tambah(private.ss_tambah(d, '{tas,buku}', bk), '{tas,batu}', bt); end if; h := jsonb_build_object('koin', kn, 'keping', kp, 'buku', bk, 'batu', bt);
      end if;
    elsif p_aksi = 'harian' then
      n := case id when 'hadir' then 1 when 'lawan' then 15 when 'peti' then 1 when 'ruang' then 1 when 'kisah' then 1 end; if n is null or d->'harian'->'ambil' ? id then perform private.ss_gagal('Hadiah ini sudah diambil.'); end if; if coalesce((d->'harian'->>id)::int, 0) < n then perform private.ss_gagal('Tugas ini belum selesai.'); end if; d := jsonb_set(d, array['harian', 'ambil', id], '1'); d := private.ss_tambah(private.ss_tambah(d, '{koin}', 10), '{keping}', 60); h := '{"koin":10,"keping":60}';
    elsif p_aksi = 'panen' then n := greatest(0, least(40, floor(coalesce((x->>'n')::numeric, 0))::int, 400 - (d->'harian'->>'lawan')::int)); d := private.ss_tambah(private.ss_tambah(d, '{harian,lawan}', n), '{keping}', n * 6); h := jsonb_build_object('keping', n * 6);
    elsif p_aksi = 'beli' then n := greatest(1, least(20, coalesce((x->>'n')::numeric, 1)::int)); if not (k->'barang' ? id) then perform private.ss_gagal('Barang tidak ada.'); end if; m := (k->'barang'->id->>'h')::int * n; if (d->>'keping')::int < m then perform private.ss_gagal('Keping belum cukup.'); end if; d := private.ss_tambah(private.ss_tambah(d, '{keping}', -m), array['tas', id], n);
    elsif p_aksi = 'pakai' then
      if coalesce((k->'barang'->id->>'p')::boolean, false) is not true or coalesce((d->'tas'->>id)::int, 0) < 1 then perform private.ss_gagal('Barang ini habis.'); end if; if id = 'ramuan_energi' then if (d->'harian'->>'ramuan')::int >= 2 then perform private.ss_gagal('Ramuan Energi hanya 2 kali sehari.'); end if; d := private.ss_tambah(private.ss_tambah(d, '{harian,ramuan}', 1), '{energi}', 40); end if; d := private.ss_tambah(d, array['tas', id], -1);
    elsif p_aksi = 'level' then
      s := case when x->>'jenis' = 'senjata' then 'senjata' else 'tokoh' end; u := case when s = 'senjata' then 'batu' else 'buku' end; if not (d->s ? coalesce(id, '-')) then perform private.ss_gagal('Belum dimiliki.'); end if; b := (d->s->id->>'l')::int; v_kp := (d->>'keping')::int; v_bh := coalesce((d->'tas'->>u)::int, 0); n := 0;
      for i in 1..greatest(1, least(10, coalesce((x->>'n')::numeric, 1)::int)) loop exit when b >= 50 or v_kp < 40 + b * 25 or v_bh < 1 + b / 6; v_kp := v_kp - (40 + b * 25); v_bh := v_bh - (1 + b / 6); b := b + 1; n := n + 1; end loop;
      if n = 0 then perform private.ss_gagal(case when b >= 50 then 'Level sudah paling tinggi.' else 'Bahan atau Keping belum cukup.' end); end if; d := jsonb_set(jsonb_set(jsonb_set(d, array[s, id, 'l'], to_jsonb(b)), '{keping}', to_jsonb(v_kp)), array['tas', u], to_jsonb(v_bh)); h := jsonb_build_object('naik', n);
    elsif p_aksi = 'bintang' then
      q := d->'tokoh'->id; if q is null then perform private.ss_gagal('Belum dimiliki.'); end if; b := (q->>'b')::int; if b >= 5 then perform private.ss_gagal('Bintang sudah paling tinggi.'); end if; if (q->>'d')::int < b then perform private.ss_gagal('Perlu ' || b || ' karakter yang sama.'); end if; d := jsonb_set(d, array['tokoh', id], q || jsonb_build_object('d', (q->>'d')::int - b, 'b', b + 1));
    elsif p_aksi = 'tempa' then
      q := d->'senjata'->id; if q is null then perform private.ss_gagal('Belum dimiliki.'); end if; b := case when (q->>'r')::int = 3 then 3 when (q->>'t')::int < 4 then (q->>'t')::int + 1 else 0 end; if b = 0 then perform private.ss_gagal('Tempaan sudah paling tinggi.'); end if; if (q->>'d')::int < b then perform private.ss_gagal('Perlu ' || b || ' senjata yang sama.'); end if; d := jsonb_set(d, array['senjata', id], q || jsonb_build_object('d', (q->>'d')::int - b) || case when (q->>'r')::int = 3 then '{"r":4}'::jsonb else jsonb_build_object('t', (q->>'t')::int + 1) end);
    elsif p_aksi = 'ruang' then
      s := x->>'dunia'; n := (x->>'level')::numeric::int; if not (k->'dunia' ? coalesce(s, '-')) or n is null or n not between 1 and 5 then perform private.ss_gagal('Ruang tidak dikenal.'); end if; if n > 1 and not (d->'klaim' ? ('ruang:' || s || ':' || (n - 1))) then perform private.ss_gagal('Selesaikan tingkat sebelumnya dulu.'); end if; if (d->>'energi')::int < 20 then perform private.ss_gagal('Energi belum cukup.'); end if;
      d := private.ss_tambah(d, '{energi}', -20); d := jsonb_set(d, '{ruang}', jsonb_build_object('dunia', s, 'level', n, 't', floor(extract(epoch from now()) * 1000)::bigint), true);
    elsif p_aksi = 'ruangSelesai' then
      q := d->'ruang'; if q is null or jsonb_typeof(q) <> 'object' or extract(epoch from now()) * 1000 - (q->>'t')::numeric < 15000 then perform private.ss_gagal('Ruang belum selesai.'); end if; n := (q->>'level')::int; u := 'ruang:' || (q->>'dunia') || ':' || n; kn := case when d->'klaim' ? u then 0 else 10 end; d := jsonb_set(jsonb_set(d, '{ruang}', 'null'), array['klaim', u], '1'); d := private.ss_tambah(private.ss_tambah(private.ss_tambah(private.ss_tambah(private.ss_tambah(d, '{harian,ruang}', 1), '{keping}', 80 + 80 * n), '{koin}', kn), '{tas,buku}', 2 + n), '{tas,batu}', 2 + n); h := jsonb_build_object('keping', 80 + 80 * n, 'koin', kn, 'buku', 2 + n, 'batu', 2 + n);
    elsif p_aksi = 'kostum' then q := d->'tokoh'->id; n := (x->>'k')::numeric::int; if q is null or n is null or n < 0 or n > (case when (q->>'b')::int >= 5 then 5 else (q->>'b')::int - 1 end) then perform private.ss_gagal('Kostum ini belum terbuka.'); end if; d := jsonb_set(d, array['tokoh', id, 'k'], to_jsonb(n));
    elsif p_aksi = 'simpan' then if jsonb_typeof(x->'prog') is distinct from 'object' then perform private.ss_gagal('Data tidak lengkap.'); end if; update public.ss_simpan z set prog = x->'prog', data = d, diubah = now() where z.akun_id = a.id; return '{"ok":true}'::jsonb;
    elsif p_aksi = 'tukar' then
      n := (x->>'n')::numeric::int; ks := private.ss_kj(a.id, d); if (ks->>'ada')::boolean is not true then perform private.ss_gagal('Akun Kelas Juara belum tersambung.'); end if; if n is null or n < 2 or n % 2 <> 0 then perform private.ss_gagal('Jumlah koin harus genap.'); end if; if n > (ks->>'sisa')::int then perform private.ss_gagal('Batas penukaran hari ini 100 koin.'); end if;
      update public.kj_siswa z set koin = z.koin - n from public.pj_tautan t where t.aplikasi = 'kj' and t.akun_id = a.id and z.username = t.username and z.koin >= n returning z.username into u; if u is null then perform private.ss_gagal('Koin Kelas Juara belum cukup.'); end if;
      insert into public.kj_log(username, jenis, koin, xp, ket) values (u, 'tukar', -n, 0, 'Ditukar menjadi ' || n / 2 || ' Koin Simpul di Simpul Semesta'); d := private.ss_tambah(private.ss_tambah(d, '{harian,tukar}', n), '{koin}', n / 2); h := jsonb_build_object('koin', n / 2); perform private.pj_catat(a, 'ss_tukar', u, jsonb_build_object('kj', n, 'simpul', n / 2));
    else perform private.ss_gagal('Tindakan tidak dikenal.'); end if;
  exception when sqlstate 'SS001' then return jsonb_build_object('ok', false, 'pesan', sqlerrm); when invalid_text_representation or numeric_value_out_of_range then return jsonb_build_object('ok', false, 'pesan', 'Permintaan tidak dikenali.');
  end;
  if d is null then return jsonb_build_object('ok', false, 'pesan', 'Permintaan tidak dikenali.'); end if;
  update public.ss_simpan z set data = d, diubah = now() where z.akun_id = a.id;
  return jsonb_build_object('ok', true, 'data', case when p_aksi = 'muat' then d || jsonb_build_object('prog', pg) else d end, 'hasil', h) || case when p_aksi in ('muat', 'tukar') then jsonb_build_object('kj', private.ss_kj(a.id, d)) else '{}'::jsonb end;
end $f$;

revoke all on function private.ss_katalog(), private.ss_gagal(text), private.ss_acak(text[]), private.ss_sisa_tokoh(jsonb), private.ss_sisa_senjata(jsonb), private.ss_dapat(jsonb, text, text), private.ss_tambah(jsonb, text[], int), private.ss_segar(jsonb), private.ss_kj(bigint, jsonb) from public, anon, authenticated;
revoke all on function public.ss_main(text, text, jsonb) from public, anon, authenticated;
grant execute on function public.ss_main(text, text, jsonb) to anon, authenticated;
