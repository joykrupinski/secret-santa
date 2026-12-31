#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Krimi-Engine: baut, prüft und exportiert ein Krimidinner aus einer fall.json.

  python3 krimi.py check  <fall.json> [--spoilerfrei]
  python3 krimi.py build  <fall.json> <ausgabe-ordner>
  python3 krimi.py export <fall.json> <ausgabe-ordner>     # Tester-Dateien (ohne Lösung, ohne Status)

Datenmodell: siehe SCHEMA.md. Design-Regeln: siehe REGELN.md.
"""
import html, json, os, re, subprocess, sys

ENGINE = os.path.dirname(os.path.abspath(__file__))
RUNDEN = ("1", "2", "3")
VERBOTEN = [
    r"\bgott\w*", r"\bgöttlich", r"\bherrgott", r"\bhimmel\w*", r"\bhölle\w*", r"\bteufel\w*", r"\bengel\b", r"\bheilig\w*",
    r"\bkirch\w*", r"\bpriester\w*", r"\bpfarr\w*", r"\bpastor\w*", r"\bnonne\w*", r"\bmönch\w*", r"\bkloster\w*",
    r"\bbischof\w*", r"\bgebet\w*", r"\bbeten\b", r"\bsegen\b", r"\bamen\b", r"\bchristkind\w*", r"\bkrippe\w*",
    r"\bgottesdienst\w*", r"\bsünde\w*", r"\bbibel\w*", r"\bverdammt\w*", r"\bverflucht\w*", r"\bjesus\b", r"\bseele\w*",
    r"\bTODO\b", r"\bXXX\b", r"\?\?\?",
]


# ---------------------------------------------------------------- Laden

def lade(pfad):
    with open(pfad, encoding="utf-8") as f:
        return json.load(f)


INLINE = r"</?(b|i|em|strong|span|small|u|a)\b[^>]*>"


def text(h):
    return html.unescape(re.sub(r"<[^>]+>", " ", re.sub(INLINE, "", h or "")))


def md(h):
    """Grobe HTML→Text-Umwandlung mit Zeilenumbrüchen (für Exporte)."""
    h = re.sub(INLINE, "", h or "")
    h = re.sub(r"<h[23][^>]*>", "\n## ", h)
    h = re.sub(r"<li[^>]*>", "\n- ", h)
    h = re.sub(r"<tr[^>]*>", "\n", h)
    h = re.sub(r"</(p|div|h2|h3|ul|ol|table)>|<br\s*/?>", "\n", h)
    t = html.unescape(re.sub(r"<[^>]+>", " ", h))
    t = re.sub(r"[ \t]+", " ", t)
    return re.sub(r"\n\s*\n+", "\n\n", "\n".join(l.strip() for l in t.splitlines())).strip()


def woerter(h):
    return len(re.findall(r"\w[\w'’\-]*", text(h)))


def namen(F):
    return [s["name"] for s in F["spieler"]]


def item_index(F):
    """Alle Pflicht-/Frage-Items: {"Name:ID": (name, runde, art, item)}."""
    idx = {}
    for n, p in F["personen"].items():
        for r, d in p["runden"].items():
            for art in ("pflicht", "frage"):
                for it in d.get(art, []):
                    idx[f"{n}:{it['id']}"] = (n, int(r), art, it)
    return idx


def wegweiser_fuer(F, name, r):
    """Fragen, die `name` in Runde r stellen soll (aus Frage-Items anderer Personen)."""
    out = []
    for n, p in F["personen"].items():
        d = p["runden"].get(str(r), {})
        for it in d.get("frage", []):
            if it.get("wegweiser_an") == name:
                out.append((n, it))
    return out


def wegweiser_text(halter, it):
    return it.get("wegweiser_text") or f"Frag <b>{halter}</b>: „{it['stichwort']}?“"


# ---------------------------------------------------------------- Prüfen

def check(F, spoilerfrei=False):
    fehler, warn, info = [], [], []
    N = namen(F)
    T = F.get("taeter")
    idx = item_index(F)

    def E(cat, msg):
        fehler.append((cat, msg))

    def W(cat, msg):
        warn.append((cat, msg))

    if T not in N:
        E("Struktur", "taeter ist keine der spielenden Personen")
    if set(N) != set(F["personen"]):
        E("Struktur", f"spieler und personen passen nicht zusammen: {sorted(set(N) ^ set(F['personen']))}")
    for r in RUNDEN:
        if not F.get("beweise", {}).get(r):
            E("Struktur", f"Beweise für Runde {r} fehlen")
    if not F.get("einfuehrung"):
        E("Struktur", "einfuehrung fehlt")
    if not F.get("loesung"):
        E("Struktur", "loesung fehlt")

    # --- Personen / Runden / Aufbau
    for n in N:
        p = F["personen"].get(n, {})
        m = p.get("motiv")
        if not m or not {"text", "staerke", "oeffentlich_ab"} <= set(m):
            E("Motiv", f"{n}: motiv unvollständig (text, staerke, oeffentlich_ab)")
        for r in RUNDEN:
            d = p.get("runden", {}).get(r)
            if not d:
                E("Struktur", f"{n}: Runde {r} fehlt")
                continue
            if not d.get("einstieg"):
                E("Aufbau", f"{n} R{r}: einstieg fehlt")
            if len(d.get("pflicht", [])) < 2:
                E("Aufbau", f"{n} R{r}: weniger als 2 Pflicht-Infos")
            if len(d.get("frage", [])) > 2:
                E("Regel A3", f"{n} R{r}: mehr als 2 Frage-Infos")
            if not (2 <= len(d.get("ziele", [])) <= 3):
                E("Regel B3", f"{n} R{r}: {len(d.get('ziele', []))} Ziele (erlaubt 2–3)")
            if r != "1":
                st = d.get("status")
                if st not in ("unschuldig", "taeter"):
                    E("Regel E3", f"{n} R{r}: status fehlt")
                elif (st == "taeter") != (n == T):
                    E("Regel E3", f"{n} R{r}: status passt nicht zur Täterperson")
            if r in ("1", "2") and not d.get("geheimnis"):
                E("Aufbau", f"{n} R{r}: geheimnis fehlt (Runde 1 und 2 brauchen es bei allen)")
            ids = [i["id"] for i in d.get("pflicht", []) + d.get("frage", [])]
            if len(ids) != len(set(ids)):
                E("Struktur", f"{n} R{r}: doppelte Item-IDs")

    # --- A1 Wegweiser
    for key, (n, r, art, it) in idx.items():
        if art != "frage":
            continue
        an = it.get("wegweiser_an")
        if not an:
            E("Regel A1", f"{key}: Frage-Info ohne wegweiser_an")
        elif an == n or an not in N:
            E("Regel A1", f"{key}: wegweiser_an ungültig ({an})")
        if not it.get("stichwort") and not it.get("wegweiser_text"):
            E("Regel A1", f"{key}: stichwort fehlt")
    # IDs global eindeutig pro Person über Runden
    seen = {}
    for key in idx:
        seen[key] = seen.get(key, 0) + 1

    # --- B1 Ziele erreichbar
    hint_ids = {h["id"]: h for h in F.get("hinweise", [])}
    for n in N:
        for r in RUNDEN:
            for z in F["personen"].get(n, {}).get("runden", {}).get(r, {}).get("ziele", []):
                refs = z.get("durch", [])
                if not refs:
                    E("Regel B1", f"{n} R{r}: Ziel ohne 'durch': {text(z['text'])[:60]}")
                    continue
                for ref in refs:
                    if ref.startswith("Beweis:"):
                        rr = int(ref.split(":")[1])
                        if rr > int(r):
                            E("Regel B4", f"{n} R{r}: Ziel braucht Beweis aus späterer Runde ({ref})")
                        continue
                    if ref in hint_ids:
                        if hint_ids[ref]["runde"] > int(r):
                            E("Regel B4", f"{n} R{r}: Ziel braucht Hinweis aus späterer Runde ({ref})")
                        continue
                    if ref not in idx:
                        E("Regel B1", f"{n} R{r}: Ziel verweist auf unbekanntes Item {ref}")
                        continue
                    hn, hr, art, it = idx[ref]
                    if hn == n:
                        E("Regel B1", f"{n} R{r}: Ziel lässt sich nur mit eigener Info lösen ({ref})")
                    if hr > int(r):
                        E("Regel B4", f"{n} R{r}: Ziel braucht Info aus späterer Runde ({ref})")
                    if art == "frage" and it.get("wegweiser_an") != n:
                        E("Regel B1", f"{n} R{r}: Ziel braucht Frage-Info {ref}, aber der Wegweiser zeigt nicht auf {n}")

    # --- C Motive
    mot = {n: F["personen"].get(n, {}).get("motiv", {}) for n in N}
    stark = [n for n in N if mot[n].get("staerke", 0) >= 4]
    if len(stark) < 3:
        E("Regel C1", f"nur {len(stark)} Personen mit starkem Motiv (≥4), mind. 3 nötig")
    if T in mot:
        ts = mot[T].get("staerke", 0)
        andere = sorted((mot[n].get("staerke", 0) for n in N if n != T), reverse=True)
        if andere and ts > andere[0]:
            E("Regel C2", "Motiv der Täterperson ist stärker als jedes andere")
        sichtbar_r2 = [n for n in N if n != T and mot[n].get("staerke", 0) >= 4 and mot[n].get("oeffentlich_ab", 9) <= 2]
        if len(sichtbar_r2) < 2:
            E("Regel C3", f"nach Runde 2 sind nur {len(sichtbar_r2)} unschuldige starke Motive bekannt (mind. 2)")
        sichtbar_r1 = [n for n in N if mot[n].get("oeffentlich_ab", 9) <= 1]
        if len(sichtbar_r1) < 3:
            W("Motiv", f"nach Runde 1 sind nur {len(sichtbar_r1)} Motive bekannt (empfohlen ≥3)")

    # --- D Indizien
    H = F.get("hinweise", [])
    sch = F.get("schluesse", {})
    for k, frage in sch.items():
        cnt = sum(1 for h in H if h.get("schluss") == k)
        if cnt < 3:
            E("Regel D1", f"Schluss {k} hat nur {cnt} Hinweise ({frage})")
    for h in H:
        q = h.get("quelle", "")
        if q != "Beweis" and q not in idx:
            E("Hinweise", f"{h['id']}: unbekannte quelle {q}")
        elif q in idx and idx[q][1] != h["runde"]:
            E("Hinweise", f"{h['id']}: Runde passt nicht zur Quelle {q}")
    for bis in (1, 2):
        zaehl = {n: 0 for n in N}
        for h in H:
            if h["runde"] <= bis and h.get("zeigt_auf") in zaehl and not h.get("entlastet_spaeter_nicht_noetig"):
                zaehl[h["zeigt_auf"]] += 1
        if T in zaehl:
            max_and = max([v for n, v in zaehl.items() if n != T] or [0])
            if zaehl[T] > max_and:
                E("Regel D2", f"nach Runde {bis} zeigen mehr Indizien auf die Täterperson als auf jede andere")
    falsch = {h["zeigt_auf"] for h in H if h.get("zeigt_auf") != T and h["runde"] <= 2 and h.get("aufgeloest_in") == 3}
    if len(falsch) < 2:
        E("Regel D3", f"nur {len(falsch)} Unschuldige mit belastendem Indiz, das sich in Runde 3 auflöst (mind. 2)")
    ent = [h for h in H if h.get("entscheidend")]
    if not ent:
        E("Regel D4", "kein Hinweis als entscheidend markiert")
    elif any(h["runde"] != 3 for h in ent):
        E("Regel D4", "entscheidender Hinweis liegt nicht in Runde 3")

    # --- E2 Längen
    laengen = {}
    for r in RUNDEN:
        w = {n: woerter(person_html(F, n, int(r))) for n in N if F["personen"].get(n, {}).get("runden", {}).get(r)}
        if not w:
            continue
        mittel = sum(w.values()) / len(w)
        laengen[r] = (mittel, w)
        for n, v in w.items():
            if abs(v / mittel - 1) > 0.15:
                E("Regel E2", f"R{r} {n}: Länge {v} Wörter ({(v / mittel - 1) * 100:+.0f}% vom Mittel {mittel:.0f})")

    # --- E5 verbotene Wörter
    alles = json.dumps(F, ensure_ascii=False)
    for pat in VERBOTEN:
        for m in re.finditer(pat, alles, re.I):
            E("Regel E5", f"verbotener Begriff gefunden: „{m.group(0)}“")

    # --- Ausgabe
    print("=" * 60)
    print("KRIMI-CHECK", "(spoilerfrei)" if spoilerfrei else "")
    print("=" * 60)
    if spoilerfrei:
        from collections import Counter
        cf, cw = Counter(c for c, _ in fehler), Counter(c for c, _ in warn)
        print(f"Fehler: {len(fehler)}", dict(cf) if cf else "")
        print(f"Warnungen: {len(warn)}", dict(cw) if cw else "")
        if laengen:
            for r, (m, w) in laengen.items():
                dev = max(abs(v / m - 1) for v in w.values()) * 100
                print(f"Runde {r}: Längen max. ±{dev:.0f}% (Mittel {m:.0f} Wörter)")
    else:
        for c, msg in fehler:
            print(f"FEHLER  [{c}] {msg}")
        for c, msg in warn:
            print(f"WARNUNG [{c}] {msg}")
        for r, (m, w) in laengen.items():
            print(f"Runde {r}: Mittel {m:.0f} | " + ", ".join(f"{k} {v} ({(v / m - 1) * 100:+.0f}%)" for k, v in w.items()))
        print("Motive:", ", ".join(f"{n} {mot[n].get('staerke')}/R{mot[n].get('oeffentlich_ab')}" for n in N))
    print("ERGEBNIS:", "OK" if not fehler else f"{len(fehler)} FEHLER")
    return not fehler


# ---------------------------------------------------------------- HTML

def css(F):
    t = F.get("meta", {}).get("farben", {})
    c1, c2, c3 = t.get("haupt", "#1f2a5a"), t.get("akzent", "#b08a2e"), t.get("linie", "#d8c48f")
    return open(os.path.join(ENGINE, "stil.css"), encoding="utf-8").read() \
        .replace("--C1--", c1).replace("--C2--", c2).replace("--C3--", c3)


def orn(F):
    return F.get("meta", {}).get("ornament", "✦")


def ul(items, tag="ul"):
    return f"<{tag}>" + "".join(f"<li>{i}</li>" for i in items) + f"</{tag}>"


def tl(rows):
    return '<table class="tl">' + "".join(f"<tr><td>{a}</td><td>{b}</td></tr>" for a, b in rows) + "</table>"


def status_text(F, n, r, d):
    if d.get("status_text"):
        return d["status_text"]
    if d["status"] == "taeter":
        return ("Du warst es. Ab jetzt darfst du lügen, um dich zu schützen – aber widersprich keinen Beweisen, "
                "die auf dem Tisch liegen.")
    if r == 2:
        return "Du bist unschuldig. Du sagst die Wahrheit – nur über dein eigenes Geheimnis darfst du noch schweigen oder flunkern."
    return "Du bist unschuldig. In dieser Runde sagst du alles ehrlich, auch dein Geheimnis."


def person_html(F, n, r):
    d = F["personen"][n]["runden"][str(r)]
    gang = F.get("meta", {}).get("gaenge", ["Vorspeise", "Hauptgang", "Dessert"])[r - 1]
    h = f'<h2 class="ptitle">Runde {r} · {n} <span>· {gang}</span></h2>'
    if r >= 2:
        h += f'<div class="status"><b>Dein Status: {"Du warst es." if d["status"] == "taeter" else "Unschuldig."}</b><br>{status_text(F, n, r, d)}</div>'
    h += f'<div class="einstieg">{d["einstieg"]}</div>'
    if d.get("zeitleiste"):
        h += "<h3>Deine Zeiten</h3>" + tl(d["zeitleiste"])
    h += "<h3>Pflicht – das erzählst du von dir aus</h3>" + ul([i["text"] for i in d["pflicht"]])
    fr = d.get("frage", [])
    h += "<h3>Nur wenn man dich fragt</h3>"
    if fr:
        h += ul([f'<i>Wenn dich jemand fragt: „{i["stichwort"]}?“</i> → {i["text"]}' for i in fr])
    else:
        h += "<p><i>In dieser Runde hast du nichts, was du nur auf Nachfrage verrätst.</i></p>"
    ww = wegweiser_fuer(F, n, r)
    h += "<h3>Diese Fragen stellst du</h3>"
    if ww:
        h += ul([wegweiser_text(hn, it) for hn, it in ww])
    else:
        h += "<p><i>Frag, wen du willst – du hast keine Pflicht-Frage.</i></p>"
    if d.get("geheimnis"):
        zusatz = " <i>Darüber darfst du in dieser Runde noch schweigen oder flunkern.</i>" if r < 3 else ""
        h += f'<h3>Dein Geheimnis</h3><p>{d["geheimnis"]}{zusatz}</p>'
    h += "<h3>Deine Ziele</h3>" + ul([z["text"] for z in d["ziele"]], "ol")
    h += ('<p class="rule">Letzte 5 Minuten der Runde: Aufdeck-Minute – wenn niemand nach deinen „Nur wenn man dich fragt“-Infos '
          'gefragt hat, liest du sie jetzt vor.</p>')
    return h


def page(F, l1, l2, inner, n=None, tot=None, cls=""):
    o = orn(F)
    suffix = f" ({n}/{tot})" if tot and tot > 1 else ""
    return (f'<section class="page" data-label="{html.escape(l1)}{suffix}">'
            f'<div class="label"><span class="stars l">{o}</span><span class="stars r">{o}</span>'
            f'<div class="l1">{l1}{suffix}</div><div class="l2">{l2}</div></div>'
            '<div class="fold">✂ hier umknicken – Text nach innen · Unterkante bis an diese Linie hochklappen</div>'
            '<div class="foldmark l"></div><div class="foldmark r"></div>'
            f'<div class="cframe"><span class="st l">{o}</span><span class="st r">{o}</span>'
            f'<span class="st bl">{o}</span><span class="st br">{o}</span>'
            f'<div class="content {cls}">{inner}</div></div></section>')


def doc(F, title, pages, extra_css=""):
    return (f'<!doctype html><html lang="de"><head><meta charset="utf-8"><title>{html.escape(title)}</title>'
            f'<style>{css(F)}{extra_css}</style></head><body>' + "".join(pages) + "</body></html>")


def build_umschlaege(F):
    warte = "erst öffnen, wenn die Spielleitung es sagt"
    P = []
    e = F["einfuehrung"]
    for i, inner in enumerate(e, 1):
        P.append(page(F, "EINFÜHRUNG · FÜR ALLE", "zu Beginn öffnen und laut vorlesen", inner, i, len(e)))
    plan = []
    for r in (1, 2, 3):
        b = F["beweise"][str(r)]
        for i, inner in enumerate(b, 1):
            P.append(page(F, f"RUNDE {r} · BEWEISE", "für die Tischmitte · " + warte, inner, i, len(b)))
        for n in namen(F):
            P.append(page(F, f"RUNDE {r} · {n.upper()}", warte, person_html(F, n, r)))
    lo = F["loesung"]
    for i, inner in enumerate(lo, 1):
        P.append(page(F, "LÖSUNG", "erst öffnen, wenn ALLE Haftbefehle abgegeben sind!", inner, i, len(lo)))
    return doc(F, F["meta"]["titel"] + " – Umschläge", P)


def karte(F, s, pos):
    o = orn(F)
    cls = "name long" if len(s["name"]) > 10 else "name"
    f = (f'<div class="frame"><span class="st l">{o}</span><span class="st r">{o}</span>'
         f'<div class="{cls}">{s["name"]}</div><div class="role">{s.get("rolle_titel", "")}</div>'
         f'<div class="teaser">{s.get("teaser", "")}</div></div>')
    return (f'<div class="card {pos}"><div class="half up">{f}</div><div class="foldline"></div>'
            f'<div class="half down">{f}</div><div class="cutnote">an der gestrichelten Linie schneiden · an der gepunkteten Linie falten</div></div>')


def build_karten(F):
    M = F["meta"]
    o = orn(F)
    karten = list(F["spieler"]) + ([F["opfer_karte"]] if F.get("opfer_karte") else [])
    if len(karten) % 2:
        karten.append({"name": M.get("titel", ""), "rolle_titel": M.get("untertitel", ""), "teaser": M.get("anlass", "")})
    P = []
    for i in range(0, len(karten), 2):
        P.append('<section class="kpage">' + karte(F, karten[i], "top") + karte(F, karten[i + 1], "bottom") + "</section>")
    if F.get("grundriss_svg"):
        P.append(f'<section class="kpage"><div class="inner"><h1>{M.get("grundriss_titel", "Grundriss")}</h1>'
                 f'<div class="sub">für die Tischmitte</div>{F["grundriss_svg"]}</div></section>')
    regeln = [
        "<b>Umschläge:</b> pro Runde einer für dich und einer mit Beweisen für alle. Deinen Umschlag niemandem zeigen – nur daraus erzählen.",
        "<b>Ablauf jeder Runde:</b> 5 Min. lesen → Beweise vorlesen → reihum alle <b>Pflicht</b>-Infos → freie Befragung (zuerst die Fragen aus „Diese Fragen stellst du“) → <b>Aufdeck-Minute</b>.",
        "<b>Nur wenn man dich fragt:</b> verrätst du, sobald jemand danach fragt. Spätestens in der Aufdeck-Minute liest du es vor.",
        "<b>Dein Geheimnis:</b> In Runde 1 und 2 darfst du darüber schweigen oder flunkern. In Runde 3 gestehst du es.",
        "<b>Sonst lügt niemand über die Tat</b> – nur über ihr eigenes Geheimnis dürfen alle in Runde 1–2 schweigen oder flunkern. Die Person, die es getan hat, darf ab Runde 2 auch über die Tat lügen; sie erfährt es selbst erst in Runde 2.",
        "Nach Runde 3: <b>Haftbefehl</b> ausfüllen. Erst dann wird die Lösung geöffnet.",
    ] + F.get("regeln_extra", [])
    gute = M.get("gute_fragen", "Wo warst du zur Tatzeit? Wer hat dich gesehen? Was hast du gehört? Was wollte das Opfer von dir?")
    P.append('<section class="kpage"><div class="inner"><h1>Die Regeln</h1><div class="sub">für die Tischmitte</div>'
             f'<div class="box"><ol class="rules">{"".join(f"<li>{x}</li>" for x in regeln)}</ol></div>'
             f'<div class="box" style="margin-top:6mm;font-size:12pt"><b>Gute Fragen:</b> {gute}</div></div></section>')
    felder = M.get("haftbefehl_felder", ["Beschuldigte Person", "Motiv – warum?", "Gelegenheit – wann und wie?", "Wichtigster Beweis"])
    body = "".join(f'<div class="field">{f}</div><div class="line"></div><div class="line"></div>' for f in felder)
    w = lambda cls: (f'<div class="warrant {cls}"><div class="w-head"><div class="w-title">HAFTBEFEHL</div>'
                     f'<div class="w-org">{M.get("polizei", "Kriminalpolizei")}<br>Az. {M.get("aktenzeichen", "")}</div></div>'
                     f'<div class="w-intro">Hiermit beantrage ich die sofortige Festnahme der folgenden Person wegen {M.get("tat", "der Tat")}:</div>'
                     + body + '<div class="w-sign"><div><div class="field">Ermittelnde Person</div><div class="line"></div></div>'
                     '<div><div class="field">Unterschrift</div><div class="line"></div></div></div>'
                     f'<div class="stamp">KRIPO<br>{o} geprüft {o}</div></div>')
    for _ in range((len(F["spieler"]) + 2) // 2):
        P.append('<section class="kpage">' + w("w1") + w("w2") + "</section>")
    awards = M.get("awards", ["Oscar für die beste Vorstellung", "Pokerface des Abends", "Beste Detektivarbeit", "Bestes Outfit"])
    ballot = (f'<div class="ballot"><h3>{o} AWARD-STIMMZETTEL {o}</h3><div style="font-size:9pt;color:#555">Nicht für dich selbst stimmen.</div>'
              + "".join(f'<div class="aw"><span>{a}:</span><i></i></div>' for a in awards) + "</div>")
    P.append('<section class="kpage"><div class="ballots">' + ballot * 8 + "</div></section>")
    return doc(F, M["titel"] + " – Tischkarten", P)


def pdf(html_path, pdf_path):
    env = dict(os.environ)
    try:
        root = subprocess.run(["npm", "root", "-g"], capture_output=True, text=True).stdout.strip()
        env["NODE_PATH"] = root + (":" + env["NODE_PATH"] if env.get("NODE_PATH") else "")
    except Exception:
        pass
    r = subprocess.run(["node", os.path.join(ENGINE, "pdf.js"), os.path.abspath(html_path), os.path.abspath(pdf_path)],
                       capture_output=True, text=True, env=env)
    print(r.stdout.strip() or r.stderr.strip())
    return "OVERFLOW: none" in r.stdout


def build(F, out):
    geheim = os.path.join(out, "SPOILER_nicht_oeffnen")
    druck = os.path.join(out, "DRUCKEN")
    os.makedirs(geheim, exist_ok=True)
    os.makedirs(druck, exist_ok=True)
    u = os.path.join(geheim, "umschlaege.html")
    k = os.path.join(out, "tischkarten.html")
    open(u, "w", encoding="utf-8").write(build_umschlaege(F))
    open(k, "w", encoding="utf-8").write(build_karten(F))
    ok1 = pdf(u, os.path.join(druck, "2_Umschlaege_NICHT_ANSEHEN_blind_drucken.pdf"))
    ok2 = pdf(k, os.path.join(druck, "1_Tischkarten_Haftbefehle_ANSEHEN_ERLAUBT.pdf"))
    open(os.path.join(druck, "DRUCKANLEITUNG.txt"), "w", encoding="utf-8").write(druckanleitung(F))
    print("Build:", "OK" if ok1 and ok2 else "ÜBERLAUF – Text kürzen!")
    return ok1 and ok2


def druckanleitung(F):
    zeilen, seite = [], 1
    def add(anz, etikett):
        nonlocal seite
        bis = seite + anz - 1
        zeilen.append(f"  {seite if anz == 1 else f'{seite}–{bis}':<8} {etikett}")
        seite = bis + 1
    add(len(F["einfuehrung"]), "EINFÜHRUNG · FÜR ALLE")
    for r in (1, 2, 3):
        add(len(F["beweise"][str(r)]), f"RUNDE {r} · BEWEISE")
        for n in namen(F):
            add(1, f"RUNDE {r} · {n.upper()}")
    add(len(F["loesung"]), "LÖSUNG  (getrennt aufbewahren!)")
    umschl = 1 + 3 * (1 + len(namen(F))) + 1
    return f"""DRUCKANLEITUNG – {F['meta']['titel']}
{'=' * 60}
Beide Dateien: A4, einseitig, Farbe, Skalierung „Tatsächliche Größe / 100 %“.

1_Tischkarten_Haftbefehle_ANSEHEN_ERLAUBT.pdf – darf angesehen werden.
  Tischkarten an der gestrichelten Linie schneiden, an der gepunkteten falten.

2_Umschlaege_NICHT_ANSEHEN_blind_drucken.pdf – NICHT öffnen!
  Ohne Vorschau drucken (Windows: Rechtsklick → Drucken) oder von jemand anderem drucken lassen.
  Jede Seite: nur den Namensstreifen oben lesen, Unterkante bis an die ✂-Linie hochklappen.
  Mehrseitige Umschläge mit Büroklammer zusammenhalten.

Seitenplan ({seite - 1} Seiten, {umschl} Umschläge/Stapel):
""" + "\n".join(zeilen) + "\n"


# ---------------------------------------------------------------- Export für Tester

def export(F, out):
    """Schreibt Tester-Dateien OHNE Lösung, Status, Täter-Infos und Motiv-Metadaten.
    tisch_runde{r}.md: was ein realistischer Tisch bis Runde r weiß (öffentlich + Pflicht + Frage-Infos, die spätestens
    in der Aufdeck-Minute alle kennen). Die Täterperson erzählt, was in ihren Pflicht-/Frage-Items steht (ggf. Lügen);
    ihre Wahrheit steht nur in ihrem 'einstieg' und wird nicht exportiert.
    motive_runde{r}.md: nur die bis dahin öffentlich bekannten Motive (für den Motiv-Test).
    """
    os.makedirs(out, exist_ok=True)
    N = namen(F)
    T = F["taeter"]
    for r in (1, 2, 3):
        L = [f"# Was der Tisch bis Runde {r} weiß\n", "## Einführung\n", *[md(x) for x in F["einfuehrung"]]]
        for rr in range(1, r + 1):
            L.append(f"\n## Beweise Runde {rr}\n")
            L += [md(x) for x in F["beweise"][str(rr)]]
            L.append(f"\n## Aussagen Runde {rr}\n")
            for n in N:
                d = F["personen"][n]["runden"][str(rr)]
                pf, fr = d["pflicht"], d.get("frage", [])   # Pflicht/Frage = was die Person tatsächlich sagt (Täter: inkl. Lügen)
                L.append(f"### {n}")
                L += [f"- {text(i['text'])}" for i in pf]
                L += [f"- (auf Nachfrage „{i.get('stichwort', '')}?“) {text(i['text'])}" for i in fr]
                if rr == 3:
                    g = d.get("geheimnis") or F["personen"][n]["runden"]["2"].get("geheimnis")
                    if g:
                        L.append(f"- (gesteht das Geheimnis) {text(g)}")
        open(os.path.join(out, f"tisch_runde{r}.md"), "w", encoding="utf-8").write("\n".join(L))
        M = [f"# Öffentlich bekannte Motive bis Runde {r}\n"]
        for n in N:
            m = F["personen"][n]["motiv"]
            M.append(f"- **{n}:** " + (text(m.get(f"oeffentlicher_text_r{r}") or m.get("oeffentlicher_text", m["text"])) if m["oeffentlich_ab"] <= r else "(kein Motiv bekannt)"))
        open(os.path.join(out, f"motive_runde{r}.md"), "w", encoding="utf-8").write("\n".join(M))
        # Nur Pflicht-Aussagen + Beweise (Stand vor der freien Befragung) – für Rollen-Simulation
        B = [f"# Runde {r}: Beweise und Pflicht-Aussagen (vor der Befragung)\n"]
        if r == 1:
            B += ["## Einführung\n", *[md(x) for x in F["einfuehrung"]]]
        B += [f"\n## Beweise Runde {r}\n", *[md(x) for x in F["beweise"][str(r)]], f"\n## Pflicht-Aussagen Runde {r}\n"]
        for n in N:
            B.append(f"### {n}")
            B += [f"- {text(i['text'])}" for i in F["personen"][n]["runden"][str(r)]["pflicht"]]
        open(os.path.join(out, f"pflicht_runde{r}.md"), "w", encoding="utf-8").write("\n".join(B))
    # Eigene Umschläge pro Person (enthält Status → nur an die jeweilige Persona geben)
    pdir = os.path.join(out, "spieler")
    os.makedirs(pdir, exist_ok=True)
    for n in N:
        for r in (1, 2, 3):
            open(os.path.join(pdir, f"{n}_runde{r}.md"), "w", encoding="utf-8").write(
                f"# Dein Umschlag – Runde {r} – {n}\n\n" + md(person_html(F, n, r)))
    print("Export geschrieben nach", out)


# ---------------------------------------------------------------- CLI

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(1)
    cmd, fall = sys.argv[1], lade(sys.argv[2])
    if cmd == "check":
        sys.exit(0 if check(fall, "--spoilerfrei" in sys.argv) else 1)
    if cmd == "build":
        sys.exit(0 if build(fall, sys.argv[3]) else 1)
    if cmd == "export":
        export(fall, sys.argv[3])
        sys.exit(0)
    print(__doc__)
    sys.exit(1)
