# -*- coding: utf-8 -*-
# Öffentliche Umschläge: Einführung, Beweise, Lösung.

PLAN_SVG = """
<svg viewBox="0 0 420 560" class="plan" xmlns="http://www.w3.org/2000/svg" font-family="Inter, sans-serif">
 <defs>
  <pattern id="hatch" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
   <line x1="0" y1="0" x2="0" y2="6" stroke="#bbb" stroke-width="1"/></pattern>
 </defs>
 <!-- ======== ERDGESCHOSS ======== -->
 <text x="10" y="16" font-size="12" font-weight="700" fill="#7a1f1f">ERDGESCHOSS + ANBAU</text>
 <text x="210" y="34" font-size="9" fill="#2f5d3a" text-anchor="middle">▲ GARTEN (Rückseite, Norden)</text>
 <rect x="30" y="50" width="220" height="180" fill="none" stroke="#222" stroke-width="2.2"/>
 <line x1="110" y1="50" x2="110" y2="230" stroke="#222"/>
 <line x1="170" y1="50" x2="170" y2="230" stroke="#222"/>
 <line x1="30" y1="140" x2="110" y2="140" stroke="#222"/>
 <line x1="170" y1="140" x2="250" y2="140" stroke="#222"/>
 <text x="70" y="92" font-size="9" text-anchor="middle">Esszimmer</text>
 <text x="70" y="182" font-size="9" text-anchor="middle">Wohnzimmer</text>
 <text x="70" y="194" font-size="7.5" text-anchor="middle" fill="#555">Kamin · Baum</text>
 <text x="140" y="130" font-size="9" text-anchor="middle">Diele</text>
 <text x="140" y="142" font-size="9" text-anchor="middle">+ Treppe</text>
 <path d="M118 60 h44 M118 70 h44 M118 80 h44 M118 90 h44 M118 100 h44" stroke="#999"/>
 <text x="210" y="92" font-size="9" text-anchor="middle">HWR</text>
 <text x="210" y="104" font-size="7.5" text-anchor="middle" fill="#555">Hauswirtschaftsraum</text>
 <text x="210" y="178" font-size="9" text-anchor="middle">Küche</text>
 <rect x="215" y="145" width="32" height="26" fill="none" stroke="#777" stroke-dasharray="2 2"/>
 <text x="231" y="160" font-size="6.5" text-anchor="middle" fill="#555">Speise-</text>
 <text x="231" y="167" font-size="6.5" text-anchor="middle" fill="#555">kammer</text>
 <rect x="128" y="226" width="24" height="8" fill="#fff" stroke="#222"/>
 <text x="140" y="246" font-size="8" text-anchor="middle">Haustür</text>
 <text x="210" y="262" font-size="9" fill="#2f5d3a" text-anchor="middle">▼ STRASSE (Vorderseite, Süden)</text>
 <!-- Anbau -->
 <rect x="250" y="50" width="130" height="80" fill="none" stroke="#222" stroke-width="2.2"/>
 <line x1="250" y1="108" x2="315" y2="108" stroke="#222"/>
 <line x1="315" y1="50" x2="315" y2="130" stroke="#222"/>
 <text x="282" y="78" font-size="8.5" text-anchor="middle">Technik-</text>
 <text x="282" y="89" font-size="8.5" text-anchor="middle">raum</text>
 <text x="282" y="122" font-size="7.5" text-anchor="middle">Anbau-Diele</text>
 <text x="348" y="88" font-size="9" text-anchor="middle">Werkstatt</text>
 <text x="348" y="100" font-size="7" text-anchor="middle" fill="#555">Kaminofen</text>
 <rect x="246" y="112" width="8" height="14" fill="#fff" stroke="#222"/>
 <rect x="311" y="112" width="8" height="14" fill="#fff" stroke="#7a1f1f" stroke-width="1.5"/>
 <text x="316" y="145" font-size="7" text-anchor="middle" fill="#7a1f1f">Innentür (Riegel)</text>
 <rect x="335" y="46" width="22" height="8" fill="#fff" stroke="#7a1f1f" stroke-width="1.5"/>
 <text x="346" y="42" font-size="7" text-anchor="middle" fill="#7a1f1f">Seitentür</text>
 <line x1="270" y1="50" x2="294" y2="50" stroke="#2f6fb0" stroke-width="3"/>
 <text x="282" y="44" font-size="6.5" text-anchor="middle" fill="#2f6fb0">Fenster</text>
 <!-- Fuß Außentreppe -->
 <rect x="36" y="30" width="22" height="20" fill="url(#hatch)" stroke="#555"/>
 <text x="47" y="25" font-size="6.5" text-anchor="middle" fill="#555">Außentreppe</text>
 <text x="300" y="250" font-size="7" fill="#555">Fenster von Wohnzimmer und</text>
 <text x="300" y="259" font-size="7" fill="#555">Küche gehen nach vorne.</text>

 <!-- ======== OBERGESCHOSS ======== -->
 <g transform="translate(0,290)">
 <text x="10" y="16" font-size="12" font-weight="700" fill="#7a1f1f">OBERGESCHOSS + DACHBODEN</text>
 <text x="210" y="34" font-size="9" fill="#2f5d3a" text-anchor="middle">▲ GARTEN</text>
 <rect x="30" y="50" width="220" height="180" fill="none" stroke="#222" stroke-width="2.2"/>
 <line x1="110" y1="50" x2="110" y2="230" stroke="#222"/>
 <line x1="170" y1="50" x2="170" y2="230" stroke="#222"/>
 <line x1="30" y1="140" x2="110" y2="140" stroke="#222"/>
 <line x1="110" y1="160" x2="170" y2="160" stroke="#222"/>
 <line x1="170" y1="140" x2="250" y2="140" stroke="#222"/>
 <text x="70" y="86" font-size="8.5" text-anchor="middle">Gästezimmer</text>
 <text x="70" y="97" font-size="8.5" text-anchor="middle" font-weight="700">GARTEN</text>
 <text x="70" y="110" font-size="7.5" text-anchor="middle" fill="#555">Ruhama &amp; Erick</text>
 <text x="70" y="176" font-size="8.5" text-anchor="middle">Gästezimmer</text>
 <text x="70" y="187" font-size="8.5" text-anchor="middle" font-weight="700">STRASSE</text>
 <text x="70" y="200" font-size="7.5" text-anchor="middle" fill="#555">Grace &amp; Markus</text>
 <text x="140" y="96" font-size="9" text-anchor="middle">Flur</text>
 <text x="140" y="108" font-size="7" text-anchor="middle" fill="#555">Treppe +</text>
 <text x="140" y="117" font-size="7" text-anchor="middle" fill="#555">Klappleiter</text>
 <rect x="125" y="125" width="30" height="20" fill="none" stroke="#777" stroke-dasharray="3 2"/>
 <text x="140" y="196" font-size="9" text-anchor="middle">Bad</text>
 <text x="210" y="90" font-size="8.5" text-anchor="middle">Arbeitszimmer</text>
 <text x="210" y="102" font-size="7.5" text-anchor="middle" fill="#555">Joy</text>
 <text x="210" y="180" font-size="8.5" text-anchor="middle">Eltern-</text>
 <text x="210" y="191" font-size="8.5" text-anchor="middle">Schlafzimmer</text>
 <!-- Balkon + Außentreppe -->
 <rect x="36" y="30" width="68" height="20" fill="none" stroke="#222" stroke-width="1.5"/>
 <text x="70" y="43" font-size="7.5" text-anchor="middle">Balkon</text>
 <path d="M36 30 L14 30 L14 50 L36 50" fill="url(#hatch)" stroke="#555"/>
 <text x="12" y="62" font-size="6.5" fill="#555">Außentreppe</text>
 <text x="12" y="70" font-size="6.5" fill="#555">(in den Garten)</text>
 <!-- Anbau-Dach -->
 <rect x="250" y="50" width="130" height="80" fill="url(#hatch)" stroke="#999"/>
 <text x="315" y="94" font-size="8" text-anchor="middle" fill="#555">Dach Anbau</text>
 <text x="315" y="104" font-size="7" text-anchor="middle" fill="#555">(eingeschossig)</text>
 <text x="262" y="170" font-size="7.5" fill="#333">DACHBODEN: über dem ganzen OG,</text>
 <text x="262" y="180" font-size="7.5" fill="#333">nur über die Klappleiter im Flur.</text>
 <text x="262" y="190" font-size="7.5" fill="#333">Dachfenster zur Gartenseite.</text>
 <text x="210" y="262" font-size="9" fill="#2f5d3a" text-anchor="middle">▼ STRASSE</text>
 </g>
</svg>
"""

TRACKS_SVG = """
<svg viewBox="0 0 420 210" class="tracks" xmlns="http://www.w3.org/2000/svg" font-family="Inter, sans-serif">
 <text x="210" y="14" font-size="10" text-anchor="middle" fill="#2f5d3a">GARTEN (Rückseite) – Blick von oben</text>
 <rect x="20" y="150" width="250" height="40" fill="none" stroke="#222" stroke-width="2"/>
 <text x="145" y="174" font-size="9" text-anchor="middle">Haupthaus (Rückwand)</text>
 <rect x="270" y="130" width="130" height="60" fill="none" stroke="#222" stroke-width="2"/>
 <text x="335" y="172" font-size="9" text-anchor="middle">Anbau</text>
 <rect x="26" y="118" width="26" height="32" fill="none" stroke="#555"/>
 <path d="M26 124 h26 M26 130 h26 M26 136 h26 M26 142 h26" stroke="#888"/>
 <text x="39" y="112" font-size="8" text-anchor="middle">Außentreppe</text>
 <rect x="350" y="126" width="24" height="8" fill="#fff" stroke="#7a1f1f" stroke-width="1.5"/>
 <text x="362" y="146" font-size="7.5" text-anchor="middle" fill="#7a1f1f">Werkstatt-Seitentür</text>
 <rect x="300" y="128" width="22" height="4" fill="#2f6fb0"/>
 <text x="300" y="203" font-size="7" fill="#2f6fb0">Technikraum-Fenster ↑ (oben)</text>
 <path d="M54 130 C 120 70, 260 70, 352 126" fill="none" stroke="#7a1f1f" stroke-width="2" stroke-dasharray="5 4"/>
 <path d="M58 140 C 130 90, 260 88, 360 128" fill="none" stroke="#7a1f1f" stroke-width="2" stroke-dasharray="5 4"/>
 <text x="200" y="58" font-size="8.5" text-anchor="middle" fill="#7a1f1f">Spur A: Treppe → Werkstatt (Zehen zeigen zur Werkstatt)</text>
 <text x="200" y="124" font-size="8.5" text-anchor="middle" fill="#7a1f1f">Spur B: Werkstatt → Treppe (Zehen zeigen zur Treppe)</text>
 <path d="M408 205 L408 136 C408 131, 400 130, 376 130" fill="none" stroke="#2f5d3a" stroke-width="1.5" stroke-dasharray="2 3"/>
 <text x="414" y="104" font-size="7" text-anchor="end" fill="#2f5d3a">23:05 Matthias + Markus</text>
 <text x="414" y="113" font-size="7" text-anchor="end" fill="#2f5d3a">(Ostseite, von vorne)</text>
</svg>
"""

INTRO_DE = [
"""
<h1 class="title">Tannennacht im Haus Lärche</h1>
<p class="subtitle">Ein Weihnachts-Krimidinner in drei Gängen</p>
<p class="lead">Weihnachtsabend, 24. Dezember 2026. Seit dem Nachmittag tobt ein Schneesturm, wie ihn das Tal seit Jahrzehnten nicht
gesehen hat. Drinnen duftet es nach Zimt, frischem Lärchenholz und ein bisschen nach Stolz: Matthias und Dorit haben
ihr Haus fertig gebaut – das <b>Haus Lärche</b>, Holzbau vom Fundament bis zum First. Zum ersten Mal ist die ganze
Familie hier versammelt: Ruhama und Erick aus Kopenhagen, Joy aus Berlin, Grace und Markus aus NRW.</p>
<p>Und ein Gast, den niemand so richtig eingeladen hat: <b>Leopold Sternhagel</b>, 68, der neue Nachbar.
Bestsellerautor („Tannennacht“, 1,2 Millionen verkaufte Exemplare, verfilmt), Kaschmirschal, Zigarrenetui, siezt
grundsätzlich jeden – und trägt ein schwarzes Notizbuch bei sich, das er nie aus der Hand legt. Dorit hat ihn
eingeladen, weil „der arme Mann doch ganz allein ist“. Um 18:30 stand er mit einer Flasche Sekt vor der Tür.
Um 23:05 war er tot.</p>
<h2>Der Abend – was alle wissen</h2>
<table class="tl">
<tr><td>18:30</td><td>Sternhagel kommt. Weil niemand mit ihm gerechnet hat, wird schnell ein Notgeschenk organisiert.</td></tr>
<tr><td>19:00</td><td>Festessen.</td></tr>
<tr><td>20:35</td><td>Sternhagel steht auf und zitiert feierlich den berühmten ersten Satz aus „Tannennacht“:
<i>„Der Schnee fiel, als hätten die Wolken etwas zu verbergen.“</i> Höflicher Applaus.</td></tr>
<tr><td>21:30</td><td>Beim Dessert klopft er an sein Glas: „Mein nächster Roman spielt in einem Holzhaus. Mit einer
Familie. Mit Ihnen. Ich habe Sie alle beobachtet, und – wie soll ich sagen – jeder von Ihnen hat ein Geheimnis. Es steht
alles hier drin.“ Er klopft auf das schwarze Notizbuch. „Morgen früh lese ich Ihnen das erste Kapitel vor.“
Stille. Jemand lässt einen Löffel fallen.</td></tr>
<tr><td>21:50</td><td>Der Schneesturm hört schlagartig auf. Sternhagel verkündet: „Ich rauche jetzt eine Zigarre in
der Werkstatt. Ich wünsche nicht gestört zu werden.“ Matthias bringt ihn hin. Die Familie verteilt sich im Haus.</td></tr>
<tr><td>22:20</td><td>Im ganzen Haus flackert das Licht, das WLAN fällt für knapp eine Minute aus.</td></tr>
<tr><td>22:18–22:32</td><td>Nach und nach treffen alle sieben im Wohnzimmer ein; ab 22:30 wird Karten gespielt.</td></tr>
<tr><td>23:00</td><td>Dorit ruft: „Feuerzangenbowle!“ Matthias und Markus gehen Sternhagel holen.</td></tr>
<tr><td>23:05</td><td>Die Tür von der Anbau-Diele in die Werkstatt ist von innen verriegelt. Die beiden gehen außen
herum zur Seitentür – zu, aber nicht abgeschlossen. Drinnen liegt Leopold Sternhagel neben der Hobelbank. Neben ihm:
<b>König Knackfried</b>, Matthias' 1,20&nbsp;m großer, handgeschnitzter Eichen-Nussknacker. Umgekippt. Mit
eindeutigen Spuren. Das schwarze Notizbuch ist verschwunden.</td></tr>
</table>
""",
"""
<h2>Die Lage</h2>
<p>Die Straße ist dicht, der Räumdienst kommt frühestens morgen um sieben. Kriminalhauptkommissarin
<b>Ingrid Holle</b> hat am Telefon gesagt: „Fassen Sie nichts an, frieren Sie nicht, und reden Sie miteinander. Wenn
ich morgen früh komme, will ich einen Namen.“</p>
<p>Ihr seid die Familie. Ihr seid die Zeugen. Und – das wisst ihr alle – <b>eine Person an diesem Tisch war es</b>.
Vielleicht wisst ihr es selbst noch nicht einmal.</p>
<h2>Die Regeln in Kürze</h2>
<ol class="rules">
<li>Jede Runde gibt es einen <b>Beweis-Umschlag</b> für die Tischmitte und einen <b>persönlichen Umschlag</b> für jede Person. Persönliche Umschläge liest man nur selbst – niemandem zeigen!</li>
<li><b>„Pflicht“</b>-Infos musst du in dieser Runde von dir aus erzählen. <b>„Nur auf direkte Frage“</b>-Infos gibst du heraus, wenn jemand genau danach fragt.</li>
<li>Jede Person hat ein <b>peinliches Geheimnis</b>. Darüber darfst du in Runde 1 und 2 schweigen oder flunkern. In Runde 3 musst du es gestehen.</li>
<li>Ansonsten gilt: <b>Niemand lügt</b>. Ausnahme: die Person, die es getan hat. Sie erfährt es in Runde 2 – und darf ab dann lügen.</li>
<li>Am Ende schreibt jede Person einen <b>Haftbefehl</b>. Erst danach wird die Lösung geöffnet.</li>
</ol>
<p class="small">Ericks Umschläge enthalten zusätzlich eine Seite mit englischer Übersetzung. Deshalb sind sie dicker – das hat nichts zu bedeuten.</p>
""",
"""<h2 class="center">Das Haus Lärche – Grundriss</h2>
<p class="center small">von Matthias persönlich gezeichnet (Maßstab: „ungefähr“)</p>
""" + PLAN_SVG,
]

INTRO_EN = """
<h1 class="title">For Erick – English version</h1>
<p><b>The evening of December 24th, 2026.</b> A snowstorm has been raging since the afternoon. Matthias and Dorit have just finished
building their house, <b>Haus Lärche</b> (“Larch House”), timber from foundation to ridge. For the first time the whole
family is here: Ruhama and Erick from Copenhagen, Joy from Berlin, Grace and Markus from North Rhine-Westphalia.</p>
<p>And a guest nobody really invited: <b>Leopold Sternhagel</b>, 68, the new neighbour. Bestselling author
(“Tannennacht” – “Fir Night”, 1.2 million copies, made into a film), cashmere scarf, cigar case, always formal with
everyone – and a black notebook he never puts down. Dorit invited him because “the poor man is all alone”. He arrived at
18:30 with a bottle of sparkling wine. At 23:05 he was dead.</p>
<h2>The evening – what everybody knows</h2>
<table class="tl">
<tr><td>18:30</td><td>Sternhagel arrives. Since nobody expected him, an emergency present is quickly organised.</td></tr>
<tr><td>19:00</td><td>Christmas dinner.</td></tr>
<tr><td>20:35</td><td>Sternhagel stands and solemnly quotes the famous first sentence of “Tannennacht”: <i>“The snow fell as if the clouds had something to hide.”</i> Polite applause.</td></tr>
<tr><td>21:30</td><td>At dessert he taps his glass: “My next novel is set in a timber house. With a family. With you. I have observed you all, and every one of you has a secret. It's all in here.” He taps the black notebook. “Tomorrow morning I'll read you the first chapter.” Silence. Someone drops a spoon.</td></tr>
<tr><td>21:50</td><td>The storm stops abruptly. Sternhagel: “I shall now smoke a cigar in the workshop. I do not wish to be disturbed.” Matthias takes him there. The family scatters through the house.</td></tr>
<tr><td>22:20</td><td>All lights in the house flicker, the Wi-Fi drops for almost a minute.</td></tr>
<tr><td>22:18–22:32</td><td>One by one, all seven gather in the living room; from 22:30 they play cards.</td></tr>
<tr><td>23:00</td><td>Dorit: “Feuerzangenbowle!” (flaming punch). Matthias and Markus go to fetch Sternhagel.</td></tr>
<tr><td>23:05</td><td>The door from the annex corridor into the workshop is bolted from the inside. They go round the outside to the workshop's side door – closed but not locked. Sternhagel lies next to the workbench. Beside him: <b>King Knackfried</b>, Matthias's 1.20 m hand-carved oak nutcracker. Toppled. With unmistakable traces. The black notebook is gone.</td></tr>
</table>
<!--SPLIT--><h2>The situation</h2>
<p>The road is blocked until 7 a.m. Detective Chief Inspector <b>Ingrid Holle</b> said on the phone: “Don't touch
anything, don't freeze, and talk to each other. When I arrive tomorrow morning, I want a name.” One person at this
table did it – maybe without even knowing it yet.</p>
<h2>Rules in short</h2>
<ol class="rules">
<li>Each round: one <b>evidence envelope</b> for the middle of the table, one <b>personal envelope</b> per person. Never show yours.</li>
<li><b>“Pflicht”</b> (must share) – tell it this round on your own. <b>“Nur auf direkte Frage”</b> (only if asked directly) – reveal it when someone asks exactly that.</li>
<li>Everyone has an <b>embarrassing secret</b>: you may stay silent or fib about it in rounds 1 and 2; in round 3 you must confess.</li>
<li>Otherwise <b>nobody lies</b> – except the murderer, who finds out in round 2 and may lie from then on.</li>
<li>At the end everyone fills in an <b>arrest warrant</b> (“Haftbefehl”). Only then is the solution opened.</li>
</ol>
<p class="small">Floor plan: “Gästezimmer Garten” = garden guest room (yours), “Gästezimmer Straße” = street guest room, HWR = utility room, Werkstatt = workshop, Anbau = annex, Technikraum = tech room, Außentreppe = outside staircase, Dachboden = attic, Klappleiter = loft ladder.</p>
"""

# ------------------------------------------------------------------ BEWEISE
BEWEIS = {}

BEWEIS[1] = [
"""
<h1 class="title small-title">Beweise · Runde 1</h1>
<p class="center small">Bitte von <b>Markus</b> vorlesen lassen (er hat Sternhagel zusammen mit Matthias gefunden) und dann in die Tischmitte legen.</p>
<div class="doc protokoll">
<div class="doc-head">TATORTPROTOKOLL · Werkstatt Haus Lärche · aufgenommen 23:15<br>
<span>von Matthias und Markus, auf telefonische Anweisung von KHK Holle</span></div>
<ol>
<li><b>Innentür</b> (Anbau-Diele → Werkstatt): von innen verriegelt (Schubriegel vorgeschoben).</li>
<li><b>Seitentür</b> (Werkstatt → Garten, Rückseite): geschlossen, nicht abgeschlossen. Schlüssel steckt innen.</li>
<li><b>Fenster</b> der Werkstatt: alle zu, von innen vereist.</li>
<li><b>Fundort:</b> Sternhagel liegt neben der Hobelbank. Daneben König Knackfried (Eiche, 9&nbsp;kg), umgekippt. Keine brauchbaren Fingerabdrücke – abgewischt?</li>
<li><b>Kaminofen:</b> noch warm, Glut. In der Asche verkohlte Papierfetzen. KHK Holle: „Erst anfassen, wenn die Glut aus ist.“</li>
<li><b>Aschenbecher</b> auf der Hobelbank: eine Zigarre, ca. 3&nbsp;cm abgebrannt, ausgegangen. Daneben eine aufgerissene Zigarrenkiste und ein Schnipsel goldenes Geschenkpapier mit Sternchen.</li>
<li><b>Glühweinbecher:</b> halb voll, kalt.</li>
<li><b>Innentasche</b> des Jacketts: leer. Das schwarze Notizbuch fehlt.</li>
</ol>
</div>
<div class="doc lexikon">
<div class="doc-head">Aus Matthias' Regal: „Kleines Zigarren-Lexikon“, S. 41</div>
<p><i>Eine Corona brennt beim gemütlichen Rauchen etwa einen Zentimeter in vier Minuten. Legt man sie ab, geht sie nach
zwei bis drei Minuten von selbst aus.</i></p>
</div>
""",
"""
<div class="doc spuren">
<div class="doc-head">SPUREN IM SCHNEE · Skizze von Markus, 23:20</div>
""" + TRACKS_SVG + """
<ul>
<li>Der Schneefall hörte um <b>21:50</b> auf. Alle Spuren im Garten sind scharf und nicht zugeschneit – also nach 21:50 entstanden.</li>
<li>Hinten im Garten gibt es <b>nur zwei Spurenlinien</b>: zwischen dem Fuß der Außentreppe und der Werkstatt-Seitentür, eine hin, eine zurück. Profil: grobes Zickzack, Gummistiefel, ca. Größe 45 – in so großen Stiefeln kann aber fast jede Person laufen.</li>
<li>Vorne vor dem Haus: Spuren von Matthias' Lederstiefeln (feines Profil) vom Schneeschippen.</li>
<li>An der Ostseite: die Spuren von Matthias und Markus um 23:05 (von vorne zur Seitentür).</li>
</ul>
</div>
<div class="doc zeitung">
<div class="zeitung-kopf">DER WALDBOTE <span>· Dienstag, 3. November 2026 · Kultur im Tal</span></div>
<h3 class="zeitung-titel">Bestsellerautor baut im Tal: „Hier finde ich Ruhe für mein nächstes Buch“</h3>
<div class="zeitung-cols">
<p>Leopold Sternhagel (68) zieht aufs Land. Der Autor, der fast zwanzig Jahre im Ausland lebte und dort
Schreibwerkstätten für junge Autorinnen und Autoren leitete, gelang 2021 mit „Tannennacht“ der späte Durchbruch.
Der erste Satz – „Der Schnee fiel, als hätten die Wolken etwas zu verbergen“ – ist inzwischen ein geflügeltes Wort.</p>
<p>Kritiker lobten damals die „erstaunlich junge, frische Stimme“ des Romans, die man von Sternhagels früheren,
eher schwerfälligen Werken nicht kannte. Sternhagel selbst sagt dazu nur: „Man wächst an seinen Schülern.“
Sein neues Buch soll im Herbst erscheinen. Arbeitstitel: geheim.</p>
</div>
</div>
<div class="en-box"><b>For Erick (summary):</b> Crime-scene report: inner door bolted from inside; side door to the garden
closed but unlocked; windows iced shut; body by the workbench next to the toppled 9-kg nutcracker, prints wiped; stove
still warm with charred paper in the ashes; cigar burnt ~3 cm and gone out, next to a torn-open cigar box and a scrap of
gold star-patterned gift paper; mulled wine half full, cold; notebook missing. Cigar lexicon: a corona burns ~1 cm per 4
minutes; put down, it goes out after 2–3 minutes. Snow tracks: snowfall stopped at 21:50; in the back garden only two lines
of rubber-boot tracks (zigzag, ~size 45) between the foot of the outside staircase and the workshop side door, one there,
one back. Front: Matthias's leather boots (shovelling). East side: Matthias &amp; Markus at 23:05. Newspaper (Nov 2026):
Sternhagel lived almost 20 years abroad leading writing workshops for young authors; “Tannennacht” (2021) was his late
breakthrough; critics praised its “astonishingly young, fresh voice”, unlike his earlier clumsy books. His comment:
“One grows with one's students.”</div>
""",
]

BEWEIS[2] = [
"""
<h1 class="title small-title">Beweise · Runde 2</h1>
<p class="center small">Bitte von <b>Dorit</b> vorlesen lassen und dann in die Tischmitte legen.</p>
<div class="doc">
<div class="doc-head">1 · Aus der Ofenasche geborgen (nachdem die Glut aus war)</div>
<div class="burnt">
<p>…yon, Herbst 2019 – Atelier …</p>
<p>…das Manuskript … „La nuit des s…</p>
<p>…übersetzt, gekürzt … „Tannennacht“ …</p>
<p>…sie dürfen es NIE erfahren …</p>
</div>
<p class="small">Handschrift: eindeutig Sternhagels. Es ist eine herausgerissene Notizbuchseite.</p>
</div>
<div class="row2" style="margin-bottom:-1mm">
<div class="doc">
<div class="doc-head">2 · Aus Sternhagels Brieftasche</div>
<div class="visitenkarte">
<div class="vk-name">Léon Sterne</div>
<div class="vk-sub">Ateliers d'écriture · Vieux-Lyon</div>
<div class="vk-sub">2008 – 2020</div>
</div>
<p class="small">Auf der Rückseite, mit Kuli: „nom de plume – L.&nbsp;S.“</p>
</div>
<div class="doc">
<div class="doc-head">3 · Sternhagels Fitnessuhr</div>
<div class="uhr">
<div class="uhr-display">LETZTE BEWEGUNG<br><b>22:13</b><br><span>Schritte heute: 4.311</span></div>
</div>
</div>
</div>
<div class="doc">
<div class="doc-head">4 · Fundbericht Balkon (Gästezimmer Garten), 00:20</div>
<p>Alle Jacken und Schuhe im Haus wurden auf Bitte von KHK Holle geprüft. Auf dem Balkon des
<b>Gästezimmers Garten</b> hängen an den Wandhaken: <b>Gummistiefel</b>, Gr.&nbsp;45, grobes Zickzack-Profil – passt
genau zu den Spuren im Garten. Daneben eine <b>rot-schwarz karierte Holzfällerjacke</b>. Beides nass, darunter eine
Pfütze Schmelzwasser. Die Jacke riecht nach Holzrauch und Zigarre. Nass sind sonst nur Matthias' Lederstiefel und
Daunenjacke (Schippen) und Markus' Turnschuhe (Rundgang um 23:05); alles andere im Haus ist trocken.</p>
</div>
<div class="doc">
<div class="doc-head">5 · KHK Holle am Telefon, 00:40</div>
<p><i>„Ich habe mit der Rechtsmedizin gesprochen. Nach Ihrer Beschreibung: ein einzelner, heftiger Schlag. Kein Kampf.
Er stand der Person gegenüber und hat nicht um Hilfe gerufen – er hat sie hereingelassen und mit ihr geredet.“</i></p>
</div>
<div class="en-box"><b>For Erick (summary):</b> (1) From the stove ashes, a torn-out notebook page in Sternhagel's
handwriting: “…yon, autumn 2019 – Atelier… / …the manuscript… ‘La nuit des s…’ / …translated, shortened…
‘Tannennacht’… / …they/she must NEVER find out…”. (2) Business card in his wallet: “Léon Sterne – writing workshops, Vieux-Lyon,
2008–2020”, on the back: “pen name – L. S.” (3) His fitness watch: last movement 22:13. (4) On the balcony of the garden
guest room: rubber boots size 45 with zigzag soles (match the tracks) and a red-black checked lumberjack jacket – both wet,
puddle beneath, jacket smells of wood smoke and cigar; apart from Matthias's leather boots and down jacket (shovelling) and Markus's trainers (23:05 walk), everything else in the house is dry. (5) DCI Holle: a
single heavy blow, no struggle; he let the person in and talked with them.</div>
""",
]

BEWEIS[3] = [
"""
<h1 class="title small-title">Beweise · Runde 3</h1>
<p class="center small">Bitte von <b>Ruhama</b> vorlesen lassen und dann in die Tischmitte legen.</p>
<div class="doc">
<div class="doc-head">FUNDSACHE · 01:30</div>
<p>Markus wollte für die Kommissarin den Weg hinter dem Haus freischaufeln. Unter der untersten Stufe der
<b>Außentreppe</b>, halb im Schnee, Einband nach oben, nicht eingeschneit: <b>Sternhagels schwarzes Notizbuch</b>.
Die Einträge des Abends:</p>
</div>
<div class="notizbuch">
<p><span class="nb-t">18:40</span> G. verpackt ein Geschenk in 38 Sekunden. Stoppt sich selbst mit. Im Koffer: 40 Rollen Papier! Trainiert für <i>irgendwas</i>. → Kapitel 3: „Die Packerin“.</p>
<p><span class="nb-t">18:45</span> D. – Ordner im HWR, Karton „Steuer 2019“: „PROJEKT 55 – 55 Dinge, die ich mit 55 endlich mache“. Punkt 17: Tango. Farbcodiert. Herrlich.</p>
<p class="nb-torn">[ Hier ist eine Seite herausgerissen. Am Falz ist nur noch zu lesen: „19:1…“ ]</p>
<p><span class="nb-t">19:30</span> R. – die „selbst gebackenen“ Kardamomkringel: Bageri Bølle, Nørrebro. Ich erkenne die Schleife.</p>
<p><span class="nb-t">20:10</span> M. – 38&nbsp;cm. Er weiß es. Ich weiß es. Nach Neujahr weiß es mein Anwalt.</p>
<p><span class="nb-t">21:00</span> Mk. schleppt eine Spielkonsole auf den Dachboden. Bildschirmverbot der Hausherrin! Köstlich.</p>
<p><span class="nb-t">21:05</span> J. mit Laptop vor dem Technikraum. „Projekt Lichterloh“?? Hackt das Haus ihrer eigenen Eltern.</p>
<p class="nb-last">Letzte Seite, groß unterstrichen: <u>„Kalte Nacht, tödliche Nacht“</u> – Roman in sieben Geheimnissen.</p>
</div>
<div class="en-box"><b>For Erick (summary):</b> At 01:30 Markus, shovelling the path behind the house, finds
Sternhagel's black notebook under the bottom step of the outside staircase, half in the snow, not snowed over. Tonight's
entries: 18:40 G. wraps a present in 38 seconds, 40 rolls of paper in her suitcase, “training for something”. 18:45 D. –
binder “PROJECT 55 – 55 things I'll finally do at 55” hidden in a box labelled “Taxes 2019”. <b>[One page torn out – only “19:1…” is
legible at the fold.]</b> 19:30 R. – the “home-baked” cardamom pastries are from Bageri Bølle, Nørrebro. 20:10 M. –
38 cm, “after New Year my lawyer will know”. 21:00 Mk. carries a game console into the attic despite the screen ban.
21:05 J. with laptop at the tech room, “Project Lichterloh”, hacking her parents' house. Last page: “Cold Night, Deadly
Night – a novel in seven secrets”.</div>
""",
]

# ------------------------------------------------------------------ LÖSUNG
LOESUNG = [
"""
<h1 class="title">Die Lösung</h1>
<p class="center small">Erst öffnen, wenn alle Haftbefehle abgegeben sind. Laut vorlesen – langsam, mit Pausen.</p>
<div class="reveal">Es war <b>ERICK</b>.</div>
<h2>Die Geschichte in einer Minute</h2>
<p>Im Herbst 2019 gab Erick in Lyon sein Krimimanuskript <i>„La nuit des sapins“</i> – „Die Nacht der Tannen“ – dem
Leiter einer Schreibwerkstatt: <b>Léon Sterne</b>. Der lobte es und verschwand. 2021 erschien <b>„Tannennacht“</b>. Als
Sternhagel um 20:35 „seinen“ berühmten ersten Satz zitierte, erkannte Erick seinen eigenen.</p>
<p>Um 22:02 startete Erick sein Demo „Snow over Nyhavn“ in Endlosschleife über den Deckenlautsprecher – sein Alibi.
Auf dem Balkon zog er Matthias' Gummistiefel und die karierte Jacke an, ging über die Außentreppe durch den Garten zur
Werkstatt-Seitentür und stellte Sternhagel zur Rede. „Beweise? Hah! Wer würde Ihnen das glauben?“ Um 22:13 schlug er
mit König Knackfried zu. Er riss die Seite über sich aus dem Notizbuch, verbrannte sie im Ofen (die Klappe quietschte)
und floh um 22:17 durch die Seitentür. Er wartete hinter dem Holzstapel, bis um 22:20 das Licht flackerte,
und stieg um 22:21 die Außentreppe hinauf – dabei rutschte ihm das
Notizbuch aus der Jackentasche.</p>
<p>Verraten hat ihn ausgerechnet Joys Lichterloh-Test: Um 22:20 fiel das WLAN aus, und die „Gitarre“ verstummte –
exakt mit dem Router – und machte 42 Sekunden später mitten im Wort weiter. Kein Mensch spielt so. Ein Stream schon.</p>
<h2>Die Beweiskette</h2>
<ol class="chain">
<li><b>Tatzeit 22:13.</b> Dorit hört um 22:12 das Lachen und um 22:13 das Rumms · Fitnessuhr: letzte Bewegung 22:13 · Zigarre um 21:58 angezündet, nur 3&nbsp;cm abgebrannt · um 22:16 quietscht die Ofenklappe (Joy, Dorit): Jemand war nach dem Schlag noch in der Werkstatt und verbrannte Papier.</li>
<li><b>Der Weg führte über die Außentreppe.</b> Innentür von innen verriegelt (Matthias hörte den Riegel um 22:00) · Dorit im HWR: niemand ging in den Anbau außer Joy · nur zwei Spurenlinien: Außentreppe ↔ Werkstatt · Joy sieht um 22:17 die karierte Jacke Richtung Außentreppe · Markus sieht um 22:21 jemanden hinauf ins Gästezimmer Garten steigen · Grace hört um 22:21:50 Schritte auf dem Balkon · nasse Stiefel und Jacke am Balkon · Notizbuch unter der Treppe.</li>
<li><b>Ericks Alibi ist ein Stream.</b> Smart-Home-Protokoll: „Pixel-7“ = Ericks altes Pixel (Ruhama), Demo, Wiederholen EIN, Unterbrechung 22:20:05–22:20:47, Fortsetzung bei 3:10 · Graces Video-Ton: Musik stoppt mit dem Licht und setzt mitten im Wort wieder ein · Ruhama: Deckenlautsprecher per Handy-App; Patzer samt Lachen sind auf der Demo-Aufnahme; ihre Schleife um den Gitarrenkoffer: unberührt.</li>
<li><b>Das Motiv: das gestohlene Buch.</b> Zeitung: Sternhagels „erstaunlich junge Stimme“, Schreibwerkstätten im Ausland · Visitenkarte „Léon Sterne, Vieux-Lyon“ · verkohlte Seite: „…yon, Herbst 2019 … Manuskript … La nuit des s…“ · Grace: Ericks Manuskript hieß „La nuit des sapins“, Lyon 2019 · Dorit: Männerstimme „…mein Buch … seit sieben Jahren …“ (schließt Ruhama aus) · Markus: Erick um 20:45 fassungslos mit dem Buch · Dorit: der verschüttete Rotwein · Notizbuch: Nur Erick hat keinen Eintrag – die Seite „19:1…“ fehlt, und um 19:15 hatte Sternhagel Erick angeblafft.</li>
</ol>
""",
"""
<h2>Und alle anderen? Alibis um 22:13 und 22:21</h2>
<table class="alibi">
<tr><th>Person</th><th>22:13 (Tat)</th><th>22:21 (Rückweg über die Treppe)</th></tr>
<tr><td>Matthias</td><td>vorne an der Grundstücksecke (Foto 22:12; Grace, Ruhama sehen ihn)</td><td>kommt durch die Haustür (Dorit, Ruhama)</td></tr>
<tr><td>Dorit</td><td>im HWR; Innentür verriegelt; Joy sieht sie 22:15</td><td>im Wohnzimmer (Ruhama, Matthias)</td></tr>
<tr><td>Ruhama</td><td>Küche/Speisekammer (Matthias sieht sie 22:08 und 22:16)</td><td>im Wohnzimmer (Dorit, Matthias)</td></tr>
<tr><td>Joy</td><td>kommt 22:14 die Treppe herunter (Ruhama, Grace), 22:15 im HWR (Dorit)</td><td>im Technikraum (Protokoll)</td></tr>
<tr><td>Grace</td><td>Zeitraffer-Video 22:06–22:24</td><td>Video läuft</td></tr>
<tr><td>Markus</td><td>Raid-Chat: „HEAL! Ich sterbe!!“ um 22:13</td><td>am Dachfenster – er ist der Zeuge</td></tr>
<tr><td><b>Erick</b></td><td><b>„spielt Gitarre“ – nur ein Stream</b></td><td><b>niemand sieht ihn – außer Markus, auf der Treppe</b></td></tr>
</table>
<h2>Die falschen Fährten</h2>
<ul class="herrings">
<li><b>Matthias:</b> Stiefel (Gr. 45, seine Größe), Jacke und Nussknacker gehören ihm, die 38&nbsp;cm sind ein Motiv – aber Sternhagel hatte den Grenzstein selbst versetzt, und Matthias suchte vorne den echten.</li>
<li><b>Dorit:</b> saß direkt neben dem Anbau und hörte alles – weil sie dort ihren Projekt-55-Ordner („55 Dinge mit 55“) versteckte.</li>
<li><b>Joy:</b> war neben der Werkstatt und verursachte das Flackern – Projekt Lichterloh. Ihr Hackathon in Lyon war Zufall.</li>
<li><b>Grace:</b> ihr Goldpapier lag am Tatort – vom Notgeschenk. Allein im Zimmer – beim Verpack-Training.</li>
<li><b>Ruhama:</b> allein in der Küche, ihr Balkon, und um 21:45 drohte sie Sternhagel („…sind Sie erledigt!“) – es ging um die Kringel von Bageri Bølle, die sie gerade umfüllte.</li>
<li><b>Markus:</b> verschwunden, Dachfenster über dem Balkon offen, 2019 in Lyon – aber Raid-Chat um 22:13, vier Meter Blech bis zum Balkon, Lyon nur Interrail. Er schaute nur hinaus und wurde zum Zeugen.</li>
<li><b>Erick:</b> nahm heimlich auf – für einen Familien-Weihnachtssong. Das war echt. Der Rest leider auch.</li>
</ul>
<h2>Punkte für die Haftbefehle</h2>
<p>Richtiger Name: <b>3 Punkte</b> · Motiv (gestohlenes Buch / Lyon): <b>+1</b> · Weg (Balkon, Außentreppe, Stiefel): <b>+1</b> · Alibi-Trick (Musik-Stream): <b>+1</b>. Wer am meisten Punkte hat, ist <b>Meisterdetektiv*in</b>. Erick bekommt 1 Punkt für jede Person, die jemand anderen angeklagt hat.</p>
<div class="en-box"><b>For Erick:</b> Yes – it was you. Sternhagel stole your manuscript in Lyon in 2019 and turned it into
“Tannennacht”. Your alibi was the demo streaming on repeat; Joy's light-show test cut the Wi-Fi at 22:20 and the “guitar”
stopped with the router and resumed mid-word. You waited behind the woodpile until the lights flickered; Markus saw you climb the outside staircase at 22:21, the notebook fell under
the stairs, and Ruhama's ribbon on your guitar case was never touched. Take a bow.</div>
""",
]
