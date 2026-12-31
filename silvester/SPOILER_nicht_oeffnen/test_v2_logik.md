# Test v2 – Logik & Spielbarkeit („Der letzte Countdown“)

Persona: normale Familie, rätselt gemeinsam. Gelesen wurde strikt in Reihenfolge: motive_runde1–3, tisch_runde1–3, dann nur der LÖSUNG-Teil aus umschlaege.html.
Nicht geöffnet: fall.json, fall_akte.md, gen_fall.py, alte test_*.md, export/spieler/.

---

## 1. Motiv-Test (nur Motivlisten)

| Person  | nach R1 | nach R2 | nach R3 |
|---------|---------|---------|---------|
| Greta   | 30 %    | 20 %    | 20 %    |
| Aaron   | 35 %    | 22 %    | 22 %    |
| Kevin   | 5 %     | 25 %    | 25 %    |
| Joy     | 25 %    | 15 %    | 15 %    |
| Claudia | 5 %     | 18 %    | 18 %    |
| **≥ 15 %** | **3** | **5** | **5** |

- R1: drei offene Motive (Greta, Aaron, Joy). Joys Motiv wird durch die Anwältin bewusst abgeschwächt – gut.
- R2: Kevin und Claudia bekommen starke Motive; Kevins wirkt am härtesten (Job + Strafverfahren, Frist 0:01).
- R3: motive_runde3.md ist identisch mit R2 – das ist okay, fällt aber auf (siehe optionaler Fix O3).
- **Feedback vom letzten Spiel („nur eine Person hatte ein Motiv“) ist behoben:** ab R2 haben alle fünf ein ernsthaftes Motiv, und das Motiv der Täterperson kommt erst in R2.

## 2. Tisch-Test

| Person  | nach R1 | nach R2 | nach R3 |
|---------|---------|---------|---------|
| Greta   | 28 %    | 18 %    | 2 %     |
| Aaron   | 30 %    | 18 %    | 2 %     |
| Kevin   | 14 %    | 32 %    | 75 %    |
| Joy     | 15 %    | 10 %    | 1 %     |
| Claudia | 13 %    | 22 %    | 20 %    |
| **≥ 15 %** | **3** | **4** | **2** |

**R1:** Aaron (Schredder, lauter Streit, Bad gegenüber vom Büro, 23:57–0:05 ohne Zeugen) und Greta (ihre Kettlebell, 23:54–0:04 weg, Ausrede mit dem Blech) liegen vorn. Kevin wirkt durch das Video entlastet, nur das 11-Minuten-Fenster 23:31–23:42 fällt leicht auf. Die eiskalte Hand ist ein schöner, früher Hinweis, den die Gruppe aber (richtig) mit dem Fenster wegerklärt.

**R2:** Die Nachricht kam vom iPad, nicht vom iPhone → „Vielleicht war er um 23:52 schon tot?“ Damit rutscht Kevin nach vorn (Motiv mit Frist 0:01; „Um 23:52 lebte er ja noch“; er lässt Joy die Nachricht vor der Kamera vorlesen). Claudia ist die einzige Person, die um 23:52 nicht auf dem Dach war → falls die Nachricht live geschrieben wurde, wäre sie die einzige Kandidatin. Schöne Gabelung: live geschrieben → Claudia, vorgeplant → Kevin.

**R3:**
- *Muss man kombinieren?* Ja, aber nicht viel. Todeszeit 23:37 + „Später senden“, erstellt 23:38 + Joys Video (Greta/Aaron/Joy auf dem Dach) → nur Kevin und Claudia übrig. Dann braucht es noch einen zweiten Gedanken (wem nützt die falsche Uhrzeit? / Batterie auf dem Fotostreifen). Das ist sauberes Kombinieren, kein Sofort-Treffer.
- *Echte Alternative bis zuletzt?* Ja, Claudia: starkes Motiv, keine Zeugen, nebenan, konnte „Codes nerven!“ hören, Kevin lenkt aktiv auf sie. Gegen sie gibt es aber nur weiche Argumente (schläft immer bei Filmen, Fotostreifen) plus die „Wem nützt es?“-Logik.
- *Ohne Hilfe lösbar?* Ja. Für eine Familie realistisch in 10–15 Minuten Diskussion. Leichte Gefahr: Kevin gibt die Batterie-Lüge in R3 selbst zu – das macht es etwas leichter als nötig.
- Unser Tipp: **Kevin.**

## 3. Logikprüfung (nach Lesen der Lösung)

**Tipp getroffen:** ja (Kevin, Platz 1 mit 75 %).

### Stützt sich jeder Satz der Lösung auf einen Hinweis am Tisch?

| Satz der Lösung | Hinweis am Tisch | Status |
|---|---|---|
| Tod 23:37 | Smartwatch R3 | ✔ |
| Nachricht 23:38 erstellt, Später senden 23:52 | iPad-Metadaten R3 | ✔ |
| Greta, Aaron, Joy auf dem Dach | Joys Video 23:34–23:41, Aussagen R1 | ✔ |
| Kevin 23:31–23:42 weg, Claudia allein | Greta/Kevin R1, Claudia R3 | ✔ |
| Nachricht nützt nur jemandem mit Alibi um 23:52 / „Joy, lies mal vor!“ | Joy R2 | ✔ (starkes Argument) |
| Batterie um 19:40 hochgetragen | Aaron R3 | ⚠ nur „sie“ – mehrdeutig, siehe Fix F1 |
| Batterie um 22:50 in der Garderobe | Fotostreifen R3 | ✔ |
| Motiv Datenbank / 0:01 | Rede-Notiz R2 | ✔ |
| „folgte ihm ins Büro, es kam zum Streit“ | Puls steigt ab 23:32 (Kevin ab 23:31 unten) | ✔ – wird in der Lösung aber nicht benannt, siehe O1 |
| „wischte den Griff ab“ | KTU R2 (oberer Griff abgewischt) | ✔ (nicht Kevin-spezifisch, okay) |
| „kippte das Fenster“ | **kein Hinweis**, dass das Fenster vorher zu war oder dass der Täter es öffnete | ✘ siehe F2 |
| „plante die Nachricht“ | Metadaten + nur Kevin/Claudia im Loft | ✔ |
| Krawuttke schob die Tür auf | Claudia R3, Glitzer im Fell | ✔ |
| Aaron: danach lebte Leander noch | Aaron reicht um 23:26 Wasser, Joy 23:20–23:26 im Büro | ✔ |
| Claudia schlief wirklich | Charakter, Fotostreifen, Titanic-Anekdote | ✔ (weich, aber fair) |

### Widersprüche / Unklarheiten bei Zeiten, Orten, Wissen

1. **Aaron R3 (auf Nachfrage): „Kevin. Er hat *sie* um 19:40 allein hochgetragen …“** – ohne die Frage am Tisch liest man „sie“ leicht als die *Kettlebell* (die Greta laut R2 selbst hochgetragen hat → scheinbarer Widerspruch, oder falsche Fährte gegen Kevin über die Tatwaffe). **Mittel.**
2. **Greta R1, Zeile „(auf Nachfrage) Die Bürotür stand halb offen, drinnen redeten Leander und Aaron sehr laut …“** steht direkt unter ihrer 23:54-Aussage und wirkt, als sei sie gegen 23:55 vorbeigegangen. Aaron war da aber bis 23:57 auf dem Dach → Gruppe hält das für eine Lüge Gretas, bis sie den Streit (23:08–23:18) zurückrechnet. Dasselbe in R2: zwei Nachfrage-Antworten zu zwei verschiedenen Vorbeigängen ohne Uhrzeit. **Leicht bis mittel** (verwirrt, ist aber auflösbar).
3. **Kevin R1: „Von 23:42 bis 0:10 durchgehend auf dem Dach“** und gleichzeitig „Um 0:10 hast du Leander untersucht“; gefunden wurde er um 0:09. **Leicht** (Minuten-Unschärfe).
4. **Loses Ende 0:01-Sprachnachricht:** Die Rede-Notiz sagt, sie „geht um 0:01 an deine Dienststelle“. Ging sie raus? Hat Kevin sie gelöscht? Weder Tisch noch Lösung sagen etwas. Aufmerksame Spieler fragen genau das. **Leicht bis mittel.**

Keine harten Widersprüche bei den Kernzeiten (23:28 / 23:31 / 23:37 / 23:38 / 23:42 / 23:52 / 0:03 / 0:06 / 0:09) – die tragen.

### Wird jede Lüge widerlegt?

- Kevin R2 „Kofferraum klemmte“ → widerlegt (Fotostreifen, Aaron R3) ✔
- Kevin R2 „um 23:52 lebte er ja noch“ → widerlegt (Smartwatch, Metadaten) ✔
- **Kevin R3 „Unten im Hof trotzdem – frische Luft, Telefonat mit deiner Mutter in Zürich“ → NICHT widerlegt.** Das ist die letzte Lüge der Täterperson und bleibt am Tisch stehen. Man kann sie nur indirekt ausschließen (jemand muss um 23:38 am iPad gewesen sein). **Mittel** – siehe F3.
- Kevin R3 „Bürotür war zu, direkt zur Wohnungstür“ → nur indirekt widerlegt (wie oben). Okay, wenn F3 umgesetzt ist.
- Gretas Blech-Ausrede, Aarons Bad-Zeit, Joys Profil, Claudias Katze → alle durch Geständnisse in R3 aufgelöst ✔

### Fair und eindeutig?

Fair: ja. Eindeutig: weitgehend – Claudia lässt sich nur über „Wem nützt die geplante Nachricht?“ und die Batterie-Lüge ausschließen, nicht über einen harten Beweis. Das ist für ein Familienspiel gut so (echte Alternative bis zuletzt), solange F3 Kevins letzte Lüge sauber widerlegt.

### Aha-Moment?

Ja. „Später senden“ + Puls-Stopp um 23:37 kippt die ganze Zeitleiste, und der Rückblick „Kevin hat Joy die Nachricht vor der Kamera vorlesen lassen“ ist ein echter Moment zum Stöhnen. Die Fotobox-Batterie im Hintergrund ist ein sehr schönes zweites Aha.

### Feedback „nur ein Motiv, früh offensichtlich“

Vermieden. R1: drei Verdächtige mit Motiv, Täterperson auf Platz 4. R2: alle fünf mit Motiv, vier über 15 %. Erst R3 entscheidet.

---

## 4. Fix-Vorschläge

### Nötig (5)

**F1 – Aaron R3, Nachfrage-Antwort (Batterie)**
Alt: „Kevin. Er hat sie um 19:40 allein hochgetragen: „Meine Überraschung für Mitternacht.“ Wo er sie abgestellt hat, hast du nicht gesehen.“
Neu: „Kevin. Er hat den großen Batterie-Karton „Kreuzberger Nächte“ um 19:40 allein aus dem Auto hochgetragen: „Meine Überraschung für Mitternacht.“ Wo er ihn abgestellt hat, hast du nicht gesehen.“

**F2 – Fenster belegen (sonst Lösungssatz ohne Hinweis)**
Joy R1 oder R2, neue Nachfrage-Antwort: „(auf Nachfrage) Um 23:26, als ihr aus dem Büro gingt, war das Fenster zu. Leander hasst Zug: „Kälte ist was fürs Eisbad, nicht fürs Büro.““
Alternativ in der Lösung „kippte das Fenster“ streichen.

**F3 – Kevins letzte Lüge (Hof/Telefonat) widerlegen**
Beweise R3 ergänzen, z. B.:
„Kevins iPhone · Anrufliste: letzter Anruf 21:14 (Mama ❤️, 3 min). Zwischen 23:00 und 0:11 keine Anrufe.“
oder: „Hausflur-Bewegungsmelder Erdgeschoss/Hof: zwischen 23:20 und 23:55 keine Auslösung.“
Dann den Lösungsabsatz „Die Batterie-Lüge“ um einen Satz ergänzen: „Auch das Telefonat mit seiner Mutter gab es nicht – die Anrufliste ist leer.“

**F4 – Greta: Uhrzeiten zu den Tür-Beobachtungen**
- R1, Greta, Nachfrage-Antwort: „(auf Nachfrage) **Gegen 23:12, auf dem Weg vom Bad zurück,** stand die Bürotür halb offen, drinnen redeten Leander und Aaron sehr laut. Die Kettlebell stand noch mit Schleife auf dem Sideboard.“
- R2, Greta, erste Nachfrage-Antwort: „(auf Nachfrage) **Um 23:55 und um 0:03:** angelehnt, nicht ganz zu …“
- R2, Greta, zweite Nachfrage-Antwort: „(auf Nachfrage) **Um 23:12:** Aaron brüllte …“
(Dazu prüfen, dass Gretas Aufenthalt zwischen 22:50 und 23:25 nirgends anders festgelegt ist.)

**F5 – Loses Ende 0:01-Sprachnachricht schließen**
Entweder Beweise R3, iPad-Metadaten ergänzen:
„Mail-App: Entwurf an kapo-zh mit Anhang „Sprachmemo_14-09.m4a“, geplant 0:01 – **gelöscht 23:38:31**.“
(macht Kevin noch klarer; dann ggf. Claudia ein zusätzliches Indiz geben, damit sie Alternative bleibt)
oder nur in der Lösung ergänzen: „Die für 0:01 geplante Mail mit der Sprachnachricht löschte er gleich mit – deshalb ist sie nie in Zürich angekommen.“ (Zweite Variante empfohlen, hält die Schwierigkeit.)

### Optional (3)

- **O1 – Lösung:** den Puls-Hinweis ausdrücklich nennen: „Leanders Puls steigt ab 23:32 – genau eine Minute, nachdem Kevin das Dach verlassen hat. Bei Claudia, die nebenan schlief, hätte es keinen Grund für einen plötzlichen Streit gegeben.“
- **O2 – Kevin R1:** „Von 23:42 bis **0:09** durchgehend auf dem Dach … Um **0:09** bist du auf Aarons Ruf runter, um 0:10 hast du Leander untersucht.“
- **O3 – Schwierigkeit halten:** Kevin gesteht die Batterie in R3 selbst. Wer es schwerer will, lässt ihn in R3 bei „Kofferraum klemmte“ bleiben und überlässt die Widerlegung komplett dem Fotostreifen + Aaron. Dann steigt der Anteil für Claudia am Ende etwas, und der Aha-Moment liegt stärker bei der Gruppe.

---

## 5. Kurzfazit

- Tipp korrekt, Kernlogik trägt, Aha-Moment vorhanden.
- Feedback vom letzten Spiel umgesetzt (mehrere Motive, Täterperson nicht früh offensichtlich).
- 4 Unklarheiten (keine schweren), 1 nicht widerlegte Lüge, 1 Lösungssatz ohne Hinweis.
- Schwierigkeit: 5/10.
- Nötige Fixes: 5 (F1–F5), optional: 3.
