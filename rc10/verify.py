"""Verify all 19 bonus cases and exact match of embedded bonus catalog."""
import json,re,runpy
from pathlib import Path
m=runpy.run_path(str(Path(__file__).with_name('room-items.py')));r=m['ROOT']
bonus=json.loads((r/'special-cases.json').read_text());base=json.loads((r/'cases.json').read_text())['cases'];h=(r/'index.html').read_text()
assert len(base)==1400 and len(bonus)==19
assert bonus==json.loads(re.search(r'const EXTRA_CASES=(\[.*?\]);\nlet LOADED',h,re.S)[1])
assert {c['id'] for c in bonus}==set(range(1400,1419))
assert not {c['id'] for c in bonus}&{c['id'] for c in base}
for c in bonus:
 sol=list(map(tuple,c['sol']));assert m['solve'](c)==[sol],c['id']
 assert all(m['truth'](c,q,sol) for q in c['clues'])
 assert sum(m['room'](c,v)==m['room'](c,sol[0]) for v in sol)==2
 for key,it in c['items'].items():
  assert it in sum(m['RULE'][c['roomNames'][m['room'](c,tuple(map(int,key.split(','))))]],[])
  assert (r/'art'/f'{it}.webp').exists()
print('1400 standard cases plus 19 unique verified bonus cases; matching embedded catalog and all room-specific assets')
