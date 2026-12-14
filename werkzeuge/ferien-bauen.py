#!/usr/bin/env python3
"""Baut assets/ferien/winter-2026.json – Ferien-Challenge (15.12.2026–3.1.2027) für Fortgeschrittene I/II:
Wiederholung Anfänger-Persisch, jeden Tag: Wort des Tages, Solo (Schritt der großen Wiederholung), Team-Challenge,
manchmal ein Spiel mit Moderator/in aus der Gruppe, Ferienblog mit Fotos.
Regeln: Buchpersisch, keine Religion (auch kein خدا in Wörtern), keine Konditionalsätze.
Aufruf: python3 werkzeuge/ferien-bauen.py  (danach audio-texte.py + audio-erzeugen.py)"""
import json, os, datetime
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
START = datetime.date(2026, 12, 15)

def T(typ, fa, de, ziel=None, beispiel=None, **kw):
    d = {'typ': typ, 'fa': fa, 'de': de}
    if ziel: d['ziel'] = ziel
    if beispiel: d['beispiel'] = beispiel
    d.update(kw); return d
def SP(titel, de, mod, material=None):
    return {'titel': titel, 'de': de, 'mod': mod, 'material': material or []}

TAGE = [
 dict(icon='👋', titel='Hallo Ferien!', fa='سَلام تَعطیلات!', wort=['تَعطیلات', 'تَعطیلاتِ زِمِستانی شُروع شُد.'], wh='s01',
      team=T('runde', 'خودَت را مُعَرِّفی کُن: اِسمِ تو چیست، اَهلِ کُجا هَستی و در تَعطیلات چه کار می‌کُنی؟',
             'Stell dich in drei Sätzen vor: Name, Herkunft und was du in den Ferien machst.',
             beispiel='اِسمِ مَن سارا اَست. اَهلِ کیل هَستَم. در تَعطیلات به دیدَنِ خانِواده‌اَم می‌رَوَم.'),
      blog=['این‌جا کُجاست؟ یک عَکس از جایی که اَلان هَستی.', 'Wo bist du gerade? Ein Foto und ein Satz dazu.']),
 dict(icon='❄️', titel='Winterwörter', fa='زِمِستان', wort=['بَرف', 'اِمروز بَرف می‌آیَد.'], wh='s02',
      team=T('sammeln', 'کَلَمه‌هایِ زِمِستان: هَر پَیام یک کَلَمه!', 'Sammelt zusammen 25 verschiedene Wörter rund um den Winter – ein Wort pro Nachricht. Doppelte zählen nicht.', 25,
             beispiel='سَرد'),
      blog=['هَوا اِمروز چِطور اَست؟', 'Wie ist das Wetter bei dir? Ein Foto und zwei Sätze.']),
 dict(icon='🎨', titel='Farben & Dinge', fa='رَنگ‌ها', wort=['رَنگ', 'رَنگِ مورِدِ عَلاقه‌یِ مَن آبی اَست.'], wh='s03',
      team=T('runde', 'یک چیز در اُتاقَت را با رَنگ و دو صِفَت توصیف کُن – بی‌آن‌که اِسمَش را بِگویی!',
             'Beschreibe einen Gegenstand in deinem Zimmer mit Farbe und zwei Adjektiven (Ezāfe!) – ohne ihn zu nennen. Die anderen raten mit „↩︎ antworten“.',
             beispiel='یک چیزِ کوچَکِ سیاه اَست. روی میز اَست و صِدا دارَد.'),
      spiel=SP('Was ist das?', 'Ratet die Gegenstände der anderen: Antwortet mit „↩︎ antworten“ auf eine Beschreibung. Wer richtig rät, bekommt ✅.',
               'Du moderierst heute: Beschreib zum Start selbst einen Gegenstand (Beispiele unten). Tippe ✅ bei der Antwort, die richtig ist. Bei den Beschreibungen der anderen dürfen auch die Autor/innen ✅ geben.',
               ['یک چیزِ کوچَکِ سیاه که روی میز اَست و صِدا دارَد. (گوشی)', 'یک چیزِ بُلَندِ سَبز در یک گُلدان. (گیاه)', 'یک چیزِ گِردِ سِفید که ساعَت را نِشان می‌دَهَد. (ساعَت)']),
      blog=['عَکسِ یک چیزِ رَنگی!', 'Foto von etwas Buntem – und welche Farben siehst du?']),
 dict(icon='👨‍👩‍👧', titel='Familie', fa='خانِواده', wort=['خانِواده', 'خانِواده‌ی مَن بُزُرگ اَست.'], wh='s04',
      team=T('runde', 'دَرباره‌ی یک نَفَر از خانِواده‌اَت بِنِویس: اِسم، سِن و چه چیزی دوست دارَد؟',
             'Erzähl in drei Sätzen über eine Person aus deiner Familie: Name, Alter und was sie mag.',
             beispiel='خواهَرَم مینا نام دارَد. او بیست و دو سال دارَد. او کِتاب و موسیقی دوست دارَد.'),
      blog=['عَکسِ چیزی که خِیلی دوستَش داری.', 'Foto von etwas, das du sehr magst – und warum.']),
 dict(icon='🍲', titel='Persisches Essen', fa='غَذا', wort=['غَذا', 'غَذایِ ایرانی خوشمَزه اَست.'], wh='s05',
      team=T('sammeln', 'یک مِهمانیِ ایرانی: با هَم ۱۵ غَذا، میوه یا نوشیدَنی بِنِویسید.', 'Plant zusammen ein persisches Essen: 15 Gerichte, Zutaten, Früchte oder Getränke – eins pro Nachricht.', 15,
             beispiel='کوکو سَبزی'),
      spiel=SP('Welches Gericht?', 'Die Moderatorin/der Moderator beschreibt ein Gericht. Ratet mit „↩︎ antworten“!',
               'Beschreibe nacheinander die Gerichte von deiner Karte, ohne den Namen zu sagen. Wer richtig rät: ✅.',
               ['سَبز اَست و با تُخم‌مُرغ و سَبزی دُرُست می‌شَوَد. (کوکو سَبزی)', 'با گوشت دُرُست می‌شَوَد. با بِرِنج یا نان می‌خوریم. (کَباب)',
                'یک غَذایِ گَرم با رِشته، لوبیا و سَبزی اَست. (آشِ رِشته)', 'تِرد و طِلایی اَست و زیرِ بِرِنج دُرُست می‌شَوَد. (تَه‌دیگ)',
                'با خیار، گوجه‌فَرَنگی و پیاز دُرُست می‌شَوَد. (سالادِ شیرازی)']),
      blog=['اِمروز چه خوردی؟', 'Foto: Was hast du heute gegessen?']),
 dict(icon='🕰️', titel='Gestern', fa='دیروز', wort=['دیروز', 'دیروز به پارک رَفتَم.'], wh='s06',
      team=T('kette', 'داستانِ زَنجیره‌ای در گُذَشته: هَر نَفَر جُمله‌یِ بَعدی را می‌نِویسَد.',
             'Kettengeschichte in der Vergangenheit: Jede/r schreibt den nächsten Satz. Zweimal hintereinander geht nicht – warte, bis jemand anderes weiterschreibt.', 12,
             beispiel='دیروز صُبح، سارا دیر بیدار شُد.', start='دیروز صُبح، سارا دیر بیدار شُد.'),
      blog=['دیروز چه کار کَردی؟', 'Was hast du gestern gemacht? Foto und zwei Sätze in der Vergangenheit.']),
 dict(icon='🍉', titel='Yalda-Nacht', fa='شَبِ یَلدا', wort=['اَنار', 'اَنار میوه‌یِ شَبِ یَلدا اَست.'], wh='s07',
      team=T('runde', 'شَبِ یَلدا طولانی‌تَرین شَبِ سال اَست. تو اِمشَب چه کار می‌کُنی و چه می‌خوری؟',
             'Yalda – die längste Nacht des Jahres. Was machst du heute Abend, was isst du?',
             beispiel='اِمشَب با دوستانَم اَنار و هِندِوانه می‌خوریم و داستان می‌خوانیم.'),
      spiel=SP('Rätselnacht (چیستان)', 'Die Moderatorin/der Moderator stellt Rätsel. Antwortet mit „↩︎ antworten“!',
               'Stell die Rätsel von deiner Karte nacheinander. Wer richtig rät: ✅. Danach darf jede/r selbst ein Rätsel stellen.',
               ['سُرخ اَست، گِرد اَست و دانه‌هایِ زیادی دارَد. شَبِ یَلدا آن را می‌خوریم. (اَنار)',
                'بیرونَش سَبز اَست و داخِلَش قِرمِز. تابِستان و شَبِ یَلدا آن را می‌خوریم. (هِندِوانه)',
                'سِفید اَست و سَرد اَست. زِمِستان از آسِمان می‌آیَد. (بَرف)', 'شَب در آسِمان اَست. گاهی گِرد اَست و گاهی نیمه. (ماه)',
                'صَفحه‌هایِ زیادی دارَد. ما آن را می‌خوانیم. (کِتاب)']),
      blog=['یک عَکسِ قِرمِز!', 'Foto von etwas Rotem (Granatapfel, Wassermelone …) und ein Satz dazu.']),
 dict(icon='🎁', titel='Viele Dinge – Plural', fa='جَمع', wort=['هِدیه', 'این هِدیه بَرایِ توست.'], wh='s08',
      team=T('sammeln', 'فِهرِستِ آرزوها – هَمه در جَمع! (کِتاب‌ها، دوستان …)', 'Wunschliste im Plural: 20 Wörter mit ـها oder ـان, eins pro Nachricht.', 20,
             beispiel='کِتاب‌ها', plural=True),
      blog=['یک چیزِ قَشَنگ در خانه‌اَت.', 'Ein schönes Ding bei dir zu Hause – Foto und Satz.']),
 dict(icon='📅', titel='Mein Ferientag', fa='روزِ مَن', wort=['صُبحانه', 'مَن هَر روز ساعَتِ هَشت صُبحانه می‌خورَم.'], wh='s09',
      team=T('runde', 'یک روزِ تَعطیلی‌اَت را توصیف کُن: چهار جُمله با ساعَت.', 'Beschreibe einen Ferientag: vier Sätze im Präsens mit Uhrzeiten.',
             beispiel='ساعَتِ نُه بیدار می‌شَوَم. ساعَتِ دَه صُبحانه می‌خورَم. ظُهر پیاده‌رَوی می‌کُنَم. شَب فیلم تَماشا می‌کُنَم.'),
      blog=['یک عَکس از روزِ تو.', 'Ein Foto von deinem Tag.']),
 dict(icon='❓', titel='20 Fragen', fa='پُرسِش', wort=['چِرا', 'چِرا اِمروز خَسته‌ای؟'], wh='s10',
      team=T('runde', 'یک سُؤال از گُروه بِپُرس (با کُجا، کِی، چِرا، چه …) و به سُؤالِ یک نَفَرِ دیگر جَواب بِدِه.',
             'Stell der Gruppe eine Frage (mit کُجا، کِی، چِرا …) – und beantworte mit „↩︎ antworten“ die Frage von jemand anderem.',
             beispiel='چِرا فارسی یاد می‌گیری؟'),
      spiel=SP('20 Fragen', 'Die Moderatorin/der Moderator denkt an ein Ding oder Tier. Fragt mit آیا … ؟ – Antworten nur بَله oder نَه.',
               'Denk an ein Ding oder Tier von deiner Karte. Schreib: «مَن به چیزی فِکر می‌کُنَم.» Antworte nur بَله / نَه. Wer es errät: ✅. Dann das nächste Ding.',
               ['گُربه', 'دوچَرخه', 'سیب', 'چَتر', 'ساعَت', 'یَخچال', 'مَثَلاً: آیا حِیوان اَست؟ – آیا بُزُرگ اَست؟ – آیا در خانه اَست؟']),
      blog=None),
 dict(icon='📖', titel='Bücher & Filme', fa='کِتاب و فیلم', wort=['جالِب', 'این کِتاب خِیلی جالِب اَست.'], wh='s11',
      team=T('runde', 'یک کِتاب، فیلم یا آهَنگ پیشنِهاد کُن: اِسمَش چیست و چِرا خوب اَست؟', 'Empfiehl ein Buch, einen Film oder ein Lied: Wie heißt es und warum ist es gut?',
             beispiel='فیلمِ «بَچّه‌هایِ آسِمان» را پیشنِهاد می‌کُنَم. داستانَش خِیلی قَشَنگ اَست.'),
      blog=['اَلان چه می‌خوانی یا تَماشا می‌کُنی؟', 'Was liest oder schaust du gerade?']),
 dict(icon='🚶', titel='Spaziergang & Wortkette', fa='پیاده‌رَوی', wort=['پیاده‌رَوی', 'بَعد از ناهار پیاده‌رَوی می‌کُنیم.'], wh=None,
      team=T('wortkette', 'زَنجیره‌یِ کَلَمه: کَلَمه‌یِ بَعدی با حَرفِ آخَرِ کَلَمه‌یِ قَبلی شُروع می‌شَوَد.',
             'Wortkette: Das nächste Wort beginnt mit dem letzten Buchstaben des vorigen (سیب → بَرف → فیلم …). Ein Wort pro Nachricht – die Seite prüft mit.', 25, start='سیب'),
      blog=['پیاده‌رَوی: یک عَکس از بیرون و یک جُمله: «این … اَست.»', 'Spaziergang: ein Foto von draußen und ein Satz „این … اَست.“']),
 dict(icon='🏠', titel='Wo ist es?', fa='خانه', wort=['کِنار', 'گُربه کِنارِ پَنجِره اَست.'], wh=None,
      team=T('runde', 'جایِ مورِدِ عَلاقه‌اَت در خانه کُجاست؟ سه جُمله با روی، زیر، کِنار، جِلو …',
             'Dein Lieblingsplatz zu Hause: drei Sätze mit روی، زیر، کِنار، جِلو …',
             beispiel='جایِ مورِدِ عَلاقه‌یِ مَن کِنارِ پَنجِره اَست. یک صَندَلیِ راحَت آن‌جاست. روی میز یک چای هَست.'),
      spiel=SP('Wo ist es?', 'Die Moderatorin/der Moderator hat etwas in der Wohnung „versteckt“. Fragt: «روی میز اَست؟» – bis ihr es findet!',
               'Denk dir aus, wo etwas von deiner Karte versteckt ist (z. B. «کِلیدَم زیرِ کِتاب اَست.»). Schreib: «کِلیدَم کُجاست؟» Antworte nur بَله / نَه. Wer es findet: ✅.',
               ['کِلید', 'کیف', 'گوشی', 'عِینَک']),
      blog=['عَکسِ جایِ مورِدِ عَلاقه‌اَت در خانه.', 'Foto von deinem Lieblingsplatz zu Hause.']),
 dict(icon='🧳', titel='Ich packe meinen Koffer', fa='سَفَر', wort=['چَمِدان', 'چَمِدانَم را بَستَم.'], wh=None,
      team=T('kette', 'مَن در چَمِدانَم … می‌گُذارَم: هَر نَفَر هَمه‌یِ چیزهایِ قَبلی را تِکرار می‌کُنَد و یک چیزِ تازه اِضافه می‌کُنَد.',
             'Ich packe meinen Koffer: Jede/r wiederholt alles, was schon im Koffer ist, und fügt ein neues Ding hinzu. Nicht zweimal hintereinander!', 10,
             start='مَن در چَمِدانَم یک کِتاب می‌گُذارَم.'),
      blog=['دوست داری به کُجا سَفَر کُنی؟', 'Wohin möchtest du reisen? Ein Foto (gern auch ein altes Urlaubsfoto) und zwei Sätze.']),
 dict(icon='🎵', titel='Zwei Wahrheiten, eine Lüge', fa='سَرگَرمی', wort=['سَرگَرمی', 'سَرگَرمیِ مَن کوه‌نَوَردی اَست.'], wh=None,
      team=T('runde', 'دو راست و یک دُروغ: سه جُمله دَرباره‌ی سَرگَرمی‌هایَت بِنِویس – یکی دُروغ اَست!',
             'Zwei Wahrheiten, eine Lüge: Schreib drei Sätze über deine Hobbys – einer ist gelogen! Die anderen tippen mit „↩︎ antworten“, welcher. Du gibst ✅ für die richtige Antwort.',
             beispiel='مَن گیتار می‌زَنَم. مَن هَر روز شِنا می‌کُنَم. مَن سه گُربه دارَم.'),
      blog=['عَکسِ یک سَرگَرمی‌یِ تو.', 'Foto von einem deiner Hobbys.']),
 dict(icon='🛒', titel='Einkaufen', fa='خَرید', wort=['کیلو', 'دو کیلو سیب می‌خَرَم.'], wh=None,
      team=T('sammeln', 'خَرید بَرایِ مِهمانیِ آخَرِ سال – با مِقدار! (دو کیلو سیب، یک بَسته چای …)', 'Einkaufsliste für die Silvesterfeier – 20 Dinge mit Menge, eins pro Nachricht.', 20,
             beispiel='دو کیلو سیب'),
      blog=['چه خَریدی؟', 'Was hast du heute eingekauft? Foto und Satz.']),
 dict(icon='🎆', titel='Jahresrückblick', fa='آخَرِ سال', wort=['سال', 'سالِ ۲۰۲۶ سالِ خوبی بود.'], wh=None,
      team=T('runde', 'بِهتَرین چیزِ سالِ ۲۰۲۶ چه بود؟ سه جُمله در گُذَشته.', 'Das Beste am Jahr 2026: drei Sätze in der Vergangenheit.',
             beispiel='اِمسال به ایتالیا سَفَر کَردَم. دوستانِ تازه پِیدا کَردَم. فارسی یاد گِرِفتَم.'),
      blog=['عَکسِ آخَرین روزِ سال.', 'Foto vom letzten Tag des Jahres.']),
 dict(icon='🌟', titel='Neues Jahr', fa='سالِ نو', wort=['آرزو', 'آرزو می‌کُنَم سالِ خوبی داشته باشی.'], wh=None,
      team=T('runde', 'سه آرزو یا بَرنامه بَرایِ سالِ ۲۰۲۷: «می‌خواهَم …»', 'Drei Wünsche oder Pläne für 2027 – mit „می‌خواهَم …“.',
             beispiel='می‌خواهَم بِهتَر فارسی صُحبَت کُنَم. می‌خواهَم به ایران سَفَر کُنَم. می‌خواهَم بیشتَر وَرزِش کُنَم.'),
      blog=['سالِ نو مُبارَک! یک عَکس از اَوَّلین روزِ سال.', 'Frohes neues Jahr! Ein Foto vom ersten Tag des Jahres.']),
 dict(icon='🏆', titel='Quizmaster', fa='مُسابِقه', wort=['مُسابِقه', 'اِمروز یک مُسابِقه داریم.'], wh='s12',
      team=T('sammeln', 'مَصدَرها: ۱۵ فِعل بِنِویسید (مَثَلاً: رَفتَن).', 'Sammelt 15 Verben im Infinitiv (z. B. رَفتَن) – eins pro Nachricht.', 15, beispiel='رَفتَن', infinitiv=True),
      spiel=SP('Quizmaster', 'Die Moderatorin/der Moderator stellt Quizfragen. Wer zuerst richtig antwortet, bekommt ✅.',
               'Stell die Fragen von deiner Karte nacheinander. Die erste richtige Antwort bekommt ✅. Lösungen stehen in Klammern.',
               ['جَمعِ «دوست» چیست؟ (دوستان / دوست‌ها)', '«رَفتَن» در گُذَشته با «ما»؟ (رَفتیم)', 'بَرعَکسِ «گَرم» چیست؟ (سَرد)', 'کوتاهِ «کِتابِ مَن»؟ (کِتابَم)',
                'ساعَتِ ۷:۳۰ به فارسی؟ (هَفت و نیم)', 'بُنِ مُضارِعِ «دیدَن»؟ (بین)', 'مَنفیِ «می‌رَوَم»؟ (نِمی‌رَوَم)', '«۲۵» به فارسی؟ (بیست و پَنج)']),
      blog=None),
 dict(icon='👋', titel='Ende der Ferien', fa='پایانِ تَعطیلات', wort=['یاد گِرِفتَن', 'در این تَعطیلات خِیلی یاد گِرِفتَم.'], wh=None,
      team=T('runde', 'در این تَعطیلات چه یاد گِرِفتی؟ یک کَلَمه‌یِ تازه و یک جُمله.', 'Was hast du in den Ferien gelernt? Ein neues Wort und ein Satz damit.',
             beispiel='کَلَمه‌یِ تازه‌یِ مَن «چَمِدان» اَست. چَمِدانَم را بَرایِ سَفَر بَستَم.'),
      blog=['بِهتَرین عَکسِ تَعطیلاتِ تو.', 'Dein schönstes Ferienfoto.']),
]
for i, t in enumerate(TAGE):
    t['tag'] = (START + datetime.timedelta(days=i)).isoformat()
    t['wort'] = {'fa': t['wort'][0], 'satz': t['wort'][1]}
    if t.get('blog'): t['blog'] = {'fa': t['blog'][0], 'de': t['blog'][1]}
DATA = {'id': 'winter-2026', 'titel': 'Ferien-Challenge Winter 2026/27', 'fa': 'چالِشِ تَعطیلاتِ زِمِستانی', 'start': TAGE[0]['tag'], 'ende': TAGE[-1]['tag'],
        'wiederholung': 'a-l1-10', 'tage': TAGE}
assert len(TAGE) == 20 and TAGE[-1]['tag'] == '2027-01-03'
os.makedirs(f'{R}/assets/ferien', exist_ok=True)
json.dump(DATA, open(f'{R}/assets/ferien/winter-2026.json', 'w'), ensure_ascii=False, indent=1)
print('Tage', len(TAGE), TAGE[0]['tag'], '–', TAGE[-1]['tag'])
