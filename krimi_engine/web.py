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

DESIGN = """
body{font-family:'Lora',Georgia,serif;color:#221d14;background:#070b22 linear-gradient(170deg,#0b1240 0%,#120d36 45%,#05071a 100%) fixed}
#fx{position:fixed;inset:0;width:100%;height:100%;pointer-events:none;z-index:0}
header,main{position:relative;z-index:1}
header{padding:38px 16px 18px}
header .o{font-size:0;height:30px;animation:none;letter-spacing:0}
header .o span{display:inline-block;font-size:22px;margin:0 9px;color:#f6d77a;filter:drop-shadow(0 0 8px #f6d77a);animation:tw 1.8s ease-in-out infinite}
header .o span:nth-child(2){font-size:30px;animation-delay:.6s}header .o span:nth-child(3){animation-delay:1.2s}
@keyframes tw{0%,100%{transform:scale(.7) rotate(0);opacity:.55}50%{transform:scale(1.15) rotate(20deg);opacity:1}}
header h1{font:700 clamp(34px,9vw,54px)/1.05 'Playfair Display',Georgia,serif;letter-spacing:.01em;margin:8px 0 8px;text-shadow:none;
 background:linear-gradient(100deg,#b8862b 0%,#f9e7a6 22%,#d4a63c 40%,#fff6d0 50%,#c9952f 62%,#f7dd8c 80%,#b8862b 100%);background-size:250% 100%;
 -webkit-background-clip:text;background-clip:text;color:transparent;animation:shine 5s linear infinite;filter:drop-shadow(0 3px 18px rgba(246,200,90,.35))}
@keyframes shine{to{background-position:-250% 0}}
header p{font:500 13px/1.4 'Inter',system-ui,sans-serif;letter-spacing:.28em;text-transform:uppercase;color:#cdb77a;font-style:normal}
main{padding:6px 14px 70px}
.tab{background:rgba(9,12,40,.72);-webkit-backdrop-filter:blur(14px);backdrop-filter:blur(14px);border:1px solid rgba(246,215,122,.18);
 border-radius:999px;padding:6px;margin:4px 0 6px;gap:4px;top:8px;box-shadow:0 8px 30px rgba(0,0,0,.45)}
.tab button{border:0;background:transparent;color:#e9e3cf;font:600 14.5px 'Inter',system-ui,sans-serif;padding:10px 15px;border-radius:999px;opacity:.85}
.tab button.on{background:linear-gradient(135deg,#f9e7a6,#d4a63c 55%,#b8862b);color:#1b1404;opacity:1;box-shadow:0 0 18px rgba(246,200,90,.55)}
.tab button.zu::after{content:"";display:inline-block;width:7px;height:7px;margin-left:7px;border-radius:50%;background:#f6d77a;box-shadow:0 0 6px #f6d77a;vertical-align:middle;opacity:.7}
.vorlesen{background:none;border:0;color:#f6d77a;font:600 12.5px 'Inter',system-ui,sans-serif;letter-spacing:.22em;text-transform:uppercase;margin:18px 0 0;padding:0}
.vorlesen::before,.vorlesen::after{content:" ✦ "}
.card{position:relative;background:#fffcf4;border:0;border-radius:24px;padding:26px 20px 16px;margin:14px 0;
 box-shadow:0 0 0 1px rgba(212,166,60,.55),0 0 0 6px rgba(255,252,244,.06),0 18px 50px rgba(0,0,0,.55)}
.card::before{content:"";position:absolute;left:22px;right:22px;top:0;height:3px;border-radius:0 0 4px 4px;background:linear-gradient(90deg,transparent,#d4a63c,#f9e7a6,#d4a63c,transparent)}
.title{font:700 30px/1.15 'Playfair Display',Georgia,serif;color:#141a44;margin:2px 0 4px}
.subtitle{font:500 12px 'Inter',system-ui,sans-serif;letter-spacing:.2em;text-transform:uppercase;color:#a67c22;font-style:normal;margin-bottom:18px}
.subtitle::after{content:"";display:block;width:60px;height:1px;margin:14px auto 0;background:#d4a63c}
h2{font:700 24px/1.2 'Playfair Display',Georgia,serif;color:#141a44;border:0;padding:0;margin:6px 0 12px}
h2.ptitle span{font:600 12px 'Inter',sans-serif;letter-spacing:.08em;background:#141a44;color:#f6d77a}
p,li{font-size:17.5px;line-height:1.6}
b{color:#141a44}
.doc{background:#fff;border:1px solid #eadfc4;border-radius:16px;padding:14px 16px 6px;margin:14px 0;box-shadow:0 2px 10px rgba(60,40,0,.06)}
.doc-head{font:700 11.5px 'Inter',system-ui,sans-serif;letter-spacing:.18em;text-transform:uppercase;color:#a67c22;margin-bottom:8px;display:flex;align-items:center;gap:8px}
.doc-head::before{content:"✦";color:#d4a63c;font-size:13px}
.doc ul{list-style:none;padding-left:0}.doc li{position:relative;padding-left:18px;margin-bottom:10px}
.doc li::before{content:"";position:absolute;left:2px;top:.65em;width:6px;height:6px;border-radius:50%;background:#d4a63c}
.card>ul{padding-left:20px}.card>ul li::marker{color:#d4a63c}
.status{background:linear-gradient(135deg,#141a44,#2a2266);border-radius:16px}
.sec{border-radius:16px;border-left-width:4px}
.lock{background:rgba(255,255,255,.05);-webkit-backdrop-filter:blur(10px);backdrop-filter:blur(10px);border:1px solid rgba(246,215,122,.35);border-radius:24px;padding:34px 18px 26px;font-family:'Inter',system-ui,sans-serif}
.lock p:first-child{font:700 22px 'Playfair Display',Georgia,serif;color:#f9e7a6}
.lock p{color:#d9d4c3;font-size:15.5px}
.lock input{border:1px solid rgba(246,215,122,.6);background:rgba(255,255,255,.95);border-radius:14px;font:600 18px 'Inter',sans-serif;letter-spacing:.06em}
.lock button{border-radius:14px;background:linear-gradient(135deg,#f9e7a6,#d4a63c 55%,#b8862b);color:#1b1404;font:700 16px 'Inter',sans-serif;box-shadow:0 0 20px rgba(246,200,90,.45)}
.hint{color:#8f94b8;font:13px 'Inter',sans-serif}
.lock b{color:#f9e7a6}.status b{color:#f6d77a}
@media (prefers-reduced-motion:reduce){header h1,header .o span{animation:none}}
"""

FX = r"""
(()=>{const c=document.getElementById('fx'),x=c.getContext('2d');let W,H,R=Math.min(devicePixelRatio||1,2);
function rs(){W=innerWidth;H=innerHeight;c.width=W*R;c.height=H*R;x.setTransform(R,0,0,R,0,0)}rs();addEventListener('resize',rs);
const st=[...Array(70)].map(()=>({x:Math.random(),y:Math.random(),r:Math.random()*1.4+.3,p:Math.random()*6.28,s:.6+Math.random()*1.6}));
const sp=[...Array(9)].map(()=>({x:Math.random(),y:Math.random(),p:Math.random()*6.28,s:.5+Math.random(),z:4+Math.random()*6}));
let P=[],t0=0;const col=['#f9e7a6','#f6d77a','#ffb3c7','#bfe3ff','#ffffff'];
function boom(){const bx=W*(.15+Math.random()*.7),by=H*(.08+Math.random()*.35),k=col[Math.random()*col.length|0];
 for(let i=0;i<46;i++){const a=i/46*6.28,v=1+Math.random()*2.2;P.push({x:bx,y:by,vx:Math.cos(a)*v,vy:Math.sin(a)*v,l:1,k})}}
function star4(px,py,z,a){x.globalAlpha=a;x.fillStyle='#f9e7a6';x.beginPath();x.moveTo(px,py-z);x.quadraticCurveTo(px,py,px+z,py);x.quadraticCurveTo(px,py,px,py+z);
 x.quadraticCurveTo(px,py,px-z,py);x.quadraticCurveTo(px,py,px,py-z);x.fill()}
const still=matchMedia('(prefers-reduced-motion: reduce)').matches;
function f(t){x.clearRect(0,0,W,H);const q=t/1000;
 for(const s of st){x.globalAlpha=.25+.75*Math.abs(Math.sin(q*s.s+s.p));x.fillStyle='#fff';x.beginPath();x.arc(s.x*W,s.y*H,s.r,0,6.28);x.fill()}
 for(const s of sp){const a=Math.max(0,Math.sin(q*s.s+s.p));star4(s.x*W,s.y*H,s.z*a,a*.9)}
 if(t-t0>2600+Math.random()*1500){boom();t0=t}
 P=P.filter(p=>p.l>0);for(const p of P){p.x+=p.vx;p.y+=p.vy;p.vy+=.025;p.vx*=.985;p.vy*=.985;p.l-=.012;x.globalAlpha=Math.max(0,p.l)*.8;x.fillStyle=p.k;
  x.beginPath();x.arc(p.x,p.y,1.6,0,6.28);x.fill()}
 x.globalAlpha=1;if(!still)requestAnimationFrame(f)}requestAnimationFrame(f)})();
"""


def seite(F, titel, unter, abschnitte, pid):
    m = F["meta"]
    f = m.get("farben", {})
    css = CSS % {"c1": f.get("haupt", "#1f2a5a"), "c2": f.get("akzent", "#b08a2e"), "c3": f.get("linie", "#d8c48f")}
    data = json.dumps({"id": pid, "s": abschnitte})
    return f"""<!doctype html><html lang="de"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="robots" content="noindex"><title>{html.escape(m['titel'])}</title><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@600;700&family=Lora:ital,wght@0,400;0,600;1,400&family=Inter:wght@500;600;700&display=swap" rel="stylesheet"><style>{css}{DESIGN}</style></head><body>
<canvas id="fx"></canvas><header><div class="o"><span>✦</span><span>✦</span><span>✦</span></div><h1>{html.escape(titel)}</h1><p>{html.escape(unter)}</p></header>
<main><nav class="tab" id="tabs"></nav><div id="out"></div>
<p class="hint">Nur auf deinem Handy öffnen – nicht herumzeigen. 🤫</p></main>
<script type="application/json" id="d">{data}</script><script>{JS}</script><script>{FX}</script></body></html>"""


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
