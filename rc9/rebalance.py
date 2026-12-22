"""Rebuild RC8 clue sets deterministically while preserving identity, solution and room layout."""
import json,re,collections,random,runpy,copy
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]/'app/src/main/assets/game'
m=runpy.run_path(str(Path(__file__).with_name('room-items.py')))
truth=m['truth']; solve=m['solve']; room=m['room']; item=m['item']; STAND=m['STAND']; unary=m['unary']; RULE=m['RULE']
DIR={'above','leftof','row','col'}
PAIR={'same','diff','above','leftof'}
SEATS={'sofa','stuhl','sitzbank','klappsitz','hocker','sessel','bett','teppich','matte'}
def canonical(q):
 t,p,x=q
 return (t,min(p,x),max(p,x)) if t in {'same','diff'} else tuple(q)
def rework(c):
 sol=list(map(tuple,c['sol'])); n=len(sol); rng=random.Random(92673+c['id'])
 old=c['clues'][:]; olditems=c['items'].copy()
 # Add distinctly recognisable armchairs only in living environments and keep all obstacles.
 # Existing beds become usable. At most one extra bed/armchair per room, in a previously free tile.
 names={r:c['roomNames'][r] for r in c['roomNames']}
 added=set()
 for p,v in enumerate(sol):
  rid=room(c,v);name=names[rid];key=','.join(map(str,v));it=item(c,v)
  choices=RULE[name][1]
  if rid in added:continue
  # Encourage natural positional clues on actual solution tiles without moving anybody.
  desired='bett' if 'bett' in choices else 'sessel' if 'sessel' in choices else None
  if desired and it!=desired and (not it or it in STAND) and not any(x==desired and room(c,tuple(map(int,k.split(','))))==rid for k,x in c['items'].items()):
   if rng.random()<.70:
    c['items'][key]=desired;added.add(rid)
 # Replace some redundant living-room seats with armchairs for scene variety.
 for key,it in list(c['items'].items()):
  v=tuple(map(int,key.split(',')));rid=room(c,v);name=names[rid]
  if 'sessel' in RULE[name][1] and it in ('sofa','stuhl','hocker') and not any(x=='sessel' and room(c,tuple(map(int,k.split(','))))==rid for k,x in c['items'].items()) and rng.random()<.45:
   c['items'][key]='sessel'
 free=[(r,k) for r in range(n) for k in range(n) if not item(c,(r,k)) or item(c,(r,k)) in STAND]
 assert all(v in free for v in sol)
 types=sorted(set(c['items'].values()));rooms=sorted(names)
 # Retain true non-directional clues; remove inverse pair duplicates and tautologies.
 candidates=[]; seen=set()
 def add(q):
  key=canonical(q)
  if key in seen or not truth(c,q,sol):return
  t,p,x=q
  if t not in PAIR and all(unary(c,q,w) for w in free):return
  seen.add(key);candidates.append(q)
 for p,v in enumerate(sol):
  for t,x in [('room',room(c,v))]+[('notroom',r) for r in rooms if r!=room(c,v)]+[(t,x) for t in ('next','notnext','on','withitem','notwithitem') for x in types]+[('same' if room(c,v)==room(c,sol[j]) else 'diff',j) for j in range(p+1,n)]+[('corner',0),('notcorner',0),('row',v[0]),('col',v[1])]:
   add([t,p,x])
 # Start with previous useful facts, but restrict formula repetition.
 counts=collections.Counter(); by_person=collections.Counter(); kinds=collections.Counter(); keep=set()
 old_non_dir=[q for q in old if q[0] not in DIR];rng.shuffle(old_non_dir)
 valid={canonical(q):q for q in candidates}
 cap=max(2,(n+1)//2)
 for q in old_non_dir:
  t,p,x=q; key=canonical(q)
  if key not in valid or key in keep or counts[t]>=cap or by_person[p]>=3 or kinds[t,p]>=1:continue
  keep.add(key);counts[t]+=1;by_person[p]+=1;kinds[t,p]+=1
 c['clues']=[valid[k] for k in sorted(keep)]
 # Candidate selection checks actual alternate solutions, not surface wording.
 # Hard levels prefer relating people and furniture over revealing a specific cell.
 hard=n>=7
 rng.shuffle(candidates)
 while True:
  found=solve(c,limit=5)
  assert found,c['id']
  alts=[s for s in found if s!=sol]
  if not alts:break
  used={canonical(q) for q in c['clues']};counts=collections.Counter(q[0] for q in c['clues']); by_person=collections.Counter(q[1] for q in c['clues']);kinds=collections.Counter((q[0],q[1]) for q in c['clues'])
  def score(q):
   t,p,x=q
   if canonical(q) in used:return -10000
   eliminated=sum(not truth(c,q,a) for a in alts)
   if not eliminated:return -10000
   base={'next':4.3,'notnext':2.0,'same':4.2,'diff':3.5,'notroom':2.5,'withitem':3.7,'notwithitem':2.7,'corner':4.3,'notcorner':3.5,'room':1.4 if hard else 3.2,'on':4.4 if x in ('bett','sessel') else 3.4,'row':-35,'col':-35}[t]
   return eliminated*2.7+base-counts[t]*2.05-by_person[p]*.65-kinds[t,p]*3.8
  q=max(candidates,key=score);assert score(q)>-10000,(c['id'],found)
  c['clues'].append(q)
 # Remove logically redundant clues, starting with direct coordinates and repeated forms.
 # Keep a clue only when removing it would allow an alternative solution.
 pool=c['clues'][:]
 for q in sorted(pool,key=lambda q:(q[0] not in DIR,-sum(a[0]==q[0] for a in pool),q[0]=='on' and q[2] in ('bett','sessel'))):
  ix=c['clues'].index(q);c['clues'].pop(ix)
  if solve(c)!=[sol]:c['clues'].insert(ix,q)
 # Alternate forms and subjects in the final display; avoid adjacent repetitiveness.
 pool=c['clues'][:];rng.shuffle(pool);out=[]
 while pool:
  def priority(q):
   return (not out or q[0]!=out[-1][0],not out or q[1]!=out[-1][1],q[0] not in DIR)
  ix=max(range(len(pool)),key=lambda i:priority(pool[i]));out.append(pool.pop(ix))
 c['clues']=out;c['clueRev']=int(c.get('clueRev',0))+1
 return olditems!=c['items']
def main():
 d=json.loads((ROOT/'cases.json').read_text());before=copy.deepcopy(d);changes=0
 for i,c in enumerate(d['cases']):
  changes+=rework(c)
  if (i+1)%100==0:print('RC9 reworked',i+1,flush=True)
 counts=collections.Counter(); prev=collections.Counter(); furniture=collections.Counter(); perlevel=collections.defaultdict(collections.Counter)
 for a,c in zip(before['cases'],d['cases']):
  for key in ('sol','people','rooms','murderer','id','level'):assert a[key]==c[key],(c['id'],key)
  sol=list(map(tuple,c['sol']));assert all(truth(c,q,sol) for q in c['clues'])
  assert solve(c)==[sol],c['id']
  assert len({canonical(q) for q in c['clues']})==len(c['clues'])
  for key,it in c['items'].items():
   assert it in sum(RULE[c['roomNames'][room(c,tuple(map(int,key.split(','))))]],[])
  for q in c['clues']:
   if q[0]=='on':
    assert q[2] in STAND and item(c,sol[q[1]])==q[2];furniture[q[2]]+=1
  counts.update(q[0] for q in c['clues']);prev.update(q[0] for q in a['clues']);perlevel[c['level']].update(q[0] for q in c['clues'])
 assert len(d['cases'])==1400
 print('BEFORE',prev,'AFTER',counts,'ON',furniture,'changed scenes',changes,flush=True)
 print('BY LEVEL',dict(perlevel),flush=True)
 compact=json.dumps(d,ensure_ascii=False,separators=(',',':'));(ROOT/'cases.json').write_text(compact)
 p=ROOT/'index.html';s=p.read_text();s=re.sub(r'(<script type="application/json" id="cd">).*?(</script>)',lambda m:m[1]+compact+m[2],s,count=1,flags=re.S)
 s=re.sub(r'let CASES=\[.*?\];\n',lambda m:'let CASES='+json.dumps(d['cases'][:3],ensure_ascii=False,separators=(',',':'))+';\n',s,count=1,flags=re.S)
 p.write_text(s)
if __name__=='__main__':main()
