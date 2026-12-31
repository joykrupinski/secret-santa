#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Erzeugt fall.json für „Der letzte Countdown“ (SPOILER)."""
import json, os

T = "Kevin"
HIER = os.path.dirname(os.path.abspath(__file__))

def P(i, t): return {"id": i, "text": t}
def Fq(i, t, s, an): return {"id": i, "text": t, "stichwort": s, "wegweiser_an": an}
def Z(t, *d): return {"text": t, "durch": list(d)}

meta = {
    "titel": "Der letzte Countdown",
    "untertitel": "Ein Silvester-Krimidinner über den Dächern von Kreuzberg",
    "anlass": "Silvester 2026",
    "gaenge": ["Vorspeise", "Hauptgang", "Dessert"],
    "farben": {"haupt": "#1f2a5a", "akzent": "#b08a2e", "linie": "#d8c48f"},
    "ornament": "✦",
    "polizei": "LKA Berlin · Mordkommission 3",
    "aktenzeichen": "MK3-3112-2026",
    "tat": "des Mordes an Leander Voss",
    "haftbefehl_felder": ["Beschuldigte Person", "Motiv – warum?", "Wann starb Leander wirklich – und wie?", "Wichtigster Beweis"],
    "awards": ["Goldene Lupe (beste Ermittlung)", "Goldene Wunderkerze (beste Schauspielleistung)",
               "Goldener Berliner (beste Ausrede)", "Goldene Kettlebell (härteste Befragung)"],
    "gute_fragen": "Wo warst du zwischen 23:30 und 0:09? Wer kann das bezeugen? Was hast du im Flur gesehen? "
                   "Was stand auf deiner Rede-Karte? Wer wusste, dass das Büro-iPad keinen Code hat?",
    "grundriss_titel": "Dachloft Voss · 5. OG und Dachterrasse",
}

spieler = [
    {"name": "Greta", "rolle_titel": "Die Nachbarin von unten",
     "teaser": "Backt die besten Berliner im Haus, trainiert für HYROX – und sucht noch immer einen Partner."},
    {"name": "Aaron", "rolle_titel": "Der Drehbuchautor",
     "teaser": "Kurz vor dem Durchbruch. Die Hauptrolle ist im Kopf längst besetzt."},
    {"name": "Kevin", "rolle_titel": "Der Polizist ohne Dienst",
     "teaser": "Müsste eigentlich ermitteln. Ist heute aber nur Gast – und genauso verdächtig."},
    {"name": "Joy", "rolle_titel": "Die Gründerin",
     "teaser": "Ihr Start-up plant Reisen per KI. Ihr Liebesleben plant leider niemand."},
    {"name": "Claudia", "rolle_titel": "Die Kassenwartin",
     "teaser": "Ehrenamt, Tennis, Wandern – und ein Film, bei dem sie wach bleibt? Selten."},
]

opfer = {"name": "Leander Voss", "rolle_titel": "In Gedenken",
         "teaser": "Gym-König, Filmproduzent, Investor, Hausbesitzer. Gefunden um 0:09."}

grundriss = """<svg class='plan' viewBox='0 0 600 650' xmlns='http://www.w3.org/2000/svg' font-family='Inter, sans-serif' style='height:195mm'>
<style>.r{fill:#fff;stroke:#1f2a5a;stroke-width:3}.t{font-size:17px;fill:#1f2a5a;font-weight:700;text-anchor:middle}.s{font-size:12.5px;fill:#555;text-anchor:middle}.g{fill:#f6f0dc;stroke:#b08a2e;stroke-width:3}</style>
<text x='300' y='26' class='t' style='font-size:19px'>DACHTERRASSE (über Wendeltreppe)</text>
<rect x='60' y='38' width='480' height='120' class='g'/>
<text x='300' y='80' class='t'>Raclette-Ofen · Wachsgießen · Feuerwerk</text>
<text x='300' y='102' class='s'>Sektkühler, Wunderkerzen-Eimer, Feuerschale</text>
<circle cx='510' cy='70' r='18' class='r'/><text x='510' y='75' class='s'>↓</text>
<text x='300' y='145' class='s'>einziger Zugang: Wendeltreppe hinunter in den Wohnbereich</text>
<text x='300' y='196' class='t' style='font-size:19px'>DACHLOFT · 5. OBERGESCHOSS</text>
<rect x='20' y='210' width='560' height='420' class='r' style='fill:#fbfaf6'/>
<rect x='300' y='210' width='280' height='230' class='r'/><text x='420' y='330' class='t'>Wohnbereich</text><text x='420' y='352' class='s'>lange Tafel · Fotobox</text>
<circle cx='530' cy='262' r='34' class='r'/><text x='530' y='258' class='s' style='font-size:11px'>Wendel-</text><text x='530' y='272' class='s' style='font-size:11px'>treppe ↑</text>
<rect x='300' y='440' width='280' height='190' class='r'/><text x='440' y='530' class='t'>Küche</text><text x='440' y='552' class='s'>Kühlschrank, Raclette-Vorräte</text>
<rect x='20' y='210' width='170' height='150' class='r'/><text x='105' y='278' class='t'>Büro</text><text x='105' y='298' class='s'>Leander · Schreibtisch</text><text x='105' y='315' class='s'>iPad · Aktenvernichter</text><text x='105' y='332' class='s'>Fenster zum Hof</text>
<rect x='20' y='360' width='170' height='130' class='r'/><text x='105' y='420' class='t'>Kinoraum</text><text x='105' y='440' class='s'>Sofa · Beamer</text>
<rect x='190' y='210' width='110' height='420' class='r' style='fill:#f3f1ea'/><text x='245' y='420' class='t' transform='rotate(-90 245 420)'>Flur</text>
<rect x='20' y='490' width='170' height='70' class='r'/><text x='105' y='532' class='t'>Bad</text>
<rect x='20' y='560' width='170' height='70' class='r'/><text x='105' y='592' class='t'>Garderobe</text><text x='105' y='612' class='s'>Jacken, Taschen</text>
<rect x='200' y='600' width='90' height='30' style='fill:#1f2a5a'/><text x='245' y='620' class='s' style='fill:#fff'>Wohnungstür</text>
<text x='245' y='646' class='s'>↓ Treppenhaus (Licht mit Bewegungsmelder) · 4. OG: Gretas Wohnung · Haustür</text>
</svg>"""

einfuehrung = [
"""<h1 class='title'>Der letzte Countdown</h1><p class='subtitle'>Silvester 2026 · Dachloft Voss · Kreuzberg</p>
<p><b>Leander Voss</b> hatte alles, was man in Berlin haben kann: drei Boutique-Gyms namens <i>VOSS ATHLETICS</i>, eine kleine Filmfirma, Anteile an einem halben Dutzend Start-ups – und ein ganzes Altbauhaus in der Wrangelstraße, oben drauf ein Dachloft mit Terrasse und Blick bis zum Fernsehturm. Ein Bensheimer Jung, der es geschafft hat, wie er gern betonte.</p>
<p>Zu Silvester lud er nur fünf Gäste ein. <i>„Kleines Dinner, nur die Liebsten“</i>, stand in der Einladung. Und: <i>„Um Mitternacht verkünde ich, was 2027 für jeden von euch bringt.“</i></p>
<p>Gekommen sind: <b>Greta</b>, die Mieterin aus dem 4. Stock, mit selbst gebackenen Berlinern und ihrer Mutter <b>Claudia</b>, die aus Köln zu Besuch ist und Leander aus dem Bensheimer Tennisverein kennt. <b>Aaron</b>, dessen Drehbuch Leanders Filmfirma unter Option hat, und sein Partner <b>Kevin</b>, Kriminalpolizist aus Zürich, der dank Leander seit Monaten gratis in allen VOSS-Studios trainiert. Und <b>Joy</b>, deren Start-up <i>Fernweh.ai</i> Leanders neuestes Investment ist.</p>
<p>Es gab Raclette, Sekt, Wachsgießen auf der Dachterrasse und <i>Dinner for One</i> im Kinoraum. Um <b>23:28</b> verabschiedete sich Leander ins Büro: <i>„Rede schreiben. Nicht stören bis zum Countdown!“</i> Um <b>23:52</b> schrieb er in die Gruppe: <i>„Komme gleich hoch.“</i></p>
<p>Er kam nicht. Um <b>0:09</b>, während über Kreuzberg noch die Raketen knallten, öffneten Aaron und Claudia die Bürotür. Leander Voss lag vor seinem Schreibtisch. Neben ihm: eine rosa Kettlebell mit goldener Schleife.</p>""",
"""<h2>Was jetzt passiert</h2>
<p>Es ist 0:45 Uhr. Die Mordkommission hat das Haus abgesperrt. Kommissarin <b>Ilka Brandauer</b> bittet alle fünf an die lange Tafel: <i>„Niemand geht nach Hause, bevor wir wissen, wer es war. Die Küche hat ja noch genug.“</i></p>
<p>Dann sieht sie Kevin an. <i>„Herr Kollege, ich weiß, Sie würden jetzt gern ermitteln. Heute sind Sie aber Gast. Und genauso verdächtig wie alle anderen.“</i> Kevin seufzt: <i>„Ich müsste eigentlich ermitteln.“</i> Aaron tätschelt ihm den Arm.</p>
<div class='doc'><div class='doc-head'>Was bisher feststeht</div><ul>
<li>Leander wurde im Büro mit einem schweren Gegenstand am Hinterkopf getroffen.</li>
<li>23:28 ging er ins Büro – 23:52 kam seine Nachricht „Komme gleich hoch“ – 0:09 wurde er gefunden.</li>
<li>Von der Dachterrasse führt nur die Wendeltreppe in den Loft. Wer das Dach verließ, kam durch den Wohnbereich.</li>
<li>Außer den fünf Gästen und Leander war in dieser Nacht niemand im Loft.</li>
</ul></div>
<h2>So wird gespielt</h2>
<p>Ihr spielt euch selbst – in einer etwas schärferen Version. Jede Runde öffnet ihr einen Umschlag mit eurem Wissen und einen Beweis-Umschlag für die Tischmitte. Erzählt eure <b>Pflicht</b>-Infos, stellt eure <b>Wegweiser-Fragen</b>, und wer gefragt wird, antwortet ehrlich. Nur eine Person darf ab Runde 2 lügen: die Person, die es getan hat. Sie weiß es selbst erst ab Runde 2.</p>
<p>Am Ende schreibt jede und jeder einen Haftbefehl. Erst dann wird die Lösung geöffnet. Und dann: Sekt, Countdown, 2027. Hoffentlich mit allen.</p>""",
]

beweise = {
"1": ["""<h2>Beweise Runde 1 · Der Tatort</h2>
<div class='doc'><div class='doc-head'>LKA Berlin · Tatortbefund · Büro, 5. OG · 0:52 Uhr</div><div class='protokoll'>
Opfer: Leander Voss, 44. Bauchlage vor dem Schreibtisch.<br>
Verletzung: stumpfe Gewalt, Hinterkopf. Ein Schlag.<br>
Tatwerkzeug: Kettlebell, 6 kg, rosa, neben dem Opfer.<br>
&nbsp;&nbsp;Goldene Schleife abgerissen, am Boden. Anhänger:<br>
&nbsp;&nbsp;„Auf gute Nachbarschaft! Deine Greta ✦“<br>
Fenster: gekippt. Außentemperatur −4 °C.<br>
Schreibtisch: iPad, entsperrt, Playlist „Silvester-KI-DJ“ läuft.<br>
&nbsp;&nbsp;Karteikasten „REDE 0:00 – 5 Karten“: nur 3 Karten darin.<br>
Aktenvernichter: frische Schnipsel, lesbar u. a.<br>
&nbsp;&nbsp;„OPTIONSVERTRAG … SCHLITTENHERZ … Autor: Aaron“<br>
iPhone des Opfers: Hosentasche, gesperrt, Display gesprungen.</div></div>
<div class='doc'><div class='doc-head'>Die drei Karten aus dem Karteikasten (Leanders Handschrift)</div>
<div class='handschrift'><b>AARON:</b> Gute Nachricht! Um 0:00 unterschreibe ich die Verlängerung. SCHLITTENHERZ wird Actionfilm – Englisch, Explosionen, Hauptrolle ein Wrestler. Herfurth? Nein. Dein Name im Abspann? Klein.</div>
<div class='handschrift'><b>GRETA:</b> Liebe Nachbarin, Eigenbedarf zum 31. März. Deine Küche wird meine Sauna fürs VOSS ROOFTOP GYM. Danke für drei Jahre Kuchen!</div>
<div class='handschrift'><b>JOY:</b> Fernweh.ai heißt ab 2. Januar VOSS TRAVEL. Ich wandle meine Anteile, dann gehören mir 51 %. Du darfst gern Praktikantin bleiben.</div></div>
<div class='doc'><div class='doc-head'>Gruppenchat „Silvester bei Leander 🎆“ (Ausdruck)</div><div class='chat'>
<div class='m'><small>Leander · 23:28</small>Ich verzieh mich ins Büro, Rede schreiben. NICHT STÖREN bis zum Countdown! 😎</div>
<div class='m'><small>Leander · 23:52</small>Komme gleich hoch. Holt schon mal den Champagner 🍾</div>
<div class='m r'><small>Joy · 23:53</small>🥂🥂🥂</div>
<div class='m r'><small>Aaron · 0:04</small>Leander?? Der Champagner wird warm</div>
</div></div>"""],
"2": ["""<h2>Beweise Runde 2 · Spuren und eine Rede</h2>
<div class='doc'><div class='doc-head'>Kriminaltechnik · Kurzbericht 2:05 Uhr</div><table class='log'>
<tr><td>Kettlebell</td><td>Fingerabdrücke von <b>Greta</b> an Kugel und unterem Griff. Oberer Griff: abgewischt, keine Abdrücke.</td></tr>
<tr><td>Aktenvernichter</td><td>Fingerabdrücke von <b>Aaron</b> am Einwurf.</td></tr>
<tr><td>Bürotür</td><td>Klinke: Abdrücke von Aaron, Joy, Claudia, Leander, Kevin (Kevin: Kollege hat um 0:10 Erste Hilfe geleistet).</td></tr>
</table></div>
<div class='doc'><div class='doc-head'>Auswertung Büro-iPad (kein Code, eingeloggt mit Leanders Apple-ID)</div><table class='log'>
<tr><td>23:52:00</td><td>iMessage an Gruppe „Silvester bei Leander 🎆“: „Komme gleich hoch …“<br>Gesendet von: <b>Leanders iPad (Büro)</b> – nicht vom iPhone.</td></tr>
<tr><td>Hinweis</td><td>Das iPhone lag in der Hosentasche. Wer die Nachricht schrieb, saß am Schreibtisch – oder hatte Zugriff auf das iPad.</td></tr>
</table></div>
<div class='doc'><div class='doc-head'>Notizen-App auf dem iPad · „Rede 0:00“ (Entwurf, zuletzt bearbeitet 22:55)</div>
<div class='handschrift'><b>CLAUDIA:</b> Liebe Kassenwartin! 18.400 € hat mein Charity-Lauf für den Kinder-Tennis Bergstraße e. V. gesammelt. Live auf Instagram verrate ich um Mitternacht, warum davon nur 4.000 € im Verein angekommen sind. Die Quittung trägt ja deine Unterschrift. 😉</div>
<div class='handschrift'><b>KEVIN:</b> Prost, Herr Kommissar! Deine Sprachnachricht vom 14. September – du weißt schon, die Sache mit der Datenbank – geht um 0:01 als Neujahrsgruß an deine Dienststelle in Zürich. Außer, du hilfst mir 2027 noch ein bisschen. 🎆</div>
<div class='handschrift'><b>AARON / GRETA / JOY:</b> siehe Karten.</div></div>"""],
"3": ["""<h2>Beweise Runde 3 · Die Daten der Nacht</h2>
<div class='doc'><div class='doc-head'>Smartwatch des Opfers · Herzfrequenz (Cloud-Sync 3:10 Uhr)</div><table class='log'>
<tr><td>23:28–23:31</td><td>78–84 bpm (Ruhe, Büro)</td></tr>
<tr><td>23:32–23:36</td><td>96–131 bpm (Aufregung)</td></tr>
<tr><td>23:37:12</td><td><b>letzte Messung: 148 bpm</b> – danach kein Puls mehr</td></tr>
</table><p class='small'>Rechtsmedizin: Todeszeit passt zu 23:37. Das gekippte Fenster ließ den Körper schneller auskühlen – nach Hautgefühl wäre die Zeit nicht zu bestimmen gewesen.</p></div>
<div class='doc'><div class='doc-head'>Büro-iPad · Metadaten der Nachricht „Komme gleich hoch“</div><table class='log'>
<tr><td>Erstellt</td><td><b>23:38:05</b> am Büro-iPad</td></tr>
<tr><td>Funktion</td><td><b>„Später senden“</b> – geplant für 23:52:00</td></tr>
<tr><td>Zugestellt</td><td>23:52:00 automatisch</td></tr>
</table></div>
<div class='doc'><div class='doc-head'>Smart-Home-Log · Treppenhauslicht (Bewegungsmelder)</div><table class='log'>
<tr><td>19:22–19:41</td><td>5. OG / Haustür – Ankunft der Gäste</td></tr>
<tr><td>23:15–23:53</td><td><b>keine Bewegung</b> auf keinem Stockwerk</td></tr>
<tr><td>23:54 / 0:03</td><td>5. OG → 4. OG und zurück</td></tr>
</table></div>
<div class='doc'><div class='doc-head'>Kriminaltechnik · Nachtrag 3:40 Uhr</div><table class='log'>
<tr><td>Kettlebell</td><td>Am oberen Griff: schwarze <b>Neoprenfasern</b>, wie von Trainingshandschuhen.</td></tr>
<tr><td>Wunderkerzen-Eimer</td><td>Angekohlter Karteikarten-Rest, Leanders Schrift: „… ÜRICH … Datenb…“</td></tr>
</table></div>"""],
}

loesung = ["""<div class='reveal'>Kevin</div>
<h2>Was wirklich geschah</h2>
<p>Leander starb nicht nach 23:52, sondern um <b>23:37</b> – die Smartwatch zeigt den letzten Puls. Die Nachricht „Komme gleich hoch“ hat er nie geschrieben: Sie wurde um <b>23:38</b> auf dem Büro-iPad erstellt und mit „Später senden“ auf 23:52 geplant. Der Mörder stand also um 23:38 im Büro.</p>
<p>Um diese Zeit filmte Joy sich, Greta und Aaron beim Wachsgießen auf dem Dach (23:34–23:41). Claudia lag laut Schlaftracker im Tiefschlaf. Nur <b>Kevin</b> fehlte – von 23:31 bis 23:42, angeblich „am Auto“. Doch Aaron hatte den Autoschlüssel, die Batterie stand seit 19:40 in der Garderobe, und das Treppenhauslicht hat zwischen 23:15 und 23:53 niemanden gesehen. Kevin hat den Loft nie verlassen.</p>
<p><b>Motiv:</b> Im September hatte Kevin für Leander in der Zürcher Polizeidatenbank nachgesehen – ein schweres Dienstvergehen. Leander hatte die Sprachnachricht gespeichert. Um 23:29 bestellte er Kevin ins Büro, verlangte eine zweite Abfrage und drohte, die Nachricht um 0:01 nach Zürich zu schicken.</p>
<p><b>Die Tat:</b> Kevin zog seine Neopren-Handschuhe an, weil er Leanders Handy durchsuchen wollte. Als Leander lachte, griff er zur Kettlebell auf dem Sideboard und schlug zu (23:37, Neoprenfasern am Griff). Das iPhone war gesperrt. Also plante er auf dem iPad die Nachricht für 23:52, kippte das Fenster, um die Todeszeit zu verwischen – ein Polizisten-Trick –, nahm seine Rede-Karte mit und holte die Batterie aus der Garderobe. Um 0:00:40 verbrannte er die Karte mit der Wunderkerze (Joys Video, Rest im Eimer).</p>
<h2>Die falschen Fährten</h2>
<p><b>Greta:</b> Die Kettlebell war ihr Geschenk, ihre Abdrücke stammen vom Einpacken. Um 23:54 holte sie Berliner und aß heimlich drei. <b>Aaron:</b> schredderte um 23:16 nur seinen Vertrag, Leander lebte danach noch; im Bad sprach er um 23:57 alle Rollen einer Szene ein. <b>Joy:</b> kannte das iPad, stand aber um 23:38 vor ihrer eigenen Kamera. <b>Claudia:</b> schlief, wie bei jedem Film. Das Fauchen und die offene Bürotür gehen auf ihre Katze.</p>"""]

personen = {}

# ------------------------------------------------------------------ GRETA
personen["Greta"] = {
 "motiv": {"text": "Leander will Gretas Wohnung im 4. OG zum 31. März per Eigenbedarf kündigen, um sein VOSS ROOFTOP GYM zu vergrößern. Die Kündigung wollte er am 2. Januar einwerfen. Erbin ist seine Schwester Jule, die den Mietern versprochen hat: keine Entmietung. Mit Leanders Tod bleibt Greta.",
           "oeffentlicher_text": "Leander wollte Greta zum 31. März aus ihrer Wohnung werfen (Eigenbedarf, seine Rede-Karte). Seine Erbin, Schwester Jule, hat den Mietern versprochen, niemanden zu entmieten. Mit seinem Tod darf Greta bleiben.",
           "staerke": 4, "oeffentlich_ab": 1},
 "runden": {
  "1": {
   "einstieg": "<p>Du wohnst seit drei Jahren im 4. Stock, direkt unter Leanders Loft, und backst für das Café in seinem Gym. Heute hast du deine Mutter Claudia mitgebracht, die über Silvester aus Köln bei dir wohnt – und schon zweimal gefragt hat, ob deine Berliner „diesmal durchgebacken“ sind. Seit Wochen gibt es Gerüchte, dass Leander die Mieter rauswerfen will. Deshalb hast du ihm ein Friedensangebot gemacht.</p>",
   "pflicht": [
    P("G1a", "19:45: Du hast Leander eine rosa Kettlebell geschenkt, 6 kg, mit goldener Schleife um den oberen Griff und dem Anhänger „Auf gute Nachbarschaft!“. Er hat sie im Büro aufs Sideboard gestellt."),
    P("G1b", "23:31: Kevin ging vom Dach die Wendeltreppe hinunter und sagte: „Ich hol die Batterie aus dem Auto.“ Um 23:42 war er mit der Batterie „Kreuzberger Nächte“ zurück. Der Kofferraum habe geklemmt, sagte er."),
    P("G1c", "23:54 bist du runter in deine Wohnung, um die Berliner zu holen. Erst um 0:04 warst du wieder auf dem Dach. Den Countdown hast du verpasst – dir sei das Blech heruntergefallen."),
   ],
   "frage": [Fq("G1F", "Um 23:12, auf dem Weg ins Bad, stand die Bürotür halb offen. Die Kettlebell stand noch mit Schleife auf dem Sideboard.", "Wann hast du die Kettlebell zuletzt gesehen", "Aaron")],
   "geheimnis": "Du hast dich für HYROX Doubles angemeldet und als Partner „Leander Voss“ eingetragen, ohne ihn zu fragen – als Überraschung. Um 21:00 hat er laut gelacht: „Ich laufe doch nicht mit meiner Mieterin.“",
   "ziele": [Z("Frag Joy, wann und wie Leander vom Dach gegangen ist.", "Joy:J1F"),
             Z("Finde heraus, wer zwischen 23:52 und 0:09 nicht auf dem Dach war.", "Aaron:A1b", "Joy:J1b", "Claudia:C1a")],
  },
  "2": {
   "einstieg": "<p>Deine Fingerabdrücke sind auf der Tatwaffe. Das sieht nicht gut aus, und du weißt es. Deine Mutter tätschelt dir die Hand und sagt: „Kind, du hättest ihm einfach Kuchen schenken sollen.“ Du willst jetzt vor allem eins: herausfinden, wer im Büro war, als du nicht hingeschaut hast.</p>",
   "pflicht": [
    P("G2a", "Die Fingerabdrücke an der Kettlebell sind deine: Du hast sie eingepackt und hochgetragen. Zuletzt angefasst hast du sie um 19:45 bei der Übergabe."),
    P("G2b", "23:12, auf dem Weg ins Bad: Aus dem Büro hörtest du Aaron brüllen: „Nur über meine Leiche wird das ein Actionfilm!“"),
    P("G2c", "Leanders Schwester Jule erbt das Haus. Sie hat den Mietern im Sommer versprochen: „Mit mir gibt es keine Entmietung.“ Ja, Leanders Tod rettet deine Wohnung."),
   ],
   "frage": [Fq("G2F", "Um 23:54 war die Bürotür zu, das Schild „Bitte nicht stören“ hing daran, drinnen lief leise die KI-Playlist. Du hast nicht geklopft.", "Was hast du um 23:54 an der Bürotür bemerkt", "Joy")],
   "geheimnis": "Das Blech ist dir gar nicht heruntergefallen. Du hast in deiner Küche heimlich drei Berliner gegessen (Carbo-Loading!) und das Feuerwerk allein am Fenster angeschaut, weil es so schön war.",
   "ziele": [Z("Frag Aaron, was Leander ihm über die anderen Gäste erzählt hat.", "Aaron:A2F"),
             Z("Finde heraus, wer das Büro-iPad bedienen konnte, ohne einen Code zu kennen.", "Joy:J2a", "Beweis:2")],
   "status": "unschuldig",
  },
  "3": {
   "einstieg": "<p>Letzte Runde. Du musst jetzt nichts mehr verbergen, nicht mal die drei Berliner. Wenn die Todeszeit nicht stimmt, die alle für sicher hielten, dann stimmt vielleicht auch so manches Alibi nicht. Schau genau hin, wer wann auf dem Dach stand.</p>",
   "pflicht": [
    P("G3a", "23:34 bis 23:41 hast du mit Aaron und Joy auf dem Dach Wachs gegossen. Dein Wachs sah aus wie eine Kettlebell. Joy hat alles gefilmt."),
    P("G3b", "Deine Türkamera im 4. OG zeigt dich von 23:55 bis 0:03 in deiner Wohnung. Den Rest kennst du: drei Berliner."),
   ],
   "frage": [Fq("G3F", "Die goldene Schleife war fest um den oberen Griff gebunden. Wer die Kettlebell am Griff packen wollte, musste sie abreißen – mit bloßen Fingern hätte man dort Spuren hinterlassen.", "Wie war die Schleife an der Kettlebell befestigt", "Kevin")],
   "ziele": [Z("Frag Claudia, was ihr um 0:10 an Kevin aufgefallen ist.", "Claudia:C3F"),
             Z("Finde heraus, wann Leander wirklich gestorben ist.", "Beweis:3"),
             Z("Finde heraus, wer um 23:38 nicht auf dem Dach war.", "Joy:J3a", "Claudia:C3a")],
   "status": "unschuldig",
  },
 },
}

# ------------------------------------------------------------------ AARON
personen["Aaron"] = {
 "motiv": {"text": "Leanders Filmfirma hält die Option auf Aarons Drehbuch „Schlittenherz“ (eine deutsche Komödie über zwei Fremde im HYROX-Doppel). Die Option läuft um 0:00 aus; Leander wollte um Mitternacht die Verlängerung unterschreiben und einen englischen Actionfilm daraus machen. Stirbt er vorher, fallen die Rechte an Aaron zurück.",
           "oeffentlicher_text": "Leander wollte Aarons Komödie „Schlittenherz“ um Mitternacht per Unterschrift in einen Actionfilm verwandeln, Aaron hätte nichts mehr zu sagen gehabt. Die Option lief um 0:00 aus: Mit Leanders Tod bekommt Aaron sein Drehbuch zurück.",
           "staerke": 4, "oeffentlich_ab": 1},
 "runden": {
  "1": {
   "einstieg": "<p>Dein Drehbuch „Schlittenherz“ ist fertig: eine deutsche Komödie über zwei Fremde, die gemeinsam einen HYROX laufen müssen. Die Hauptrolle siehst du seit drei Jahren vor dir – Karoline Herfurth, wer sonst. Leanders Filmfirma hat die Option. Heute Abend hat er dir gesagt, was er wirklich damit vorhat. Du hast es nicht gut aufgenommen.</p>",
   "pflicht": [
    P("A1a", "23:08 bis 23:18 warst du bei Leander im Büro. Er will aus „Schlittenherz“ einen englischen Actionfilm machen. Um 23:16 hast du deine Vertragskopie im Aktenvernichter geschreddert, „symbolisch“. Er hat nur gelacht."),
    P("A1b", "23:57 bis 0:02 warst du im Bad gegenüber vom Büro. Den Countdown hast du verpasst. Gehört hast du nur Feuerwerk."),
    P("A1c", "0:05 bist du runter, um Leander zu holen. Im Kinoraum hast du Claudia geweckt, um 0:09 habt ihr zusammen die Bürotür geöffnet."),
   ],
   "frage": [Fq("A1F", "0:06: Claudia schlief tief, Decke bis zur Nase, der Beamer zeigte „Dinner for One“ in Dauerschleife. Und unter dem Sofa hat irgendetwas gefaucht.", "In welchem Zustand hast du Claudia im Kinoraum gefunden", "Joy")],
   "geheimnis": "Über deinem Bett hängt ein selbst gebasteltes Filmplakat: „SCHLITTENHERZ – mit Karoline Herfurth“. Kevin nennt es „das Fan-Poster“. Du nennst es „Vision Board“.",
   "ziele": [Z("Frag Greta, wann sie die Kettlebell zuletzt gesehen hat.", "Greta:G1F"),
             Z("Finde heraus, welche Rede-Karten im Karteikasten fehlen und wem sie gehören könnten.", "Beweis:1")],
  },
  "2": {
   "einstieg": "<p>Deine Abdrücke am Aktenvernichter, dein Satz „Nur über meine Leiche“, und du warst um Mitternacht nicht auf dem Dach. Kevin hat dir zugeflüstert: „Schatz, das sieht nach Drehbuch aus.“ Danke, Kevin. Jetzt hilft nur eins: die Wahrheit, und zwar schnell.</p>",
   "pflicht": [
    P("A2a", "Um 0:02, als du aus dem Bad kamst, war die Bürotür zu. Um 0:06 stand sie einen Spalt offen, drinnen brannte Licht. Dazwischen ist nur Greta mit den Berlinern durch den Loft gekommen."),
    P("A2b", "Ja, um 23:12 hast du „Nur über meine Leiche“ gerufen – gemeint war das Drehbuch. Die Option lief um 0:00 aus. Leander wollte die Verlängerung um Mitternacht „als Feuerwerk“ unterschreiben. Jetzt fallen die Rechte an dich zurück."),
   ],
   "frage": [Fq("A2F", "Leander sagte im Büro: „Heute bekommt jeder seine Karte. Für zwei hab ich mir was ganz Besonderes ausgedacht: die Kassenwartin und den Herrn Kommissar.“", "Was hat Leander dir im Büro über die anderen Gäste gesagt", "Greta")],
   "geheimnis": "Im Bad hast du um 23:57 nicht nur Pipi gemacht. Du hast eine Silvesterszene für „Schlittenherz“ als Sprachmemo eingesprochen – alle Rollen, die weibliche Hauptrolle im Falsett.",
   "ziele": [Z("Frag Joy, wer zwischen 23:42 und 0:00 durchgehend auf ihrem Video ist.", "Joy:J2F"),
             Z("Finde heraus, wessen Fingerabdrücke an der Kettlebell sind und warum.", "Beweis:2", "Greta:G2a")],
   "status": "unschuldig",
  },
  "3": {
   "einstieg": "<p>Letzte Runde – und wenn die Zeiten stimmen, die heute auf den Tisch kommen, dann war der Mittelteil des Abends viel wichtiger als das Finale. Als Drehbuchautor weißt du: Der Plot-Twist steckt immer im zweiten Akt.</p>",
   "pflicht": [
    P("A3a", "Dein Sprachmemo aus dem Bad läuft von 23:57:30 bis 0:01:50. Man hört Feuerwerk, die Spülung und dich in sechs Rollen."),
    P("A3b", "23:16 hast du geschreddert, 23:18 bist du raus. Um 23:28 hat Leander noch in die Gruppe geschrieben, vom Dach aus hast du ihn gesehen."),
   ],
   "frage": [Fq("A3F", "Kevin sagte um 23:42: „Der Kofferraum hat geklemmt.“ Euer Mietwagen hat aber einen elektrischen Kofferraum, den Schlüssel hattest du den ganzen Abend in der Jacke – und die Batterie hattest du um 19:40 selbst in die Garderobe gestellt.", "Was hat Kevin um 23:42 über das Auto gesagt", "Joy")],
   "ziele": [Z("Frag Joy, was um 23:26 auf dem iPad offen war.", "Joy:J3F"),
             Z("Finde heraus, ob zwischen 23:31 und 23:42 jemand im Treppenhaus war.", "Beweis:3")],
   "status": "unschuldig",
  },
 },
}

# ------------------------------------------------------------------ KEVIN
personen["Kevin"] = {
 "motiv": {"text": "Im September hat Kevin für Leander in der Zürcher Polizeidatenbank nach einem Geschäftspartner gesucht (Amtsgeheimnisverletzung). Leander speicherte Kevins Sprachnachricht, verlangte heute eine zweite Abfrage und drohte, die Nachricht um 0:01 an Kevins Dienststelle zu schicken: Job weg, Strafverfahren.",
           "oeffentlicher_text": "Leander hatte eine Sprachnachricht, in der Kevin ihm Infos aus der Polizeidatenbank verrät. Um 0:01 wollte er sie an Kevins Dienststelle in Zürich schicken. Für Kevin hieße das: Job weg, Strafverfahren.",
           "staerke": 4, "oeffentlich_ab": 2},
 "runden": {
  "1": {
   "einstieg": "<p>Du bist Kriminalpolizist in Zürich und seit einem halben Jahr fast jedes Wochenende bei Aaron in Berlin. Dein Rekord: 37 Gratis-Probetrainings in 37 Berliner Gyms. Leander hat dir eine Freikarte für alle VOSS-Studios geschenkt. Heute bist du privat hier – und die Kommissarin hat klargemacht, dass du nicht ermittelst. Es juckt dich trotzdem in den Fingern.</p>",
   "pflicht": [
    P("K1a", "21:30: Du hast allen deine neuen schwarzen Neopren-Trainingshandschuhe gezeigt, für das Probetraining morgen um 9 im „Iron Kiez“ (gratis, natürlich). Danach steckten sie in deiner Jacke."),
    P("K1b", "23:31 bist du vom Dach runter, um die Batterie „Kreuzberger Nächte“ zu holen. Um 23:42 warst du damit wieder oben und bist bis 0:10 auf dem Dach geblieben – Joys Countdown-Video zeigt dich."),
    P("K1c", "0:10 hast du Leander untersucht: kein Puls mehr. Um 0:11 hast du die 110 gewählt und alle aufgefordert, nichts anzufassen."),
   ],
   "frage": [Fq("K1F", "Hinterkopf, Kettlebell daneben, der obere Griff sauber. Seine Hände waren schon ziemlich kühl – aber das Fenster war gekippt, draußen minus 4 Grad.", "Was ist dir als Polizist an der Leiche aufgefallen", "Claudia")],
   "geheimnis": "In drei Berliner Gyms hängt an der Rezeption ein Foto von dir mit dem Satz: „Bitte KEIN weiteres Probetraining.“ Du trainierst dort trotzdem – mit Mütze.",
   "ziele": [Z("Frag Claudia, was sie im Kinoraum gehört hat, bevor sie eingeschlafen ist.", "Claudia:C1F"),
             Z("Finde heraus, wem die Tatwaffe gehörte und wo sie stand.", "Greta:G1a", "Beweis:1")],
  },
  "2": {
   "einstieg": "<p><b>Die Wahrheit, nur für dich:</b> Um 23:29 schrieb Leander dir „Büro. Jetzt.“ Du gingst nicht zum Auto, sondern ins Büro, mit Handschuhen, um sein Handy zu durchsuchen. Er wollte eine zweite Datenbank-Abfrage, sonst geht deine Sprachnachricht um 0:01 nach Zürich. Er lachte. Um 23:37 hast du mit der Kettlebell zugeschlagen. Sein iPhone war gesperrt. Also hast du um 23:38 auf dem iPad „Komme gleich hoch“ getippt und mit „Später senden“ auf 23:52 gelegt. Fenster gekippt, deine Karte eingesteckt, Batterie aus der Garderobe, 23:42 oben.</p>",
   "pflicht": [
    P("K2a", "Von 23:31 bis 23:42 warst du unten im Hof am Auto. Die Batterie lag im Kofferraum, und der klemmte – deshalb hat es so lange gedauert."),
    P("K2b", "Ja, die Notiz stimmt: Im September hast du Leander einen „kleinen Gefallen“ getan. Darüber habt ihr heute aber kein Wort gesprochen, und um 23:52 lebte er ja noch."),
   ],
   "frage": [Fq("K2F", "Bei gekipptem Fenster und minus 4 Grad kühlt ein Körper schnell aus. Nach Gefühl lässt sich die Todeszeit nicht bestimmen – zum Glück haben wir die Nachricht von 23:52.", "Was weißt du als Polizist über die Todeszeit", "Claudia")],
   "geheimnis": "Dein Probetraining morgen im „Iron Kiez“ hast du unter dem Namen „Aaron Herfurth“ gebucht. Aaron weiß davon nichts.",
   "ziele": [Z("Frag Claudia, was beim Charity-Lauf mit Leander schiefgelaufen ist.", "Claudia:C2F"),
             Z("Finde heraus, wer um 23:12 im Büro gestritten hat.", "Greta:G2b")],
   "status": "taeter",
  },
  "3": {
   "einstieg": "<p><b>Nur für dich:</b> Heute kommen Smartwatch, iPad-Daten und Treppenhauslog auf den Tisch. Bleib ruhig, du kennst Verhöre – nur sonst von der anderen Seite. Deine Karte hast du um 0:00:40 mit der Wunderkerze verbrannt und in den Eimer geworfen. Lenk auf Joy (iPad) und Claudia (kein Alibi), aber widersprich keinem Beweis.</p>",
   "pflicht": [
    P("K3a", "Okay: Du warst nicht am Auto. Du standest von 23:31 bis 23:42 im Treppenhaus und hast deinem Chef in Zürich eine Neujahrs-Sprachnachricht aufgenommen. Privat, deshalb hast du geflunkert."),
    P("K3b", "Das Kärtchen an deiner Wunderkerze war dein Neujahrsvorsatz: „Weniger Probetrainings.“"),
   ],
   "frage": [Fq("K3F", "Nein. Die Handschuhe steckten den ganzen Abend in deiner Jacke in der Garderobe.", "Hattest du heute Nacht deine Trainingshandschuhe an", "Claudia")],
   "ziele": [Z("Frag Greta, wie die Schleife an der Kettlebell befestigt war.", "Greta:G3F"),
             Z("Finde heraus, wo Claudia zur wahren Tatzeit war.", "Claudia:C3a")],
   "status": "taeter",
   "status_text": "Du warst es. Du darfst weiter lügen – aber widersprich keinem Beweis, der auf dem Tisch liegt.",
  },
 },
}

# ------------------------------------------------------------------ JOY
personen["Joy"] = {
 "motiv": {"text": "Leander ist Hauptinvestor von Joys Start-up Fernweh.ai. Am 2. Januar wollte er seine Wandeldarlehen in 51 % wandeln und die Firma in VOSS TRAVEL umbenennen. Das Wandlungsrecht ist laut Klausel 9b persönlich und erlischt mit seinem Tod.",
           "oeffentlicher_text": "Leander wollte Joys Start-up Fernweh.ai am 2. Januar mit 51 % übernehmen. Sein Wandlungsrecht ist persönlich und erlischt mit seinem Tod – Joy behält ihre Firma. Allerdings hat sie auch schon eine Anwältin darauf angesetzt.",
           "staerke": 3, "oeffentlich_ab": 1},
 "runden": {
  "1": {
   "einstieg": "<p>Du kommst aus dem Saarland, hast lange im Ausland gelebt und baust jetzt in Berlin Fernweh.ai auf: eine KI, die Reisen plant. Du bist so viel am Clauden, dass deine Freundinnen schon fragen, ob die KI auch deine Dates plant. (Antwort: ja. Ergebnis: siehe unten.) Leander ist dein Investor. Seit heute Abend weißt du, was er vorhat.</p>",
   "pflicht": [
    P("J1a", "23:20 bis 23:26 warst du mit Leander im Büro und hast auf seinem iPad deine Playlist „Silvester-KI-DJ“ eingerichtet. Er war bester Laune."),
    P("J1b", "Von 23:30 bis 0:10 warst du die ganze Zeit auf dem Dach. Um 0:00 sind auf deinem Countdown-Video nur du und Kevin. Greta und Aaron fehlen, Claudia auch."),
    P("J1c", "23:52 kam Leanders Nachricht „Komme gleich hoch“. Du hast mit drei Sektgläsern geantwortet."),
   ],
   "frage": [Fq("J1F", "23:28 ging Leander mit einer Flasche Wasser die Wendeltreppe hinunter: „Rede schreiben – nicht stören bis zum Countdown!“ Er wirkte bestens gelaunt.", "Wann und wie ist Leander vom Dach gegangen", "Greta")],
   "geheimnis": "Deine KI schreibt alle deine Dating-Nachrichten. Heute Nachmittag hat sie dir für Neujahr zwei Brunch-Dates verabredet. Gleiche Uhrzeit, gleiches Café.",
   "ziele": [Z("Frag Aaron, in welchem Zustand er Claudia im Kinoraum gefunden hat.", "Aaron:A1F"),
             Z("Finde heraus, wer um 23:31 das Dach verlassen hat und warum.", "Greta:G1b")],
  },
  "2": {
   "einstieg": "<p>Die Nachricht von 23:52 kam vom Büro-iPad – dem iPad, an dem du vorhin gesessen hast. Alle schauen dich an. Du warst um 23:52 auf dem Dach, das weißt du. Aber wer wusste sonst, wie man an das Ding herankommt?</p>",
   "pflicht": [
    P("J2a", "Das Büro-iPad hat keinen Code. Leander sagte um 23:22: „Codes nerven.“ Wer davorsaß, konnte als Leander Nachrichten schreiben."),
    P("J2b", "Leanders Wandlungsrecht für Fernweh.ai steht in Klausel 9b: Es ist persönlich und erlischt mit seinem Tod. Du behältst deine Firma. Deine Anwältin hätte es aber wohl auch so gekippt."),
   ],
   "frage": [Fq("J2F", "Kevin: Ab 23:42 hat er Wunderkerzen verteilt und um 0:00 die Batterie angezündet. Greta, Aaron und Claudia waren nicht durchgehend im Bild.", "Wer ist zwischen 23:42 und 0:00 durchgehend auf deinem Video", "Aaron")],
   "geheimnis": "Dein KI-Dating-Profil behauptet, du läufst Marathons. Du hast heute zur Sicherheit Laufschuhe gekauft. Getragen: noch nie.",
   "ziele": [Z("Frag Greta, was sie um 23:54 an der Bürotür bemerkt hat.", "Greta:G2F"),
             Z("Finde heraus, ob zwischen 23:54 und 0:06 jemand die Bürotür geöffnet haben könnte.", "Aaron:A2a", "Greta:G2F")],
   "status": "unschuldig",
  },
  "3": {
   "einstieg": "<p>Letzte Runde. Deine Videos sind plötzlich die wichtigsten Beweise des Abends – mehr Reichweite hatte nicht mal dein Pitch-Deck. Geh sie im Kopf noch mal durch: Wer war wann im Bild, und wer hat was angezündet?</p>",
   "pflicht": [
    P("J3a", "Dein Wachsgieß-Video läuft von 23:34:10 bis 23:40:55. Im Bild: Greta, Aaron und du. Kevin und Claudia sind nicht zu sehen."),
    P("J3b", "Auf deinem Countdown-Video hält Kevin um 0:00:40 seine Wunderkerze an ein weißes Kärtchen und lässt es in den Wunderkerzen-Eimer fallen."),
   ],
   "frage": [Fq("J3F", "Um 23:26 war der Bildschirm an, die Playlist lief, Nachrichten und Mail waren mit Leanders Apple-ID offen. „Später senden“ benutze er nie, sagte er: „Ich schreibe live.“", "Was war um 23:26 auf dem iPad offen", "Aaron")],
   "ziele": [Z("Frag Aaron, was Kevin um 23:42 über das Auto gesagt hat.", "Aaron:A3F"),
             Z("Finde heraus, wann die Nachricht von 23:52 wirklich geschrieben wurde.", "Beweis:3")],
   "status": "unschuldig",
  },
 },
}

# ------------------------------------------------------------------ CLAUDIA
personen["Claudia"] = {
 "motiv": {"text": "Claudia ist ehrenamtliche Kassenwartin des Kinder-Tennis Bergstraße e. V. in Bensheim. Leanders Charity-Lauf sammelte 18.400 €, er überwies nur 4.000 € und fälschte eine Quittung mit Claudias Unterschrift. Um Mitternacht wollte er sie live auf Instagram als Diebin hinstellen – Ruf, Ehrenamt, Anzeige.",
           "oeffentlicher_text": "Leander wollte Claudia um Mitternacht live auf Instagram beschuldigen, 14.400 € aus der Vereinskasse ihres Bensheimer Tennisvereins genommen zu haben – mit einer gefälschten Quittung. Ihr Ruf und ihr Ehrenamt standen auf dem Spiel.",
           "staerke": 4, "oeffentlich_ab": 2},
 "runden": {
  "1": {
   "einstieg": "<p>Du kommst aus Bensheim, lebst in Köln und verbringst Silvester bei deiner Tochter Greta in Berlin. Ehrenamtlich führst du die Kasse im Bensheimer Kinder-Tennisverein – daher kennst du Leander, einen „Bensheimer Jung“. Du wanderst gern, spielst Tennis, und mit dem Kraftsport fängst du ab Januar wirklich an. Wie jedes Jahr. Bei Filmen schläfst du ein. Wie jedes Mal.</p>",
   "pflicht": [
    P("C1a", "Um 23:00 lief „Dinner for One“ im Kinoraum, mit Joy und Aaron. Ab etwa 23:20 warst du allein – und bist eingeschlafen. Aufgewacht bist du erst um 0:06, als Aaron dich weckte."),
    P("C1b", "0:09 standest du mit Aaron an der Bürotür. Leander lag vor dem Schreibtisch, die rosa Kettlebell daneben, die Schleife am Boden, das Fenster gekippt."),
    P("C1c", "Leander hat 2026 für deinen Tennisverein einen Charity-Lauf organisiert. Beim Raclette hat er zweimal gesagt: „Claudia und ich, wir haben noch was zu besprechen.“"),
   ],
   "frage": [Fq("C1F", "Um 23:19 hast du Joy nebenan im Büro mit Leander lachen hören, dann ging Musik an. Danach weißt du nichts mehr – eingeschlafen bei „Same procedure as every year“.", "Was hast du im Kinoraum gehört, bevor du eingeschlafen bist", "Kevin")],
   "geheimnis": "Deine Katze Frau Krawuttke ist hier. Sie hat Angst vor Böllern, also hast du sie in deiner großen Tasche mitgebracht. Leander hatte Haustiere verboten. Sie sitzt unter dem Sofa im Kinoraum. Außerdem hat dir Leander um 22:40 im Flur eine Rede-Karte gegeben: „Lies schon mal.“ Was draufsteht, behältst du noch für dich.",
   "ziele": [Z("Frag Kevin, was ihm an der Leiche aufgefallen ist.", "Kevin:K1F"),
             Z("Finde heraus, wer vor Leanders Rückzug im Büro war und was dort passiert ist.", "Aaron:A1a", "Joy:J1a")],
  },
  "2": {
   "einstieg": "<p>Die Rede-Notiz liegt auf dem Tisch, jetzt kennen alle deine Karte. Greta hat ganz leise gesagt: „Mama, warum hast du nichts erzählt?“ Weil du es selbst erst seit 22:40 weißt. Du bist wütend, aber du hast geschlafen. Jetzt willst du wissen, wer wirklich wach war.</p>",
   "pflicht": [
    P("C2a", "Die Notiz stimmt: Leander hat 14.400 € aus dem Charity-Lauf nie überwiesen und eine Quittung mit deiner Unterschrift gefälscht. Um Mitternacht wollte er dich live als Diebin hinstellen."),
    P("C2b", "Die fehlende Karte war deine. Leander hat sie dir um 22:40 im Flur gegeben. Sie steckt in deiner Tasche – du zeigst sie."),
   ],
   "frage": [Fq("C2F", "Der Lauf brachte 18.400 €, im Verein kamen 4.000 € an. Den Kontoauszug hast du, die gefälschte Quittung hatte er. Er sagte: „Mach mir 2027 die Buchhaltung, dann tauchen die 14.400 € wieder auf.“", "Was ist beim Charity-Lauf mit Leander schiefgelaufen", "Kevin")],
   "geheimnis": "Du hast seit 14 Monaten eine Mitgliedschaft im Gym. Du warst zweimal dort, beide Male nur in der Sauna.",
   "ziele": [Z("Frag Kevin, was er als Polizist über die Todeszeit weiß.", "Kevin:K2F"),
             Z("Finde heraus, warum Aaron sein Drehbuch jetzt zurückbekommt.", "Aaron:A2b")],
   "status": "unschuldig",
  },
  "3": {
   "einstieg": "<p>Letzte Runde. Ausgerechnet dein Schläfchen könnte heute zum Alibi werden – Greta wird dich nie wieder damit aufziehen. Na gut, sie wird. Denk an alles, was du nach dem Aufwachen gesehen hast, besonders an der Bürotür.</p>",
   "pflicht": [
    P("C3a", "Dein Schlaftracker: eingeschlafen 23:21, Tiefschlaf 23:30 bis 0:03, keine Bewegung bis 0:06. Die Tür zum Flur stand offen, aber du hast nichts mitbekommen."),
    P("C3b", "Das Fauchen kam von Frau Krawuttke. Sie stromert nachts herum und drückt jede angelehnte Tür auf, in Köln jede Nacht. Um 0:06 lag sie wieder unter dem Sofa – mit einer Serviette aus Leanders Büro im Maul."),
   ],
   "frage": [Fq("C3F", "Als Kevin um 0:10 Leanders Hand nahm, sagte er sofort: „Der ist schon länger tot“ – und korrigierte sich: „Na ja, seit kurz vor zwölf.“", "Was ist dir um 0:10 an Kevin aufgefallen", "Greta")],
   "ziele": [Z("Frag Kevin, ob er heute Nacht seine Handschuhe getragen hat.", "Kevin:K3F"),
             Z("Finde heraus, was um 0:00:40 auf Joys Countdown-Video zu sehen ist.", "Joy:J3b")],
   "status": "unschuldig",
  },
 },
}

schluesse = {
 "K1": "Wer war zwischen 23:52 und 0:09 nicht auf dem Dach? (scheinbare Tatzeit)",
 "K2": "Wer hat die Nachricht von 23:52 geschrieben?",
 "K3": "Wer hat die Kettlebell geführt?",
 "K4": "Wer war um 23:37/23:38 (wahre Tatzeit) nicht auf dem Dach?",
 "K5": "Wem gehören die fehlenden Rede-Karten?",
 "K6": "Wer war vor der Tat im Büro und hat gestritten?",
 "K7": "Wann starb Leander wirklich?",
}
H = lambda i, r, q, k, z, a=None, e=False: dict({"id": i, "runde": r, "quelle": q, "schluss": k, "zeigt_auf": z, "aufgeloest_in": a}, **({"entscheidend": True} if e else {}))
hinweise = [
 H("H1", 1, "Greta:G1c", "K1", "Greta", 3), H("H2", 1, "Aaron:A1b", "K1", "Aaron", 3), H("H3", 1, "Claudia:C1a", "K1", "Claudia", 3),
 H("H4", 1, "Joy:J1a", "K2", "Joy", 3), H("H5", 2, "Beweis", "K2", "Joy", 3), H("H6", 2, "Joy:J2a", "K2", "Joy", 3),
 H("H7", 3, "Beweis", "K2", "Kevin", None, True),
 H("H8", 1, "Beweis", "K3", "Greta", 3), H("H9", 2, "Beweis", "K3", "Greta", 3), H("H10", 3, "Beweis", "K3", "Kevin"),
 H("H11", 3, "Kevin:K3F", "K3", "Kevin"),
 H("H12", 1, "Greta:G1b", "K4", "Kevin"), H("H13", 2, "Aaron:A2a", "K1", "Greta", 3), H("H27", 3, "Aaron:A3F", "K4", "Kevin"), H("H14", 3, "Joy:J3a", "K4", "Kevin"),
 H("H15", 3, "Claudia:C3a", "K4", "Kevin"), H("H16", 3, "Beweis", "K4", "Kevin"),
 H("H17", 1, "Beweis", "K5", "Claudia", 3), H("H18", 1, "Beweis", "K5", "Kevin"), H("H19", 2, "Claudia:C2b", "K5", "Claudia", 3),
 H("H20", 3, "Joy:J3b", "K5", "Kevin"),
 H("H21", 1, "Beweis", "K6", "Aaron", 3), H("H22", 2, "Greta:G2b", "K6", "Aaron", 3), H("H23", 3, "Aaron:A3b", "K6", "Aaron", 3),
 H("H24", 1, "Kevin:K1F", "K7", None), H("H25", 3, "Beweis", "K7", "Kevin"), H("H26", 3, "Claudia:C3F", "K7", "Kevin"),
]

F = {"meta": meta, "spieler": spieler, "opfer_karte": opfer, "grundriss_svg": grundriss,
     "regeln_extra": ["<b>Wegweiser-Fragen zuerst:</b> Unter „Diese Fragen stellst du“ steht, wen du was fragen sollst. Diese Fragen kommen in der Befragung vor allen anderen."],
     "taeter": T, "einfuehrung": einfuehrung, "beweise": beweise, "loesung": loesung,
     "personen": personen, "schluesse": schluesse, "hinweise": hinweise}
json.dump(F, open(os.path.join(HIER, "fall.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("fall.json geschrieben")
