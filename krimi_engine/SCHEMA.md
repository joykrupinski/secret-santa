# fall.json – Datenmodell

Ein Krimidinner ist eine einzige JSON-Datei. Daraus baut `krimi.py` die Umschläge, die Tischkarten, die Druckanleitung und die Exporte für die Tests. **Die Umschläge nie von Hand gestalten.** Pflicht, Frage, Wegweiser, Status, Ziele und Aufdeck-Hinweis setzt der Builder einheitlich ein. Ein vollständiges Minimalbeispiel steht in `beispiel/fall.json`.

```jsonc
{
  "meta": {
    "titel": "…", "untertitel": "…", "anlass": "Silvester 2026",
    "gaenge": ["Vorspeise", "Hauptgang", "Dessert"],          // Runde 1–3
    "farben": {"haupt": "#1f2a5a", "akzent": "#b08a2e", "linie": "#d8c48f"},
    "ornament": "✦",
    "polizei": "Kriminalpolizei …", "aktenzeichen": "…", "tat": "des Mordes an …",
    "haftbefehl_felder": ["Beschuldigte Person", "Motiv – warum?", "Gelegenheit – wann und wie?", "Wichtigster Beweis"],
    "awards": ["…", "…", "…", "…"],
    "gute_fragen": "…",                                          // Regelkarte
    "grundriss_titel": "…"
  },
  "spieler": [ {"name": "Joy", "rolle_titel": "Die Tüftlerin", "teaser": "öffentlicher Satz"} ],
  "opfer_karte": {"name": "…", "rolle_titel": "In Gedenken", "teaser": "…"},   // optional
  "grundriss_svg": "<svg class='plan' …>…</svg>",                              // optional, spoilerfrei!
  "regeln_extra": ["…"],                                                      // optional
  "taeter": "Name",

  "einfuehrung": ["<html Seite 1>", "<html Seite 2>"],     // öffentlich, wird vorgelesen
  "beweise": {"1": ["<html>"], "2": ["<html>"], "3": ["<html>"]},
  "loesung": ["<html>"],

  "personen": {
    "Name": {
      "motiv": {
        "text": "volles Motiv (intern)",
        "oeffentlicher_text": "so wie es am Tisch bekannt wird",   // optional
        "oeffentlicher_text_r3": "optional: geänderter Motivtext ab Runde 3 (Enthüllung)",
        "staerke": 4,            // 1 = kaum, 3 = mittel, 4 = würde jemand dafür töten, 5 = sehr stark
        "oeffentlich_ab": 2      // ab welcher Runde der Tisch dieses Motiv kennen kann
      },
      "runden": {
        "1": {
          "einstieg": "<p>Rolle/Lage. Bei der Täterperson ab R2 hier auch die Wahrheit, nur für sie.</p>",
          "zeitleiste": [["23:10", "…"], ["23:25", "…"]],              // optional
          "pflicht": [ {"id": "P1", "text": "konkrete Aussage mit Uhrzeit/Ort"} ],   // ≥ 2
          "frage":   [ {"id": "F1", "text": "die Info",
                        "stichwort": "Was hast du um 23:40 auf der Terrasse gesehen",   // als Frage formuliert, ohne ?
                        "wegweiser_an": "AnderePerson"} ],          // ≤ 2; Wegweiser ist Pflicht
          "geheimnis": "<b>…</b> peinlich-harmlos ODER Teil des Motivs",   // R1 und R2 Pflicht
          "ziele": [ {"text": "Finde heraus, …", "durch": ["Ruhama:F1", "Beweis:1", "H3"]} ],   // 2–3
          "status": "unschuldig" | "taeter",        // ab R2 Pflicht
          "status_text": "…"                         // optional
        },
        "2": { … }, "3": { … }
      }
    }
  },

  "schluesse": { "K1": "Wer hatte Zugang zum Keller?", "K2": "…" },
  "hinweise": [
    {"id": "H1", "runde": 1, "quelle": "Beweis" | "Name:ID",
     "schluss": "K1", "zeigt_auf": "Name",
     "aufgeloest_in": 3,          // bei Unschuldigen: Runde, in der sich das Indiz harmlos auflöst
     "entscheidend": true}        // genau die Schlüssel-Hinweise (nur Runde 3)
  ]
}
```

## Verweise in `durch`
- `"Name:ID"`: Pflicht- oder Frage-Info einer **anderen** Person aus derselben oder einer früheren Runde. Bei Frage-Infos muss `wegweiser_an` auf die Person zeigen, der das Ziel gehört.
- `"Beweis:R"`: öffentlicher Beweis-Umschlag der Runde R (≤ aktuelle Runde).
- `"H…"`: ein Eintrag aus `hinweise`.

## Täterperson
- `pflicht` und `frage` sind das, was sie **sagt**, ab R2 also auch ihre Lügen. Diese Infos gehen in den Tisch-Export.
- Die Wahrheit steht nur in ihrem `einstieg`, damit alle Umschläge gleich aufgebaut bleiben.
- Ihre Lügen müssen durch Hinweise widerlegbar sein (siehe Regel D).

## Befehle
```bash
python3 krimi.py check  fall.json                 # vollständiger Bericht (enthält Namen → Spoiler)
python3 krimi.py check  fall.json --spoilerfrei   # nur Zahlen, darf die Mitspielerin sehen
python3 krimi.py build  fall.json <ordner>        # PDFs + Druckanleitung, prüft auf Textüberlauf
python3 krimi.py export fall.json <ordner>        # Tester-Dateien: tisch_rundeN.md, motive_rundeN.md
```
