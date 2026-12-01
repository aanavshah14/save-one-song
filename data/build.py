"""Assemble index.html: each year's 10 = picks.json (if any) topped up from the year's top-30 order."""
import json, os
data = json.load(open('top30.json', encoding='utf-8'))
picks = json.load(open('picks.json')) if os.path.exists('picks.json') else {}
out = {}
for y, lst in data.items():
    chosen = [i for i in picks.get(y, []) if i < len(lst)][:10]
    for i in range(len(lst)):
        if len(chosen) >= 10: break
        if i not in chosen: chosen.append(i)
    chosen.sort()
    rows = []
    for i in chosen:
        t, a, c = lst[i]
        best = min(c.split(','), key=lambda x: int(x.split(':')[1]))
        cy, r = best.split(':')
        rows.append([t, a, f"{cy}-{int(r)-1}"])
    out[y] = rows
h = open('stage.html', encoding='utf-8').read().replace('/*SONGS*/{}', json.dumps(out, ensure_ascii=False, separators=(',', ':')))
open('index.html', 'w', encoding='utf-8').write(h)
print('years', len(out), 'songs', sum(len(v) for v in out.values()), 'years with picks', sum(1 for y in out if picks.get(y)))
