/* =========================================================
   Farsi-Lernpfad · core.js
   Firebase (Bereich "farsi"), Codes, Fortschritt, Audio, Helfer
   ========================================================= */
(function () {
  "use strict";

  const CFG = {
    firebaseConfig: {
      apiKey: "AIzaSyCFAW03ZlsoGeXvEoigSBcgVbqRC6oVk80",
      authDomain: "lern-farsi-arash.firebaseapp.com",
      databaseURL: "https://lern-farsi-arash-default-rtdb.firebaseio.com",
      projectId: "lern-farsi-arash",
      storageBucket: "lern-farsi-arash.firebasestorage.app",
      messagingSenderId: "1071747690452",
      appId: "1:1071747690452:web:8cecee038af84e6210f041"
    },
    ROOT: "farsi" /* eigener Bereich – getrennt von der Liga */
  };

  const LS_SESS = "farsi_sitzung_v1";
  const LS_PROG = "farsi_fortschritt_v1";
  const LS_SET = "farsi_einstellungen_v1";

  /* ---------- kleine Helfer ---------- */
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const esc = s => String(s ?? "").replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  const mischen = arr => { const a = arr.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
  const faZiffern = n => String(n).replace(/\d/g, d => "۰۱۲۳۴۵۶۷۸۹"[d]);
  const normCode = c => String(c || "").toUpperCase().replace(/[^A-Z0-9]/g, "");
  const mitTimeout = (p, ms) => Promise.race([p, new Promise((_, rej) => setTimeout(() => rej(new Error("timeout")), ms))]);
  const lesen = (k, def) => { try { const v = JSON.parse(localStorage.getItem(k)); return v ?? def; } catch (e) { return def; } };
  const schreiben = (k, v) => { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) { } };

  let toastTimer = null;
  function toast(msg, ms = 3200) {
    let t = $(".toast");
    if (!t) { t = document.createElement("div"); t.className = "toast"; document.body.appendChild(t); }
    t.textContent = msg; t.classList.add("an");
    clearTimeout(toastTimer); toastTimer = setTimeout(() => t.classList.remove("an"), ms);
  }

  /* ---------- Firebase ---------- */
  let db = null;
  function initFB() {
    if (db) return db;
    try {
      if (window.firebase) {
        if (!firebase.apps.length) firebase.initializeApp(CFG.firebaseConfig);
        db = firebase.database();
      }
    } catch (e) { console.warn("Firebase nicht verfügbar", e); db = null; }
    return db;
  }
  const ref = p => initFB().ref(CFG.ROOT + (p ? "/" + p : ""));

  /* ---------- Sitzung (Code-Login) ---------- */
  const sitzung = () => lesen(LS_SESS, null);
  const setSitzung = s => { if (s) schreiben(LS_SESS, s); else { try { localStorage.removeItem(LS_SESS); } catch (e) { } } };

  async function anmelden(code) {
    code = normCode(code);
    if (code.length < 4) return { ok: false, grund: "kurz" };
    if (!initFB()) return { ok: false, grund: "offline" };
    try {
      const snap = await mitTimeout(ref("tn/" + code).once("value"), 9000);
      const v = snap.val();
      if (!v) return { ok: false, grund: "unbekannt" };
      if (v.aktiv === false) return { ok: false, grund: "inaktiv" };
      let klassenName = "";
      try { const k = await mitTimeout(ref("klassen/" + v.klasse + "/name").once("value"), 5000); klassenName = k.val() || ""; } catch (e) { }
      const s = { code, name: v.name || "", klasse: v.klasse || "", klassenName };
      setSitzung(s);
      return { ok: true, sitzung: s };
    } catch (e) {
      return { ok: false, grund: "offline" };
    }
  }
  function abmelden() { setSitzung(null); }

  /* Ist die gespeicherte Sitzung noch gültig? (Code gelöscht/deaktiviert → abmelden; offline → lokal weiter erlaubt) */
  async function pruefeSitzung() {
    const s = sitzung();
    if (!s || !s.code) return false;
    if (!initFB()) return true;
    try {
      const v = (await mitTimeout(ref("tn/" + s.code).once("value"), 7000)).val();
      if (!v || v.aktiv === false) { abmelden(); return false; }
      return true;
    } catch (e) { return true; }
  }
  /* Lektionen & Trainer nur mit gültigem Code – sonst zur Anmeldung */
  const istLehrkraft = () => { try { const t = +localStorage.getItem("farsi_lehrer_v1"); return t > 0 && Date.now() - t < 30 * 864e5; } catch (e) { return false; } };
  async function brauchtCode() {
    if (await pruefeSitzung()) return true;
    if (istLehrkraft()) return true;   // in Konsole/Lehrer-Übersicht angemeldet
    window.FARSI.weiterleiten("index.html");
    return false;
  }

  /* ---------- Einstellungen ---------- */
  const einst = () => Object.assign({ ton: true, umschrift: true }, lesen(LS_SET, {}));
  function setEinst(patch) {
    const e = Object.assign(einst(), patch); schreiben(LS_SET, e); anwendenEinst(); return e;
  }
  function anwendenEinst() {
    document.body.classList.toggle("ohne-umschrift", !einst().umschrift);
  }

  /* ---------- Fortschritt ----------
     lokal: { [schluessel]: { [lektion]: { [station]: {p,m,ts} } } }
     Firebase: farsi/fortschritt/{code}/{lektion}/{station} = {p,m,ts}  (bestes Ergebnis) */
  const schluessel = () => { const s = sitzung(); return s ? s.code : "_gast"; };
  function lokalLektion(lek) { const all = lesen(LS_PROG, {}); return ((all[schluessel()] || {})[lek]) || {}; }
  function lokalSetzen(lek, st, e) {
    const all = lesen(LS_PROG, {}); const k = schluessel();
    all[k] = all[k] || {}; all[k][lek] = all[k][lek] || {};
    const alt = all[k][lek][st];
    if (!alt || e.p > alt.p || (e.p === alt.p && e.m !== alt.m)) all[k][lek][st] = e;
    schreiben(LS_PROG, all);
  }

  async function ladeFortschritt(lek) {
    const lok = Object.assign({}, lokalLektion(lek));
    const s = sitzung();
    if (s && initFB()) {
      try {
        const snap = await mitTimeout(ref(`fortschritt/${s.code}/${lek}`).once("value"), 7000);
        const r = snap.val() || {};
        for (const st in r) {
          if (st.startsWith("_")) continue;
          if (!lok[st] || r[st].p > lok[st].p) { lok[st] = r[st]; lokalSetzen(lek, st, r[st]); }
        }
      } catch (e) { /* offline: lokal reicht */ }
    }
    return lok;
  }

  async function ladeAlleFortschritte() { /* für die Startseite */
    const all = lesen(LS_PROG, {}); const lok = JSON.parse(JSON.stringify(all[schluessel()] || {}));
    const s = sitzung();
    if (s && initFB()) {
      try {
        const snap = await mitTimeout(ref(`fortschritt/${s.code}`).once("value"), 7000);
        const r = snap.val() || {};
        for (const lek in r) {
          if (lek.startsWith("_")) continue;
          lok[lek] = lok[lek] || {};
          for (const st in r[lek]) {
            if (st.startsWith("_")) continue;
            if (!lok[lek][st] || r[lek][st].p > lok[lek][st].p) lok[lek][st] = r[lek][st];
          }
        }
      } catch (e) { }
    }
    return lok;
  }

  async function speichereStation(lek, st, p, m) {
    const e = { p, m, ts: Date.now() };
    lokalSetzen(lek, st, e);
    const s = sitzung();
    if (!s || !initFB()) return { online: false };
    try {
      await mitTimeout(ref(`fortschritt/${s.code}/${lek}/${st}`).transaction(cur => {
        if (cur && cur.p >= p) return; /* bestes Ergebnis bleibt */
        return e;
      }), 8000);
      await mitTimeout(ref(`fortschritt/${s.code}/_zuletzt`).set({ lek, st, ts: Date.now() }), 5000);
      return { online: true };
    } catch (err) {
      console.warn(err); return { online: false };
    }
  }

  /* ---------- Freigaben je Klasse ---------- */
  async function ladeFreigaben() {
    const s = sitzung();
    if (!s || !s.klasse || !initFB()) return {};
    try { const snap = await mitTimeout(ref("freigabe/" + s.klasse).once("value"), 6000); return snap.val() || {}; }
    catch (e) { return {}; }
  }
  /* Bereiche (Anfänger, Fortgeschritten 1/2, Konversation): Freigabe unter freigabe/{klasse}/_b_{bereich} */
  function bereichVon(lek, index) {
    const bs = (index && index.bereiche) || [];
    return bs.find(b => b.id === (lek.bereich || (bs[0] && bs[0].id))) || null;
  }
  function istBereichOffen(b, freigaben) {
    if (!b) return true;
    if (freigaben && typeof freigaben["_b_" + b.id] === "boolean") return freigaben["_b_" + b.id];
    return b.standard !== "gesperrt";
  }
  /* Einstufungstest: Lektion mit "testStationen"; andere Lektionen mit "voraussetzung": testId */
  function testStand(test, fortAll) {
    const f = (fortAll || {})[test.id] || {}, ids = test.testStationen || [];
    let p = 0, m = 0, n = 0;
    ids.forEach(id => { const e = f[id]; if (e) { p += e.p; m += e.m; n++; } });
    const grenze = (test.bestehen || 70) / 100, quote = m ? p / m : 0;
    return { p, m, erledigt: n, gesamt: ids.length, quote, prozent: Math.round(quote * 100), grenze: Math.round(grenze * 100),
             bestanden: ids.length > 0 && n === ids.length && quote >= grenze - 1e-9 };
  }
  function sperrGrund(lek, freigaben, index, fortAll) {
    if (index && !istBereichOffen(bereichVon(lek, index), freigaben)) return "bereich";
    if (freigaben && typeof freigaben[lek.id] === "boolean") return freigaben[lek.id] ? null : "lehrkraft";
    if (lek.standard !== "offen") return "lehrkraft";
    if (lek.voraussetzung && index) {
      const t = index.lektionen.find(l => l.id === lek.voraussetzung);
      if (t && !testStand(t, fortAll).bestanden) return "test";
    }
    return null;
  }
  function istOffen(lek, freigaben, index, fortAll) { return !sperrGrund(lek, freigaben, index, fortAll); }

  /* ---------- Audio: eigene MP3 vor Sprachausgabe ---------- */
  let faStimme = null, stimmeGesucht = false, stimmeHinweis = false;
  function sucheStimme() {
    if (!("speechSynthesis" in window)) return null;
    const vs = speechSynthesis.getVoices() || [];
    faStimme = vs.find(v => /^fa(-|_|$)/i.test(v.lang)) || vs.find(v => /persian|farsi|dilara|farid/i.test(v.name)) || null;
    stimmeGesucht = vs.length > 0;
    return faStimme;
  }
  if ("speechSynthesis" in window) { try { speechSynthesis.onvoiceschanged = sucheStimme; sucheStimme(); } catch (e) { } }

  function tts(text) {
    if (!("speechSynthesis" in window)) return keineStimme();
    if (!faStimme) sucheStimme();
    if (!faStimme) return keineStimme();
    try {
      const u = new SpeechSynthesisUtterance(text);
      u.voice = faStimme; u.lang = faStimme.lang; u.rate = 0.8;
      speechSynthesis.cancel(); speechSynthesis.speak(u);
    } catch (e) { keineStimme(); }
  }
  function keineStimme() {
    if (stimmeHinweis) return; stimmeHinweis = true;
    toast("Auf diesem Gerät gibt es keine persische Stimme. Mit Microsoft Edge klappt es meist – sonst hilft die Umschrift.", 5200);
  }
  /* Fertige Aufnahmen (werkzeuge/audio-erzeugen.py): Dateiname = FNV-Hash des normalisierten Textes.
     Gleiche Normalisierung wie in werkzeuge/audio-texte.py (schluessel). */
  function audioSchluessel(t) {
    return String(t || "").replace(/<[^>]+>/g, "").replace(/[\u064B-\u0652\u0670\u0654\u0655]/g, "")
      .replace(/\u200c/g, " ").replace(/ي/g, "ی").replace(/ك/g, "ک").replace(/ة/g, "ه")
      .replace(/[«»"“”„.,،؛;:!?؟…\u2013\u2014\-()\[\]\/]/g, " ").replace(/\s+/g, " ").trim();
  }
  function audioHash(t) { let h = 0x811c9dc5; for (let i = 0; i < t.length; i++) { h ^= t.charCodeAt(i); h = Math.imul(h, 0x01000193) >>> 0; } return ("0000000" + h.toString(16)).slice(-8); }
  function audioPfad(t) { const k = audioSchluessel(t); if (!k) return null; const h = audioHash(k); return "assets/audio/" + h.slice(0, 2) + "/" + h + ".mp3"; }
  let laeuft = null;
  function sprich(text, audio) {
    if (!einst().ton || !text) return;
    const url = audio || audioPfad(text);
    if (url) {
      try {
        if (laeuft) laeuft.pause();
        const a = new Audio(url); laeuft = a;
        a.play().catch(() => tts(text));   /* keine Aufnahme vorhanden → Gerätestimme */
        return;
      } catch (e) { }
    }
    tts(text);
  }

  /* kleine Rückmeldetöne */
  let actx = null;
  function ton(art) {
    if (!einst().ton) return;
    try {
      actx = actx || new (window.AudioContext || window.webkitAudioContext)();
      const o = actx.createOscillator(), g = actx.createGain();
      o.connect(g); g.connect(actx.destination);
      const t = actx.currentTime;
      if (art === "ok") { o.frequency.setValueAtTime(660, t); o.frequency.setValueAtTime(880, t + .09); }
      else { o.type = "triangle"; o.frequency.setValueAtTime(220, t); }
      g.gain.setValueAtTime(.0001, t); g.gain.exponentialRampToValueAtTime(.12, t + .02); g.gain.exponentialRampToValueAtTime(.0001, t + .25);
      o.start(t); o.stop(t + .26);
    } catch (e) { }
  }

  /* ---------- Daten laden ---------- */
  async function ladeJSON(url) {
    const r = await fetch(url, { cache: "no-cache" });
    if (!r.ok) throw new Error(url + " → " + r.status);
    return r.json();
  }

  /* Lektion + Zusatzpakete (index.json: "zusatz": ["01-zusatz-1.json", …]) */
  async function ladeLektion(eintrag) {
    const L = await ladeJSON("lektionen/" + eintrag.datei);
    L.stationen.forEach(s => { s.zusatz = false; });
    L.pakete = [];
    for (const datei of (eintrag.zusatz || [])) {
      try {
        const P = await ladeJSON("lektionen/" + datei);
        const pid = P.id || datei.replace(/\.json$/, "").replace(/[.#$\[\]\/]/g, "_");
        P.stationen.forEach(s => { s.id = pid + "-" + s.id; s.zusatz = true; s.paketId = pid; s.paketArt = P.art || "zusatz"; L.stationen.push(s); });
        L.pakete.push({ id: pid, art: P.art || "zusatz", titel: P.titel || "Zusatzübungen", beschreibung: P.beschreibung || "", anzahl: P.stationen.length });
      } catch (e) { console.warn("Zusatzpaket nicht geladen:", datei, e); }
    }
    return L;
  }

  /* ---------- Schreibrichtung: Persisch immer rechts-nach-links ----------
     Läuft automatisch auf jeder Seite. Persische Stücke in deutschem Text werden in
     <span class="fa" dir="rtl"> gekapselt; Elemente, die nur persischen Text enthalten,
     bekommen dir="rtl". So stehen Satzzeichen (! ؟ .) und Wortfolge immer richtig. */
  const AR = /[؀-ۿﭐ-﷿ﹰ-﻿]/;
  const LAT = /[A-Za-zÀ-ÿĀ-ž]/;
  const LAUF = /[؀-ۿﭐ-﷿ﹰ-﻿](?:[؀-ۿﭐ-﷿ﹰ-﻿‌‏ً-ٰٟ 0-9۰-۹«»"'()\-–…]*[؀-ۿﭐ-﷿ﹰ-﻿‌])?[؟!.،؛…»]*/g;
  const SKIP = "script,style,textarea,input,select,.fa,[dir=rtl],[data-nobidi],.tr,code";
  function bidiText(node) {
    const t = node.nodeValue;
    if (!AR.test(t)) return;
    const par = node.parentElement;
    if (!par || par.closest(SKIP)) return;
    // ganzes Element nur persisch → Richtung am Element setzen
    if (!LAT.test(par.textContent) && par.children.length === 0) { par.setAttribute("dir", "rtl"); return; }
    const frag = document.createDocumentFragment();
    let last = 0; LAUF.lastIndex = 0; let m;
    while ((m = LAUF.exec(t))) {
      if (m.index > last) frag.appendChild(document.createTextNode(t.slice(last, m.index)));
      const sp = document.createElement("span"); sp.className = "fa"; sp.dir = "rtl"; sp.textContent = m[0];
      frag.appendChild(sp); last = m.index + m[0].length;
    }
    if (last < t.length) frag.appendChild(document.createTextNode(t.slice(last)));
    par.replaceChild(frag, node);
  }
  function bidi(root) {
    if (!root || !document.createTreeWalker) return;
    const w = document.createTreeWalker(root, NodeFilter.SHOW_TEXT), liste = [];
    while (w.nextNode()) liste.push(w.currentNode);
    liste.forEach(bidiText);
    // reine Persisch-Blöcke (z. B. Buttons, Zeilen mit mehreren Kindern) → rtl
    root.querySelectorAll && root.querySelectorAll("button,li,p,div,td,th,label").forEach(el => {
      if (el.hasAttribute("dir") || el.closest("[data-nobidi]")) return;
      const tx = el.textContent;
      if (tx && AR.test(tx) && !LAT.test(tx) && !el.querySelector("button,input,div,p,li,table")) el.setAttribute("dir", "rtl");
    });
  }
  if (typeof MutationObserver !== "undefined" && typeof document !== "undefined") {
    let geplant = false;
    const lauf = () => { geplant = false; try { bidi(document.body); } catch (e) { console.warn(e); } };
    const plane = () => { if (!geplant) { geplant = true; (window.requestAnimationFrame || setTimeout)(lauf); } };
    const start = () => { lauf(); new MutationObserver(plane).observe(document.body, { childList: true, subtree: true, characterData: true }); };
    if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", start); else start();
  }

  /* ---------- „Problem melden“ – auf jeder Seite unten links ----------
     Speichert unter meldungen/{id}: { art, text, auswahl, seite, titel, abschnitt, wer, ts, status }.
     Ausgeblendet auf Lehrkraft-Seiten und auf der Leinwand (?leitung=1). */
  const MELDE_ARTEN = [["sprache", "🔤 Sprachlich", "Fehler im Persischen oder Deutschen, falsche Übersetzung, falsche Aussprache"],
    ["technik", "🛠️ Technisch", "etwas lädt nicht, ein Knopf geht nicht, die Anzeige ist kaputt"],
    ["inhalt", "❓ Unklar", "eine Aufgabe oder Erklärung ist schwer zu verstehen"],
    ["idee", "💡 Idee / Wunsch", "das wäre schön …"]];
  let meldeAuswahl = "";
  function meldeKnopf() {
    const pfad = location.pathname.split("/").pop() || "index.html";
    if (/^(konsole|lehrer|meldungen)\.html$/.test(pfad) || /[?&]leitung=/.test(location.search) || document.getElementById("melde-knopf")) return;
    const st = document.createElement("style");
    st.textContent = `#melde-knopf{position:fixed;left:12px;bottom:12px;z-index:90;border:1px solid var(--linie,#ddd);background:#fff;color:var(--tinte2,#555);border-radius:999px;padding:6px 12px;font:inherit;font-size:.8rem;font-weight:700;cursor:pointer;box-shadow:0 1px 4px rgba(0,0,0,.08);opacity:.85}
      #melde-knopf:hover{opacity:1;border-color:var(--lapis,#2f5d62);color:var(--lapis,#2f5d62)}
      #melde-dlg{position:fixed;inset:0;z-index:100;background:rgba(20,24,28,.35);display:flex;align-items:flex-end;justify-content:center;padding:12px}
      #melde-dlg .box{background:#fff;border-radius:18px;max-width:520px;width:100%;padding:16px;max-height:92vh;overflow:auto;box-shadow:0 8px 30px rgba(0,0,0,.18)}
      #melde-dlg .arten{display:grid;gap:6px;margin:10px 0}
      #melde-dlg .art{display:flex;gap:10px;align-items:flex-start;border:1.5px solid var(--linie,#ddd);border-radius:12px;padding:8px 10px;cursor:pointer;text-align:left;background:#fff;font:inherit}
      #melde-dlg .art.an{border-color:var(--lapis,#2f5d62);background:var(--lapis-hell,#e9f0ef)}
      #melde-dlg .art small{display:block;color:var(--tinte2,#666);font-size:.78rem}
      #melde-dlg textarea{width:100%;min-height:90px;border:1.5px solid var(--linie,#ddd);border-radius:12px;padding:8px 10px;font:inherit}
      #melde-dlg .zitat{font-size:.85rem;background:#f6f6f3;border-radius:10px;padding:6px 10px;margin:6px 0}
      @media (min-width:700px){#melde-dlg{align-items:center}}
      @media print{#melde-knopf{display:none}}`;
    document.head.appendChild(st);
    const b = document.createElement("button");
    b.id = "melde-knopf"; b.type = "button"; b.textContent = "⚑ Problem melden"; b.setAttribute("data-nobidi", "");
    /* markierten Text merken, bevor der Klick die Markierung aufhebt */
    b.addEventListener("pointerdown", () => { try { meldeAuswahl = String(window.getSelection() || "").trim().slice(0, 300); } catch (e) { meldeAuswahl = ""; } });
    b.onclick = meldeDialog;
    document.body.appendChild(b);
  }
  function meldeAbschnitt() {
    /* sichtbare Überschrift der aktuellen Karte/Aufgabe als Kontext */
    const hs = [...document.querySelectorAll("main h2, main h3, .karte h2")].filter(h => { const r = h.getBoundingClientRect(); return r.bottom > 0 && r.top < innerHeight; });
    return (hs[0] && hs[0].textContent.trim().slice(0, 120)) || "";
  }
  function meldeDialog() {
    if (document.getElementById("melde-dlg")) return;
    const s = sitzung(); let wer = s ? (s.name || "") + " (" + s.code + ")" : ""; if (!wer) { try { wer = localStorage.getItem("farsi_quiz_name") || ""; } catch (e) { } }
    const abschnitt = meldeAbschnitt(); let art = null;
    const d = document.createElement("div"); d.id = "melde-dlg"; d.setAttribute("data-nobidi", "");
    d.innerHTML = `<div class="box" role="dialog" aria-label="Problem melden"><div style="display:flex;justify-content:space-between;align-items:center"><b style="font-size:1.1rem">⚑ Problem melden</b><button type="button" class="btn zwei klein" data-x>✕</button></div>
      <div class="klein muted" style="margin-top:4px">Danke! Deine Meldung geht direkt an deine Lehrkraft.${abschnitt ? ` Seite: <i>${esc(abschnitt)}</i>` : ""}</div>
      <div class="arten">${MELDE_ARTEN.map(([id, t, e]) => `<button type="button" class="art" data-art="${id}"><span><b>${t}</b><small>${e}</small></span></button>`).join("")}</div>
      ${meldeAuswahl ? `<div class="zitat">Markierter Text: <span class="fa" dir="auto">${esc(meldeAuswahl)}</span></div>` : `<div class="klein muted" style="margin-bottom:6px">Tipp: Wenn du vorher ein Wort oder einen Satz markierst, wird er mitgeschickt.</div>`}
      <textarea id="melde-text" maxlength="1500" placeholder="Was ist dir aufgefallen? (Deutsch oder Persisch)"></textarea>
      <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;margin-top:10px;flex-wrap:wrap"><span class="klein muted">${wer ? "von " + esc(wer) : "anonym"}</span><button type="button" class="btn" id="melde-senden" disabled>Senden</button></div></div>`;
    document.body.appendChild(d);
    const zu = () => d.remove(), txt = d.querySelector("#melde-text"), send = d.querySelector("#melde-senden");
    const pruefe = () => { send.disabled = !art || txt.value.trim().length < 3; };
    d.addEventListener("click", e => { if (e.target === d || e.target.closest("[data-x]")) zu(); });
    d.querySelectorAll("[data-art]").forEach(x => x.onclick = () => { art = x.dataset.art; d.querySelectorAll("[data-art]").forEach(y => y.classList.toggle("an", y === x)); pruefe(); txt.focus(); });
    txt.oninput = pruefe;
    send.onclick = async () => {
      send.disabled = true; send.textContent = "Wird gesendet …";
      const m = { art, text: txt.value.trim().slice(0, 1500), auswahl: meldeAuswahl || null, seite: location.pathname.split("/").pop() + location.search, titel: document.title.slice(0, 120), abschnitt: abschnitt || null, wer: wer || null, ts: Date.now(), status: "neu", geraet: (navigator.userAgent || "").slice(0, 160) };
      try { if (!initFB()) throw new Error("offline"); await mitTimeout(ref("meldungen").push(m), 8000); zu(); toast("✅ Danke! Deine Meldung ist angekommen."); meldeAuswahl = ""; }
      catch (e) { console.warn(e); send.disabled = false; send.textContent = "Noch einmal senden"; toast("Senden hat nicht geklappt – bitte später noch einmal versuchen."); }
    };
  }
  if (typeof document !== "undefined") { if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", meldeKnopf); else setTimeout(meldeKnopf, 0); }

  window.FARSI = {
    CFG, $, $$, esc, mischen, faZiffern, normCode, toast, mitTimeout,
    initFB, ref, sitzung, anmelden, abmelden, pruefeSitzung, brauchtCode, istLehrkraft, weiterleiten: u => location.replace(u),
    einst, setEinst, anwendenEinst,
    ladeFortschritt, ladeAlleFortschritte, speichereStation,
    ladeFreigaben, istOffen, istBereichOffen, bereichVon, testStand, sperrGrund,
    sprich, audioPfad, audioSchluessel, ton, ladeJSON, ladeLektion, bidi
  };
})();
