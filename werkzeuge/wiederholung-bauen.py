#!/usr/bin/env python3
"""Baut assets/wiederholung/a-l1-10.json – große Wiederholung Anfänger L1–L10 (Hausaufgabe, ohne Umschrift/Übersetzung).
Handgeschriebene Aufgaben stehen hier; Hör-Wortsalat, Diktat und Bildwörter kommen aus den Lektionen (Seed fest → stabil).
Item-Format: bei Auswahl steht die RICHTIGE Antwort immer an erster Stelle in "o" – die Seite mischt pro Person (ohne Muster).
Aufruf: python3 werkzeuge/wiederholung-bauen.py   (danach audio-texte.py + audio-erzeugen.py)
"""
import json, os, random, re
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rnd = random.Random(20261208)
HAR = re.compile('[ً-ْٰ]')
norm = lambda s: re.sub(r'[\s‌.،؟!:]+', '', HAR.sub('', s))
SPERR = re.compile('خدا|عید|نماز|مسجد|مشهد|نامزد|عروسی|قلیان')

def lek(datei): return json.load(open(f'{R}/lektionen/{datei}'))
def saetze(datei):
    out = []
    for s in lek(datei)['stationen']:
        for k in s['karten']:
            if k['typ'] == 'bauen' and k.get('trenner') == ' ':
                for w in k['woerter']:
                    teile = [t.strip(' .،؟!') for t in w['teile']]
                    if 3 <= len(teile) <= 7 and not SPERR.search(w['fa']):
                        out.append({'fa': w['fa'], 'teile': teile, 'extra': [t.strip(' .،؟!') for t in w.get('extra', [])], 'st': s['id']})
    return out
BENUTZT = set()
def salat(datei, n, extra_aus=None):
    pool, gesehen = [], set(BENUTZT)
    for x in saetze(datei):
        if norm(x['fa']) not in gesehen: gesehen.add(norm(x['fa'])); pool.append(x)
    rnd.shuffle(pool)
    # möglichst aus verschiedenen Stationen
    gew, st = [], set()
    for x in pool:
        if len(gew) < n and x['st'] not in st: gew.append(x); st.add(x['st'])
    for x in pool:
        if len(gew) < n and x not in gew: gew.append(x)
    alle_w = [t for x in saetze(datei) + (saetze(extra_aus) if extra_aus else []) for t in x['teile']]
    items = []
    for x in gew:
        BENUTZT.add(norm(x['fa']))
        drin = {norm(t) for t in x['teile']}
        ex = [e for e in x['extra'] if norm(e) not in drin]
        kand = [t for t in alle_w if norm(t) not in drin and norm(t) not in {norm(e) for e in ex}]
        rnd.shuffle(kand)
        for t in kand:
            if len(ex) >= 3: break
            if norm(t) not in {norm(e) for e in ex}: ex.append(t)
        items.append({'fa': x['fa'], 'teile': x['teile'], 'extra': ex[:3]})
    return items

def A(id, typ, titel, anleitung, items, **kw):
    d = {'id': id, 'typ': typ, 'titel': titel, 'anleitung': anleitung, 'items': items}; d.update(kw); return d
def W(q, *o): return {'q': q, 'o': list(o)}
def H(fa, *o): return {'fa': fa, 'o': list(o)}
def B(e, *o): return {'e': e, 'o': list(o)}
def P(*paare): return {'paare': [list(p) for p in paare]}
def U(q, teile, extra): return {'q': q, 'teile': teile, 'extra': extra}
def bild(paare, n_opt=4):
    """paare: [(fa, emoji)] → Bild zeigen, richtiges Wort wählen (Ablenker aus derselben Liste)"""
    out = []
    for fa, e in paare:
        andere = [p[0] for p in paare if p[0] != fa]; rnd.shuffle(andere)
        out.append(B(e, fa, *andere[:n_opt - 1]))
    return out
def hoerbild(paare, n_opt=4):
    out = []
    for fa, e in paare:
        andere = [p[1] for p in paare if p[1] != e]; rnd.shuffle(andere)
        out.append({'fa': fa, 'o': [e] + andere[:n_opt - 1], 'bild': True})
    return out
FAM = ['بپ', 'تطث', 'سصث', 'زذضظژ', 'حهخ', 'قغ', 'جچخ', 'کگ', 'رز', 'دذ', 'ای', 'وا']
def diktat_L1(n):
    kand = []
    for s in lek('01-alphabet.json')['stationen'][1:12]:
        for k in s['karten']:
            if k['typ'] == 'bauen' and not k.get('trenner') and not k.get('zeigen'):
                for w in k['woerter']:
                    if 3 <= len(w['teile']) <= 5 and not SPERR.search(w['fa']): kand.append((s['id'], w))
    rnd.shuffle(kand); gew, st = [], {}
    for sid, w in kand:
        if len(gew) < n and st.get(sid, 0) < 2 and norm(w['fa']) not in {norm(g['fa']) for g in gew}:
            ex = [e for e in (w.get('extra') or []) if e not in w['teile']][:1]
            for f in FAM:
                for c in w['teile']:
                    if c in f and len(ex) < 2:
                        alt = [d for d in f if d != c and d not in w['teile'] and d not in ex]
                        if alt: ex.append(rnd.choice(alt))
            gew.append({'fa': w['fa'], 'teile': w['teile'], 'extra': ex[:2]}); st[sid] = st.get(sid, 0) + 1
    return gew

S = []
# ───────────────────────────── 1 · Schrift & Laute (L1)
S.append({'id': 's01', 'icon': '🔤', 'titel': 'Schrift & Laute', 'fa': 'اَلِفبا', 'lek': 'L1', 'thema': 'Alle Buchstaben, kurze und lange Vokale, Wörter hören und schreiben', 'aufgaben': [
    A('s01a', 'hoerwahl', 'Welches Wort hörst du?', 'Hör genau zu und tippe das Wort an, das du hörst. 🔊 = noch einmal, 🐢 = langsam.', [
        H('باد', 'باد', 'بار', 'باز'), H('سَر', 'سَر', 'سیر', 'شیر'), H('دَر', 'دَر', 'دور', 'دَرد'), H('مار', 'مار', 'ماه', 'مادَر'),
        H('گُل', 'گُل', 'گوش', 'گوشت'), H('کوه', 'کوه', 'کوتاه', 'کار'), H('نان', 'نان', 'نام', 'نامِه'), H('تَب', 'تَب', 'تاب', 'تار'),
        H('خواب', 'خواب', 'خوب', 'آب'), H('زَن', 'زَن', 'زَمین', 'زِشت'), H('روز', 'روز', 'رود', 'زود'), H('شَب', 'شَب', 'شاد', 'سیب')]),
    A('s01b', 'diktat', 'Diktat: Wort hören und schreiben', 'Hör das Wort und setze es aus den Buchstaben zusammen.', diktat_L1(10)),
    A('s01c', 'bildwahl', 'Was ist auf dem Bild?', 'Lies die Wörter und tippe das passende Wort zum Bild an.', bild([
        ('سیب', '🍎'), ('کِتاب', '📕'), ('گُربِه', '🐱'), ('سَگ', '🐶'), ('باران', '🌧️'), ('بَرف', '❄️'), ('کَفش', '👟'),
        ('چَتر', '☂️'), ('ماه', '🌙'), ('کوه', '⛰️'), ('گُل', '🌸'), ('نان', '🍞')])),
    A('s01d', 'hoerwahl', 'Hören: Welches Bild passt?', 'Hör das Wort und tippe das passende Bild an.', hoerbild([
        ('دَست', '✋'), ('پا', '🦶'), ('آب', '💧'), ('اَبر', '☁️'), ('سِتارِه', '⭐'), ('دَر', '🚪'), ('جوراب', '🧦'), ('صابون', '🧼'), ('قُفل', '🔒'), ('مار', '🐍')]))]})
# ───────────────────────────── 2 · sein (L2)
S.append({'id': 's02', 'icon': '🙋', 'titel': 'Wer bin ich? – sein', 'fa': 'بودَن', 'lek': 'L2', 'thema': 'Personalpronomen, هَستَم / نیستَم, Kurzformen, Berufe und Gefühle', 'aufgaben': [
    A('s02a', 'paare', 'Wer gehört zu welcher Form?', 'Tippe links ein Wort an und dann rechts die passende Form.', [
        P(('مَن', 'هَستَم'), ('تو', 'هَستی'), ('او', 'اَست'), ('ما', 'هَستیم'), ('شُما', 'هَستید'), ('آنها', 'هَستَند')),
        P(('مَن', 'نیستَم'), ('تو', 'نیستی'), ('او', 'نیست'), ('ما', 'نیستیم'), ('شُما', 'نیستید'), ('آنها', 'نیستَند')),
        P(('مَن', 'خوبَم'), ('تو', 'خوبی'), ('ما', 'خوبیم'), ('شُما', 'خوبید'), ('آنها', 'خوبَند'))]),
    A('s02b', 'wahl', 'Welche Form fehlt?', 'Lies den Satz und tippe das fehlende Wort an.', [
        W('مَن دانِشجو … .', 'هَستَم', 'هَستی', 'هَستَند'), W('تو خَستِه … ؟', 'هَستی', 'هَستیم', 'اَست'),
        W('او پِزِشک … .', 'اَست', 'هَستَم', 'هَستید'), W('ما ایرانی … .', 'هَستیم', 'هَستَند', 'هَستی'),
        W('شُما مُعَلِّم … ؟', 'هَستید', 'هَستَم', 'اَست'), W('آنها گُرُسنِه … .', 'هَستَند', 'هَستیم', 'هَستی'),
        W('مَن بیمار … ؛ حالَم خوب اَست.', 'نیستَم', 'هَستَم', 'نیست'), W('او مُعَلِّم نیست، دانِشجو … .', 'اَست', 'هَستَم', 'نیستَند'),
        W('… پُلیس هَستَند.', 'آنها', 'او', 'مَن'), W('… خِیلی خَستِه‌اَم.', 'مَن', 'تو', 'ما'),
        W('حالِ شُما چِطور اَست؟ – مَمنون، … .', 'خوبَم', 'خوبید', 'خوبَند'), W('شُما عَصَبانی … ؟ – نَه، آرام هَستَم.', 'هَستید', 'هَستیم', 'نیستَم')]),
    A('s02c', 'bildwahl', 'Berufe und Gefühle', 'Tippe das passende Wort zum Bild an.', bild([
        ('پِزِشک', '🩺'), ('پُلیس', '👮'), ('رانَندِه', '🚕'), ('آشپَز', '🧑‍🍳'), ('مُعَلِّم', '🧑‍🏫'), ('خوانَندِه', '🎤'),
        ('غَمگین', '😢'), ('شاد', '😊'), ('عَصَبانی', '😠'), ('خَستِه', '🥱'), ('بیمار', '🤒')])),
    A('s02d', 'bauen', 'Verneine den Satz', 'Lies den Satz. Baue denselben Satz verneint – mit نیستَم, نیستی, نیست …', [
        U('مَن خَستِه هَستَم.', ['مَن', 'خَستِه', 'نیستَم'], ['نیست', 'هَستَم']),
        U('تو گُرُسنِه هَستی.', ['تو', 'گُرُسنِه', 'نیستی'], ['نیستَم', 'هَستی']),
        U('او رانَندِه اَست.', ['او', 'رانَندِه', 'نیست'], ['نیستَند', 'اَست']),
        U('ما غَمگین هَستیم.', ['ما', 'غَمگین', 'نیستیم'], ['نیستید', 'هَستیم']),
        U('شُما نِگَران هَستید.', ['شُما', 'نِگَران', 'نیستید'], ['نیستیم', 'هَستید']),
        U('آنها پَرَستار هَستَند.', ['آنها', 'پَرَستار', 'نیستَند'], ['نیست', 'هَستَند'])]),
    A('s02e', 'salat', 'Hören: Satz bauen', 'Hör den Satz und tippe die Wörter in der richtigen Reihenfolge an. Achtung: Es gibt Wörter zu viel!', salat('02-sein.json', 6))]})
# ───────────────────────────── 3 · Ezāfe (L3)
S.append({'id': 's03', 'icon': '🎨', 'titel': 'Ezāfe, Farben & Adjektive', 'fa': 'کَسرِه‌ی اِضافه', 'lek': 'L3', 'thema': 'Nomen + ـِ / ـیِ / ـی + Adjektiv, Gegensätze, Farben, Länder und Sprachen', 'aufgaben': [
    A('s03a', 'wahl', 'Welche Form ist richtig?', 'Tippe die richtig geschriebene Wortgruppe an.', [
        W('', 'خانِه‌ی بُزُرگ', 'خانِه بُزُرگ', 'بُزُرگِ خانِه'), W('', 'دانِشجویِ جَوان', 'دانِشجوِ جَوان', 'جَوانِ دانِشجو'),
        W('', 'کِتابِ قَشَنگ', 'کِتاب قَشَنگِ', 'قَشَنگِ کِتاب'), W('', 'گُربِه‌ی سیاه', 'گُربِه سیاه', 'سیاهِ گُربِه'),
        W('', 'دَریایِ زیبا', 'دَریاِ زیبا', 'زیبایِ دَریا'), W('', 'ماشینِ قِرمِز', 'ماشین قِرمِزِ', 'قِرمِزِ ماشین'),
        W('', 'صَندَلیِ کُهنِه', 'صَندَلی‌یی کُهنِه', 'کُهنِه‌ی صَندَلی'), W('', 'پَنجِره‌ی بُزُرگ', 'پَنجِرِه بُزُرگ', 'بُزُرگ پَنجِره')]),
    A('s03b', 'paare', 'Gegensätze', 'Finde die Gegensätze: links ein Wort, rechts das Gegenteil.', [
        P(('بُزُرگ', 'کوچَک'), ('نو', 'کُهنِه'), ('جَوان', 'پیر'), ('بُلَند', 'کوتاه'), ('زیبا', 'زِشت'), ('اَرزان', 'گِران')),
        P(('تَمیز', 'کَثیف'), ('آسان', 'سَخت'), ('روشَن', 'تاریک'), ('سِفید', 'سیاه'), ('گَرم', 'سَرد'), ('خوب', 'بَد'))]),
    A('s03c', 'bildwahl', 'Farben', 'Welche Farbe ist das?', bild([
        ('قِرمِز', '🔴'), ('آبی', '🔵'), ('سَبز', '🟢'), ('زَرد', '🟡'), ('سیاه', '⚫'), ('سِفید', '⚪'), ('بَنَفش', '🟣'), ('نارِنجی', '🟠'), ('قَهوه‌ای', '🟤')])),
    A('s03d', 'wahl', 'Was passt?', 'Lies den Satz und tippe das passende Wort an.', [
        W('رَنگِ بَرف … اَست.', 'سِفید', 'سیاه', 'قِرمِز'), W('رَنگِ آسِمان … اَست.', 'آبی', 'سَبز', 'زَرد'),
        W('پایتَختِ ایران … اَست.', 'تِهران', 'شیراز', 'کیل'), W('زَبانِ مَردُمِ ایران … اَست.', 'فارسی', 'آلمانی', 'ایرانی'),
        W('مَن اَهلِ آلمان هَستَم؛ مَن … هَستَم.', 'آلمانی', 'ایرانی', 'فارسی'), W('کیل یِک … در آلمان اَست.', 'شَهر', 'کِشوَر', 'زَبان'),
        W('اُتریش یِک … اَست.', 'کِشوَر', 'شَهر', 'رَنگ'), W('اِسمِ شُما … اَست؟', 'چی', 'کُجا', 'چِطور')]),
    A('s03e', 'bauen', 'Aus der Wortgruppe wird ein Satz', 'Lies die Wortgruppe (mit Ezāfe). Baue daraus einen Satz mit اَست – „… ist …“.', [
        U('کیفِ قِرمِز', ['کیف', 'قِرمِز', 'اَست'], ['کیفِ', 'هَستَم']),
        U('خانِه‌ی بُزُرگ', ['خانِه', 'بُزُرگ', 'اَست'], ['خانِه‌ی', 'هَستیم']),
        U('ماشینِ نو', ['ماشین', 'نو', 'اَست'], ['ماشینِ', 'هَستی']),
        U('اُتاقِ تاریک', ['اُتاق', 'تاریک', 'اَست'], ['اُتاقِ', 'هَستَند']),
        U('شَهرِ زیبا', ['شَهر', 'زیبا', 'اَست'], ['شَهرِ', 'هَستید'])]),
    A('s03f', 'salat', 'Hören: Satz bauen', 'Hör den Satz und tippe die Wörter in der richtigen Reihenfolge an.', salat('ez-ezafe.json', 6))]})
# ───────────────────────────── 4 · haben (L4)
S.append({'id': 's04', 'icon': '👨‍👩‍👧', 'titel': 'Haben – Familie & Zahlen', 'fa': 'داشتَن', 'lek': 'L4', 'thema': 'دارَم / نَدارَم, Familie, Zahlen 1–5, Zahl + Einzahl', 'aufgaben': [
    A('s04a', 'paare', 'Formen von داشتَن', 'Ordne zu.', [
        P(('مَن', 'دارَم'), ('تو', 'داری'), ('او', 'دارَد'), ('ما', 'داریم'), ('شُما', 'دارید'), ('آنها', 'دارَند')),
        P(('دارَم', 'نَدارَم'), ('داری', 'نَداری'), ('دارَد', 'نَدارَد'), ('داریم', 'نَداریم'), ('دارید', 'نَدارید'), ('دارَند', 'نَدارَند'))]),
    A('s04b', 'wahl', 'Was fehlt?', 'Lies den Satz und tippe das fehlende Wort an.', [
        W('مَن دو … دارَم.', 'بَرادَر', 'بَرادَرها', 'بَرادَران'), W('ما یِک ماشین … .', 'داریم', 'دارید', 'دارَند'),
        W('تو وَقت … ؟', 'داری', 'دارَم', 'دارَد'), W('او اِمروز پول … ؛ کیفَش خالی اَست.', 'نَدارَد', 'دارَد', 'نَدارَم'),
        W('آنها سِه … دارَند.', 'فَرزَند', 'فَرزَندها', 'فَرزَندان'), W('شُما سُوال … ؟', 'دارید', 'داریم', 'دارَد'),
        W('عَمو بَرادَرِ … اَست.', 'پِدَر', 'مادَر', 'خواهَر'), W('دایی بَرادَرِ … اَست.', 'مادَر', 'پِدَر', 'دُختَر'),
        W('خالِه خواهَرِ … اَست.', 'مادَر', 'پِدَر', 'بَرادَر'), W('عَمّه خواهَرِ … اَست.', 'پِدَر', 'مادَر', 'پِسَر'),
        W('پِدَرِ پِدَر، … اَست.', 'پِدَربُزُرگ', 'عَمو', 'دایی'), W('مادَرِ مادَر، … اَست.', 'مادَربُزُرگ', 'خالِه', 'عَمّه')]),
    A('s04c', 'hoerwahl', 'Zahlen hören', 'Hör die Zahl und tippe die passende Ziffer an.', [
        H('سِه', '۳', '۲', '۵'), H('پَنج', '۵', '۴', '۲'), H('یِک', '۱', '۴', '۳'), H('چَهار', '۴', '۵', '۳'), H('دو', '۲', '۳', '۱'),
        H('سِه کِتاب', '۳ 📕', '۲ 📕', '۴ 📕'), H('دو گوشی', '۲ 📱', '۱ 📱', '۵ 📱'), H('پَنج دوچَرخِه', '۵ 🚲', '۴ 🚲', '۳ 🚲')]),
    A('s04d', 'bildwahl', 'Was hast du?', 'Tippe das passende Wort zum Bild an.', bild([
        ('ماشین', '🚗'), ('دوچَرخِه', '🚲'), ('گوشی', '📱'), ('کامپیوتِر', '💻'), ('پول', '💶'), ('ساعَت', '⏰'),
        ('پِدَربُزُرگ', '👴'), ('مادَربُزُرگ', '👵'), ('خانِواده', '👨‍👩‍👧‍👦')])),
    A('s04e', 'salat', 'Hören: Satz bauen', 'Hör den Satz und tippe die Wörter in der richtigen Reihenfolge an.', salat('03-haben.json', 6))]})
# ───────────────────────────── 5 · mögen & را (L5)
S.append({'id': 's05', 'icon': '🍎', 'titel': 'Mögen – Obst, Gemüse & را', 'fa': 'دوست داشتَن', 'lek': 'L5', 'thema': 'دوست دارَم, اَصلاً, هَر دو, Obst, Gemüse, Getränke, را beim bestimmten Objekt', 'aufgaben': [
    A('s05a', 'paare', 'Formen von دوست داشتَن', 'Ordne zu.', [
        P(('مَن', 'دوست دارَم'), ('تو', 'دوست داری'), ('او', 'دوست دارَد'), ('ما', 'دوست داریم'), ('شُما', 'دوست دارید'), ('آنها', 'دوست دارَند'))]),
    A('s05b', 'bildwahl', 'Obst und Gemüse', 'Tippe das passende Wort zum Bild an.', bild([
        ('سیب‌زَمینی', '🥔'), ('پیاز', '🧅'), ('هَویج', '🥕'), ('خیار', '🥒'), ('گوجه‌فَرَنگی', '🍅'), ('پُرتِقال', '🍊'), ('موز', '🍌'),
        ('اَنگور', '🍇'), ('هِندِوانِه', '🍉'), ('توت‌فَرَنگی', '🍓'), ('بادِمجان', '🍆'), ('لیمو', '🍋')])),
    A('s05c', 'hoerwahl', 'Hören: Essen und Trinken', 'Hör das Wort und tippe das passende Bild an.', hoerbild([
        ('چای', '🍵'), ('قَهوِه', '☕'), ('شیر', '🥛'), ('بِرِنج', '🍚'), ('پَنیر', '🧀'), ('تُخم‌مُرغ', '🥚'), ('ماهی', '🐟'), ('کِیک', '🍰')])),
    A('s05d', 'sort', 'Obst oder Gemüse?', 'Ist das میوه oder سَبزی? Tippe die richtige Gruppe an.', [
        {'fa': x, 'k': k} for x, k in [('سیب', 0), ('خیار', 1), ('موز', 0), ('پیاز', 1), ('گیلاس', 0), ('هَویج', 1), ('اَنگور', 0),
                                     ('کاهو', 1), ('هُلو', 0), ('بادِمجان', 1), ('پُرتِقال', 0), ('سیب‌زَمینی', 1)]], kat=['میوه', 'سَبزی']),
    A('s05e', 'wahl', 'Was fehlt?', 'Lies den Satz und tippe das fehlende Wort an.', [
        W('مَن چای … .', 'دوست دارَم', 'دوست داری', 'دوست دارَند'), W('تو موز دوست … ؟', 'داری', 'دارَد', 'دارَم'),
        W('ما اَصلاً قَهوِه دوست … .', 'نَداریم', 'داریم', 'نَدارید'), W('مَن چای و قَهوِه، … را دوست دارَم.', 'هَر دو', 'اَصلاً', 'چه چیزی'),
        W('… دوست داری؟ – سیب.', 'چه چیزی', 'چه کَسی', 'کُجا'), W('سارا ماهی دوست نَدارَد، … گوشت دوست دارَد.', 'وَلی', 'هَم', 'را')]),
    A('s05f', 'wahl', 'Mit oder ohne را?', 'Welcher Satz ist richtig? Tippe ihn an.', [
        W('', 'مَن این کِتاب را دوست دارَم.', 'مَن این را کِتاب دوست دارَم.', 'مَن را این کِتاب دوست دارَم.'),
        W('', 'سارا این غَذا را دوست نَدارَد.', 'سارا را این غَذا دوست نَدارَد.', 'سارا این غَذا دوست را نَدارَد.'),
        W('', 'ما آن خانِه را دوست داریم.', 'ما آن را خانِه دوست داریم.', 'ما را آن خانِه دوست داریم.'),
        W('', 'آنها این رَنگ را دوست دارَند.', 'آنها را این رَنگ دوست دارَند.', 'آنها این را رَنگ دوست دارَند.'),
        W('', 'او این چای را دوست نَدارَد.', 'او این چای دوست را نَدارَد.', 'او را این چای دوست نَدارَد.')]),
    A('s05g', 'salat', 'Hören: Satz bauen', 'Hör den Satz und tippe die Wörter in der richtigen Reihenfolge an.', salat('04-moegen.json', 6))]})
# ───────────────────────────── 6 · Präteritum (L6)
S.append({'id': 's06', 'icon': '🕰️', 'titel': 'Gestern – das Präteritum', 'fa': 'گُذَشته‌ی ساده', 'lek': 'L6', 'thema': 'Vergangenheitsstamm + Endung, نَرَفتَم, بودَم / داشتَم, Zeitwörter, Orte mit به', 'aufgaben': [
    A('s06a', 'paare', 'Infinitiv → Vergangenheitsstamm', 'Ordne jedem Infinitiv seinen Vergangenheitsstamm zu.', [
        P(('رَفتَن', 'رَفت'), ('آمَدَن', 'آمَد'), ('خوردَن', 'خورد'), ('دیدَن', 'دید'), ('نوشیدَن', 'نوشید'), ('خواندَن', 'خواند')),
        P(('نِوِشتَن', 'نِوِشت'), ('پُختَن', 'پُخت'), ('گِرِفتَن', 'گِرِفت'), ('کَردَن', 'کَرد'), ('بودَن', 'بود'), ('داشتَن', 'داشت'))]),
    A('s06b', 'hoerwahl', 'Hören: Wer war das?', 'Hör die Verbform und tippe die passende Person an.', [
        H('خوابیدید', 'شُما', 'ما', 'آنها'), H('رَفتیم', 'ما', 'شُما', 'مَن'), H('آمَدی', 'تو', 'مَن', 'او'), H('خوردَند', 'آنها', 'او', 'ما'),
        H('دیدَم', 'مَن', 'تو', 'آنها'), H('نوشید', 'او', 'تو', 'شُما'), H('نِوِشتید', 'شُما', 'آنها', 'ما'), H('پُختَم', 'مَن', 'او', 'ما')]),
    A('s06c', 'wahl', 'Welche Form fehlt?', 'Lies den Satz und tippe die richtige Verbform an.', [
        W('دیروز مَن به دانِشگاه … .', 'رَفتَم', 'رَفتی', 'رَفتَند'), W('دیشَب ما فیلم … .', 'دیدیم', 'دیدید', 'دید'),
        W('تو صُبحانِه … ؟', 'خوردی', 'خوردَم', 'خوردیم'), W('او دیروز به خانِه … .', 'آمَد', 'آمَدَم', 'آمَدی'),
        W('شُما دیروز شام … ؟', 'پُختید', 'پُختیم', 'پُختَند'), W('آنها دیشَب نامِه … .', 'نِوِشتَند', 'نِوِشتیم', 'نِوِشت'),
        W('دیروز مَن خِیلی خَستِه … .', 'بودَم', 'هَستَم', 'بود'), W('دیروز ما کِلاس … .', 'داشتیم', 'داریم', 'داشتید'),
        W('مَن دیروز کار … ؛ در خانِه بودَم.', 'نَکَردَم', 'کَردَم', 'نَکَرد'), W('… به سینِما رَفتید؟ – بَله، دیروز رَفتیم.', 'شُما', 'ما', 'آنها'),
        W('دیروز او قَهوِه … ؛ چای نوشید.', 'نَنوشید', 'نوشید', 'نَنوشیدَم')]),
    A('s06d', 'bauen', 'Verneine den Satz', 'Lies den Satz und baue ihn verneint – in der Vergangenheit.', [
        U('دیروز مَن به پارک رَفتَم.', ['دیروز', 'مَن', 'به', 'پارک', 'نَرَفتَم'], ['رَفتَم', 'نَرَفت']),
        U('دیشَب او شام خورد.', ['دیشَب', 'او', 'شام', 'نَخورد'], ['نَخوردَم', 'خورد']),
        U('ما فیلم دیدیم.', ['ما', 'فیلم', 'نَدیدیم'], ['نَدیدید', 'دیدیم']),
        U('تو نامِه نِوِشتی.', ['تو', 'نامِه', 'نَنِوِشتی'], ['نَنِوِشتَم', 'نِوِشتی']),
        U('آنها به خانِه آمَدَند.', ['آنها', 'به', 'خانِه', 'نیامَدَند'], ['نَآمَدَند', 'آمَدَند'])]),
    A('s06e', 'salat', 'Hören: Satz bauen', 'Hör den Satz und tippe die Wörter in der richtigen Reihenfolge an.', salat('05-gestern.json', 6))]})
# ───────────────────────────── 7 · mein, dein & را (L7)
S.append({'id': 's07', 'icon': '📘', 'titel': 'Mein, dein & را', 'fa': 'ضَمیرِ مِلکی', 'lek': 'L7', 'thema': 'کِتابَم, کِتابَت …, خانِه‌اَم …, Objektzeichen را, Fragen mit چه کَسی را', 'aufgaben': [
    A('s07a', 'paare', 'Lang und kurz', 'Ordne die lange Form der kurzen Form zu.', [
        P(('کِتابِ مَن', 'کِتابَم'), ('کِتابِ تو', 'کِتابَت'), ('کِتابِ او', 'کِتابَش'), ('کِتابِ ما', 'کِتابِمان'), ('کِتابِ شُما', 'کِتابِتان'), ('کِتابِ آنها', 'کِتابِشان')),
        P(('خانِه‌ی مَن', 'خانِه‌اَم'), ('خانِه‌ی تو', 'خانِه‌اَت'), ('خانِه‌ی او', 'خانِه‌اَش'), ('خانِه‌ی ما', 'خانِه‌مان'), ('خانِه‌ی شُما', 'خانِه‌تان'), ('خانِه‌ی آنها', 'خانِه‌شان'))]),
    A('s07b', 'wahl', 'Kurze Form', 'Welche kurze Form passt?', [
        W('کیفِ تو = …', 'کیفَت', 'کیفَم', 'کیفِشان'), W('دوستِ ما = …', 'دوستِمان', 'دوستِتان', 'دوستَم'),
        W('ماشینِ او = …', 'ماشینَش', 'ماشینَت', 'ماشینِشان'), W('کِلیدِ مَن = …', 'کِلیدَم', 'کِلیدَش', 'کِلیدِمان'),
        W('خانِه‌ی شُما = …', 'خانِه‌تان', 'خانِه‌اَت', 'خانِه‌شان'), W('هِدیه‌ی آنها = …', 'هِدیه‌شان', 'هِدیه‌اَش', 'هِدیه‌مان'),
        W('پِدَرِ او = …', 'پِدَرَش', 'پِدَرَت', 'پِدَرِشان'), W('خانِه‌ی مَن = …', 'خانِه‌اَم', 'خانِه‌مان', 'خانِه‌اَت')]),
    A('s07c', 'wahl', 'را – ja oder nein?', 'Fehlt hier را? „—“ heißt: Es fehlt nichts.', [
        W('دیروز کِتابَت … پِیدا کَردَم.', 'را', '—'), W('مَن دیروز یِک کِتاب … خَریدَم.', '—', 'را'),
        W('او هَمسایه‌اَش … دید.', 'را', '—'), W('ما یِک هِدیه … خَریدیم.', '—', 'را'),
        W('سارا آن عَکس … فِرِستاد.', 'را', '—'), W('تو این فیلم … دیدی؟', 'را', '—')], fest=True),
    A('s07d', 'wahl', 'Welcher Satz ist richtig?', 'Tippe den richtigen Satz an.', [
        W('', 'دیروز خواهَرَت را دیدَم.', 'دیروز را خواهَرَت دیدَم.', 'دیروز خواهَرَت دیدَم را.'),
        W('', 'او کِلیدَش را گُم کَرد.', 'او را کِلیدَش گُم کَرد.', 'او کِلیدَش گُم را کَرد.'),
        W('', 'ما پَیامِ تو را خواندیم.', 'ما را پَیامِ تو خواندیم.', 'ما پَیامِ را تو خواندیم.'),
        W('چه کَسی را دیدی؟', 'هَمسایه‌مان را دیدَم.', 'به بازار رَفتَم.', 'دیروز دیدی.'),
        W('چه چیزی خَریدی؟', 'یِک لِباس خَریدَم.', 'با مادَرَم رَفتَم.', 'در مَغازه بود.')]),
    A('s07e', 'salat', 'Hören: Satz bauen', 'Hör den Satz und tippe die Wörter in der richtigen Reihenfolge an.', salat('06-wen.json', 6))]})
# ───────────────────────────── 8 · Plural (L8)
S.append({'id': 's08', 'icon': '🎉', 'titel': 'Die Feier – Plural', 'fa': 'جَمع', 'lek': 'L8', 'thema': 'ـها und ـان, Zahl + Einzahl, Zahlen 11–100, Alter, هَمه / هیچ‌کَس', 'aufgaben': [
    A('s08a', 'paare', 'Einzahl → Mehrzahl', 'Ordne jedem Wort seine Mehrzahl zu.', [
        P(('کِتاب', 'کِتاب‌ها'), ('کیف', 'کیف‌ها'), ('خانِه', 'خانِه‌ها'), ('گُل', 'گُل‌ها'), ('عَکس', 'عَکس‌ها'), ('شَمع', 'شَمع‌ها')),
        P(('مَرد', 'مَردان'), ('زَن', 'زَنان'), ('دوست', 'دوستان'), ('مِهمان', 'مِهمانان'), ('دانِشجو', 'دانِشجویان'), ('دُختَر', 'دُختَران'))]),
    A('s08b', 'hoerwahl', 'Zahlen hören', 'Hör die Zahl und tippe die passende Ziffer an.', [
        H('بیست و پَنج', '۲۵', '۵۲', '۱۵'), H('چِهِل', '۴۰', '۱۴', '۴'), H('سیزدَه', '۱۳', '۳۰', '۳'), H('شَصت', '۶۰', '۷۰', '۱۶'),
        H('هِفدَه', '۱۷', '۷۰', '۱۸'), H('نَوَد و نُه', '۹۹', '۹۰', '۱۹'), H('هَشتاد و سِه', '۸۳', '۳۸', '۸۰'), H('پانزدَه', '۱۵', '۵۰', '۵')]),
    A('s08c', 'wahl', 'Was fehlt?', 'Lies den Satz und tippe das fehlende Wort an.', [
        W('در جَشن، بیست … بودَند.', 'مِهمان', 'مِهمان‌ها', 'مِهمانان'), W('مَن سِه … دارَم.', 'کِتاب', 'کِتاب‌ها', 'کِتابان'),
        W('مِهمانان دیروز … .', 'آمَدَند', 'آمَد', 'آمَدیم'), W('هَمه‌ی دوستانَم به جَشن … .', 'آمَدَند', 'آمَد', 'آمَدَم'),
        W('او بیست و پَنج … دارَد.', 'سال', 'سال‌ها', 'سالان'), W('… آمَدَند؛ کِلاس پُر بود.', 'هَمه', 'هیچ‌کَس', 'کَسی'),
        W('هیچ‌کَس به جَشن … .', 'نیامَد', 'آمَد', 'آمَدَند'), W('شُما چَند … هَستید؟ – ما پَنج نَفَر هَستیم.', 'نَفَر', 'نَفَرها', 'نَفَران')]),
    A('s08d', 'salat', 'Hören: Satz bauen', 'Hör den Satz und tippe die Wörter in der richtigen Reihenfolge an.', salat('07-plural.json', 6))]})
# ───────────────────────────── 9 · Präsens (L9)
S.append({'id': 's09', 'icon': '📅', 'titel': 'Jeden Tag – das Präsens', 'fa': 'حالِ ساده', 'lek': 'L9', 'thema': 'می‌ + Präsensstamm + Endung, نِمی‌…, Uhrzeit, Wochentage, wie oft?', 'aufgaben': [
    A('s09a', 'paare', 'Infinitiv → Präsensstamm', 'Ordne jedem Infinitiv seinen Präsensstamm zu.', [
        P(('خوردَن', 'خور'), ('نوشیدَن', 'نوش'), ('رَفتَن', 'رَو'), ('آمَدَن', 'آ'), ('خوابیدَن', 'خواب'), ('دیدَن', 'بین')),
        P(('پُختَن', 'پَز'), ('خَریدَن', 'خَر'), ('خواندَن', 'خوان'), ('گُفتَن', 'گو'), ('نِوِشتَن', 'نِویس'), ('نِشَستَن', 'نِشین'))]),
    A('s09b', 'paare', 'Formen von رَفتَن', 'Ordne zu.', [
        P(('مَن', 'می‌رَوَم'), ('تو', 'می‌رَوی'), ('او', 'می‌رَوَد'), ('ما', 'می‌رَویم'), ('شُما', 'می‌رَوید'), ('آنها', 'می‌رَوَند'))]),
    A('s09c', 'wahl', 'Welche Form fehlt?', 'Lies den Satz und tippe die richtige Verbform an.', [
        W('ما هَر روز قَهوِه … .', 'می‌نوشیم', 'می‌نوشید', 'نوشیدیم'), W('او هَر شَب ساعَتِ یازدَه … .', 'می‌خوابَد', 'می‌خوابَم', 'خوابید'),
        W('تو کُجا کار … ؟', 'می‌کُنی', 'می‌کُنَد', 'کَردی'), W('آنها مَعمولاً با مِترو به شِرکَت … .', 'می‌رَوَند', 'می‌رَوَد', 'رَفتَند'),
        W('مَن هیچ‌وَقت صُبحانِه … .', 'نِمی‌خورَم', 'می‌خورَم', 'نِمی‌خوری'), W('شُما فارسی صُحبَت … ؟', 'می‌کُنید', 'می‌کُنیم', 'می‌کُنَند'),
        W('مَن هَر صُبح دوش … .', 'می‌گیرَم', 'می‌گیری', 'گِرِفتَم'), W('دیروز قَهوِه نوشیدَم، اِمروز چای … .', 'می‌نوشَم', 'نوشیدَم', 'می‌نوشَد'),
        W('بَچّه‌ها در پارک فوتبال … .', 'بازی می‌کُنَند', 'بازی می‌کُنَد', 'بازی کَردَم'), W('سارا هَفته‌ای دو بار وَرزِش … .', 'می‌کُنَد', 'می‌کُنَند', 'می‌کُنی'),
        W('کِلاس ساعَتِ نُه … .', 'شُروع می‌شَوَد', 'شُروع می‌شَوَم', 'شُروع شُدیم'), W('… در خانِه نیست؛ هَمه در دانِشگاه هَستَند.', 'هیچ‌کَس', 'هَمه', 'بَعضی‌ها')]),
    A('s09d', 'hoerwahl', 'Wie spät ist es?', 'Hör die Uhrzeit und tippe sie an.', [
        H('ساعَت هَفت و نیم اَست.', '۷:۳۰', '۷:۱۵', '۶:۳۰'), H('ساعَت دَه و رُبع اَست.', '۱۰:۱۵', '۱۰:۴۵', '۹:۱۵'),
        H('ساعَت یِک رُبع به هَشت اَست.', '۷:۴۵', '۸:۱۵', '۸:۴۵'), H('ساعَت دو اَست.', '۲:۰۰', '۱۲:۰۰', '۲:۳۰'),
        H('ساعَت یازدَه و نیم اَست.', '۱۱:۳۰', '۱۲:۳۰', '۱۱:۱۵'), H('ساعَت یِک رُبع به دَه اَست.', '۹:۴۵', '۱۰:۱۵', '۱۰:۴۵')]),
    A('s09e', 'bauen', 'Verneine den Satz', 'Lies den Satz und baue ihn verneint – mit نِمی‌', [
        U('مَن هَر روز قَهوِه می‌نوشَم.', ['مَن', 'هَر', 'روز', 'قَهوِه', 'نِمی‌نوشَم'], ['نِمی‌نوشَد', 'نَنوشیدَم']),
        U('او صُبح‌ها وَرزِش می‌کُنَد.', ['او', 'صُبح‌ها', 'وَرزِش', 'نِمی‌کُنَد'], ['نِمی‌کُنَم', 'نَکَرد']),
        U('ما با اُتوبوس می‌رَویم.', ['ما', 'با', 'اُتوبوس', 'نِمی‌رَویم'], ['نَرَفتیم', 'نِمی‌رَوید']),
        U('آنها فارسی صُحبَت می‌کُنَند.', ['آنها', 'فارسی', 'صُحبَت', 'نِمی‌کُنَند'], ['نِمی‌کُنَد', 'می‌کُنَند']),
        U('تو شَب‌ها زود می‌خوابی.', ['تو', 'شَب‌ها', 'زود', 'نِمی‌خوابی'], ['نِمی‌خوابَم', 'نَخوابیدی'])]),
    A('s09f', 'salat', 'Hören: Satz bauen', 'Hör den Satz und tippe die Wörter in der richtigen Reihenfolge an.', salat('08-alltag.json', 6))]})
# ───────────────────────────── 10 · Fragen (L10)
S.append({'id': 's10', 'icon': '❓', 'titel': 'Wo? Wann? Warum? – Fragen', 'fa': 'جُمله‌ی پُرسِشی', 'lek': 'L10', 'thema': 'Fragewörter, آیا, مَگَر … ؟ – چِرا, Antworten mit چون, کَسی / چیزی / جایی', 'aufgaben': [
    A('s10a', 'wahl', 'Welche Antwort passt?', 'Lies die Frage und tippe die passende Antwort an.', [
        W('کُجا زِندِگی می‌کُنی؟', 'در کیل زِندِگی می‌کُنَم.', 'ساعَتِ هَفت.', 'با اُتوبوس.'),
        W('کِی به خانِه بَرمی‌گَردی؟', 'ساعَتِ شِش بَرمی‌گَردَم.', 'در کیل.', 'چون خَستِه‌اَم.'),
        W('چِرا قَهوِه نِمی‌نوشی؟', 'چون قَهوِه دوست نَدارَم.', 'با شیر.', 'در کافه.'),
        W('با چه به دانِشگاه می‌رَوی؟', 'با دوچَرخِه.', 'ساعَتِ هَشت.', 'چون نَزدیک اَست.'),
        W('چَند سال داری؟', 'بیست و دو سال دارَم.', 'دو بَرادَر دارَم.', 'ساعَتِ دو.'),
        W('قیمَتِ این کیف چِقَدر اَست؟', 'پَنجاه یورو.', 'سِه کیف.', 'قِرمِز اَست.'),
        W('کُدام اُتاق مالِ توست؟', 'اُتاقِ کوچَک مالِ مَن اَست.', 'مَن در اُتاق هَستَم.', 'سِه اُتاق دارَد.'),
        W('اَهلِ کُجا هَستید؟', 'اَهلِ اُتریش هَستَم.', 'خوبَم، مَمنون.', 'دانِشجو هَستَم.'),
        W('مَگَر تو فارسی نِمی‌خوانی؟', 'چِرا، می‌خوانَم.', 'نَه، می‌خوانَم.', 'آیا می‌خوانَم.'),
        W('چه کَسی اینجا زِندِگی می‌کُنَد؟', 'خانُمِ رِضایی اینجا زِندِگی می‌کُنَد.', 'اینجا ساکِت اَست.', 'ساعَتِ هَفت.')]),
    A('s10b', 'wahl', 'Welches Fragewort fehlt?', 'Lies Frage und Antwort. Tippe das fehlende Fragewort an.', [
        W('… زِندِگی می‌کُنی؟ – در هامبورگ.', 'کُجا', 'کِی', 'چِرا'), W('… آمَدی؟ – دیروز آمَدَم.', 'کِی', 'کُجا', 'چه کَسی'),
        W('… دیر آمَدی؟ – چون اُتوبوس دیر آمَد.', 'چِرا', 'کِی', 'چِطور'), W('… به کِلاس می‌آیی؟ – با مِترو.', 'با چه', 'کُجا', 'چه کَسی'),
        W('حالِ شُما … اَست؟ – خوبَم، مَمنون.', 'چِطور', 'چَند', 'کُدام'), W('… را دیدی؟ – سارا را دیدَم.', 'چه کَسی', 'کُجا', 'چِرا'),
        W('… کِتاب را می‌خواهی؟ – کِتابِ قِرمِز را.', 'کُدام', 'چِرا', 'کِی'), W('قیمَتِ این کیف … اَست؟ – بیست یورو.', 'چِقَدر', 'کُدام', 'چه کَسی'),
        W('… در خانِه نیست؟ – نَه، هیچ‌کَس نیست.', 'کَسی', 'چیزی', 'جایی'), W('فَردا … می‌رَوی؟ – نَه، هیچ‌جا نِمی‌رَوَم.', 'جایی', 'کَسی', 'چیزی')]),
    A('s10c', 'bauen', 'Frage zur Antwort', 'Lies die Antwort. Baue die passende Frage (an „du“).', [
        U('مَن در کیل زِندِگی می‌کُنَم.', ['کُجا', 'زِندِگی', 'می‌کُنی'], ['کِی', 'می‌کُنَم']),
        U('ساعَتِ هَفت بیدار می‌شَوَم.', ['کِی', 'بیدار', 'می‌شَوی'], ['کُجا', 'می‌شَوَم']),
        U('با اُتوبوس به شِرکَت می‌رَوَم.', ['با', 'چه', 'به', 'شِرکَت', 'می‌رَوی'], ['کِی', 'می‌رَوَم']),
        U('چون خَستِه‌اَم، نِمی‌آیَم.', ['چِرا', 'نِمی‌آیی'], ['کُجا', 'نِمی‌آیَم']),
        U('سارا را دیدَم.', ['چه', 'کَسی', 'را', 'دیدی'], ['کُجا', 'دیدَم'])]),
    A('s10d', 'salat', 'Hören: Satz bauen', 'Hör den Satz und tippe die Wörter in der richtigen Reihenfolge an.', salat('09-fragen.json', 6))]})
# ───────────────────────────── 11 · Lesen & Hören
TEXT_A = ['سارا دانِشجو اَست و در کیل زِندِگی می‌کُنَد.', 'او یِک آپارتِمانِ کوچَک دارَد. آپارتِمانَش دو اُتاق و یِک بالکُن دارَد.',
          'سارا هَر روز ساعَتِ هَفت بیدار می‌شَوَد و صُبحانِه می‌خورَد.', 'او نان و پَنیر و چای دوست دارَد، وَلی قَهوِه نِمی‌نوشَد.',
          'بَعد با دوچَرخِه به دانِشگاه می‌رَوَد؛ دانِشگاه نَزدیک اَست.', 'دیروز سارا کِلاس نَداشت. او با دوستَش مینا به بازار رَفت.',
          'آنها میوه و یِک هِدیه خَریدَند، چون تَوَلُّدِ مادَرِ مینا بود.', 'شَب سارا خِیلی خَستِه بود و زود خوابید.']
TEXT_B = ['سَلام! اِسمِ مَن رِضا اَست. مَن اَهلِ شیراز هَستَم، وَلی در هامبورگ زِندِگی می‌کُنَم.', 'مَن مُهَندِس هَستَم و در یِک شِرکَتِ بُزُرگ کار می‌کُنَم.',
          'هَمسَرَم پَرَستار اَست. ما دو فَرزَند داریم: یِک پِسَر و یِک دُختَر.', 'دیروز تَوَلُّدِ دُختَرَم بود. او حالا شِش سال دارَد.',
          'بیست مِهمان به خانِه‌ی ما آمَدَند. هَمه با هَم آواز خواندَند و رَقصیدَند.', 'ما کِیک و شیرینی و میوه داشتیم. دُختَرَم هِدیه‌هایَش را باز کَرد و خِیلی خوشحال شُد.',
          'مَن هَر روز ساعَتِ پَنج به خانِه بَرمی‌گَردَم. شَب‌ها با بَچّه‌ها بازی می‌کُنَم.']
RF = ['دُرُست', 'نادُرُست']
S.append({'id': 's11', 'icon': '📖', 'titel': 'Lesen & Hören', 'fa': 'خواندَن و شِنیدَن', 'lek': 'L1–L10', 'thema': 'Zwei Texte mit allem aus L1–L10: einmal lesen, einmal nur hören', 'aufgaben': [
    A('s11a', 'text', 'Lesen: Ein Tag von Sara', 'Lies den Text (🔊 = vorlesen lassen). Beantworte dann die Fragen. Der Text bleibt sichtbar.', [
        W('سارا کُجا زِندِگی می‌کُنَد؟', 'در کیل', 'در تِهران', 'در بِرلین'), W('آپارتِمانِ سارا چَند اُتاق دارَد؟', 'دو اُتاق', 'سِه اُتاق', 'یِک اُتاق'),
        W('سارا صُبح‌ها قَهوِه می‌نوشَد.', *RF[::-1]), W('سارا با چه به دانِشگاه می‌رَوَد؟', 'با دوچَرخِه', 'با اُتوبوس', 'با ماشین'),
        W('مینا دوستِ سارا اَست.', *RF), W('دیروز سارا کِلاس داشت.', *RF[::-1]),
        W('سارا و مینا چه خَریدَند؟', 'میوه و یِک هِدیه', 'نان و پَنیر', 'یِک کیف'), W('چِرا آنها هِدیه خَریدَند؟', 'چون تَوَلُّدِ مادَرِ مینا بود.', 'چون سارا هِدیه دوست دارَد.', 'چون بازار اَرزان بود.'),
        W('دیروز سارا با مینا به بازار رَفت.', *RF), W('سارا دیشَب زود خوابید.', *RF)], text=TEXT_A, fest_rf=True),
    A('s11b', 'text', 'Hören: Reza erzählt', 'Hör den Text – so oft du willst (▶ alles oder Satz für Satz). Der Text erscheint erst am Ende.', [
        W('رِضا اَهلِ کُجا اَست؟', 'شیراز', 'هامبورگ', 'تِهران'), W('رِضا مُهَندِس اَست.', *RF),
        W('هَمسَرِ رِضا پِزِشک اَست.', *RF[::-1]), W('رِضا چَند فَرزَند دارَد؟', 'دو', 'سِه', 'یِک'),
        W('دُختَرِ رِضا چَند سال دارَد؟', 'شِش سال', 'هَفت سال', 'دو سال'), W('چَند مِهمان آمَدَند؟', 'بیست', 'دَوازدَه', 'پَنج'),
        W('دُختَرِ رِضا هِدیه‌هایَش را باز کَرد.', *RF), W('هَمه با هَم آواز خواندَند.', *RF),
        W('رِضا کِی به خانِه بَرمی‌گَردَد؟', 'ساعَتِ پَنج', 'ساعَتِ هَفت', 'ساعَتِ شِش')], text=TEXT_B, hoeren=True, fest_rf=True),
    A('s11c', 'salat', 'Hören: Sätze aus dem Text', 'Hör den Satz und tippe die Wörter in der richtigen Reihenfolge an.', [
        {'fa': 'مَن مُهَندِس هَستَم.', 'teile': ['مَن', 'مُهَندِس', 'هَستَم'], 'extra': ['هَستی', 'پَرَستار']},
        {'fa': 'او حالا شِش سال دارَد.', 'teile': ['او', 'حالا', 'شِش', 'سال', 'دارَد'], 'extra': ['سال‌ها', 'دارَم']},
        {'fa': 'سارا هَر روز صُبحانِه می‌خورَد.', 'teile': ['سارا', 'هَر', 'روز', 'صُبحانِه', 'می‌خورَد'], 'extra': ['خورد', 'می‌خورَند']},
        {'fa': 'او با دوستَش به بازار رَفت.', 'teile': ['او', 'با', 'دوستَش', 'به', 'بازار', 'رَفت'], 'extra': ['دوستَم', 'می‌رَوَد']},
        {'fa': 'شَب‌ها با بَچّه‌ها بازی می‌کُنَم.', 'teile': ['شَب‌ها', 'با', 'بَچّه‌ها', 'بازی', 'می‌کُنَم'], 'extra': ['بَچّه', 'کَردَم']}])]})
# ───────────────────────────── 12 · Abschluss-Check
S.append({'id': 's12', 'icon': '🏁', 'titel': 'Abschluss-Check', 'fa': 'آزمونِ پایانی', 'lek': 'L1–L10', 'thema': 'Ein gemischter Check zum Schluss – zeigt dir (und deiner Lehrkraft), was schon sitzt', 'check': True, 'aufgaben': [
    A('s12a', 'hoerwahl', 'Hören: Welches Wort?', 'Hör genau zu und tippe das Wort an.', [
        H('دوستان', 'دوستان', 'دوستَم', 'دوست'), H('نَرَفتیم', 'نَرَفتیم', 'رَفتیم', 'نِمی‌رَویم'), H('کِتابَش', 'کِتابَش', 'کِتابَت', 'کِتاب‌ها'),
        H('می‌خوانَند', 'می‌خوانَند', 'خواندَند', 'می‌خوانَد'), H('خانِه‌ی بُزُرگ', 'خانِه‌ی بُزُرگ', 'خانِه بُزُرگ اَست', 'خانِه‌های بُزُرگ')]),
    A('s12b', 'wahl', 'Grammatik gemischt', 'Lies den Satz und tippe das fehlende Wort an.', [
        W('دیروز ما به پارک … .', 'رَفتیم', 'می‌رَویم', 'رَفتَند'), W('مَن هَر روز فارسی … .', 'می‌خوانَم', 'خواندَم', 'می‌خوانَند'),
        W('خواهَرِ مَن = …', 'خواهَرَم', 'خواهَرَت', 'خواهَرِمان'), W('سِه … در کِلاس هَستَند.', 'دانِشجو', 'دانِشجویان', 'دانِشجوها'),
        W('تو چای دوست … ؟', 'داری', 'دارَند', 'داریم'), W('او دیروز به شِرکَت … ؛ بیمار بود.', 'نَرَفت', 'نِمی‌رَوَد', 'رَفت'),
        W('… دیروز به جَشن آمَد؟ – مینا و رِضا.', 'چه کَسی', 'کُجا', 'کِی'), W('مَن کِلیدَم … پِیدا نِمی‌کُنَم.', 'را', 'به', 'با'),
        W('هیچ‌کَس در خانِه … .', 'نیست', 'اَست', 'هَستَند'), W('شُما دیروز کُجا … ؟', 'بودید', 'هَستید', 'بودَند'),
        W('اُتوبوس هَر روز ساعَتِ هَشت … .', 'می‌آیَد', 'می‌آیَند', 'آمَدَم'), W('مَگَر شُما خَستِه نیستید؟ – … ، خَستِه هَستیم.', 'چِرا', 'نَه', 'آیا')]),
    A('s12c', 'bauen', 'Verneinen', 'Lies den Satz und baue ihn verneint.', [
        U('دیروز او به کِلاس آمَد.', ['دیروز', 'او', 'به', 'کِلاس', 'نیامَد'], ['نَآمَد', 'نِمی‌آیَد']),
        U('ما شَب‌ها فیلم تَماشا می‌کُنیم.', ['ما', 'شَب‌ها', 'فیلم', 'تَماشا', 'نِمی‌کُنیم'], ['نَکَردیم', 'نِمی‌کُنید']),
        U('مَن یِک بَرادَر دارَم.', ['مَن', 'بَرادَر', 'نَدارَم'], ['نیستَم', 'یِک'])]),
    A('s12d', 'salat', 'Hören: Satz bauen', 'Hör den Satz und tippe die Wörter in der richtigen Reihenfolge an.', salat('09-fragen.json', 3) + salat('08-alltag.json', 2))]})
# „Ich habe einen Bruder“ verneint: مَن بَرادَر نَدارَم (ohne یِک) → یِک ist bewusst Ablenker.

# ───────────────────────────── Übersetzen (in jedem Schritt 2–10, ans Ende angehängt → Zufall der übrigen Aufgaben bleibt gleich)
# Persisch: P: = Subjektpronomen (darf fehlen), S: = Subjekt, Z: = Zeitangabe. Subjekt und Zeitangabe dürfen die Plätze tauschen.
PRON = {'مَن', 'تو', 'او', 'ما', 'شُما', 'آنها'}
ZEIT = {'دیروز', 'اِمروز', 'فَردا', 'دیشَب', 'اِمشَب', 'هَر', 'روز', 'شَب', 'صُبح‌ها', 'شَب‌ها', 'جُمعه‌ها', 'ساعَتِ', 'هَشت', 'هَفت', 'نُه', 'دَه', 'مَعمولاً', 'هَمیشه', 'عَصر', 'صُبح'}
def varianten(toks, rollen):
    """toks: Wörter, rollen: 'P'/'S'/'Z'/'' je Wort → alle richtigen Reihenfolgen"""
    out = [toks]
    si = [i for i, r in enumerate(rollen) if r in 'PS' and r]; zi = [i for i, r in enumerate(rollen) if r == 'Z']
    if si and zi and (max(si) + 1 == min(zi) or max(zi) + 1 == min(si)):
        a, b = sorted([si, zi], key=min); s0, e1 = min(a), max(b) + 1
        out.append(toks[:s0] + [toks[i] for i in b] + [toks[i] for i in a] + toks[e1:])
    if any(r == 'P' for r in rollen):
        out += [[w for w, r in zip(v, rollen if v is toks else [rollen[toks.index(x)] if x in toks else '' for x in v]) if r != 'P'] for v in list(out)]
    uniq = []
    for v in out:
        if v not in uniq: uniq.append(v)
    return uniq
def auto_rollen(teile):
    r = ['P' if w in PRON else ('Z' if w in ZEIT else '') for w in teile]
    # Pronomen nur am Anfang (vor/nach Zeitangabe) als weglassbares Subjekt werten
    return [x if not (x == 'P' and i > 2) else '' for i, x in enumerate(r)]
def DF(de, fa, extra):
    toks, rollen = [], []
    for w in fa.split():
        if ':' in w and w[0] in 'PSZ' and w[1] == ':': rollen.append(w[0]); toks.append(w[2:])
        else: rollen.append(''); toks.append(w)
    return {'dir': 'de2fa', 'de': de, 'teile': toks, 'extra': extra, 'ok': varianten(toks, rollen), 'loesung': ' '.join(toks) + ('؟' if de.endswith('?') else '.')}
def FD(fa, ok, extra):
    teile = ok[0].split(); alle = sorted({w for o in ok for w in o.split()} - set(teile))
    return {'dir': 'fa2de', 'fa': fa, 'teile': teile + alle, 'extra': extra, 'ok': [o.lower().split() for o in ok]}
UEB = {
 's02': [DF('Ich bin Studentin.', 'P:مَن دانِشجو هَستَم', ['هَستی', 'اَست']), DF('Er ist nicht müde.', 'P:او خَستِه نیست', ['نیستَم', 'اَست']),
         DF('Seid ihr hungrig?', 'P:شُما گُرُسنِه هَستید', ['هَستیم', 'تِشنِه']), DF('Wir sind Lehrer.', 'P:ما مُعَلِّم هَستیم', ['هَستَند', 'دانِشجو']),
         FD('آنها پُلیس هَستَند.', ['Sie sind Polizisten'], ['ist', 'Polizist']), FD('تو خوشحال نیستی؟', ['Bist du nicht froh'], ['bin', 'traurig'])],
 's03': [DF('Das große Haus ist alt.', 'خانِه‌ی بُزُرگ کُهنِه اَست', ['خانِه', 'نو']), DF('Mein Buch ist rot.', 'کِتابِ مَن قِرمِز اَست', ['کِتاب', 'آبی']),
         DF('Woher kommst du?', 'P:تو اَهلِ کُجا هَستی', ['کِی', 'هَستَم']), DF('Die Stadt ist schön und sauber.', 'شَهر زیبا و تَمیز اَست', ['شَهرِ', 'کَثیف']),
         FD('ماشینِ نو گِران اَست.', ['Das neue Auto ist teuer'], ['billig', 'alte']), FD('اِسمِ مَن سارا اَست.', ['Mein Name ist Sara'], ['Dein'])],
 's04': [DF('Ich habe zwei Brüder.', 'P:مَن دو بَرادَر دارَم', ['بَرادَرها', 'داری']), DF('Hast du heute Zeit?', 'P:تو Z:اِمروز وَقت داری', ['دارَم', 'پول']),
         DF('Wir haben kein Auto.', 'P:ما ماشین نَداریم', ['داریم', 'یِک']), DF('Mein Vater hat ein Fahrrad.', 'S:پِدَرِ S:مَن یِک دوچَرخِه دارَد', ['دارَم', 'پِدَر']),
         FD('او سِه فَرزَند دارَد.', ['Er hat drei Kinder', 'Sie hat drei Kinder'], ['Kind', 'habe']), FD('خواهَرِ تو کامپیوتِر دارَد؟', ['Hat deine Schwester einen Computer'], ['dein', 'hast'])],
 's05': [DF('Ich mag Äpfel.', 'P:مَن سیب دوست دارَم', ['را', 'داری']), DF('Sie (Plural) mögen keinen Kaffee.', 'P:آنها قَهوِه دوست نَدارَند', ['دارَند', 'را']),
         DF('Ich mag diesen Tee.', 'P:مَن این چای را دوست دارَم', ['آن', 'داری']), DF('Magst du Bananen?', 'P:تو موز دوست داری', ['دارَم', 'را']),
         FD('ما اَصلاً ماهی دوست نَداریم.', ['Wir mögen gar keinen Fisch'], ['kein', 'mag']), FD('او این غَذا را دوست دارَد.', ['Er mag dieses Essen', 'Sie mag dieses Essen'], ['magst'])],
 's06': [DF('Gestern bin ich ins Kino gegangen.', 'Z:دیروز P:مَن به سینِما رَفتَم', ['رَفتی', 'در']), DF('Gestern Abend haben wir Abendessen gekocht.', 'Z:دیشَب P:ما شام پُختیم', ['پُختید', 'ناهار']),
         DF('Ich hatte gestern keinen Unterricht.', 'P:مَن Z:دیروز کِلاس نَداشتَم', ['نَدارَم', 'داشتَم']), DF('Hast du gefrühstückt?', 'P:تو صُبحانِه خوردی', ['خوردَم', 'نَخوردی']),
         FD('دیروز به دانِشگاه نَرَفتَم.', ['Gestern bin ich nicht zur Uni gegangen', 'Ich bin gestern nicht zur Uni gegangen'], ['habe', 'nach']),
         FD('آنها دیروز به خانِه آمَدَند.', ['Sie sind gestern nach Hause gekommen', 'Gestern sind sie nach Hause gekommen'], ['ist', 'gegangen'])],
 's07': [DF('Ich habe deine Schwester gesehen.', 'P:مَن خواهَرَت را دیدَم', ['خواهَرَم', 'دیدی']), DF('Er hat seinen Schlüssel verloren.', 'P:او کِلیدَش را گُم کَرد', ['کِلیدَم', 'کَردَم']),
         DF('Unser Haus ist klein.', 'خانِه‌مان کوچَک اَست', ['خانِه‌اَم', 'بُزُرگ']), DF('Wen hast du gesehen?', 'P:تو چه کَسی را دیدی', ['کُجا', 'دیدَم']),
         FD('پِدَرَت پِزِشک اَست؟', ['Ist dein Vater Arzt'], ['mein', 'Mutter']), FD('کِتابَم را پِیدا کَردَم.', ['Ich habe mein Buch gefunden'], ['dein', 'gekauft'])],
 's08': [DF('Die Gäste sind gekommen.', 'S:مِهمانان آمَدَند', ['مِهمان', 'آمَد']), DF('Ich habe drei Bücher.', 'P:مَن سِه کِتاب دارَم', ['کِتاب‌ها', 'دارَند']),
         DF('Alle Freunde waren froh.', 'هَمه‌ی دوستان خوشحال بودَند', ['دوست', 'بود']), DF('Niemand ist gekommen.', 'هیچ‌کَس نیامَد', ['آمَد', 'کَسی']),
         FD('او بیست و پَنج سال دارَد.', ['Er ist fünfundzwanzig Jahre alt', 'Sie ist fünfundzwanzig Jahre alt'], ['hat']), FD('گُل‌ها روی میز هَستَند.', ['Die Blumen sind auf dem Tisch'], ['Blume', 'ist'])],
 's09': [DF('Ich trinke jeden Tag Tee.', 'P:مَن Z:هَر Z:روز چای می‌نوشَم', ['نوشیدَم', 'می‌نوشی']), DF('Wir gehen um acht Uhr zur Uni.', 'P:ما Z:ساعَتِ Z:هَشت به دانِشگاه می‌رَویم', ['رَفتیم', 'می‌رَوَند']),
         DF('Er isst nie Fleisch.', 'P:او هیچ‌وَقت گوشت نِمی‌خورَد', ['می‌خورَد', 'نِمی‌خورَم']), DF('Wo arbeitest du?', 'P:تو کُجا کار می‌کُنی', ['کِی', 'می‌کُنَم']),
         FD('کِلاس ساعَتِ نُه شُروع می‌شَوَد.', ['Der Unterricht beginnt um neun Uhr', 'Um neun Uhr beginnt der Unterricht'], ['zehn']),
         FD('ما جُمعه‌ها کار نِمی‌کُنیم.', ['Wir arbeiten freitags nicht', 'Freitags arbeiten wir nicht'], ['arbeitet'])],
 's10': [DF('Wann kommst du nach Hause zurück?', 'P:تو کِی به خانِه بَرمی‌گَردی', ['کُجا', 'بَرمی‌گَردَم']), DF('Warum bist du müde?', 'چِرا خَستِه هَستی', ['کِی', 'هَستَم']),
         DF('Wie viel kostet dieses Buch?', 'قیمَتِ این کِتاب چِقَدر اَست', ['چَند', 'کُدام']), DF('Welches Zimmer gehört dir?', 'کُدام اُتاق مالِ توست', ['چه', 'اَست']),
         FD('کُجا زِندِگی می‌کُنید؟', ['Wo wohnen Sie', 'Wo wohnt ihr'], ['wann']), FD('چِرا دیر آمَدی؟', ['Warum bist du spät gekommen'], ['hast', 'wann'])]}
for s_ in S:
    if s_['id'] in UEB:
        s_['aufgaben'].append(A(s_['id'] + 'u', 'uebersetzen', 'Übersetzen', 'Übersetze den Satz: Deutsch → Persisch oder Persisch → Deutsch. Tippe die Wörter in der richtigen Reihenfolge an – es gibt Wörter zu viel. Persisch: Subjekt und Zeitangabe dürfen die Plätze tauschen, das Subjekt darf oft auch wegfallen.', UEB[s_['id']]))
# Umbau-Aufgaben: dieselben Freiheiten (Subjekt ↔ Zeitangabe, Subjektpronomen weglassen)
for s_ in S:
    for a_ in s_['aufgaben']:
        if a_['typ'] == 'bauen':
            for it in a_['items']:
                v = varianten(it['teile'], auto_rollen(it['teile']))
                if len(v) > 1: it['ok'] = v
# Wörter mit schlechter Aussprache in der Sprachausgabe ersetzen (ohne den Zufall zu verändern)
ERSATZ = {'آنها بَنّا نیستَند.': {'fa': 'آنها پِزِشک نیستَند.', 'teile': ['آنها', 'پِزِشک', 'نیستَند'], 'extra': ['هَستَند', 'نیستیم', 'پُلیس']}}
for s_ in S:
    for a_ in s_['aufgaben']:
        if a_['typ'] == 'salat':
            a_['items'] = [dict(ERSATZ[it['fa']]) if it['fa'] in ERSATZ else it for it in a_['items']]
            for it in a_['items']: it['extra'] = [e if e != 'بَنّا' else 'آشپَز' for e in it['extra']]
            for it in a_['items']:   # مریم klingt in der Sprachausgabe schlecht → مینو
                it['fa'] = it['fa'].replace('مَریَم', 'مینو'); it['teile'] = [x.replace('مَریَم', 'مینو') for x in it['teile']]; it['extra'] = [x.replace('مَریَم', 'مینو') for x in it['extra']]
# Kanonische Reihenfolge für feste Antworten (درست/نادرست, را/—) + vollständiger Satz zum Vorlesen der Lösung
for s_ in S:
    for a_ in s_['aufgaben']:
        for it in a_['items']:
            if 'q' in it and 'o' in it and '…' in it['q']: it['voll'] = (it['q'].replace(' … ', ' ') if it['o'][0] == '—' else it['q'].replace('…', it['o'][0])).replace(' .', '.').replace(' ؟', '؟')
DATA = {'id': 'a-l1-10', 'titel': 'Große Wiederholung · Lektion 1–10', 'fa': 'مُرورِ بُزُرگ', 'kurs': 'Anfänger (Persisch I)',
        'beschreibung': 'Alles aus Lektion 1–10 noch einmal – Schritt für Schritt, ohne Umschrift und ohne Übersetzung, mit vielen Hörübungen.',
        'schritte': S}
os.makedirs(f'{R}/assets/wiederholung', exist_ok=True)
json.dump(DATA, open(f'{R}/assets/wiederholung/a-l1-10.json', 'w'), ensure_ascii=False, indent=1)
_ip = f'{R}/assets/wiederholung/index.json'   # andere Sets (z. B. a-l1-24) im Index behalten
_idx = json.load(open(_ip)) if os.path.exists(_ip) else {'sets': []}
_e = {'id': 'a-l1-10', 'datei': 'a-l1-10.json', 'titel': DATA['titel'], 'kurs': DATA['kurs'], 'beschreibung': DATA['beschreibung']}
_idx['sets'] = [_e if x['id'] == 'a-l1-10' else x for x in _idx['sets']] if any(x['id'] == 'a-l1-10' for x in _idx['sets']) else [_e] + _idx['sets']
json.dump(_idx, open(_ip, 'w'), ensure_ascii=False, indent=1)
n = sum(len(a['items']) if a['typ'] != 'paare' else sum(len(p['paare']) for p in a['items']) for s in S for a in s['aufgaben'])
print('Schritte', len(S), 'Aufgaben', sum(len(s['aufgaben']) for s in S), 'Items', n)
