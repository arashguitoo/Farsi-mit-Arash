/* =========================================================
   JEOPARDY – Anfänger (Persisch I) bis L11 · Präsenz · Präsens & viel Sprechen
   Aufbau je Kategorie: 100–200 Auswahl am Handy · 300–500 Sätze bauen/ordnen, Lesen, 🗣️ Sprechen
   ========================================================= */
window.JEOPARDY_TITEL = "Anfänger bis L11 · Präsens & Sprechen";
window.JEOPARDY_KATEGORIEN = [
  { id:"alltag", name:"Mein Alltag", icon:"☀️", fragen:[
    { s:1, f:"„Ich trinke Tee.“", o:["من چای می‌نوشم.","من چای نوشیدم.","من چای می‌نوشد.","من چای نوشیدن."] },
    { s:1, f:"„er/sie kommt“", o:["می‌آید","می‌آمد","آمد","می‌آیم"] },
    { s:2, f:"„Wir arbeiten freitags nicht.“", o:["ما جمعه‌ها کار نمی‌کنیم.","ما جمعه‌ها کار نکردیم.","ما جمعه‌ها کار نمی‌کنند.","ما جمعه‌ها نه کار می‌کنیم."] },
    { s:2, t:"satz", f:"Bilde den Satz: „Er/Sie fährt mit dem Bus.“", w:["او","با","اتوبوس","می‌رود."], l:"او با اتوبوس می‌رود." },
    { s:3, t:"sprechen", f:"Übersetze: „Morgens esse ich Brot und Käse und trinke Tee.“", l:"صبح‌ها نان و پنیر می‌خورم و چای می‌نوشم." },
    { s:3, t:"satz", f:"Bilde den Satz: „Die Studierenden lernen in der Bibliothek.“", w:["دانشجوها","در","کتابخانه","درس","می‌خوانند."], l:"دانشجوها در کتابخانه درس می‌خوانند." },
    { s:4, t:"sprechen", f:"Erzähl von deinem Morgen – 3 Sätze mit diesen Verben und mit Uhrzeit:", w:["بیدار می‌شوم","دوش می‌گیرم","صبحانه می‌خورم","می‌روم"], l:"من ساعتِ هفت بیدار می‌شوم. بعد دوش می‌گیرم و صبحانه می‌خورم. ساعتِ هشت به سرِ کار می‌روم." },
    { s:4, t:"sprechen", f:"Frag die Person neben dir nach ihrem Tag – 3 Fragen im Präsens. Sie antwortet!", w:["ساعتِ چند","کجا","با چی"], l:"ساعتِ چند بیدار می‌شوی؟ کجا کار می‌کنی؟ با چی به سرِ کار می‌روی؟" },
    { s:5, t:"sprechen", f:"Übersetze: „Normalerweise kommt sie um sechs nach Hause, aber heute arbeitet sie bis spät.“", l:"او معمولاً ساعتِ شش به خانه می‌آید، ولی امروز تا دیروقت کار می‌کند.", alt:["معمولاً ساعتِ شش به خانه می‌آید، اما امروز تا دیر وقت کار می‌کند."] },
    { s:5, t:"sprechen", f:"Was machen du und deine Familie am Wochenende? Mindestens 4 Sätze – auch mit „wir“ und „sie“!", w:["ما","آنها","معمولاً","گاهی"], l:"آخرِ هفته‌ها ما معمولاً دیر بیدار می‌شویم. با هم صبحانه می‌خوریم. گاهی به پارک می‌رویم. پدر و مادرم شب‌ها فیلم می‌بینند." }
  ]},
  { id:"zeit", name:"Uhrzeit & Wochentage", icon:"⏰", fragen:[
    { s:1, f:"Was bedeutet: ساعت هفت و نیم است.", o:["Es ist halb acht.","Es ist sieben Uhr.","Es ist halb sieben.","Es ist Viertel nach sieben."] },
    { s:1, f:"„Montag“", o:["دوشنبه","یکشنبه","سه‌شنبه","شنبه"] },
    { s:2, f:"„Viertel vor acht“", o:["یک ربع به هشت","هشت و ربع","هفت و ربع","یک ربع به هفت"] },
    { s:2, f:"Was bedeutet: امروز چند شنبه است؟", o:["Welcher Wochentag ist heute?","Wie spät ist es?","Wie viel kostet das?","Wann kommst du?"] },
    { s:3, t:"sprechen", f:"Sag die Uhrzeiten auf Persisch:", wTitel:"Uhrzeiten:", w:["8:15","6:30","9:45"], l:"ساعت هشت و ربع است. · ساعت شش و نیم است. · ساعت یک ربع به ده است." },
    { s:3, t:"satz", f:"Bilde den Satz: „Der Kurs beginnt um neun.“", w:["کلاس","ساعتِ","نه","شروع","می‌شود."], l:"کلاس ساعتِ نه شروع می‌شود." },
    { s:4, t:"lesen", txt:"سارا شنبه‌ها ساعتِ هشت به دانشگاه می‌رود. کلاسش ساعتِ نه شروع می‌شود و ساعتِ دوازده تمام می‌شود. بعد از ظهر در یک کافه کار می‌کند.", f:"Was macht Sara samstags nachmittags?", o:["Sie arbeitet in einem Café.","Sie hat Unterricht.","Sie schläft.","Sie geht in den Park."] },
    { s:4, t:"sprechen", f:"Übersetze: „Am Dienstag stehe ich um Viertel vor sieben auf.“", l:"سه‌شنبه ساعتِ یک ربع به هفت بیدار می‌شوم." },
    { s:5, t:"sprechen", f:"Dein Wochenplan: Sag für drei Tage, was du wann machst.", w:["شنبه","دوشنبه","چهارشنبه","ساعتِ …"], l:"شنبه ساعتِ ده به کلاسِ فارسی می‌روم. دوشنبه تا ساعتِ پنج کار می‌کنم. چهارشنبه شب با دوستم شام می‌خورم." },
    { s:5, t:"sprechen", f:"Übersetze: „Der Bus kommt um zwanzig nach sieben, deshalb gehe ich um sieben aus dem Haus.“", l:"اتوبوس ساعتِ هفت و بیست دقیقه می‌آید، برای همین ساعتِ هفت از خانه می‌روم." }
  ]},
  { id:"konn", name:"weil · aber · deshalb", icon:"🔀", fragen:[
    { s:1, f:"„aber“", o:["ولی","چون","یا","و"] },
    { s:1, f:"„Trinkst du Tee oder Kaffee?“", o:["چای می‌نوشی یا قهوه؟","چای می‌نوشی و قهوه؟","چای می‌نوشی ولی قهوه؟","چای می‌نوشی چون قهوه؟"] },
    { s:2, f:"„…, weil es regnet.“", o:["…، چون باران می‌بارد.","…، برای همین باران می‌بارد.","…، ولی باران می‌بارد.","…، یا باران می‌بارد."] },
    { s:2, f:"„Es ist kalt, deshalb ziehe ich eine Jacke an.“", o:["هوا سرد است، برای همین ژاکت می‌پوشم.","هوا سرد است، چون ژاکت می‌پوشم.","هوا سرد است، ولی ژاکت می‌پوشم.","هوا سرد است، یا ژاکت می‌پوشم."] },
    { s:3, t:"satz", f:"Bilde den Satz: „Heute bleibe ich zu Hause, weil ich krank bin.“", w:["امروز","در","خانه","می‌مانم،","چون","مریض","هستم."], l:"امروز در خانه می‌مانم، چون مریض هستم." },
    { s:3, t:"sprechen", f:"Verbinde die beiden Sätze mit چون:", wTitel:"Sätze:", w:["فردا امتحان دارم.","امشب درس می‌خوانم."], l:"امشب درس می‌خوانم، چون فردا امتحان دارم.", alt:["چون فردا امتحان دارم، امشب درس می‌خوانم."] },
    { s:4, t:"sprechen", f:"Und jetzt mit برای همین:", wTitel:"Sätze:", w:["فردا امتحان دارم.","امشب درس می‌خوانم."], l:"فردا امتحان دارم، برای همین امشب درس می‌خوانم." },
    { s:4, t:"sprechen", f:"Beende den Satz zweimal – einmal mit چون, einmal mit ولی:", wTitel:"Satzanfang:", w:["من فارسی می‌خوانم …"], l:"من فارسی می‌خوانم، چون ایران را دوست دارم. · من فارسی می‌خوانم، ولی وقتِ زیادی ندارم." },
    { s:5, t:"sprechen", f:"Übersetze: „Ich mag den Sommer, weil wir ans Meer fahren, aber der Winter in Kiel ist lang.“", l:"من تابستان را دوست دارم، چون به دریا می‌رویم، ولی زمستان در کیل طولانی است." },
    { s:5, t:"sprechen", f:"Erzähl in 4 Sätzen von deinem Tag – benutze alle vier Wörter:", w:["اول","بعد","چون","برای همین"], l:"اول صبحانه می‌خورم. بعد به سرِ کار می‌روم. ظهر خسته هستم، چون زیاد کار می‌کنم. برای همین بعد از ظهر کمی می‌خوابم." }
  ]},
  { id:"fragen", name:"Fragen stellen", icon:"❓", fragen:[
    { s:1, f:"„Wo wohnst du?“", o:["کجا زندگی می‌کنی؟","کی زندگی می‌کنی؟","چرا زندگی می‌کنی؟","چطور زندگی می‌کنی؟"] },
    { s:1, f:"„Wann kommst du?“", o:["کی می‌آیی؟","کجا می‌آیی؟","چه می‌آیی؟","کدام می‌آیی؟"] },
    { s:2, f:"Was bedeutet: مگر تو قهوه نمی‌نوشی؟", o:["Trinkst du etwa keinen Kaffee?","Warum trinkst du keinen Kaffee?","Du trinkst keinen Kaffee.","Trinkst du Kaffee oder nicht?"] },
    { s:2, f:"تو ماشین نداری؟ – Du HAST ein Auto. Du sagst:", o:["چرا، دارم.","نه، دارم.","بله، ندارم.","آیا دارم."] },
    { s:3, t:"sprechen", f:"Stell die passende Frage zu dieser Antwort:", wTitel:"Antwort:", w:["با اتوبوس به کلاس می‌آیم."], l:"با چی به کلاس می‌آیی؟", alt:["چطور به کلاس می‌آیی؟"] },
    { s:3, t:"sprechen", f:"Stell die passende Frage zu dieser Antwort:", wTitel:"Antwort:", w:["چون فردا امتحان دارم."], l:"چرا امشب درس می‌خوانی؟" },
    { s:4, t:"sprechen", f:"Interview: Stell der Person neben dir 4 Fragen mit diesen Wörtern – sie antwortet!", w:["کجا","کی","چرا","با کی"], l:"کجا زندگی می‌کنی؟ کی بیدار می‌شوی؟ چرا فارسی می‌خوانی؟ با کی زندگی می‌کنی؟" },
    { s:4, t:"satz", f:"Bilde die Frage: „Wo arbeitet dein Bruder?“", w:["برادرت","کجا","کار","می‌کند؟"], l:"برادرت کجا کار می‌کند؟" },
    { s:5, t:"sprechen", f:"Übersetze: „Hast du etwa keine Zeit? – Doch, ich habe heute Abend Zeit.“", l:"مگر وقت نداری؟ – چرا، امشب وقت دارم." },
    { s:5, t:"sprechen", f:"Mach aus dem Satz drei Fragen: Ja/Nein-Frage, W-Frage und eine Frage mit مگر.", wTitel:"Satz:", w:["سارا هر روز ورزش می‌کند."], l:"آیا سارا هر روز ورزش می‌کند؟ · سارا کی ورزش می‌کند؟ · مگر سارا هر روز ورزش نمی‌کند؟" }
  ]},
  { id:"gestern", name:"Heute & gestern", icon:"⏪", fragen:[
    { s:1, f:"„ich ging“", o:["رفتم","می‌روم","رفت","رفتی"] },
    { s:1, f:"„ich gehe“", o:["می‌روم","رفتم","می‌رود","می‌روی"] },
    { s:2, f:"„Gestern habe ich nicht gearbeitet.“", o:["دیروز کار نکردم.","دیروز کار نمی‌کنم.","دیروز کار نکرد.","دیروز نه کار کردم."] },
    { s:2, f:"„Jeden Tag trinke ich Tee, aber gestern habe ich Kaffee getrunken.“", o:["هر روز چای می‌نوشم، ولی دیروز قهوه نوشیدم.","هر روز چای نوشیدم، ولی دیروز قهوه می‌نوشم.","هر روز چای می‌نوشم، ولی دیروز قهوه می‌نوشم.","هر روز چای نوشیدم، ولی دیروز قهوه نوشیدم."] },
    { s:3, t:"sprechen", f:"Setze den Satz ins Präteritum (gestern):", wTitel:"Satz:", w:["هر روز ساعتِ هفت بیدار می‌شوم."], l:"دیروز ساعتِ هفت بیدار شدم." },
    { s:3, t:"reihe", f:"Bring Minas gestrigen Tag in die richtige Reihenfolge:", w:["دیروز صبح زود بیدار شد.","صبحانه خورد و قهوه نوشید.","بعد به دانشگاه رفت.","شب با دوستانش شام خورد."] },
    { s:4, t:"sprechen", f:"Setze den Satz ins Präsens (jeden Tag):", wTitel:"Satz:", w:["دیروز با دوستم به پارک رفتیم و بستنی خوردیم."], l:"هر روز با دوستم به پارک می‌رویم و بستنی می‌خوریم." },
    { s:4, t:"sprechen", f:"Übersetze: „Normalerweise kocht meine Mutter, aber gestern hat mein Vater gekocht.“", l:"معمولاً مادرم غذا می‌پزد، ولی دیروز پدرم غذا پخت." },
    { s:5, t:"sprechen", f:"Was machst du normalerweise sonntags – und was hast du letzten Sonntag gemacht? Je 2 Sätze.", w:["معمولاً","یکشنبه‌ی گذشته"], l:"یکشنبه‌ها معمولاً دیر بیدار می‌شوم و کتاب می‌خوانم. یکشنبه‌ی گذشته به دیدنِ مادربزرگم رفتم و با هم ناهار خوردیم." },
    { s:5, t:"sprechen", f:"Übersetze: „Wir haben gestern nichts gegessen, weil wir keine Zeit hatten.“", l:"ما دیروز هیچ‌چیز نخوردیم، چون وقت نداشتیم." }
  ]},
  { id:"familie", name:"Familie · mein & dein", icon:"👨‍👩‍👧", fragen:[
    { s:1, f:"„meine Schwester“", o:["خواهرم","خواهرت","خواهرش","خواهرمان"] },
    { s:1, f:"„dein Vater“", o:["پدرت","پدرم","پدرش","پدرتان"] },
    { s:2, f:"„Ihr (3. Person Sg.) Bruder wohnt in Teheran.“", o:["برادرش در تهران زندگی می‌کند.","برادرت در تهران زندگی می‌کند.","برادرش در تهران زندگی می‌کنند.","برادرم در تهران زندگی کرد."] },
    { s:2, f:"„Wir haben zwei Kinder.“", o:["ما دو بچه داریم.","ما دو بچه‌ها داریم.","ما دو بچه دارند.","ما بچه دو داریم."] },
    { s:3, t:"sprechen", f:"Übersetze: „Meine Mutter ist Lehrerin und mein Vater arbeitet in einem Krankenhaus.“", l:"مادرم معلم است و پدرم در یک بیمارستان کار می‌کند." },
    { s:3, t:"satz", f:"Bilde den Satz: „Das Haus meiner Großmutter ist groß.“", w:["خانه‌ی","مادربزرگم","بزرگ","است."], l:"خانه‌ی مادربزرگم بزرگ است." },
    { s:4, t:"sprechen", f:"Stell ein Familienmitglied vor – 4 Sätze mit diesen Wörtern:", w:["دارم","اسمش","زندگی می‌کند","دوست دارد"], l:"من یک برادر دارم. اسمش علی است. او در برلین زندگی می‌کند. او فوتبال خیلی دوست دارد." },
    { s:4, t:"lesen", txt:"من دو خواهر دارم. خواهرِ بزرگم، مریم، در شیراز زندگی می‌کند و دو بچه دارد. خواهرِ کوچکم دانشجو است و با پدر و مادرم زندگی می‌کند.", f:"Wer wohnt bei den Eltern?", o:["die jüngere Schwester","die ältere Schwester","Maryam","Maryams Kinder"] },
    { s:5, t:"sprechen", f:"Zu zweit: Fragt euch gegenseitig nach Familie – mit ـت und ـش in der Frage, ـم in der Antwort.", w:["برادرت","خواهرش","پدرم"], l:"برادرت کجا زندگی می‌کند؟ – برادرم در کیل زندگی می‌کند. · خواهرش چه کار می‌کند؟ – خواهرش پرستار است." },
    { s:5, t:"sprechen", f:"Übersetze: „Ihre (3. Person Pl.) Kinder fahren jeden Tag mit dem Fahrrad zur Schule.“", l:"بچه‌هایشان هر روز با دوچرخه به مدرسه می‌روند." }
  ]},
  { id:"essen", name:"Essen & mögen", icon:"🍲", fragen:[
    { s:1, f:"„Ich mag Reis.“", o:["من برنج دوست دارم.","من برنج دوست هستم.","من دوست برنج دارم.","من برنج دوست دارد."] },
    { s:1, f:"خورش ist …", o:["ein Schmorgericht zu Reis","ein Getränk","ein Brot","ein Nachtisch"] },
    { s:2, f:"„Magst du dieses Essen?“", o:["این غذا را دوست داری؟","این غذا دوست داری را؟","را این غذا دوست داری؟","این غذا را دوست دارم؟"] },
    { s:2, f:"„Wir essen kein Fleisch.“", o:["ما گوشت نمی‌خوریم.","ما گوشت نخوردیم.","ما گوشت نمی‌خورند.","ما نه گوشت می‌خوریم."] },
    { s:3, t:"sprechen", f:"Übersetze: „Zum Frühstück esse ich Brot, Käse und Walnüsse.“", l:"صبحانه نان و پنیر و گردو می‌خورم." },
    { s:3, t:"sprechen", f:"Sag, was du magst und was nicht – je zwei Sachen.", w:["دوست دارم","دوست ندارم"], l:"من کباب و برنج دوست دارم، ولی ماهی و قهوه دوست ندارم." },
    { s:4, t:"satz", f:"Bilde den Satz: „Iraner/innen essen normalerweise spät zu Abend.“", w:["ایرانی‌ها","معمولاً","شام","را","دیر","می‌خورند."], alt:["ایرانی‌ها شام را معمولاً دیر می‌خورند"], l:"ایرانی‌ها معمولاً شام را دیر می‌خورند." },
    { s:4, t:"sprechen", f:"Im Restaurant: Bestelle für dich und deinen Freund / deine Freundin – höflich, 2–3 Sätze.", w:["لطفاً","برای من","برای دوستم","دو تا"], l:"لطفاً برای من یک کباب با برنج، و برای دوستم یک خورش. دو تا چای هم لطفاً." },
    { s:5, t:"sprechen", f:"Übersetze: „Meine Schwester mag keinen Fisch, deshalb kochen wir heute ein Schmorgericht.“", l:"خواهرم ماهی دوست ندارد، برای همین امروز خورش می‌پزیم." },
    { s:5, t:"sprechen", f:"Dein Lieblingsessen: Was ist es, wann isst du es und warum magst du es?", w:["غذای موردِ علاقه‌ام","معمولاً","چون"], l:"غذای موردِ علاقه‌ام قورمه‌سبزی است. معمولاً جمعه‌ها با خانواده‌ام آن را می‌خورم. آن را دوست دارم، چون خیلی خوشمزه است." }
  ]},
  { id:"wetter", name:"Wetter & Jahreszeiten", icon:"🌦️", fragen:[
    { s:1, f:"Was bedeutet: هوا آفتابی است.", o:["Es ist sonnig.","Es regnet.","Es ist bewölkt.","Es schneit."] },
    { s:1, f:"„Winter“", o:["زمستان","تابستان","بهار","پاییز"] },
    { s:2, f:"„Es schneit.“", o:["برف می‌بارد.","باران می‌بارد.","هوا ابری است.","برف است."] },
    { s:2, f:"„Wie ist das Wetter?“", o:["هوا چطور است؟","هوا کجاست؟","هوا چند است؟","هوا کی است؟"] },
    { s:3, t:"sprechen", f:"Beschreibe das Wetter heute – zwei Sätze.", w:["هوا","درجه","ابری","سرد"], l:"امروز هوا ابری و سرد است. دما پنج درجه است." },
    { s:3, t:"sprechen", f:"Welche Jahreszeit magst du am liebsten – und warum?", w:["چون"], l:"من بهار را دوست دارم، چون هوا خنک و زیباست." },
    { s:4, t:"satz", f:"Bilde den Satz: „Im Sommer ist es heiß, deshalb fahren wir ans Meer.“", w:["در","تابستان","هوا","گرم","است،","برای همین","به","دریا","می‌رویم."], l:"در تابستان هوا گرم است، برای همین به دریا می‌رویم." },
    { s:4, t:"lesen", txt:"در شیراز بهار خیلی زیباست. هوا خنک است و همه‌جا گل هست. تابستان خیلی گرم است، برای همین مردم شب‌ها بیرون می‌روند.", f:"Warum gehen die Leute im Sommer abends raus?", o:["weil es tagsüber sehr heiß ist","weil die Blumen blühen","weil es regnet","weil es kühl ist"] },
    { s:5, t:"sprechen", f:"Übersetze: „In Kiel regnet es oft, aber im Frühling ist das Wetter schön.“", l:"در کیل اغلب باران می‌بارد، ولی در بهار هوا خوب است.", alt:["در کیل اغلب باران می‌بارد، اما بهار هوا زیباست."] },
    { s:5, t:"sprechen", f:"Wetterbericht! Sag das Wetter für alle drei Städte – mit Temperatur.", wTitel:"Heute:", w:["تهران ☀️ ۳۰ درجه","کیل 🌧️ ۱۲ درجه","تبریز ❄️ سرد"], l:"در تهران هوا آفتابی است و دما سی درجه است. در کیل باران می‌بارد و دما دوازده درجه است. در تبریز برف می‌بارد و هوا خیلی سرد است." }
  ]},
  { id:"mengen", name:"alle · einige · niemand", icon:"🚫", fragen:[
    { s:1, f:"„Niemand ist zu Hause.“", o:["هیچ‌کس خانه نیست.","هیچ‌کس خانه است.","کسی خانه است.","همه خانه نیستند."] },
    { s:1, f:"„alle Studierenden“", o:["همه‌ی دانشجوها","همه دانشجو","بعضی دانشجوها","هیچ دانشجو"] },
    { s:2, f:"„Ich esse morgens nichts.“", o:["صبح‌ها هیچ‌چیز نمی‌خورم.","صبح‌ها هیچ‌چیز می‌خورم.","صبح‌ها چیزی می‌خورم.","صبح‌ها هیچ‌کس نمی‌خورم."] },
    { s:2, f:"„Ich trinke weder Tee noch Kaffee.“", o:["نه چای می‌نوشم نه قهوه.","نه چای نمی‌نوشم نه قهوه.","هم چای می‌نوشم هم قهوه.","یا چای می‌نوشم یا قهوه."] },
    { s:3, t:"sprechen", f:"Übersetze: „Einige meiner Freunde sprechen Persisch.“", l:"بعضی از دوستانم فارسی صحبت می‌کنند." },
    { s:3, t:"sprechen", f:"Antworte auf beide Fragen mit „nein“ und هیچ‌…:", wTitel:"Fragen:", w:["کسی خانه است؟","چیزی می‌خوری؟"], l:"نه، هیچ‌کس خانه نیست. · نه، هیچ‌چیز نمی‌خورم." },
    { s:4, t:"satz", f:"Bilde den Satz: „Alle meine Freunde mögen sowohl Tee als auch Kaffee.“", w:["همه‌ی","دوستانم","هم","چای","دوست","دارند","هم","قهوه."], l:"همه‌ی دوستانم هم چای دوست دارند هم قهوه." },
    { s:4, t:"sprechen", f:"Drei Sätze über unseren Kurs – mit همه, بعضی und هیچ‌کس:", w:["همه","بعضی","هیچ‌کس"], l:"همه فارسی دوست دارند. بعضی از ما در کیل زندگی می‌کنند. هیچ‌کس دیر نمی‌آید." },
    { s:5, t:"sprechen", f:"Übersetze: „Niemand isst Fisch, aber alle trinken Tee.“", l:"هیچ‌کس ماهی نمی‌خورد، ولی همه چای می‌نوشند." },
    { s:5, t:"sprechen", f:"Übersetze: „Mein Bruder hat weder ein Auto noch ein Fahrrad, deshalb geht er zu Fuß.“", l:"برادرم نه ماشین دارد نه دوچرخه، برای همین پیاده می‌رود." }
  ]},
  { id:"erzaehl", name:"Erzähl mal!", icon:"🎤", fragen:[
    { s:1, t:"sprechen", f:"Stell dich vor: Name, woher du kommst, wo du wohnst – 3 Sätze.", l:"اسمِ من … است. من آلمانی هستم. در کیل زندگی می‌کنم." },
    { s:1, t:"sprechen", f:"Sag zu jedem Bild einen Satz im Präsens:", wTitel:"Bilder:", w:["☕","🚌","📚"], l:"من قهوه می‌نوشم. · او با اتوبوس می‌رود. · ما کتاب می‌خوانیم." },
    { s:2, t:"sprechen", f:"Sag drei Dinge, die du jeden Tag machst.", l:"هر روز صبحانه می‌خورم، کار می‌کنم و شب کتاب می‌خوانم." },
    { s:2, t:"sprechen", f:"Was machst du nie – und was immer? Zwei Sätze.", w:["هیچ‌وقت","همیشه"], l:"من هیچ‌وقت دیر نمی‌خوابم. همیشه صبحانه می‌خورم." },
    { s:3, t:"sprechen", f:"Bildergeschichte: Was macht Ali jeden Morgen?", wTitel:"Bilder:", w:["⏰ ۷:۰۰","🚿","🍳","🚲","🏢"], l:"علی ساعتِ هفت بیدار می‌شود. دوش می‌گیرد و صبحانه می‌خورد. بعد با دوچرخه به سرِ کار می‌رود." },
    { s:3, t:"sprechen", f:"Und gestern? Erzähl dieselbe Geschichte im Präteritum!", wTitel:"Bilder:", w:["⏰ ۷:۰۰","🚿","🍳","🚲","🏢"], l:"علی دیروز ساعتِ هفت بیدار شد. دوش گرفت و صبحانه خورد. بعد با دوچرخه به سرِ کار رفت." },
    { s:4, t:"sprechen", f:"Dein perfekter Samstag – 4 Sätze mit diesen Wörtern:", w:["اول","بعد","چون","در آخر"], l:"اول دیر بیدار می‌شوم. بعد با دوستانم در کافه صبحانه می‌خوریم. بعد از ظهر به پارک می‌رویم، چون هوا خوب است. در آخر شب فیلم می‌بینیم." },
    { s:4, t:"sprechen", f:"Wer bin ich? Beschreibe einen Beruf in 3 Sätzen – die anderen raten!", w:["هر روز","کار می‌کنم","در"], l:"(z. B.) من هر روز در بیمارستان کار می‌کنم. به بیمارها کمک می‌کنم. شب‌ها هم گاهی کار می‌کنم. – پرستار" },
    { s:5, t:"sprechen", f:"Eine Minute ohne Pause: Erzähl von deiner Familie und eurem Alltag!", hinweis:"Präsens, mindestens 6 Sätze – die anderen zählen mit.", l:"(frei) z. B.: من یک خواهر و یک برادر دارم. خواهرم در تهران زندگی می‌کند و هر روز با مترو به سرِ کار می‌رود …" },
    { s:5, t:"sprechen", f:"Stadt oder Dorf? Sag zwei Gründe – einen mit چون und einen mit برای همین.", l:"من شهر را دوست دارم، چون همه‌چیز نزدیک است. · روستا آرام است، برای همین آنجا خوب می‌خوابم." }
  ]}
];
window.JEOPARDY_FINALE = [
  { kat:"Präsens", f:"„Sie (Pl.) gehen nicht.“", o:["نمی‌روند.","نرفتند.","نمی‌رود.","نمی‌رویم."] },
  { kat:"weil · aber · deshalb", f:"باران می‌بارد، … – „Es regnet, deshalb bleiben wir zu Hause.“", o:["برای همین در خانه می‌مانیم.","چون در خانه می‌مانیم.","ولی در خانه می‌مانیم.","یا در خانه می‌مانیم."] },
  { kat:"مگر & چرا", f:"مگر هوا سرد نیست؟ – „Doch, es ist sehr kalt.“", o:["چرا، خیلی سرد است.","نه، خیلی سرد است.","بله، سرد نیست.","مگر، خیلی سرد است."] },
  { kat:"Uhrzeit", f:"„Viertel nach neun“", o:["نه و ربع","یک ربع به نه","ده و ربع","نه و نیم"] },
  { kat:"mein & dein", f:"„Seine/Ihre Kinder gehen zur Schule.“", o:["بچه‌هایش به مدرسه می‌روند.","بچه‌هایت به مدرسه می‌روند.","بچه‌هایش به مدرسه می‌رود.","بچه‌هایم به مدرسه رفتند."] },
  { kat:"niemand & nichts", f:"„Niemand hat etwas gesagt.“", o:["هیچ‌کس چیزی نگفت.","هیچ‌کس چیزی گفت.","کسی هیچ‌چیز گفت.","هیچ‌کس نمی‌گوید."] }
];
