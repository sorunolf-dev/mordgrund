from pathlib import Path
import base64,json,mimetypes
src=Path('MordgrundAndroid/app/src/main/assets/game')
s=(src/'index.html').read_text()
def uri(p):return 'data:'+mimetypes.guess_type(p.name)[0]+';base64,'+base64.b64encode(p.read_bytes()).decode()
asset={str(p.relative_to(src)):uri(p) for p in (src/'art').rglob('*.webp')}
asset['sorunolf.png']=uri(src/'sorunolf.png')
css=(src/'design.css').read_text().replace('art/title-cover-rc9.webp',asset['art/title-cover-rc9.webp'])
s=s.replace('<link rel="stylesheet" href="design.css">','<style>'+css+'</style>')
s=s.replace('src="art/lupe.webp"','src="'+asset['art/lupe.webp']+'"').replace('src="art/title-cover-rc9.webp"','src="'+asset['art/title-cover-rc9.webp']+'"').replace('src="sorunolf.png"','src="'+asset['sorunolf.png']+'"')
s=s.replace("url('art/floors/${material[a]}.webp')","url('${ASSET('art/floors/'+material[a]+'.webp')}')")
s=s.replace('return "art/avatars/"+AVATAR_ART[portraitAssignments(cs)[k]].id+".webp"','return ASSET("art/avatars/"+AVATAR_ART[portraitAssignments(cs)[k]].id+".webp")')
s=s.replace('src="art/${it}.webp"','src="${ASSET(\'art/\'+it+\'.webp\')}"').replace('src="art/${k}.webp"','src="${ASSET(\'art/\'+k+\'.webp\')}"')
translations={p.stem[5:]:json.loads(p.read_text()) for p in src.glob('lang-*.json')}
def j(x):return json.dumps(x,ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
s=s.replace('</head>','<script>const ART_DATA='+j(asset)+';const ASSET=k=>ART_DATA[k]||k;const LANG_DATA='+j(translations)+';</script></head>',1)
s=s.replace('fetch("lang-"+LANG+".json").then(r=>{if(!r.ok)throw 0;return r.json()})','Promise.resolve(LANG_DATA[LANG])')
for name in ['rechtliches.html','datenloeschung.html','datenschutz.html']:
 s=s.replace('href="'+name+'"','href="'+uri(src/name)+'"')
s=s.replace('const WEB=!NATIVE_ANDROID&&','const WEB=false&& !NATIVE_ANDROID&&')
out=Path('/mnt/data/Mordgrund_RC11_Browsertest.html');out.write_text(s)
print(out,out.stat().st_size)
