# -*- coding: utf-8 -*-
import re, sys, json, html
sys.path.insert(0, "/home/user/secret-santa/krimidinner/SPOILER_nicht_oeffnen/build_skripte")
from persons import P, ORDER, UNSCHULDIG, STATUS_RULE_INNOCENT_R2, STATUS_RULE_INNOCENT_R3
from public import INTRO_DE, INTRO_EN, BEWEIS, LOESUNG

OUT = "/home/user/secret-santa/krimidinner/SPOILER_nicht_oeffnen/umschlaege.html"
GANG = {1: "Vorspeise", 2: "Hauptgang", 3: "Dessert"}
SUB_WAIT = "erst öffnen, wenn die Spielleitung es sagt"

CSS = r"""
@page { size: A4; margin: 0; }
* { box-sizing: border-box; }
html, body { margin: 0; padding: 0; background: #fff; color: #1d1d1d; }
body { font-family: 'Bitstream Charter', 'Caladea', 'DejaVu Serif', serif; }
.page { width: 210mm; height: 297mm; padding: 48mm 11mm 5mm 11mm; position: relative; overflow: hidden;
        page-break-after: always; break-after: page; display: flex; flex-direction: column; }
.page:last-child { page-break-after: auto; break-after: auto; }
.label { position: absolute; top: 5mm; left: 11mm; right: 11mm; height: 21mm; border: 2px solid #7a1f1f; border-radius: 4mm; padding: 2.4mm 12mm 0; text-align: center;
         font-family: 'Inter', sans-serif; color: #7a1f1f; }
.label .l1 { font-size: 22pt; line-height: 1.15; font-weight: 800; letter-spacing: .04em; }
.label .l2 { font-size: 10.5pt; font-weight: 600; color: #2f5d3a; margin-top: .8mm; letter-spacing: .06em; text-transform: uppercase; }
.label .stars { position: absolute; top: 5.5mm; font-size: 16pt; color: #2f5d3a; }
.label .stars.l { left: 5mm; } .label .stars.r { right: 5mm; }
.fold { position: absolute; top: 28.5mm; left: 0; right: 0; border-top: 1.6px dashed #555; text-align: center; font-family: 'Inter', sans-serif;
        font-size: 9pt; color: #555; padding-top: 1mm; }
.foldmark { position: absolute; top: 162.75mm; width: 7mm; border-top: 1.2px solid #999; }
.foldmark.l { left: 0; } .foldmark.r { right: 0; }
.cframe { margin-top: 0; flex: 1; min-height: 0; border: 2px solid #7a1f1f; border-radius: 4mm; padding: 3.2mm 5.5mm 1.6mm;
          position: relative; display: flex; flex-direction: column; }
.cframe .st { position: absolute; top: -3.4mm; font-size: 14pt; line-height: 1; color: #2f5d3a; background: #fff; padding: 0 1.5mm; }
.cframe .st.l { left: 6mm; } .cframe .st.r { right: 6mm; }
.cframe .st.bl { top: auto; bottom: -3.2mm; left: 6mm; } .cframe .st.br { top: auto; bottom: -3.2mm; right: 6mm; }
.content { flex: 1; overflow: hidden; font-size: 12pt; line-height: 1.28; }
.content.en { font-size: 11.5pt; line-height: 1.3; }
h1.title { font-family: 'Inter', sans-serif; font-weight: 800; color: #7a1f1f; text-align: center; font-size: 22pt; margin: 0 0 1mm; }
h1.small-title { font-size: 18pt; }
.subtitle { text-align: center; font-style: italic; margin: 0 0 4mm; color: #2f5d3a; }
h2 { font-family: 'Inter', sans-serif; font-size: 13.5pt; color: #2f5d3a; margin: 4mm 0 1.5mm; border-bottom: 1px solid #c9b48a; padding-bottom: .5mm; }
h2.ptitle { font-size: 15pt; color: #7a1f1f; border-bottom: 2px solid #c9b48a; margin-top: 0; }
h2.ptitle span { color: #2f5d3a; font-weight: 500; }
h3 { font-family: 'Inter', sans-serif; font-size: 11pt; text-transform: uppercase; letter-spacing: .05em; color: #7a1f1f; margin: 3mm 0 1mm; }
p { margin: 0 0 1.6mm; }
ul, ol { margin: 0 0 1.5mm; padding-left: 6mm; }
li { margin-bottom: .9mm; }
table.tl { border-collapse: collapse; width: 100%; margin-bottom: 1mm; }
table.tl td { vertical-align: top; padding: .4mm 1.5mm .5mm 0; }
table.tl td:first-child { font-family: 'Inter', sans-serif; font-weight: 700; white-space: nowrap; color: #2f5d3a; font-size: 10.5pt; padding-top: .9mm; width: 1%; padding-right: 3mm; }
.role { font-style: italic; }
.status { border: 2px solid #1d1d1d; padding: 2mm 4mm; margin: 0 0 2mm; border-radius: 2mm; }
.status b { font-family: 'Inter', sans-serif; font-size: 12.5pt; }
.rule { font-size: 11pt; color: #444; border-top: 1px dotted #999; padding-top: 1mm; margin-top: 2mm; }
.small { font-size: 11pt; color: #444; }
.center { text-align: center; }
.lead { font-size: 12.5pt; }
ol.rules li { margin-bottom: 1.4mm; }
svg.plan { width: 100%; height: 205mm; display: block; margin: 0 auto; }
svg.tracks { width: 100%; height: 64mm; display: block; }
.doc { border: 1.2px solid #8a7a5a; border-radius: 1.5mm; padding: 2.2mm 4mm; margin: 0 0 2.4mm; background: #fff; }
.doc-head { font-family: 'Inter', sans-serif; font-weight: 700; font-size: 10.5pt; color: #5a4a2a; letter-spacing: .03em; margin-bottom: 1.5mm; }
.doc-head span { font-weight: 400; }
.protokoll { font-family: 'Courier 10 Pitch', 'Liberation Mono', monospace; font-size: 11.5pt; }
.protokoll li { margin-bottom: 1.1mm; }
.zeitung { font-family: 'Liberation Serif', serif; }
.zeitung-kopf { font-family: 'Liberation Serif', serif; font-weight: 700; font-size: 16pt; border-bottom: 2px solid #222; letter-spacing: .08em; }
.zeitung-kopf span { font-size: 9pt; font-weight: 400; letter-spacing: 0; }
.zeitung-titel { text-transform: none; letter-spacing: 0; font-family: 'Liberation Serif', serif; color: #111; font-size: 13.5pt; margin: 1.5mm 0; }
.zeitung-cols { column-count: 2; column-gap: 6mm; font-size: 11pt; text-align: justify; }
.burnt { border: 2px dashed #6b4a2a; border-radius: 6mm 2mm 7mm 3mm; padding: 3mm 6mm; font-style: italic; font-size: 12.5pt;
         background: radial-gradient(ellipse at center, #fff 60%, #efe6da 100%); }
.burnt p { margin: 0 0 .4mm; }
.row2 { display: flex; gap: 4mm; } .row2 > .doc { flex: 1; }
.visitenkarte { border: 1px solid #333; width: 75mm; padding: 2.5mm; margin: 0 auto 1.5mm; text-align: center; }
.vk-name { font-size: 16pt; font-variant: small-caps; letter-spacing: .08em; }
.vk-sub { font-size: 10pt; color: #444; }
.uhr { display: flex; justify-content: center; }
.uhr-display { border: 3px solid #333; border-radius: 9mm; width: 46mm; padding: 2mm 2mm; text-align: center; font-family: 'Inter', sans-serif; font-size: 9pt; }
.uhr-display b { font-size: 22pt; }
.notizbuch { border-left: 3px double #b33; padding: 2mm 4mm 2mm 6mm; font-style: italic; font-size: 12pt;
             background: repeating-linear-gradient(#fff, #fff 7.4mm, #dde6f0 7.4mm, #dde6f0 7.6mm); line-height: 1.5; }
.nb-t { font-style: normal; font-family: 'Inter', sans-serif; font-weight: 700; font-size: 10pt; color: #7a1f1f; margin-right: 2mm; }
.nb-torn { font-style: normal; font-family: 'Inter', sans-serif; font-size: 10.5pt; text-align: center; border: 1.5px dashed #999; padding: 1mm; }
.en-box { border: 1px dashed #2f5d3a; padding: 2mm 3.5mm; font-size: 10.5pt; line-height: 1.28; margin-top: 2mm; }
table.log { border-collapse: collapse; width: 100%; font-family: 'Courier 10 Pitch', 'Liberation Mono', monospace; font-size: 10.5pt; margin: 1mm 0 2mm; border: 1px solid #999; }
table.log td { padding: .6mm 2mm; vertical-align: top; border-bottom: 1px dotted #ccc; }
table.log td:first-child { white-space: nowrap; font-weight: 700; }
.reveal { text-align: center; font-family: 'Inter', sans-serif; font-size: 26pt; color: #7a1f1f; border: 3px double #7a1f1f; padding: 3mm; margin: 2mm 0 3mm; }
ol.chain li { margin-bottom: 1.2mm; font-size: 11pt; line-height: 1.28; }
table.alibi { border-collapse: collapse; width: 100%; font-size: 10.8pt; }
table.alibi th, table.alibi td { border: 1px solid #aaa; padding: 1mm 2mm; vertical-align: top; text-align: left; }
table.alibi th { font-family: 'Inter', sans-serif; font-size: 10pt; color: #2f5d3a; }
ul.herrings li { font-size: 11.2pt; }
"""

def label(l1, l2, page_no=None, page_tot=None):
    suffix = f" (Seite {page_no}/{page_tot})" if page_tot and page_tot > 1 else ""
    return (f'<div class="label"><span class="stars l">✶</span><span class="stars r">✶</span>'
            f'<div class="l1">{l1}{suffix}</div><div class="l2">{l2}</div></div>'
            '<div class="fold">✂ hier umknicken – Text nach innen · Unterkante bis an diese Linie hochklappen</div>')

def page(l1, l2, inner, n=None, tot=None, cls=""):
    return (f'<section class="page" data-label="{html.escape(l1)}{" "+str(n) if n else ""}">'
            + label(l1, l2, n, tot)
            + '<div class="foldmark l"></div><div class="foldmark r"></div>'
            + '<div class="cframe"><span class="st l">✶</span><span class="st r">✶</span><span class="st bl">✶</span><span class="st br">✶</span>'
            + f'<div class="content {cls}">{inner}</div></div></section>')

def ul(items, tag="ul"):
    return f"<{tag}>" + "".join(f"<li>{i}</li>" for i in items) + f"</{tag}>"

def tl(rows):
    return '<table class="tl">' + "".join(f"<tr><td>{a}</td><td>{b}</td></tr>" for a, b in rows) + "</table>"

def logt(rows):
    return '<table class="log">' + "".join(f"<tr><td>{a}</td><td>{b}</td></tr>" for a, b in rows) + "</table>"

def person_de(r, name):
    d = P[r][name]
    h = f'<h2 class="ptitle">Runde {r} · {name} <span>· {GANG[r]}</span></h2>'
    if r == 1:
        h += f'<p class="role"><b>Deine Rolle:</b> {d["rolle"]}</p>'
        h += "<h3>Was du über den Abend weißt</h3>" + tl(d["abend"])
        h += "<h3>Pflicht – das erzählst du in dieser Runde von dir aus</h3>" + ul(d["pflicht"])
        h += "<h3>Nur auf direkte Frage</h3>" + ul(d["frage"])
        h += f'<h3>Dein Geheimnis</h3><p>{d["geheimnis"]} <i>Darüber darfst du schweigen oder flunkern.</i></p>'
        h += "<h3>Deine Ziele</h3>" + ul(d["ziele"], "ol")
        h += ('<p class="rule">Regel für Runde 1: Sag die Wahrheit, so wie du sie kennst – nur über dein eigenes '
              'Geheimnis darfst du schweigen oder flunkern.</p>')
        return h
    rule = d.get("status_rule") or (STATUS_RULE_INNOCENT_R2 if r == 2 else STATUS_RULE_INNOCENT_R3)
    h += f'<div class="status"><b>Dein Status: {d["status"]}</b><br>{rule}</div>'
    if "wahrheit" in d:
        h += "<h3>Die Wahrheit</h3>" + tl(d["wahrheit"])
        h += "<h3>Pflicht – das erzählst du in dieser Runde</h3>" + ul(d["pflicht"])
        h += "<h3>Nur auf direkte Frage</h3>" + ul(d["frage"])
        h += "<h3>Deine Ziele</h3>" + ul(d["ziele"], "ol")
        return h
    if "lage" in d:
        h += "<h3>Pflicht – das erzählst du in dieser Runde</h3>" + ul(d["pflicht"])
        h += "<h3>Die Lage</h3>" + ul(d["lage"])
        h += f'<h3>Ausreden</h3><p>{d["ausreden"]}</p>'
        h += "<h3>Deine Ziele</h3>" + ul(d["ziele"], "ol")
        return h
    pf = d["pflicht"]
    if "log" in d:
        k = d.get("log_at", len(pf) - 1) + 1
        h += "<h3>Pflicht – das erzählst du in dieser Runde</h3><ul>" + "".join(f"<li>{i}</li>" for i in pf[:k]) + "</ul>"
        h += logt(d["log"])
        if pf[k:]:
            h += "<ul>" + "".join(f"<li>{i}</li>" for i in pf[k:]) + "</ul>"
    else:
        h += "<h3>Pflicht – das erzählst du in dieser Runde</h3>" + ul(pf)
    h += "<h3>Nur auf direkte Frage</h3>" + ul(d["frage"])
    if r == 2:
        h += f'<h3>Dein Geheimnis</h3><p>{d["geheimnis"]}</p>'
    h += "<h3>Deine Ziele</h3>" + ul(d["ziele"], "ol")
    return h

def words(htmltext):
    t = re.sub(r"<[^>]+>", " ", htmltext)
    t = html.unescape(t)
    return len(re.findall(r"\w[\w'’\-]*", t))

pages = []
# Einführung
en_parts = INTRO_EN.split("<!--SPLIT-->")
n_intro = len(INTRO_DE) + len(en_parts)
for i, inner in enumerate(INTRO_DE, 1):
    pages.append(page("EINFÜHRUNG · FÜR ALLE", "zu Beginn öffnen und laut vorlesen", inner, i, n_intro))
for j, inner in enumerate(en_parts, len(INTRO_DE) + 1):
    pages.append(page("EINFÜHRUNG · FÜR ALLE", "English version for Erick", inner, j, n_intro, "en"))

stats = {}
for r in (1, 2, 3):
    b = BEWEIS[r]
    for i, inner in enumerate(b, 1):
        pages.append(page(f"RUNDE {r} · BEWEISE", "für die Tischmitte · " + SUB_WAIT, inner, i, len(b)))
    for name in ORDER:
        de = person_de(r, name)
        stats.setdefault(r, {})[name] = words(de)
        l1 = f"RUNDE {r} · {name.upper()}"
        if name == "Erick":
            pages.append(page(l1, SUB_WAIT, de))
            pages.append(page(l1, SUB_WAIT, '<h2 class="ptitle">Round ' + str(r) + ' · Erick <span>· English version</span></h2>' + P[r][name]["en"], cls="en"))
        else:
            pages.append(page(l1, SUB_WAIT, de))

for i, inner in enumerate(LOESUNG, 1):
    pages.append(page("LÖSUNG", "erst öffnen, wenn ALLE Haftbefehle abgegeben sind!", inner, i, len(LOESUNG)))

doc = ('<!doctype html><html lang="de"><head><meta charset="utf-8"><title>Krimidinner – Umschläge</title>'
       f'<style>{CSS}</style></head><body>' + "".join(pages) + "</body></html>")
open(OUT, "w", encoding="utf-8").write(doc)

for r, d in stats.items():
    m = sum(d.values()) / len(d)
    print(f"Runde {r}: Mittel {m:.0f} | " + ", ".join(f"{k} {v} ({(v/m-1)*100:+.0f}%)" for k, v in d.items()))
print("Seiten:", len(pages))
