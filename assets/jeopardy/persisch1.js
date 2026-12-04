/* =========================================================
   GRAMMATIK-JEOPARDY PERSISCH – Fragenkatalog Persisch I (L1–L10)
   Typen:  (ohne t) Auswahl: o[0] richtig – wird bei jeder Frage neu gemischt
           t:"lesen"  kurzer Text (txt) + Auswahlfrage
           t:"satz"   Satz bauen: w = Bausteine in richtiger Reihenfolge, alt = weitere richtige Reihenfolgen, l = Lösung
           t:"reihe"  Reihenfolge: w = Teile in richtiger Reihenfolge
   s = Stufe 1–5 (100–500 Punkte)
   ========================================================= */
window.JEOPARDY_TITEL = "Persisch I · L1–L10";
window.JEOPARDY_KATEGORIEN = (window.JEOPARDY_KATEGORIEN || []).concat([
  { id:"sein", name:"sein – هستن", icon:"🟰", fragen:[
    { s:1, f:"„Ich bin Student/in.“", o:["من دانشجو هستم.","من دانشجو هستی.","من دانشجو است.","من دانشجو هستند."] },
    { s:1, f:"„Er/Sie ist Lehrer/in.“", o:["او معلم است.","او معلم هستم.","او معلم هستیم.","او معلم هستید."] },
    { s:2, f:"„Wir sind nicht müde.“", o:["ما خسته نیستیم.","ما خسته نهستیم.","ما نه خسته هستیم.","ما خسته نیست."] },
    { s:2, t:"satz", f:"Bilde den Satz: „Bist du Iraner/in?“", w:["آیا","تو","ایرانی","هستی؟"], l:"آیا تو ایرانی هستی؟" },
    { s:3, f:"„Ich bin froh.“ – die Kurzform", o:["خوشحالم.","خوشحالی.","خوشحالیم.","خوشحالند."] },
    { s:3, f:"„شما کجایی هستید؟“ – Welche Antwort passt?", o:["من آلمانی هستم.","من آلمانی هستید.","شما آلمانی هستم.","من آلمانی است."] },
    { s:4, t:"lesen", txt:"سلام! من سارا هستم. من آلمانی هستم، ولی مادرم ایرانی است. من دانشجو نیستم؛ من پرستار هستم.", f:"Was ist Sara von Beruf?", o:["Pflegekraft","Studentin","Lehrerin","Ärztin"] },
    { s:4, f:"„Ihr seid nicht zu Hause.“", o:["شما خانه نیستید.","شما خانه نیستیم.","شما خانه هستید نه.","شما نیستید خانه."] },
    { s:5, t:"reihe", f:"Bring das Gespräch in die richtige Reihenfolge:", w:["سلام! حال شما چطور است؟","خوبم، ممنون. شما چطورید؟","من هم خوبم. شما ایرانی هستید؟","نه، من افغانی هستم."] },
    { s:5, f:"Welcher Satz ist FALSCH?", o:["ما دانشجو هستند.","آنها دانشجو هستند.","ما دانشجو هستیم.","تو دانشجو هستی."] }
  ]},
  { id:"haben", name:"haben – داشتن", icon:"🤲", fragen:[
    { s:1, f:"„Ich habe einen Bruder.“", o:["من یک برادر دارم.","من یک برادر داری.","من یک برادر هستم.","من یک برادر دارد."] },
    { s:1, f:"Wie verneint man دارم?", o:["ندارم","نمی‌دارم","نه دارم","دارم نه"] },
    { s:2, f:"„Hast du ein Auto?“", o:["تو ماشین داری؟","تو ماشین دارم؟","تو ماشین هستی؟","تو ماشین دارد؟"] },
    { s:2, t:"satz", f:"Bilde den Satz: „Wir haben zwei Kinder.“", w:["ما","دو","بچه","داریم."], l:"ما دو بچه داریم." },
    { s:3, f:"„Sie (Plural) haben keine Zeit.“", o:["آنها وقت ندارند.","آنها وقت نداریم.","آنها وقت نیستند.","آنها وقت نمی‌دارند."] },
    { s:3, f:"„drei Schwestern“", o:["سه خواهر","سه خواهرها","سه خواهران","خواهرها سه"] },
    { s:4, t:"lesen", txt:"مریم دو برادر دارد، ولی خواهر ندارد. برادرش رضا یک گربه دارد. مریم سگ دوست دارد، ولی سگ ندارد.", f:"Was hat Reza?", o:["eine Katze","einen Hund","eine Schwester","zwei Brüder"] },
    { s:4, f:"„Gestern hatte ich keine Zeit.“", o:["دیروز وقت نداشتم.","دیروز وقت ندارم.","دیروز وقت نداشتی.","دیروز وقت نمی‌داشتم."] },
    { s:5, t:"satz", f:"Bilde den Satz: „Meine Eltern haben ein großes Haus.“", w:["پدر و مادرم","یک","خانه‌ی","بزرگ","دارند."], l:"پدر و مادرم یک خانه‌ی بزرگ دارند." },
    { s:5, f:"Was ist RICHTIG?", o:["من دارم – ich habe","من می‌دارم – ich habe","من داشتم – ich habe","من می‌داشتم – ich habe"] }
  ]},
  { id:"ezafe", name:"Ezāfe", icon:"🔗", fragen:[
    { s:1, f:"„das große Haus“", o:["خانه‌ی بزرگ","بزرگ خانه","خانه بزرگ‌ی","بزرگِ خانه"] },
    { s:1, f:"„mein Buch“ (Vollform)", o:["کتابِ من","منِ کتاب","کتاب من‌ی","من کتاب"] },
    { s:2, f:"„die rote Tasche“", o:["کیفِ قرمز","قرمزِ کیف","کیف‌ها قرمز","قرمز کیف"] },
    { s:2, f:"„der neue Student“ (دانشجو endet auf و)", o:["دانشجوی جدید","دانشجوِ جدید","جدیدِ دانشجو","دانشجو جدیدی"] },
    { s:3, t:"satz", f:"Bilde: „das große Haus meines Vaters“", w:["خانه‌ی","بزرگِ","پدرِ","من"], l:"خانه‌ی بزرگِ پدرِ من" },
    { s:3, f:"„das Auto meiner Schwester“", o:["ماشینِ خواهرِ من","خواهرِ من ماشین","ماشینِ من خواهر","منِ خواهرِ ماشین"] },
    { s:4, t:"lesen", txt:"این خانه‌ی ماست. اتاقِ من کوچک است، ولی اتاقِ برادرم بزرگ است. رنگِ اتاقِ من آبی است.", f:"Welche Farbe hat das Zimmer der Person?", o:["blau","grün","rot","weiß"] },
    { s:4, f:"„ein großes Haus“", o:["یک خانه‌ی بزرگ","خانه‌ی بزرگ یک","یک بزرگِ خانه","خانه‌ی یک بزرگ"] },
    { s:5, t:"satz", f:"Bilde: „die schwarze Katze meiner Freundin“", w:["گربه‌ی","سیاهِ","دوستِ","من"], l:"گربه‌ی سیاهِ دوستِ من" },
    { s:5, f:"Welche Form ist FALSCH?", o:["قرمزِ ماشین","ماشینِ قرمز","ماشین‌های قرمز","ماشینِ قرمزِ من"] }
  ]},
  { id:"poss", name:"mein, dein, sein", icon:"👤", fragen:[
    { s:1, f:"„mein Bruder“ (Kurzform)", o:["برادرم","برادرت","برادرش","برادرمان"] },
    { s:1, f:"„dein Vater“ (Kurzform)", o:["پدرت","پدرم","پدرش","پدرتان"] },
    { s:2, f:"„seine/ihre Tasche“ (3. Person Singular)", o:["کیفش","کیفت","کیفم","کیفشان"] },
    { s:2, f:"„unser Haus“", o:["خانه‌مان","خانه‌تان","خانه‌شان","خانه‌ام"] },
    { s:3, f:"کتابِ تو = ?", o:["کتابت","کتابم","کتابش","کتابتان"] },
    { s:3, t:"satz", f:"Bilde den Satz: „Ich habe deinen Bruder gesehen.“", w:["من","برادرت","را","دیدم."], l:"من برادرت را دیدم." },
    { s:4, f:"„mein Haus“ – خانه endet auf ه", o:["خانه‌ام","خانه‌یم","خانه‌اَت","خانم"] },
    { s:4, t:"lesen", txt:"این عکسِ خانواده‌ام است. پدرم معلم است و مادرم دکتر است. خواهرم در تهران زندگی می‌کند. اسمِ برادرم علی است.", f:"Wo wohnt die Schwester?", o:["in Teheran","in Kiel","in Schiras","bei den Eltern"] },
    { s:5, f:"„Hast du sein/ihr Auto gesehen?“", o:["ماشینش را دیدی؟","ماشینت را دیدی؟","ماشینش را دیدم؟","ماشینش دیدی را؟"] },
    { s:5, f:"„euer Lehrer“", o:["معلمتان","معلممان","معلمشان","معلمم"] }
  ]},
  { id:"plural", name:"Plural", icon:"📚", fragen:[
    { s:1, f:"„die Bücher“", o:["کتاب‌ها","کتابان‌ها","کتاب‌های","کتاب‌هان"] },
    { s:1, f:"„zwei Äpfel“", o:["دو سیب","دو سیب‌ها","سیب‌ها دو","دو سیبان"] },
    { s:2, f:"„die Freunde“ (mit ـان)", o:["دوستان","دوستین","دوستات","دوستانها"] },
    { s:2, f:"„die Studierenden“ (mit ـان)", o:["دانشجویان","دانشجوان","دانشجویها","دانشجوهان"] },
    { s:3, f:"„Die Gäste sind gekommen.“", o:["مهمان‌ها آمدند.","مهمان‌ها آمدم.","مهمان آمدندها.","مهمان‌ها آمدیم."] },
    { s:3, t:"satz", f:"Bilde den Satz: „Gestern Abend haben alle meine Freunde getanzt.“", w:["دیشب","همه‌ی","دوستانم","رقصیدند."], alt:["همه‌ی دوستانم دیشب رقصیدند"], l:"دیشب همه‌ی دوستانم رقصیدند." },
    { s:4, f:"„die neuen Bücher“", o:["کتاب‌های جدید","کتاب‌ها جدید","جدیدِ کتاب‌ها","کتاب‌های جدیدها"] },
    { s:4, t:"lesen", txt:"دیشب جشنِ تولدِ سارا بود. ده مهمان آمدند. بعضی از مهمان‌ها دیر آمدند. همه کیک خوردند و رقصیدند.", f:"Wie viele Gäste kamen?", o:["zehn","zwei","nur einige","keine"] },
    { s:5, f:"Welcher Satz ist FALSCH?", o:["سه کتاب‌ها خریدم.","سه کتاب خریدم.","کتاب‌ها را خریدم.","کتاب‌های جدید را خریدم."] },
    { s:5, f:"„die Häuser meiner Eltern“", o:["خانه‌های پدر و مادرم","خانه‌ها پدر و مادرم","پدر و مادرم خانه‌ها","خانه‌یِ پدر و مادرهایم"] }
  ]},
  { id:"praet", name:"Präteritum", icon:"⏪", fragen:[
    { s:1, f:"„ich ging“", o:["رفتم","رفتی","رفت","رفتند"] },
    { s:1, f:"„er/sie aß“", o:["خورد","خوردم","خوردند","خوردیم"] },
    { s:2, f:"„wir sahen“", o:["دیدیم","دیدند","دیدید","دیدم"] },
    { s:2, f:"„du hast nicht gearbeitet“", o:["کار نکردی","کار نکردم","نکار کردی","کار کردی نه"] },
    { s:3, t:"satz", f:"Bilde den Satz: „Ich habe gestern Tee getrunken.“", w:["من","دیروز","چای","نوشیدم."], alt:["دیروز من چای نوشیدم"], l:"من دیروز چای نوشیدم." },
    { s:3, f:"Infinitiv von رفتم?", o:["رفتن","رفتیدن","روتن","رفتمن"] },
    { s:4, t:"lesen", txt:"دیروز صبح زود بیدار شدم. صبحانه نخوردم، چون دیر بود. با اتوبوس به کلاس رفتم. بعد از کلاس با دوستم قهوه نوشیدیم.", f:"Was hat die Person zum Frühstück gegessen?", o:["nichts","Brot und Käse","Kuchen","Obst"] },
    { s:4, f:"„sie (Plural) kauften“", o:["خریدند","خریدید","خرید","خریدیم"] },
    { s:5, t:"reihe", f:"Bring den Tag in die richtige Reihenfolge:", w:["صبح بیدار شدم.","صبحانه خوردم.","به سرِ کار رفتم.","شب به خانه آمدم."] },
    { s:5, f:"Welche Form gibt es NICHT?", o:["نخوردیدم","نخوردم","نخوردید","نخوردیم"] }
  ]},
  { id:"praes", name:"Präsens", icon:"▶️", fragen:[
    { s:1, f:"„ich gehe“", o:["می‌روم","می‌رفتم","رفتم","می‌رود"] },
    { s:1, f:"„er/sie isst“", o:["می‌خورد","خورد","می‌خورم","می‌خورند"] },
    { s:2, f:"„wir trinken nicht“", o:["نمی‌نوشیم","نوشیم نه","می‌ننوشیم","ننوشیدیم"] },
    { s:2, f:"Präsensstamm von دیدن?", o:["بین","دید","دی","دیدن"] },
    { s:3, t:"satz", f:"Bilde den Satz: „Jeden Tag lese ich ein Buch.“", w:["هر","روز","یک","کتاب","می‌خوانم."], l:"هر روز یک کتاب می‌خوانم." },
    { s:3, f:"„du machst“ (کردن)", o:["می‌کنی","می‌کردی","می‌کنید","کردی"] },
    { s:4, f:"Präsensstamm von رفتن?", o:["رو","رفت","رف","ران"] },
    { s:4, t:"lesen", txt:"علی هر روز ساعتِ هفت بیدار می‌شود. او با دوچرخه به سرِ کار می‌رود. شب‌ها کتاب می‌خواند و ساعتِ یازده می‌خوابد.", f:"Wie fährt Ali zur Arbeit?", o:["mit dem Fahrrad","mit dem Bus","mit dem Auto","zu Fuß"] },
    { s:5, f:"Welche Übersetzung ist FALSCH?", o:["می‌رفتم – ich gehe","می‌روم – ich gehe","می‌روند – sie gehen","نمی‌روی – du gehst nicht"] },
    { s:5, f:"„Was macht ihr am Wochenende?“", o:["آخرِ هفته چه کار می‌کنید؟","آخرِ هفته چه کار کردید؟","آخرِ هفته چه کار می‌کنیم؟","آخرِ هفته چه کار می‌کنند؟"] }
  ]},
  { id:"ra", name:"mögen & را", icon:"❤️", fragen:[
    { s:1, f:"„Ich mag Tee.“", o:["من چای دوست دارم.","من چای دوست هستم.","من دوست چای دارم.","من چای دوست دارد."] },
    { s:1, f:"„Magst du Äpfel?“", o:["سیب دوست داری؟","سیب دوست دارم؟","سیب دوستی؟","سیب داری دوست؟"] },
    { s:2, f:"„Er/Sie mag keinen Kaffee.“", o:["او قهوه دوست ندارد.","او قهوه دوست نیست.","او قهوه ندوست دارد.","او قهوه دوست ندارم."] },
    { s:2, f:"„Ich mag diese Farbe.“ (bestimmt)", o:["این رنگ را دوست دارم.","این رنگ دوست دارم را.","را این رنگ دوست دارم.","این رنگ دوست را دارم."] },
    { s:3, f:"„Ich habe Ali gesehen.“", o:["علی را دیدم.","علی دیدم.","را علی دیدم.","علی دیدم را."] },
    { s:3, t:"satz", f:"Bilde den Satz: „Ich mag die Stadt Isfahan sehr.“", w:["من","شهرِ","اصفهان","را","خیلی","دوست","دارم."], alt:["من خیلی شهرِ اصفهان را دوست دارم"], l:"من شهرِ اصفهان را خیلی دوست دارم." },
    { s:4, f:"„Ich habe (irgend)ein Buch gekauft.“ – Was ist am natürlichsten?", o:["یک کتاب خریدم.","کتاب را یک خریدم.","را یک کتاب خریدم.","یک کتاب خریدم را."] },
    { s:4, t:"lesen", txt:"مینا میوه خیلی دوست دارد، ولی سبزی دوست ندارد. او این سیبِ قرمز را خرید، چون رنگش را دوست داشت.", f:"Warum hat Mina den Apfel gekauft?", o:["Sie mochte seine Farbe.","Er war billig.","Sie mag Gemüse.","Ihr Bruder wollte ihn."] },
    { s:5, f:"„Meine Schwester mag (generell) keine roten Äpfel.“", o:["خواهرم سیبِ قرمز دوست ندارد.","خواهرم سیبِ قرمز را دوست دارد نه.","خواهرم سیبِ قرمز نیست دوست.","خواهرم را سیبِ قرمز دوست ندارد."] },
    { s:5, f:"„Hast du meinen Bruder gesehen?“", o:["برادرم را دیدی؟","برادرم دیدی را؟","را برادرم دیدی؟","برادرم را دیدم؟"] }
  ]},
  { id:"fragew", name:"Fragewörter", icon:"❓", fragen:[
    { s:1, f:"„Wo wohnst du?“", o:["کجا زندگی می‌کنی؟","کی زندگی می‌کنی؟","چرا زندگی می‌کنی؟","چه زندگی می‌کنی؟"] },
    { s:1, f:"„Wer ist das?“", o:["این کیست؟","این چیست؟","این کجاست؟","این چرا است؟"] },
    { s:2, f:"„Warum bist du müde?“", o:["چرا خسته‌ای؟","کجا خسته‌ای؟","کی خسته‌ای؟","چطور خسته‌ای؟"] },
    { s:2, f:"„Wie viele Geschwister hast du?“", o:["چند خواهر و برادر داری؟","چه خواهر و برادر داری؟","کدام خواهر و برادر داری؟","کی خواهر و برادر داری؟"] },
    { s:3, t:"satz", f:"Bilde die Frage: „Wann kommst du nach Hause?“", w:["کی","به","خانه","می‌آیی؟"], alt:["به خانه کی می‌آیی"], l:"کی به خانه می‌آیی؟" },
    { s:3, f:"„Woher kommst du?“", o:["از کجا می‌آیی؟","به کجا می‌آیی؟","کجا را می‌آیی؟","از کی می‌آیی؟"] },
    { s:4, t:"lesen", txt:"– کجا می‌روی؟ – به کتابخانه می‌روم. – چرا؟ – چون فردا امتحان دارم. – با کی می‌روی؟ – با سارا.", f:"Mit wem geht die Person?", o:["mit Sara","allein","mit ihrem Bruder","mit dem Lehrer"] },
    { s:4, f:"„Welches Buch möchtest du?“", o:["کدام کتاب را می‌خواهی؟","چه کتاب را می‌خواهی؟","کی کتاب را می‌خواهی؟","کجا کتاب را می‌خواهی؟"] },
    { s:5, t:"reihe", f:"Bring das Gespräch in die richtige Reihenfolge:", w:["ببخشید، ساعت چند است؟","ساعت پنج است.","کلاس کی شروع می‌شود؟","ساعتِ شش. هنوز وقت داریم."] },
    { s:5, f:"„Mit dem Bus.“ – Was war die Frage?", o:["چطور آمدی؟","چرا آمدی؟","کی آمدی؟","کجا آمدی؟"] }
  ]},
  { id:"partikel", name:"آیا · مگر · چرا", icon:"🤔", fragen:[
    { s:1, f:"„Sprechen Sie Persisch?“ (Schriftsprache)", o:["آیا شما فارسی صحبت می‌کنید؟","چرا شما فارسی صحبت می‌کنید؟","کی شما فارسی صحبت می‌کنید؟","کجا شما فارسی صحبت می‌کنید؟"] },
    { s:1, f:"Ohne Fragewort: Wie wird تو فارسی می‌خوانی zur Frage?", o:["Die Stimme geht am Ende hoch.","Das Verb kommt nach vorn.","Man hängt ـی an das Verb.","Man sagt چرا am Ende."] },
    { s:2, f:"„Kommst du oder nicht?“", o:["می‌آیی یا نه؟","می‌آیی آیا نه؟","می‌آیی چرا نه؟","می‌آیی مگر نه؟"] },
    { s:2, f:"„تو ماشین نداری؟“ – Du HAST ein Auto. Du sagst:", o:["چرا، دارم.","نه، دارم.","بله، ندارم.","مگر، دارم."] },
    { s:3, f:"Was bedeutet: مگر تو خسته نیستی؟", o:["Bist du etwa nicht müde?","Warum bist du müde?","Bist du müde oder nicht?","Du bist nicht müde."] },
    { s:3, t:"satz", f:"Bilde: „Trinkst du etwa keinen Tee?“", w:["مگر","تو","چای","نمی‌نوشی؟"], l:"مگر تو چای نمی‌نوشی؟" },
    { s:4, f:"Was bedeutet: چرا نمی‌آیی؟", o:["Warum kommst du nicht?","Kommst du etwa nicht?","Doch, du kommst.","Kommst du oder nicht?"] },
    { s:4, f:"„مگر شما کار نمی‌کنید؟“ – Sie arbeiten NICHT. Sie sagen:", o:["نه، کار نمی‌کنم.","چرا، کار نمی‌کنم.","آیا، کار می‌کنم.","مگر، کار نمی‌کنم."] },
    { s:5, t:"lesen", txt:"– مگر تو امروز کلاس نداری؟ – چرا، دارم! ساعتِ ده. – پس چرا هنوز خانه‌ای؟ – چون معلم دیر می‌آید.", f:"Hat die Person heute Unterricht?", o:["Ja, um zehn.","Nein.","Ja, aber erst morgen.","Das weiß sie nicht."] },
    { s:5, f:"„Wohnt er etwa in Kiel?“", o:["مگر او در کیل زندگی می‌کند؟","چرا او در کیل زندگی می‌کند؟","او در کیل زندگی می‌کند یا نه؟","آیا او در کیل زندگی نمی‌کند."] }
  ]},
  { id:"neg", name:"Verneinung", icon:"🚫", fragen:[
    { s:1, f:"„Ich gehe nicht.“", o:["نمی‌روم.","نه می‌روم.","می‌نروم.","نرفتم."] },
    { s:1, f:"„Er/Sie ist nicht hier.“", o:["او اینجا نیست.","او اینجا نه است.","او اینجا نمی‌است.","او اینجا نستی."] },
    { s:2, f:"„Ich habe (gestern) nicht gegessen.“", o:["نخوردم.","نمی‌خورم.","خوردم نه.","نخوردی."] },
    { s:2, f:"„Ich habe keine Zeit.“", o:["وقت ندارم.","وقت نمی‌دارم.","وقت نیستم.","نه وقت دارم."] },
    { s:3, f:"„Niemand kommt.“", o:["هیچ‌کس نمی‌آید.","هیچ‌کس می‌آید.","کسی می‌آید.","هیچ‌چیز نمی‌آید."] },
    { s:3, f:"„Ich esse morgens nichts.“", o:["صبح‌ها هیچ‌چیز نمی‌خورم.","صبح‌ها هیچ‌چیز می‌خورم.","صبح‌ها چیزی می‌خورم.","صبح‌ها هیچ‌کس نمی‌خورم."] },
    { s:4, t:"satz", f:"Bilde den Satz: „Ich trinke nie Kaffee.“", w:["من","هیچ‌وقت","قهوه","نمی‌نوشم."], alt:["من قهوه هیچ‌وقت نمی‌نوشم"], l:"من هیچ‌وقت قهوه نمی‌نوشم." },
    { s:4, f:"„Wir mögen keinen Fisch.“", o:["ما ماهی دوست نداریم.","ما ماهی دوست نیستیم.","ما ماهی ندوست داریم.","ما ماهی دوست داریم نه."] },
    { s:5, t:"lesen", txt:"رضا صبح‌ها هیچ‌چیز نمی‌خورد؛ فقط یک چای می‌نوشد. او ماشین ندارد و هیچ‌وقت با اتوبوس نمی‌رود – همیشه پیاده می‌رود.", f:"Wie kommt Reza voran?", o:["immer zu Fuß","mit dem Bus","mit dem Auto","mit dem Fahrrad"] },
    { s:5, f:"Welcher Satz ist FALSCH?", o:["هیچ‌کس می‌داند.","هیچ‌کس نمی‌داند.","هیچ‌چیز نمی‌دانم.","هیچ‌وقت نمی‌دانم."] }
  ]},
  { id:"zahlen", name:"Zahlen & Uhrzeit", icon:"🔢", fragen:[
    { s:1, f:"۵ = ?", o:["پنج","شش","چهار","هفت"] },
    { s:1, f:"سه = ?", o:["3","2","4","8"] },
    { s:2, f:"„Es ist acht Uhr.“", o:["ساعت هشت است.","ساعت هشت هستم.","هشت ساعت است.","ساعت هشتم است."] },
    { s:2, f:"دوازده = ?", o:["12","20","2","11"] },
    { s:3, f:"„halb fünf“", o:["چهار و نیم","پنج و نیم","نیم پنج","چهار نیمه"] },
    { s:3, f:"„Ich habe vier Kinder.“", o:["چهار بچه دارم.","چهار بچه‌ها دارم.","بچه‌ها چهار دارم.","چهار بچه دارند."] },
    { s:4, t:"lesen", txt:"کلاس ساعتِ شش شروع می‌شود و ساعتِ هفت و نیم تمام می‌شود.", f:"Wie lange dauert der Unterricht?", o:["anderthalb Stunden","eine Stunde","zwei Stunden","eine halbe Stunde"] },
    { s:4, f:"۲۵ = ?", o:["بیست و پنج","پنجاه و دو","دوازده و پنج","پنج و بیست"] },
    { s:5, f:"۱۷ + ۸ = ?", o:["بیست و پنج","بیست و سه","هفده و هشت","بیست و هفت"] },
    { s:5, t:"satz", f:"Bilde die Frage: „Um wie viel Uhr wachst du auf?“", w:["ساعتِ","چند","بیدار","می‌شوی؟"], l:"ساعتِ چند بیدار می‌شوی؟" }
  ]},
  { id:"satzbau", name:"Satzbau", icon:"🧩", fragen:[
    { s:1, t:"satz", f:"Bilde den Satz: „Ich bin müde.“", w:["من","خسته","هستم."], l:"من خسته هستم." },
    { s:1, f:"Wo steht im persischen Satz das Verb?", o:["am Ende","am Anfang","an zweiter Stelle","direkt nach dem Subjekt"] },
    { s:2, t:"satz", f:"Bilde den Satz: „Ali hat einen Hund.“", w:["علی","یک","سگ","دارد."], l:"علی یک سگ دارد." },
    { s:2, t:"satz", f:"Bilde den Satz: „Wir wohnen in Kiel.“", w:["ما","در","کیل","زندگی","می‌کنیم."], l:"ما در کیل زندگی می‌کنیم." },
    { s:3, t:"satz", f:"Bilde den Satz: „Meine Mutter trinkt jeden Morgen Tee.“", w:["مادرم","هر","صبح","چای","می‌نوشد."], alt:["هر صبح مادرم چای می‌نوشد"], l:"مادرم هر صبح چای می‌نوشد." },
    { s:3, t:"satz", f:"Bilde den Satz: „Gestern habe ich meinen Freund gesehen.“", w:["دیروز","دوستم","را","دیدم."], l:"دیروز دوستم را دیدم." },
    { s:4, t:"satz", f:"Bilde den Satz: „Ich habe das rote Auto gekauft.“", w:["من","ماشینِ","قرمز","را","خریدم."], l:"من ماشینِ قرمز را خریدم." },
    { s:4, t:"reihe", f:"Bring das Telefonat in die richtige Reihenfolge (ugs.):", w:["الو، سلام! سارا هستم.","سلام سارا جان! چطوری؟","خوبم. امشب خانه هستی؟","آره، بیا!"] },
    { s:5, t:"satz", f:"Bilde die Frage: „Warum bist du gestern nicht zum Unterricht gekommen?“", w:["چرا","دیروز","به","کلاس","نیامدی؟"], alt:["دیروز چرا به کلاس نیامدی"], l:"چرا دیروز به کلاس نیامدی؟" },
    { s:5, t:"satz", f:"Bilde den Satz: „Die neuen Studierenden mögen Persisch sehr.“", w:["دانشجویانِ","جدید","فارسی","را","خیلی","دوست","دارند."], alt:["دانشجویانِ جدید خیلی فارسی را دوست دارند"], l:"دانشجویانِ جدید فارسی را خیلی دوست دارند." }
  ]}
]);
window.JEOPARDY_FINALE = [
  { kat:"Präsens", f:"Präsensstamm von خوردن?", o:["خور","خورد","خوردن","خو"] },
  { kat:"را & Possessiv", f:"„Ich habe gestern seine/ihre Schwester gesehen.“", o:["دیروز خواهرش را دیدم.","دیروز خواهرش دیدم را.","دیروز خواهرت را دیدم.","دیروز را خواهرش دیدم."] },
  { kat:"Plural & Ezāfe", f:"„die schönen Häuser meiner Stadt“", o:["خانه‌های قشنگِ شهرم","خانه‌ها قشنگِ شهرم","قشنگِ خانه‌های شهرم","خانه‌های شهرم قشنگ"] },
  { kat:"Präteritum", f:"„Wir haben euch nicht gesehen.“", o:["ما شما را ندیدیم.","ما شما را نمی‌دیدیم.","ما شما ندیدیم را.","ما شما را ندیدید."] },
  { kat:"مگر & چرا", f:"„مگر شما ایرانی نیستید؟“ – Doch, ich bin Iraner/in!", o:["چرا، ایرانی هستم.","نه، ایرانی هستم.","بله، ایرانی نیستم.","مگر، ایرانی هستم."] },
  { kat:"Verneinung", f:"„Niemand hat etwas gegessen.“", o:["هیچ‌کس هیچ‌چیز نخورد.","هیچ‌کس چیزی خورد.","کسی هیچ‌چیز خورد.","هیچ‌کس هیچ‌چیز خورد."] }
];
