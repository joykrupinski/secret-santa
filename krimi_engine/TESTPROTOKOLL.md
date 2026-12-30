# Testprotokoll

Die Blindtests vom letzten Mal haben zu viel gesehen. Die Tester lasen alle Umschläge und spielten eine „perfekte“ Gruppe, die jede Frage stellt. Dabei fiel nicht auf, dass Infos nie zur Sprache kommen und dass nur der Täter ein Motiv hatte. Deshalb gibt es jetzt drei getrennte Tests. Kein Tester liest die `fall.json` oder die Umschläge, alle arbeiten nur mit den Exporten von `krimi.py export`.

Reihenfolge: `check` → `build` → `export` → Test 1–3 → Fixes → noch einmal `check`/`build`.

## Test 1: Motiv-Test (schnell, wichtigster Test)
Der Tester bekommt nur `motive_runde1.md`, `motive_runde2.md` und `motive_runde3.md`, in dieser Reihenfolge und ohne Indizien.
- Frage: „Wer war es, wenn du nur nach Motiven gehst? Gib Prozente für alle.“
- **Bestanden**, wenn nach Runde 2 mindestens 3 Personen bei ≥ 15 % liegen und die Täterperson nicht allein vorne liegt (sie liegt höchstens gleichauf).

## Test 2: Tisch-Test (realistische Gruppe)
Der Tester bekommt `tisch_runde1.md`, dann `tisch_runde2.md`, dann `tisch_runde3.md`. Er notiert nach jeder Runde eine Rangliste mit Prozenten, **bevor** er die nächste Datei öffnet.
- Er spielt eine **normale Familie**: Sie wägt Motive und Indizien gemeinsam ab und denkt nicht jede Kombination durch.
- **Bestanden**, wenn:
  - nach R1 die Täterperson nicht auf Platz 1 liegt,
  - nach R2 2–3 echte Kandidaten übrig sind und die Täterperson höchstens gleichauf vorne liegt,
  - nach R3 die Lösung eindeutig ist und sich mit 2–3 Sätzen begründen lässt.
- Zusätzlich meldet er Widersprüche bei Zeiten, Orten und Wissen sowie unklare Stellen.

## Test 3: Lösungs- und Logik-Test
Erst danach bekommt ein Tester die Lösungsseite und `tisch_runde3.md`.
- Er prüft, ob sich jeder Satz der Lösung auf einen Hinweis am Tisch stützt.
- Er prüft, ob jede Lüge der Täterperson widerlegt wird und ob es Logiklöcher gibt.

## Berichtsregel (Spoilerschutz)
Spielt die Auftraggeberin mit, dürfen die Abschlussberichte an den Koordinator **keine Namen** in Ranglisten enthalten. Erlaubt sind nur Zahlen, z. B. „Täterperson nach R2: Platz 2, 30 %“, „3 Kandidaten über 15 %“, „2 kleine Widersprüche“. Details landen in `SPOILER_nicht_oeffnen/test_*.md`.
