from pathlib import Path
p=Path('MordgrundAndroid/app/src/main/assets/game/index.html')
h=p.read_text()
def repl(a,b):
 global h
 assert h.count(a)==1,(a[:80],h.count(a))
 h=h.replace(a,b,1)
repl('skin:false,theme:"classic",rewardDate:', 'skin:false,theme:"classic",themeChosen:false,rewardDate:')
repl('d.theme=["classic","midnight","gold"].includes(raw.theme)?raw.theme:"classic";','''d.theme=["classic","midnight","gold"].includes(raw.theme)?raw.theme:"classic";
 d.themeChosen=raw.themeChosen===true;
 // Old previews only unlocked the skin. Activate it once for those existing purchases.
 if(d.skin&&!d.themeChosen&&d.theme==="classic")d.theme="gold";''')
repl('function applyDemoTheme(){document.body.dataset.detectiveTheme=currentTheme()}','''function applyDemoTheme(){document.body.dataset.detectiveTheme=currentTheme()}
function applySavedDemoTheme(){const d=demoState();if(d.skin&&!d.themeChosen){d.themeChosen=true;demoSave(d)}applyDemoTheme()}''')
repl('case "skin":d.skin=true;break;', 'case "skin":if(d.skin)return;d.skin=true;d.theme="gold";d.themeChosen=true;break;')
repl('case "theme-classic":d.theme="classic";break;', 'case "theme-classic":d.theme="classic";d.themeChosen=true;break;')
repl('case "theme-midnight":if(passActive(d))d.theme="midnight";break;', 'case "theme-midnight":if(!passActive(d))return;d.theme="midnight";d.themeChosen=true;break;')
repl('case "theme-gold":if(d.skin)d.theme="gold";break;', 'case "theme-gold":if(!d.skin)return;d.theme="gold";d.themeChosen=true;break;')
repl('boostPassWeek(d);applyDemoTheme();hintLabel();demoShop()','''boostPassWeek(d);applyDemoTheme();hintLabel();
 if(action==="skin"||action.startsWith("theme-")){
   $("ov").classList.remove("on");
   if(action==="skin")toast(P("Goldene Akte aktiviert!","Golden dossier activated!"));
   if(LOADED)$("board-view").scrollIntoView({block:"start",behavior:"smooth"});
   return
 }
 demoShop()''')
repl('Exklusives Spielfeld-Design (Kosmetik)","Exclusive cosmetic board theme','Goldener Rahmen, Messingwände und goldene Raumschilder. Wird sofort aktiviert.","Golden frame, brass walls and gold room labels. Activates immediately.')
repl('SKIN_PRICE,"skin",d.skin)}','SKIN_PRICE,"skin",d.skin)}')
# Owned is not necessarily active; label reflects selection, and switching is separate.
repl('owned?P("Aktiv","Active"):P("Testen","Try free")','owned?(action==="skin"?P("Freigeschaltet","Unlocked"):P("Aktiv","Active")):P("Testen","Try free")')
repl('skin:false,theme:"classic"});demoSave(x);','skin:false,theme:"classic",themeChosen:false});demoSave(x);')
repl('trStatic();fxUi();musicUi();applyDemoTheme();boostPassWeek(demoState());','trStatic();fxUi();musicUi();applySavedDemoTheme();boostPassWeek(demoState());')
p.write_text(h)
css=p.with_name('design.css')
s=css.read_text()+'''
/* Goldene Akte: a clearly visible decorative board, never a change to puzzle data.
   Use color/inset decoration, not a thicker wall, to keep mobile geometry unchanged. */
body[data-detective-theme=gold] .board-view{
 background:linear-gradient(135deg,#7b4e14 0%,#f0d484 30%,#90621e 61%,#f8e4a0 82%,#7b4e14 100%);
 box-shadow:0 0 0 1px #684211,inset 0 0 0 1px #ffe5a0;
}
body[data-detective-theme=gold] .board{
 border-color:#c4953a;
 box-shadow:0 0 0 1px #553511,inset 0 0 0 1px #fff1bc;
}
body[data-detective-theme=gold] .board .cell{
 border-color:#886a3e80;
 --room-wall:3px solid #6b4818;
}
body[data-detective-theme=gold] .board .cell::before{
 background:linear-gradient(145deg,#ffe6a228,transparent 58%,#663d201b);
}
body[data-detective-theme=gold] .board .room-label{
 background:linear-gradient(135deg,#fff1bc,#dfbb64);
 color:#39260e;box-shadow:0 0 0 1px #74501d,0 1px 2px #33220d66;
}
body[data-detective-theme=gold] .room-key{
 background:#403420;border-color:#c79b42;
}
body[data-detective-theme=gold] .room-key-title{color:#ffe6a2}
body[data-detective-theme=gold] .board .cell.hint{
 box-shadow:inset 0 0 0 3px #fff,inset 0 0 0 6px var(--acc);
}
body[data-detective-theme=gold] .board .cell.clash{box-shadow:inset 0 0 0 3px var(--red)}
body[data-detective-theme=gold] .solved-board .cell{--room-wall:2px solid #6b4818}
@media(max-width:600px){
 body[data-detective-theme=gold] .board .cell{--room-wall:2.5px solid #6b4818}
 body[data-detective-theme=gold] .solved-board .cell,
 body[data-detective-theme=gold] section.large-board .board .cell{--room-wall:2px solid #6b4818}
}
'''
css.write_text(s)
with css.open('a') as f:f.write("""\nbody[data-detective-theme=gold] .board .cell.bt{border-top:var(--room-wall)}
body[data-detective-theme=gold] .board .cell.bb{border-bottom:var(--room-wall)}
body[data-detective-theme=gold] .board .cell.bl{border-left:var(--room-wall)}
body[data-detective-theme=gold] .board .cell.br{border-right:var(--room-wall)}
@media(max-width:700px){body[data-detective-theme=gold] section.large-board .board .cell{--room-wall:2px solid #6b4818}}
""")

from pathlib import Path
import json,re
root=Path('MordgrundAndroid/app/src/main/assets/game')
# All 17 non-German languages: new design purchase and state labels.
keys=['Goldene Akte aktiviert!','Goldener Rahmen, Messingwände und goldene Raumschilder. Wird sofort aktiviert.','Freigeschaltet','Goldene Akte','Gold']
gold={
'en':['Golden dossier activated!','Golden frame, brass walls and gold room labels. Activates immediately.','Unlocked','Golden dossier','Gold'],
'es':['¡Expediente dorado activado!','Marco dorado, paredes de latón y rótulos dorados. Se activa al instante.','Desbloqueado','Expediente dorado','Oro'],
'fr':['Dossier d’or activé !','Cadre doré, murs en laiton et étiquettes dorées. Activation immédiate.','Débloqué','Dossier d’or','Or'],
'it':['Fascicolo dorato attivato!','Cornice dorata, pareti in ottone ed etichette dorate. Attivazione immediata.','Sbloccato','Fascicolo dorato','Oro'],
'pt':['Dossiê dourado ativado!','Moldura dourada, paredes de latão e placas douradas. Ativação imediata.','Desbloqueado','Dossiê dourado','Ouro'],
'nl':['Gouden dossier geactiveerd!','Gouden lijst, messing muren en gouden kamerlabels. Direct actief.','Ontgrendeld','Gouden dossier','Goud'],
'pl':['Złote akta aktywowane!','Złota rama, mosiężne ściany i złote nazwy pokoi. Aktywacja natychmiastowa.','Odblokowano','Złote akta','Złoto'],
'tr':['Altın dosya etkinleştirildi!','Altın çerçeve, pirinç duvarlar ve altın oda etiketleri. Hemen etkinleşir.','Kilidi açıldı','Altın dosya','Altın'],
'zh':['黄金档案已启用！','金色边框、黄铜色墙壁和金色房间标签。立即启用。','已解锁','黄金档案','金色'],
'ja':['金の事件ファイルを有効にしました！','金色の枠、真鍮色の壁、金色の部屋ラベル。すぐに適用されます。','解除済み','金の事件ファイル','ゴールド'],
'ko':['황금 사건 파일 활성화!','금색 테두리, 황동색 벽, 금색 방 이름표. 즉시 적용됩니다.','잠금 해제됨','황금 사건 파일','금색'],
'id':['Berkas emas diaktifkan!','Bingkai emas, dinding warna kuningan dan label ruang emas. Langsung aktif.','Terbuka','Berkas emas','Emas'],
'hi':['स्वर्ण फ़ाइल सक्रिय हो गई!','सुनहरी चौखट, पीतल रंग की दीवारें और सुनहरे कमरे के लेबल। तुरंत सक्रिय।','अनलॉक','स्वर्ण फ़ाइल','सुनहरा'],
'th':['เปิดใช้แฟ้มทองคำแล้ว!','กรอบสีทอง ผนังสีทองเหลือง และป้ายชื่อห้องสีทอง เปิดใช้ทันที','ปลดล็อกแล้ว','แฟ้มทองคำ','สีทอง'],
'vi':['Đã kích hoạt hồ sơ vàng!','Khung vàng, tường màu đồng thau và nhãn phòng màu vàng. Áp dụng ngay.','Đã mở khóa','Hồ sơ vàng','Vàng'],
'ar':['تم تفعيل الملف الذهبي!','إطار ذهبي وجدران بلون النحاس الأصفر وتسميات غرف ذهبية. يُفعّل فورًا.','تم الفتح','الملف الذهبي','ذهبي'],
'uk':['Золоту справу активовано!','Золота рамка, латунні стіни й золоті назви кімнат. Активується відразу.','Розблоковано','Золота справа','Золото']
}
# Tutorial: translation of the actual German RC11 rules and step positions.
tutorial={
'ja':[
'ようこそMordgrundへ！ 犠牲者と容疑者を間取り図の正しい位置に置き、犯人を見つけましょう。',
'各行と各列に1人ずつ配置します。太線は部屋の壁です。ベッド、テーブル、暖炉などの上には置けません。椅子、ソファ、じゅうたんの上には置けます。「隣」は同じ部屋の上下左右に接するマスです。',
'手掛かり1：Annaはソファに座っていました。ソファは1つだけです。Annaをタップして右上のソファをタップしましょう。',
'手掛かり2：Benはテーブルのすぐ隣にいました。同じ部屋に空きマスが2つありますが、最上段にはAnnaがいます。Benをもう一方の空きマスに置きましょう。',
'3行目と4行目、中央の2列が空いています。植物が1マスを塞ぐので、残りは2マスです。手掛かり3：OttoはClaraより上にいました。犠牲者を上のマスに置きましょう。',
'最後の空きマスにClaraを置きましょう。',
'全員を正しく配置できました！ 犯人は犠牲者と同じ部屋にいた唯一の人物です。'],
'ko':[
'Mordgrund에 오신 것을 환영합니다! 피해자와 용의자를 평면도의 올바른 위치에 배치하여 범인을 찾아보세요.',
'각 행과 열에 정확히 한 명씩 배치합니다. 굵은 선은 방의 벽입니다. 침대, 탁자, 벽난로 위에는 배치할 수 없지만 의자, 소파, 카펫 위에는 가능합니다. 옆은 같은 방에서 상하좌우로 바로 붙은 칸을 뜻합니다.',
'단서 1: Anna는 소파에 앉아 있었습니다. 소파는 하나뿐입니다. Anna를 누른 뒤 오른쪽 위 소파를 누르세요.',
'단서 2: Ben은 탁자 바로 옆에 있었습니다. 같은 방에 빈칸 두 개가 있지만 맨 위 행에는 Anna가 있습니다. Ben을 다른 빈칸에 배치하세요.',
'3행과 4행, 가운데 두 열이 비어 있습니다. 식물이 한 칸을 막고 있어 두 자리만 남습니다. 단서 3: Otto는 Clara보다 위에 있었습니다. 피해자를 위쪽 칸에 배치하세요.',
'마지막 빈칸에 Clara를 배치하세요.',
'모두 올바른 자리에 있습니다! 범인은 피해자와 같은 방에 있던 유일한 사람입니다.'],
'id':[
'Selamat datang di Mordgrund! Tempatkan korban dan para tersangka dengan benar pada denah untuk menemukan pelakunya.',
'Setiap baris dan kolom berisi tepat satu orang. Garis tebal adalah dinding ruangan. Orang tidak boleh berdiri di atas ranjang, meja atau perapian, tetapi boleh berada di kursi, sofa dan karpet. Di sebelah berarti petak yang berbatasan langsung dalam ruangan yang sama, bukan diagonal.',
'Petunjuk 1: Anna duduk di sofa. Hanya ada satu sofa. Ketuk Anna, lalu sofa di kanan atas.',
'Petunjuk 2: Ben berada tepat di sebelah meja. Ada dua petak bebas di sebelah meja dalam ruangan yang sama, tetapi Anna sudah berada di baris teratas. Tempatkan Ben di petak lainnya.',
'Baris 3 dan 4 serta dua kolom tengah masih kosong. Tanaman menghalangi satu petak sehingga tersisa dua tempat. Petunjuk 3: Otto berada di atas Clara. Tempatkan korban di petak atas.',
'Tempatkan Clara pada petak kosong terakhir.',
'Semua orang sudah tepat! Pelaku adalah satu-satunya orang yang berada di ruangan yang sama dengan korban.'],
'hi':[
'Mordgrund में आपका स्वागत है! नक्शे पर पीड़ित और संदिग्धों को सही जगह रखकर अपराधी का पता लगाएँ।',
'हर पंक्ति और हर स्तंभ में ठीक एक व्यक्ति होगा। मोटी रेखाएँ कमरों की दीवारें हैं। बिस्तर, मेज़ और अंगीठी पर कोई नहीं खड़ा हो सकता, लेकिन कुर्सी, सोफ़े और कालीन पर हो सकता है। बगल में यानी उसी कमरे में सीधे सटा हुआ खाना, तिरछा नहीं।',
'संकेत 1: Anna सोफ़े पर बैठी थी। केवल एक सोफ़ा है। पहले Anna, फिर ऊपर दाईं ओर के सोफ़े को छुएँ।',
'संकेत 2: Ben मेज़ के ठीक बगल में था। उसी कमरे में मेज़ से सटे दो खाने खाली हैं, लेकिन सबसे ऊपर की पंक्ति में Anna है। Ben को दूसरे खाली खाने में रखें।',
'पंक्तियाँ 3 और 4 तथा बीच के दोनों स्तंभ खाली हैं। पौधा एक खाना रोकता है, इसलिए दो जगह बचती हैं। संकेत 3: Otto, Clara से ऊपर था। पीड़ित को ऊपर वाले खाने में रखें।',
'Clara को आखिरी खाली खाने में रखें।',
'सभी सही जगह पर हैं! अपराधी वही एक व्यक्ति था जो पीड़ित के साथ उसी कमरे में था।'],
'th':[
'ยินดีต้อนรับสู่ Mordgrund! วางผู้เสียชีวิตและผู้ต้องสงสัยลงในตำแหน่งที่ถูกต้องบนแผนผังเพื่อหาฆาตกร',
'แต่ละแถวและแต่ละคอลัมน์ต้องมีคนหนึ่งคนพอดี เส้นหนาคือผนังห้อง ห้ามวางคนบนเตียง โต๊ะ หรือเตาผิง แต่วางบนเก้าอี้ โซฟา และพรมได้ ข้างๆ หมายถึงช่องที่ติดกันในห้องเดียวกัน ไม่ใช่แนวทแยง',
'คำใบ้ 1: Anna นั่งอยู่บนโซฟา มีโซฟาเพียงตัวเดียว แตะ Anna แล้วแตะโซฟาด้านขวาบน',
'คำใบ้ 2: Ben อยู่ติดกับโต๊ะ ในห้องเดียวกันมีช่องว่างข้างโต๊ะสองช่อง แต่ Anna อยู่ในแถวบนสุดแล้ว วาง Ben ในอีกช่องหนึ่ง',
'แถว 3 และ 4 รวมทั้งสองคอลัมน์กลางยังว่าง ต้นไม้กั้นหนึ่งช่องจึงเหลือสองตำแหน่ง คำใบ้ 3: Otto อยู่เหนือ Clara วางผู้เสียชีวิตในช่องด้านบน',
'วาง Clara ในช่องว่างสุดท้าย',
'ทุกคนอยู่ถูกตำแหน่งแล้ว! ฆาตกรคือคนเดียวที่อยู่ในห้องเดียวกับผู้เสียชีวิต'],
'vi':[
'Chào mừng đến Mordgrund! Đặt nạn nhân và các nghi phạm vào đúng vị trí trên sơ đồ để tìm ra hung thủ.',
'Mỗi hàng và mỗi cột có đúng một người. Đường đậm là tường ngăn phòng. Không ai đứng trên giường, bàn hay lò sưởi, nhưng có thể đứng trên ghế, sofa và thảm. Ở cạnh nghĩa là ô liền kề theo hàng hoặc cột trong cùng một phòng, không phải đường chéo.',
'Manh mối 1: Anna ngồi trên sofa. Chỉ có một chiếc sofa. Chạm Anna rồi chạm sofa phía trên bên phải.',
'Manh mối 2: Ben đứng ngay cạnh bàn. Có hai ô trống cạnh bàn trong cùng một phòng, nhưng Anna đã ở hàng trên cùng. Đặt Ben vào ô còn lại.',
'Hàng 3 và 4 cùng hai cột giữa vẫn trống. Cây chặn một ô nên chỉ còn hai vị trí. Manh mối 3: Otto ở phía trên Clara. Đặt nạn nhân vào ô phía trên.',
'Đặt Clara vào ô trống cuối cùng.',
'Mọi người đã ở đúng vị trí! Hung thủ là người duy nhất ở cùng phòng với nạn nhân.'],
'ar':[
'مرحبًا بك في Mordgrund! ضع الضحية والمشتبه بهم في أماكنهم الصحيحة على المخطط لتكتشف القاتل.',
'في كل صف وكل عمود شخص واحد بالضبط. الخطوط السميكة جدران الغرف. لا يجوز وضع الأشخاص على الأسرّة والطاولات والمدافئ، لكن يجوز وضعهم على الكراسي والأرائك والسجاد. بجانب يعني خانة ملاصقة في الغرفة نفسها أفقيًا أو عموديًا، لا قطريًا.',
'الدليل 1: كانت Anna جالسة على أريكة. توجد أريكة واحدة فقط. اضغط على Anna ثم على الأريكة أعلى اليمين.',
'الدليل 2: كان Ben بجانب الطاولة مباشرة. توجد خانتان فارغتان بجوار الطاولة في الغرفة نفسها، لكن Anna في الصف العلوي. ضع Ben في الخانة الأخرى.',
'الصفان 3 و4 والعمودان الأوسطان فارغان. يحجب النبات خانة واحدة، فيتبقى مكانان. الدليل 3: كان Otto أعلى من Clara. ضع الضحية في الخانة العليا.',
'ضع Clara في آخر خانة فارغة.',
'الجميع في الأماكن الصحيحة! القاتل هو الشخص الوحيد الذي كان في الغرفة نفسها مع الضحية.'],
'uk':[
'Вітаємо в Mordgrund! Розставте жертву та підозрюваних на правильні місця на плані, щоб знайти вбивцю.',
'У кожному рядку й стовпці має бути рівно одна людина. Товсті лінії — стіни кімнат. Не можна ставити людей на ліжка, столи чи каміни, але можна на стільці, дивани й килими. Поруч означає суміжну клітинку в тій самій кімнаті, не по діагоналі.',
'Підказка 1: Anna сиділа на дивані. Диван лише один. Торкніться Anna, а потім дивана вгорі праворуч.',
'Підказка 2: Ben стояв безпосередньо поруч зі столом. Біля столу в тій самій кімнаті є дві вільні клітинки, але у верхньому рядку вже Anna. Поставте Ben в іншу клітинку.',
'Рядки 3 і 4 та два середні стовпці порожні. Рослина блокує одну клітинку, тож лишаються два місця. Підказка 3: Otto був вище за Clara. Поставте жертву у верхню клітинку.',
'Поставте Clara в останню вільну клітинку.',
'Усі на правильних місцях! Вбивця — єдина людина, яка була в одній кімнаті з жертвою.']
}
tipskeys=['FALL GELÖST','Zeit','Fehler','Tipps','Erfolge','Gelöste Fälle','Bestzeit {0}','Noch keine Lösung','1 Tag','{0} Tage','{0} von 3 Sternen','Sehr gut! Ohne Fehler und Tipps gibt es 3 Sterne.','Gelöst! Mit weniger Fehlern und Tipps gibt es mehr Sterne.','Tippe zuerst auf {0}.','Hoppla, da steht jemand am falschen Platz. Tippe die Figur an, um sie wieder aufzunehmen.','Notizen für {0}: Felder antippen. Erneut tippen zum Entfernen.','X-Modus: Feld antippen, um es zu markieren. Erneut tippen zum Entfernen.','Eine gesetzte Person kann nicht markiert werden.']
core={
'ja':['事件解決','時間','ミス','ヒント','実績','解決済み事件','最速 {0}','未解決','1日','{0}日','星3個中{0}個','お見事！ ミスもヒントもなしで星3個です。','解決しました！ ミスとヒントが少ないほど星が増えます。','まず{0}をタップしてください。','位置が違う人物がいます。人物をタップして取り上げてください。','{0}のメモ：マスをタップ。もう一度タップで削除。','×モード：マスをタップして印を付けます。再タップで解除。','人物がいるマスには印を付けられません。'],
'ko':['사건 해결','시간','실수','힌트','업적','해결한 사건','최고 기록 {0}','미해결','1일','{0}일','별 3개 중 {0}개','훌륭합니다! 실수와 힌트 없이 해결하면 별 3개입니다.','해결! 실수와 힌트가 적을수록 별을 더 받습니다.','먼저 {0}을(를) 누르세요.','잘못된 위치에 있는 사람이 있습니다. 해당 인물을 눌러 다시 선택하세요.','{0} 메모: 칸을 누르세요. 다시 누르면 삭제됩니다.','X 모드: 칸을 눌러 표시하고 다시 누르면 지웁니다.','인물이 있는 칸은 표시할 수 없습니다.'],
'id':['KASUS SELESAI','Waktu','Kesalahan','Petunjuk','Prestasi','Kasus selesai','Rekor waktu {0}','Belum selesai','1 hari','{0} hari','{0} dari 3 bintang','Bagus! Tanpa kesalahan dan petunjuk, kamu mendapat 3 bintang.','Selesai! Lebih sedikit kesalahan dan petunjuk menghasilkan lebih banyak bintang.','Ketuk {0} terlebih dahulu.','Ada orang di tempat yang salah. Ketuk orang tersebut untuk mengambilnya kembali.','Catatan untuk {0}: ketuk petak. Ketuk lagi untuk menghapus.','Mode X: ketuk petak untuk menandai. Ketuk lagi untuk menghapus tanda.','Petak yang sudah diisi orang tidak bisa ditandai.'],
'hi':['मामला हल हुआ','समय','गलतियाँ','संकेत','उपलब्धियाँ','हल किए गए मामले','सर्वश्रेष्ठ समय {0}','अभी हल नहीं','1 दिन','{0} दिन','3 में से {0} सितारे','बहुत बढ़िया! बिना गलती और संकेत के 3 सितारे मिलते हैं।','मामला हल! कम गलतियों और संकेतों पर अधिक सितारे मिलते हैं।','पहले {0} पर टैप करें।','कोई गलत जगह पर है। उसे वापस उठाने के लिए उस व्यक्ति पर टैप करें।','{0} के नोट: खानों पर टैप करें। हटाने के लिए दोबारा टैप करें।','X मोड: निशान लगाने के लिए खाना छुएँ। हटाने के लिए दोबारा छुएँ।','जिस खाने में व्यक्ति है उस पर निशान नहीं लगा सकते।'],
'th':['ไขคดีสำเร็จ','เวลา','ข้อผิดพลาด','คำใบ้','ความสำเร็จ','คดีที่ไขแล้ว','เวลาที่ดีที่สุด {0}','ยังไม่สำเร็จ','1 วัน','{0} วัน','{0} จาก 3 ดาว','ดีมาก! ไม่ผิดพลาดและไม่ใช้คำใบ้จะได้ 3 ดาว','ไขคดีแล้ว! ผิดพลาดและใช้คำใบ้น้อยลงจะได้ดาวมากขึ้น','แตะ {0} ก่อน','มีคนอยู่ผิดตำแหน่ง แตะตัวละครเพื่อหยิบกลับ','โน้ตสำหรับ {0}: แตะช่อง แตะอีกครั้งเพื่อลบ','โหมด X: แตะช่องเพื่อทำเครื่องหมาย แตะอีกครั้งเพื่อลบ','ทำเครื่องหมายช่องที่มีคนอยู่ไม่ได้'],
'vi':['ĐÃ GIẢI VỤ ÁN','Thời gian','Lỗi','Gợi ý','Thành tích','Vụ đã giải','Kỷ lục {0}','Chưa giải','1 ngày','{0} ngày','{0} trên 3 sao','Rất tốt! Không mắc lỗi và không dùng gợi ý sẽ nhận 3 sao.','Đã giải! Ít lỗi và ít gợi ý hơn sẽ được nhiều sao hơn.','Chạm {0} trước.','Có người ở sai vị trí. Chạm vào nhân vật để nhấc lại.','Ghi chú cho {0}: chạm ô. Chạm lại để xóa.','Chế độ X: chạm ô để đánh dấu. Chạm lại để bỏ dấu.','Không thể đánh dấu ô đã có người.'],
'ar':['تم حل القضية','الوقت','الأخطاء','التلميحات','الإنجازات','القضايا المحلولة','أفضل وقت {0}','لم تُحل بعد','يوم واحد','{0} أيام','{0} من 3 نجوم','أحسنت! تحصل على 3 نجوم دون أخطاء أو تلميحات.','تم الحل! أخطاء وتلميحات أقل تعني نجومًا أكثر.','اضغط على {0} أولًا.','هناك شخص في مكان خاطئ. اضغط على الشخصية لرفعها مجددًا.','ملاحظات لـ {0}: اضغط على الخانات. اضغط مجددًا للحذف.','وضع X: اضغط على الخانة لوضع علامة، واضغط مجددًا لإزالتها.','لا يمكن وضع علامة على خانة فيها شخص.'],
'uk':['СПРАВУ РОЗКРИТО','Час','Помилки','Підказки','Досягнення','Розкриті справи','Найкращий час {0}','Ще не розкрито','1 день','{0} днів','{0} з 3 зірок','Чудово! Без помилок і підказок отримаєте 3 зірки.','Розкрито! Менше помилок і підказок — більше зірок.','Спочатку торкніться {0}.','Хтось стоїть не на своєму місці. Торкніться персонажа, щоб підняти його.','Нотатки для {0}: торкайтеся клітинок. Повторний дотик видаляє нотатку.','Режим X: торкніться клітинки для позначки. Повторний дотик видаляє її.','Не можна позначити зайняту клітинку.']
}
for lg,vals in gold.items():
 path=root/f'lang-{lg}.json';d=json.loads(path.read_text())
 for k,v in zip(keys,vals):d['ui'][k]=v
 if lg in tutorial:
  assert len(core[lg])==len(tipskeys) and len(tutorial[lg])==7
  d['tut']=tutorial[lg]
  d['ui'].update(dict(zip(tipskeys,core[lg])))
  d['localizedUIKeys']=list(dict.fromkeys(d.get('localizedUIKeys',[])+keys+tipskeys))
  d['translationStatus']='preview-core, tutorial, results and gold design localized; extended flavor text and legal material in English'
 d.setdefault('preview',{}).update(dict(zip(keys,vals)))
 for k in tipskeys:
  if k in d['ui']:assert set(re.findall(r'\{\d+\}',k))==set(re.findall(r'\{\d+\}',d['ui'][k])),(lg,k)
 path.write_text(json.dumps(d,ensure_ascii=False,separators=(',',':')))
# Replace the old ten-language victory label table with the same translations plus new 8; existing labels preserved.
p=root/'index.html';h=p.read_text()
needle='"zh":["案件已破","用时","错误","提示"]}'
addition=','.join(json.dumps(lg)+':'+json.dumps(vals[:4],ensure_ascii=False,separators=(',',':')) for lg,vals in core.items())
assert h.count(needle)==2
h=h.replace(needle,needle[:-1]+','+addition+'}')
# New version so installed web previews refresh updated assets.
sw=root/'sw.js';sw.write_text(sw.read_text().replace('mordgrund-preview-rc11','mordgrund-preview-rc11.1'))
g=Path('MordgrundAndroid/app/build.gradle');g.write_text(g.read_text().replace("'-rc11-debug'","'-rc11.1-debug'"))
# Keep package id unchanged so prior test purchases can migrate.
p.write_text(h)
print('Gold purchase labels in 17 languages, tutorial and result/note labels in 8 languages updated.')

Path('MordgrundAndroid/tests/unit-rc10.mjs').write_text('import fs from \'node:fs\';import vm from \'node:vm\';import assert from \'node:assert/strict\';\nconst h=fs.readFileSync(new URL(\'../app/src/main/assets/game/index.html\',import.meta.url),\'utf8\');\nconst code=h.slice(h.indexOf(\'/* RC10 LOCAL-ONLY commercial\'),h.indexOf(\'function demoAd(\'));\nconst ctx=vm.createContext({console,Date,JSON,Math,Number,Object,Set});\nvm.runInContext(`\nlet LANG="de",nowDate="2026-12-22",priorDate="2026-12-21",done={},T=null,ci=0,D={on:false},O={on:false};\nconst today=()=>nowDate,yesterday=()=>priorDate,store={};\nconst ls={get:(k,d)=>Object.hasOwn(store,k)?JSON.parse(JSON.stringify(store[k])):d,set:(k,v)=>(store[k]=JSON.parse(JSON.stringify(v)),true)};\nconst objectRecord=x=>x!==null&&typeof x==="object"&&!Array.isArray(x);\nconst safeInt=(v,max=Number.MAX_SAFE_INTEGER)=>Number.isFinite(v)?Math.min(max,Math.max(0,Math.floor(v))):0;\nconst validCaseId=k=>/^\\\\d+$/.test(k)&&+k<1426;\nconst FREE_HINTS=3,PLUS_HINTS=5,PLUS_BONUS=20,VIDEO_LIMIT=2,PACKS=[],SHOP_PREVIEW=false,NAT=null;\nconst LOC=()=>"de",L=x=>x,listOf=()=>[0],dstr=()=>"2026-12-21";\nfunction toast(){} function hintLabel(){}\nconst $=()=>({classList:{remove(){}}});const LOADED=false;\n`+code+`\ndemoShop=()=>{};applyDemoTheme=()=>{};\nif(MON.dailyLimit()!==3)throw Error("free hints");\nif(claimDailyGift()!==1||claimDailyGift()!==0||MON.bank()!==0||demoState().giftMarks!==1)throw Error("day 1 / idempotence");\nif(MON.hintsLeft(12)!==1||!MON.useHint(12)||MON.hintsLeft(12)!==0||MON.useHint(12))throw Error("one free hint per case");\nif(!MON.useHint(13)||!MON.useHint(14)||MON.useHint(15)||MON.freeLeft()!==0)throw Error("daily three across cases");\nif(!creditDemoReward()||!MON.useHint(12)||MON.useHint(12))throw Error("extra hint requires rewarded video");\nif(!creditDemoReward()||creditDemoReward()||MON.videosLeft()!==0)throw Error("shared same-day rewarded limit");\nif(!MON.useHint(12)||MON.bank()!==0)throw Error("rewarded hint consumed once");\npriorDate=nowDate;nowDate="2026-12-23";if(claimDailyGift()!==2||MON.bank()!==0||demoState().giftMarks!==3||MON.freeLeft()!==3||MON.freeForCase(12)!==0||MON.freeForCase(15)!==1)throw Error("day 2 / per-case history persists");\nif(specialAccessible({id:1400,special:"pass"}))throw Error("locked pass");\ndemoAction("pass");if(!passActive()||MON.dailyLimit()!==8||!MON.adfree())throw Error("pass");\nif(!specialAccessible({id:1400,special:"pass"}))throw Error("unlocked pass");\npriorDate=nowDate;nowDate="2026-12-24";if(claimDailyGift()!==3||MON.bank()!==1||demoState().giftMarks!==6)throw Error("premium reward");\ndemoAction("tips35");if(MON.bank()!==36)throw Error("pack");\ndemoAction("rewarded");demoAction("rewarded");demoAction("rewarded");if(MON.bank()!==38)throw Error("rewarded cap");\ndemoAction("pack");if(!specialAccessible({id:1404,special:"pack"}))throw Error("pack access");\ndemoAction("theme-gold");if(currentTheme()!=="classic")throw Error("unowned skin");\ndemoAction("skin");if(currentTheme()!=="gold"||!demoState().themeChosen||!demoState().skin)throw Error("skin automatic activation");\ndemoAction("theme-classic");if(currentTheme()!=="classic"||!demoState().skin)throw Error("classic retained");\ndemoAction("theme-gold");if(currentTheme()!=="gold")throw Error("gold reselection");\nconst old=demoState();old.theme="classic";delete old.themeChosen;demoSave(old);\nif(currentTheme()!=="gold")throw Error("old purchase migration");applySavedDemoTheme();\nif(!demoState().themeChosen)throw Error("migration not persisted");\ndemoAction("theme-classic");if(currentTheme()!=="classic")throw Error("classic selection after migration");\ndemoAction("skin");if(currentTheme()!=="classic")throw Error("repurchase changes selected theme");\ndemoAction("theme-gold");\ndemoAction("endpass");if(MON.dailyLimit()!==3||passActive()||specialAccessible({id:1400,special:"pass"}))throw Error("pass expiry");\ndemoAction("adfree");if(MON.dailyLimit()!==5||MON.bank()!==58)throw Error("permanent access");\ndemoAction("adfree");if(MON.bank()!==58)throw Error("one time bonus");\nfor(let i=20;i<23;i++)if(!MON.useHint(i))throw Error("free consumption");\nfor(let i=0;i<2;i++)if(!MON.useHint(20))throw Error("purchased daily allowance");\nif(MON.bank()!==58||!MON.useHint(20)||MON.bank()!==57)throw Error("bank consumption");\nregisterChampionship({id:12},2);registerChampionship({id:12},3);registerChampionship({id:12},1);registerChampionship({id:1400,special:"pass"},3);\nif(demoState().monthly[12]!==3||Object.keys(demoState().monthly).length!==1)throw Error("championship farming / paid cases");\nif(specialAccessible({id:1414,special:"secret"}))throw Error("secret locked");\nfor(let i=0;i<10;i++)done[i]=1;\nif(!specialAccessible({id:1414,special:"secret"}))throw Error("secret unlocked");\nglobalThis.report={bank:MON.bank(),daily:MON.dailyLimit(),championship:demoState().monthly,rank:premiumRank()};\n`,ctx);\nconsole.log(\'PASS: daily gift idempotence, growing rewards, premium allowance, purchase simulation, rewarded cap, theme, expiration, bank usage, fair championship and career unlocks\',ctx.report);\n')

Path('MordgrundAndroid/tests/smoke-rc10.py').write_text('from playwright.sync_api import sync_playwright\nfrom pathlib import Path\nimport mimetypes,os\nroot=Path(\'MordgrundAndroid/app/src/main/assets/game\').resolve()\nwith sync_playwright() as p:\n browser=p.chromium.launch(executable_path=os.environ.get(\'CHROME_BIN\',\'/usr/bin/chromium\'),headless=True,args=[\'--no-sandbox\',\'--autoplay-policy=no-user-gesture-required\'])\n page=browser.new_page(viewport={\'width\':360,\'height\':800},is_mobile=True,has_touch=True,device_scale_factor=1,reduced_motion=\'reduce\',locale=\'de-DE\')\n errors=[];page.on(\'pageerror\',lambda e:errors.append(str(e)))\n def handle(route):\n  rel=route.request.url.split(\'/assets/game/\',1)[-1].split(\'?\',1)[0];f=root/rel\n  if f.name==\'index.html\' and f.is_file():\n   html=f.read_text();needle=\'.then(boot);\\n}\\n</script>\';assert needle in html\n   html=html.replace(needle,\'.then(boot);\\nwindow.__testEval=expr=>{const value=eval(expr);return typeof value==="function"?value():value};\\n}\\n</script>\',1)\n   route.fulfill(body=html,content_type=\'text/html; charset=utf-8\')\n  elif f.is_file():route.fulfill(path=f,content_type=mimetypes.guess_type(str(f))[0] or \'application/octet-stream\')\n  else:route.abort()\n page.route(\'**/*\',handle);page.goto(\'https://appassets.androidplatform.net/assets/game/index.html\')\n def ev(expr):return page.evaluate(\'(expr)=>window.__testEval(expr)\',expr)\n page.wait_for_function(\'window.__testEval && window.__testEval("LOADED && CASES.length===1426")\')\n assert page.locator(\'#case-progress\').get_attribute(\'aria-valuemax\')==\'1400\'\n assert ev(\'LVS.reduce((s,l)=>s+listOf(l).length,0)\')==1400\n assert ev(\'MON.dailyLimit()\')==3\n page.locator(\'#rewards-nav\').click();page.locator(\'#claim-gift\').click()\n assert ev(\'MON.bank()\')==0\n assert ev(\'demoState().giftMarks\')==1\n assert page.locator(\'#claim-gift\').is_disabled()\n page.screenshot(path=\'rc10-gifts.png\');page.locator(\'#cl\').click()\n assert ev(\'MON.freeForCase(CASES[ci].id)\')==1\n page.locator(\'#hint\').click()\n assert ev(\'MON.freeForCase(CASES[ci].id)\')==0\n assert ev(\'MON.freeLeft()\')==2\n page.locator(\'#hint\').click()\n assert page.locator(\'#vid\').is_visible()\n page.locator(\'#vid\').click()\n page.locator(\'#adok\').wait_for(timeout=12000)\n page.locator(\'#adok\').click()\n page.wait_for_function(\'window.__testEval && window.__testEval("S.hints === 2")\')\n assert ev(\'MON.freeLeft()\')==2\n assert ev(\'MON.bank()\')==0\n assert ev(\'MON.videosLeft()\')==1\n page.locator(\'#specials-nav\').click();assert page.locator(\'[data-special="1400"]\').inner_text()==\'Gesperrt\'\n page.locator(\'[data-special="1400"]\').click();assert page.locator(\'[data-demo="pass"]\').is_visible()\n page.screenshot(path=\'rc10-shop.png\')\n page.locator(\'[data-demo="pass"]\').click();assert ev(\'MON.dailyLimit()\')==8\n assert ev(\'MON.adfree()\') is True\n page.locator(\'[data-demo="tips35"]\').click();assert ev(\'MON.bank()\')==35\n page.locator(\'[data-demo="pack"]\').click()\n page.locator(\'[data-demo="skin"]\').click()\n assert page.locator(\'body\').get_attribute(\'data-detective-theme\')==\'gold\'\n page.locator(\'#specials-nav\').click()\n assert page.locator(\'[data-special="1400"]\').inner_text()==\'Spielen\'\n page.screenshot(path=\'rc10-specials.png\')\n page.locator(\'[data-special="1400"]\').click()\n assert ev(\'CASES[ci].id\')==1400\n assert page.locator(\'#ctitle\').inner_text()==\'Der Mitternachtsexpress\'\n ev(\'\'\'() => {S.pos=CASES[ci].sol.map(x=>x.slice());render();check()}\'\'\')\n page.locator(\'[data-a="\'+str(ev(\'CASES[ci].murderer\'))+\'"]\').click()\n assert ev(\'done[1400]===1\')\n assert page.locator(\'#case-progress\').get_attribute(\'aria-valuenow\')==\'0\'\n page.locator(\'#cl\').click()\n page.reload();page.wait_for_function(\'window.__testEval && window.__testEval("LOADED && CASES.length===1426")\')\n assert ev(\'MON.dailyLimit()\')==8\n assert ev(\'demoState().casePack\') is True\n assert ev(\'MON.bank()\')==35\n assert ev(\'done[1400]===1\')\n assert ev(\'D.on=true; O.on=false; load(0); duelHintsLeft()\')==1\n page.locator(\'#hint\').click()\n assert ev(\'duelHintsLeft()\')==0\n assert page.locator(\'#hint\').is_disabled()\n ev(\'D.on=false; load(0)\')\n page.locator(\'#pass-shop\').click();page.locator(\'[data-demo="endpass"]\').click()\n assert ev(\'MON.dailyLimit()\')==3\n assert ev(\'!specialAccessible(CASES.find(c=>c.id===1400))\')\n assert ev(\'specialAccessible(CASES.find(c=>c.id===1404))\')\n assert not errors,errors\n print(\'RC10 gift idempotence, pass, purchases, themes, cases, saved state and equal duel hints passed\')\n browser.close()\n')

Path('MordgrundAndroid/tests/smoke-gold.py').write_text('from playwright.sync_api import sync_playwright\nfrom pathlib import Path\nimport mimetypes,os\nroot=Path(\'MordgrundAndroid/app/src/main/assets/game\').resolve()\nwith sync_playwright() as p:\n browser=p.chromium.launch(executable_path=os.environ.get(\'CHROME_BIN\',\'/usr/bin/chromium\'),headless=True,args=[\'--no-sandbox\'])\n for width in [320,360,600]:\n  page=browser.new_page(viewport={\'width\':width,\'height\':800},is_mobile=True,has_touch=True,device_scale_factor=1,locale=\'de-DE\',reduced_motion=\'reduce\')\n  errors=[];page.on(\'pageerror\',lambda e:errors.append(str(e)))\n  def route_game(route):\n   rel=route.request.url.split(\'/assets/game/\',1)[-1].split(\'?\',1)[0];f=root/rel\n   if f.name==\'index.html\' and f.is_file():\n    html=f.read_text();needle=\'.then(boot);\\n}\\n</script>\';assert needle in html\n    html=html.replace(needle,\'.then(boot);\\nwindow.__testEval=expr=>{const value=eval(expr);return typeof value==="function"?value():value};\\n}\\n</script>\',1)\n    route.fulfill(body=html,content_type=\'text/html; charset=utf-8\')\n   elif f.is_file():route.fulfill(path=f,content_type=mimetypes.guess_type(str(f))[0] or \'application/octet-stream\')\n   else:route.abort()\n  page.route(\'**/*\',route_game)\n  page.goto(\'https://appassets.androidplatform.net/assets/game/index.html\')\n  def bootwait():page.wait_for_function(\'window.__testEval && window.__testEval("LOADED && CASES.length===1426")\')\n  def ev(expr):return page.evaluate(\'(expr)=>window.__testEval(expr)\',expr)\n  bootwait()\n  ev(\'() => {S.pos[0]=CASES[ci].sol[0].slice(); render()}\')\n  def board_state():return ev(\'JSON.stringify({id:CASES[ci].id,p:S.pos,m:[...S.marks],n:S.notes,free:MON.freeLeft(),h:S.hints})\')\n  def geometry():return page.locator(\'#board\').evaluate(\'b=>[b.clientWidth,b.clientHeight,...[...b.querySelectorAll(".cell")].map(e=>[e.offsetLeft,e.offsetTop,e.offsetWidth,e.offsetHeight,e.style.getPropertyValue("--floor-material"),e.querySelector(".it")?.getAttribute("src")])]\')\n  def appearance():return page.locator(\'#board\').evaluate(\'b=>[getComputedStyle(b).borderColor,getComputedStyle(b.querySelector(".bt")).borderTopColor,getComputedStyle(b.querySelector(".room-label")).backgroundImage]\')\n  before=board_state();geo=geometry();classic=appearance()\n  page.locator(\'#board-view\').screenshot(path=f\'rc11_1/classic-{width}.png\')\n  page.locator(\'#pass-shop\').click()\n  assert page.locator(\'[data-demo="theme-gold"]\').is_disabled()\n  page.locator(\'[data-demo="skin"]\').click()\n  assert page.locator(\'body\').get_attribute(\'data-detective-theme\')==\'gold\'\n  assert not page.locator(\'#ov\').evaluate(\'e=>e.classList.contains("on")\')\n  assert ev(\'demoState().skin && demoState().themeChosen\')\n  assert board_state()==before\n  assert geometry()==geo\n  gold=appearance();assert all(a!=b for a,b in zip(classic,gold)),(classic,gold)\n  page.locator(\'#board-view\').screenshot(path=f\'rc11_1/gold-{width}.png\')\n  page.reload();bootwait();assert appearance()==gold and board_state()==before\n  page.locator(\'#pass-shop\').click();assert page.locator(\'[data-demo="skin"]\').is_disabled()\n  assert page.locator(\'[data-demo="theme-gold"]\').get_attribute(\'aria-pressed\')==\'true\'\n  page.locator(\'[data-demo="theme-classic"]\').click()\n  assert appearance()==classic\n  page.reload();bootwait();assert appearance()==classic\n  page.locator(\'#pass-shop\').click();page.locator(\'[data-demo="theme-gold"]\').click();assert appearance()==gold\n  # Restore an old skin-only purchase; do not make the user buy again.\n  ev(\'() => {const d=demoState();d.theme="classic";delete d.themeChosen;demoSave(d)}\')\n  page.reload();bootwait();assert appearance()==gold and ev(\'demoState().themeChosen\')\n  page.locator(\'#pass-shop\').click();page.once(\'dialog\',lambda dialog:dialog.accept());page.locator(\'#demo-reset\').click()\n  assert appearance()==classic and not ev(\'demoState().skin\')\n  assert board_state()==before\n  assert not errors,errors\n  page.close();print(f\'{width}px: buy -> activate -> persist -> classic -> gold -> migrate old purchase -> reset; geometry, progress, hints unchanged\',flush=True)\n browser.close()\n')

Path('rc11_1').mkdir(exist_ok=True)
