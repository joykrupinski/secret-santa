"""Handy-Webseiten für ein Krimidinner (verschlüsselt, wie beim Wichteln).

  python3 web.py <fall.json> <ausgabeordner> <basis_url> [--codes R2,R3,LOESUNG]

Erzeugt:
  <aus>/<zufall>.html  je Person + eine Tisch-Seite (Einführung, Beweise, Lösung)
  links.txt            persönliche Links (mit Schlüssel hinter #) – NICHT committen
  codes.txt            Rundencodes (spoilerfrei, für die Spielleitung)

Sicherheit: Jeder Inhaltsblock ist mit AES-256-GCM verschlüsselt. Schlüssel =
SHA-256(Linkschlüssel + ":" + Rundencode). Runde 1 braucht keinen Code. Runde 2,
Runde 3 und die Lösung öffnen sich erst, wenn die Spielleitung das Codewort ansagt.
Quelltext oder Repo verraten nichts.
"""
import base64, hashlib, html, json, os, secrets, sys
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import krimi

WORTE = ["konfetti", "wunderkerze", "raclette", "sektkorken", "countdown", "bleigiessen",
         "feuerwerk", "glitzer", "luftschlange", "mitternacht", "dachterrasse", "rakete"]


def enc(plain, linkkey, code):
    k = hashlib.sha256((linkkey + ":" + code).encode()).digest()
    n = secrets.token_bytes(12)
    c = AESGCM(k).encrypt(n, plain.encode("utf-8"), None)
    return base64.b64encode(n + c).decode()


CSS = """
:root{--c1:%(c1)s;--c2:%(c2)s;--c3:%(c3)s}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%%}
body{margin:0;background:#0d1330;color:#1d1d1d;font:17px/1.45 Georgia,'Charter','Bitstream Charter',serif;
 background-image:radial-gradient(circle at 20%% 10%%,#25306b 0,transparent 40%%),radial-gradient(circle at 80%% 0,#3a2a5a 0,transparent 35%%)}
header{color:#fff;text-align:center;padding:26px 16px 8px}
header .o{color:var(--c2);font-size:22px;letter-spacing:8px}
header h1{font:800 28px/1.1 system-ui,-apple-system,'Inter',sans-serif;margin:6px 0 2px;letter-spacing:.02em}
header p{margin:0;color:#d8c48f;font-style:italic}
main{max-width:680px;margin:0 auto;padding:8px 12px 60px}
.tab{display:flex;gap:6px;overflow-x:auto;padding:10px 0 4px;position:sticky;top:0;background:#0d1330;z-index:5}
.tab button{flex:1 0 auto;border:1px solid var(--c2);background:transparent;color:#fff;border-radius:999px;padding:9px 14px;
 font:600 15px system-ui,sans-serif;white-space:nowrap}
.tab button.on{background:var(--c2);color:#111}
.tab button.zu::after{content:" 🔒"}
.card{background:#fffdf7;border-radius:16px;padding:18px 18px 10px;margin:12px 0;border:2px solid var(--c3);box-shadow:0 6px 24px rgba(0,0,0,.35)}
.lock{text-align:center;color:#fff;padding:26px 10px}
.lock p{margin:0 0 12px}
.lock input{font:18px system-ui,sans-serif;padding:12px 14px;border-radius:12px;border:2px solid var(--c2);width:70%%;max-width:260px;text-align:center}
.lock button{font:700 17px system-ui,sans-serif;padding:12px 18px;border-radius:12px;border:0;background:var(--c2);color:#111;margin-left:6px}
.err{color:#ff9b9b;min-height:1.3em;margin-top:8px}
h2{font:800 21px/1.2 system-ui,sans-serif;color:var(--c1);margin:4px 0 10px;border-bottom:2px solid var(--c3);padding-bottom:6px}
h2 span{color:var(--c2);font-weight:600}
h2.ptitle{font-size:20px}
h3{font:700 13.5px system-ui,sans-serif;text-transform:uppercase;letter-spacing:.06em;color:var(--c1);margin:18px 0 6px}
p{margin:0 0 10px}ul,ol{padding-left:22px;margin:0 0 10px}li{margin-bottom:7px}
.status{border:2px solid #111;border-radius:12px;padding:10px 12px;margin-bottom:12px;background:#fff}
.status b{font-family:system-ui,sans-serif}
.rule{font-size:14px;color:#555;border-top:1px dotted #aaa;padding-top:8px}
table{border-collapse:collapse;width:100%%}td{vertical-align:top;padding:4px 8px 4px 0}
table.tl td:first-child{font:700 14px system-ui,sans-serif;color:var(--c2);white-space:nowrap}
.doc{border:1.5px solid #8a7a5a;border-radius:10px;padding:10px 12px;margin:0 0 12px;background:#fff}
.doc-head{font:700 14px system-ui,sans-serif;color:#5a4a2a;margin-bottom:6px}
.protokoll,table.log{font:14px/1.4 ui-monospace,Menlo,monospace}
table.log{border:1px solid #999}table.log td{border-bottom:1px dotted #ccc;padding:4px 6px}table.log td:first-child{font-weight:700;white-space:nowrap}
.zeitung-kopf{font:700 19px Georgia,serif;border-bottom:2px solid #222;letter-spacing:.06em;margin-bottom:6px}
.zeitung-cols{font-size:16px}
.handschrift{font-style:italic;border-left:3px double #b33;padding:6px 12px}
.chat{font:15px system-ui,sans-serif}.chat .m{border-radius:14px;padding:7px 11px;margin:6px 0;max-width:85%%;background:#eef2e8}
.chat .m.r{margin-left:auto;background:#e6ecf6}.chat .m small{display:block;color:#777;font-size:11px}
.reveal{text-align:center;font:800 28px system-ui,sans-serif;color:var(--c1);border:3px double var(--c1);border-radius:12px;padding:10px;margin:6px 0 14px}
.title{font:800 24px system-ui,sans-serif;color:var(--c1);text-align:center;margin:0 0 4px}.subtitle{text-align:center;font-style:italic;color:var(--c2)}
svg{max-width:100%%;height:auto}.small{font-size:14px;color:#555}.center{text-align:center}
.vorlesen{background:#fff4d6;border-radius:10px;padding:8px 12px;font:600 14px system-ui,sans-serif;color:#5a4a2a;margin-bottom:12px}
.hint{color:#b9c0e0;text-align:center;font-size:14px;margin-top:22px}
body{font-size:17.5px;min-height:100vh;background-attachment:fixed}
header{position:relative;overflow:hidden;padding:30px 16px 14px}
header .o{animation:fun 2.4s ease-in-out infinite alternate}
@keyframes fun{from{opacity:.45;letter-spacing:8px}to{opacity:1;letter-spacing:12px}}
header h1{font-size:30px;text-shadow:0 2px 14px rgba(214,176,90,.45)}
header p{font-size:17px;margin-top:4px}
.tab{padding:12px 2px 8px;scrollbar-width:none}.tab::-webkit-scrollbar{display:none}
.tab button{padding:10px 16px;font-size:15.5px;transition:all .15s}
.card{padding:20px 16px 14px;border-radius:20px;border:0;background:linear-gradient(180deg,#fffdf7,#fbf6ea)}
h2.ptitle{display:flex;flex-wrap:wrap;gap:4px 8px;align-items:baseline;font-size:22px;border-bottom:0;padding-bottom:0;margin-bottom:12px}
h2.ptitle span{font-size:15px;background:var(--c3);color:#3a2f12;border-radius:999px;padding:2px 10px}
.status{border:0;border-radius:14px;padding:12px 14px;margin:0 0 14px;background:#1f2a5a;color:#fff;box-shadow:0 3px 12px rgba(31,42,90,.25)}
.status b{font-size:17px;display:block;margin-bottom:4px;color:#f3d98b}
.einstieg{font-size:17.5px;margin-bottom:6px}
.sec{border-radius:14px;padding:12px 14px 6px;margin:12px 0;background:#fff;border-left:5px solid var(--c2);box-shadow:0 1px 6px rgba(0,0,0,.06)}
.sec h3{display:flex;align-items:center;gap:8px;margin:0 0 8px;font-size:13.5px}
.sec .ico{font-size:19px;line-height:1}
.sec ul,.sec ol{padding-left:20px}.sec li{margin-bottom:9px}
.sec.pflicht{border-color:#2f7d4f;background:#f2faf4}.sec.pflicht h3{color:#2f7d4f}
.sec.frage{border-color:#7a4fb3;background:#f7f2fd}.sec.frage h3{color:#7a4fb3}
.sec.fragen{border-color:#2563a8;background:#eff5fc}.sec.fragen h3{color:#2563a8}
.sec.geheim{border-color:#b3261e;background:#fdf1f0}.sec.geheim h3{color:#b3261e}
.sec.ziele{border-color:#b08a2e;background:#fdf8ea}.sec.ziele h3{color:#8a6a1c}
.sec.zeit{border-color:#555;background:#f6f6f6}
.sec i{color:#444}
.rule{background:#fff4d6;border:0;border-radius:12px;padding:10px 12px;margin-top:14px;color:#5a4a2a;font-size:14.5px}
.rule::before{content:"⏱️ "}
.vorlesen{border-radius:999px;text-align:center;font-size:15px;padding:9px 12px}
.lock{background:rgba(255,255,255,.06);border:1px dashed var(--c2);border-radius:20px;margin-top:14px;padding:30px 16px}
.lock p:first-child{font-size:20px}
.lock input{width:100%%;max-width:300px;display:block;margin:0 auto 10px}
.lock button{margin:0;width:100%%;max-width:300px}
"""

JS = r"""
const K=location.hash.slice(1);const D=JSON.parse(document.getElementById('d').textContent);
const b64=s=>Uint8Array.from(atob(s),c=>c.charCodeAt(0));
async function dec(blob,code){const k=await crypto.subtle.digest('SHA-256',new TextEncoder().encode(K+':'+code));
 const key=await crypto.subtle.importKey('raw',k,'AES-GCM',false,['decrypt']);const b=b64(blob);
 const p=await crypto.subtle.decrypt({name:'AES-GCM',iv:b.slice(0,12)},key,b.slice(12));return new TextDecoder().decode(p)}
const norm=s=>s.trim().toLowerCase().replace(/ä/g,'ae').replace(/ö/g,'oe').replace(/ü/g,'ue').replace(/ß/g,'ss').replace(/[^a-z0-9]/g,'');
const tabs=document.getElementById('tabs'),out=document.getElementById('out');let cur=0;
function store(i,c){try{localStorage.setItem('k'+D.id+i,c)}catch(e){}}
function stored(i){try{return localStorage.getItem('k'+D.id+i)}catch(e){return null}}
async function show(i){cur=i;[...tabs.children].forEach((b,j)=>b.classList.toggle('on',j==i));const s=D.s[i];
 const tries=[s.code?null:'',stored(i)].filter(x=>x!==null);
 for(const c of tries){try{out.innerHTML=await dec(s.blob,c);tabs.children[i].classList.remove('zu');window.scrollTo(0,0);return}catch(e){}}
 out.innerHTML=`<div class="lock"><p>🔒 <b>${s.t}</b> ist noch verschlossen.</p><p>Gebt das Codewort ein, sobald die Spielleitung es ansagt.</p>
 <input id="c" autocomplete="off" autocapitalize="off" placeholder="Codewort"><button id="go">Öffnen</button><div class="err" id="e"></div></div>`;
 const go=async()=>{const c=norm(document.getElementById('c').value);try{out.innerHTML=await dec(s.blob,c);store(i,c);tabs.children[i].classList.remove('zu')}
  catch(e){document.getElementById('e').textContent='Das Codewort passt nicht – oder noch nicht. 😉'}};
 document.getElementById('go').onclick=go;document.getElementById('c').onkeydown=e=>{if(e.key==='Enter')go()}}
if(!K){out.innerHTML='<div class="lock"><p>Dieser Link ist unvollständig. Bitte öffne genau den Link, den du bekommen hast.</p></div>'}
else{D.s.forEach((s,i)=>{const b=document.createElement('button');b.textContent=s.t;if(s.code)b.classList.add('zu');b.onclick=()=>show(i);tabs.appendChild(b)});
 let last=0;D.s.forEach((s,i)=>{if(s.code&&stored(i))last=i});show(last)}
"""


def seite(F, titel, unter, abschnitte, pid):
    m = F["meta"]
    f = m.get("farben", {})
    css = CSS % {"c1": f.get("haupt", "#1f2a5a"), "c2": f.get("akzent", "#b08a2e"), "c3": f.get("linie", "#d8c48f")}
    data = json.dumps({"id": pid, "s": abschnitte})
    return f"""<!doctype html><html lang="de"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="robots" content="noindex"><title>{html.escape(m['titel'])}</title><style>{css}</style></head><body>
<header><div class="o">✦ ✦ ✦</div><h1>{html.escape(titel)}</h1><p>{html.escape(unter)}</p></header>
<main><nav class="tab" id="tabs"></nav><div id="out"></div>
<p class="hint">Nur auf deinem Handy öffnen – nicht herumzeigen. 🤫</p></main>
<script type="application/json" id="d">{data}</script><script>{JS}</script></body></html>"""


SEK = [("Deine Zeiten", "zeit", "🕰️"), ("Pflicht", "pflicht", "📣"), ("Nur wenn man dich fragt", "frage", "🤫"),
       ("Diese Fragen stellst du", "fragen", "🔎"), ("Dein Geheimnis", "geheim", "🗝️"), ("Deine Ziele", "ziele", "🎯")]


def schoen(h):
    """Personen-Umschlag in farbige Abschnitts-Boxen zerlegen."""
    import re
    h = h.replace("</b><br>", "</b>")
    h = re.sub(r'(<h2 class="ptitle">.*?) <span>· ([^<]*)</span>', lambda m: m.group(1) + ("" if "Runde" in m.group(2) else f" <span>{m.group(2)}</span>"), h)
    teile = re.split(r"(?=<h3>)", h)
    out = [teile[0]]
    for t in teile[1:]:
        m = re.match(r"<h3>(.*?)</h3>(.*)", t, re.S)
        titel, rest = m.group(1), m.group(2)
        regel = ""
        if '<p class="rule">' in rest:
            rest, regel = rest.split('<p class="rule">', 1)
            regel = '<p class="rule">' + regel
        cls, ico = "sonst", "✦"
        for key, c, i in SEK:
            if titel.startswith(key):
                cls, ico = c, i
        out.append(f'<section class="sec {cls}"><h3><span class="ico">{ico}</span>{titel}</h3>{rest}</section>{regel}')
    return "".join(out)


def karte(inner):
    return f'<div class="card">{inner}</div>'


def main():
    fall, aus, basis = sys.argv[1], sys.argv[2], sys.argv[3].rstrip("/")
    F = krimi.lade(fall)
    os.makedirs(aus, exist_ok=True)
    for x in os.listdir(aus):
        if x.endswith(".html"):
            os.remove(os.path.join(aus, x))
    if "--codes" in sys.argv:
        codes = sys.argv[sys.argv.index("--codes") + 1].split(",")
    else:
        w = WORTE[:]
        secrets.SystemRandom().shuffle(w)
        codes = w[:3]
    codes = ["".join(ch for ch in c.lower() if ch.isalnum()) for c in codes]
    kf = os.path.join(os.path.dirname(aus.rstrip('/')) or ".", "web_keys.json")
    alt = json.load(open(kf)) if os.path.exists(kf) else {}
    if "codes" in alt and "--codes" not in sys.argv:
        codes = alt["codes"]
    neu = {"codes": codes}

    def ids(name):
        if name in alt:
            neu[name] = alt[name]
        else:
            neu[name] = [secrets.token_urlsafe(16), secrets.token_hex(6)]
        return neu[name]
    rc = {1: "", 2: codes[0], 3: codes[1]}
    links, m = [], F["meta"]
    for n in krimi.namen(F):
        k, pid = ids(n)
        ab = [{"t": f"Runde {r}", "code": bool(rc[r]), "blob": enc(karte(schoen(krimi.person_html(F, n, r))), k, rc[r])} for r in (1, 2, 3)]
        open(os.path.join(aus, pid + ".html"), "w", encoding="utf-8").write(
            seite(F, m["titel"], f"Dein Umschlag, {n}", ab, pid))
        links.append((n, f"{basis}/{pid}.html#{k}"))
    # Tisch-Seite: Einführung (offen), Beweise je Runde, Lösung
    k, pid = ids("__tisch__")
    vl = '<div class="vorlesen">📣 Zum Vorlesen für alle</div>'
    ab = [{"t": "Einführung", "code": False, "blob": enc(vl + "".join(karte(x) for x in F["einfuehrung"]), k, "")}]
    for r in (1, 2, 3):
        ab.append({"t": f"Beweise {r}", "code": bool(rc[r]), "blob": enc(vl + "".join(karte(x) for x in F["beweise"][str(r)]), k, rc[r])})
    ab.append({"t": "Lösung", "code": True, "blob": enc("".join(karte(x) for x in F["loesung"]), k, codes[2])})
    open(os.path.join(aus, pid + ".html"), "w", encoding="utf-8").write(seite(F, m["titel"], "Tischmitte · zum Vorlesen", ab, pid))
    links.append(("TISCH (Einführung, Beweise, Lösung)", f"{basis}/{pid}.html#{k}"))
    with open(os.path.join(os.path.dirname(aus.rstrip('/')) or ".", "web_links.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(f"{a}: {b}" for a, b in links) + "\n")
        f.write(f"\nCodewort Runde 2: {codes[0]}\nCodewort Runde 3: {codes[1]}\nCodewort Lösung:  {codes[2]}\n")
    json.dump(neu, open(kf, "w"))
    print("Seiten:", len(links), "| Links + Codes in web_links.txt")


if __name__ == "__main__":
    main()
