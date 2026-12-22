import json,re,random,collections,copy,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]/'app/src/main/assets/game'
STAND=set('stuhl teppich sofa klappsitz sitzbank matte hocker bett sessel'.split())
# Allowed objects grouped per physical room. Each group has both walkable seats/mats and obstacles.
groups=[
('Küche Hotelküche Bauernküche Teeküche Hüttenküche Kombüse','tisch schrank regal kiste','stuhl hocker matte'),
('Wohnzimmer Salon Stube Kaminzimmer Bordsalon','tisch schrank regal kamin pflanze klavier','stuhl sofa teppich hocker sessel'),
('Esszimmer Restaurant Gaststube Speisewagen Bankettsaal Museumscafé','tisch schrank regal pflanze','stuhl sitzbank hocker teppich'),
('Garten Gemüsegarten','gewaechshaus giesskanne schubkarre saatkiste pflanze','sitzbank hocker'),
('Hof Burghof','kiste schubkarre giesskanne pflanze werkzeugkasten','sitzbank hocker'),
('Terrasse Dachterrasse Hüttenterrasse Wintergarten','pflanze giesskanne tisch saatkiste','sitzbank stuhl hocker'),
('Schuppen Scheune Heuboden Stall Futterlager','heuballen futtersack kiste schubkarre werkzeugkasten','hocker sitzbank matte'),
('Bühne Saal','klavier kiste regal','matte hocker sitzbank stuhl'),
('Manege Probenzelt','kiste werkzeugkasten','matte hocker sitzbank'),
('Loge Garderobe Maske Zirkusgarderobe Requisite','schrank regal tisch kiste','stuhl hocker sofa matte'),
('Foyer Halle Lobby Eingangshalle Empfang Flur','pflanze tisch regal schrank','sitzbank teppich sofa stuhl'),
('Bibliothek Archiv Aktenraum','regal schrank tisch kiste','stuhl hocker teppich'),
('Arbeitszimmer Chefbüro Großraumbüro Konferenzraum Kasse','tisch regal schrank pflanze','stuhl hocker teppich sofa sessel'),
('Serverraum Werkstatt Lok Maschinenraum','regal werkzeugkasten kiste schrank','matte hocker klappsitz'),
('Weinkeller Depot','kiste regal schrank','matte sitzbank hocker'),
('Gepäckwagen','kiste regal seesack','matte sitzbank'),
('Laderaum','kiste taurolle seesack','matte sitzbank hocker'),
('Bar Barwagen','tisch regal schrank pflanze','hocker stuhl sitzbank'),
('Suite Schlafsaal Wohnwagen','schrank tisch','stuhl sofa matte teppich bett sessel'),
('Schlafwagen Kajüte','schrank seesack','klappsitz matte sitzbank bett'),
('Wellness Sauna','regal pflanze kiste','matte sitzbank hocker'),
('Skiraum','regal werkzeugkasten kiste','matte sitzbank hocker'),
('Abteil_A Abteil_B','tisch schrank seesack','klappsitz sitzbank matte'),
('Deck','rettungsring taurolle rettungsweste seesack','klappsitz sitzbank matte'),
('Brücke','kompass rettungsweste werkzeugkasten','klappsitz hocker matte'),
('Gemäldesaal Skulpturensaal','pflanze kiste tisch regal','sitzbank teppich hocker'),
('Thronsaal Rittersaal','tisch kamin regal schrank','stuhl sitzbank teppich'),
('Turm','kiste regal werkzeugkasten','hocker sitzbank matte'),
('Kapelle','tisch regal pflanze','sitzbank hocker teppich'),
('Verlies','kiste','sitzbank matte hocker'),
('Tierzelt','futtersack heuballen kiste','matte hocker sitzbank'),
]
RULE={r.replace('_',' '):(b.split(),w.split()) for rs,b,w in groups for r in rs.split()}
def room(c,cell):return c['rooms'][cell[0]][cell[1]]
def adjacent(c,cell):
 r,k=cell; n=len(c['rooms'])
 return [(y,x) for y,x in [(r+1,k),(r-1,k),(r,k+1),(r,k-1)] if 0<=y<n and 0<=x<n and room(c,(y,x))==room(c,cell)]
def item(c,cell):return c['items'].get('%s,%s'%cell)
def near(c,cell,x):return any(item(c,p)==x for p in adjacent(c,cell))
def at_corner(c,p):
 r,k=p;n=len(c['rooms']);rid=room(c,p)
 def wall(y,x):return not(0<=y<n and 0<=x<n) or room(c,(y,x))!=rid
 return (wall(r-1,k) or wall(r+1,k)) and (wall(r,k-1) or wall(r,k+1))
def room_has(c,p,it):
 rid=room(c,p)
 return any(v==it and room(c,tuple(map(int,k.split(','))))==rid for k,v in c['items'].items())
def unary(c,q,p):
 t,_,x=q
 return {'room':lambda:room(c,p)==x,'notroom':lambda:room(c,p)!=x,'row':lambda:p[0]==x,'col':lambda:p[1]==x,'on':lambda:item(c,p)==x,'next':lambda:near(c,p,x),'notnext':lambda:not near(c,p,x),'corner':lambda:at_corner(c,p),'notcorner':lambda:not at_corner(c,p),'withitem':lambda:room_has(c,p,x),'notwithitem':lambda:not room_has(c,p,x)}[t]()
def pair(c,t,p,q):
 return {'leftof':lambda:p[1]<q[1],'above':lambda:p[0]<q[0],'same':lambda:room(c,p)==room(c,q),'diff':lambda:room(c,p)!=room(c,q)}[t]()
BINARY={'leftof','above','same','diff'}
def truth(c,q,sol):
 t,p,x=q;return pair(c,t,sol[p],sol[x]) if t in BINARY else unary(c,q,sol[p])
def solve(c,limit=2):
 n=len(c['rooms']);free=[(r,k) for r in range(n) for k in range(n) if not item(c,(r,k)) or item(c,(r,k)) in STAND]
 domains=[free[:] for _ in range(n)];pairs=[[] for _ in range(n)]
 for typ,p,x in c['clues']:
  if typ in BINARY:pairs[p].append((typ,x,0));pairs[x].append((typ,p,1))
  else:domains[p]=[v for v in domains[p] if unary(c,(typ,p,x),v)]
 sols=[];placed=[None]*n
 def dfs(ds,rows,cols):
  if len(sols)>=limit:return
  rem=[k for k in range(n) if placed[k] is None]
  if not rem:
   sols.append(placed[:]);return
  k=min(rem,key=lambda j:len(ds[j]))
  for v in ds[k]:
   if v[0] in rows or v[1] in cols:continue
   if any(placed[j] is not None and not (pair(c,t,placed[j],v) if rev else pair(c,t,v,placed[j])) for t,j,rev in pairs[k]):continue
   placed[k]=v;nd=ds[:]
   for j in rem:
    if j==k:continue
    nd[j]=[w for w in ds[j] if w[0]!=v[0] and w[1]!=v[1] and all((pair(c,t,w,v) if rev else pair(c,t,v,w)) for t,a,rev in pairs[k] if a==j)]
    if not nd[j]:break
   else:dfs(nd,rows|{v[0]},cols|{v[1]})
   placed[k]=None
 dfs(domains,set(),set());return sols
def transform(c):
 old=copy.deepcopy(c);sol=list(map(tuple,c['sol']));n=len(c['rooms']); changed=0
 rng=random.Random(70931+int(c['id']))
 counts=collections.Counter()
 for key,it in c['items'].items():
  p=tuple(map(int,key.split(',')));name=c['roomNames'][room(c,p)]
  blocked,walk=RULE[name];opts=walk if it in STAND else blocked
  # Keep a suitable existing item once, otherwise vary to avoid identical objects everywhere.
  if it in opts and counts[name,it]==0:new=it
  else:
   low=min(counts[name,x] for x in opts);new=rng.choice([x for x in opts if counts[name,x]==low])
  counts[name,new]+=1;c['items'][key]=new;changed+=new!=it
 free=[(r,k) for r in range(n) for k in range(n) if not item(c,(r,k)) or item(c,(r,k)) in STAND]
 types=set(c['items'].values());updated=[]
 for q in old['clues']:
  t,p,x=q
  if t not in ('on','next','notnext'):new=q
  else:
   opts=[y for y in sorted(types) if truth(c,(t,p,y),sol)]
   if not opts:
    # A true room statement remains a useful clue rather than mentioning absent objects.
    new=['room',p,room(c,sol[p])]
   else:
    base={v for v in free if unary(old,q,v)}
    def metric(y):
     mask={v for v in free if unary(c,(t,p,y),v)}
     return (len(base^mask),y!=x,y)
    new=[t,p,min(opts,key=metric)]
  if new not in updated:updated.append(new)
 c['clues']=updated
 assert all(truth(c,q,sol) for q in updated),(c['id'],updated,sol)
 additions=0
 while True:
  found=solve(c)
  if len(found)==1:
   assert found[0]==sol,(c['id'],found,sol);break
  assert found,(c['id'],'no solution')
  alt=next(x for x in found if x!=sol)
  candidates=[]
  for p,v in enumerate(sol):
   for t,x in [('room',room(c,v))]+[('on',y) for y in sorted(types&STAND)]+[('next',y) for y in sorted(types)]+[('notnext',y) for y in sorted(types)]+[('same' if room(c,v)==room(c,sol[j]) else 'diff',j) for j in range(n) if j!=p]+[('row',v[0]),('col',v[1])]:
    q=[t,p,x]
    if q not in c['clues'] and truth(c,q,sol) and not truth(c,q,alt):
     # Prefer indirect room/item clues; reserve direct coordinates for otherwise indistinguishable alternatives.
     priority={'next':0,'notnext':1,'same':2,'diff':2,'room':3,'on':4,'row':5,'col':5}[t]
     candidates.append((priority,q))
  assert candidates
  c['clues'].append(min(candidates,key=lambda x:x[0])[1]);additions+=1
  assert additions<=n*2
 if c['clues']!=old['clues']:c['clueRev']=int(c.get('clueRev',0))+1
 return changed,additions
def main():
 d=json.loads((ROOT/'cases.json').read_text());before=copy.deepcopy(d);assert set(d['roomIn'])<=set(RULE),set(d['roomIn'])-set(RULE)
 counts=collections.Counter()
 for c in d['cases']:
  changed,added=transform(c);counts['changed_items']+=changed;counts['changed_cases']+=bool(changed);counts['new_clues']+=added
  if int(c['id'])%200==0:print('checked',c['id'],flush=True)
  for key,it in c['items'].items():
   pos=tuple(map(int,key.split(',')));assert it in sum(RULE[c['roomNames'][room(c,pos)]],[])
 for old,new in zip(before['cases'],d['cases']):
  for key in ['id','rooms','sol','people','murderer','level']:assert old[key]==new[key]
  assert all((v in STAND)==(new['items'][k] in STAND) for k,v in old['items'].items())
 assert len(d['cases'])==1400
 compact=json.dumps(d,ensure_ascii=False,separators=(',',':'))
 (ROOT/'cases.json').write_text(compact)
 p=ROOT/'index.html';s=p.read_text();s=re.sub(r'(<script type="application/json" id="cd">).*?(</script>)',lambda m:m[1]+compact+m[2],s,count=1,flags=re.S)
 # The small fallback uses catalog cases, not obsolete independent puzzles.
 s=re.sub(r'let CASES=\[.*?\];\n',lambda m:'let CASES='+json.dumps(d['cases'][:3],ensure_ascii=False,separators=(',',':'))+';\n',s,count=1,flags=re.S)
 p.write_text(s)
 print('RESULT',dict(counts),'room types',len(RULE),'objects used',len({v for c in d['cases'] for v in c['items'].values()}))
if __name__=='__main__':main()
