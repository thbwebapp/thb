#!/usr/bin/env python3
"""gabung-docx.py - menggabungkan beberapa .docx menjadi satu tanpa mengubah tampilan tiap dokumen.
Setiap dokumen menjadi bagian (section) sendiri: ukuran kertas, kepala, kaki, gaya, nomor daftar, dan gambarnya ikut.
Nomor halaman mulai dari 1 di setiap bagian, jadi bagian ke-n bisa dicetak sendiri di Word dengan mengetik s<n> pada kotak Pages.

Pakai: python3 gabung-docx.py hasil.docx [--huruf-min 11] "Label kaki=dokumen1.docx" "Label=dokumen2.docx" ...
Label (boleh kosong: "=dokumen.docx") ditulis di kaki halaman sebelum kata "Halaman".
"""
import sys, re, copy, zipfile
from lxml import etree
W = 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'; R = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'
PR = 'http://schemas.openxmlformats.org/package/2006/relationships'; CT = 'http://schemas.openxmlformats.org/package/2006/content-types'
w = lambda t: f'{{{W}}}{t}'; NS = {'w': W}
JENIS = {'png': 'image/png', 'jpeg': 'image/jpeg', 'jpg': 'image/jpeg', 'gif': 'image/gif', 'svg': 'image/svg+xml', 'emf': 'image/x-emf', 'odttf': 'application/vnd.openxmlformats-officedocument.obfuscatedFont'}
xml = lambda e: etree.tostring(e, xml_declaration=True, encoding='UTF-8', standalone=True)

def rapikan(akar, huruf_min):
    for tp in akar.iter(w('tblPr')):                      # elemen ganda membuat dokumen tidak sah
        ada = set()
        for a in list(tp):
            if a.tag in ada: tp.remove(a)
            ada.add(a.tag)
    if huruf_min:
        for sz in akar.iter(w('sz'), w('szCs')):
            v = int(sz.get(w('val')))
            if 18 < v < huruf_min * 2: sz.set(w('val'), str(int(huruf_min * 2)))

def gabung(keluar, daftar, huruf_min=None):
    dasar = zipfile.ZipFile(daftar[0][1]); isi = {n: dasar.read(n) for n in dasar.namelist() if not n.endswith('/')}
    dok = etree.fromstring(isi['word/document.xml']); badan = dok.find(w('body')); gaya = etree.fromstring(isi['word/styles.xml'])
    nomor = etree.fromstring(isi['word/numbering.xml']) if 'word/numbering.xml' in isi else etree.Element(w('numbering'), nsmap={'w': W})
    rel = etree.fromstring(isi['word/_rels/document.xml.rels']); tipe = etree.fromstring(isi['[Content_Types].xml'])
    for a in list(badan): badan.remove(a)
    for a in list(rel):                                   # kepala, kaki, dan gambar dipasang ulang per bagian
        if a.get('Type').rsplit('/', 1)[1] in ('header', 'footer', 'image', 'hyperlink'):
            if a.get('TargetMode') != 'External': isi.pop('word/' + a.get('Target'), None)
            rel.remove(a)
    for a in list(tipe):
        if re.search(r'/word/(header|footer)\d*\.xml$', a.get('PartName') or ''): tipe.remove(a)
    for a in list(nomor): nomor.remove(a)
    punya = {a.get('Extension') for a in tipe if a.tag == f'{{{CT}}}Default'}; hitung = {'rid': 1000, 'pr': 1, 'bm': 1, 'abs': 0, 'num': 0}
    def rid(jenis, target, luar=None):
        hitung['rid'] += 1; i = f"rId{hitung['rid']}"; a = etree.SubElement(rel, f'{{{PR}}}Relationship', Id=i, Type=f'{R}/{jenis}', Target=target)
        if luar: a.set('TargetMode', luar)
        return i
    def media(z, n, tujuan):
        ext = n.rsplit('.', 1)[-1].lower(); isi['word/' + tujuan] = z.read(n)
        if ext not in punya: tipe.insert(0, etree.Element(f'{{{CT}}}Default', Extension=ext, ContentType=JENIS[ext])); punya.add(ext)
    gaya_ada = {s.get(w('styleId')): etree.tostring(s, method='c14n') for s in gaya.findall(w('style'))}
    huruf = [None, set()]
    if 'word/fontTable.xml' in isi: huruf = [etree.fromstring(isi['word/fontTable.xml']), set()]
    abstrak, nomor2 = [], []; pernah = {'header': False, 'footer': False}
    for k, (label, jalur) in enumerate(daftar, 1):
        z = zipfile.ZipFile(jalur); d = etree.fromstring(z.read('word/document.xml')); rapikan(d, huruf_min); b = d.find(w('body')); nama = set(z.namelist())
        # gaya yang isinya berbeda disalin dengan nama baru
        s2 = etree.fromstring(z.read('word/styles.xml')); ganti, baru, bawaan = {}, [], None
        for s in s2.findall(w('style')):
            i = s.get(w('styleId'))
            if gaya_ada.get(i) == etree.tostring(s, method='c14n'): continue
            ganti[i] = f'{i}B{k}' if i in gaya_ada else i; baru.append(s)
            if s.get(w('default')) == '1' and s.get(w('type')) == 'paragraph' and i in gaya_ada: bawaan = ganti[i]
        for s in s2.findall(w('style')):                  # turunan dari gaya yang berubah ikut disalin
            i = s.get(w('styleId')); bs = s.find(w('basedOn'))
            if i not in ganti and bs is not None and bs.get(w('val')) in ganti and s.get(w('type')) == 'paragraph': ganti[i] = f'{i}B{k}'; baru.append(s)
        for s in baru:
            i = s.get(w('styleId')); s.set(w('styleId'), ganti[i]); nm = s.find(w('name'))
            if ganti[i] != i: s.attrib.pop(w('default'), None); s.set(w('customStyle'), '1'); nm.set(w('val'), f"{nm.get(w('val'))} (bagian {k})")
            for t in ('basedOn', 'next', 'link'):
                e = s.find(w(t))
                if e is not None and e.get(w('val')) in ganti: e.set(w('val'), ganti[e.get(w('val'))])
                if t == 'link' and e is not None and ganti[i] != i: s.remove(e)
            gaya.append(s); gaya_ada[ganti[i]] = etree.tostring(s, method='c14n')
        # nomor daftar
        peta = {}
        if 'word/numbering.xml' in nama:
            n2 = etree.fromstring(z.read('word/numbering.xml')); pa = {}
            for a in n2.findall(w('abstractNum')):
                pa[a.get(w('abstractNumId'))] = str(hitung['abs']); a.set(w('abstractNumId'), str(hitung['abs'])); hitung['abs'] += 1
                ns = a.find(w('nsid'))
                if ns is not None: ns.set(w('val'), f"{(int(ns.get(w('val')), 16) + k * 7919) & 0x7FFFFFFF:08X}")
                for e in a.iter(w('pStyle')): e.set(w('val'), ganti.get(e.get(w('val')), e.get(w('val'))))
                abstrak.append(a)
            for a in n2.findall(w('num')):
                hitung['num'] += 1; peta[a.get(w('numId'))] = str(hitung['num']); a.set(w('numId'), str(hitung['num'])); e = a.find(w('abstractNumId')); e.set(w('val'), pa[e.get(w('val'))]); nomor2.append(a)
        for s in baru:
            for e in s.iter(w('numId')): e.set(w('val'), peta.get(e.get(w('val')), e.get(w('val'))))
        def olah(akar, rels, buat):
            pr = {}
            for a in akar.iter():
                if not isinstance(a.tag, str): continue
                if a.tag in (w('pStyle'), w('rStyle'), w('tblStyle')): a.set(w('val'), ganti.get(a.get(w('val')), a.get(w('val'))))
                elif a.tag == w('numId'): a.set(w('val'), peta.get(a.get(w('val')), a.get(w('val'))))
                elif a.tag.endswith('}docPr'): a.set('id', str(hitung['pr'])); hitung['pr'] += 1
                elif a.tag == w('bookmarkStart'): pr[a.get(w('id'))] = str(hitung['bm']); a.set(w('id'), str(hitung['bm'])); hitung['bm'] += 1
                elif a.tag == w('bookmarkEnd'): a.set(w('id'), pr.get(a.get(w('id')), a.get(w('id'))))
                for nm in (f'{{{R}}}embed', f'{{{R}}}id', f'{{{R}}}link'):
                    if a.get(nm) in rels and a.tag not in (w('headerReference'), w('footerReference')): a.set(nm, buat(a.get(nm)))
            if bawaan:
                for p in akar.iter(w('p')):
                    pp = p.find(w('pPr'))
                    if pp is None: pp = etree.Element(w('pPr')); p.insert(0, pp)
                    if pp.find(w('pStyle')) is None: pp.insert(0, etree.Element(w('pStyle'), {w('val'): bawaan}))
        def rels_dari(n): return {a.get('Id'): a for a in etree.fromstring(z.read(n))} if n in nama else {}
        rd = rels_dari('word/_rels/document.xml.rels'); sudah = {}
        def buat(i):
            if i not in sudah:
                a = rd[i]
                if a.get('TargetMode') == 'External': sudah[i] = rid(a.get('Type').rsplit('/', 1)[1], a.get('Target'), 'External')
                else: t = f"media/b{k}_{a.get('Target').rsplit('/', 1)[-1]}"; media(z, 'word/' + a.get('Target'), t); sudah[i] = rid('image', t)
            return sudah[i]
        olah(b, rd, buat)
        for sp in b.iter(w('sectPr')):
            for e in list(sp):
                if e.tag not in (w('headerReference'), w('footerReference')): continue
                a = rd[e.get(f'{{{R}}}id')]; jenis = a.get('Type').rsplit('/', 1)[1]; n = f"{jenis}{k}_{a.get('Target').rsplit('/', 1)[-1]}"; h = etree.fromstring(z.read('word/' + a.get('Target'))); rapikan(h, None)
                rh = rels_dari(f"word/_rels/{a.get('Target')}.rels"); rb = etree.Element(f'{{{PR}}}Relationships', nsmap={None: PR})
                def bh(i, rh=rh, rb=rb):
                    t = f"media/b{k}h_{rh[i].get('Target').rsplit('/', 1)[-1]}"; media(z, 'word/' + rh[i].get('Target'), t); etree.SubElement(rb, f'{{{PR}}}Relationship', Id=i, Type=rh[i].get('Type'), Target=t); return i
                olah(h, rh, bh)
                if jenis == 'footer':                     # "Halaman 1 dari 7" -> "Label  |  Halaman 1"
                    for it in h.iter(w('instrText')):
                        if 'NUMPAGES' not in (it.text or ''): continue
                        r = it.getparent(); p = r.getparent(); urut = list(p); i = urut.index(r); buang = [urut[i - 2], urut[i - 1], r, urut[i + 1]]
                        if 'dari' in ''.join(buang[0].itertext()): [p.remove(x) for x in buang]
                        break
                    t = next((t for t in h.iter(w('t')) if (t.text or '').strip().startswith('Halaman')), None)
                    if label and t is not None: t.text = f'{label}  |  Halaman '; t.set('{http://www.w3.org/XML/1998/namespace}space', 'preserve')
                isi[f'word/{n}'] = xml(h); etree.SubElement(tipe, f'{{{CT}}}Override', PartName=f'/word/{n}', ContentType=f'application/vnd.openxmlformats-officedocument.wordprocessingml.{jenis}+xml')
                if len(rb): isi[f'word/_rels/{n}.rels'] = xml(rb)
                e.set(f'{{{R}}}id', rid(jenis, n))
        akhir = b.find(w('sectPr'))
        for jenis in ('header', 'footer'):                # tanpa ini, bagian yang kosong mewarisi kepala/kaki bagian sebelumnya
            if pernah[jenis] and akhir.find(w(jenis + 'Reference')) is None:
                n = f'{jenis}{k}_kosong.xml'; h = etree.Element(w('hdr' if jenis == 'header' else 'ftr'), nsmap={'w': W}); etree.SubElement(h, w('p')); isi[f'word/{n}'] = xml(h)
                etree.SubElement(tipe, f'{{{CT}}}Override', PartName=f'/word/{n}', ContentType=f'application/vnd.openxmlformats-officedocument.wordprocessingml.{jenis}+xml')
                akhir.insert(0, etree.Element(w(jenis + 'Reference'), {w('type'): 'default', f'{{{R}}}id': rid(jenis, n)}))
            pernah[jenis] |= akhir.find(w(jenis + 'Reference')) is not None
        b.remove(akhir)
        for u in ('pgNumType', 'type'):
            for e in akhir.findall(w(u)): akhir.remove(e)
        ref = [e for e in akhir if e.tag in (w('headerReference'), w('footerReference'))]; ty = etree.Element(w('type'), {w('val'): 'nextPage'}); akhir.insert(len(ref), ty)
        pn = etree.Element(w('pgNumType'), {w('start'): '1'}); mar = akhir.find(w('pgMar')); mar.addnext(pn)
        for u in ('paperSrc', 'pgBorders', 'lnNumType'):  # urutan skema: pgNumType sesudahnya
            e = akhir.find(w(u))
            if e is not None: e.addnext(pn)
        awal = etree.Element(w('bookmarkStart'), {w('id'): str(hitung['bm']), w('name'): f'bagian{k}'}); tutup = etree.Element(w('bookmarkEnd'), {w('id'): str(hitung['bm'])}); hitung['bm'] += 1
        ps = next(b.iter(w('p'))); pp = ps.find(w('pPr')); j = 0 if pp is None else 1; ps.insert(j, tutup); ps.insert(j, awal)
        for a in list(b): badan.append(a)
        if k < len(daftar):
            p = badan[-1]                                 # paragraf kosong terakhir membawa akhir bagian
            if p.tag != w('p') or ''.join(p.itertext()).strip() or p.find('.//' + w('drawing')) is not None: p = etree.SubElement(badan, w('p'))
            pp = p.find(w('pPr'))
            if pp is None: pp = etree.Element(w('pPr')); p.insert(0, pp)
            for e in pp.findall(w('spacing')): pp.remove(e)
            sp = etree.Element(w('spacing'), {w('before'): '0', w('after'): '0', w('line'): '20', w('lineRule'): 'exact'}); i = 1 if pp.find(w('pStyle')) is not None else 0; pp.insert(i, sp)
            ch = pp.find(w('pPrChange')); pp.append(akhir) if ch is None else ch.addprevious(akhir)
        else: badan.append(akhir)
        # huruf tertanam
        if 'word/fontTable.xml' in nama and 'word/_rels/fontTable.xml.rels' in nama and k > 1:
            fr = rels_dari('word/_rels/fontTable.xml.rels'); f2 = etree.fromstring(z.read('word/fontTable.xml'))
            if huruf[0] is not None:
                ada = {e.get(w('name')) for e in huruf[0] if e.find(w('embedRegular')) is not None or e.find(w('embedBold')) is not None}
                ru = etree.fromstring(isi['word/_rels/fontTable.xml.rels']) if 'word/_rels/fontTable.xml.rels' in isi else etree.Element(f'{{{PR}}}Relationships', nsmap={None: PR})
                for e in f2:
                    if e.get(w('name')) in ada or not any(x.tag.startswith(w('embed')) for x in e): continue
                    for lama in [x for x in huruf[0] if x.get(w('name')) == e.get(w('name'))]: huruf[0].remove(lama)
                    for x in e:
                        if x.tag.startswith(w('embed')):
                            a = fr[x.get(f'{{{R}}}id')]; t = f"fonts/b{k}_{a.get('Target').rsplit('/', 1)[-1]}"; media(z, 'word/' + a.get('Target'), t); i = f'rIdF{k}_{len(ru)}'; etree.SubElement(ru, f'{{{PR}}}Relationship', Id=i, Type=a.get('Type'), Target=t); x.set(f'{{{R}}}id', i)
                    huruf[0].append(e)
                isi['word/fontTable.xml'] = xml(huruf[0]); isi['word/_rels/fontTable.xml.rels'] = xml(ru); huruf[1].add(k)
                if 'embedTrueTypeFonts' not in isi['word/settings.xml'].decode() and 'embedTrueTypeFonts' in z.read('word/settings.xml').decode(): isi['word/settings.xml'] = isi['word/settings.xml'].replace(b'<w:proofState', b'<w:embedTrueTypeFonts/><w:proofState', 1)
    for a in abstrak + nomor2: nomor.append(a)
    if len(nomor):
        isi['word/numbering.xml'] = xml(nomor)
        if not any(a.get('Type').endswith('/numbering') for a in rel): rid('numbering', 'numbering.xml'); etree.SubElement(tipe, f'{{{CT}}}Override', PartName='/word/numbering.xml', ContentType='application/vnd.openxmlformats-officedocument.wordprocessingml.numbering+xml')
    pakai = {n.get('Target') for n in rel}
    for n in [n for n in isi if n.startswith('word/media/') and n[5:] not in pakai and not any(n[5:].encode() in v for m, v in isi.items() if m.endswith('.rels'))]: isi.pop(n)
    isi.pop('docProps/thumbnail.jpeg', None); r0 = etree.fromstring(isi['_rels/.rels'])
    for a in list(r0):
        if 'thumbnail' in a.get('Type'): r0.remove(a)
    isi['_rels/.rels'] = xml(r0); isi['word/document.xml'] = xml(dok); isi['word/styles.xml'] = xml(gaya); isi['word/_rels/document.xml.rels'] = xml(rel); isi['[Content_Types].xml'] = xml(tipe)
    with zipfile.ZipFile(keluar, 'w', zipfile.ZIP_DEFLATED) as z:
        for n in ['[Content_Types].xml'] + [n for n in isi if n != '[Content_Types].xml']: z.writestr(n, isi[n])
    print(f'LULUS: {len(daftar)} dokumen digabung -> {keluar}')

if __name__ == '__main__':
    a = sys.argv[1:]; hm = None
    if '--huruf-min' in a: i = a.index('--huruf-min'); hm = float(a[i + 1]); del a[i:i + 2]
    if len(a) < 3: sys.exit(__doc__)
    gabung(a[0], [x.split('=', 1) if '=' in x else ['', x] for x in a[1:]], hm)
