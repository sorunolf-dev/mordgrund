from pathlib import Path
import copy,json,re
root=Path('MordgrundAndroid/app/src/main/assets/game')
base=json.loads((root/'lang-en.json').read_text())
langs=['ja','ko','id','hi','th','vi','ar','uk']
native=['日本語','한국어','Bahasa Indonesia','हिन्दी','ไทย','Tiếng Việt','العربية','Українська']
locales=['ja-JP','ko-KR','id-ID','hi-IN','th-TH','vi-VN','ar-SA','uk-UA']
roomfmt=['「{r}」に','{r}에','di ruang {r}','{r} में','ใน{r}','trong phòng {r}','في غرفة «{r}»','у приміщенні «{r}»']
themes_fallback=['捜査','수사','Penyelidikan','जाँच','การสืบสวน','Điều tra','التحقيق','Розслідування']
tbl={}
for name in ['rooms','items','clues','on','ui','extra','themes','special_titles','storyphrases']:
 rows=[l.split('|') for l in Path('rc11',name+'.tsv').read_text().splitlines() if l]
 assert all(len(x)==9 for x in rows),name
 assert len({x[0] for x in rows})==len(rows),name
 tbl[name]=rows
uikeys=list(base['ui'])
for i,(lang,loc) in enumerate(zip(langs,locales),1):
 d=copy.deepcopy(base);d['locale']=loc
 def table(name):return {r[0]:r[i] for r in tbl[name]}
 localized={uikeys[int(k)]:v for k,v in table('ui').items()}
 d['ui'].update(localized)
 d['ui'].update(table('extra'))
 d['preview']=table('extra')
 d['rooms']={k:[v,roomfmt[i-1].replace('{r}',v)] for k,v in table('rooms').items()}
 assert set(d['rooms'])==set(base['rooms'])
 d['items']=table('items');d['next']=table('items');d['on']=table('on');d['clue']=table('clues')
 for name in ['items','next','on','clue']:assert set(d[name])==set(base[name]),(lang,name)
 for k,v in d['clue'].items():assert set(re.findall(r'\{[^}]+\}',v))==set(re.findall(r'\{[^}]+\}',base['clue'][k])),(lang,k)
 d['storyPreview']={'themes':table('themes'),'title':table('storyphrases')['title'],'basic':table('storyphrases')['basic'],'original':table('storyphrases')['original'],'fallback':themes_fallback[i-1],'specialTitles':table('special_titles')}
 d['translationStatus']='preview-core; extended flavor text and legal material in English'
 d['localizedUIKeys']=list(localized)+list(table('extra'))
 (root/f'lang-{lang}.json').write_text(json.dumps(d,ensure_ascii=False,separators=(',',':')))
# Add current critical rules to English and existing language files, not outdated RC10 copy.
p=root/'index.html';h=p.read_text()
new_rule=next(k for k in table('extra') if k.startswith('Solo:'))
english_rule="Solo: 3 free hints daily, at most 1 per case. More hints via optional ads or purchases. Always ad-free: 2 additional daily paid hints and 20 bonus hints once. Detective pass: 5 additional daily paid hints. Duels give each player 1 hint per round. All RC11 purchase offers are free simulations."
critical={
'en':['3 free hints daily · at most 1 per case.','No free hint is available for this case. Get 3 free hints per day, at most 1 per case. More hints via test video or the test shop.',english_rule],
'es':['3 pistas gratis al día · máximo 1 por caso.','No quedan pistas gratis para este caso. Hay 3 al día, máximo 1 por caso. Consigue más con el vídeo o la tienda de prueba.','Juego individual: 3 pistas gratis al día, máximo 1 por caso. Más mediante anuncios opcionales o compras. Sin anuncios: 2 adicionales al día y 20 una vez. Pase: 5 adicionales al día. En duelos, 1 por jugador y ronda. Las compras RC11 son simulaciones gratuitas.'],
'fr':['3 indices gratuits par jour · 1 maximum par affaire.','Plus d’indice gratuit pour cette affaire. 3 par jour, maximum 1 par affaire. D’autres via une vidéo ou la boutique de test.','Solo : 3 indices gratuits par jour, maximum 1 par affaire. Plus via publicité facultative ou achat. Sans publicité : 2 supplémentaires par jour et 20 une fois. Pass : 5 supplémentaires par jour. Duel : 1 par joueur et par manche. Les achats RC11 sont des simulations gratuites.'],
'it':['3 aiuti gratuiti al giorno · al massimo 1 per caso.','Non ci sono altri aiuti gratuiti per questo caso. 3 al giorno, massimo 1 per caso. Altri tramite video o negozio di prova.','Singolo: 3 aiuti gratuiti al giorno, massimo 1 per caso. Altri tramite pubblicità facoltativa o acquisto. Senza pubblicità: 2 in più al giorno e 20 una tantum. Pass: 5 in più al giorno. Duelli: 1 a testa per turno. Gli acquisti RC11 sono simulazioni gratuite.'],
'pt':['3 dicas gratuitas por dia · no máximo 1 por caso.','Não há mais dica gratuita neste caso. 3 por dia, máximo de 1 por caso. Mais pelo vídeo ou loja de teste.','Solo: 3 dicas gratuitas por dia, máximo 1 por caso. Mais por anúncios opcionais ou compras. Sem anúncios: 2 extras por dia e 20 uma vez. Passe: 5 extras por dia. Duelo: 1 por jogador por rodada. Compras RC11 são simulações gratuitas.'],
'nl':['3 gratis hints per dag · maximaal 1 per zaak.','Geen gratis hint meer voor deze zaak. 3 per dag, maximaal 1 per zaak. Meer via testvideo of testwinkel.','Solo: 3 gratis hints per dag, maximaal 1 per zaak. Meer via vrijwillige reclame of aankoop. Advertentievrij: 2 extra per dag en eenmalig 20. Pas: 5 extra per dag. Duels: 1 per speler per ronde. RC11-aankopen zijn gratis simulaties.'],
'pl':['3 darmowe wskazówki dziennie · maksymalnie 1 na sprawę.','Brak darmowej wskazówki w tej sprawie. 3 dziennie, maksymalnie 1 na sprawę. Więcej przez film lub sklep testowy.','Solo: 3 darmowe wskazówki dziennie, maksymalnie 1 na sprawę. Więcej przez dobrowolne reklamy lub zakup. Bez reklam: 2 dodatkowe dziennie i 20 jednorazowo. Karnet: 5 dodatkowych dziennie. Pojedynek: 1 na gracza na rundę. Zakupy RC11 to darmowe symulacje.'],
'tr':['Günde 3 ücretsiz ipucu · vaka başına en fazla 1.','Bu vaka için ücretsiz ipucu kalmadı. Günde 3, vaka başına en fazla 1. Daha fazlası test videosu veya mağazasında.','Tek oyuncu: günde 3 ücretsiz ipucu, vaka başına en fazla 1. Daha fazlası isteğe bağlı reklam veya satın alımla. Reklamsız: günde 2 ekstra ve bir defalık 20. Geçiş: günde 5 ekstra. Düello: tur başına oyuncu başına 1. RC11 satın alımları ücretsiz simülasyondur.'],
'zh':['每天3个免费提示 · 每案最多1个。','本案已无免费提示。每天3个，每案最多1个。通过测试视频或商店获得更多。','单人：每天3个免费提示，每案最多1个。额外提示通过自愿观看广告或购买。永久免广告：每天额外2个及一次性20个。侦探通行证每天额外5个。对决每人每轮1个。RC11购买均为免费模拟。']
}
keys=['3 Gratis-Tipps täglich · höchstens 1 je Fall.','Für diesen Fall ist kein Gratis-Tipp mehr verfügbar. Pro Tag gibt es 3 Gratis-Tipps, maximal 1 pro Fall. Weitere Tipps per Testvideo oder im Testshop.',new_rule]
for lg,vals in critical.items():
 path=root/f'lang-{lg}.json';d=json.loads(path.read_text());d['ui'].update(dict(zip(keys,vals)));path.write_text(json.dumps(d,ensure_ascii=False,separators=(',',':')))
# Add eight languages to picker, not just files.
h=h.replace('zh:"中文"};', 'zh:"中文",'+','.join(f'{lg}:"{nm}"' for lg,nm in zip(langs,native))+'};',1)
h=h.replace('const P=(de,en)=>LANG==="de"?de:en;', 'const P=(de,en)=>LANG==="de"?de:((TR.preview&&TR.preview[de])||(TR.ui&&TR.ui[de])||en);')
h=h.replace('zh:"游戏菜单"}[LANG]||"Menu"','zh:"游戏菜单"}[LANG]||L("Spielmenü")')
h=h.replace('document.documentElement.lang=LANG;','document.documentElement.lang=LANG;document.documentElement.dir=LANG==="ar"?"rtl":"ltr";')
h=h.replace('if(c.special){x.title=c.title_en||c.title;x.story=c.story_en||c.story;return x}', '''if(c.special){x.title=c.title_en||c.title;x.story=c.story_en||c.story;
    if(TR.storyPreview){x._originalTitle=x.title;x._originalStory=x.story;x.title=TR.storyPreview.specialTitles[c.id]||x.title;x.story=TR.storyPreview.basic.replace("{v}",x.people[0]).replace("{n}",x.people.length-1)}
    return x}''')
h=h.replace('  return x;\n}\nconst femP=', '''  if(TR.storyPreview){const sp=TR.storyPreview;x._originalTitle=x.title;x._originalStory=x.story;
    x.title=sp.title.replace("{id}",Number.isInteger(c.id)?c.id+1:"").replace("{v}",x.people[0]).replace("{theme}",sp.themes[c.s?.[0]]||sp.fallback);
    x.story=sp.basic.replace("{v}",x.people[0]).replace("{n}",x.people.length-1)}
  return x;
}
const femP=''',1)
h=h.replace('<p class="story" id="story"></p>','<p class="story" id="story"></p><details class="original-story" id="story-original" hidden><summary id="story-original-label"></summary><b id="story-original-title"></b><p id="story-original-text"></p></details>',1)
h=h.replace('$("story").textContent=cs.story;','''$("story").textContent=cs.story;const original=$("story-original");original.hidden=!cs._originalStory;original.open=false;if(cs._originalStory){$("story-original-label").textContent=TR.storyPreview.original;$("story-original-title").textContent=cs._originalTitle;$("story-original-text").textContent=cs._originalStory;}''',1)
# Add bidirectional isolation for Latin names interpolated in Arabic clues; logic uses the same cells.
h=h.replace('function clueTr(c,cs){const[t,p,x]=c,K=TR.clue,o=k=>cs.people[k];','function clueTr(c,cs){const[t,p,x]=c,K=TR.clue,iso=v=>LANG==="ar"?"\\u2068"+v+"\\u2069":v,o=k=>iso(cs.people[k]);')
h=h.replace('s=s.replace("{n}",cs.people[p]+(p===0?', 's=s.replace("{n}",iso(cs.people[p])+(p===0?')
p.write_text(h)
css=root/'design.css';css.write_text(css.read_text()+'''
/* RC11 additional languages: keep coordinate geometry invariant in RTL. */
html[dir="rtl"] .board,html[dir="rtl"] .board-view,html[dir="rtl"] .solved-board{direction:ltr}
html[dir="rtl"] .board .tok,html[dir="rtl"] .board .note-grid{direction:ltr}
html[dir="rtl"] ol.clues li{padding-left:6px;padding-right:44px}
html[dir="rtl"] ol.clues li::before{left:auto;right:12px}
html[dir="rtl"] .card .opts button,html[dir="rtl"] .mode button{text-align:right}
html[dir="rtl"] .card .row,html[dir="rtl"] .shop-top{direction:rtl}
html[dir="rtl"] .timer,html[dir="rtl"] .stats b{direction:ltr;unicode-bidi:isolate}
html[dir="rtl"] .bar #prev,html[dir="rtl"] .bar #next{transform:scaleX(-1)}
.original-story{font-size:.85em;margin:4px 0 8px;padding:4px 8px}
.original-story[hidden]{display:none!important}.original-story p{margin:4px 0;text-align:start}
.original-story b,.original-story p{direction:ltr;unicode-bidi:isolate}
html:not([lang="de"]) button{overflow-wrap:anywhere;white-space:normal}
''')
sw=root/'sw.js';t=sw.read_text().replace('mordgrund-preview-rc10','mordgrund-preview-rc11')
t=t.replace('const allowed=new Set','FILES.push('+','.join(f'"lang-{lg}.json"' for lg in langs)+');\nconst allowed=new Set')
sw.write_text(t)
print('Integrated',len(langs),'additional preview languages, each with',len(tbl['rooms']),'rooms,',len(tbl['items']),'items,',len(tbl['clues']),'clue types and',len(tbl['ui'])+len(tbl['extra']),'translated UI entries.')
