from pathlib import Path
import json,re,subprocess
r=Path('MordgrundAndroid')
game=r/'app/src/main/assets/game'
g=r/'tests/generate-specials.py'
s=g.read_text()
old=json.loads((game/'special-cases.json').read_text())
assert len(old)==19
marker="('season','Die Silvesternacht'"
i=s.index(marker);end=s.index(']\nlevels=',i)
# Add original, difficulty-appropriate cases without altering the existing 19.
extra=[
('pass','Der verschwundene Schlüssel','The Missing Key','Im Landhaus wurde Fritz tot entdeckt. Ein verschwundener Schlüssel gibt Rätsel auf.','Fritz was found dead in the country house. A missing key raises questions.','Küche|Wohnzimmer|Garten|Arbeitszimmer',4),
('pass','Der stille Zeuge','The Silent Witness','Im Hotel wurde Nora tot aufgefunden. Zwischen Rezeption und Restaurant führen die Aussagen zur Wahrheit.','Nora was found dead in the hotel. Statements from reception and restaurant point to the truth.','Lobby|Restaurant|Hotelküche|Suite',5),
('pack','Die vergessene Teetasse','The Forgotten Teacup','Nach dem Nachmittagstee wurde Walter tot entdeckt. Eine Teetasse blieb unberührt.','Walter was found dead after afternoon tea. One teacup remained untouched.','Esszimmer|Küche|Salon|Garten',4),
('pack','Die Akte im Bücherregal','The File on the Bookshelf','Im alten Anwesen wurde Edith tot gefunden. Ein Dokument im Bücherregal wirft Fragen auf.','Edith was found dead in the old estate. A document on the bookshelf raises questions.','Bibliothek|Arbeitszimmer|Wohnzimmer|Kaminzimmer',5),
('pack','Ein Rätsel am Bahnsteig','A Railway Riddle','Nach einer Zugfahrt wurde Hugo tot entdeckt. Es gilt, die Wege der Fahrgäste zu prüfen.','Hugo was found dead after a train journey. Investigators must establish each passenger’s whereabouts.','Abteil A|Abteil B|Gepäckwagen|Speisewagen',5),
('pack','Die Spur im Gemäldesaal','The Gallery Clue','Nach einer Ausstellung wurde Vera tot aufgefunden. Was verraten die letzten Aussagen?','Vera was found dead after an exhibition. What do the final statements reveal?','Gemäldesaal|Skulpturensaal|Depot|Foyer',5),
('pack','Die Nacht auf dem Bauernhof','Night on the Farm','Auf dem Bauernhof wurde Erik tot entdeckt. Die Gegenstände in Hof und Scheune helfen bei der Aufklärung.','Erik was found dead on the farm. Objects in the courtyard and barn help solve the case.','Hof|Scheune|Stall|Bauernküche',5)
]
# Names from original mapping only.
extra[0]=tuple(x.replace('Fritz','Felix') if isinstance(x,str) else x for x in extra[0])
s=s[:end].rstrip() + ',\n'+',\n'.join(repr(x) for x in extra)+'\n'+s[end:]
s=s.replace("'Viktor','Rosa','Hugo']","'Viktor','Rosa','Hugo','Felix','Nora','Walter','Edith','Hugo','Vera','Erik']")
s=s.replace('Generate 19 original bonus cases','Generate all original bonus cases')
g.write_text(s)
subprocess.run(['python',str(g)],check=True)
new=json.loads((game/'special-cases.json').read_text())
assert len(new)==26
assert new[:19]==old
html=game/'index.html';h=html.read_text()
h=h.replace('Number(k)<1419','Number(k)<1426').replace('d.cases.length===1419','d.cases.length===1426')
h=h.replace('4 Spezialakten für den Testmonat','6 Spezialakten für den Testmonat (Leicht bis Super IQ)').replace('4 special files for the preview month','6 special files for the preview month (Easy to Super IQ)')
h=h.replace('10 zusätzliche, eigenständige Rätsel','15 zusätzliche, eigenständige Rätsel · 5 mittlere Fälle').replace('10 additional original puzzles','15 additional original puzzles · 5 medium cases')
h=h.replace('4 Spezialakten · Ermittlerpass','6 Spezialakten · Ermittlerpass').replace('4 special files · Detective pass','6 special files · Detective pass')
h=h.replace('10 zusätzliche Fälle','15 zusätzliche Fälle').replace('10 additional cases','15 additional cases')
h=h.replace('Die vier Passfälle','Die sechs Passfälle').replace('The four pass cases','The six pass cases')
h=re.sub(r'const EXTRA_CASES=\[.*?\];\nlet LOADED',lambda m:'const EXTRA_CASES='+json.dumps(new,ensure_ascii=False,separators=(',',':'))+';\nlet LOADED',h,flags=re.S)
h=h.replace('Krimi-Logikrätsel · RC10','Krimi-Logikrätsel · RC11').replace('Kaufangebote in RC10','Kaufangebote in RC11')
# Sort each specialty group by difficulty, not ID. Do not disturb IDs.
needle="CASES.filter(c=>c.special===k)"
if needle in h:h=h.replace(needle,needle+".sort((a,b)=>LVS.indexOf(a.level)-LVS.indexOf(b.level))")
html.write_text(h)
for f in ['verify-rc10.py','smoke-rc10.py','unit-rc10.mjs']:
 p=r/'tests'/f;t=p.read_text()
 t=t.replace('len(bonus)==19','len(bonus)==26').replace('range(1400,1419)','range(1400,1426)').replace('19 bonus cases','26 bonus cases').replace('19 unique','26 unique').replace('CASES.length===1419','CASES.length===1426').replace('+k<1419','+k<1426')
 p.write_text(t)
print('Original 19 unchanged. New breakdown:')
from collections import Counter
for k in ('pass','pack','secret','season'):print(k,Counter(x['level'] for x in new if x['special']==k))
