#!/usr/bin/env python3
"""Baut assets/winter/winter-2026.json – Winter-Challenge Persisch I (Lektion 1–11), 18.12.2026–06.01.2027.
Jeder Tag: 3 Aufgaben (Wortschatz · Grammatik/Satzbau · Übersetzen), jede Aufgabe aus 1–6 Items:
  paare  – Paare finden (Emoji/Persisch/Deutsch)
  sort   – Wörter in Kisten sortieren
  reihe  – in die richtige Reihenfolge bringen (bei Buchstaben: sep '' → ein Wort)
  bauen  – Satz aus Kacheln (dir: fa = nur Persisch, de2fa, fa2de)
Persisch I: keine Bedingungssätze, Possessivendungen erst ab Lektion 7 (Tag 12).
Aufruf: python3 werkzeuge/winter-bauen.py  (danach audio-texte.py + audio-erzeugen.py)
"""
import json, os, datetime, re
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def varianten(toks, rollen):
    """wie in wiederholung-bauen.py: Subjekt ↔ Zeitangabe tauschen, Pronomen (P) darf wegfallen"""
    out = [toks]
    si = [i for i, r in enumerate(rollen) if r in 'PS' and r]; zi = [i for i, r in enumerate(rollen) if r == 'Z']
    if si and zi and (max(si) + 1 == min(zi) or max(zi) + 1 == min(si)):
        a, b = sorted([si, zi], key=min); s0, e1 = min(a), max(b) + 1
        out.append(toks[:s0] + [toks[i] for i in b] + [toks[i] for i in a] + toks[e1:])
    if any(r == 'P' for r in rollen):
        pw = {toks[i] for i, r in enumerate(rollen) if r == 'P'}
        out += [[w for w in v if w not in pw] for v in list(out)]
    uniq = []
    for v in out:
        if v not in uniq: uniq.append(v)
    return uniq

def zerlege(fa):
    toks, rollen = [], []
    for w in re.sub('[،.؟!]', '', fa).split():
        if len(w) > 2 and w[1] == ':' and w[0] in 'PSZ': rollen.append(w[0]); toks.append(w[2:])
        else: rollen.append(''); toks.append(w)
    return toks, rollen

def ende(fa): return '؟' if fa.rstrip().endswith('؟') else ('!' if fa.rstrip().endswith('!') else '.')

def B(fa, extra=(), alt=()):
    """nur Persisch: Satz aus Kacheln"""
    t, r = zerlege(fa); ok = varianten(t, r)
    for a in alt:
        for v in varianten(*zerlege(a)):
            if v not in ok: ok.append(v)
    return {'typ': 'bauen', 'dir': 'fa', 'teile': t, 'extra': list(extra), 'ok': ok, 'loesung': ' '.join(t) + ende(fa)}

def DF(de, fa, extra=(), alt=()):
    d = B(fa, extra, alt); d.update(dir='de2fa', de=de); return d

def FD(fa, ok, extra=()):
    teile = ok[0].split(); low = {w.lower() for w in teile}; mehr = []
    for o in ok[1:]:
        for w in o.split():
            if w.lower() not in low and w.lower() not in {x.lower() for x in mehr}: mehr.append(w)
    return {'typ': 'bauen', 'dir': 'fa2de', 'fa': fa, 'teile': teile + mehr, 'extra': list(extra), 'ok': [o.lower().split() for o in ok], 'loesung': ok[0] + ('?' if fa.endswith('؟') else '.')}

def P(*paare, links='fa', rechts='fa'):
    """links/rechts: 'emoji' | 'fa' | 'de' – bestimmt Schrift und Richtung"""
    return {'typ': 'paare', 'links': links, 'rechts': rechts, 'paare': [list(p) for p in paare]}

def S(**kisten):
    """Kisten: Name → Liste; Name 'a__🍎 میوه' (Schlüssel egal, Titel nach __)"""
    return {'typ': 'sort', 'kisten': [{'titel': k.split('__', 1)[1], 'woerter': v} for k, v in kisten.items()]}

def RE(*reihe, sep=' ', hinweis=''):
    return {'typ': 'reihe', 'reihe': list(reihe), 'sep': sep, 'hinweis': hinweis}

A_WS = 'Wortschatz'; A_GR = 'Grammatik & Satzbau'; A_UE = 'Übersetzen'
def tag(nr, icon, titel, fa, lek, ws, gr, ue, final=False):
    d = datetime.date(2026, 12, 18) + datetime.timedelta(days=nr - 1)
    return {'nr': nr, 'datum': d.isoformat(), 'icon': icon, 'titel': titel, 'fa': fa, 'lek': lek, 'final': final,
            'aufgaben': [{'art': 'ws', 'titel': A_WS, 'items': ws}, {'art': 'gr', 'titel': A_GR, 'items': gr}, {'art': 'ue', 'titel': A_UE, 'items': ue}]}

T = []
# ── 1 · L1 Schrift & Laute
T.append(tag(1, '✍️', 'Schrift & Laute', 'اَلِفبا', 'L1',
    [P(('❄️', 'بَرف'), ('🌙', 'ماه'), ('⭐', 'سِتارِه'), ('🍎', 'سیب'), ('🐈', 'گُربِه'), ('🏠', 'خانِه'), links='emoji'),
     S(**{'a__بـ': ['بَرف', 'باران', 'باغ', 'بابا'], 'b__سـ': ['سیب', 'سَر', 'سَرد', 'سِتارِه']})],
    [RE('ب', 'ا', 'ر', 'ا', 'ن', sep='', hinweis='🌧️'), RE('ک', 'ت', 'ا', 'ب', sep='', hinweis='📖'), RE('د', 'و', 'س', 'ت', sep='', hinweis='🤝'), RE('خ', 'ا', 'ن', 'ه', sep='', hinweis='🏠')],
    [P(('Schnee', 'بَرف'), ('Nacht', 'شَب'), ('Wasser', 'آب'), ('Buch', 'کِتاب'), ('Freund/in', 'دوست'), ('Tag', 'روز'), links='de'),
     P(('Apfel', 'سیب'), ('Tür', 'دَر'), ('Hand', 'دَست'), ('warm', 'گَرم'), ('kalt', 'سَرد'), ('Sonne', 'آفتاب'), links='de')]))
# ── 2 · L2 sein
T.append(tag(2, '🙋', 'Wer bin ich? – sein', 'مَن کیستَم؟', 'L2',
    [P(('😴', 'خَستِه'), ('😋', 'گُرُسنِه'), ('🥤', 'تِشنِه'), ('😊', 'شاد'), ('😢', 'غَمگین'), ('😠', 'عَصَبانی'), links='emoji'),
     S(**{'a__🙂': ['شاد', 'خوشحال', 'آرام'], 'b__🙁': ['غَمگین', 'عَصَبانی', 'نِگَران', 'ناراحَت']})],
    [P(('مَن', 'هَستَم'), ('تو', 'هَستی'), ('او', 'اَست'), ('ما', 'هَستیم'), ('شُما', 'هَستید'), ('آنها', 'هَستَند')),
     B('P:مَن خَستِه هَستَم.', ['هَستی']), B('P:تو گُرُسنِه هَستی؟', ['هَستَم']), B('P:ما شاد هَستیم.', ['اَست']), B('P:آنها نِگَران نیستَند.', ['نیستیم'])],
    [P(('ich', 'مَن'), ('du', 'تو'), ('er / sie', 'او'), ('wir', 'ما'), ('ihr / Sie', 'شُما'), ('sie (Pl.)', 'آنها'), links='de'),
     DF('Ich bin müde.', 'P:مَن خَستِه هَستَم.', ['هَستی', 'گُرُسنِه']), DF('Bist du hungrig?', 'P:تو گُرُسنِه هَستی؟', ['هَستَم', 'تِشنِه']),
     FD('ما خوشحال نیستیم.', ['Wir sind nicht froh'], ['bin', 'traurig'])]))
# ── 3 · L2 Berufe & Gefühle
T.append(tag(3, '👩‍🍳', 'Berufe & Gefühle', 'شُغل و حال', 'L2',
    [P(('👩‍🏫', 'مُعَلِّم'), ('🩺', 'پِزِشک'), ('👮', 'پُلیس'), ('🧑‍🍳', 'آشپَز'), ('🚕', 'رانَندِه'), ('🎤', 'خوانَندِه'), links='emoji'),
     S(**{'a__💼': ['پَرَستار', 'فُروشَندِه', 'کارمَند', 'مُتَرجِم'], 'b__💭': ['خَستِه', 'شاد', 'سیر', 'آرام']})],
    [B('آیا P:تو دانِشجو هَستی؟', ['هَستَم']), B('P:او پِزِشک نیست.', ['نیستَم']), B('P:ما پَرَستار نیستیم.', ['نیستید']),
     B('P:آنها رانَندِه هَستَند.', ['اَست']), B('حالِ شُما چِطور اَست؟', ['چِرا'])],
    [P(('Arzt / Ärztin', 'پِزِشک'), ('Lehrer/in', 'مُعَلِّم'), ('Verkäufer/in', 'فُروشَندِه'), ('Fahrer/in', 'رانَندِه'), ('Übersetzer/in', 'مُتَرجِم'), links='de'),
     DF('Er ist Arzt.', 'P:او پِزِشک اَست.', ['هَستَم', 'پَرَستار']), DF('Wir sind nicht müde.', 'P:ما خَستِه نیستیم.', ['نیستَند', 'هَستیم']),
     FD('آیا شُما مُتَرجِم هَستید؟', ['Sind Sie Übersetzer', 'Seid ihr Übersetzer'], ['bist'])]))
# ── 4 · L3 Ezāfe & Adjektive
T.append(tag(4, '🏡', 'Ezāfe & Gegensätze', 'اِضافه', 'L3',
    [P(('بُزُرگ', 'کوچَک'), ('نو', 'کُهنِه'), ('گَرم', 'سَرد'), ('خوب', 'بَد'), ('شاد', 'غَمگین'), ('تَمیز', 'کَثیف')),
     P(('🚗', 'ماشین'), ('🚲', 'دوچَرخِه'), ('📱', 'گوشی'), ('💻', 'کامپیوتِر'), ('💰', 'پول'), ('⏰', 'ساعَت'), links='emoji')],
    [B('P:او دانِشجوی خوبی اَست.', ['دانِشجو']), B('خانِه‌ی ما بُزُرگ نیست.', ['هَستیم']), B('تِهران شَهرِ بُزُرگی اَست.', ['کوچَک']), B('این ماشینِ قِرمِز نو اَست.', ['هَستَند'])],
    [P(('groß', 'بُزُرگ'), ('klein', 'کوچَک'), ('neu', 'نو'), ('alt', 'کُهنِه'), ('schön', 'زیبا'), ('sauber', 'تَمیز'), links='de'),
     DF('Das große Haus ist alt.', 'خانِه‌ی بُزُرگ کُهنِه اَست.', ['نو', 'هَستَند']), DF('Die Stadt ist schön.', 'شَهر زیبا اَست.', ['کَثیف', 'هَستَند']),
     FD('کِتابِ مَن نو اَست.', ['Mein Buch ist neu'], ['alt', 'dein'])]))
# ── 5 · L3 Farben, Länder, Sprachen
T.append(tag(5, '🎨', 'Farben, Länder & Sprachen', 'رَنگ‌ها و کِشوَرها', 'L3',
    [P(('🔴', 'قِرمِز'), ('🔵', 'آبی'), ('🟢', 'سَبز'), ('🟡', 'زَرد'), ('⚫', 'سیاه'), ('⚪', 'سَفید'), links='emoji'),
     S(**{'a__🌍': ['ایران', 'آلمان', 'فَرانسه', 'تُرکیه'], 'b__🗣️': ['فارسی', 'آلمانی', 'فَرانسَوی', 'تُرکی']})],
    [B('P:مَن اَهلِ آلمان هَستَم.', ['هَستی']), B('P:تو اَهلِ کُجا هَستی؟', ['هَستَم']), B('P:ما اَهلِ ایران نیستیم.', ['نیستَند']), B('این گُلِ زَرد خِیلی زیباست.', ['هَستَند'])],
    [P(('rot', 'قِرمِز'), ('blau', 'آبی'), ('grün', 'سَبز'), ('schwarz', 'سیاه'), ('weiß', 'سَفید'), ('Deutschland', 'آلمان'), links='de'),
     DF('Woher kommst du?', 'P:تو اَهلِ کُجا هَستی؟', ['کِی', 'هَستَم']), DF('Ich komme aus Iran.', 'P:مَن اَهلِ ایران هَستَم.', ['هَستی', 'فارسی']),
     FD('ماشین سیاه اَست.', ['Das Auto ist schwarz'], ['weiß', 'sind'])]))
# ── 6 · L4 Familie – haben
T.append(tag(6, '👨‍👩‍👧', 'Familie – haben', 'خانِواده', 'L4',
    [P(('👨', 'پِدَر'), ('👩', 'مادَر'), ('👦', 'پِسَر'), ('👧', 'دُختَر'), ('👴', 'پِدَربُزُرگ'), ('👵', 'مادَربُزُرگ'), links='emoji'),
     S(**{'a__👨': ['پِدَر', 'بَرادَر', 'عَمو', 'دایی'], 'b__👩': ['مادَر', 'خواهَر', 'عَمّه', 'خالِه']})],
    [P(('مَن', 'دارَم'), ('تو', 'داری'), ('او', 'دارَد'), ('ما', 'داریم'), ('شُما', 'دارید'), ('آنها', 'دارَند')),
     B('P:مَن دو خواهَر دارَم.', ['خواهَرها']), B('P:تو بَرادَر داری؟', ['دارَم']), B('P:او ماشین نَدارَد.', ['نَدارَم']), B('P:ما یِک گُربِه داریم.', ['دارید'])],
    [P(('Vater', 'پِدَر'), ('Mutter', 'مادَر'), ('Bruder', 'بَرادَر'), ('Schwester', 'خواهَر'), ('Großvater', 'پِدَربُزُرگ'), links='de'),
     DF('Ich habe einen Bruder.', 'P:مَن یِک بَرادَر دارَم.', ['بَرادَرها', 'داری'], alt=['P:مَن بَرادَر دارَم']),
     DF('Hast du ein Auto?', 'P:تو ماشین داری؟', ['دارَم', 'ماشین‌ها'], alt=['P:تو یِک ماشین داری']),
     FD('ما دو گُربِه داریم.', ['Wir haben zwei Katzen'], ['Katze', 'hat'])]))
# ── 7 · L4 Zahlen 1–10
T.append(tag(7, '🎁', 'Zahlen 1–10 & Geschenke', 'عَدَدها', 'L4',
    [P(('۱', 'یِک'), ('۲', 'دو'), ('۳', 'سِه'), ('۴', 'چَهار'), ('۵', 'پَنج'), ('۶', 'شِش'), links='emoji'),
     RE('دو', 'سِه', 'پَنج', 'هَفت', 'نُه', 'دَه', hinweis='۱ → ۱۰')],
    [B('P:مَن سِه هِدیه دارَم.', ['هِدیه‌ها']), B('P:او پَنج کِتاب دارَد.', ['کِتاب‌ها']), B('P:ما دو ماشین داریم.', ['ماشین‌ها']), B('P:تو چَند خواهَر داری؟', ['خواهَرها'])],
    [P(('drei', 'سِه'), ('fünf', 'پَنج'), ('sieben', 'هَفت'), ('acht', 'هَشت'), ('zehn', 'دَه'), links='de'),
     DF('Wie viele Brüder hast du?', 'P:تو چَند بَرادَر داری؟', ['بَرادَرها', 'کِی']), DF('Sie haben vier Kinder.', 'P:آنها چَهار بَچّه دارَند.', ['بَچّه‌ها', 'دارَد']),
     FD('او دَه کِتاب دارَد.', ['Er hat zehn Bücher', 'Sie hat zehn Bücher'], ['Buch'])]))
# ── 8 · L5 Obst, Gemüse – mögen
T.append(tag(8, '🍊', 'Obst, Gemüse & mögen', 'میوه و سَبزی', 'L5',
    [P(('🍊', 'پُرتِقال'), ('🍌', 'موز'), ('🍇', 'اَنگور'), ('🍉', 'هِندِوانِه'), ('🥕', 'هَویج'), ('🥒', 'خیار'), links='emoji'),
     S(**{'a__🍎 میوه': ['سیب', 'گیلاس', 'توت‌فَرَنگی'], 'b__🥦 سَبزی': ['پیاز', 'کاهو', 'گوجه‌فَرَنگی'], 'c__☕': ['چای', 'قَهوِه', 'شیر']})],
    [B('P:مَن چای دوست دارَم.', ['داری']), B('P:تو قَهوِه دوست نَداری؟', ['نَدارَم']), B('P:او اَصلاً پیاز دوست نَدارَد.', ['دارَد']), B('P:ما هَر دو موز دوست داریم.', ['دارَند'])],
    [P(('Tee', 'چای'), ('Kaffee', 'قَهوِه'), ('Milch', 'شیر'), ('Zwiebel', 'پیاز'), ('Saft', 'آبمیوه'), links='de'),
     DF('Ich mag Tee.', 'P:مَن چای دوست دارَم.', ['داری', 'قَهوِه']), DF('Er mag gar keine Zwiebeln.', 'P:او اَصلاً پیاز دوست نَدارَد.', ['دارَد', 'خیار']),
     FD('تو موز دوست داری؟', ['Magst du Bananen'], ['mag', 'Äpfel'])]))
# ── 9 · L5 را
T.append(tag(9, '🧀', 'Essen & das Objekt mit را', 'را', 'L5',
    [P(('🧀', 'پَنیر'), ('🍯', 'عَسَل'), ('🍚', 'بِرِنج'), ('🥚', 'تُخم‌مُرغ'), ('🐟', 'ماهی'), ('🍰', 'کِیک'), links='emoji'),
     S(**{'a__🍽️ خوردَن': ['نان', 'بِرِنج', 'پَنیر', 'کِیک'], 'b__🥤 نوشیدَن': ['چای', 'شیر', 'دوغ', 'آبمیوه']})],
    [B('P:مَن این سیب را دوست دارَم.', ['به']), B('P:تو آن فیلم را دوست داری؟', ['داریم']), B('P:او این غَذا را دوست نَدارَد.', ['نَدارَم']), B('P:ما کِیکِ مادَربُزُرگ را دوست داریم.', ['به'])],
    [P(('Käse', 'پَنیر'), ('Reis', 'بِرِنج'), ('Ei', 'تُخم‌مُرغ'), ('Fisch', 'ماهی'), ('Kuchen', 'کِیک'), links='de'),
     DF('Ich mag diesen Film.', 'P:مَن این فیلم را دوست دارَم.', ['به', 'داری']), DF('Magst du diesen Kuchen nicht?', 'P:تو این کِیک را دوست نَداری؟', ['داری', 'به']),
     FD('او آن ماهی را دوست دارَد.', ['Er mag den Fisch', 'Sie mag den Fisch', 'Er mag diesen Fisch', 'Sie mag diesen Fisch'], ['Fische'])]))
# ── 10 · L6 Präteritum
T.append(tag(10, '🕰️', 'Gestern – das Präteritum', 'گُذَشته‌ی ساده', 'L6',
    [P(('🍽️', 'خوردَن'), ('🥤', 'نوشیدَن'), ('📖', 'خواندَن'), ('✍️', 'نِوِشتَن'), ('🍳', 'پُختَن'), ('😴', 'خوابیدَن'), links='emoji'),
     RE('صُبح', 'ظُهر', 'عَصر', 'شَب', hinweis='🌅 → 🌙')],
    [P(('رَفتَن', 'رَفتَم'), ('آمَدَن', 'آمَدَم'), ('خوردَن', 'خوردَم'), ('دیدَن', 'دیدَم'), ('نوشیدَن', 'نوشیدَم'), ('خواندَن', 'خواندَم')),
     B('Z:دیروز P:مَن به دانِشگاه رَفتَم.', ['رَفتی']), B('Z:دیشَب P:ما فیلم دیدیم.', ['دیدَند']), B('P:او Z:دیروز به کِلاس نیامَد.', ['نیامَدَم']), B('P:تو صُبحانِه خوردی؟', ['خوردَم'])],
    [P(('gestern', 'دیروز'), ('gestern Abend', 'دیشَب'), ('heute Abend', 'اِمشَب'), ('früh', 'زود'), ('Mittag', 'ظُهر'), links='de'),
     DF('Gestern bin ich ins Kino gegangen.', 'Z:دیروز P:مَن به سینِما رَفتَم.', ['رَفتی', 'آمَدَم']), DF('Wir haben gestern Abend Tee getrunken.', 'P:ما Z:دیشَب چای نوشیدیم.', ['نوشیدَند', 'اِمشَب']),
     FD('او دیروز نامِه نِوِشت.', ['Er hat gestern einen Brief geschrieben', 'Sie hat gestern einen Brief geschrieben', 'Gestern hat er einen Brief geschrieben', 'Gestern hat sie einen Brief geschrieben'], ['schreibt'])]))
# ── 11 · L6 Orte, war/hatte
T.append(tag(11, '📍', 'Orte, war & hatte', 'کُجا بودی؟', 'L6',
    [P(('🎓', 'دانِشگاه'), ('📚', 'کِتابخانِه'), ('🎬', 'سینِما'), ('🌳', 'پارک'), ('🍽️', 'رِستوران'), ('🏫', 'مَدرِسِه'), links='emoji'),
     RE('صُبحانِه', 'ناهار', 'شام', hinweis='🌅 → 🌙')],
    [B('P:مَن Z:دیروز خِیلی خَستِه بودَم.', ['هَستَم']), B('Z:دیشَب P:ما کِلاس داشتیم.', ['داریم']), B('Z:صُبح P:او به کِتابخانِه رَفت.', ['دَر']), B('P:تو Z:دیروز کُجا بودی؟', ['بودَم'])],
    [P(('Universität', 'دانِشگاه'), ('Bibliothek', 'کِتابخانِه'), ('Schule', 'مَدرِسِه'), ('Kino', 'سینِما'), ('Abendessen', 'شام'), links='de'),
     DF('Gestern war ich zu Hause.', 'Z:دیروز P:مَن در خانِه بودَم.', ['به', 'هَستَم']), DF('Wir hatten heute Morgen Unterricht.', 'Z:اِمروز Z:صُبح P:ما کِلاس داشتیم.', ['داریم', 'دیشَب']),
     FD('دیروز کُجا بودی؟', ['Wo warst du gestern'], ['bist', 'wann'])]))
# ── 12 · L7 mein, dein – را
T.append(tag(12, '🔑', 'Mein, dein & را', 'کِتابَم، کِتابَت', 'L7',
    [P(('🔑', 'کِلید'), ('🎁', 'هِدیه'), ('👕', 'لِباس'), ('📷', 'عَکس'), ('💊', 'دارو'), ('🚌', 'اُتوبوس'), links='emoji'),
     S(**{'a__📍': ['بازار', 'داروخانِه', 'نانوایی', 'ایستگاه'], 'b__📦': ['کِلید', 'لِباس', 'پَیام', 'هِدیه']})],
    [P(('مَن', 'کِتابَم'), ('تو', 'کِتابَت'), ('او', 'کِتابَش'), ('ما', 'کِتابِمان'), ('شُما', 'کِتابِتان'), ('آنها', 'کِتابِشان')),
     B('P:مَن کِلیدَم را گُم کَردَم.', ['کِلیدَت']), B('P:تو گوشی‌اَت را پِیدا کَردی؟', ['گوشی‌اَم']), B('P:او لِباسَش را شُست.', ['لِباسَم']), B('P:ما خانِه‌مان را دوست داریم.', ['خانِه‌تان'])],
    [P(('Schlüssel', 'کِلید'), ('Geschenk', 'هِدیه'), ('Foto', 'عَکس'), ('Nachricht', 'پَیام'), ('Markt', 'بازار'), links='de'),
     DF('Ich habe meinen Schlüssel verloren.', 'P:مَن کِلیدَم را گُم کَردَم.', ['کِلیدَت', 'پِیدا']), DF('Hast du dein Handy gefunden?', 'P:تو گوشی‌اَت را پِیدا کَردی؟', ['گوشی‌اَم', 'کَردَم']),
     FD('او عَکسَش را فِرِستاد.', ['Er hat sein Foto geschickt', 'Sie hat ihr Foto geschickt'], ['mein'])]))
# ── 13 · L8 Plural & Feier
T.append(tag(13, '🎈', 'Die Feier – Plural', 'جَشن', 'L8',
    [P(('🕯️', 'شَمع'), ('🎈', 'بادکُنَک'), ('🎵', 'آهَنگ'), ('🍬', 'شیرینی'), ('💃', 'رَقصیدَن'), ('😂', 'خَندیدَن'), links='emoji'),
     S(**{'a__ـها': ['کِتاب‌ها', 'خانِه‌ها', 'گُل‌ها', 'شَمع‌ها'], 'b__ـان': ['دوستان', 'مِهمانان', 'دانِشجویان', 'مَردان']})],
    [B('هَمه به جَشن آمَدَند.', ['آمَد']), B('مِهمان‌ها شیرینی خوردَند.', ['خورد']), B('هیچ‌کَس نَرَقصید.', ['رَقصید']), B('بَچّه‌ها خِیلی خَندیدَند.', ['خَندید'])],
    [P(('Gast', 'مِهمان'), ('Fest', 'جَشن'), ('Kerze', 'شَمع'), ('Luftballon', 'بادکُنَک'), ('Lied', 'آهَنگ'), links='de'),
     DF('Alle sind zum Fest gekommen.', 'هَمه به جَشن آمَدَند.', ['آمَد', 'هیچ‌کَس']), DF('Die Kinder haben getanzt.', 'بَچّه‌ها رَقصیدَند.', ['بَچّه', 'رَقصید']),
     FD('هیچ‌کَس نیامَد.', ['Niemand ist gekommen', 'Niemand kam'], ['alle'])]))
# ── 14 · L8 Zahlen bis 100 & Alter
T.append(tag(14, '🎆', 'Zahlen bis 100 & Alter', 'چَند سال داری؟', 'L8',
    [P(('۱۲', 'دَوازدَه'), ('۱۵', 'پانزدَه'), ('۲۰', 'بیست'), ('۳۰', 'سی'), ('۵۰', 'پَنجاه'), ('۱۰۰', 'صَد'), links='emoji'),
     RE('یازدَه', 'نوزدَه', 'سی', 'شَصت', 'نَوَد', 'صَد', hinweis='۱۱ → ۱۰۰')],
    [B('P:مَن بیست و پَنج سال دارَم.', ['سال‌ها']), B('P:تو چَند سال داری؟', ['سال‌ها']), B('مادَربُزُرگ هَشتاد سال دارَد.', ['دارَند']), B('سی نَفَر به جَشن آمَدَند.', ['نَفَرها'])],
    [P(('zwanzig', 'بیست'), ('fünfzig', 'پَنجاه'), ('hundert', 'صَد'), ('Jahr', 'سال'), ('Person', 'نَفَر'), links='de'),
     DF('Wie alt bist du?', 'P:تو چَند سال داری؟', ['سال‌ها', 'دارَم']), DF('Ich bin zwanzig Jahre alt.', 'P:مَن بیست سال دارَم.', ['سال‌ها', 'داری']),
     FD('پِدَربُزُرگ هَفتاد سال دارَد.', ['Großvater ist siebzig Jahre alt', 'Der Großvater ist siebzig Jahre alt'], ['sieben'])]))
# ── 15 · L9 Präsens
T.append(tag(15, '☀️', 'Jeden Tag – das Präsens', 'هَر روز', 'L9',
    [P(('🚿', 'دوش گِرِفتَن'), ('⏰', 'بیدار شُدَن'), ('💼', 'کار کَردَن'), ('🏃', 'وَرزِش کَردَن'), ('🎧', 'گوش دادَن'), ('🚶', 'قَدَم زَدَن'), links='emoji'),
     RE('هَمیشه', 'مَعمولاً', 'اَغلَب', 'گاهی', 'هیچ‌وَقت', hinweis='100 % → 0 %')],
    [P(('رَفتَن', 'می‌رَوَم'), ('آمَدَن', 'می‌آیَم'), ('خوردَن', 'می‌خورَم'), ('دیدَن', 'می‌بینَم'), ('خوابیدَن', 'می‌خوابَم'), ('نِوِشتَن', 'می‌نِویسَم')),
     B('P:مَن Z:هَر Z:روز قَهوِه می‌نوشَم.', ['نوشیدَم']), B('P:او Z:صُبح Z:زود بیدار می‌شَوَد.', ['می‌شَوَم']), B('P:تو هیچ‌وَقت صُبحانِه نِمی‌خوری؟', ['می‌خوری']), B('P:آنها Z:شَنبه فوتبال بازی می‌کُنَند.', ['می‌کُنَد'])],
    [P(('immer', 'هَمیشه'), ('oft', 'اَغلَب'), ('manchmal', 'گاهی'), ('nie', 'هیچ‌وَقت'), ('jeden Tag', 'هَر روز'), links='de'),
     DF('Ich trinke jeden Tag Kaffee.', 'P:مَن Z:هَر Z:روز قَهوِه می‌نوشَم.', ['نوشیدَم', 'می‌نوشی']), DF('Er steht früh auf.', 'P:او Z:زود بیدار می‌شَوَد.', ['می‌شَوَم', 'دیر']),
     FD('ما گاهی با هَم شام می‌خوریم.', ['Wir essen manchmal zusammen zu Abend', 'Manchmal essen wir zusammen zu Abend'], ['immer'])]))
# ── 16 · L9 Uhrzeit & Wochentage
T.append(tag(16, '🕘', 'Uhrzeit & Wochentage', 'ساعَت و روزهای هَفته', 'L9',
    [RE('شَنبه', 'یِکشَنبه', 'دوشَنبه', 'سه‌شَنبه', 'چَهارشَنبه', 'پَنجشَنبه', 'جُمعه', hinweis='📅'),
     P(('🕐', 'یِک'), ('🕒', 'سِه'), ('🕕', 'شِش'), ('🕘', 'نُه'), ('🕛', 'دَوازدَه'), links='emoji')],
    [B('ساعَت چَند اَست؟', ['کِی']), B('ساعَت دو و نیم اَست.', ['رُبع']), B('P:مَن Z:ساعَتِ Z:هَفت بیدار می‌شَوَم.', ['می‌شَوَد']), B('P:ما Z:جُمعه کار نِمی‌کُنیم.', ['نِمی‌کُنَند'])],
    [P(('Montag', 'دوشَنبه'), ('Freitag', 'جُمعه'), ('Samstag', 'شَنبه'), ('halb', 'نیم'), ('Minute', 'دَقیقه'), links='de'),
     DF('Wie spät ist es?', 'ساعَت چَند اَست؟', ['کِی', 'نیم']), DF('Der Unterricht beginnt um neun Uhr.', 'S:کِلاس Z:ساعَتِ Z:نُه شُروع می‌شَوَد.', ['می‌شَوَند', 'دَه']),
     FD('ما جُمعه کار نِمی‌کُنیم.', ['Wir arbeiten am Freitag nicht', 'Am Freitag arbeiten wir nicht', 'Wir arbeiten freitags nicht'], [])]))
# ── 17 · L10 Fragewörter
T.append(tag(17, '❓', 'Fragewörter', 'کُجا؟ کِی؟ چِرا؟', 'L10',
    [P(('📍', 'کُجا'), ('⏰', 'کِی'), ('👤', 'چه کَسی'), ('🔢', 'چَند'), ('💰', 'چِقَدر'), ('🤔', 'چِرا'), links='emoji'),
     S(**{'a__🏠': ['آشپَزخانِه', 'حَمّام', 'بالکُن', 'پَذیرایی'], 'b__🏙️': ['بانک', 'نانوایی', 'بیمارِستان', 'ایستگاه']})],
    [B('P:تو اَز کُجا آمَدی؟', ['آمَدَم']), B('کِلاس کِی شُروع می‌شَوَد؟', ['می‌شَوَند']), B('چه کَسی این نامِه را نِوِشت؟', ['نِوِشتَم']), B('آیا P:شُما در این مَحَلّه زِندِگی می‌کُنید؟', ['می‌کُنَند'])],
    [P(('wo', 'کُجا'), ('wann', 'کِی'), ('wer', 'چه کَسی'), ('wie viel', 'چِقَدر'), ('warum', 'چِرا'), links='de'),
     DF('Wo wohnst du?', 'P:تو کُجا زِندِگی می‌کُنی؟', ['کِی', 'می‌کُنَم']), DF('Wann kommt der Bus?', 'اُتوبوس کِی می‌آیَد؟', ['کُجا', 'می‌آیَند']),
     FD('بانک کُجاست؟', ['Wo ist die Bank'], ['wann', 'sind'])]))
# ── 18 · L10 Warum? – weil; jemand/etwas
T.append(tag(18, '🚌', 'Warum? Weil …', 'چِرا؟ چون …', 'L10',
    [P(('نَزدیک', 'دور'), ('شُلوغ', 'ساکِت'), ('پُر', 'خالی'), ('باز', 'بَسته'), ('زود', 'دیر'), ('بُزُرگ', 'کوچَک')),
     P(('🚕', 'تاکسی'), ('🚌', 'اُتوبوس'), ('🚇', 'مِترو'), ('🚶', 'پیاده'), ('🏦', 'بانک'), ('🏥', 'بیمارِستان'), links='emoji')],
    [B('چِرا دیر آمَدی؟', ['چون']), B('دیر آمَدَم چون اُتوبوس دیر آمَد.', ['چِرا']), B('P:او چیزی نَخورد.', ['خوردَم']), B('P:تو جایی رَفتی؟', ['رَفتَم']), B('مَگَر P:تو خَستِه نیستی؟', ['هَستَم'])],
    [P(('nah', 'نَزدیک'), ('weit', 'دور'), ('voll, laut', 'شُلوغ'), ('ruhig', 'ساکِت'), ('offen', 'باز'), links='de'),
     DF('Warum bist du müde?', 'چِرا P:تو خَستِه هَستی؟', ['چون', 'هَستَم'], alt=['P:تو چِرا خَستِه هَستی']),
     DF('Weil ich viel gearbeitet habe.', 'چون P:مَن خِیلی کار کَردَم.', ['چِرا', 'کَردی']),
     FD('کَسی خانِه نیست.', ['Niemand ist zu Hause', 'Es ist niemand zu Hause'], ['jemand'])]))
# ── 19 · L11 Wetter & Jahreszeiten
T.append(tag(19, '⛄', 'Wetter, aber, deshalb', 'آب و هَوا', 'L11',
    [P(('☀️', 'آفتابی'), ('☁️', 'اَبری'), ('🌧️', 'بارانی'), ('❄️', 'بَرفی'), ('🌸', 'بَهار'), ('🍂', 'پاییز'), links='emoji'),
     RE('بَهار', 'تابِستان', 'پاییز', 'زِمِستان', hinweis='🌸 → ⛄')],
    [B('هَوا سَرد اَست وَلی آفتابی اَست.', ['چون']), B('باران می‌بارَد بَرای هَمین چَتر می‌بَرَم.', ['چون']), B('P:مَن هَم چای دوست دارَم هَم قَهوِه.', ['نَه']), B('P:او نَه گُرُسنِه اَست نَه تِشنِه.', ['هَم'])],
    [P(('Winter', 'زِمِستان'), ('Sommer', 'تابِستان'), ('Schnee', 'بَرف'), ('sonnig', 'آفتابی'), ('bewölkt', 'اَبری'), links='de'),
     DF('Es ist kalt, aber sonnig.', 'هَوا سَرد اَست وَلی آفتابی اَست.', ['چون', 'گَرم'], alt=['هَوا سَرد وَلی آفتابی اَست']),
     DF('Im Winter schneit es.', 'Z:در Z:زِمِستان S:بَرف می‌بارَد.', ['بَهار', 'می‌بارید']),
     FD('نَه گَرم اَست نَه سَرد.', ['Es ist weder warm noch kalt'], ['sowohl', 'als'])]))
# ── 20 · Finale
T.append(tag(20, '🌟', 'Großes Finale', 'فینالِ بُزُرگ', 'L1–L11',
    [P(('❄️', 'بَرف'), ('🎁', 'هِدیه'), ('🍊', 'پُرتِقال'), ('👵', 'مادَربُزُرگ'), ('🕯️', 'شَمع'), ('☕', 'چای'), links='emoji'),
     S(**{'a__👨‍👩‍👧 خانِواده': ['خواهَر', 'عَمو', 'پِسَر'], 'b__🍽️ غَذا': ['نان', 'پَنیر', 'بِرِنج'], 'c__📍 شَهر': ['پارک', 'بازار', 'بانک']}),
     RE('شَنبه', 'یِکشَنبه', 'دوشَنبه', 'سه‌شَنبه', 'چَهارشَنبه', 'پَنجشَنبه', 'جُمعه', hinweis='📅')],
    [B('P:مَن دو بَرادَر دارَم.', ['بَرادَرها']), B('Z:دیروز P:ما به پارک رَفتیم.', ['دَر']), B('P:او Z:هَر Z:روز فارسی می‌خوانَد.', ['خواند']),
     B('P:تو کِلیدَت را پِیدا کَردی؟', ['کِلیدَم']), B('بَچّه‌ها خِیلی شاد بودَند.', ['بود']), B('P:مَن نیامَدَم چون بیمار بودَم.', ['چِرا'])],
    [P(('Freund/in', 'دوست'), ('Haus', 'خانِه'), ('gestern', 'دیروز'), ('immer', 'هَمیشه'), ('Winter', 'زِمِستان'), links='de'),
     DF('Ich habe eine Katze.', 'P:مَن یِک گُربِه دارَم.', ['گُربِه‌ها', 'داری'], alt=['P:مَن گُربِه دارَم']),
     DF('Gestern waren wir auf dem Markt.', 'Z:دیروز P:ما در بازار بودیم.', ['هَستیم', 'به']),
     DF('Ich stehe jeden Tag früh auf.', 'P:مَن Z:هَر Z:روز Z:زود بیدار می‌شَوَم.', ['دیر', 'می‌شَوَد']),
     FD('زِمِستان سَرد اَست وَلی زیباست.', ['Der Winter ist kalt aber schön'], ['warm', 'weil'])], final=True))

# Prüfungen: keine gesperrten Wörter, keine Bedingungssätze, Paare eindeutig, Ablenker nicht Teil der Lösung
SPERR = re.compile('خدا|عید|نماز|مسجد|اگر|اگه|انشا')
for t in T:
    s = json.dumps(t, ensure_ascii=False)
    assert not SPERR.search(s), (t['nr'], SPERR.search(s).group())
    for a in t['aufgaben']:
        for it in a['items']:
            if it['typ'] == 'paare':
                L = [p[0] for p in it['paare']]; Rr = [p[1] for p in it['paare']]
                assert len(set(L)) == len(L) and len(set(Rr)) == len(Rr), (t['nr'], it)
            if it['typ'] == 'bauen' and it['dir'] != 'fa2de':
                assert all(w not in it['teile'] for w in it['extra']), (t['nr'], it['loesung'], it['extra'])
DATA = {'id': 'winter-2026', 'titel': 'Winter-Challenge · Persisch I', 'fa': 'چالِشِ زِمِستانی', 'von': T[0]['datum'], 'bis': T[-1]['datum'],
        'beschreibung': '20 Türchen vom 18.12. bis 06.01. – jeden Tag drei kleine Aufgaben zu Lektion 1–11, am Ende ein großes Finale.',
        'bonus': [[0, 2], [1, 1], [2, 0.5], [3, 0.25]], 'tage': T}
os.makedirs(f'{R}/assets/winter', exist_ok=True)
json.dump(DATA, open(f'{R}/assets/winter/winter-2026.json', 'w'), ensure_ascii=False, indent=1)
n = sum(len(a['items']) for t in T for a in t['aufgaben'])
print('Tage', len(T), 'Items', n, T[0]['datum'], '→', T[-1]['datum'])
