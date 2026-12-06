/* =========================================================
   JEOPARDY – Liste der Fragenkataloge
   Neuer Katalog: Datei in assets/jeopardy/ anlegen (Aufbau wie die anderen) und hier eintragen.
   art: "praesenz" = mit mündlichen Aufgaben (🗣️, Lehrkraft bestätigt) · "online" = nur Aufgaben am Handy
   Aufgabentypen in den Katalogen:
     (ohne t)       Auswahl – o[0] ist richtig, wird gemischt          → Stufe 1–2 (100–200)
     t:"lesen"      kurzer Text (txt) + Auswahlfrage
     t:"satz"       Satz bauen am Handy: w = Bausteine in richtiger Reihenfolge, alt = weitere richtige Reihenfolgen, l = Lösung
     t:"reihe"      Reihenfolge am Handy: w = Teile in richtiger Reihenfolge
     t:"sprechen"   mündlich: f = Auftrag, w = vorgegebene Wörter (optional), hinweis, l = Musterlösung, alt = weitere Lösungen
   Faustregel: 100–200 leichter (Auswahl), 300–500 komplexer (Sätze bauen/ordnen, sprechen, mehrere Sätze)
   ========================================================= */
window.JEOPARDY_VERSION = "20261206a";
window.JEOPARDY_KATALOGE = [
  { id:"anf-l11", titel:"Präsens & Sprechen · bis L11", gruppe:"Anfänger (Persisch I)", art:"praesenz", icon:"🗣️", datei:"assets/jeopardy/anf-l11.js" },
  { id:"konv-alltag", titel:"Wohnen · Essen · Reisen", gruppe:"Konversation", art:"praesenz", icon:"🏠", datei:"assets/jeopardy/konv-wohnen-essen-reisen.js" },
  { id:"persisch1", titel:"Grammatik L1–L10", gruppe:"Anfänger (Persisch I)", art:"online", icon:"🧩", datei:"assets/jeopardy/persisch1.js" }
];
