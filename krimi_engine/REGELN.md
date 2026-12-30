# Design-Regeln für Krimidinner

Diese Regeln stammen aus dem Feedback zum ersten Krimidinner („Tannennacht“, Weihnachten 2026). Damals gab es zwei Probleme:

1. **„Nur auf Frage“-Infos kamen nie zur Sprache.** Niemand wusste, dass es sie gibt, also hat auch niemand danach gefragt. Am Ende mussten die Spielenden sie von selbst preisgeben. Einige Ziele waren deshalb irreführend oder gar nicht erreichbar.
2. **Ab Runde 2 war der Fall offensichtlich.** Nur der Täter hatte ein echtes Motiv. Die Geheimnisse der anderen waren nur peinlich und harmlos, und für so etwas mordet niemand. Das Rätsel bestand dann nur noch darin, Infos zu sammeln.

`check.py` prüft die meisten dieser Regeln automatisch. Die übrigen deckt das Testprotokoll ab (`TESTPROTOKOLL.md`).

---

## A. Informationsfluss: Jede Info muss den Tisch erreichen

- **A1 – Wegweiser-Pflicht.** Jede „Nur auf Frage“-Info hat einen Wegweiser im Umschlag einer anderen Person, und zwar in derselben Runde. Beispiel: *„Frag Ruhama, was sie um 23:40 auf der Terrasse gesehen hat.“* Der Builder setzt diese Wegweiser automatisch unter **„Diese Fragen stellst du“** ein. Eine Frage-Info ohne Wegweiser ist ein Fehler.
- **A2 – Aufdeck-Minute.** In den letzten 5 Minuten jeder Runde fragt die Spielleitung: „Hat jemand eine Frage-Info, nach der niemand gefragt hat?“ Alle lesen sie dann vor. So geht nichts verloren, und wer gut fragt, erfährt es trotzdem früher.
- **A3 – Höchstens 2 Frage-Infos pro Person und Runde.** Alles andere steht unter **Pflicht**.
- **A4 – Pflicht-Infos sind konkret.** Gemeint sind Uhrzeit, Ort und Beobachtung, keine Stimmungen.

## B. Ziele müssen erreichbar sein

- **B1.** Jedes Ziel nennt im Datenmodell (`durch`), aus welchen Infos es sich lösen lässt. Gültig sind nur Pflicht-Infos anderer Personen, Frage-Infos mit Wegweiser an **genau diese Person** oder öffentliche Beweise. Alles muss bis zur aktuellen Runde verfügbar sein.
- **B2.** Ziele sind überprüfbar, z. B. *„Finde heraus, wer um 23:10 die Wunderkerzen geholt hat.“* Nicht so: *„Lenk den Verdacht von dir ab.“* Ein Stimmungsziel darf höchstens zusätzlich dastehen.
- **B3.** Pro Runde 2–3 Ziele. Mindestens eines davon verlangt, eine bestimmte Person zu befragen.
- **B4.** Kein Ziel darf in die Irre führen. Es darf keine Info voraussetzen, die erst in einer späteren Runde kommt.

## C. Motive: Mehrere echte Verdächtige bis Runde 3

- **C1.** Bei 5 Spielenden haben **mindestens 3 Personen ein starkes Motiv** (Stärke 4–5 von 5), einschließlich der Täterperson.
- **C2.** Das Motiv der Täterperson ist **nicht stärker** als das zweitstärkste. Am besten ist es gleich stark wie das von mindestens einer anderen Person.
- **C3.** Nach Runde 2 sind mindestens **2 unschuldige Personen mit starkem Motiv** am Tisch bekannt. Das Motiv der Täterperson darf in Runde 2 bekannt werden, aber nie als einziges.
- **C4.** Starke Motive dürfen **ernst** sein, solange sie klar **erfunden** sind und nichts mit dem echten Leben zu tun haben. Beispiele: Erpressung, ein drohender Verlust (Firma, Ruf, Haus in der Geschichte), Rache für etwas Erfundenes, ein Erbe, ein gefährliches Geheimnis, das das Opfer veröffentlichen will.
- **C5.** Die harmlos-peinlichen Geheimnisse bleiben als Würze. Sie sind aber kein Motiversatz.

## D. Indizien: Verdacht verteilen, erst Runde 3 entscheidet

- **D1 – Drei-Hinweise-Regel.** Jede Kernschlussfolgerung hat mindestens 3 unabhängige Hinweise.
- **D2.** Nach Runde 1 und Runde 2 zeigen auf die Täterperson **nicht mehr** Indizien als auf die am stärksten belastete unschuldige Person.
- **D3.** Mindestens 2 unschuldige Personen haben ein belastendes Indiz, das sich erst in Runde 3 harmlos auflöst.
- **D4.** Der entscheidende Hinweis (`entscheidend: true`) kommt erst in Runde 3. Er ist erst zusammen mit einem anderen Hinweis eindeutig.
- **D5.** Die Lösung lässt sich in 60 Sekunden erklären.

## E. Fairness und Form

- **E1.** Nur die Täterperson darf lügen, und erst ab Runde 2. Alle anderen dürfen nur über ihr eigenes peinliches Geheimnis schweigen oder flunkern, und auch das nur bis Runde 2.
- **E2.** Alle Personen-Umschläge einer Runde haben denselben Aufbau. Ihre Länge weicht höchstens ±15 % voneinander ab.
- **E3.** Der Status („Du bist unschuldig“ oder „Du warst es“) steht ab Runde 2 bei allen im gleichen Kasten.
- **E4.** Auf dem Etikett stehen nur Runde und Name, ganz oben in einem kompakten Streifen. Darunter folgt die Faltlinie.
- **E5.** Es gibt keine religiösen Anspielungen: keine Geistlichen, Kirchen, Gebete oder Flüche mit Gott oder Himmel. Feste wie Weihnachten oder Silvester sind erlaubt.
- **E6.** Tabu ist alles, was echte Personen verletzt: echte Konflikte, Beziehungen, Krankheit, Geld, Aussehen und Herkunfts-Stereotype. Echte Eigenschaften sind nur Würze.

## F. Ablauf am Tisch

- Pro Runde: 5 Minuten lesen, dann Pflicht-Infos reihum (jede Person einmal), dann freie Befragung. Die Wegweiser-Fragen kommen zuerst. Zum Schluss kommt die Aufdeck-Minute.
- Die Spielleitung spielt mit. Sie kennt die Lösung nicht und liest nur die Ablauftexte vor.
