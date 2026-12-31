# Test v4 – Finaler Logik-Test (Familie rätselt gemeinsam)

Gelesen: motive_runde1–3, tisch_runde1–3, danach nur der LÖSUNG-Abschnitt aus umschlaege.html.
Nicht geöffnet: fall.json, fall_akte.md, gen_fall.py, test_*.md, export/spieler/, pflicht_*.

## 1. Motiv-Test

| Runde | Rangliste |
|---|---|
| R1 | Aaron 33 · Greta 32 · Joy 25 · Kevin 5 · Claudia 5 |
| R2 | Claudia 27 · Aaron 24 · Greta 20 · Joy 15 · Kevin 14 |
| R3 | Kevin 27 · Claudia 25 · Aaron 20 · Greta 15 · Joy 13 |

≥ 15 %: R1 3 Personen · R2 4 · R3 4. Kevin: R1 Platz 4–5 (5 %), R2 Platz 5 (14 %), R3 Platz 1 (27 %).
Bewertung: gute Kurve. Kevin hat bis R2 das schwächste Motiv, in R3 kippt es glaubwürdig.

## 2. Tisch-Test

**R1:** Greta 24 · Aaron 22 · Kevin 20 · Claudia 19 · Joy 15 (alle 5 ≥ 15 %).
Begründung: Gretas Kettlebell plus der Berliner-Ausflug genau um Mitternacht. Aaron hat Schredder, Streit und das Bad gegenüber. Kevin hat 11 Minuten „Auto“. Claudia hat kein Alibi, die kalte Hand und das gekippte Fenster. Joy war 4 Minuten in der Küche.

**R2:** Claudia 30 · Kevin 28 · Aaron 15 · Greta 15 · Joy 12 (4 Personen ≥ 15 %).
Begründung: Die Nachricht von 23:52 kam vom iPad. Um 23:52 hat nur Claudia kein Alibi, und die Tür klappte um 23:48 auf ihrer Seite. Für Kevin sprechen leise Signale: Er inszeniert „Joy, lies mal vor!“ vor der Kamera, sagt „die Mail ist nie rausgegangen“, steuert mit „auf die Handydaten verlassen“ und erklärt den klemmenden Kofferraum.
→ Regel erfüllt: Die Täterperson liegt nach R2 knapp auf Platz 2.

**R3:** Kevin 88 · Claudia 7 · Aaron 2 · Greta 2 · Joy 1 (1 Person ≥ 15 %).
Kombination nötig: **ja**. Erst wenn man vier Hinweise zusammenlegt, steht der Fall:
1. Todeszeit 23:37 und Erstellung der Nachricht um 23:38: Damit sind Greta, Aaron und Joy raus (Video 23:34–23:41).
2. Gelöschte 0:01-Mail mit Audio: Das passt zur Rede-Notiz über Kevin und nützt nur ihm.
3. Kevins Täterwissen aus R2: „nie rausgegangen“.
4. Batterie-Lüge: Aaron 19:40, Fotobox 22:50 und Gretas Schal um 23:24 zusammen widerlegen die Geschichte vom Kofferraum.

Claudia wird entlastet, weil ihr die verschobene Uhrzeit nichts nützt, Leons Nachricht ungelesen blieb und die Katze Tür und Glitzer erklärt.
Sicherheit am Ende: **~90 %**.

## 3. Lösung
Tipp **Kevin**: **getroffen**.

## 4. Strenge Logikprüfung

**Belegt jeder Satz der Lösung?** Fast vollständig.
- Todeszeit: Smartwatch und Rechtsmedizin ✓
- Später senden: Metadaten ✓
- Leander nutzt diese Funktion nie: Joy R3 ✓
- Alibis um 23:38: Joys Video ✓
- Mail-Löschung 23:38:31 ✓
- Rede-Notiz 0:01 ✓
- Kevins Satz in R2 ✓
- „Joy, lies mal vor“: Joy R2 ✓
- Batterie: Aaron R3, Fotobox, Greta R3 ✓
- Schleife und abgewischter Bügel: KT R2 und Greta R1 ✓
- Fenster um 23:26 zu: Joy R1 ✓
- Durchzug: Greta R3 und Aaron R3 ✓
- Katze mit Glitzer: Claudia R3 ✓
- Bürotür 0:02 angelehnt, 0:06 einen Spalt offen: Aaron R2 ✓
- Einzige reine Erzählbehauptung: Im Epilog liegen die 14.400 € auf Leanders Konto. Das ist als Epilog okay.

**Wird jede Lüge widerlegt?**
- Lüge zur Batterie: widerlegt, mit kleinem Schlupfloch (→ Fix O2).
- Lüge „Bürotür um 23:31 zu“: wird nicht direkt widerlegt. Das ist aber unkritisch, weil Smartwatch und iPad sie überflüssig machen.
- Täterwissen „nie rausgegangen“: kleines Schlupfloch (→ Fix O1). Kevin hatte sein Handy bis 0:20. Er könnte also behaupten, er habe zwischen 0:01 und 0:20 nachgeschaut oder von Kollegen nichts gehört. Außerdem liegt das Wort „Mail“ für „geht an deine Dienststelle“ nahe.

**Widersprüche Zeit/Ort/Wissen/Wortwahl:**
Keine harten Widersprüche gefunden. Alle Zeitketten passen: 22:40, 22:50, 23:05/23:08, 23:10/23:12, 23:16, 23:18–23:28, 23:31–23:42, 23:46–23:50, 23:52, 23:54, 23:57–0:02, 0:03–0:06, 0:09–0:11, 0:20.
- Kleinigkeit (Wortwahl): Im Motivblatt R2 steht bei Kevin „sie sei dort **nie angekommen**“. Auf Kevins Karte steht „**die Mail ist nie rausgegangen**“. Das Motivblatt verwässert damit genau den Täterwissen-Satz (→ Fix O3).
- Kleinigkeit (Aufbau): Im Lösungsabschnitt „Die falschen Fährten“ steht die Tür- und Katzen-Erklärung im Absatz zu **Greta**, obwohl sie nichts mit ihr zu tun hat (→ Fix O4).
- Hinweis: Kevin wählt 110. Das ist für Berlin korrekt.

**Offene Handlungsenden:** keine wesentlichen.
- Greta: Wohnung und HYROX geklärt.
- Aaron: Rechte zurück.
- Joy: Klausel 9b.
- Claudia: Geld zurück.
- Katze und Glitzer geklärt, Tür um 23:48 geklärt.
- Kevins Schicksal ist nur implizit erzählt. Optional ließe sich ein Satz ergänzen.

**Fair und eindeutig:** ja. Claudia als einzige Alternative wird ausreichend ausgeschlossen (Motivlogik, Leon, Katze).
**Aha-Moment:** ja. „Die Zeit kippt“ entlarvt die 23:52-Nachricht als Alibi-Konstrukt, dazu kommt „Woher weißt du, dass sie nie rausging?“
**Schwierigkeit:** 6/10.

## 5. Fixes

Nötig: **0**. Optional: **4**.

- **O1 (Täterwissen dicht machen):** Ergänze in den Beweisen R3 (Block „Außerdem“) eine Zeile: „Kevins Handy (eingesammelt 0:20): zwischen 0:00 und 0:20 kein Anruf, keine Nachricht, keine Mail aus Zürich.“ Ergänze in der Lösung nach „…lag seit 0:20 bei der Polizei“: „, und bis dahin hatte ihm niemand aus Zürich geschrieben.“
- **O2 (Batterie-Schlupfloch „zweite Batterie“):** Ergänze in den Beweisen R3 unter dem Fotobox-Streifen: „Garderobe, 0:52 Uhr: kein Karton mehr. Auf dem Dach: eine abgebrannte Batterie ‚Kreuzberger Nächte‘. Eine zweite gibt es nicht.“
- **O3 (Wortwahl):** Ändere in motive_runde2.md bei Kevin „Kevin sagt, sie sei dort nie angekommen“ zu „Kevin sagt, die Mail sei nie rausgegangen“.
- **O4 (Aufbau der Lösung):** Ändere unter „Die falschen Fährten“ den Satz „Greta: Die Kettlebell war ihr Geschenk, die Abdrücke stammen vom Einpacken. Die Türen: …“ so, dass die Türen einen eigenen Punkt bekommen: „**Greta:** Die Kettlebell war ihr Geschenk, die Abdrücke stammen vom Einpacken. **Die Türen:** Durch das gekippte Fenster zog es …“ Ergänze bei Claudia: „Und Kevins gelöschte Mail hätte ihr nichts gebracht.“

## Gesamturteil
**Spielbereit: ja.** Die optionalen Fixes O1 und O2 schließen die zwei kleinen Schlupflöcher, über die Kevin in der Diskussion argumentieren könnte. Sie dauern je 2 Minuten.
