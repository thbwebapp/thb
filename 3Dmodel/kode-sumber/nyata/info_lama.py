"""info_lama.py id... - klip, ukuran, tulang model di repo."""
import sys, json, os, numpy as np
sys.path.insert(0, '/home/claude/kerja/nyata')
import cek
m = json.load(open('/home/claude/thb/3Dmodel/models.json'))['model']; mau = sys.argv[1:]
for e in m:
    if e['id'] in mau or e['kategori'] in mau:
        f = os.path.join('/home/claude/thb/3Dmodel', e['glb']); g, b = cek.baca(f); J = g['skins'][0]['joints'] if g.get('skins') else []; nm = [g['nodes'][j]['name'] for j in J]; ac = g['accessors']; mn = np.min([ac[p['attributes']['POSITION']]['min'] for q in g['meshes'] for p in q['primitives']], 0); mx = np.max([ac[p['attributes']['POSITION']]['max'] for q in g['meshes'] for p in q['primitives']], 0); kl = [(a['name'], round(max(ac[s['input']]['max'][0] for s in a['samplers']), 2)) for a in g['animations']]
        print(e['id'], '| uk', np.round(mx - mn, 2).tolist(), 'min', np.round(mn, 2).tolist(), '|', kl, '|', len(nm), 'tulang:', ' '.join(nm)[:330])
