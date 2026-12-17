# -*- coding: utf-8 -*-
# Inhalte der persönlichen Umschläge (Runde 1-3). Enthält Spoiler.

ORDER = ["Matthias", "Dorit", "Ruhama", "Joy", "Grace", "Markus", "Erick"]

UNSCHULDIG = "Du bist unschuldig."
TAETER = "Du bist der Täter."

STATUS_RULE_INNOCENT_R2 = ("Du darfst ab jetzt nicht lügen. Nur über dein eigenes Geheimnis darfst du "
                           "in dieser Runde noch schweigen oder flunkern.")
STATUS_RULE_INNOCENT_R3 = ("Du darfst nicht lügen. In dieser Runde musst du dein Geheimnis gestehen.")

P = {1: {}, 2: {}, 3: {}}

# ---------------------------------------------------------------- RUNDE 1
P[1]["Matthias"] = dict(
    rolle="Der Bauherr. 57 Jahre, Holzbau-Ingenieur, hat mit Dorit das Haus Lärche gebaut und jeden Balken "
          "persönlich begrüßt. Sein zweiter Stolz: König Knackfried, ein 1,20&nbsp;m großer Eichen-Nussknacker, "
          "selbst geschnitzt. Matthias kennt jede Schraube im Haus – und jeden Zentimeter des Grundstücks. Leider.",
    abend=[
        ("21:50", "Du bringst Sternhagel in die Werkstatt, machst ihm den Kaminofen an und holst Brennholz."),
        ("21:58", "Er zündet sich eine Zigarre an und sagt süffisant: „Ihre Werkstatt steht übrigens 38 Zentimeter "
                  "auf meinem Grund. Frohe Weihnachten, Herr Ingenieur.“"),
        ("22:00", "Du gehst durch die Innentür zurück. Hinter dir klackt der Riegel: Er hat sich eingeschlossen."),
        ("22:00–22:08", "Wohnzimmer. Du machst Kaminfeuer, Dorit ist dabei."),
        ("22:08", "Du gehst vorne raus zum Schneeschippen – grüne Daunenjacke, Lederstiefel."),
        ("22:21", "Das Licht flackert, du stürmst durch die Haustür rein. Im Wohnzimmer sitzen Dorit und Ruhama."),
        ("23:05", "Du findest Sternhagel, zusammen mit Markus."),
    ],
    pflicht=[
        "Dass Sternhagel sich um 22:00 eingeriegelt hat – du hast den Riegel klacken hören.",
        "Dass er seine Zigarre um 21:58 angezündet hat.",
        "Dass du von 22:08 bis 22:21 vorne beim Schippen warst.",
    ],
    frage=[
        "Was Sternhagel um 21:58 zu dir gesagt hat. (Gehört zu deinem Geheimnis – du darfst ausweichen.)",
        "Beim Schippen hast du Ruhama durchs Küchenfenster gesehen: um 22:08 und noch mal gegen Viertel nach.",
    ],
    geheimnis="Seit einer Woche behauptet Sternhagel, deine Werkstatt stehe 38&nbsp;Zentimeter auf seinem Grundstück. "
              "Er droht mit Anwalt und Abrissbagger. Für einen Holzbau-Ingenieur ist das ungefähr so peinlich wie für "
              "einen Bäcker, der die Hefe vergisst. Niemand weiß davon – nicht einmal Dorit.",
    ziele=["Halte die 38 Zentimeter geheim, solange es geht.",
           "Finde heraus, wer nach 22:00 allein war – vor allem Joy und Grace.",
           "Wer weiß, wo das schwarze Notizbuch ist?"],
)

P[1]["Dorit"] = dict(
    rolle="Die Hausherrin. 54 Jahre – in einer Woche 55, aber das muss ja keiner wissen. Strukturgenie: Bei Dorit "
          "hat sogar die Gewürzschublade ein Inhaltsverzeichnis. Hat Sternhagel eingeladen, weil man an Heiligabend "
          "niemanden allein lässt. Bereut es seit 21:30 ein ganz kleines bisschen.",
    abend=[
        ("21:50–22:00", "Küche, Glühwein nachfüllen. Ruhama und Grace spülen."),
        ("22:00–22:10", "Wohnzimmer mit Matthias, Kaminfeuer. Um 22:08 geht er vorne raus zum Schippen."),
        ("22:10–22:20", "Hauswirtschaftsraum (HWR), direkt neben der Tür zur Anbau-Diele. Warum? Siehe Geheimnis."),
        ("ca. 22:12", "Durch die geschlossenen Türen hörst du Sternhagel schallend lachen: "
                      "„Beweise? Hah! Wer würde Ihnen das glauben?“"),
        ("22:13", "Ein dumpfes Rumms. Du denkst: Ihm ist ein Holzscheit runtergefallen."),
        ("22:15", "Joy kommt in Socken durchs HWR, Laptop unterm Arm, murmelt „nur kurz was am Router“ und "
                  "verschwindet in die Anbau-Diele."),
        ("22:20", "Zurück ins Wohnzimmer. Genau als du reinkommst, flackert das Licht. Ruhama sitzt schon da, mit "
                  "einer Keksdose. Um 22:21 stürmt Matthias durch die Haustür."),
    ],
    pflicht=[
        "Das Lachen um 22:12 (wörtlich!) und das Rumms um 22:13.",
        "Dass du um 22:20 mit Ruhama im Wohnzimmer warst, als das Licht flackerte.",
    ],
    frage=[
        "Dass Joy um 22:15 durchs HWR in den Anbau ging.",
        "Grace hat um 18:40 Sternhagels Notgeschenk verpackt – eine Kiste Zigarren aus Matthias' Vorrat – in "
        "unter einer Minute, mit glitzerndem Goldpapier.",
    ],
    geheimnis="Projekt&nbsp;55. In einem farbcodierten Ordner planst du heimlich „55 Dinge, die ich mit 55 endlich "
              "mache“: Tango-Kurs, Motorradführerschein, einmal beim Familien-Monopoly gewinnen, die Steuererklärung "
              "in 55 Minuten. Mit Zeitplan, Budget und Ampelsystem. Der Ordner steckt im HWR im Karton „Steuer 2019“, wo garantiert "
              "niemand sucht. Sternhagel hat ihn um 18:45 trotzdem gefunden („Ich suchte das Gäste-WC“) und gegrinst: "
              "„Herrlich. Das kommt ins Buch.“",
    ziele=["Projekt 55 bleibt geheim.",
           "Finde heraus, was Joy im Anbau wollte.",
           "Mit wem hat Sternhagel um 22:12 gestritten?"],
)

P[1]["Ruhama"] = dict(
    rolle="Die Weltbürgerin. 30 Jahre, lebt mit Erick in Kopenhagen, Master in Global Studies, will die Welt "
          "retten – notfalls Land für Land. Verhandelt alles, sogar den letzten Bratapfel. Gewinnt seit drei Jahren "
          "den Familien-Plätzchenwettbewerb mit ihren Kardamomkringeln. Verdächtig souverän.",
    abend=[
        ("21:50–22:05", "Küche, spülen mit Grace. Gegen 22:05 geht Grace nach oben."),
        ("22:05–22:18", "Küche und Speisekammer, allein. Warum? Siehe Geheimnis."),
        ("22:08 / 22:16", "Durchs Küchenfenster siehst du Papa vorne Schnee schippen. Beim zweiten Mal winkt ihr euch zu."),
        ("ca. 22:14", "Joy kommt die Treppe runter und läuft durch die Küche Richtung HWR: „Muss kurz in den "
                      "Technikraum.“ Sie trägt Socken und hat ihren Laptop dabei."),
        ("22:18", "Du gehst mit einer Keksdose ins Wohnzimmer. Dort ist niemand."),
        ("22:20", "Mama kommt rein – genau da flackert das Licht. Um 22:21 stürmt Papa durch die Haustür."),
        ("ab 22:30", "Kartenspiel mit allen."),
    ],
    pflicht=[
        "Dass Joy um ca. 22:14 durch die Küche zum Technikraum ging.",
        "Dass Papa um 22:08 und um 22:16 vorne beim Schippen war.",
    ],
    frage=[
        "Um 21:50 hat Erick gesagt, er gehe nach oben, an einem Lied arbeiten.",
        "Was du von 22:05 bis 22:18 genau gemacht hast. (Gehört zu deinem Geheimnis – du darfst ausweichen.)",
    ],
    geheimnis="Die Kardamomkringel sind nicht von dir. Sie sind von „Bageri Bølle“ in Nørrebro, Kopenhagen. Du "
              "schmuggelst sie jedes Jahr im Koffer ein und füllst sie heimlich in Mamas Plätzchendosen um – genau das "
              "hast du von 22:05 bis 22:18 in der Speisekammer gemacht. Drei Siege, null Mal selbst gebacken. "
              "Sternhagel hat um 19:30 einen Kringel probiert und gesagt: „Bageri Bølle, Nørrebro. Diese Schleife "
              "erkenne ich überall.“",
    ziele=["Rette deinen Plätzchen-Titel.",
           "Wer war nach 22:00 im Anbau?",
           "Was hat Papa vorne so lange gemacht?"],
)

P[1]["Joy"] = dict(
    rolle="Die Tüftlerin. 29 Jahre, lebt in Berlin, baut Dinge, die es vorher nicht gab – am liebsten nachts, am "
          "liebsten mit Laptop. Kennt das Smart Home ihrer Eltern besser als die Eltern selbst. Schläft im "
          "Arbeitszimmer: Schlafsofa, drei Ladekabel, kreatives Chaos (Dorit leidet still).",
    abend=[
        ("21:50–22:13", "Arbeitszimmer im OG (Gartenseite, Rollo unten), Laptop auf. Warum? Siehe Geheimnis."),
        ("22:14", "Du gehst die Treppe runter und durch die Küche – Ruhama steht dort."),
        ("22:15", "Durchs HWR: Mama sitzt auf dem Boden vor einem Karton und klappt hektisch einen Ordner zu. Du gehst "
                  "weiter in die Anbau-Diele. Die Tür zur Werkstatt am Ende der Diele ist zu. Du gehst nicht hinein."),
        ("22:15–22:25", "Technikraum (zwischen HWR und Werkstatt, kleines Fenster zum Garten)."),
        ("22:20", "Das Licht flackert im ganzen Haus. Das könnte … mit dir zu tun haben."),
        ("22:25", "Zurück durchs (inzwischen leere) HWR ins Wohnzimmer."),
    ],
    pflicht=[
        "Deinen Weg um 22:14/22:15 – und dass Mama um 22:15 im HWR saß.",
        "Dass du von 22:15 bis 22:25 im Technikraum warst. (Was du dort gemacht hast, ist dein Geheimnis.)",
    ],
    frage=[
        "Um ca. 22:16 hast du durch die Wand aus der Werkstatt ein metallisches Quietschen gehört, wie von einer "
        "Ofenklappe, und Papierrascheln. Du dachtest: Sternhagel legt Holz nach.",
        "Du warst den ganzen Abend in Socken.",
    ],
    geheimnis="„Projekt Lichterloh“: Um Mitternacht sollte das ganze Haus im Takt von „Jingle Bells“ blinken – "
              "Lichterketten, Deckenlampen, sogar die Dunstabzugshaube. Eine Überraschung für Mama und Papa, per "
              "Smart-Home-Hack. Der Test um 22:20 lief … etwas zu gut. Sternhagel hat dich um 21:05 mit Laptop vor "
              "dem Technikraum erwischt: „Hackt das Haus ihrer eigenen Eltern. Köstlich.“",
    ziele=["Lichterloh bleibt geheim – sonst ist die Überraschung hin.",
           "Was hat Mama im HWR versteckt?",
           "Wer hatte einen Grund, das Notizbuch zu wollen?"],
)

P[1]["Grace"] = dict(
    rolle="Die Menschenkennerin. 27 Jahre, lebt mit Markus in NRW. Liest Menschen wie offene Bücher und verpackt "
          "Geschenke, als wären sie Origami. Hat Sternhagel um 18:40 in Rekordzeit ein Notgeschenk eingepackt, weil "
          "niemand mit ihm gerechnet hatte.",
    abend=[
        ("21:50–22:05", "Küche, spülen mit Ruhama."),
        ("22:05", "Du gehst hoch ins Gästezimmer Straße (dein und Markus' Zimmer, Fenster nach vorne). Dort bleibst "
                  "du bis 22:25. Warum? Siehe Geheimnis."),
        ("ab 22:05", "Durch die Holzwand hörst du Erick nebenan im Gästezimmer Garten Gitarre spielen. Immer dasselbe "
                     "Lied, vier-, fünfmal hintereinander, mit einem kleinen Patzer immer an derselben Stelle. "
                     "Du denkst: Fleißig, der Mann übt."),
        ("ca. 22:15", "Blick aus dem Fenster: Papa steht vorne an der linken Grundstücksecke, in grüner Daunenjacke, "
                      "bückt sich und leuchtet mit dem Handy in den Schnee."),
        ("22:20", "Das Licht flackert."),
        ("22:25", "Du gehst runter ins Wohnzimmer."),
    ],
    pflicht=[
        "Dass du Erick ab 22:05 nebenan spielen gehört hast.",
        "Dass Papa um ca. 22:15 vorne an der Grundstücksecke war.",
    ],
    frage=[
        "Das Notgeschenk von 18:40: eine Kiste Zigarren aus Papas Vorrat, verpackt in deinem goldenen Sternchenpapier "
        "„Sternenstaub 120&nbsp;g“ – Profipapier, das außer dir niemand im Haus hat.",
        "Was du in deinem Zimmer gemacht hast. (Gehört zu deinem Geheimnis – du darfst ausweichen.)",
    ],
    geheimnis="Du trainierst heimlich für die Deutsche Meisterschaft im Geschenkeverpacken (Februar, Bielefeld). In "
              "deinem Koffer: 40 Rollen Papier, eine Stoppuhr, drei Sorten Klebeband. Von 22:05 bis 22:25 hast du "
              "die Disziplin „Schuhkarton unter 45 Sekunden“ geübt. Sternhagel hat dein Notgeschenk mitgestoppt "
              "(38 Sekunden!) und später in deinen Koffer geschielt: „Sie trainieren für etwas. Das kommt ins Buch.“",
    ziele=["Die Meisterschaft bleibt geheim.",
           "Was hat Papa an der Grundstücksecke gesucht?",
           "Wer war um 22:13 ohne Zeugen?"],
)

P[1]["Markus"] = dict(
    rolle="Der Stratege. 27 Jahre, lebt mit Grace in NRW. Denkt immer drei Züge voraus – im Spiel wie im Leben. "
          "Hat Dorits Heiligabend-Bildschirmverbot höflich abgenickt. Sehr höflich. Und hat einen Riecher dafür, "
          "wenn irgendwo im Haus etwas nicht stimmt.",
    abend=[
        ("21:50–21:58", "Wohnzimmer."),
        ("21:58", "Du steigst heimlich die Klappleiter hoch auf den Dachboden. Warum? Siehe Geheimnis."),
        ("22:00–22:29", "Dachboden. Er ist gut gedämmt – von unten hörst du fast nichts."),
        ("22:20", "Das WLAN bricht zusammen. Du fluchst (leise)."),
        ("22:29", "Runter ins Wohnzimmer."),
        ("23:00", "Matthias und du wollt Sternhagel zur Feuerzangenbowle holen. Die Innentür zur Werkstatt ist "
                  "verriegelt. Ihr geht außen herum (Ostseite) zur Seitentür – zu, aber nicht abgeschlossen."),
        ("23:05", "Ihr findet ihn."),
    ],
    pflicht=[
        "Den Fund: Innentür verriegelt, Seitentür offen, König Knackfried umgekippt.",
        "Im Licht deiner Handylampe hast du hinten im Garten die Stiefelspuren gesehen: zwei Linien zwischen "
        "Außentreppe und Werkstatttür. Ihr seid bewusst daneben gelaufen.",
    ],
    frage=[
        "In der Werkstatt roch es nicht nur nach Holz und Zigarre, sondern nach verbranntem Papier.",
        "Wo du von 21:58 bis 22:29 warst. (Gehört zu deinem Geheimnis – du darfst ausweichen.)",
    ],
    geheimnis="Auf dem Dachboden steht deine Spielkonsole – du hast sie um 21:00 hochgeschmuggelt. Von 22:00 bis "
              "22:30 lief der große Winter-Raid in „Frostgard Online“ mit deinem Clan „Die Lebkuchenlegion“, "
              "Headset auf. Nur der Dachboden-Repeater hat ordentliches WLAN. Sternhagel hat dich um 21:00 mit der "
              "Konsolentasche an der Klappleiter gesehen: „Bildschirmverbot der Hausherrin! Köstlich.“",
    ziele=["Dorit darf nichts von der Konsole erfahren.",
           "Wer hat in der Werkstatt Papier verbrannt?",
           "Wem gehören die Stiefelspuren?"],
)

P[1]["Erick"] = dict(
    rolle="Der Künstler. Um die 32, lebt mit Ruhama in Kopenhagen, hat vorher einige Jahre in Frankreich gelebt. "
          "Tagsüber Software, nachts Songs und Geschichten, am Wochenende jede Boulderwand, die nicht bei drei oben "
          "ist. Spricht vier Sprachen und kann in jeder davon Dorits Braten loben.",
    abend=[
        ("20:35", "Sternhagel zitiert feierlich den ersten Satz aus „Tannennacht“. Dir wird plötzlich flau – zu viel "
                  "Rotwein? Du gehst kurz raus (20:40–20:50). Gelesen hast du „Tannennacht“ nie."),
        ("21:50", "Du sagst in die Runde, dass du gleich oben an einem Lied arbeiten willst, und hilfst noch kurz "
                  "beim Abräumen."),
        ("ca. 21:58", "Auf der Treppe siehst du Markus mit einer Tasche die Klappleiter zum Dachboden hochsteigen."),
        ("22:00–22:30", "Gästezimmer Garten (dein und Ruhamas Zimmer, mit Balkon). Du arbeitest an deinem Song "
                        "„Snow over Nyhavn“, immer wieder dieselbe Stelle."),
        ("22:20", "Das Licht flackert."),
        ("22:32", "Runter ins Wohnzimmer, Kartenspiel."),
    ],
    pflicht=[
        "Dass du von 22:00 bis 22:30 oben in deinem Zimmer an deinem Song gearbeitet hast.",
        "Um 21:50 hast du im Flur gehört, wie Sternhagel zu Matthias sagte: „Wir sprechen noch über die "
        "38 Zentimeter, Herr Ingenieur.“",
    ],
    frage=[
        "Markus an der Klappleiter um ca. 21:58.",
        "Um 19:15 hat Sternhagel dich vor allen angeblafft: „Nehmen Sie mich etwa auf?“ (Gehört zu deinem "
        "Geheimnis – du darfst ausweichen.)",
    ],
    geheimnis="Für die Familie produzierst du heimlich einen Weihnachtssong: „Lärchenholz-Blues“, Premiere um "
              "Mitternacht – mit heimlich aufgenommenen Stimmen (Matthias' Schnarchen, Joys Lachen, Graces „Tadaa!“). "
              "Deshalb lief beim Essen dein Handy unter dem Tisch mit. Sternhagel hat es um 19:15 bemerkt und laut "
              "gefragt, ob du ihn aufnimmst. Peinlich.",
    ziele=["Der Weihnachtssong bleibt bis Mitternacht geheim.",
           "Was hat es mit den „38 Zentimetern“ auf sich?",
           "Wer war nach 22:00 im Anbau?"],
    en="""
<p class="en-role"><b>Your role:</b> The Artist. Around 32, lives with Ruhama in Copenhagen, lived in France for a
few years before. Software by day, songs and stories by night, and on weekends every bouldering wall that can't
escape fast enough. Speaks four languages and can praise Dorit's roast in every one of them.</p>
<h3>What you know about tonight</h3>
<table class="tl">
<tr><td>20:35</td><td>Sternhagel solemnly quotes the first sentence of “Tannennacht”. You suddenly feel queasy – too much red wine? You step out briefly (20:40–20:50). You have never read “Tannennacht”.</td></tr>
<tr><td>21:50</td><td>You tell everyone you'll go upstairs to work on a song in a moment, and help clear the table first.</td></tr>
<tr><td>ca. 21:58</td><td>On the stairs you see Markus climbing the loft ladder to the attic with a bag.</td></tr>
<tr><td>22:00–22:30</td><td>Garden guest room (yours and Ruhama's, with balcony). You work on your song “Snow over Nyhavn”, the same part over and over.</td></tr>
<tr><td>22:20</td><td>The lights flicker.</td></tr>
<tr><td>22:32</td><td>Down to the living room, card game.</td></tr>
</table>
<h3>Must share this round</h3>
<ul><li>That you were upstairs in your room working on your song from 22:00 to 22:30.</li>
<li>At 21:50 in the hallway you heard Sternhagel say to Matthias: “We'll still talk about those 38 centimetres, Mr Engineer.”</li></ul>
<h3>Only if someone asks directly</h3>
<ul><li>Markus at the loft ladder around 21:58.</li>
<li>At 19:15 Sternhagel snapped at you in front of everyone: “Are you recording me?” (Part of your secret – you may dodge.)</li></ul>
<h3>Your secret</h3>
<p>You are secretly producing a Christmas song for the family: “Lärchenholz-Blues” (“Larch-Wood Blues”), premiere
planned for midnight – with secretly recorded voices of the whole family (Matthias snoring, Joy laughing, Grace's “Tadaa!”). That's why your
phone was recording under the table at dinner. Sternhagel noticed at 19:15 and loudly asked if you were recording
him. Embarrassing. You may stay silent or fib about your secret.</p>
<h3>Your goals</h3>
<ol><li>Keep the Christmas song secret until midnight.</li><li>What's the deal with the “38 centimetres”?</li><li>Who was in the annex after 22:00?</li></ol>
<p class="rule">Rule for round 1: Tell the truth as you know it – only about your own secret may you stay silent or fib.</p>
""",
)

# ---------------------------------------------------------------- RUNDE 2
P[2]["Matthias"] = dict(
    status=UNSCHULDIG,
    pflicht=[
        "Die Gummistiefel (Gr. 45, Zickzack-Profil) und die rot-schwarz karierte Holzfällerjacke vom Balkon gehören "
        "dir. Du hast beides um 16:00 trocken an die Haken auf dem Balkon des Gästezimmers Garten gehängt, nachdem du "
        "dort die Lichterkette befestigt hattest. Seitdem hast du sie nicht mehr angefasst.",
        "Der Balkon ist nur auf zwei Wegen erreichbar: durch das Gästezimmer Garten oder über die Außentreppe vom "
        "Garten aus. Die Treppe hast du selbst geplant – als zweiten Rettungsweg.",
        "Du warst beim Schippen nur vorne. Hinten im Garten warst du heute erst um 23:05 – mit Markus, an der "
        "Ostseite entlang.",
    ],
    frage=[
        "Um 20:35, als Sternhagel den „Tannennacht“-Satz zitierte, hat Erick sein Glas so heftig abgestellt, dass "
        "Rotwein auf die Tischdecke schwappte. Dorit hat sofort Salz draufgestreut.",
        "Um ca. 22:16 hast du Ruhama am Küchenfenster gesehen, mit einer Keksdose im Arm. Ihr habt euch zugewunken.",
    ],
    geheimnis="Du warst nicht nur zum Schippen draußen: An der vorderen linken Grundstücksecke hast du mit der "
              "Handylampe im Schnee nach dem alten Grenzstein gesucht. Warum – das darfst du in dieser Runde noch "
              "für dich behalten.",
    ziele=["Finde heraus, wer an deine Stiefel und deine Jacke kommen konnte.",
           "Wer ist „dieser junge Mann“ aus dem verkohlten Zettel?",
           "Wer war um 22:13 ohne Zeugen?"],
)

P[2]["Dorit"] = dict(
    status=UNSCHULDIG,
    pflicht=[
        "Um 19:15, beim Hauptgang, hat Sternhagel Erick plötzlich angeblafft: „Nehmen Sie mich etwa auf?“ – Erick "
        "hatte sein Handy unter dem Tisch. Danach hat Sternhagel minutenlang in sein Notizbuch geschrieben und Erick "
        "dabei nicht aus den Augen gelassen.",
        "Du saßt im HWR direkt neben der Tür zur Anbau-Diele. Zwischen 22:10 und 22:20 ist außer Joy niemand in den "
        "Anbau gegangen – und niemand kam aus dem Anbau heraus.",
    ],
    frage=[
        "Das Rumms um 22:13 klang nicht nach Holz. Eher schwer und dumpf, wie ein Sack Kartoffeln. Danach war es still.",
        "Um ca. 22:16 hast du aus dem Anbau ein Quietschen gehört – wie die Ofenklappe in der Werkstatt, die Matthias "
        "seit Wochen ölen wollte.",
        "Sternhagel hat jeden gesiezt, sogar die Jüngsten. Am „Ihnen“ erkennt man also nicht, mit wem er sprach.",
    ],
    geheimnis="Projekt&nbsp;55 – der Ordner im Karton „Steuer 2019“. In dieser Runde darfst du noch schweigen oder "
              "flunkern. In Runde 3 nicht mehr.",
    ziele=["Wer konnte an Matthias' Stiefel und Jacke kommen?",
           "Was stand im Notizbuch über die Leute am Tisch?",
           "Wer verschweigt etwas über die Zeit von 22:00 bis 22:30?"],
)

P[2]["Ruhama"] = dict(
    status=UNSCHULDIG,
    pflicht=[
        "Um 22:20, als das Licht flackerte, warst du mit Mama im Wohnzimmer; um 22:21 kam Papa durch die Haustür. "
        "Ihr drei habt euch gegenseitig gesehen.",
        "Die Balkontür eures Zimmers (Gästezimmer Garten) klemmt und lässt sich nur anlehnen, nicht richtig "
        "schließen – Papa wollte sie nach Weihnachten richten. Man kommt also auch von außen hinein.",
        "Von der Speisekammer aus hörst du jeden Schritt auf der Holztreppe. Zwischen 22:06 und 22:18 kam nur "
        "eine Person die Treppe herunter: Joy, um 22:14. Hinauf ging niemand.",
    ],
    frage=[
        "Im ganzen Haus gibt es eingebaute Deckenlautsprecher (Papas Stolz). Jeder Gast kann per App vom Handy "
        "aus Musik in ein Zimmer streamen. Erick hat das gestern begeistert ausprobiert.",
        "Aus dem Treppenhaus hast du ab etwa 22:05 ganz leise Gitarrenmusik von oben gehört.",
    ],
    geheimnis="Die Kringel von Bageri Bølle. In dieser Runde darfst du noch schweigen oder flunkern. In Runde 3 "
              "nicht mehr.",
    ziele=["Wer konnte unbemerkt auf euren Balkon?",
           "Was bedeutet „…yon, Herbst 2019“ auf dem verkohlten Zettel?",
           "Rette deinen Plätzchen-Titel bis Runde 3."],
)

P[2]["Joy"] = dict(
    status=UNSCHULDIG,
    pflicht=[
        "Um 22:17 hast du draußen die Werkstatt-Seitentür knallen hören. Durch das kleine Technikraum-Fenster sahst "
        "du eine Gestalt in rot-schwarz karierter Jacke, Mütze tief im Gesicht, die durch den Schnee von der Werkstatt "
        "weg Richtung hintere linke Hausecke stapfte – dorthin, wo die Außentreppe ist. Gesicht: nicht zu sehen. "
        "Hände: leer. Dein erster Gedanke: Papa?",
        "Das metallische Quietschen um ca. 22:16 aus der Werkstatt (wie eine Ofenklappe) und das Papierrascheln.",
    ],
    frage=[
        "2019 warst du für einen 48-Stunden-Hackathon in Lyon. Von einem „Léon Sterne“ hast du nie gehört, eine "
        "Schreibwerkstatt hast du nie betreten.",
        "Du warst in Socken und bist an diesem Abend kein einziges Mal draußen gewesen.",
        "Die Werkstatttür am Ende der Diele blieb die ganze Zeit zu; du hast den Technikraum nur Richtung HWR verlassen.",
    ],
    geheimnis="Projekt Lichterloh. Ob du zugibst, dass das Flackern um 22:20 von dir kam, entscheidest du in dieser "
              "Runde noch selbst. In Runde 3 musst du gestehen.",
    ziele=["Wer trug Papas Jacke?",
           "Wer hat einen Grund, „Lyon 2019“ zu verschweigen?",
           "Rette Lichterloh bis Runde 3."],
)

P[2]["Grace"] = dict(
    status=UNSCHULDIG,
    pflicht=[
        "Das Goldpapier am Tatort stammt von dir: Es war Sternhagels Notgeschenk (die Zigarrenkiste), das du um "
        "18:40 verpackt hast. Er hat es offenbar in der Werkstatt ausgepackt.",
        "Gegen 22:21/22:22 hast du von der Gartenseite ein dumpfes Poltern gehört, wie schwere Schritte auf Holz. "
        "Du dachtest: Schnee rutscht vom Dach.",
    ],
    frage=[
        "Um 22:20, als das Licht flackerte, hörte die Gitarre nebenan abrupt auf. Etwa 40 Sekunden später ging "
        "sie weiter – nicht von vorne, sondern mitten im Satz.",
        "Die Dielen im Flur oben knarzen laut. Zwischen 22:05 und 22:25 hast du dort nur ein einziges Mal Schritte "
        "gehört: gegen 22:14, Richtung Treppe.",
        "Zwischen den Wiederholungen hat Erick nie nachgestimmt und nie gehustet – das Lied fing einfach wieder "
        "von vorne an.",
    ],
    geheimnis="Die Meisterschaft im Geschenkeverpacken. In dieser Runde darfst du noch schweigen oder flunkern. "
              "In Runde 3 nicht mehr.",
    ziele=["Warum hörte die Musik genau mit dem Licht auf?",
           "Wer konnte an Papas Stiefel und Jacke kommen?",
           "Halte die Meisterschaft noch geheim."],
)

P[2]["Markus"] = dict(
    status=UNSCHULDIG,
    pflicht=[
        "Um ca. 20:45 (du warst auf dem Weg zum Klo) sahst du Erick im Flur. Er hielt Dorits signiertes Exemplar von "
        "„Tannennacht“ in der Hand, starrte auf die erste Seite und murmelte etwas auf Französisch. Verstanden hast "
        "du nur „…pas possible…“. Als er dich sah, stellte er das Buch zurück: „Alles gut. Zu viel Wein.“",
        "Als um 22:20 das WLAN ausfiel, hast du aus einem Fenster auf der Gartenseite geschaut, mit Blick auf "
        "Garten und Außentreppe (von wo genau, gehört zu deinem Geheimnis – du darfst ausweichen). Im Schnee: "
        "frische Spuren, zwei Linien, vom Fuß der Außentreppe bis zum Anbau.",
    ],
    frage=[
        "Auf der Außentreppe hat sich in dem Moment etwas bewegt – du dachtest, Schnee rutscht vom Dach. Du hast "
        "nicht genau hingesehen, du warst zu wütend aufs WLAN.",
        "Die Klappleiter im Flur quietscht erbärmlich – man hört sie im ganzen Obergeschoss.",
    ],
    geheimnis="Die Konsole auf dem Dachboden. In dieser Runde darfst du noch schweigen oder flunkern. In Runde 3 "
              "nicht mehr.",
    ziele=["Was hat Erick um 20:45 an dem Buch so erschüttert?",
           "Wer trug die Stiefel?",
           "Halte die Konsole noch geheim."],
)

P[2]["Erick"] = dict(
    status=TAETER,
    status_rule="Ab jetzt darfst du lügen, so viel du willst – alle anderen nicht. Gestehe nicht freiwillig.",
    wahrheit=[
        ("2019", "In Lyon gabst du „Léon Sterne“, dem Leiter einer Schreibwerkstatt, deinen Krimi „La nuit des "
                 "sapins“. Er lobte ihn und verschwand. 2021 erschien „Tannennacht“. Um 20:35 zitierte er deinen "
                 "ersten Satz; um 20:45 sah Markus dich mit dem Buch."),
        ("22:02", "Dein Demo läuft in Endlosschleife über den Deckenlautsprecher. Auf dem Balkon ziehst du Matthias' "
                  "Stiefel und Jacke an, über die Außentreppe zur Werkstatt."),
        ("22:13", "Er lacht dich aus: „Beweise? Hah!“ Ein Schlag mit König Knackfried. Du verbrennst die Seite über "
                  "dich (19:15, Lyon) im Ofen und gehst um 22:17."),
        ("22:21", "Die Außentreppe hoch, Sachen zurück an die Haken. Das Notizbuch ging unterwegs verloren. "
                  "22:30 Musik aus."),
    ],
    pflicht=[
        "Stiefel und Jacke hängen seit dem Nachmittag an eurem Balkon. Wer über die Außentreppe hochkommt, kommt "
        "dran – das hätte jeder sehen können.",
        "Um 19:30 hat Sternhagel Ruhamas Kringel probiert und gesagt: „Diese Schleife erkenne ich überall.“ "
        "Ruhama wurde knallrot.",
    ],
    frage=[
        "Ob du das Flackern um 22:20 bemerkt hast. Deine Antwort: „Klar, ich hab mich erschrocken und kurz "
        "aufgehört zu spielen.“",
        "Ob du mal in Lyon warst. Deine Antwort: „In Frankreich war ich überall – frag lieber Joy nach ihrem "
        "Hackathon.“",
    ],
    ziele=["Niemand soll dich auf seinen Haftbefehl schreiben.",
           "Lenke den Verdacht auf Matthias, Joy oder Grace."],
    en="""
<div class="status en"><b>Your status: You are the murderer.</b><br>From now on you may lie as much as you like – nobody else may. Don't confess voluntarily.</div>
<h3>The truth</h3>
<table class="tl">
<tr><td>2019</td><td>In Lyon you gave your crime novel “La nuit des sapins” to “Léon Sterne”, leader of a writing workshop. He praised it and vanished. In 2021 “Tannennacht” was published. At 20:35 he quoted your first sentence; at 20:45 Markus saw you with the book.</td></tr>
<tr><td>22:02</td><td>Your demo plays on endless repeat on the ceiling speaker. On the balcony you put on Matthias's boots and jacket, down the outside staircase to the workshop.</td></tr>
<tr><td>22:13</td><td>He laughs at you: “Proof? Hah!” One blow with King Knackfried (the giant nutcracker). You burn the page about you (19:15, Lyon) in the stove and leave at 22:17.</td></tr>
<tr><td>22:21</td><td>Up the outside staircase, things back on the hooks. The notebook got lost on the way. 22:30 music off.</td></tr>
</table>
<h3>Must share this round</h3>
<ul><li>The boots and jacket have been hanging on your balcony since the afternoon. Anyone coming up the outside staircase could take them – anyone could have seen them.</li>
<li>At 19:30 Sternhagel tasted Ruhama's pastries and said: “I'd recognise that twist anywhere.” Ruhama turned bright red.</li></ul>
<h3>Only if someone asks directly</h3>
<ul><li>Whether you noticed the flicker at 22:20. Your answer: “Sure, I got startled and stopped playing for a moment.”</li>
<li>Whether you've ever been to Lyon. Your answer: “I was all over France – better ask Joy about her hackathon.”</li></ul>
<h3>Your goals</h3>
<ol><li>Nobody should write your name on their arrest warrant.</li><li>Steer suspicion towards Matthias, Joy or Grace.</li></ol>
""",
)

# ---------------------------------------------------------------- RUNDE 3
P[3]["Matthias"] = dict(
    status=UNSCHULDIG,
    pflicht=[
        "Gestehe die 38 Zentimeter. Und dann den Clou: Um 22:12 hast du an der vorderen linken Ecke unter dem Schnee "
        "den echten, alten Grenzstein gefunden – Handyfoto mit Zeitstempel 22:12 (beschreib es stolz: Stein, Schnee, "
        "deine Stiefelspitze). Mit diesem Stein steht die Werkstatt 12 Zentimeter <i>innerhalb</i> eures Grundstücks. "
        "Sternhagel hatte den hinteren Stein versetzt. Du wolltest ihm das Foto morgen zeigen – mit großem Genuss.",
        "Dein Foto beweist: Um 22:12 warst du vorne. Der Weg durch den Tiefschnee ums Haus nach hinten dauert "
        "mehrere Minuten – und hinten gibt es keine Spur deiner Lederstiefel.",
    ],
    frage=[
        "Die Balkontür des Gästezimmers Garten klemmt; angelehnt lässt sie sich von außen aufdrücken.",
        "Die Außentreppe führt ausschließlich vom Garten auf diesen einen Balkon – nirgendwo sonst hin.",
        "König Knackfried wiegt 9 Kilo. Wer ihn hebt, braucht beide Hände – und sehr viel Wut.",
    ],
    ziele=["Klärt gemeinsam: Wer war um 22:13 und um 22:21 wo?",
           "Wer hatte ein Motiv, das <i>nicht</i> im Notizbuch steht?",
           "Füll deinen Haftbefehl aus."],
)

P[3]["Dorit"] = dict(
    status=UNSCHULDIG,
    pflicht=[
        "Gestehe Projekt&nbsp;55 – deinen farbcodierten Ordner „55 Dinge, die ich mit 55 endlich mache“. (Punkt 1, "
        "in Grün: „Ein Krimidinner gewinnen.“)",
        "Jetzt, in Ruhe, fällt dir wieder ein, was du <i>kurz vor</i> dem Lachen um 22:12 gehört hast: eine zweite, "
        "leisere Männerstimme, aufgewühlt. Nur Fetzen: „…mein Buch … seit sieben Jahren …“ Dann Sternhagel: "
        "„Beweise? Hah! Wer würde Ihnen das glauben?“ Durch zwei Holztüren klingen alle Männerstimmen gleich – "
        "erkannt hast du sie nicht.",
    ],
    frage=[
        "Sieben Jahre vor heute – das wäre 2019.",
        "Sternhagel hat beim Aperitif geprahlt, er habe bis 2020 in Frankreich „viele junge Talente gefördert“. "
        "Dabei hat er gelacht, als wäre das ein Witz.",
        "Matthias kam um 22:21 in grüner Daunenjacke und Lederstiefeln durch die Haustür – nicht in Gummistiefeln.",
    ],
    ziele=["Wer könnte „mein Buch“ gesagt haben?",
           "Wer war um 22:13 nachweislich woanders – und wer nicht?",
           "Füll deinen Haftbefehl aus."],
)

P[3]["Ruhama"] = dict(
    status=UNSCHULDIG,
    pflicht=[
        "Gestehe die Kardamomkringel von Bageri Bølle. (Bonus: Versprich, nächstes Jahr wirklich selbst zu backen.)",
        "Gegen 23:30 warst du kurz oben in eurem Zimmer. Vor der Balkontür: eine Pfütze Schmelzwasser auf dem "
        "Holzboden.",
    ],
    frage=[
        "Ericks Gitarrenkoffer lag um 23:30 unter dem Bett. Um 17:00 hattest du ihm aus Spaß eine rote "
        "Geschenkschleife umgebunden („Heiligabend = Gitarrenpause!“), mit Doppelknoten. Um 23:30 saß die Schleife "
        "noch genau so da.",
        "Ericks Demo „Snow over Nyhavn“ hat er im Sommer in Kopenhagen aufgenommen. In der Bridge greift er einmal "
        "daneben und lacht kurz „ha“ – er wollte es immer neu aufnehmen. Live spielt er die Stelle längst fehlerfrei.",
        "Erick hat nur diese eine Gitarre dabei.",
    ],
    ziele=["Was passierte in eurem Zimmer zwischen 22:00 und 22:30?",
           "Wer war um 22:21 nachweislich woanders?",
           "Füll deinen Haftbefehl aus."],
)

P[3]["Joy"] = dict(
    status=UNSCHULDIG,
    pflicht=[
        "Gestehe Projekt Lichterloh – das Flackern um 22:20 war dein Test. (Bonus: Biete für Mitternacht eine "
        "Vorführung an.)",
        "Du hast das Protokoll der Smart-Home-App geprüft. Lies es laut vor:",
    ],
    log=[
        ("22:02:11", "Lautsprecher „Gästezimmer Garten“: Wiedergabe gestartet. Quelle: „Ericks Handy“. "
                     "Titel: „Snow over Nyhavn (Demo).mp3“. Wiederholen: EIN"),
        ("22:15:31", "Technikraum-Hub: „Joy-Laptop“ per Kabel verbunden"),
        ("22:20:05", "Szene „Lichterloh-Test“ ausgeführt (Joy-Laptop). Router-Neustart, alle Geräte getrennt"),
        ("22:20:47", "Router online. Lautsprecher „Gästezimmer Garten“: Wiedergabe fortgesetzt bei 3:10 von 3:41"),
        ("22:22:10", "Dachboden-Repeater: „Markus-Konsole“ wieder verbunden"),
        ("22:24:10", "„Joy-Laptop“ getrennt"),
        ("22:30:02", "Lautsprecher „Gästezimmer Garten“: Wiedergabe gestoppt. Quelle: „Ericks Handy“"),
    ],
    frage=[
        "Die Deckenlautsprecher haben kein Mikrofon. Sie spielen nur ab, was ein Handy schickt.",
        "Zwischen 22:00 und 22:30 hat außer Ericks Handy kein Gerät einen Lautsprecher bedient.",
    ],
    ziele=["Was bedeutet das Protokoll für 22:00 bis 22:30?",
           "Füll deinen Haftbefehl aus."],
)

P[3]["Grace"] = dict(
    status=UNSCHULDIG,
    pflicht=[
        "Gestehe die Meisterschaft. Dein Alibi: Du hast dein Training von 22:06 bis 22:24 als Zeitraffer-Video mit "
        "Ton gefilmt – ohne Unterbrechung, du bist die ganze Zeit im Bild.",
        "Auf der Tonspur: Um 22:20:05 bricht die Gitarre nebenan ab, um 22:20:47 setzt sie mitten im Wort wieder ein. "
        "Um 22:21:50 schwere Schritte auf dem Holzbalkon nebenan, dann klackt eine Balkontür.",
    ],
    frage=[
        "Der Patzer, den du gehört hast, war jedes Mal haargenau gleich – mit einem kurzen Lachen danach.",
        "Letzten Sommer beim Grillen hat Erick dir erzählt, dass er in seiner Zeit in Frankreich einen Krimi "
        "geschrieben hat: „La nuit des sapins“ – „Die Nacht der Tannen“. 2019 hat er ihn in Lyon dem Leiter einer "
        "Schreibwerkstatt gezeigt. Der war begeistert – und hat sich danach nie wieder gemeldet.",
    ],
    ziele=["Wer war um 22:21 auf dem Balkon?",
           "Füll deinen Haftbefehl aus."],
)

P[3]["Markus"] = dict(
    status=UNSCHULDIG,
    pflicht=[
        "Gestehe die Konsole und den Raid (Dorit, sorry!). Dein Alibi ist das Chat-Protokoll deines Clans – lies es vor:",
        "Je länger du nachdenkst, desto sicherer bist du: Was sich um 22:21 auf der Außentreppe bewegt hat, war kein "
        "Schnee. Es war eine Person in rot-schwarz karierter Jacke, die die Treppe <i>hinauf</i>stieg, oben die "
        "Balkontür aufdrückte und im Gästezimmer Garten verschwand. Drinnen brannte Licht.",
    ],
    log=[
        ("22:01", "LebkuchenMarkus ist dem Sprachkanal beigetreten"),
        ("22:09", "LebkuchenMarkus: „Ich tank vorne, ihr links!“"),
        ("22:13", "LebkuchenMarkus: „HEAL! Ich sterbe!!“"),
        ("22:16", "LebkuchenMarkus: „Phase 2, alle hinter den Eisblock“"),
        ("22:20", "LebkuchenMarkus hat die Verbindung verloren"),
        ("22:22", "LebkuchenMarkus ist wieder da"),
        ("22:28", "LebkuchenMarkus: „Muss weg, Schwiegermama-Alarm.“"),
    ],
    frage=[
        "Die Person hatte keine Lampe und nahm zwei Stufen auf einmal. Sonst war der Garten leer.",
    ],
    ziele=["Wer kann um 22:21 auf der Treppe gewesen sein?",
           "Füll deinen Haftbefehl aus."],
)

P[3]["Erick"] = dict(
    status=TAETER,
    status_rule="Du darfst weiter lügen. Gestehe erst, wenn die Lösung vorgelesen wird – dann gern mit großer Geste.",
    pflicht=[
        "Gestehe dein <i>harmloses</i> Geheimnis: den Weihnachtssong „Lärchenholz-Blues“ mit den heimlich "
        "aufgenommenen Familienstimmen. Das ist echt – und es erklärt, warum du so viel aufnimmst.",
    ],
    lage=[
        "Die Smart-Home-App protokolliert jeden Stream. Wenn Joy nachsieht, steht dort dein Handy.",
        "Ruhama hatte dir um 17:00 eine rote Schleife um den Gitarrenkoffer gebunden. Du hast den Koffer heute Abend "
        "nie geöffnet – die Schleife hast du gar nicht bemerkt.",
        "Das Notizbuch ist irgendwo zwischen Werkstatt und Balkon aus der Jackentasche gerutscht.",
    ],
    ausreden="Mögliche Ausreden: „Ich habe leise zu meinem Demo mitgespielt.“ – „Ich war nur kurz auf dem Balkon, "
             "frische Luft.“ – „Jeder kann über die Außentreppe in unser Zimmer!“ Improvisiere. Stell Gegenfragen. "
             "Und wenn alles auffliegt: „Es war MEIN Buch!“",
    ziele=["Bring mindestens zwei Personen dazu, jemand anderen anzuklagen.",
           "Bleib bis zum Schluss ruhig – es gibt einen Preis für den besten Bluff."],
    en="""
<div class="status en"><b>Your status: You are the murderer.</b><br>You may keep lying. Only confess once the solution is read out – with a grand gesture, if you like.</div>
<h3>Must share this round</h3>
<ul><li>Confess your <i>harmless</i> secret: the Christmas song “Lärchenholz-Blues” with the secretly recorded family voices. It's real – and it explains why you record so much.</li></ul>
<h3>Where things stand</h3>
<ul>
<li>The smart-home app logs every stream. If Joy checks, your phone will be in there.</li>
<li>At 17:00 Ruhama tied a red gift ribbon around your guitar case. You never opened the case tonight – you didn't even notice the ribbon.</li>
<li>The notebook slipped out of the jacket pocket somewhere between the workshop and the balcony.</li>
</ul>
<h3>Possible excuses</h3>
<p>“I was quietly playing along to my demo.” – “I just stepped onto the balcony for some fresh air.” – “Anyone can get into our room via the outside staircase!” Improvise. Ask counter-questions. And if it all falls apart: “It was MY book!”</p>
<h3>Your goals</h3>
<ol><li>Get at least two people to accuse someone else.</li><li>Stay calm until the very end – there's an award for the best bluff.</li></ol>
""",
)
