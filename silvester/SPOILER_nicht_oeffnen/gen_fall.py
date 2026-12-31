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
    "haftbefehl_felder": ["Beschuldigte Person", "Motiv – warum?", "Gelegenheit – wann und wie?", "Wichtigster Beweis"],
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
<text x='245' y='646' class='s'>↓ Treppenhaus · 4. OG: Gretas Wohnung</text>
</svg>"""

einfuehrung = [
"""<h1 class='title'>Der letzte Countdown</h1><p class='subtitle'>Silvester 2026 · Dachloft Voss · Kreuzberg</p>
<p><b>Leander Voss</b> hatte alles, was man in Berlin haben kann: drei Boutique-Gyms namens <i>VOSS ATHLETICS</i>, eine kleine Filmfirma, Anteile an einem halben Dutzend Start-ups – und ein ganzes Altbauhaus in der Wrangelstraße, oben drauf ein Dachloft mit Terrasse und Blick bis zum Fernsehturm. Ein Bensheimer Jung, der es geschafft hat, wie er gern betonte.</p>
<p>Zu Silvester lud er nur fünf Gäste ein. <i>„Kleines Dinner, nur die Liebsten“</i>, stand in der Einladung. Und: <i>„Um Mitternacht verkünde ich, was 2027 für jeden von euch bringt.“</i></p>
<p>Gekommen sind: <b>Greta</b>, die Mieterin aus dem 4. Stock, mit selbst gebackenen Berlinern und ihrer Mutter <b>Claudia</b>, die aus Köln zu Besuch ist und Leander aus dem Bensheimer Tennisverein kennt. <b>Aaron</b>, dessen Drehbuch Leanders Filmfirma unter Option hat, und sein Partner <b>Kevin</b>, Kriminalpolizist aus Zürich, der dank Leander seit Monaten gratis in allen VOSS-Studios trainiert. Und <b>Joy</b>, deren Start-up <i>Fernweh.ai</i> Leanders neuestes Investment ist.</p>
<p>Es gab Raclette, Sekt, Wachsgießen auf der Dachterrasse und <i>Dinner for One</i> im Kinoraum. Um <b>23:28</b> zog sich Leander wieder ins Büro zurück: <i>„Rede schreiben. Nicht stören bis zum Countdown!“</i> Um <b>23:52</b> schrieb er in die Gruppe: <i>„Komme gleich hoch.“</i></p>
<p>Er kam nicht. Um <b>0:09</b>, während über Kreuzberg noch die Raketen knallten, stießen Aaron und Claudia die Bürotür auf. Leander Voss lag vor seinem Schreibtisch. Neben ihm: eine rosa Kettlebell mit goldener Schleife.</p>""",
"""<h2>Was jetzt passiert</h2>
<p>Es ist 0:45 Uhr. Die Mordkommission hat das Haus abgesperrt. Kommissarin <b>Ilka Brandauer</b> bittet alle fünf an die lange Tafel: <i>„Niemand geht nach Hause, bevor wir wissen, wer es war. Die Küche hat ja noch genug.“</i></p>
<p>Dann sieht sie Kevin an. <i>„Herr Kollege, ich weiß, Sie würden jetzt gern ermitteln. Heute sind Sie aber Gast. Und genauso verdächtig wie alle anderen.“</i> Kevin seufzt: <i>„Ich müsste eigentlich ermitteln.“</i> Aaron tätschelt ihm den Arm.</p>
<div class='doc'><div class='doc-head'>Was bisher feststeht</div><ul>
<li>Leander wurde im Büro mit einem schweren Gegenstand am Hinterkopf getroffen.</li>
<li>23:28 zog er sich ins Büro zurück – 23:52 kam seine Nachricht „Komme gleich hoch“ – 0:09 wurde er gefunden.</li>
<li>Von der Dachterrasse führt nur die Wendeltreppe in den Loft. Wer das Dach verließ, kam durch den Wohnbereich.</li>
<li>Außer den fünf Gästen und Leander war in dieser Nacht niemand im Loft.</li>
<li>Um 0:20 hat die Kommissarin alle Handys eingesammelt.</li>
</ul></div>
<h2>So wird gespielt</h2>
<p>Ihr spielt euch selbst – in einer etwas schärferen Version. Jede Runde öffnet ihr einen Umschlag mit eurem Wissen und einen Beweis-Umschlag für die Tischmitte. Erzählt eure <b>Pflicht</b>-Infos, stellt eure <b>Wegweiser-Fragen</b>, und wer gefragt wird, antwortet ehrlich. Nur eine Person darf ab Runde 2 lügen: die Person, die es getan hat. Sie weiß es selbst erst ab Runde 2.</p>
<p>Am Ende schreibt jede und jeder einen Haftbefehl. Erst dann wird die Lösung geöffnet. Und dann: Sekt, Countdown, 2027. Hoffentlich mit allen.</p>""",
]


einfuehrung[1] = einfuehrung[1].replace(
    "Nur eine Person darf ab Runde 2 lügen: die Person, die es getan hat. Sie weiß es selbst erst ab Runde 2.",
    "Über die Tat lügt niemand – nur die Person, die es getan hat, und auch sie erst ab Runde 2 (vorher weiß sie es selbst nicht). Über ihr eigenes kleines Geheimnis dürfen alle bis Runde 2 schweigen oder flunkern.")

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
&nbsp;&nbsp;Karteikasten „REDE 0:00“ mit drei beschriebenen Karten.<br>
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
<tr><td>Kettlebell</td><td>Fingerabdrücke von <b>Greta</b> an der Kugel und an den seitlichen Griffhörnern. Griffbügel oben: mit Stoff abgewischt, keine Abdrücke.</td></tr>
<tr><td>Aktenvernichter</td><td>Fingerabdrücke von <b>Aaron</b> am Einwurf.</td></tr>
</table></div>
<div class='doc'><div class='doc-head'>Auswertung Büro-iPad (kein Code, eingeloggt mit Leanders Apple-ID)</div><table class='log'>
<tr><td>23:52:00</td><td>iMessage an Gruppe „Silvester bei Leander 🎆“: „Komme gleich hoch …“<br>Gesendet von: <b>Leanders iPad (Büro)</b> – nicht vom iPhone.</td></tr>
<tr><td>Hinweis</td><td>Das iPhone lag in seiner Hosentasche. Weitere Auswertung des iPads läuft.</td></tr>
</table></div>
<div class='doc'><div class='doc-head'>Notizen-App auf dem iPad · „Rede 0:00“ (Entwurf, zuletzt bearbeitet 22:55)</div>
<div class='handschrift'><b>CLAUDIA:</b> Liebe Kassenwartin! 18.400 € hat mein Charity-Lauf für den Kinder-Tennis Bergstraße e. V. gesammelt. Live auf Instagram verrate ich um Mitternacht, warum davon nur 4.000 € im Verein angekommen sind. Die Quittung trägt ja deine Unterschrift. Am 2. Januar geht die Anzeige raus. 😉</div>
<div class='handschrift'><b>KEVIN:</b> Prost, Herr Kommissar! Deine Sprachnachricht vom 14. September – du weißt schon, die Sache mit der Datenbank – geht um 0:01 als Neujahrsgruß an deine Dienststelle in Zürich. Außer, du hilfst mir 2027 noch ein bisschen. 🎆</div>
<div class='handschrift'><b>Karten:</b> Aaron, Greta, Joy ✔ geschrieben · Claudia ✔ schon übergeben (22:40) · Kevin: keine Karte nötig – die Sprachnachricht spricht für sich.</div></div>"""],
"3": ["""<h2>Beweise Runde 3 · Die Zeit kippt</h2>
<div class='doc'><div class='doc-head'>Smartwatch des Opfers · Herzfrequenz (Cloud-Sync 3:10 Uhr)</div><table class='log'>
<tr><td>23:29–23:31</td><td>78–84 bpm (Ruhe)</td></tr>
<tr><td>23:32–23:36</td><td>96–131 bpm (Aufregung)</td></tr>
<tr><td>23:37:12</td><td><b>letzte Messung: 148 bpm</b> – danach kein Puls mehr</td></tr>
</table><p class='small'>Rechtsmedizin: Todeszeit passt zu 23:37. Das gekippte Fenster hat den Körper schneller auskühlen lassen.</p></div>
<div class='doc'><div class='doc-head'>Büro-iPad · Metadaten der Nachricht „Komme gleich hoch“</div><table class='log'>
<tr><td>Erstellt</td><td><b>23:38:05</b> am Büro-iPad</td></tr>
<tr><td>Funktion</td><td><b>„Später senden“</b> – geplant für 23:52:00</td></tr>
<tr><td>Zugestellt</td><td>23:52:00 automatisch, ohne weiteres Zutun</td></tr>
<tr><td>Außerdem</td><td>Ein Mail-Entwurf mit Audio-Anhang (0:47 min), geplant für 1.1. 0:01 – <b>gelöscht 23:38:31</b> am Büro-iPad. Empfänger nicht mehr lesbar.</td></tr>
<tr><td>Kevins Handy</td><td>eingesammelt 0:20 – zwischen 0:00 und 0:20 kein Anruf, keine Nachricht, keine Mail aus Zürich</td></tr>
</table></div>
<div class='doc'><div class='doc-head'>Fotobox · Bildstreifen 22:50 Uhr (aus dem Ausgabefach)</div>
<p>Vier Bilder: Greta und Claudia mit Partybrillen „2027“, beim dritten Bild hat Claudia die Augen schon halb zu. Im Hintergrund durch die offene Flurtür: die Garderobe. Neben den Jacken steht deutlich lesbar ein großer Karton – <b>Batterie „Kreuzberger Nächte“</b>.</p><p class='small'>Nachtrag 0:52 Uhr: Garderobe – kein Karton mehr. Auf dem Dach: eine abgebrannte Batterie „Kreuzberger Nächte“. Eine zweite gibt es nicht.</p></div>"""],
}

loesung = ["""<div class='reveal'>Kevin</div>
<h2>Was wirklich geschah</h2>
<p><b>Die Zeit kippt:</b> Leander starb um <b>23:37</b> (letzter Puls). Die Nachricht „Komme gleich hoch“ wurde um <b>23:38</b> auf dem Büro-iPad erstellt und per „Später senden“ auf 23:52 gelegt. Wer sie schrieb, stand um 23:38 im Büro.</p>
<p><b>Wer war da nicht auf dem Dach?</b> Greta, Aaron und Joy gossen gemeinsam Wachs (ihre Aussagen ab Runde 1, Joys Video). Übrig bleiben Kevin (23:31–23:42 weg) und Claudia (schlief allein nebenan).</p>
<p><b>Wem nützt die Nachricht?</b> Eine geplante Nachricht ist nur sinnvoll für jemanden, der um 23:52 sichtbar woanders ist. Claudia lag um 23:52 allein und unbeobachtet im Kinoraum – ihr bringt die falsche Uhrzeit nichts. Kevin dagegen stand um 23:52 vor Joys Kamera und sorgte dafür, dass alle die Nachricht hörten („Joy, lies mal vor!“).</p>
<p><b>Die Batterie-Lüge:</b> Kevin wollte sie „aus dem Auto“ holen, „der Kofferraum klemmte“. Doch er hatte sie laut Aaron schon um 19:40 hochgetragen, und die Fotobox zeigt sie um 22:50 in der Garderobe. Er musste nie zum Auto – er brauchte nur einen Grund, das Dach zu verlassen.</p>
<p><b>Motiv:</b> Leander wollte Kevins illegale Datenbankabfrage um 0:01 an seine Dienststelle melden (Rede-Notiz). Kevin folgte ihm ins Büro, es kam zum Streit, er schlug mit der Kettlebell zu, wischte den Griff ab, kippte das Fenster (kühle Hände, seine eigene Bemerkung zur Todeszeit) und plante die Nachricht. Mit der Batterie aus der Garderobe war er um 23:42 wieder oben.</p>
<h2>Die falschen Fährten</h2>
<p><b>Greta:</b> Die Kettlebell war ihr Geschenk, die Abdrücke stammen vom Einpacken. Die Bürotür, die nach ihr aufging, schob Frau Krawuttke auf (Gold-Glitzer der Schleife im Fell). <b>Aaron:</b> Streit und Schredder um 23:16 – danach lebte Leander noch. <b>Joy:</b> Küche um 23:46 ist egal, um 23:38 stand sie auf dem Dach. <b>Claudia:</b> Sie schlief wirklich, wie bei jedem Film. Und Kevins gelöschte Mail hätte ihr nichts gebracht.</p>"""]

personen = {}

personen["Greta"] = {
 "motiv": {"text": "Leander will Gretas Wohnung im 4. OG zum 31. März per Eigenbedarf kündigen (VOSS ROOFTOP GYM). Die Kündigung wollte er am 2. Januar einwerfen. Erbin ist seine Schwester Jule, die den Mietern versprochen hat: keine Entmietung.",
           "oeffentlicher_text": "Leander wollte Greta zum 31. März aus ihrer Wohnung werfen (Eigenbedarf, seine Rede-Karte). Seine Erbin, Schwester Jule, hat den Mietern versprochen, niemanden zu entmieten. Mit seinem Tod darf Greta bleiben.",
           "staerke": 4, "oeffentlich_ab": 1},
 "runden": {
  "1": {
   "einstieg": "<p>Du wohnst seit drei Jahren im 4. Stock, direkt unter Leanders Loft, und backst für das Café in seinem Gym. Deine Mutter Claudia ist über Silvester aus Köln bei dir und hat schon zweimal gefragt, ob deine Berliner „diesmal durchgebacken“ sind. Seit Wochen gibt es Gerüchte, dass Leander die Mieter rauswerfen will. Deshalb hast du ihm ein Friedensangebot gemacht.</p>",
   "pflicht": [
    P("G1a", "19:45: Du hast Leander eine rosa Kettlebell geschenkt, 6 kg, die goldene Schleife fest um den Griffbügel geknotet. Er hat sie im Büro aufs Sideboard gestellt."),
    P("G1b", "Von 23:25 bis 23:54 warst du auf dem Dach beim Wachsgießen, mit Aaron und Joy (Joy kam eine Minute später und holte zwischendurch kurz Sekt). Kevin ging um 23:31 runter („Ich hol die Batterie aus dem Auto“) und kam um 23:42 mit der Batterie zurück."),
    P("G1c", "Um 23:54 bist du runter in deine Wohnung, um die Berliner zu holen. Erst um 0:04 warst du wieder auf dem Dach. Den Countdown hast du verpasst – das Blech sei dir heruntergefallen."),
   ],
   "frage": [
    Fq("G1F1", "Gegen 23:12, auf dem Weg ins Bad: Die Bürotür stand halb offen, drinnen redeten Leander und Aaron sehr laut. Die Kettlebell stand noch mit Schleife auf dem Sideboard.", "Bist du vor 23:25 mal am Büro vorbeigekommen", "Kevin"),
    Fq("G1F2", "Er lachte: „Eine Kettlebell? Willst du dich einschleimen, Nachbarin?“ Und dann leise: „Am 2. Januar bekommst du Post.“", "Wie hat Leander auf dein Geschenk reagiert", "Aaron"),
   ],
   "geheimnis": "Du hast dich für HYROX Doubles angemeldet und als Partner „Leander Voss“ eingetragen, ohne ihn zu fragen – als Überraschung. Um 21:00 hat er laut gelacht: „Ich laufe doch nicht mit meiner Mieterin.“",
   "ziele": [Z("Frag deine Mutter Claudia, was ihr an Leander aufgefallen ist, als sie ihn gefunden hat.", "Claudia:C1F1"),
             Z("Frag Joy, wer heute Abend schon Streit mit Leander hatte.", "Joy:J1F2")],
  },
  "2": {
   "einstieg": "<p>Deine Fingerabdrücke sind auf der Tatwaffe, und nach dir stand die Bürotür offen. Das sieht nicht gut aus. Deine Mutter tätschelt dir die Hand: „Kind, du hättest ihm einfach Kuchen schenken sollen.“ Du willst jetzt herausfinden, wer im Büro war, als du nicht hingeschaut hast.</p>",
   "pflicht": [
    P("G2a", "Die Abdrücke an der Kettlebell sind deine: Du hast sie eingepackt und hochgetragen. Zuletzt angefasst hast du sie um 19:45 bei der Übergabe."),
    P("G2b", "Leanders Schwester Jule erbt das Haus. Sie hat den Mietern im Sommer versprochen: „Mit mir gibt es keine Entmietung.“ Ja, Leanders Tod rettet deine Wohnung."),
   ],
   "frage": [
    Fq("G2F1", "Um 23:54, auf dem Weg nach unten: angelehnt, nicht ganz zu. Das Schild „Bitte nicht stören“ hing an der Klinke, drinnen lief leise die Playlist. Um 0:03 hattest du die Hände voller Berliner und hast nicht hingeschaut.", "Wie stand die Bürotür, als du runter- und wieder hochgingst", "Joy"),
    Fq("G2F2", "Um 23:12: Aaron brüllte: „Nur über meine Leiche wird das ein Actionfilm!“ Leander lachte: „Deine Leiche brauche ich nicht. Nur meine Unterschrift.“", "Was genau hast du vom Streit im Büro gehört", "Claudia"),
   ],
   "geheimnis": "Das Blech ist dir gar nicht heruntergefallen. Du hast in deiner Küche heimlich drei Berliner gegessen (Carbo-Loading!) und das Feuerwerk allein am Fenster angeschaut, weil es so schön war.",
   "ziele": [Z("Frag Aaron, ob Leander im Büro über die anderen Gäste gesprochen hat.", "Aaron:A2F1"),
             Z("Frag Kevin, was man als Polizist über die Todeszeit sagen kann.", "Kevin:K2F1")],
   "status": "unschuldig",
  },
  "3": {
   "einstieg": "<p>Letzte Runde. Heute kommen die letzten Daten der Nacht auf den Tisch. Und du darfst endlich alles gestehen – auch die drei Berliner. Deine Mutter wird es dir ewig vorhalten.</p>",
   "pflicht": [
    P("G3a", "Der Fotobox-Streifen von 22:50 ist deiner: du und deine Mutter mit Partybrillen. Beim dritten Bild ist sie schon fast eingeschlafen. Auf die Garderobe im Hintergrund hast du nie geachtet."),
    P("G3b", "Zwischen 23:25 und 23:54 hast du das Dach nicht verlassen. Dein Wachs sah übrigens aus wie eine Kettlebell."),
   ],
   "frage": [Fq("G3F", "Es war eiskalt im Flur. Unter der angelehnten Bürotür zog es, als stünde drinnen schon lange ein Fenster offen.", "Was hast du um 23:54 im Flur gespürt oder gehört", "Kevin")],
   "geheimnis": "Jetzt gestehst du beides: Du hast Leander ungefragt als HYROX-Partner eingetragen – und um Mitternacht heimlich drei Berliner gegessen, statt das Blech fallen zu lassen.",
   "ziele": [Z("Frag Joy, wer außer ihr wissen konnte, dass das iPad offen war.", "Joy:J3F"),
             Z("Finde heraus, wer zur wahren Todeszeit nicht auf dem Dach war.", "Beweis:3", "Kevin:K1a", "Claudia:C1a")],
   "status": "unschuldig",
  },
 },
}

personen["Aaron"] = {
 "motiv": {"text": "Leanders Filmfirma hält die Option auf Aarons Komödie „Schlittenherz“. Die Option läuft um 0:00 aus; Leander wollte um Mitternacht verlängern und einen Actionfilm daraus machen. Stirbt er vorher, fallen die Rechte an Aaron zurück.",
           "oeffentlicher_text": "Leander wollte Aarons Komödie „Schlittenherz“ um Mitternacht per Unterschrift in einen Actionfilm verwandeln. Die Option lief um 0:00 aus: Mit Leanders Tod bekommt Aaron sein Drehbuch zurück.",
           "staerke": 4, "oeffentlich_ab": 1},
 "runden": {
  "1": {
   "einstieg": "<p>Dein Drehbuch „Schlittenherz“ ist fertig: eine deutsche Komödie über zwei Fremde, die gemeinsam einen HYROX laufen müssen. Die Hauptrolle siehst du seit drei Jahren vor dir – Karoline Herfurth, wer sonst. Leanders Filmfirma hat die Option. Heute Abend hat er dir gesagt, was er wirklich damit vorhat. Du hast es nicht gut aufgenommen.</p>",
   "pflicht": [
    P("A1a", "23:08 bis 23:18 warst du bei Leander im Büro. Er will aus „Schlittenherz“ einen englischen Actionfilm machen. Um 23:16 hast du deine Vertragskopie in seinen Aktenvernichter gesteckt, „symbolisch“. Er hat nur gelacht."),
    P("A1b", "23:57 bis 0:02 warst du im Bad, schräg gegenüber vom Büro. Den Countdown hast du verpasst. Gehört hast du nur Feuerwerk."),
    P("A1c", "Um 0:05 bist du im Loft los, um Leander zu holen. Im Kinoraum hast du Claudia geweckt, dann seid ihr zusammen zur Bürotür."),
   ],
   "frage": [
    Fq("A1F1", "Ab 23:18 warst du auf dem Dach beim Wachsgießen, Kevin war schon oben und zählte Wunderkerzen. Greta kam um 23:25 dazu, Joy um 23:26 zusammen mit Leander. Du hast Leander ein Wasser gereicht, um 23:28 ging er die Wendeltreppe runter. Du bliebst oben bis 23:57.", "Wo warst du zwischen dem Streit im Büro und dem Bad", "Kevin"),
    Fq("A1F2", "Sie schlief tief, die Decke bis zur Nase, der Beamer zeigte „Dinner for One“ in Dauerschleife. Unter dem Sofa fauchte etwas. Du musstest sie richtig schütteln.", "Wie hast du Claudia im Kinoraum vorgefunden", "Joy"),
   ],
   "geheimnis": "Über deinem Bett hängt ein selbst gebasteltes Filmplakat: „SCHLITTENHERZ – mit Karoline Herfurth“. Kevin nennt es „das Fan-Poster“. Du nennst es „Vision Board“.",
   "ziele": [Z("Frag Greta, wie Leander auf ihr Geschenk reagiert hat.", "Greta:G1F2"),
             Z("Frag Claudia, woher sie Leander kennt.", "Claudia:C1F2")],
  },
  "2": {
   "einstieg": "<p>Deine Abdrücke am Aktenvernichter, ein Satz mit „Leiche“, und um Mitternacht warst du nicht auf dem Dach. Kevin flüstert: „Schatz, das sieht nach Drehbuch aus.“ Danke, Kevin. Dafür hast du etwas beobachtet, das jemand anderen in Erklärungsnot bringt.</p>",
   "pflicht": [
    P("A2a", "Ja, „Nur über meine Leiche“ war von dir – gemeint war das Drehbuch. Die Option lief um 0:00 aus, Leander wollte um Mitternacht „als Feuerwerk“ verlängern. Jetzt fallen die Rechte an dich zurück."),
    P("A2b", "Um 0:02, als du aus dem Bad kamst, war die Bürotür nur angelehnt – kaum ein Fingerbreit Spalt, das Schild hing an der Klinke. Du hast an der Wendeltreppe gewartet. Um 0:03 kam Greta mit den Berlinern durch den Flur am Büro vorbei nach oben; du hast gerade auf dein Handy geschaut, ob sie die Tür berührt hat, weißt du nicht. Um 0:06 stand die Tür eine Handbreit offen, Licht fiel in den Flur, das Schild lag am Boden."),
   ],
   "frage": [
    Fq("A2F1", "Ja. Er sagte: „Für zwei habe ich mir was ganz Besonderes ausgedacht – die Kassenwartin und den Herrn Kommissar.“ Und er klopfte auf das iPad.", "Hat Leander im Büro über die anderen Gäste gesprochen", "Greta"),
    Fq("A2F2", "Auf dem Sideboard am Fenster, mit Schleife. Leander hat beim Streit darauf gezeigt: „Gretas Friedensangebot. Süß, oder?“ Angefasst hat er sie nicht.", "Wo stand die Kettlebell, als du im Büro warst", "Claudia"),
   ],
   "geheimnis": "Im Bad hast du um 23:57 nicht nur Pipi gemacht. Du hast eine Silvesterszene für „Schlittenherz“ als Sprachmemo eingesprochen – alle Rollen, die weibliche Hauptrolle im Falsett.",
   "ziele": [Z("Frag Kevin, was das für ein Gefallen im September war.", "Kevin:K2F2"),
             Z("Frag Joy, wer um 23:52 die Nachricht als Erstes bemerkt hat.", "Joy:J2F2")],
   "status": "unschuldig",
  },
  "3": {
   "einstieg": "<p>Letzte Runde. Als Drehbuchautor weißt du: Jeder Krimi braucht einen Plot-Twist. Heute gestehst du deine peinlichste Szene – und hoffst, dass Kevin nicht lacht.</p>",
   "pflicht": [
    P("A3a", "Dein Sprachmemo aus dem Bad läuft von 23:57:30 bis 0:01:50: Feuerwerk, Spülung und du in sechs Rollen. Peinlich, aber jetzt raus damit."),
    P("A3b", "Die Bürotür war um 0:02 nur angelehnt, nicht eingerastet: Das Schild baumelte, die Tür bewegte sich im Luftzug. Im Flur war es so kalt, dass du gezittert hast – und das nicht nur wegen deines Falsetts."),
   ],
   "frage": [Fq("A3F", "Kevin. Er hat den großen Batterie-Karton „Kreuzberger Nächte“ um 19:40 allein aus dem Auto hochgetragen: „Meine Überraschung für Mitternacht.“ Wo er ihn abgestellt hat, hast du nicht gesehen.", "Wer hat die Batterie „Kreuzberger Nächte“ mitgebracht", "Joy")],
   "geheimnis": "Jetzt gestehst du beides: das selbst gebastelte Herfurth-Filmplakat über deinem Bett – und das Falsett-Sprachmemo aus dem Bad.",
   "ziele": [Z("Frag Claudia, wie fest sie bei Filmen schläft.", "Claudia:C3F"),
             Z("Finde heraus, wem die Nachricht von 23:52 ein Alibi verschafft hat.", "Beweis:3", "Joy:J2F2", "Kevin:K1b")],
   "status": "unschuldig",
  },
 },
}

personen["Kevin"] = {
 "motiv": {"text": "Im September hat Kevin für Leander in der Zürcher Polizeidatenbank nach einem Geschäftspartner gesucht (Amtsgeheimnisverletzung). Leander speicherte die Sprachnachricht und drohte, sie um 0:01 an Kevins Dienststelle zu schicken: Job weg, Strafverfahren.",
           "oeffentlicher_text": "Leander hatte eine Sprachnachricht, in der Kevin ihm Infos aus der Polizeidatenbank verrät. Um 0:01 wollte er sie an Kevins Dienststelle in Zürich schicken. Für Kevin hieße das: Job weg, Strafverfahren.",
           "staerke": 4, "oeffentlich_ab": 2},
 "runden": {
  "1": {
   "einstieg": "<p>Du bist Kriminalpolizist in Zürich und seit einem halben Jahr fast jedes Wochenende bei Aaron in Berlin. Dein Rekord: 37 Gratis-Probetrainings in 37 Berliner Gyms. Leander hat dir sogar eine Freikarte für alle VOSS-Studios geschenkt. Heute bist du privat hier, die Kommissarin hat klargemacht, dass du nicht ermittelst. Es juckt dich trotzdem in den Fingern.</p>",
   "pflicht": [
    P("K1a", "Um 23:31 bist du vom Dach runter. Gesagt hast du: „Ich hol die Batterie aus dem Auto.“ Um 23:42 warst du mit der Batterie wieder oben."),
    P("K1b", "Von 23:42 bis 0:09 warst du durchgehend auf dem Dach: Wunderkerzen verteilt, um 0:00 die Batterie gezündet. Joys Countdown-Video zeigt dich. Um 0:09 bist du auf Aarons Schrei runter."),
    P("K1c", "Um 0:10 hast du Leander untersucht: kein Puls mehr. Um 0:11 hast du die 110 gewählt und alle aus dem Büro geschickt."),
   ],
   "frage": [
    Fq("K1F1", "Im Sommer beim Probetraining. Er hat dir eine Freikarte für alle VOSS-Studios geschenkt, „weil du so ein netter Kommissar bist“. Ihr habt euch seitdem öfter gesehen.", "Woher kennst du Leander eigentlich so gut", "Joy"),
    Fq("K1F2", "Im Flur war es still, aus dem Büro kam Musik. Die Kinoraum-Tür stand offen, Claudia lag auf dem Sofa und schlief.", "Was hast du um 23:31 unten im Loft gesehen", "Claudia"),
   ],
   "geheimnis": "In drei Berliner Gyms hängt an der Rezeption ein Foto von dir mit dem Satz: „Bitte KEIN weiteres Probetraining.“ Du trainierst dort trotzdem – mit Mütze.",
   "ziele": [Z("Frag Greta, was sie um 23:12 am Büro mitbekommen hat.", "Greta:G1F1"),
             Z("Frag Aaron, wo er zwischen dem Streit im Büro und dem Bad war.", "Aaron:A1F1")],
  },
  "2": {
   "einstieg": "<p><b>Die Wahrheit, nur für dich:</b> Um 23:28 raunte Leander dir zu: „Gleich ins Büro, Herr Kommissar.“ Du gingst nicht zum Auto, sondern zu ihm. Seine Forderung: eine zweite Datenbankabfrage, sonst geht deine Sprachnachricht um 0:01 per Mail nach Zürich. Er lachte. Um 23:37 hast du mit der Kettlebell zugeschlagen. Um 23:38: Nachricht „Komme gleich hoch“ per „Später senden“ auf 23:52 gelegt, seine Mail gelöscht, Griff abgewischt, Fenster gekippt. Batterie aus der Garderobe, 23:42 oben. Um 23:52 hast du dafür gesorgt, dass alle die Nachricht hören.</p>",
   "pflicht": [
    P("K2a", "Von 23:31 bis 23:42 warst du unten im Hof am Auto. Der Kofferraum klemmte, deshalb hat es gedauert."),
    P("K2b", "Ja, die Notiz stimmt im Kern: Du hast Leander im September einen Gefallen getan, den du bereust. Mehr möchtest du dazu nicht sagen."),
   ],
   "frage": [
    Fq("K2F1", "Bei gekipptem Fenster und minus 4 Grad kühlt ein Körper schnell aus. Nach Gefühl lässt sich die Todeszeit da nicht bestimmen.", "Was kann man als Polizist über die Todeszeit sagen", "Greta"),
    Fq("K2F2", "Du hast für Leander nachgeschaut, ob gegen einen Geschäftspartner in Zürich ermittelt wird. Dumm, ja. Aber die Sache ist erledigt – die Mail ist nie rausgegangen. Und sie hätte ihn ja selbst belastet.", "Was war das für ein Gefallen im September", "Aaron"),
   ],
   "geheimnis": "Dein Probetraining morgen im „Iron Kiez“ hast du unter dem Namen „Aaron Herfurth“ gebucht. Aaron weiß davon nichts.",
   "ziele": [Z("Frag Joy, ob sie bei ihrem Sekt-Holen um 23:46 etwas vom Büro mitbekommen hat.", "Joy:J2F1"),
             Z("Frag Claudia, was beim Charity-Lauf schiefgelaufen ist.", "Claudia:C2F1")],
   "status": "taeter",
  },
  "3": {
   "einstieg": "<p><b>Nur für dich:</b> Heute kommen Smartwatch- und iPad-Daten. Bleib ruhig, du kennst Verhöre, nur sonst von der anderen Seite. Bleib bei deiner Auto-Geschichte, solange es geht. Erinnere daran, dass Claudia allein nebenan lag und dass Joy und Aaron schon vorher im Büro waren.</p>",
   "pflicht": [
    P("K3a", "Du bleibst dabei: Von 23:31 bis 23:42 warst du unten am Auto. Die Batterie lag im Kofferraum, und der klemmte. Mehr gibt es dazu nicht zu sagen."),
    P("K3b", "Planen konnte die Nachricht jeder, der das offene iPad kannte: Joy hat es eingerichtet, Aaron war vorher im Büro, und Claudia lag direkt nebenan, ohne Zeugen."),
   ],
   "frage": [Fq("K3F", "Nein. Als du um 23:31 durch den Flur gingst, war die Bürotür zu, und du bist direkt zur Wohnungstür.", "Hast du Leander nach 23:28 noch einmal gesehen", "Claudia")],
   "geheimnis": "Du gestehst die harmlosen Dinge gern: Fahndungsfoto in drei Gyms und das Probetraining als „Aaron Herfurth“.",
   "ziele": [Z("Frag Greta, was sie um 23:54 im Flur gespürt hat.", "Greta:G3F"),
             Z("Finde heraus, wer außer dir zur wahren Todeszeit kein Alibi hat.", "Claudia:C1a", "Beweis:3")],
   "status": "taeter",
   "status_text": "Du warst es. Du darfst weiter lügen. Leugne kein Beweisstück, das auf dem Tisch liegt – erkläre es weg. Wirst du mit einem Widerspruch konfrontiert, improvisiere eine Ausrede, aber gestehe nicht. Wer es war, entscheidet der Haftbefehl.",
  },
 },
}

personen["Joy"] = {
 "motiv": {"text": "Leander ist Hauptinvestor von Fernweh.ai. Am 2. Januar wollte er in 51 % wandeln und die Firma in VOSS TRAVEL umbenennen. Das Wandlungsrecht ist laut Klausel 9b persönlich und erlischt mit seinem Tod.",
           "oeffentlicher_text": "Leander wollte Joys Start-up Fernweh.ai am 2. Januar mit 51 % übernehmen. Sein Wandlungsrecht ist persönlich und erlischt mit seinem Tod – Joy behält ihre Firma. Allerdings hat sie auch schon eine Anwältin darauf angesetzt.",
           "staerke": 3, "oeffentlich_ab": 1},
 "runden": {
  "1": {
   "einstieg": "<p>Du kommst aus dem Saarland, hast lange im Ausland gelebt und baust jetzt in Berlin Fernweh.ai auf: eine KI, die Reisen plant. Du bist so viel am Clauden, dass deine Freundinnen fragen, ob die KI auch deine Dates plant. (Antwort: ja. Ergebnis: siehe unten.) Leander ist dein Investor. Seit heute Abend weißt du, was er vorhat.</p>",
   "pflicht": [
    P("J1a", "23:20 bis 23:26 warst du mit Leander im Büro und hast auf seinem iPad deine Playlist „Silvester-KI-DJ“ eingerichtet. Das Fenster war zu – Leander hasst Zugluft. Um 23:26 seid ihr zusammen aufs Dach."),
    P("J1b", "Von 23:46 bis 23:50 warst du allein unten in der Küche, Sekt aus dem Kühlschrank holen. Sonst warst du ab 23:26 die ganze Zeit auf dem Dach."),
    P("J1c", "Um 0:00 sind auf deinem Countdown-Video nur du und Kevin. Greta, Aaron und Claudia fehlen."),
   ],
   "frage": [
    Fq("J1F1", "Bis 23:19. Da warst du schon eingenickt und hast bei „Same procedure“ leise geschnarcht. Du hast ihr die Decke umgelegt und bist rüber ins Büro.", "Wann bist du aus dem Kinoraum gegangen, und war ich da noch wach", "Claudia"),
    Fq("J1F2", "Aaron, laut, um 23:10 – das hörte man bis in den Kinoraum. Und Greta bekam beim Raclette knallrote Ohren, als Leander „Saunabereich“ sagte.", "Wer hatte heute Abend schon Streit mit Leander", "Greta"),
   ],
   "geheimnis": "Deine KI schreibt alle deine Dating-Nachrichten. Heute Nachmittag hat sie dir für Neujahr zwei Brunch-Dates verabredet. Gleiche Uhrzeit, gleiches Café.",
   "ziele": [Z("Frag Aaron, wie er Claudia im Kinoraum vorgefunden hat.", "Aaron:A1F2"),
             Z("Frag Kevin, woher er Leander so gut kennt.", "Kevin:K1F1")],
  },
  "2": {
   "einstieg": "<p>Die Nachricht von 23:52 kam vom Büro-iPad, an dem du vorhin gesessen hast. Und kurz davor warst du allein unten. Alle schauen dich an. Du weißt, dass du nicht im Büro warst. Aber wer wusste sonst, wie man an das Ding herankommt?</p>",
   "pflicht": [
    P("J2a", "Das Büro-iPad hat keinen Code. Leander sagte um 23:22 laut: „Codes nerven!“ Wer davorsaß, konnte als Leander Nachrichten schreiben."),
    P("J2c", "Um 23:50 warst du mit zwei Sektflaschen zurück auf dem Dach – zwei Minuten bevor Leanders Nachricht kam. Dein Video zeigt dich ab da wieder oben."),
    P("J2b", "Leanders Wandlungsrecht für Fernweh.ai steht in Klausel 9b: Es ist persönlich und erlischt mit seinem Tod. Du behältst deine Firma. Deine Anwältin hätte es aber wohl auch so gekippt."),
   ],
   "frage": [
    Fq("J2F1", "Von der Küche sieht man den Flur nicht. Aber um 23:48 hast du deutlich eine Tür klappen gehört – aus der Richtung von Kinoraum und Büro.", "Hast du um 23:46 in der Küche etwas vom Büro mitbekommen", "Kevin"),
    Fq("J2F2", "Kevin. Er rief: „Joy, lies mal vor, was Leander schreibt!“ Du hast es laut vorgelesen, alle haben gejubelt – direkt vor deiner Kamera.", "Wer hat um 23:52 die Nachricht als Erstes bemerkt", "Aaron"),
   ],
   "geheimnis": "Dein KI-Dating-Profil behauptet, du läufst Marathons. Du hast heute zur Sicherheit Laufschuhe gekauft. Getragen: noch nie.",
   "ziele": [Z("Frag Greta, ob die Bürotür um 23:54 zu war.", "Greta:G2F1"),
             Z("Frag Claudia, was sie gemacht hat, nachdem Leander ihr die Karte gab.", "Claudia:C2F2")],
   "status": "unschuldig",
  },
  "3": {
   "einstieg": "<p>Letzte Runde. Mehr Reichweite als deine Handy-Videos hatte nicht mal dein Pitch-Deck. Heute gestehst du beide Geheimnisse – und vielleicht sagst du eins der Brunch-Dates ab.</p>",
   "pflicht": [
    P("J3a", "Dein Wachsgieß-Video läuft von 23:34 bis 23:41, als Selfie gefilmt: Greta, Aaron und du, Wachs und viel Gekicher."),
    P("J3b", "Leander hat „Später senden“ nie benutzt. Beim Einrichten sagte er: „Ich schreibe live, alles andere ist was für Feiglinge.“"),
   ],
   "frage": [Fq("J3F", "Alle, die heute im Büro waren: Bildschirm an, Playlist offen. Und wer um 23:22 im Kinoraum lag, konnte Leanders „Codes nerven!“ durch die Wand hören.", "Wer konnte außer dir wissen, dass das iPad offen war", "Greta")],
   "geheimnis": "Jetzt gestehst du beides: das KI-Doppel-Brunch-Date an Neujahr – und dass dein Profil dich als Marathonläuferin ausgibt.",
   "ziele": [Z("Frag Aaron, wer die Batterie mitgebracht hat.", "Aaron:A3F"),
             Z("Finde heraus, ob Kevins Geschichte von der Batterie stimmt.", "Beweis:3", "Kevin:K2a")],
   "status": "unschuldig",
  },
 },
}

personen["Claudia"] = {
 "motiv": {"text": "Claudia ist ehrenamtliche Kassenwartin des Kinder-Tennis Bergstraße e. V. Leanders Charity-Lauf sammelte 18.400 €, er überwies nur 4.000 € und fälschte eine Quittung mit ihrer Unterschrift. Um Mitternacht wollte er sie live auf Instagram als Diebin hinstellen.",
           "oeffentlicher_text": "Leander wollte Claudia um Mitternacht live auf Instagram beschuldigen, 14.400 € aus der Kasse ihres Bensheimer Tennisvereins genommen zu haben – mit einer gefälschten Quittung. Ihr Ruf und ihr Ehrenamt standen auf dem Spiel.",
           "staerke": 4, "oeffentlich_ab": 2},
 "runden": {
  "1": {
   "einstieg": "<p>Du kommst aus Bensheim, lebst in Köln und verbringst Silvester bei deiner Tochter Greta in Berlin. Ehrenamtlich führst du die Kasse im Bensheimer Kinder-Tennisverein, daher kennst du Leander, einen „Bensheimer Jung“. Du wanderst gern, spielst Tennis, und mit dem Kraftsport fängst du ab Januar wirklich an. Wie jedes Jahr. Bei Filmen schläfst du ein. Wie jedes Mal.</p>",
   "pflicht": [
    P("C1a", "Ab 23:00 lief „Dinner for One“ im Kinoraum, mit Joy (Aaron schaute nur bis 23:05 mit). Irgendwann bist du eingeschlafen. Aufgewacht bist du erst, als Aaron dich um 0:06 schüttelte."),
    P("C1b", "Um 0:09 standest du mit Aaron im Büro: Licht an, Playlist lief, Leander vor dem Schreibtisch, die Schleife am Boden."),
   ],
   "frage": [
    Fq("C1F1", "Du hast seine Hand genommen: eiskalt. Aber das Fenster war gekippt, draußen minus 4 Grad.", "Was ist dir an Leander aufgefallen, als du ihn gefunden hast", "Greta"),
    Fq("C1F2", "Aus Bensheim: Er hat 2026 einen Charity-Lauf für deinen Tennisverein organisiert. Beim Raclette sagte er zweimal: „Claudia und ich, wir haben noch was zu besprechen.“", "Woher kennst du Leander", "Aaron"),
   ],
   "geheimnis": "Deine Katze Frau Krawuttke ist hier. Sie hat Angst vor Böllern, also hast du sie in deiner großen Tasche mitgebracht, obwohl Leander Haustiere verboten hat. Wo sie gerade steckt, weißt du nicht genau. Und: Um 22:40 hat dir Leander im Flur eine Rede-Karte gegeben, „Lies schon mal“. Was draufsteht, behältst du noch für dich.",
   "ziele": [Z("Frag Kevin, was er um 23:31 unten im Loft gesehen hat.", "Kevin:K1F2"),
             Z("Frag Joy, wann sie aus dem Kinoraum gegangen ist und ob du da noch wach warst.", "Joy:J1F1")],
  },
  "2": {
   "einstieg": "<p>Die Rede-Notiz liegt auf dem Tisch, jetzt kennen alle deine Karte. Greta sagt ganz leise: „Mama, warum hast du nichts erzählt?“ Weil du es selbst erst seit 22:40 weißt. Du bist wütend, aber du hast geschlafen. Jetzt willst du wissen, wer wirklich wach war.</p>",
   "pflicht": [
    P("C2a", "Die Notiz stimmt: Leander hat 14.400 € aus dem Charity-Lauf nie überwiesen und eine Quittung mit deiner Unterschrift gefälscht. Um Mitternacht wollte er dich live als Diebin hinstellen."),
    P("C2b", "Deine Karte steckt seit 22:40 in deiner Tasche – du zeigst sie. Wer die anderen Karten hat, weißt du nicht."),
   ],
   "frage": [
    Fq("C2F1", "Der Lauf brachte 18.400 €, im Verein kamen 4.000 € an. Beweisen kannst du nichts – die gefälschte Quittung hatte er. Er sagte: „Mach mir 2027 die Buchhaltung, dann tauchen die 14.400 € wieder auf.“", "Was ist beim Charity-Lauf schiefgelaufen", "Kevin"),
    Fq("C2F2", "Nach dem Fotobox-Foto mit Greta bist du mit klopfendem Herzen in den Kinoraum, hast dich unter die Decke verkrochen und wolltest nur noch, dass „Dinner for One“ dich ablenkt. Hat es. Bis 0:06.", "Was hast du gemacht, nachdem Leander dir die Karte gab", "Joy"),
   ],
   "geheimnis": "Du hast seit 14 Monaten eine Mitgliedschaft im VOSS-Studio in Köln. Du warst zweimal dort, beide Male nur in der Sauna.",
   "ziele": [Z("Frag Greta, was genau Aaron und Leander um 23:12 gerufen haben.", "Greta:G2F2"),
             Z("Frag Aaron, wo die Kettlebell stand, als er im Büro war.", "Aaron:A2F2")],
   "status": "unschuldig",
  },
  "3": {
   "einstieg": "<p>Letzte Runde. Ausgerechnet dein berühmtes Film-Schläfchen steht heute im Mittelpunkt. Greta wird dich nie wieder damit aufziehen. Na gut, sie wird. Heute gestehst du auch, wer die ganze Nacht mit im Loft war.</p>",
   "pflicht": [
    P("C3a", "Die Tür und das Fauchen: Frau Krawuttke stromert nachts herum und drückt jede angelehnte Tür auf. Um 0:06 lag sie wieder unter dem Sofa, goldener Glitzer von Gretas Schleife im Fell."),
    P("C3b", "Dein Handy lag in deiner Tasche. Leon hat dir um 23:36 geschrieben: „Mama, schläfst du schon wieder? 😄“ Gelesen hast du es erst um 0:07, nachdem Aaron dich geweckt hatte."),
   ],
   "frage": [Fq("C3F", "Wie ein Stein. Greta sagt, bei „Titanic“ hast du den Eisberg verschlafen. Um 0:06 musste Aaron dich zweimal schütteln, und du hast gefragt, ob der Butler schon betrunken ist.", "Wie fest schläfst du eigentlich bei Filmen", "Aaron")],
   "geheimnis": "Jetzt gestehst du beides: Frau Krawuttke ist heimlich in deiner Tasche mitgereist und irgendwann in der Nacht ausgebüxt – und dein Gym-Abo besteht aus zwei Saunabesuchen.",
   "ziele": [Z("Frag Kevin, ob er Leander nach 23:28 noch einmal gesehen hat.", "Kevin:K3F"),
             Z("Finde heraus, ob die Nachricht von 23:52 geplant war – und wann.", "Beweis:3", "Joy:J3b")],
   "status": "unschuldig",
  },
 },
}

# ---------------- Version 3: Motive, Lösung, Ziele
personen["Claudia"]["motiv"].update({
 "staerke": 5,
 "oeffentlicher_text": "Leander wollte Claudia um Mitternacht live auf Instagram als Diebin von 14.400 € Vereinsgeld hinstellen – mit einer gefälschten Quittung – und am 2. Januar Anzeige erstatten. Beweisen konnte sie ihre Unschuld nicht. Ruf, Ehrenamt, vielleicht ein Strafverfahren.",
})
personen["Kevin"]["motiv"].update({
 "oeffentlicher_text": "Leander hatte eine alte Sprachnachricht von Kevin über eine Datenbank-Abfrage. Laut Rede-Notiz sollte sie an Kevins Dienststelle gehen. Kevin sagt, die Mail sei nie rausgegangen, und Leander hätte sich damit ja selbst belastet.",
 "oeffentlicher_text_r3": "Die Mail mit Kevins Sprachnachricht war tatsächlich für 0:01 geplant – an seine Dienststelle. Wäre sie rausgegangen: Job weg, Strafverfahren.",
})
personen["Joy"]["motiv"]["oeffentlicher_text_r3"] = "Leander wollte Fernweh.ai am 2. Januar mit 51 % übernehmen. Sein Wandlungsrecht erlischt mit seinem Tod. Laut Joy hätte ihre Anwältin die Übernahme ohnehin gekippt."

loesung = ["""<div class='reveal'>Kevin</div>
<h2>Was wirklich geschah</h2>
<p><b>Die Zeit kippt:</b> Leander starb um <b>23:37</b>. Sein Puls stieg ab 23:32 – eine Minute, nachdem Kevin das Dach verlassen hatte. Die Nachricht „Komme gleich hoch“ wurde um <b>23:38</b> am Büro-iPad erstellt und per „Später senden“ auf 23:52 gelegt. Um 23:38 waren Greta, Aaron und Joy beim Wachsgießen auf dem Dach. Ohne Dach-Alibi: Kevin (23:31–23:42) und Claudia (allein im Kinoraum).</p>
<p><b>Das Täterwissen:</b> Um 23:38:31 wurde am iPad eine Mail gelöscht, geplant für 0:01 – genau die Uhrzeit, zu der laut Rede-Notiz Kevins Sprachnachricht an seine Dienststelle gehen sollte. In Runde 2 sagte Kevin: „Die Mail ist nie rausgegangen.“ Von einer Mail stand nirgends etwas, und sein Handy lag seit 0:20 bei der Polizei – bis dahin hatte ihm niemand aus Zürich geschrieben. Wissen konnte das nur, wer sie gelöscht hat.</p>
<p><b>Wem nützt die geplante Nachricht?</b> Nur jemandem, der um 23:52 sichtbar woanders ist. Kevin stand vor Joys Kamera und rief: „Joy, lies mal vor!“ Claudia lag allein im Kinoraum, ihr bringt die falsche Uhrzeit nichts – und Leons Nachricht von 23:36 las sie erst um 0:07.</p>
<p><b>Die Batterie-Lüge:</b> Kevin trug den Karton um 19:40 hoch (Aaron), um 22:50 stand er in der Garderobe (Fotobox), und es gab nur diese eine Batterie. Im Kofferraum konnte sie um 23:31 nicht liegen – er musste nie zum Auto.</p>
<p><b>Die Tat:</b> Kevin folgte Leander ins Büro, wo der ihm mit der 0:01-Mail drohte. Kevin riss die Schleife vom Griffbügel, schlug zu und wischte den Bügel ab. Das iPad lag entsperrt vor ihm, die Playlist lief – er musste nichts vorher wissen. Dann kippte er das Fenster, das um 23:26 noch zu war (Joy). Als Polizist wusste er: Bei −4 °C kühlt ein Körper so unberechenbar aus, dass niemand mehr über die Temperatur sagen kann, ob jemand um 23:37 oder um 23:52 starb („Nach Gefühl lässt sich die Todeszeit da nicht bestimmen“). Dass die Kälte den Tod eher früher wirken ließ, war ihm egal: Hauptsache, die Temperatur taugte nicht mehr als Beweis und alle verließen sich auf die Nachricht. Seine Rechnung wäre ohne Leanders Smartwatch aufgegangen. Er ließ die Tür angelehnt, holte die Batterie aus der Garderobe und war um 23:42 oben.</p>
<h2>Die falschen Fährten</h2>
<p><b>Greta:</b> Die Kettlebell war ihr Geschenk, die Abdrücke stammen vom Einpacken. <b>Die Türen:</b> Durch das gekippte Fenster zog es. Das Klappen um 23:48 war die angelehnte Bürotür im Luftzug, und zwischen 0:02 und 0:06 schob Frau Krawuttke sie auf – mit dem Glitzer der abgerissenen Schleife im Fell. <b>Aaron:</b> Streit und Schredder um 23:16, Leander lebte danach noch. <b>Joy:</b> Die Küche um 23:46 ist egal, um 23:38 stand sie auf dem Dach. <b>Claudia:</b> Sie schlief wirklich, wie bei jedem Film. Und Kevins gelöschte Mail hätte ihr nichts gebracht.</p>
<p class='small'><b>Epilog:</b> Kevin wird noch in der Nacht festgenommen. Auf Leanders Konto finden sich die 14.400 € – Claudias Verein bekommt sein Geld zurück. Jule lässt alle Mieter wohnen, und Greta läuft den HYROX jetzt doch allein. Schneller als je geplant.</p>"""]

ZIELE = {
 "Greta": {
  "1": [("Finde heraus, wie Leanders Hand sich anfühlte, als man ihn fand, und woran das liegen könnte.", ["Claudia:C1F1"]),
        ("Finde heraus, wer heute Abend schon Streit mit Leander hatte und worüber.", ["Joy:J1F2", "Aaron:A1a"])],
  "2": [("Finde heraus, wen Leander in seiner Rede besonders treffen wollte.", ["Aaron:A2F1", "Beweis:2"]),
        ("Finde heraus, ob die Nachricht von 23:52 beweist, dass Leander da noch lebte.", ["Kevin:K2F1", "Beweis:2", "Joy:J2a"])],
  "3": [("Finde heraus, wer wissen konnte, dass das iPad offen war.", ["Joy:J3F"]),
        ("Finde heraus, wer zur wahren Todeszeit kein Dach-Alibi hat.", ["Beweis:3", "Kevin:K1a", "Claudia:C1a", "Joy:J3a"])],
 },
 "Aaron": {
  "1": [("Finde heraus, was Leander zu Gretas Geschenk gesagt hat.", ["Greta:G1F2"]),
        ("Finde heraus, wer mit Leander heute Abend „noch etwas zu besprechen“ hatte – und ob dafür eine Karte im Karteikasten liegt.", ["Claudia:C1F2", "Beweis:1"])],
  "2": [("Finde heraus, was im September zwischen Leander und Kevin passiert ist.", ["Kevin:K2F2", "Beweis:2"]),
        ("Finde heraus, wer dafür gesorgt hat, dass alle die Nachricht von 23:52 mitbekommen.", ["Joy:J2F2"])],
  "3": [("Finde heraus, wie fest Claudia bei Filmen schläft.", ["Claudia:C3F"]),
        ("Finde heraus, wem die geplante Nachricht ein Alibi verschafft hat.", ["Beweis:3", "Joy:J2F2", "Kevin:K1b"])],
 },
 "Kevin": {
  "1": [("Finde heraus, ob die Kettlebell nach Aarons Streit noch unberührt war und wer danach noch mit Leander im Büro saß.", ["Greta:G1F1", "Joy:J1a"]),
        ("Finde heraus, wer zwischen 23:18 und 23:57 auf dem Dach stand.", ["Aaron:A1F1", "Greta:G1b"])],
  "2": [("Finde heraus, was zwischen 23:46 und 23:50 im Loft zu hören war.", ["Joy:J2F1"]),
        ("Finde heraus, ob Claudia ihre Unschuld beim Charity-Lauf beweisen kann und was Leander von ihr verlangt hat.", ["Claudia:C2F1"])],
  "3": [("Finde heraus, wie es um 23:54 im Flur vor dem Büro war.", ["Greta:G3F"]),
        ("Finde heraus, wer außer dir zur wahren Todeszeit allein war.", ["Claudia:C1a", "Beweis:3"])],
 },
 "Joy": {
  "1": [("Finde heraus, in welchem Zustand Claudia um 0:06 war.", ["Aaron:A1F2"]),
        ("Finde heraus, wer Leander außer dir etwas verdankt und keine Karte im Karteikasten hat.", ["Kevin:K1F1", "Beweis:1"])],
  "2": [("Finde heraus, wie die Bürotür zwischen 23:54 und 0:06 stand und wer vorbeikam.", ["Greta:G2F1", "Aaron:A2b"]),
        ("Finde heraus, wo Claudia war, nachdem sie ihre Karte bekommen hatte.", ["Claudia:C2F2"])],
  "3": [("Finde heraus, wer die Batterie mitgebracht hat.", ["Aaron:A3F"]),
        ("Finde heraus, ob die Geschichte vom klemmenden Kofferraum stimmen kann.", ["Beweis:3", "Aaron:A3F", "Kevin:K3a"])],
 },
 "Claudia": {
  "1": [("Finde heraus, ab wann du nachweislich geschlafen hast.", ["Joy:J1F1", "Kevin:K1F2"]),
        ("Finde heraus, wer zwischen 23:52 und 0:09 nicht auf dem Dach war.", ["Greta:G1c", "Aaron:A1b", "Joy:J1c"])],
  "2": [("Finde heraus, was Aaron und Leander sich um 23:12 an den Kopf geworfen haben.", ["Greta:G2F2"]),
        ("Finde heraus, warum am Griffbügel keine Abdrücke sind und was das über die Person verrät, die zugeschlagen hat.", ["Beweis:2", "Aaron:A2F2", "Greta:G2a"])],
  "3": [("Finde heraus, wann die Nachricht von 23:52 wirklich geschrieben wurde und wer in dieser Minute nicht auf dem Dach war.", ["Beweis:3", "Kevin:K3F", "Kevin:K1a"]),
        ("Finde heraus, wessen Drohung um 0:01 wahr werden sollte – und wer wissen konnte, was daraus wurde.", ["Beweis:3", "Beweis:2"])],
 },
}
for n, rr in ZIELE.items():
    for r, zl in rr.items():
        personen[n]["runden"][r]["ziele"] = [Z(t, *d) for t, d in zl]

schluesse = {
 "K1": "Wer war zwischen 23:52 und 0:09 nicht auf dem Dach? (scheinbare Tatzeit)",
 "K2": "Wer hat die Nachricht von 23:52 geschrieben?",
 "K3": "Wer war an der Tatwaffe bzw. an der Bürotür?",
 "K4": "Wer war um 23:37/23:38 (wahre Tatzeit) nicht auf dem Dach?",
 "K5": "Wer hat vorher mit Leander gestritten?",
 "K6": "Wen wollte Leander in seiner Rede bloßstellen?",
 "K7": "Woher kam die Batterie?",
}
H = lambda i, r, q, k, z, a=None, e=False: dict({"id": i, "runde": r, "quelle": q, "schluss": k, "zeigt_auf": z, "aufgeloest_in": a}, **({"entscheidend": True} if e else {}))
hinweise = [
 H("H1", 1, "Greta:G1c", "K1", "Greta", 3), H("H3", 1, "Aaron:A1b", "K1", "Aaron", 3), H("H5", 1, "Claudia:C1a", "K1", "Claudia", 3),
 H("H8", 1, "Joy:J1b", "K1", "Joy", 3),
 H("H7", 1, "Joy:J1a", "K2", "Joy", 3), H("H13", 2, "Beweis", "K2", "Joy", 3), H("H14", 2, "Joy:J2a", "K2", "Joy", 3),
 H("H16", 2, "Joy:J2F2", "K2", "Kevin"), H("H19", 3, "Beweis", "K2", "Kevin", None, True),
 H("H2", 1, "Beweis", "K3", "Greta", 3), H("H10", 2, "Beweis", "K3", "Greta", 3), H("H11", 2, "Aaron:A2b", "K3", "Greta", 3),
 H("H22", 3, "Claudia:C3a", "K3", "Greta", 3),
 H("H9", 1, "Kevin:K1a", "K4", "Kevin"), H("H18", 3, "Beweis", "K4", None), H("H23", 3, "Claudia:C3b", "K4", "Claudia", 3),
 H("H4", 1, "Beweis", "K5", "Aaron", 3), H("H24", 1, "Joy:J1F2", "K5", "Aaron", 3), H("H12", 2, "Greta:G2F2", "K5", "Aaron", 3),
 H("H6", 1, "Claudia:C1F2", "K6", "Claudia", 3), H("H15", 2, "Claudia:C2b", "K6", "Claudia", 3), H("H25", 2, "Aaron:A2F1", "K6", "Claudia", 3),
 H("H17", 2, "Kevin:K2a", "K7", "Kevin"), H("H26", 2, "Joy:J2F1", "K1", "Claudia", 3),
 H("H27", 3, "Beweis", "K6", "Kevin"), H("H28", 2, "Kevin:K2F2", "K6", "Kevin"), H("H20", 3, "Beweis", "K7", "Kevin"), H("H21", 3, "Aaron:A3F", "K7", "Kevin"),
]

F = {"meta": meta, "spieler": spieler, "opfer_karte": opfer, "grundriss_svg": grundriss,
     "regeln_extra": ["<b>Wegweiser-Fragen zuerst:</b> Unter „Diese Fragen stellst du“ steht, wen du was fragen sollst. Diese Fragen kommen in der Befragung vor allen anderen."],
     "taeter": T, "einfuehrung": einfuehrung, "beweise": beweise, "loesung": loesung,
     "personen": personen, "schluesse": schluesse, "hinweise": hinweise}
json.dump(F, open(os.path.join(HIER, "fall.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("fall.json geschrieben")
