"""Build index.html from data/songs50.json.

songs50.json = {"years": {year: [song, ...50]}, "seed": {year: [id, ...]}}
song = {"id": "1970:bridgeovertroubledwater", "t": title, "a": artist, "k": "1970-0" (best Billboard chart key),
        "c": "1970 #1" (or "" if not on the year-end chart), "st": spotify streams, "sr": stream rank in the year, "d": release date YYYY-MM-DD (or YYYY-MM / YYYY), "g": genre, "al": album or "Single", "ap": album page, "sp": song page}

The game gets every year's 50 (title, artist, key) plus the default crates; a crate picked on
picker.html (localStorage "sos-crates") replaces the default on that device.
"""
import json
d = json.load(open('songs50.json', encoding='utf-8'))
def row(s):
    r = [s['t'], s['a'], s['k'], s['id']]
    hs = s.get('hs', '')
    extra = [s.get('di') or 0, s.get('ar') or '', s.get('au') or '', s.get('ax') or '', '' if hs == '' or hs is None else str(hs), s.get('hl') or '', s.get('ai') or '', s.get('yt') or '', '' if s.get('ys') is None else str(s.get('ys')), s.get('yl') or '']
    while extra and extra[-1] in ('', 0, None): extra.pop()
    return r + extra
allv = {y: [row(s) for s in lst] for y, lst in d['years'].items()}
h = open('stage.html', encoding='utf-8').read()
h = h.replace('/*SONGS*/{}', json.dumps(allv, ensure_ascii=False, separators=(',', ':')))
h = h.replace('/*SEED*/{}', json.dumps(d.get('seed', {}), separators=(',', ':')))
h = h.replace("/*CV*/''", json.dumps(d.get('cv', '')))
open('index.html', 'w', encoding='utf-8').write(h)
print('years', len(allv), 'songs', sum(len(v) for v in allv.values()), 'seeded years', len(d.get('seed', {})))

# trim.html: the clip trimmer shares the picker's audio code
import re
p = open('../picker.html', encoding='utf-8').read().split('\n')
a = next(i for i, l in enumerate(p) if l.startswith('const $=s=>'))
z = next(i for i, l in enumerate(p) if l.startswith('// render'))
helpers = '\n'.join(p[a:z]).replace("store.get('sos-pick-year',1970)", "store.get('sos-trim-year',store.get('sos-pick-year',1970))")
dv = re.search(r"songs50\.json\?v=([^'\"]+)'", '\n'.join(p)).group(1)
t = open('trim_template.html', encoding='utf-8').read().replace('/*HELPERS*/', helpers).replace('/*DV*/', dv)
open('trim.html', 'w', encoding='utf-8').write(t)
print('trim.html written')
