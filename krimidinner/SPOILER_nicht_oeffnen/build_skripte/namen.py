# -*- coding: utf-8 -*-
# Spoilerfreie Druckvorlagen: Tischkarten, Grundriss, Regelkarte, Haftbefehle, Award-Stimmzettel
import sys
sys.path.insert(0, "/home/user/secret-santa/krimidinner/SPOILER_nicht_oeffnen/build_skripte")
from public import PLAN_SVG

OUT = "/home/user/secret-santa/krimidinner/SPOILER_nicht_oeffnen/build_skripte/namenskarten.html"

CARDS = [
    ("Matthias", "Der Bauherr", "Kennt jeden Balken im Haus Lärche – und jeden Zentimeter des Grundstücks."),
    ("Dorit", "Die Hausherrin", "Unglaublich neugierig – und am glücklichsten im Garten."),
    ("Ruhama", "Die Weltbürgerin", "Diskutiert leidenschaftlich gern. Über alles."),
    ("Joy", "Die Tüftlerin", "Baut Dinge, die es vorher nicht gab – am liebsten mit viel Tee."),
    ("Grace", "Die Menschenkennerin", "Liest Menschen wie offene Bücher."),
    ("Markus", "Der Stratege", "Denkt immer drei Züge voraus."),
    ("Erick", "Der Künstler · The Artist", "Songs, Geschichten und jede Boulderwand, die nicht bei drei oben ist."),
    ("Leopold Sternhagel", "In Gedenken", "Bestsellerautor. Nachbar. Besitzer eines schwarzen Notizbuchs. Gefunden am 24.12., 23:05"),
]

CSS = r"""
@page { size: A4; margin: 0; }
* { box-sizing: border-box; }
html, body { margin: 0; padding: 0; background: #fff; color: #1d1d1d; font-family: 'Bitstream Charter', serif; }
.page { width: 210mm; height: 297mm; position: relative; overflow: hidden; page-break-after: always; }
.page:last-child { page-break-after: auto; }
.card { position: absolute; left: 0; width: 210mm; height: 148.5mm; }
.card.top { top: 0; } .card.bottom { top: 148.5mm; border-top: 1px dashed #aaa; }
.half { position: absolute; left: 12mm; right: 12mm; height: 74.25mm; display: flex; flex-direction: column;
        align-items: center; justify-content: center; text-align: center; }
.half.up { top: 0; transform: rotate(180deg); }
.half.down { top: 74.25mm; }
.foldline { position: absolute; top: 74.25mm; left: 0; right: 0; border-top: 1px dotted #ccc; }
.cutnote { position: absolute; bottom: 1.5mm; right: 4mm; font-family: 'Inter', sans-serif; font-size: 7pt; color: #aaa; }
.frame { border: 2px solid #7a1f1f; border-radius: 4mm; padding: 5mm 8mm; width: 100%; height: 62mm;
         display: flex; flex-direction: column; justify-content: center; position: relative; }
.frame .st { position: absolute; top: 3mm; font-size: 16pt; color: #2f5d3a; } .frame .st.l { left: 5mm; } .frame .st.r { right: 5mm; }
.name { font-family: 'Inter', sans-serif; font-weight: 800; font-size: 34pt; color: #7a1f1f; letter-spacing: .02em; line-height: 1.05; }
.name.long { font-size: 24pt; }
.role { font-family: 'Inter', sans-serif; font-size: 14pt; color: #2f5d3a; margin-top: 1.5mm; letter-spacing: .06em; text-transform: uppercase; }
.teaser { font-style: italic; font-size: 13pt; margin-top: 2.5mm; }
.inner { padding: 14mm 16mm; }
h1 { font-family: 'Inter', sans-serif; font-weight: 800; color: #7a1f1f; text-align: center; margin: 0 0 2mm; font-size: 22pt; }
.sub { text-align: center; font-style: italic; color: #2f5d3a; margin-bottom: 4mm; }
svg.plan { width: 100%; height: 235mm; display: block; }
ol.rules { font-size: 13pt; line-height: 1.4; } ol.rules li { margin-bottom: 3mm; }
.box { border: 2px solid #7a1f1f; border-radius: 3mm; padding: 6mm 8mm; }
.warrant { position: absolute; left: 12mm; right: 12mm; height: 140mm; border: 2.5px double #222; padding: 6mm 9mm; }
.warrant.w1 { top: 4mm; } .warrant.w2 { top: 152.5mm; }
.w-head { display: flex; justify-content: space-between; align-items: baseline; border-bottom: 2px solid #222; padding-bottom: 1.5mm; }
.w-title { font-family: 'Inter', sans-serif; font-weight: 800; font-size: 22pt; letter-spacing: .12em; color: #7a1f1f; }
.w-org { font-family: 'Inter', sans-serif; font-size: 9pt; text-align: right; color: #444; }
.w-intro { font-size: 11.5pt; margin: 2.5mm 0 1mm; font-style: italic; padding-right: 32mm; min-height: 13mm; }
.field { font-family: 'Inter', sans-serif; font-size: 10.5pt; font-weight: 600; margin-top: 2.6mm; color: #2f5d3a; }
.line { border-bottom: 1px solid #555; height: 6.6mm; }
.w-sign { display: flex; gap: 8mm; margin-top: 4mm; }
.w-sign > div { flex: 1; }
.stamp { position: absolute; right: 10mm; top: 19mm; width: 26mm; height: 26mm; border: 2px dashed #7a1f1f; border-radius: 50%;
         display: flex; align-items: center; justify-content: center; text-align: center; font-family: 'Inter', sans-serif;
         font-size: 7pt; color: #7a1f1f; transform: rotate(-12deg); }
.ballots { position: absolute; inset: 8mm; display: grid; grid-template-columns: 1fr 1fr; grid-template-rows: repeat(4, 1fr); gap: 0; }
.ballot { border: 1px dashed #999; padding: 4mm 5mm; font-size: 10.5pt; }
.ballot h3 { font-family: 'Inter', sans-serif; font-size: 11pt; color: #7a1f1f; margin: 0 0 1.5mm; letter-spacing: .05em; }
.ballot .aw { display: flex; align-items: flex-end; margin-top: 2.2mm; }
.ballot .aw span { white-space: nowrap; margin-right: 2mm; }
.ballot .aw i { flex: 1; border-bottom: 1px solid #555; height: 4mm; }
"""

def card(c, pos):
    name, role, teaser = c
    cls = "name long" if len(name) > 10 else "name"
    f = (f'<div class="frame"><span class="st l">✶</span><span class="st r">✶</span>'
         f'<div class="{cls}">{name}</div><div class="role">{role}</div><div class="teaser">{teaser}</div></div>')
    return (f'<div class="card {pos}"><div class="half up">{f}</div><div class="foldline"></div>'
            f'<div class="half down">{f}</div><div class="cutnote">an der gestrichelten Linie schneiden · an der gepunkteten Linie falten</div></div>')

pages = []
for i in range(0, 8, 2):
    pages.append('<section class="page">' + card(CARDS[i], "top") + card(CARDS[i + 1], "bottom") + '</section>')

pages.append('<section class="page"><div class="inner"><h1>Das Haus Lärche</h1><div class="sub">Grundriss für die Tischmitte</div>'
             + PLAN_SVG + '</div></section>')

pages.append("""<section class="page"><div class="inner"><h1>Die Regeln</h1><div class="sub">für die Tischmitte · rules for the table</div>
<div class="box"><ol class="rules">
<li><b>Umschläge:</b> pro Runde einer für dich, einer mit Beweisen für alle. Deinen Umschlag niemandem zeigen, nur daraus erzählen.</li>
<li><b>Pflicht</b> erzählst du von dir aus. <b>Nur auf direkte Frage</b> verrätst du, wenn jemand genau danach fragt.</li>
<li><b>Dein Geheimnis:</b> In Runde 1 und 2 darfst du darüber schweigen oder flunkern. In Runde 3 musst du es gestehen.</li>
<li><b>Sonst lügt niemand</b>, außer der Person, die es getan hat. Sie erfährt es in Runde 2.</li>
<li>Keine fremden Umschläge lesen, keine Beweise verstecken.</li>
<li>Nach Runde 3: <b>Haftbefehl</b> ausfüllen. Erst dann wird die Lösung geöffnet.</li>
</ol></div>
<div class="box" style="margin-top:6mm; font-size:11.5pt"><b>In English (for Erick):</b> one personal envelope per round plus one evidence envelope for everyone; never show yours.
“Pflicht” = must share; “Nur auf direkte Frage” = only if asked directly. You may stay silent or fib about your own embarrassing secret in rounds 1–2, and must confess it in round 3.
Nobody else lies, except the murderer, who finds out in round 2. After round 3 everyone fills in an arrest warrant, then the solution is opened.</div>
<div class="box" style="margin-top:6mm; font-size:12pt"><b>Gute Fragen:</b> Wo warst du nach 22:00? Wer hat dich gesehen? Was hast du gehört? Was wusste Sternhagel über dich?</div>
</div></section>""")

def warrant(cls):
    fields = ["Beschuldigte Person", "Motiv – warum?", "Weg – wie kam die Person in die Werkstatt und wieder heraus?",
              "Alibi-Trick – wie wurde das Alibi vorgetäuscht?", "Wichtigster Beweis"]
    body = "".join(f'<div class="field">{f}</div><div class="line"></div>' + ('<div class="line"></div>' if i in (1, 4) else "")
                   for i, f in enumerate(fields))
    return (f'<div class="warrant {cls}"><div class="w-head"><div class="w-title">HAFTBEFEHL</div>'
            '<div class="w-org">Kriminalpolizei im Tal · KHK Ingrid Holle<br>Az. 24-12-2305 „Tannennacht“</div></div>'
            '<div class="w-intro">Hiermit beantrage ich die sofortige Festnahme der folgenden Person wegen des Mordes an Leopold Sternhagel:</div>'
            + body +
            '<div class="w-sign"><div><div class="field">Ermittelnde Person</div><div class="line"></div></div>'
            '<div><div class="field">Unterschrift</div><div class="line"></div></div></div>'
            '<div class="stamp">KRIPO<br>IM TAL<br>✶ geprüft ✶</div></div>')

for _ in range(4):
    pages.append('<section class="page">' + warrant("w1") + warrant("w2") + '</section>')

ballot = ('<div class="ballot"><h3>✶ AWARD-STIMMZETTEL ✶</h3><div style="font-size:9pt;color:#555">Nicht für dich selbst stimmen.</div>'
          + "".join(f'<div class="aw"><span>{a}:</span><i></i></div>' for a in
                    ["Oscar für die beste Vorstellung", "Pokerface des Abends", "Peinlichstes Geheimnis", "Bestes Outfit"])
          + '</div>')
pages.append('<section class="page"><div class="ballots">' + ballot * 8 + '</div></section>')

doc = ('<!doctype html><html lang="de"><head><meta charset="utf-8"><title>Namenskarten und Haftbefehle</title>'
       f'<style>{CSS}</style></head><body>' + "".join(pages) + '</body></html>')
open(OUT, "w", encoding="utf-8").write(doc)
print(len(pages))
