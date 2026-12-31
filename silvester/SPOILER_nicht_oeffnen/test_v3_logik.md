# Testbericht V3 – Logik, Fairness, Spielbarkeit
Testperson: „normale Familie“, rätselt gemeinsam. Gelesen in dieser Reihenfolge: motive_runde1–3, tisch_runde1–3, danach `umschlaege.html` ab dem Etikett „LÖSUNG“.

> **Ehrlicher Hinweis zum Ablauf:** Mein `grep` nach dem Etikett „LÖSUNG“ in `umschlaege.html` hat eine ganze HTML-Zeile ausgegeben, in der zufällig auch die Runde-3-Karten (Pflicht, Nachfrage, Ziele, Status) standen. Das war **nach** allen Ranglisten, hat also keine Wertung beeinflusst. Ein paar Beobachtungen unten (Kevins Spielhinweis, Gretas Ziel) stammen von dort.

---

## 1. Motiv-Test (nur motive_runde*.md)

| | Greta | Aaron | Kevin | Joy | Claudia | ≥ 15 % |
|---|---|---|---|---|---|---|
| **R1** | 30 | 30 | 5 | 30 | 5 | **3** |
| **R2** | 20 | 25 | 15 | 13 | 27 | **4** |
| **R3** | 15 | 22 | 28 | 8 | 27 | **4** |

- R1: drei gleich starke, klar benannte Motive, gut. Kevin und Claudia sind „leer“, das macht sie verdächtig *weil* sie leer sind. Gewollt, okay.
- R2: Claudias Motiv ist das stärkste (live öffentlich bloßgestellt, Unschuld nicht beweisbar). Kevins Motiv wirkt durch „hätte sich selbst belastet“ und „nie angekommen“ abgeschwächt. **Gut gemacht.**
- R3: Kevins Motiv wird scharf („tatsächlich 0:01 geplant“) und liegt dann knapp vor Claudia. Joys Motiv ist durch die Anwältin praktisch erledigt.
- **Feedback aus dem letzten Spiel umgesetzt:** Alle fünf haben ein echtes Motiv. Nach R2 liegt die Täterperson im Motiv-Test nur auf Platz 4.

## 2. Tisch-Test (tisch_runde*.md, Rangliste vor dem Weiterlesen)

| | Greta | Aaron | Kevin | Joy | Claudia | ≥ 15 % |
|---|---|---|---|---|---|---|
| **R1** | 24 | 26 | 18 | 12 | 20 | **4** |
| **R2** | 15 | 15 | 27 | 13 | 30 | **4** |
| **R3** | 1 | 1 | 90 | 1 | 7 | **1** |

**R1:** Aaron (Schredder, Streit, Bad gegenüber vom Büro) und Greta (Kettlebell-Anhänger, 10 Minuten weg, „Blech fallen gelassen“) liegen vorne. Claudia hat kein Alibi und der Satz „noch was zu besprechen“ deutet etwas an. Kevin fällt durch seine 11 Minuten „Batterie holen“ und durch seinen Gang durch den Flur leicht auf.

**R2:** Die Nachricht von 23:52 kam vom iPad. Damit kippt das ganze Zeitgerüst. Wer vom 23:52-Alibi profitiert, ist sofort verdächtig, also Kevin („Joy, lies mal vor!“, „Zum Glück haben wir die Nachricht von 23:52“). Gleichzeitig ist Claudia die einzige Person, die zur fraglichen Zeit unten war. Dazu kommen das Tür-Klappen um 23:48 und das stärkste Motiv. **Claudia liegt knapp vor Kevin.** Die Regel ist eingehalten: Die Täterperson liegt nicht allein vorne.

**R3:**
- **Muss man kombinieren?** Ja, und zwar sauber vierstufig. (a) Die Smartwatch legt den Tod auf 23:37 fest. (b) Joys Video von 23:34 bis 23:41 entlastet Greta, Aaron und Joy, übrig bleiben Kevin und Claudia. (c) Die um 23:38:31 gelöschte Mail mit dem Sprachmemo verbindet die Tat mit Kevins Motiv. (d) Fotobox 22:50 und Aarons Aussage über 19:40 widerlegen die Geschichte vom Kofferraum. Keiner dieser Hinweise reicht allein.
- **Ist man am Ende sicher?** Zu etwa 90 %. Der Rest bleibt, weil Claudia kein hartes Alibi hat. Leons ungelesene Nachricht ist nur weich, und die Lücke beim Batterie-Karton ist noch offen (siehe N3).
- **Gibt es bis R3 eine echte Alternative?** Ja, Claudia. Sie fällt erst durch das Argument „Wem nützt die falsche Uhrzeit?“ und durch die gelöschte Kevin-Mail heraus. Sehr gute Falle.

## 3. Ergebnis
- **Tipp: Kevin. Getroffen: ja.**
- Sicherheit am Ende: 90 %.

---

## 4. Logikprüfung (streng)

### 4.1 Stützt sich jeder Satz der Lösung auf einen Hinweis am Tisch?
| Satz der Lösung | Gedeckt durch | Status |
|---|---|---|
| Tod 23:37, Puls steigt ab 23:32 | Smartwatch R3 | ✔ |
| Nachricht erstellt 23:38, geplant 23:52 | iPad-Metadaten R3 | ✔ |
| Greta/Aaron/Joy um 23:38 auf dem Dach | Aussagen R1, Joy-Video R3 | ✔ |
| Mail 0:01 gelöscht 23:38:31 | iPad R3 | ✔ |
| Täterwissen „nie in Zürich angekommen“ | Kevin R2 | ⚠ Formulierung mehrdeutig (N2) |
| Kevin profitiert von 23:52 („Joy, lies mal vor“) | Joy R2 | ✔ |
| Claudia nützt die falsche Uhrzeit nichts | Ableitung | ✔ |
| Leon 23:36 erst 0:07 gelesen | Claudia R3 | ✔ (weich, als Zusatz okay) |
| Batterie 19:40 hoch, 22:50 in der Garderobe | Aaron R3, Fotobox R3 | ⚠ Lücke 22:50–23:31 (N3) |
| „Kevin folgte Leander ins Büro. Leander wollte die Mail um 0:01 abschicken“ | Rede-Notiz R2 | ⚠ Woher wusste *Kevin* von 0:01? (O3) |
| Schleife abgerissen, Griff abgewischt | Tatort R1, KTU R2 | ✔ |
| „kippte das Fenster … so fühlte sich die Hand eiskalt an“ | Joy R1 (Fenster zu), Claudia R1 | ✖ **Tat-Logik fehlt** (N1) |
| Katze schob die Tür auf, Glitzer im Fell | Claudia R3, Aaron R2 | ✔ |
| Tür-Klappen 23:48 = Luftzug | Joy R2, Aaron R3 (Tür bewegt sich im Luftzug) | ✔ |

### 4.2 Wird jede Lüge widerlegt?
- R1 „Ich hol die Batterie aus dem Auto“: als *Zitat* formuliert, also keine Lüge in R1. Sauber gelöst.
- R2 „Kofferraum klemmte“ / R3 „Batterie lag im Kofferraum“: widerlegt durch Fotobox und Aaron, mit Lücke (N3).
- R2 „Um 23:52 lebte er ja noch“: widerlegt durch Smartwatch und Metadaten. ✔
- R2 „Nachricht nie in Zürich angekommen“: soll Täterwissen sein. Funktioniert nur, wenn eindeutig die 0:01-Mail gemeint ist (N2).
- R3 „Bürotür zu, direkt zur Wohnungstür“: nicht widerlegt, aber auch nicht nötig. Akzeptabel.

### 4.3 Widersprüche: Zeiten, Orte, Wissen, Wortwahl
1. **Fenster-Motivation (mittel, Logik):** Ein gekipptes Fenster lässt den Körper *schneller* auskühlen. Dadurch wirkt der Tod *früher*, und genau das wollte Kevin verschleiern. So wie die Lösung den Satz formuliert, wäre das Kippen für Kevin kontraproduktiv. Pfiffige Spieler merken das, und das Motiv wird unglaubwürdig. Die eigentliche kriminalistische Logik („Auskühlung wird unberechenbar, keine Todeszeit über die Temperatur“) steht nur indirekt in Kevins R2-Aussage, nicht in der Lösung.
2. **Täterwissen mehrdeutig (mittel, Wortwahl/Wissen):** In Kevins R2-Satz „die Sache ist erledigt – die Nachricht ist nie in Zürich angekommen“ klingt „die Sache“ nach September. Man kann das als „Leander hat sie bisher nie geschickt“ lesen. Außerdem könnte Kevin theoretisch nach 0:01 einen Kollegen gefragt haben. Der Aha-Effekt „Woher wusste er das?“ hängt an diesem Satz und ist dadurch angreifbar.
3. **Batterie-Lücke (mittel, Zeit):** Die Fotobox zeigt den Karton um 22:50. Kevin könnte improvisieren: „Den habe ich um 23 Uhr wieder ins Auto gebracht.“ Kein Beweis widerspricht dem. Seine Karte verbietet nur, Beweisen zu widersprechen, und das tut er damit nicht.
4. **„unterer Griff“ / „oberer Griff“ (leicht, Wortwahl):** Eine Kettlebell hat *einen* Griff(bügel) plus Kugel. „Unterer Griff“ gibt es nicht. Sportbegeisterte am Tisch (Greta mit HYROX, Kevin, Claudia mit Kraftsport) stolpern sofort darüber.
5. **Wissen „iPad offen“ (leicht, Wissen):** Joys R3-Antwort zählt auf, wer wissen konnte, dass das iPad offen war: „alle, die heute im Büro waren“ und „wer im Kinoraum lag“. Kevin gehört zu keiner der beiden Gruppen. Gretas Ziel lautet „Finde heraus, wer wissen konnte …“. Das kann Kevin *fälschlich entlasten*. Die Lösung klärt den Punkt nicht.
6. **Claudia R2 (sehr leicht, Zeit):** „Du bist mit klopfendem Herzen in den Kinoraum …“ nach der Karte um 22:40. Um 22:50 sitzt sie aber in der Fotobox. Den Fragetext habe ich nicht gesehen, eventuell ist das unproblematisch.

**Summe: 3 mittel, 2 leicht, 1 sehr leicht. Kein schwerer Fehler, der die Lösung kippt.**

### 4.4 Fair und eindeutig?
Ja. Kevin ist der Einzige, dem die geplante Nachricht ein Alibi verschafft und dem die gelöschte Mail nützt. Seine Batterie-Geschichte ist nachweislich falsch. Claudia wird logisch ausgeschlossen, nicht nur weil sie „nett“ ist. Nach N1 bis N3 ist die Lösung wasserdicht.

### 4.5 Aha-Moment?
**Ja, ein starker sogar.** „Später senden“ kippt die Zeit, und der Batterie-Karton steht unscheinbar im Hintergrund des Fotobox-Bilds. Die Katze mit dem Glitzer ist ein schöner Lacher.

### 4.6 Offene Handlungsenden
- Claudias 14.400 € und die gefälschte Quittung: Die Lösung entlastet sie nicht ausdrücklich. Wo ist das Geld? → O5
- Gretas HYROX: Leander war ihr eingetragener Partner. Das ist eine schöne Pointe, wird aber nicht aufgelöst. → O5
- Warum Kevin um 23:31 entschlossen ins Büro ging, also woher er von 0:01 wusste. → O3
- Jule und das Haus, Aarons Rechte, Joys Firma: ausreichend geschlossen.

### 4.7 Zu offensichtlich?
In R2 geben Kevins „Zum Glück haben wir die Nachricht von 23:52“ und Joys „Joy, lies mal vor!“ zusammen ein recht deutliches Signal. Das lässt sich noch vertreten, weil Claudia parallel stärker belastet wird. Für erfahrene Krimi-Fans kann man aber leicht abschwächen (O4).

---

## 5. Fixes

### Nötig (4)
**N1 – Lösung, Absatz „Die Tat“:** Den Satz
> „… und kippte das Fenster, das um 23:26 noch zu war (Joy) – so fühlte sich die Hand später „eiskalt“ an.“

ersetzen durch:
> „… und kippte das Fenster, das um 23:26 noch zu war (Joy). Als Polizist wusste er: Bei −4 °C und offenem Fenster kühlt ein Körper so unberechenbar aus, dass niemand mehr über die Temperatur sagen kann, ob jemand um 23:37 oder um 23:52 gestorben ist („Nach Gefühl lässt sich die Todeszeit nicht bestimmen“). Dann zählte nur noch die Nachricht. Seine Rechnung hätte aufgehen können, ohne Leanders Smartwatch.“

**N2 – Kevin R2, Nachfrage (und motive_runde2 / Kevin):** Ersetzen durch
> „… Aber die Sache ist erledigt – um 0:01 ist in Zürich nichts angekommen, die Mail ist nie rausgegangen. Und sie hätte ihn ja selbst belastet.“

In `motive_runde2.md` analog: „Kevin sagt, die Mail sei um 0:01 nie rausgegangen.“
Zusätzlich in „Was jetzt passiert“ (Einführung) ergänzen: „Um 0:20 hat die Kommissarin alle Handys eingesammelt.“ Und in der Lösung: „Sein Handy lag seit 0:20 bei der Polizei – niemand konnte ihm aus Zürich Bescheid geben.“

**N3 – Batterie-Lücke schließen:** Greta R3, neue „Nur wenn man dich fragt“-Info:
> *„Stand der Batterie-Karton noch an der Garderobe, als du aufs Dach gingst?“* → „Ja. Um 23:24 bin ich daran vorbei, ich habe noch meinen Schal daneben gehängt.“

Wer fragt: Joy, deren Ziel „ob die Geschichte vom klemmenden Kofferraum stimmen kann“ dazu passt. Lösung ergänzen: „… und um 23:24 stand er laut Greta immer noch dort.“

**N4 – Kettlebell-Wortwahl:** Überall „oberer Griff“ durch „Griffbügel“ ersetzen. KTU R2 so formulieren:
> „Fingerabdrücke von Greta an der Kugel und an den seitlichen Griffhörnern. Griffbügel oben: mit Stoff abgewischt, keine Abdrücke.“

Greta R1: „… die goldene Schleife fest um den Griffbügel geknotet.“

### Optional (5)
- **O1 – Claudia R2, Nachfrage:** „Nach dem Fotobox-Foto mit Greta bist du mit klopfendem Herzen in den Kinoraum …“, damit es zum Streifen von 22:50 passt.
- **O2 – Lösung, nach „Die Tat“:** „Dass das iPad offen war, musste Kevin nicht vorher wissen: Es lag entsperrt vor ihm, die Playlist lief.“ Das verhindert die Scheinentlastung durch Joys R3-Antwort und Gretas Ziel.
- **O3 – Kevins Vorwissen:** z. B. Joy R1 oder Greta R1, neue Nachfrage-Info: „Beim Raclette hat Leander Kevin etwas ins Ohr geflüstert und auf die Uhr getippt. Kevin hat danach sein Glas nicht mehr angerührt.“ Lösung: „… Leander hatte ihm beim Raclette die 0:01 angekündigt.“
- **O4 – Kevin R2 entschärfen:** „Zum Glück haben wir die Nachricht von 23:52“ ersetzen durch „Da müssen wir uns auf die Handydaten verlassen.“ So bleibt der Hinweis drin, wirkt aber weniger plump.
- **O5 – Epilog-Zeilen in der Lösung:** „Auf Leanders Konto finden sich die 14.400 € – Claudias Verein bekommt sein Geld zurück.“ / „Greta läuft den HYROX jetzt doch – mit Aaron? Nein. Allein. Und schneller als je geplant.“

---

## 6. Kennzahlen
- Personen ≥ 15 %: Motiv R1/R2/R3 = 3 / 4 / 4; Tisch R1/R2/R3 = 4 / 4 / 1
- Täterperson: Motiv-Test Platz 4–5 (5 %), Platz 4 (15 %), Platz 1 (28 %). Tisch-Test Platz 4 (18 %), **Platz 2 (27 %) – in R2 nicht allein vorne**, Platz 1 (90 %)
- Lösung getroffen: ja · Sicherheit: 90 %
- Widersprüche: 6 (3 mittel, 2 leicht, 1 sehr leicht), kein schwerer
- Aha-Moment: ja
- Schwierigkeit: 6/10
- Fixes: 4 nötig, 5 optional
