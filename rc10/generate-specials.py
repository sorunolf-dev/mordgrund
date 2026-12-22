"""Generate 19 original bonus cases, independently solvable; standard catalog is unchanged."""
import json,random,runpy,collections
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]/'app/src/main/assets/game'
m=runpy.run_path(str(Path(__file__).with_name('room-items.py')))
b=runpy.run_path(str(Path(__file__).with_name('rebalance-rc9.py')))
RULE=m['RULE'];solve=m['solve'];truth=m['truth'];room=m['room'];STAND=m['STAND']
themes=[
('pass','Der Mitternachtsexpress','The Midnight Express','Im Nachtzug wurde Kurt tot aufgefunden. Zwischen Gepäckwagen und Abteilen führen die Spuren zu einem der Mitreisenden.','Kurt was found dead on the night train. Traces between the luggage car and compartments point to a fellow passenger.','Gepäckwagen|Abteil A|Abteil B|Schlafwagen|Speisewagen',6),
('pass','Das Geheimnis des Leuchtturms','The Lighthouse Secret','Im stürmischen Leuchtturm wurde Anna tot entdeckt. Die Gäste behaupten, sich in verschiedenen Räumen aufgehalten zu haben.','Anna was found dead in the storm-battered lighthouse. The guests claim they were in different rooms.','Turm|Werkstatt|Arbeitszimmer|Küche|Wohnzimmer',7),
('pass','Der letzte Maskenball','The Last Masquerade','Nach dem Maskenball wurde Emil tot gefunden. Wer war mit ihm allein, bevor die Musik verstummte?','Emil was found dead after the masquerade. Who was alone with him before the music stopped?','Bankettsaal|Garderobe|Salon|Foyer|Terrasse|Kaminzimmer',8),
('pass','Eingeschneit','Snowbound','Ein Schneesturm schließt die Gäste in der Berghütte ein. Als Clara tot aufgefunden wird, muss jede Aussage überprüft werden.','A snowstorm traps the guests in a mountain lodge. When Clara is found dead, every statement must be checked.','Hüttenküche|Kaminzimmer|Schlafsaal|Skiraum|Hüttenterrasse|Stube',9),
('pack','Ein Rätsel im Weinkeller','A Riddle in the Cellar','Im Weingut wurde Leo tot aufgefunden. Die letzte Verkostung hinterließ mehr Fragen als Antworten.','Leo was found dead at the winery. The final tasting left more questions than answers.','Weinkeller|Esszimmer|Küche|Hof',5),
('pack','Ein Schatten im Museum','A Shadow in the Museum','Nach der Schließung des Museums wurde Greta tot entdeckt. Die letzten Besucher werden befragt.','Greta was found dead after the museum closed. The final visitors are questioned.','Gemäldesaal|Skulpturensaal|Depot|Museumscafé|Foyer',6),
('pack','Die letzte Vorstellung','The Final Performance','Kurz nach der Theaterprobe wurde Max tot gefunden. Was verraten die Wege hinter der Bühne?','Max was found dead shortly after rehearsal. What do the routes backstage reveal?','Bühne|Loge|Maske|Requisite|Garderobe',6),
('pack','Der Ruf vom Deck','The Call from the Deck','Auf einem Ausflugsschiff wurde Lena tot aufgefunden. Die Besatzung und die Gäste geben widersprüchliche Aussagen.','Lena was found dead aboard an excursion boat. The crew and guests give conflicting statements.','Deck|Brücke|Kajüte|Kombüse|Maschinenraum',7),
('pack','Die Nacht im Wintergarten','Night in the Conservatory','Nach einem Empfang wurde Nils tot entdeckt. Der Grundriss der Villa ist der Schlüssel zur Wahrheit.','Nils was found dead after a reception. The villa floor plan is the key to the truth.','Wintergarten|Salon|Bibliothek|Arbeitszimmer|Terrasse',7),
('pack','Das verschlossene Archiv','The Locked Archive','Im alten Archiv wurde Berta tot aufgefunden. Die Aussagen müssen zu den Gegenständen im Gebäude passen.','Berta was found dead in the old archive. The statements must match the objects in the building.','Archiv|Aktenraum|Bibliothek|Büro|Empfang',7),
('pack','Das Geheimnis der Burg','The Castle Secret','Bei einer Führung durch die Burg wurde Theo tot gefunden. Wer war mit ihm allein?','Theo was found dead during a castle tour. Who was alone with him?','Thronsaal|Rittersaal|Burghof|Turm|Kapelle|Verlies',8),
('pack','Im Zirkus der Schatten','Circus of Shadows','Nach der Abendvorstellung wurde Marie tot aufgefunden. Die Wege zwischen den Zelten entscheiden den Fall.','Marie was found dead after the evening performance. The paths between tents decide the case.','Manege|Tierzelt|Probenzelt|Zirkusgarderobe|Wohnwagen',8),
('pack','Das verlorene Manuskript','The Lost Manuscript','In einem alten Herrenhaus wurde Jonas tot entdeckt. Ein fehlendes Manuskript sorgt für Unruhe.','Jonas was found dead in an old manor. A missing manuscript causes unease.','Bibliothek|Arbeitszimmer|Garten|Wohnzimmer|Esszimmer|Weinkeller',8),
('pack','Die letzte Gala','The Final Gala','Bei einer exklusiven Gala wurde Dora tot aufgefunden. Nur genaue Ermittlungen führen zur Lösung.','Dora was found dead during an exclusive gala. Only careful investigation reveals the solution.','Bankettsaal|Lobby|Restaurant|Hotelküche|Suite|Bar',9),
('secret','Akte 17: Der geheime Flur','File 17: The Secret Hall','In einem alten Anwesen wurde Paul tot entdeckt. Die Geheime Akte ist jetzt zur Untersuchung freigegeben.','Paul was found dead in an old estate. The secret file is now open for investigation.','Flur|Bibliothek|Salon|Arbeitszimmer|Garten',6),
('secret','Akte 42: Unter Verschluss','File 42: Under Lock','Bei einer Veranstaltung wurde Olga tot aufgefunden. Die Ermittlungen beginnen im abgesperrten Gebäude.','Olga was found dead during an event. The investigation starts in the sealed building.','Empfang|Archiv|Konferenzraum|Kasse|Serverraum|Werkstatt',8),
('secret','Akte 99: Das letzte Signal','File 99: The Final Signal','Auf einem Schiff wurde Viktor tot aufgefunden. Eine schwierige Akte für erfahrene Ermittler.','Viktor was found dead on a ship. A difficult file for experienced investigators.','Brücke|Deck|Kajüte|Kombüse|Bordsalon|Laderaum',9),
('season','Die Weihnachtsakte','The Christmas File','Im winterlich geschmückten Grandhotel wurde Rosa tot aufgefunden. Die Ermittler prüfen alle Gäste.','Rosa was found dead in the decorated winter hotel. Investigators question every guest.','Lobby|Restaurant|Suite|Hotelküche|Dachterrasse',6),
('season','Die Silvesternacht','New Year’s Eve','Im Festsaal wurde Hugo tot entdeckt. Welche Aussage passt nicht zum Grundriss?','Hugo was found dead in the ballroom. Which statement does not match the floor plan?','Bankettsaal|Foyer|Bar|Garderobe|Salon|Terrasse',7)]
levels={4:'Leicht',5:'Mittel',6:'Schwer',7:'Sehr schwer',8:'Episch',9:'Super IQ'}
names=['Anna','Clara','Greta','Lena','Berta','Marie','Dora','Olga','Rosa','Kurt','Emil','Leo','Max','Nils','Theo','Jonas','Paul','Viktor','Hugo','Fiona','David','Felix','Laura','Mila','Erik']
names.remove('Laura') # only established names with portrait mapping
victims=['Kurt','Anna','Emil','Clara','Leo','Greta','Max','Lena','Nils','Berta','Theo','Marie','Jonas','Dora','Paul','Olga','Viktor','Rosa','Hugo']
def make(idx,t):
 typ,title,en,story,story_en,ns,n=t;rid=1400+idx;rng=random.Random(920063+rid);ns=ns.replace('Büro','Chefbüro').split('|')
 # Grow contiguous irregular rooms from individual seeds using a randomized frontier.
 letters='ABCDEFGHI'[:len(ns)];rooms={};seeds=rng.sample([(r,c) for r in range(n) for c in range(n)],len(ns));rooms.update(zip(seeds,letters))
 while len(rooms)<n*n:
  frontier=[((y,x),v) for (r,c),v in rooms.items() for y,x in ((r+1,c),(r-1,c),(r,c-1),(r,c+1)) if 0<=y<n and 0<=x<n and (y,x) not in rooms]
  p,l=rng.choice(frontier);rooms[p]=l
 matrix=[''.join(rooms[r,c] for c in range(n)) for r in range(n)]
 for attempt in range(1000):
  perm=list(range(n));rng.shuffle(perm);pos=[(r,k) for r,k in enumerate(perm)];groups=collections.defaultdict(list)
  for p in pos:groups[rooms[p]].append(p)
  matches=[v for v in groups.values() if len(v)==2]
  if matches:break
 else:raise RuntimeError('no victim pair')
 pair=rng.choice(matches);victim,murderer=pair;rest=[v for v in pos if v!=victim];rng.shuffle(rest);sol=[victim]+rest;killer=sol.index(murderer)
 rn=dict(zip(letters,ns));people=[victims[idx]]+rng.sample([x for x in names if x!=victims[idx]],n-1)
 items={}
 for r in range(n):
  for k in range(n):
   p=(r,k);blocked,walk=RULE[rn[rooms[p]]]
   if p in sol:
    if rng.random()<.30:items[f'{r},{k}']=rng.choice(walk)
   elif rng.random()<.58:items[f'{r},{k}']=rng.choice(blocked if rng.random()<.78 else walk)
 c=dict(id=rid,title=title,story=story,level=levels[n],rooms=matrix,roomNames=rn,items=items,people=people,sol=[list(p) for p in sol],murderer=killer,score=n,clues=[],clueRev=1,special=typ,title_en=en,story_en=story_en)
 # Start with a few true thematic room clues; generator removes any redundant ones.
 c['clues']=[['room',p,rooms[v]] for p,v in enumerate(sol) if p%3==0]
 b['rework'](c)
 assert solve(c)==[sol],rid
 assert all(truth(c,q,sol) for q in c['clues'])
 assert sum(rooms[v]==rooms[sol[0]] for v in sol)==2
 return c
cases=[make(i,t) for i,t in enumerate(themes)]
assert len({(tuple(c['rooms']),tuple(map(tuple,c['sol']))) for c in cases})==len(cases)
(ROOT/'special-cases.json').write_text(json.dumps(cases,ensure_ascii=False,separators=(',',':')))
print('Generated and independently verified',len(cases),'new bonus cases')
