/* =========================================================
   JEOPARDY – Konversation · Wohnen, Essen, Reisen · Präsenz
   Umgangssprache ist ausdrücklich erwünscht (ugs.). 100–200 Auswahl am Handy · 300–500 Rollenspiel, Übersetzen, Erzählen
   ========================================================= */
window.JEOPARDY_TITEL = "Konversation · Wohnen, Essen, Reisen";
window.JEOPARDY_KATEGORIEN = [
  { id:"wohnung", name:"Wohnungssuche", icon:"🏠", fragen:[
    { s:1, f:"اجاره bedeutet …", o:["Miete","Kaution","Nebenkosten","Makler"] },
    { s:1, f:"صاحب‌خونه ist …", o:["der Vermieter / die Vermieterin","der Mieter / die Mieterin","der Nachbar / die Nachbarin","der Makler / die Maklerin"] },
    { s:2, f:"رهن bedeutet …", o:["Kaution (bei der Miete)","Miete","Hausmeister","Stockwerk"] },
    { s:2, f:"Welche Frage passt zur Besichtigung?", o:["ببخشید، ساختمون آسانسور داره؟","ببخشید، آسانسور چند سالته؟","آسانسور کجا می‌خوره؟","آسانسور رو دوست داری؟"] },
    { s:3, t:"sprechen", f:"Ruf den Vermieter an (ugs.): Frag nach Miete, Kaution und ob Haustiere erlaubt sind.", w:["اجاره","رهن","حیوونِ خونگی"], l:"سلام، ببخشید، در موردِ آپارتمان زنگ می‌زنم. اجاره‌ش ماهی چنده؟ رهنش چقدره؟ می‌شه حیوونِ خونگی داشت؟" },
    { s:3, t:"lesen", txt:"آپارتمانِ ۷۵ متری، دوخوابه، طبقه‌ی سوم با آسانسور. نزدیکِ مترو. پارکینگ نداره. اجاره ماهی ۱۵ میلیون تومن، رهن ۱۰۰ میلیون. حیوونِ خونگی ممنوع.", f:"Was hat die Wohnung NICHT?", o:["einen Parkplatz","einen Aufzug","zwei Schlafzimmer","eine U-Bahn in der Nähe"] },
    { s:4, t:"sprechen", f:"Übersetze (ugs.): „Die Wohnung gefällt mir, aber die Miete ist zu hoch. Geht es nicht etwas günstiger?“", l:"آپارتمان رو دوست دارم، ولی اجاره‌ش خیلی بالاست. یه کم ارزون‌تر نمی‌شه؟", alt:["از خونه خوشم اومد، ولی اجاره‌ش زیاده. یه کم تخفیف نمی‌دین؟"] },
    { s:4, t:"reihe", f:"Bei der Besichtigung – bring das Gespräch in die richtige Reihenfolge:", w:["سلام، برای دیدنِ آپارتمان اومدم.","بفرمایید تو! این‌جا پذیراییه.","چه نورگیره! اتاق‌خواب‌ها کجان؟","از این طرف، دو تا اتاق‌خواب داره."] },
    { s:5, t:"sprechen", f:"Rollenspiel zu zweit: Mieter/in ↔ Vermieter/in. Verhandelt über Miete und Einzugstermin – mindestens 4 Sätze pro Person.", w:["اجاره","تخفیف","از اولِ ماه","قرارداد"], l:"(frei) z. B.: – اجاره‌ش یه کم زیاده، می‌شه تخفیف بدین؟ – اگه از اولِ ماه بیاین، یه میلیون کم می‌کنم. – عالیه! کی قرارداد رو امضا کنیم؟" },
    { s:5, t:"sprechen", f:"Beschwere dich höflich beim Vermieter: Die Heizung ist seit drei Tagen kaputt, es ist sehr kalt – er soll schnell jemanden schicken.", l:"سلام آقای کریمی، ببخشید مزاحم می‌شم. شوفاژ سه روزه خرابه و خونه خیلی سرده. می‌شه لطفاً زودتر یه تعمیرکار بفرستین؟" }
  ]},
  { id:"zuhause", name:"Mein Zuhause", icon:"🛋️", fragen:[
    { s:1, f:"آشپزخونه ist …", o:["die Küche","das Bad","der Flur","der Balkon"] },
    { s:1, f:"„Das Wohnzimmer ist hell.“ (ugs.)", o:["پذیرایی نورگیره.","پذیرایی تاریکه.","اتاق‌خواب نورگیره.","حموم بزرگه."] },
    { s:2, f:"„vor dem Fenster“", o:["جلوی پنجره","پشتِ پنجره","زیرِ پنجره","روی پنجره"] },
    { s:2, f:"Was bedeutet: خونه‌مون نقلیه.", o:["Unsere Wohnung ist klein und gemütlich.","Unsere Wohnung ist sehr groß.","Unsere Wohnung ist kalt.","Unsere Wohnung ist teuer."] },
    { s:3, t:"sprechen", f:"Beschreibe dein Wohnzimmer in 3 Sätzen – mit Präpositionen:", w:["کنارِ","روبه‌روی","روی","زیرِ"], l:"توی پذیرایی یه مبلِ بزرگ داریم. تلویزیون روبه‌روی مبله. روی میز همیشه گل هست." },
    { s:3, t:"satz", f:"Bilde den Satz: „Neben dem Fenster steht ein großer Schreibtisch.“", w:["کنارِ","پنجره","یه","میزِ","تحریرِ","بزرگ","هست."], l:"کنارِ پنجره یه میزِ تحریرِ بزرگ هست." },
    { s:4, t:"sprechen", f:"Übersetze: „In meinem Kinderzimmer gab es ein kleines Bett und sehr viele Bücher.“", l:"توی اتاقِ بچگیم یه تختِ کوچیک و کلی کتاب بود.", alt:["در اتاقِ کودکی‌ام یک تختِ کوچک و کتاب‌های زیادی بود."] },
    { s:4, t:"lesen", txt:"خونه‌ی مادربزرگم یه حیاطِ بزرگ داشت با یه حوضِ آبی وسطش. تابستون‌ها شب‌ها توی حیاط می‌خوابیدیم و ستاره‌ها رو می‌شمردیم.", f:"Was machten sie im Sommer nachts?", o:["Sie schliefen im Hof und zählten Sterne.","Sie schwammen im Becken.","Sie schliefen auf dem Dach.","Sie gingen spazieren."] },
    { s:5, t:"sprechen", f:"Erzähl eine Minute: Wie sah das Haus deiner Kindheit aus – und was hast du dort gern gemacht?", hinweis:"Vergangenheit: بود، داشت، می‌…", l:"(frei) z. B.: خونه‌ی بچگیم یه آپارتمانِ کوچیک بود … من همیشه توی بالکن بازی می‌کردم." },
    { s:5, t:"sprechen", f:"Vergleiche deine Wohnung jetzt mit deiner Traumwohnung – mindestens drei Vergleiche mit ـتر.", w:["بزرگ‌تر","روشن‌تر","آروم‌تر"], l:"خونه‌ی الانم کوچیکه، ولی خونه‌ی رویاییم بزرگ‌تره. اون‌جا روشن‌تر و آروم‌تره و یه باغِ بزرگ داره." }
  ]},
  { id:"kueche", name:"In der Küche", icon:"🧅", fragen:[
    { s:1, f:"پیاز ist …", o:["eine Zwiebel","Knoblauch","eine Kartoffel","eine Tomate"] },
    { s:1, f:"سرخ کردن bedeutet …", o:["braten","kochen","schneiden","backen"] },
    { s:2, f:"„Schneide die Zwiebeln klein!“ (ugs.)", o:["پیازها رو ریز خرد کن!","پیازها رو سرخ کن!","پیازها رو بشور!","پیازها رو بخر!"] },
    { s:2, f:"دم کشیدن (bei Reis oder Tee) bedeutet …", o:["ziehen / garen lassen","braten","umrühren","abgießen"] },
    { s:3, t:"reihe", f:"Kuku Sabzi: Bring die Schritte in die richtige Reihenfolge.", w:["سبزی‌ها رو بشور و ریز خرد کن.","تخم‌مرغ‌ها رو توی یه کاسه بزن.","سبزی و ادویه رو با تخم‌مرغ قاطی کن.","مایه رو توی تابه بریز و دو طرفش رو سرخ کن."] },
    { s:3, t:"sprechen", f:"Erklär im Imperativ (ugs.): Wie macht man Tee auf persische Art?", w:["آب رو جوش بیار","چای خشک","قوری","بذار دم بکشه"], l:"اول آب رو جوش بیار. چای خشک رو توی قوری بریز و آبِ جوش روش بریز. بذار ده دقیقه دم بکشه." },
    { s:4, t:"sprechen", f:"Übersetze (ugs.): „Wenn das Öl heiß ist, brate die Zwiebeln, bis sie goldgelb sind.“", l:"وقتی روغن داغ شد، پیازها رو سرخ کن تا طلایی بشن." },
    { s:4, t:"satz", f:"Bilde den Satz (ugs.): „Ich muss auch Reis und Safran kaufen.“", w:["باید","برنج","و","زعفرون","هم","بخرم."], l:"باید برنج و زعفرون هم بخرم." },
    { s:5, t:"sprechen", f:"Dein Lieblingsrezept: Erkläre in fünf Schritten im Imperativ, wie man es kocht.", w:["اول","بعد","یه کم","بذار … دقیقه"], l:"(frei) z. B. Kuku: اول سبزی رو خرد کن. بعد تخم‌مرغ‌ها رو بزن …" },
    { s:5, t:"sprechen", f:"Übersetze (ugs.): „Das Essen ist etwas versalzen – nächstes Mal sollten wir weniger Salz nehmen.“", l:"غذا یه کم شوره – دفعه‌ی بعد باید نمکِ کمتری بریزیم." }
  ]},
  { id:"gast", name:"Zu Gast · Taarof", icon:"🫖", fragen:[
    { s:1, f:"Was sagt man, wenn man etwas anbietet?", o:["بفرمایید!","نوشِ جان!","سلامت باشید!","خسته نباشید!"] },
    { s:1, f:"Nach dem Essen sagt der Gast zur Gastgeberin:", o:["دستتون درد نکنه!","نوشِ جان!","بفرمایید!","قابلی نداره!"] },
    { s:2, f:"Der Gast sagt: دستتون درد نکنه. – Die Gastgeberin antwortet:", o:["نوشِ جان! قابلی نداشت.","دستتون درد نکنه!","بفرمایید تو!","ببخشید!"] },
    { s:2, f:"Was bedeutet: تعارف نکن!", o:["Sei nicht so förmlich – bedien dich!","Sei pünktlich!","Iss nicht so viel!","Komm nicht!"] },
    { s:3, t:"sprechen", f:"Du bist zu Gast. Die Gastgeberin bietet dir zum dritten Mal Reis an. Lehne höflich ab (ugs.).", l:"خیلی ممنون، واقعاً سیر شدم. خیلی خوشمزه بود، دستتون درد نکنه!" },
    { s:3, t:"reihe", f:"Ankunft bei Freunden – bring das Gespräch in die richtige Reihenfolge:", w:["سلام! خوش اومدین، بفرمایید تو!","سلام، ببخشید یه کم دیر کردیم.","اشکالی نداره! وای، چه گل‌های قشنگی!","قابلِ شما رو نداره."] },
    { s:4, t:"sprechen", f:"Taarof-Pingpong zu zweit: Wer geht zuerst durch die Tür? Mindestens dreimal hin und her!", w:["بفرمایید","خواهش می‌کنم، شما اول","نه، اختیار دارین"], l:"– بفرمایید! – نه، خواهش می‌کنم، شما اول بفرمایید. – اختیار دارین، شما مهمونین! – پس با اجازه." },
    { s:4, t:"lesen", txt:"سارا برای اولین بار مهمونِ خانواده‌ی دوستش بود. مادرِ دوستش سه بار براش برنج کشید. سارا هر بار گفت «ممنون، سیر شدم»، ولی بشقابش باز هم پر شد!", f:"Warum war Saras Teller wieder voll?", o:["Wegen Taarof – die Gastgeberin bietet immer wieder an.","Sara hat selbst nachgenommen.","Sara hatte großen Hunger.","Es gab nichts anderes."] },
    { s:5, t:"sprechen", f:"Erkläre einer deutschen Freundin auf Persisch, was تعارف ist – mit einem Beispiel (4 Sätze).", l:"(frei) z. B.: تعارف یعنی آدم خیلی مؤدبانه چیزی رو تعارف می‌کنه یا رد می‌کنه. مثلاً مهمون می‌گه «سیر شدم»، ولی میزبان باز هم براش غذا می‌کشه …" },
    { s:5, t:"sprechen", f:"Rollenspiel Abschied: Bedanke dich als Gast, lade zurück ein und verabschiede dich.", l:"خیلی خوش گذشت، دستتون درد نکنه! دفعه‌ی بعد شما بیاین خونه‌ی ما. شبتون بخیر!" }
  ]},
  { id:"restaurant", name:"Im Restaurant", icon:"🍽️", fragen:[
    { s:1, f:"صورت‌حساب ist …", o:["die Rechnung","die Speisekarte","das Trinkgeld","die Vorspeise"] },
    { s:1, f:"„Die Speisekarte, bitte.“ (ugs.)", o:["لطفاً منو رو بیارین.","لطفاً صورت‌حساب.","غذا سرده.","این میز خالیه؟"] },
    { s:2, f:"„Ist dieser Tisch frei?“", o:["این میز خالیه؟","این میز چنده؟","این میز سرده؟","این میز کجاست؟"] },
    { s:2, f:"Was bedeutet: حساب با من!", o:["Ich zahle!","Die Rechnung stimmt nicht.","Ich habe kein Geld.","Wir zahlen getrennt."] },
    { s:3, t:"sprechen", f:"Bestelle für drei Personen: Vorspeise, Hauptgericht, Getränke (ugs.).", w:["پیش‌غذا","غذای اصلی","نوشیدنی"], l:"سلام، لطفاً برای پیش‌غذا یه ماست‌وخیار بیارین. سه تا چلوکباب می‌خوایم و سه تا دوغ." },
    { s:3, t:"satz", f:"Bilde den Satz (ugs.): „Wir möchten draußen sitzen.“", w:["می‌خوایم","بیرون","بشینیم."], l:"می‌خوایم بیرون بشینیم." },
    { s:4, t:"sprechen", f:"Reklamiere höflich: Das Essen ist kalt, und du hast Hähnchen statt Fisch bekommen.", l:"ببخشید، غذام سرده، و من ماهی سفارش داده بودم، نه مرغ. می‌شه لطفاً عوضش کنین؟" },
    { s:4, t:"lesen", txt:"منو: کبابِ کوبیده ۲۵۰ – جوجه‌کباب ۲۸۰ – قورمه‌سبزی ۲۲۰ – دوغ ۴۰ – چای ۲۰ (هزار تومن)", f:"Du bestellst Ghormeh Sabzi und einen Dugh. Was zahlst du?", o:["۲۶۰ هزار تومن","۲۴۰ هزار تومن","۲۹۰ هزار تومن","۳۲۰ هزار تومن"] },
    { s:5, t:"sprechen", f:"Rollenspiel zu dritt: Kellner/in und zwei Gäste. Ein Gast ist Vegetarier/in, einer hat es eilig.", w:["گیاه‌خوار","عجله دارم","چی پیشنهاد می‌کنین؟"], l:"(frei) – ببخشید، من گیاه‌خوارم. چی پیشنهاد می‌کنین؟ – کوکوسبزی خیلی خوبه. – من عجله دارم، غذا چقدر طول می‌کشه؟" },
    { s:5, t:"sprechen", f:"Übersetze (ugs.): „Am Ende wollten alle bezahlen – wir haben eine halbe Stunde um die Rechnung gestritten!“", l:"آخرش همه می‌خواستن حساب کنن – نیم ساعت سرِ صورت‌حساب تعارف کردیم!", alt:["آخرِ شب همه می‌خواستن پول بدن؛ نیم ساعت سرِ صورت‌حساب بحث کردیم!"] }
  ]},
  { id:"reise", name:"Eine Reise planen", icon:"✈️", fragen:[
    { s:1, f:"بلیتِ رفت و برگشت ist …", o:["eine Hin- und Rückfahrkarte","eine einfache Fahrt","eine Platzkarte","eine Rückgabe"] },
    { s:1, f:"چمدون ist …", o:["ein Koffer","ein Rucksack","ein Pass","eine Fahrkarte"] },
    { s:2, f:"„Wann fährt der Zug nach Isfahan ab?“ (ugs.)", o:["قطارِ اصفهان کی حرکت می‌کنه؟","قطارِ اصفهان کجا حرکت می‌کنه؟","قطارِ اصفهان چرا حرکت می‌کنه؟","قطارِ اصفهان حرکت کرد؟"] },
    { s:2, f:"Was bedeutet: سفر به خیر!", o:["Gute Reise!","Willkommen!","Guten Appetit!","Viel Erfolg!"] },
    { s:3, t:"sprechen", f:"Plant zu zweit ein Wochenende in Schiras: Wann? Wie? Wo übernachtet ihr? Je zwei Sätze.", w:["با قطار / با هواپیما","هتل","دو شب"], l:"پنجشنبه با هواپیما می‌ریم شیراز. دو شب توی یه هتلِ سنتی می‌مونیم. …" },
    { s:3, t:"satz", f:"Bilde den Satz (ugs.): „Ich möchte ein Doppelzimmer für zwei Nächte.“", w:["یه","اتاقِ","دوتخته","برای","دو","شب","می‌خوام."], l:"یه اتاقِ دوتخته برای دو شب می‌خوام." },
    { s:4, t:"sprechen", f:"Übersetze (ugs.): „Wir müssen früh losfahren, sonst erreichen wir den Zug nicht.“", l:"باید زود راه بیفتیم، وگرنه به قطار نمی‌رسیم." },
    { s:4, t:"reihe", f:"Am Fahrkartenschalter – bring das Gespräch in die richtige Reihenfolge:", w:["سلام، دو تا بلیت برای یزد می‌خواستم.","برای کِی؟ امروز یا فردا؟","فردا صبح، اگه جا باشه.","قطارِ ساعتِ هشت هنوز جا داره."] },
    { s:5, t:"sprechen", f:"Erzähl eine Minute von deiner schönsten Reise: wohin, mit wem, was habt ihr gemacht, was war besonders?", l:"(frei) z. B.: پارسال با دوستام رفتیم یزد. شب‌ها روی پشت‌بوم ستاره‌ها رو تماشا می‌کردیم …" },
    { s:5, t:"sprechen", f:"Überzeuge die Gruppe: Warum sollten wir im Frühling eine Reise in den Iran (oder woandershin) machen? Drei Argumente!", w:["چون","علاوه بر این","از همه مهم‌تر"], l:"(frei) بهار هوا عالیه، چون نه سرده نه گرم. علاوه بر این، همه‌جا پر از گله. از همه مهم‌تر، …" }
  ]},
  { id:"unterwegs", name:"Unterwegs: Probleme", icon:"🧳", fragen:[
    { s:1, f:"„Mein Koffer ist verloren gegangen.“ (ugs.)", o:["چمدونم گم شده.","چمدونم سنگینه.","چمدونم رو بستم.","چمدونم این‌جاست."] },
    { s:1, f:"„Der Zug hat Verspätung.“", o:["قطار تأخیر داره.","قطار زود اومد.","قطار پره.","قطار رفت."] },
    { s:2, f:"„Die Klimaanlage im Zimmer funktioniert nicht.“", o:["کولرِ اتاق کار نمی‌کنه.","کولرِ اتاق خیلی سرده.","اتاق کولر نداره؟","کولر رو خاموش کن."] },
    { s:2, f:"Dein Zimmer ist zu laut. Was sagst du an der Rezeption?", o:["ببخشید، اتاقم خیلی پرسروصداست. می‌شه عوضش کنین؟","اتاقم خیلی قشنگه، ممنون.","کلید کجا می‌خوره؟","من سروصدا دوست دارم."] },
    { s:3, t:"sprechen", f:"Am Flughafen: Erkläre, dass dein Koffer nicht angekommen ist, und beschreibe ihn.", w:["نرسیده","رنگش","اندازه‌ش"], l:"ببخشید، چمدونم نرسیده. یه چمدونِ آبیِ بزرگه با یه روبانِ قرمز." },
    { s:3, t:"sprechen", f:"Frag nach dem Weg zum Bahnhof – und wiederhole die Antwort zur Sicherheit.", w:["ببخشید","چطوری برم","مستقیم","سمتِ راست"], l:"ببخشید، چطوری برم ایستگاهِ قطار؟ – مستقیم برین، بعد سمتِ راست. – پس مستقیم و بعد راست. ممنون!" },
    { s:4, t:"sprechen", f:"Übersetze (ugs.): „Ich habe meinen Pass im Hotel vergessen – können Sie mir bitte helfen?“", l:"پاسپورتم رو توی هتل جا گذاشتم – می‌شه لطفاً کمکم کنین؟" },
    { s:4, t:"lesen", txt:"مسافرانِ عزیز، قطارِ تهران–تبریز به دلیلِ برف یک ساعت تأخیر دارد. قطار به جای سکوی سه از سکوی پنج حرکت می‌کند.", f:"Was ändert sich – außer der Uhrzeit?", o:["das Gleis: 5 statt 3","das Ziel: Teheran statt Täbris","Der Zug fällt aus.","Es fahren Ersatzbusse."] },
    { s:5, t:"sprechen", f:"Rollenspiel: Dein Hotelzimmer ist doppelt vergeben. Verhandle mit der Rezeption – ruhig, aber bestimmt.", w:["رزرو کردم","تأییدیه","یه راه‌حل"], l:"(frei) ببخشید، من این اتاق رو دو ماه پیش رزرو کردم، این هم تأییدیه‌ش. لطفاً یه راه‌حل پیدا کنین …" },
    { s:5, t:"sprechen", f:"Erzähl von einer Reise, bei der etwas schiefging: Was ist passiert, und was hast du gemacht?", l:"(frei) z. B.: یه بار توی سفر کیف‌پولم رو گم کردم …" }
  ]},
  { id:"ugs", name:"Schrift ↔ Umgangssprache", icon:"💬", fragen:[
    { s:1, f:"Umgangssprachlich für می‌روم:", o:["می‌رم","می‌رو","می‌روم‌ها","رفتم"] },
    { s:1, f:"خونه ist umgangssprachlich für …", o:["خانه","خوان","خون","خواهر"] },
    { s:2, f:"Schriftsprache für نمی‌دونم:", o:["نمی‌دانم","نمی‌دانستم","نمی‌دونستم","ندانم"] },
    { s:2, f:"اون کتاب رو بهم بده. – in Schriftsprache:", o:["آن کتاب را به من بده.","اون کتاب را بهم بدهید.","آن کتاب رو به من بده.","آن کتاب به من را بده."] },
    { s:3, t:"sprechen", f:"Sag es umgangssprachlich:", wTitel:"Schrift:", w:["من نمی‌توانم امروز بیایم."], l:"من نمی‌تونم امروز بیام." },
    { s:3, t:"sprechen", f:"Sag es umgangssprachlich:", wTitel:"Schrift:", w:["آیا آن را به او گفتی؟"], l:"اونو بهش گفتی؟" },
    { s:4, t:"sprechen", f:"Mach Schriftsprache daraus:", wTitel:"Ugs.:", w:["داره بارون میاد، چترت رو بردار!"], l:"دارد باران می‌آید، چترت را بردار!" },
    { s:4, t:"satz", f:"Bilde den Satz (ugs.): „Ich weiß nicht, wo er/sie wohnt.“", w:["نمی‌دونم","کجا","زندگی","می‌کنه."], l:"نمی‌دونم کجا زندگی می‌کنه." },
    { s:5, t:"sprechen", f:"Übersetze ins Umgangssprachliche: „Wir wollten gestern zu euch kommen, aber es hat stark geregnet.“", l:"دیروز می‌خواستیم بیایم خونه‌تون، ولی خیلی بارون اومد." },
    { s:5, t:"sprechen", f:"Lies vor – und übertrage ins Gesprochene:", wTitel:"Text:", w:["امروز صبح به بازار رفتم و برای مادرم یک شال خریدم. او آن را خیلی دوست داشت."], l:"امروز صبح رفتم بازار و برای مامانم یه شال خریدم. خیلی دوستش داشت." }
  ]},
  { id:"modal", name:"müssen · können · wollen", icon:"🎯", fragen:[
    { s:1, f:"„Ich muss arbeiten.“", o:["باید کار کنم.","باید کار می‌کنم.","باید کار کردم.","باید کار کنی."] },
    { s:1, f:"„Kannst du kommen?“ (ugs.)", o:["می‌تونی بیای؟","می‌تونی میای؟","می‌تونی اومدی؟","می‌تونم بیای؟"] },
    { s:2, f:"„Ich will ein Zimmer mieten.“ (ugs.)", o:["می‌خوام یه اتاق اجاره کنم.","می‌خوام یه اتاق اجاره می‌کنم.","می‌خوام یه اتاق اجاره کردم.","می‌خوای یه اتاق اجاره کنم."] },
    { s:2, f:"„Hier darf man nicht parken.“", o:["این‌جا نباید پارک کرد.","این‌جا باید پارک کرد.","این‌جا نمی‌خوام پارک کنم.","این‌جا پارک نکردم."] },
    { s:3, t:"sprechen", f:"Sag drei Dinge, die du vor einer Reise machen musst.", w:["باید"], l:"باید بلیت بخرم، چمدونم رو ببندم و یه هتل رزرو کنم." },
    { s:3, t:"satz", f:"Bilde die Frage (ugs.): „Kann ich mit Karte bezahlen?“", w:["می‌تونم","با","کارت","حساب","کنم؟"], l:"می‌تونم با کارت حساب کنم؟" },
    { s:4, t:"sprechen", f:"Übersetze (ugs.): „Wir wollten ein Haus mit Garten kaufen, aber wir konnten es nicht bezahlen.“", l:"می‌خواستیم یه خونه با حیاط بخریم، ولی نتونستیم پولش رو بدیم." },
    { s:4, t:"sprechen", f:"Ratschläge mit باید und نباید: Ein Freund reist zum ersten Mal in den Iran – drei Tipps!", l:"باید حتماً چای و دوغ امتحان کنی! نباید تعارف‌ها رو همیشه جدی بگیری. باید حتماً یزد و اصفهان رو ببینی." },
    { s:5, t:"sprechen", f:"Übersetze (ugs.): „Du musst mich morgen unbedingt anrufen – ich will wissen, ob ihr gut angekommen seid.“", l:"فردا حتماً باید بهم زنگ بزنی – می‌خوام بدونم خوب رسیدین یا نه." },
    { s:5, t:"sprechen", f:"Diskussion: Was muss eine gute Wohnung haben – und was ist nicht so wichtig?", w:["باید","لازم نیست","به نظرِ من"], l:"(frei) به نظرِ من یه خونه‌ی خوب باید نورگیر باشه … لازم نیست خیلی بزرگ باشه." }
  ]},
  { id:"rollen", name:"Rollenspiele", icon:"🎭", fragen:[
    { s:1, t:"sprechen", f:"Begrüße deine neue Nachbarin und stell dich vor (ugs.).", l:"سلام! من همسایه‌ی جدیدتونم، اسمم … ـه. خوشبختم!" },
    { s:1, t:"sprechen", f:"Bestelle im Café einen Tee und ein Stück Kuchen.", l:"سلام، یه چای و یه تیکه کیک لطفاً." },
    { s:2, t:"sprechen", f:"Lade jemanden für Freitagabend zum Essen ein.", l:"جمعه شب بیا خونه‌ی ما شام بخوریم!" },
    { s:2, t:"sprechen", f:"Frag im Laden, ob es den Mantel eine Nummer größer gibt.", l:"ببخشید، این مانتو یه سایز بزرگ‌تر هم دارین؟" },
    { s:3, t:"sprechen", f:"Zu zweit: Ihr sucht zusammen eine WG. Einigt euch auf Stadtteil und Budget.", w:["محله","حداکثر","موافقم / مخالفم"], l:"(frei) – من یه محله‌ی آروم می‌خوام. – موافقم، ولی حداکثر ده میلیون. …" },
    { s:3, t:"sprechen", f:"Du bist Reiseleiter/in: Begrüße die Gruppe und erkläre das Programm für morgen.", w:["فردا صبح","ساعتِ","بعد از ناهار"], l:"سلام به همگی! فردا صبح ساعتِ هشت راه می‌افتیم … بعد از ناهار …" },
    { s:4, t:"sprechen", f:"Zu zweit: Ein Gast kommt zu spät zum Essen und entschuldigt sich – die Gastgeberin macht Taarof.", l:"– ببخشید، خیلی دیر کردم! ترافیک بود. – اختیار دارین، خوش اومدین، بفرمایید! …" },
    { s:4, t:"sprechen", f:"Am Telefon: Verschiebe ein Abendessen im Restaurant auf nächste Woche – mit Grund.", l:"سلام، ببخشید، امشب نمی‌تونم بیام، چون … می‌شه بذاریمش برای هفته‌ی بعد؟" },
    { s:5, t:"sprechen", f:"Streit in der WG: Wer räumt die Küche auf? Findet zu zweit eine Lösung – je 4 Sätze.", l:"(frei) – آشپزخونه باز کثیفه! – من دیروز تمیزش کردم … – بیا یه برنامه بنویسیم …" },
    { s:5, t:"sprechen", f:"Talkshow: Stadt oder Land – wo lebt man besser? Zwei Personen, zwei Meinungen, eine Minute.", l:"(frei) به نظرِ من … چون … – ولی من فکر می‌کنم …" }
  ]}
];
window.JEOPARDY_FINALE = [
  { kat:"Wohnen", f:"رهن ist …", o:["die Kaution","die Miete","der Makler","die Nebenkosten"] },
  { kat:"Zu Gast", f:"Der Gast sagt دستتون درد نکنه – du antwortest:", o:["نوشِ جان!","بفرمایید تو!","تعارف نکن!","سفر به خیر!"] },
  { kat:"Reisen", f:"„Wir haben den Zug verpasst.“ (ugs.)", o:["به قطار نرسیدیم.","قطار رو رسیدیم.","قطار به ما نرسید.","قطار رو گم کردیم."] },
  { kat:"Umgangssprache", f:"Schriftsprache für بهش گفتم:", o:["به او گفتم","بهش گفتم","به من گفت","به او گفت"] },
  { kat:"Modalverben", f:"„Ich konnte nicht kommen.“ (ugs.)", o:["نتونستم بیام.","نمی‌تونم بیام.","نتونستم اومدم.","نخواستم بیام."] },
  { kat:"Küche", f:"دم کشیدن bedeutet …", o:["ziehen / garen lassen","braten","schneiden","umrühren"] }
];
