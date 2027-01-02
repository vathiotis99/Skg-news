import json, html, os, shutil
import pathlib
OUT=str(pathlib.Path(__file__).resolve().parent.parent)
A=json.load(open(f"{OUT}/data/articles.json"))
# Προγραμματισμένα άρθρα (data/scheduled.json): όσα έφτασε η ώρα τους μπαίνουν στα δημοσιευμένα.
import datetime as _sdt
try: _S=json.load(open(f"{OUT}/data/scheduled.json"))
except Exception: _S=[]
if _S:
    _now=_sdt.datetime.now(_sdt.timezone.utc)
    _due=[a for a in _S if _sdt.datetime.fromisoformat(a["pub"])<=_now]
    if _due:
        _due.sort(key=lambda a:a["pub"],reverse=True)
        A=_due+A
        json.dump(A,open(f"{OUT}/data/articles.json","w"),ensure_ascii=False,indent=1)
        json.dump([a for a in _S if a not in _due],open(f"{OUT}/data/scheduled.json","w"),ensure_ascii=False,indent=1)
        print("δημοσιεύτηκαν προγραμματισμένα:",len(_due))
# Έλεγχος φωτογραφιών Wikimedia: η μικρογραφία πρέπει να έχει τη μορφή
# .../commons/thumb/<x>/<xy>/<Αρχείο>/<πλάτος>px-<Αρχείο> (με το όνομα αρχείου ΚΑΙ ως φάκελο),
# αλλιώς η εικόνα δεν φορτώνει. Σταματάμε το build αν βρεθεί λάθος.
import re as _re, sys as _sys
_bad=[]
for _a in A:
    _u=_a.get("img",{}).get("u","")
    if "wikimedia.org" in _u and "/thumb/" in _u:
        _m=_re.search(r"/commons/thumb/[0-9a-f]/[0-9a-f]{2}/([^/]+)/(?:lossy-)?(?:page\d+-)?\d+px-([^/?]+)$",_u)
        if not _m or not (_m.group(2)==_m.group(1) or _m.group(2).startswith(_m.group(1))):
            _bad.append((_a["slug"],_u))
# Κάθε φωτογραφία του Commons θέλει το όνομα του φωτογράφου (img.au) — σταματά μόνο όταν χτίζει συντάκτης, όχι στο GitHub
import os as _os
_noau=[_a["slug"] for _a in A if "wikimedia.org" in _a.get("img",{}).get("u","") and (_a["img"].get("au") or "").strip().lower() in ("","wikimedia commons","wikimedia commons user","commons","own work","unknown","άγνωστος","αρχείο")]
for _s in _noau: print("ΛΕΙΠΕΙ ΦΩΤΟΓΡΑΦΟΣ (βάλε στο img.au το Artist του Commons, αλλιώς τον χρήστη που ανέβασε το αρχείο):",_s,file=_sys.stderr)
if _noau and not _os.environ.get("GITHUB_ACTIONS"): _sys.exit(1)
if _bad:
    for _s,_u in _bad: print("ΛΑΘΟΣ URL ΦΩΤΟΓΡΑΦΙΑΣ:",_s,_u,file=_sys.stderr)
    _sys.exit(1)
A.sort(key=lambda a:(a.get("pub") or a["date_iso"]+"T00:30:00+02:00",a.get("order",0)),reverse=True)  # πιο πρόσφατα πρώτα (ώρα δημοσίευσης)
CATID={"Πολιτική":"politiki","Θεσσαλονίκη":"thessaloniki","Αθήνα":"athina","Επαρχία":"eparxia","Κοινωνία":"koinonia","Οικονομία":"oikonomia","Καιρός":"kairos","Ομογένεια":"omogeneia","Διεθνή":"diethni"}
E=html.escape
CSS=r""":root{color-scheme:light dark;--bg:light-dark(#fff,#111214);--ink:light-dark(#111,#f1f1f1);--soft:light-dark(#5b5f66,#a7abb2);--line:light-dark(#e3e3e3,#2a2c30);--red:#d4231b;--ad:light-dark(#f3f3f1,#1c1d20)}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 Inter,system-ui,sans-serif;overflow-x:clip}
h1,h2,h3{font-family:Literata,Georgia,serif;line-height:1.08;margin:0}
a{color:inherit;text-decoration:none}
.wrap{max-width:1240px;margin:0 auto;padding-inline:max(16px,4vw)}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
.top{border-bottom:3px solid var(--ink);position:relative}
@media(max-width:700px){.top .date{display:none}#wx{position:absolute;right:16px;top:14px;margin:0}#wx small{display:none}}
.bar{display:flex;align-items:center;justify-content:space-between;gap:12px;padding-block:14px}
.logo{font:800 clamp(30px,5vw,46px)/1 Literata,Georgia,serif;letter-spacing:-.02em}
.logo b{color:var(--red)}
.date{color:var(--soft);font-size:14px}
nav{display:flex;gap:22px;overflow-x:auto;padding-block:10px;border-top:1px solid var(--line);font-weight:700;font-size:15px}
nav a{flex:none;padding-block:8px}
.wx{margin-left:auto;flex:none;display:flex;align-items:center;gap:8px;font-weight:700;white-space:nowrap}.wx svg{width:22px;height:22px;flex:none}.wx small{font-weight:500;color:var(--soft);font-size:14px}nav a:hover,nav a:focus-visible{color:var(--red)}

.fb{display:inline-flex;width:30px;height:30px;flex:none;transition:transform .15s}.fb:hover,.fb:focus-visible{transform:scale(1.12)}
nav a[aria-current=page]{color:var(--red);box-shadow:inset 0 -3px 0 var(--red)}
.kick{color:var(--red);font-weight:700;font-size:14px;margin-bottom:10px;display:block}
.meta{font-size:14px;color:var(--soft);margin-top:14px}
.tick{display:flex;gap:12px;align-items:center;background:var(--ink);color:var(--bg);padding:10px 14px;border-radius:6px;overflow:hidden;font-size:15px;margin-top:16px}
.tick b{background:var(--red);color:#fff;padding:3px 10px;border-radius:4px;flex:none}
.tick a{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
/* ads */
.adw{margin-block:18px}
.adw>small{display:block;font-size:13px;color:var(--soft);margin-bottom:4px}
.ad{display:flex;align-items:center;justify-content:space-between;gap:16px;border-radius:10px;padding:16px 20px;background:#111;color:#fff;overflow:hidden;position:relative;min-height:96px}
.ad strong{font:800 clamp(18px,2.4vw,24px)/1.15 Literata,Georgia,serif;display:block}
.ad span{font-size:15px;opacity:.85}
.ad em{font-style:normal;background:var(--red);color:#fff;font-weight:700;border-radius:8px;padding:10px 16px;flex:none;min-height:44px;display:flex;align-items:center}
.ad.box{flex-direction:column;align-items:flex-start;justify-content:space-between;min-height:250px;background:var(--red)}
.ad.box em{background:#fff;color:#111}
.ad.box strong{font-size:28px}
.ad:focus-visible{outline:3px solid var(--red);outline-offset:3px}
@media(max-width:600px){.ad{flex-direction:column;align-items:flex-start}}
/* layout */
.cols{display:grid;grid-template-columns:minmax(0,1fr) 300px;gap:clamp(20px,4vw,48px);border-top:1px solid var(--line);padding-top:28px}
.sec{font:800 26px/1.1 Literata,Georgia,serif;margin:0 0 18px;display:flex;justify-content:space-between;align-items:baseline;gap:12px}
.sec a{font:700 14px Inter,sans-serif;color:var(--red)}
aside .sticky{position:sticky;top:16px}
.most{list-style:none;padding:0;margin:0 0 24px;counter-reset:m}
.most li{counter-increment:m;display:grid;grid-template-columns:36px minmax(0,1fr);gap:8px;padding-block:12px;border-bottom:1px solid var(--line);font-weight:700}
.most li::before{content:counter(m);font:800 26px/1 Literata,serif;color:var(--red)}
@media(max-width:900px){.cols{grid-template-columns:minmax(0,1fr)}aside .sticky{position:static}}
footer{background:var(--ink);color:var(--bg);margin-top:32px}
footer .wrap{display:flex;flex-wrap:wrap;gap:16px 40px;justify-content:space-between;padding-block:32px;font-size:14px}
footer .logo{font-size:30px}
footer p{margin:6px 0 0;opacity:.75;max-width:52ch}
footer .fl{display:flex;flex-wrap:wrap;gap:20px;align-items:center;font-weight:700}
"""
FONTS='<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Literata:opsz,wght@7..72,700;7..72,800&family=Inter:wght@400;500;700&display=swap" rel="stylesheet">'
# Πολύ σύντομα άρθρα: μένουν στο site για τους αναγνώστες, αλλά όχι στη Google (AdSense «περιεχόμενο χαμηλής αξίας»)
MIN_WORDS=150
def thin(a): return len(" ".join(a["body"]).split())<MIN_WORDS
def head(title,desc,root,img=None,url=None,typ="website",extra=""):
    if img and img.startswith("/"): img="https://skgnews24.gr"+img  # τα social και η Google θέλουν πλήρη διεύθυνση
    og=f'<meta property="og:site_name" content="SKG News"><meta property="og:type" content="{typ}"><meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:locale" content="el_GR"><meta name="twitter:card" content="summary_large_image">'+(f'<meta property="og:image" content="{E(img)}"><meta name="twitter:image" content="{E(img)}">' if img else '')+(f'<meta property="og:url" content="{E(url)}"><link rel="canonical" href="{E(url)}">' if url else '')
    return f'''<!DOCTYPE html>
<html lang="el">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
{og}
{FONTS}
<link rel="stylesheet" href="/style.css?v=8">
<meta name="robots" content="max-image-preview:large">
<link rel="icon" href="/favicon.ico" sizes="any"><link rel="icon" type="image/png" sizes="48x48" href="/favicon-48.png"><link rel="icon" type="image/png" sizes="512x512" href="/icon.png"><link rel="apple-touch-icon" href="/apple-touch-icon.png">{extra}
<script async src="https://www.googletagmanager.com/gtag/js?id=G-TWN19HT6M9"></script><script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag("js",new Date());gtag("config","G-TWN19HT6M9");</script>
<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-4588144281896748" crossorigin="anonymous"></script>
</head>
<body>
'''
import sys as _xs; _xs.path.insert(0,f'{OUT}/tools')
from extra_pages import xmas_on as _xmas_on, XMAS_END as _XEND, build_xmas, build_steile
_XMN=(f'<a href="/xristougenna" class="xmn" data-until="{_XEND.isoformat()}" style="color:var(--red)">🎄 Γιορτές</a>' if _xmas_on() else '')
def header(root):
    return f'''<header class="top"><div class="wrap">
<div class="bar"><span style="display:flex;align-items:center;gap:12px"><a class="logo" href="/">SKG <b>News</b></a><a class="fb" href="https://www.facebook.com/skgnews24.gr" target="_blank" rel="noopener" aria-label="Το SKG News στο Facebook" title="Ακολουθήστε μας στο Facebook"><svg viewBox="0 0 24 24" width="30" height="30" aria-hidden="true"><circle cx="12" cy="12" r="12" fill="#1877F2"/><path d="M13.4 19.5v-6.1h2.1l.3-2.4h-2.4V9.5c0-.7.2-1.2 1.2-1.2h1.3V6.2c-.2 0-1-.1-1.9-.1-1.9 0-3.1 1.1-3.1 3.2V11H8.8v2.4h2.1v6.1z" fill="#fff"/></svg></a></span><form class="srch" action="/anazitisi" role="search"><input type="search" name="q" placeholder="Αναζήτηση άρθρων…" aria-label="Αναζήτηση άρθρων" autocomplete="off"><button type="submit" aria-label="Αναζήτηση"><svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5" fill="none" stroke="currentColor" stroke-width="2.4"/><path d="M15.5 15.5 21 21" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"/></svg></button></form><span class="date" id="today"></span></div>
<nav aria-label="Κατηγορίες"><a href="/politiki">Πολιτική</a><a href="/thessaloniki">Θεσσαλονίκη</a><a href="/athina">Αθήνα</a><a href="/eparxia">Επαρχία</a><a href="/oikonomia">Οικονομία</a><a href="/omogeneia">Ομογένεια</a><a href="/diethni">Διεθνή</a><a href="/koinonia">Κοινωνία</a><a href="/kairos">Καιρός</a>{_XMN}<a href="/psifoforia">Ψηφοφορία</a><a href="/newsletter">Newsletter</a><a href="/steile">Στείλε είδηση</a><a href="/diafimisi">Διαφήμιση</a><a href="/kairos#prognosi" class="wx" id="wx" aria-label="Πρόγνωση καιρού" style="margin-left:auto;flex:none;display:flex;align-items:center;gap:6px;font-size:14px;white-space:nowrap"></a></nav>
</div></header>
'''
import datetime as _dt
try: _CMP=json.load(open(f"{OUT}/data/campaign.json"))
except Exception: _CMP=[]
if isinstance(_CMP,dict): _CMP=[_CMP]
def _cmp_for(n):
    # Οι θέσεις κάθε σελίδας μετριούνται με τη σειρά (0,1,2,0,1,2…)· κάθε καμπάνια παίρνει όσες γράφει το "slots" της
    t=_dt.datetime.now(_dt.timezone.utc)
    for c in _CMP:
        if n%3 in c.get("slots",[0,1,2]) and _dt.datetime.fromisoformat(c["start"])<=t<=_dt.datetime.fromisoformat(c["until"]): return c
def ad(root,kind="wide"):
    return f"<!--AD:{kind}-->"  # γεμίζει στο τέλος του build από την _fill_ads
def _ad_html(n,kind):
    c=_cmp_for(n)
    if c:  # ενεργή καμπάνια: banner του πελάτη· μετά τη λήξη το script του footer το κρύβει και δείχνει το δικό μας
        a=f'href="{E(c["url"])}" target="_blank" rel="sponsored noopener"'
        if kind=="box": pic=f'<img src="{E(c["box"])}" alt="{E(c["alt"])}" width="600" height="500" loading="lazy" style="width:100%;height:auto;display:block;border-radius:10px">'
        else: pic=f'<picture><source media="(max-width:600px)" srcset="{E(c["mobile"])}"><img src="{E(c["wide"])}" alt="{E(c["alt"])}" width="1456" height="180" loading="lazy" style="width:100%;height:auto;display:block;border-radius:10px"></picture>'
        return f'<div class="adw cmp" data-until="{E(c["until"])}"><small>Διαφήμιση</small><a {a}>{pic}</a></div><div class="cmpf" hidden>{_house(kind)}</div>'
    return _house(kind)
def _fill_ads():
    import glob,itertools,re
    for f in glob.glob(f"{OUT}/*.html")+glob.glob(f"{OUT}/arthra/*.html"):
        t=open(f,encoding="utf-8").read()
        if "<!--AD:" not in t: continue
        k=itertools.count()
        open(f,"w",encoding="utf-8").write(re.sub(r"<!--AD:(\w+)-->",lambda m:_ad_html(next(k),m[1]),t))
def _house(kind):
    if kind=="box":
        return f'<div class="adw"><small>Διαφήμιση</small><a class="ad box" href="/diafimisi#forma"><div><strong>Η επιχείρησή σου εδώ</strong><span>Προβολή σε όσους διαβάζουν τα νέα της Θεσσαλονίκης.</span></div><em>Μάθε πώς</em></a></div>'
    return f'<div class="adw"><small>Διαφήμιση</small><a class="ad" href="/diafimisi#forma"><div><strong>Διαφημιστείτε στο SKG News</strong><span>Banner και θέσεις ανάμεσα στα άρθρα για τοπικές επιχειρήσεις.</span></div><em>Δείτε τις θέσεις</em></a></div>'
try: _NLEP=json.load(open(f"{OUT}/data/poll.json")).get("endpoint","")
except Exception: _NLEP=""
def footer(root):
    return f'''<section class="nl" id="eggrafi" aria-label="Newsletter"><div class="wrap"><div class="nlb"><div><h2>Οι ειδήσεις στο email σας</h2><p>Κάθε πρωί τα σημαντικότερα από τη Θεσσαλονίκη και όλη την Ελλάδα. Δωρεάν.</p></div>
<form id="nlf" novalidate><input type="email" name="email" placeholder="Το email σας" required autocomplete="email" aria-label="Email"><button type="submit">Εγγραφή</button>
<label class="nlc"><input type="checkbox" name="consent" required><span>Συμφωνώ να λαμβάνω το newsletter. Μπορώ να διαγραφώ όποτε θέλω (<a href="/aporrito">απόρρητο</a>).</span></label><p class="nlm" role="status" aria-live="polite"></p></form></div></div></section>
<style>.nl{{background:#d4231b;color:#fff;margin-top:40px}}.nlb{{display:grid;grid-template-columns:1fr 1fr;gap:20px;align-items:center;padding-block:28px}}@media(max-width:760px){{.nlb{{grid-template-columns:1fr}}}}.nl h2{{color:#fff;margin:0;font-size:clamp(22px,2.6vw,30px)}}.nl p{{margin:6px 0 0;opacity:.95}}#nlf{{display:flex;flex-wrap:wrap;gap:8px}}#nlf input[type=email]{{flex:1 1 200px;min-height:46px;border:0;border-radius:10px;padding:0 14px;font:inherit;font-size:16px}}#nlf button{{min-height:46px;border:0;border-radius:10px;padding:0 20px;background:#111;color:#fff;font:700 16px Inter,sans-serif;cursor:pointer}}.nlc{{flex-basis:100%;font-size:13px;display:flex;gap:10px;align-items:flex-start;line-height:1.4}}.nlc input{{width:20px;height:20px;flex:none;margin:0}}.nlc a{{color:#fff;text-decoration:underline}}.nlm{{flex-basis:100%;font-weight:700;margin:0}}</style>
<script>{{const f=document.getElementById('nlf');if(f){{f.onsubmit=e=>{{e.preventDefault();const m=f.querySelector('.nlm'),em=f.email.value.trim();
if(!/^[^@\\s]+@[^@\\s]+\\.[^@\\s]+$/.test(em)){{m.textContent='Γράψτε ένα έγκυρο email.';return}}if(!f.consent.checked){{m.textContent='Τσεκάρετε τη συγκατάθεση για να γραφτείτε.';return}}
m.textContent='Γίνεται εγγραφή...';fetch({json.dumps(_NLEP)}+'?action=subscribe&consent=1&email='+encodeURIComponent(em)).then(r=>r.json()).then(r=>{{m.textContent=r.ok?(r.already?'Είστε ήδη εγγεγραμμένος/η. Ευχαριστούμε!':'Έτοιμο! Θα λάβετε ένα email καλωσορίσματος.'):'Κάτι πήγε στραβά, δοκιμάστε ξανά.';if(r.ok)f.reset()}}).catch(()=>m.textContent='Κάτι πήγε στραβά, δοκιμάστε ξανά.')}}}}}}</script>
<script>document.querySelectorAll('.xmn').forEach(a=>{{if(Date.now()>=Date.parse(a.dataset.until))a.remove()}})</script><script>document.querySelectorAll('.cmp').forEach(d=>{{if(Date.now()>Date.parse(d.dataset.until)){{d.remove();const f=d.nextElementSibling;if(f&&f.classList.contains('cmpf'))f.hidden=false}}}})</script>
<footer><div class="wrap">
<div><span class="logo">SKG <b>News</b></span><p>Ειδήσεις από τη Θεσσαλονίκη και όλη την Ελλάδα. Τα άρθρα μας γράφονται από τη σύνταξη του SKG News.</p></div>
<div class="fl"><a href="/politiki">Πολιτική</a><a href="/diafimisi">Διαφημιστείτε</a><a href="/steile">Στείλε την είδησή σου</a><a href="https://www.facebook.com/skgnews24.gr" target="_blank" rel="noopener">Facebook</a><a href="/sxetika">Ποιοι είμαστε</a><a href="/aporrito">Πολιτική απορρήτου</a></div>
</div></footer>
<script>
{{try{{const n=document.querySelector('nav[aria-label="Κατηγορίες"]');if(n){{let p=location.pathname.replace(/\\.html$/,'').replace(/\\/$/,'');
if(p.startsWith('/arthra/')){{const k=document.querySelector('.art .kick');const m={{'Πολιτική':'/politiki','Θεσσαλονίκη':'/thessaloniki','Αθήνα':'/athina','Επαρχία':'/eparxia','Ομογένεια':'/omogeneia','Διεθνή':'/diethni','Κοινωνία':'/koinonia','Καιρός':'/kairos'}};p=k&&m[k.textContent.trim()]||p}}
const a=[...n.querySelectorAll('a:not(.wx)')].find(x=>x.getAttribute('href')===p);
if(a){{a.setAttribute('aria-current','page');n.scrollLeft=Math.max(0,a.offsetLeft-n.offsetLeft-16)}}}}}}catch(e){{}}}}
</script>
<script>
{{const W=document.getElementById('wx');if(W){{
const D={{0:['Αίθριος','s'],1:['Κυρίως αίθριος','s'],2:['Λίγα σύννεφα','p'],3:['Συννεφιά','c'],45:['Ομίχλη','c'],48:['Ομίχλη','c'],51:['Ψιχάλα','r'],53:['Ψιχάλα','r'],55:['Ψιχάλα','r'],61:['Βροχή','r'],63:['Βροχή','r'],65:['Δυνατή βροχή','r'],66:['Παγωμένη βροχή','r'],67:['Παγωμένη βροχή','r'],71:['Χιόνι','n'],73:['Χιόνι','n'],75:['Πυκνό χιόνι','n'],77:['Χιόνι','n'],80:['Μπόρες','r'],81:['Μπόρες','r'],82:['Ισχυρές μπόρες','r'],85:['Χιονόπτωση','n'],86:['Χιονόπτωση','n'],95:['Καταιγίδα','t'],96:['Καταιγίδα','t'],99:['Καταιγίδα','t']}};
const I={{s:'<svg width="26" height="26" viewBox="0 0 24 24" style="width:26px;height:26px;flex:none"><circle cx="12" cy="12" r="5" fill="#f5a623"/><g stroke="#f5a623" stroke-width="2" stroke-linecap="round"><path d="M12 2v2M12 20v2M2 12h2M20 12h2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></g></svg>',
p:'<svg width="26" height="26" viewBox="0 0 24 24" style="width:26px;height:26px;flex:none"><circle cx="9" cy="9" r="4" fill="#f5a623"/><path d="M7 19h10a4 4 0 0 0 0-8 5 5 0 0 0-9.6 1.5A3.3 3.3 0 0 0 7 19z" fill="#aab4c0"/></svg>',
c:'<svg width="26" height="26" viewBox="0 0 24 24" style="width:26px;height:26px;flex:none"><path d="M6 19h12a4.5 4.5 0 0 0 0-9 6 6 0 0 0-11.5 2A3.5 3.5 0 0 0 6 19z" fill="#8f9aa6"/></svg>',
r:'<svg width="26" height="26" viewBox="0 0 24 24" style="width:26px;height:26px;flex:none"><path d="M6 15h12a4.5 4.5 0 0 0 0-9 6 6 0 0 0-11.5 2A3.5 3.5 0 0 0 6 15z" fill="#8f9aa6"/><path d="M8 18l-1 3M12 18l-1 3M16 18l-1 3" stroke="#2f7de1" stroke-width="2" stroke-linecap="round"/></svg>',
n:'<svg width="26" height="26" viewBox="0 0 24 24" style="width:26px;height:26px;flex:none"><path d="M6 15h12a4.5 4.5 0 0 0 0-9 6 6 0 0 0-11.5 2A3.5 3.5 0 0 0 6 15z" fill="#8f9aa6"/><g fill="#7fb2f0"><circle cx="8" cy="19" r="1.5"/><circle cx="12" cy="21" r="1.5"/><circle cx="16" cy="19" r="1.5"/></g></svg>',
t:'<svg width="26" height="26" viewBox="0 0 24 24" style="width:26px;height:26px;flex:none"><path d="M6 14h12a4.5 4.5 0 0 0 0-9 6 6 0 0 0-11.5 2A3.5 3.5 0 0 0 6 14z" fill="#6d7783"/><path d="M13 14l-3 5h3l-2 4 5-6h-3l2-3z" fill="#f5c400"/></svg>',
m:'<svg width="26" height="26" viewBox="0 0 24 24" style="width:26px;height:26px;flex:none"><path d="M15 3a7 7 0 1 0 6 10.5A6 6 0 0 1 15 3z" fill="#f2d57e"/><path d="M5 21h10a3.6 3.6 0 0 0 0-7.2 4.8 4.8 0 0 0-9.2 1.6A2.8 2.8 0 0 0 5 21z" fill="#aab4c0"/></svg>'}};
const show=(city,t,code,day)=>{{const d=D[code]||['',"c"];const ic=(!day&&(d[1]=='s'||d[1]=='p'))?'m':d[1];const lb=(!day&&code<=1)?'Καθαρός ουρανός':d[0];W.innerHTML=I[ic]+'<span style="font-size:24px;font-weight:800;line-height:1"></span><small style="font-size:13px;font-weight:500;color:#666"></small>';W.children[1].textContent=Math.round(t)+'°C';W.children[2].textContent=(city?city+' · ':'')+lb}};
const get=(lat,lon,city)=>fetch('https://api.open-meteo.com/v1/forecast?latitude='+lat+'&longitude='+lon+'&current=temperature_2m,weather_code,is_day&timezone=auto').then(r=>r.json()).then(j=>show(city,j.current.temperature_2m,j.current.weather_code,j.current.is_day));
const FB={{la:40.64,lo:22.94,ci:'Θεσσαλονίκη'}};
let c=null;try{{c=JSON.parse(sessionStorage.getItem('skg-loc2')||'null')}}catch(e){{}}
window.SKGWX={{D,I}};
window.SKGLOC=c?Promise.resolve(c):fetch('https://api.bigdatacloud.net/data/reverse-geocode-client?localityLanguage=el').then(r=>r.json()).then(g=>{{
 const la=g.latitude,lo=g.longitude,ci=(g.locality||g.city||'').replace(/^Δήμος\\s+/,'').split(' - ')[0];if(typeof la!=='number')throw 0;
 const o={{la,lo,ci}};try{{sessionStorage.setItem('skg-loc2',JSON.stringify(o))}}catch(e){{}}return o}}).catch(()=>FB);
window.SKGLOC.then(o=>get(o.la,o.lo,o.ci)).catch(()=>get(FB.la,FB.lo,FB.ci).catch(()=>{{}}));
}}}}
</script>
<script>{{try{{document.getElementById('today').textContent=new Date().toLocaleDateString('el-GR',{{weekday:'long',day:'numeric',month:'long',year:'numeric'}})}}catch(e){{}}}}</script>
</body></html>
'''
os.makedirs(f"{OUT}/arthra",exist_ok=True)
CSS+='''
/* κάρτες με ονόματα: ολόκληρες, χωρίς κόψιμο */
img[src*="-card.jpg"]{aspect-ratio:1200/630!important}img[src*="psifoforia"][src*="-card.jpg"]{aspect-ratio:16/9!important}
.hs img[src*="-card.jpg"]{height:auto;inset:0 0 auto}
'''
CSS+=r'''
/* αναζήτηση */
.srch{display:flex;align-items:center;flex:1;max-width:340px;margin-inline:16px;border:1px solid var(--line);border-radius:999px;background:var(--bg);overflow:hidden}
.srch input{flex:1;min-width:0;border:0;background:transparent;color:var(--ink);font:inherit;font-size:16px;padding:9px 4px 9px 16px;outline:none;-webkit-appearance:none;appearance:none}
.srch button{border:0;background:transparent;color:var(--ink);padding:0 14px;min-height:40px;cursor:pointer;display:flex;align-items:center}
.srch:focus-within{border-color:var(--red);box-shadow:0 0 0 2px rgba(212,35,27,.15)}
.srch.big{max-width:none;margin:16px 0 8px}.srch.big input{font-size:18px;padding:13px 6px 13px 20px}
@media(max-width:700px){.bar{flex-wrap:wrap}.bar .srch{order:3;flex-basis:100%;max-width:none;margin:10px 0 0}}
.sinfo{color:var(--soft);margin:8px 0 14px}
.sitem{display:flex;gap:16px;padding:16px 0;border-bottom:1px solid var(--line);align-items:flex-start}
.sitem img{width:150px;height:100px;object-fit:cover;border-radius:10px;flex:none;background:var(--ad)}
.sitem small{color:var(--red);font-weight:700;font-size:13px;display:block}
.sitem b{display:block;font-family:Literata,Georgia,serif;font-size:19px;line-height:1.3;margin-top:2px}
.sitem p{margin:6px 0 0;color:var(--soft);font-size:15px;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.sitem:hover b{color:var(--red)}
@media(max-width:560px){.sitem img{width:96px;height:72px}.sitem b{font-size:17px}.sitem p{display:none}}
.smore{display:block;margin:22px auto 0;min-height:48px;padding:0 24px;border-radius:10px;border:0;background:var(--red);color:#fff;font:700 16px Inter,sans-serif;cursor:pointer}
'''
CSS+=r'''
/* Συμφωνώ / Διαφωνώ */
.rx{margin-top:32px;padding:22px;border:1px solid var(--line);border-radius:16px;text-align:center}
.rx h2{font-size:22px;margin:0 0 14px}
.rxb{display:flex;gap:12px;justify-content:center;flex-wrap:wrap}
.rxb button{display:inline-flex;align-items:center;gap:10px;min-height:54px;padding:0 24px;border-radius:999px;font:700 17px Inter,sans-serif;cursor:pointer;background:var(--bg);transition:transform .1s}
.rxb button:active{transform:scale(.96)}
.rxu{color:#15803d;border:2px solid #16a34a}.rxu:hover,.rxu[aria-pressed="true"]{background:#16a34a;color:#fff}
.rxd{color:#c81e1e;border:2px solid #dc2626}.rxd:hover,.rxd[aria-pressed="true"]{background:#dc2626;color:#fff}
.rxres{max-width:460px;margin:18px auto 0}
.rxl{display:flex;justify-content:space-between;font-weight:700;font-size:15px}.rxl .g{color:#15803d}.rxl .r{color:#c81e1e}.rxl b{font-size:20px;margin-left:4px}
.rxbar{display:flex;height:12px;border-radius:999px;overflow:hidden;background:var(--line);margin-top:8px}
.rxbu{background:#16a34a;transition:width .4s}.rxbd{background:#dc2626;transition:width .4s}
.rxt{display:block;color:var(--soft);margin-top:6px}
.rxm{color:var(--soft);margin:10px 0 0;min-height:1.2em}
@media(max-width:560px){.rx{padding:18px 12px}.rxb{flex-wrap:nowrap;gap:8px}.rxb button{flex:1;justify-content:center;padding:0 10px;font-size:16px;gap:8px}}
'''
open(f"{OUT}/style.css","w").write(CSS)

ART_CSS='''<style>
.art{max-width:760px;padding-block:28px}
.art h1{font-size:clamp(30px,4.4vw,46px)}
.art .lead{font-size:19px;color:var(--soft);margin:16px 0 0;line-height:1.5}
.art .body p{font-size:17px;line-height:1.7;margin:0 0 18px}
.src{border-top:1px solid var(--line);padding-top:14px;font-size:14px;color:var(--soft)}
.src a{color:var(--red);font-weight:700}
.art .body h2.bh{font-size:22px;margin:28px 0 10px}.spb{display:block;width:fit-content;margin-top:8px;font:700 12px/1 Inter,sans-serif;text-transform:uppercase;letter-spacing:.04em;color:var(--soft);border:1px solid var(--line);border-radius:999px;padding:5px 10px}
.spx{margin-top:22px;padding:16px;border:1px solid var(--line);border-radius:10px;background:rgba(127,127,127,.06);display:flex;flex-wrap:wrap;gap:10px}.spx p{flex-basis:100%;margin:4px 0 0;font-size:13px;color:var(--soft)}
.spl{display:inline-flex;align-items:center;min-height:44px;padding:0 18px;border-radius:999px;background:#e9b949;color:#13254a;font:800 15px Inter,sans-serif}
.relh{display:inline-block;background:var(--red);color:#fff;font:800 20px/1 Literata,serif;padding:12px 18px;border-radius:8px;margin:36px 0 0}
.more{display:grid;gap:10px;margin-top:16px}
.hero{margin:24px 0 0}.hero img{width:100%;aspect-ratio:16/9;object-fit:cover;border-radius:12px;display:block;background:var(--ad)}.hero figcaption{font-size:13px;color:var(--soft);margin-top:8px}.hero a{text-decoration:underline}
.more a{display:flex;gap:12px;align-items:center;border:1px solid var(--line);border-left:4px solid var(--red);border-radius:8px;padding:10px 12px;background:rgba(127,127,127,.06)}
.more a img,.ra img{width:96px;height:72px;flex:none;object-fit:cover;border-radius:6px;background:var(--ad)}.more a div,.ra div{min-width:0}
.ra{display:flex;gap:12px;align-items:center;margin:4px 0 22px;padding:12px;border:1px solid var(--line);border-left:4px solid var(--red);border-radius:8px;background:rgba(127,127,127,.06)}
.ra small{display:block;font:800 12px/1 Inter,system-ui,sans-serif;color:var(--red);text-transform:uppercase;letter-spacing:.04em;margin-bottom:6px}
.ra span{display:block;font:700 17px/1.35 Literata,serif}.ra:hover span,.ra:active span{color:var(--red)}
.more a small{display:block;font:700 12px/1 Inter,system-ui,sans-serif;color:var(--red);text-transform:uppercase;letter-spacing:.04em;margin-bottom:6px}
.more a span{display:block;font:700 17px/1.35 Literata,serif}
.more a:hover span,.more a:active span{color:var(--red)}
</style>'''
import re as _re, urllib.parse as _up
_RX_UP='<svg viewBox="0 0 24 24" width="26" height="26" aria-hidden="true"><path fill="currentColor" d="M1 21h4V9H1v12zm22-11c0-1.1-.9-2-2-2h-6.31l.95-4.57.03-.32c0-.41-.17-.79-.44-1.06L14.17 1 7.59 7.59C7.22 7.95 7 8.45 7 9v10c0 1.1.9 2 2 2h9c.83 0 1.54-.5 1.84-1.22l3.02-7.05c.09-.23.14-.47.14-.73v-2z"/></svg>'
_RX_DN='<svg viewBox="0 0 24 24" width="26" height="26" aria-hidden="true"><path fill="currentColor" d="M15 3H6c-.83 0-1.54.5-1.84 1.22l-3.02 7.05c-.09.23-.14.47-.14.73v2c0 1.1.9 2 2 2h6.31l-.95 4.57-.03.32c0 .41.17.79.44 1.06L9.83 23l6.59-6.59c.36-.36.58-.86.58-1.41V5c0-1.1-.9-2-2-2zm4 0v12h4V3h-4z"/></svg>'
_RX_JS=r"""<script>(function(){
const box=document.getElementById("rx");if(!box)return;const s=box.dataset.s,ep=box.dataset.ep,K="rx:"+s;
let mine=null;try{mine=localStorage.getItem(K)}catch(e){}
const u=box.querySelector(".rxu"),d=box.querySelector(".rxd"),res=box.querySelector(".rxres"),msg=box.querySelector(".rxm");
function draw(up,down){
 u.setAttribute("aria-pressed",mine==="up");d.setAttribute("aria-pressed",mine==="down");
 if(!mine){res.hidden=true;return;}
 const t=up+down,pu=t?Math.round(up*100/t):0,pd=t?100-pu:0;
 res.hidden=false;
 res.querySelector(".rxpu").textContent=pu+"%";res.querySelector(".rxpd").textContent=pd+"%";
 res.querySelector(".rxbu").style.width=pu+"%";res.querySelector(".rxbd").style.width=pd+"%";
 res.querySelector(".rxt").textContent=t===1?"1 ψήφος":t.toLocaleString("el-GR")+" ψήφοι";
}
let cur={up:0,down:0};
fetch(ep+"?action=reacts&s="+s).then(r=>r.json()).then(j=>{if(!j||!j.ok||typeof j.up!=="number")return;cur=j;box.hidden=false;draw(j.up,j.down);}).catch(()=>{});
function vote(v){
 if(mine===v)return;const prev=mine||"";
 if(v==="up")cur.up++;else cur.down++;if(prev==="up")cur.up=Math.max(0,cur.up-1);else if(prev==="down")cur.down=Math.max(0,cur.down-1);
 mine=v;try{localStorage.setItem(K,v)}catch(e){}
 draw(cur.up,cur.down);msg.textContent=prev?"Η ψήφος σας άλλαξε.":"Ευχαριστούμε για την ψήφο σας!";
 fetch(ep+"?action=react&s="+s+"&v="+v+"&prev="+prev).then(r=>r.json()).then(j=>{if(j&&j.ok){cur=j;draw(j.up,j.down);}}).catch(()=>{});
}
u.onclick=()=>vote("up");d.onclick=()=>vote("down");
})();</script>"""
def _react(a):
    return (f'<section class="rx" id="rx" data-s="{a["slug"]}" data-ep="{E(_EP)}" hidden aria-label="Συμφωνείτε με το άρθρο;">'
            '<h2>Συμφωνείτε με το άρθρο;</h2><div class="rxb">'
            f'<button type="button" class="rxu" aria-pressed="false">{_RX_UP}<span>Συμφωνώ</span></button>'
            f'<button type="button" class="rxd" aria-pressed="false">{_RX_DN}<span>Διαφωνώ</span></button></div>'
            '<div class="rxres" hidden><div class="rxl"><span class="g">Συμφωνούν <b class="rxpu">0%</b></span><span class="r">Διαφωνούν <b class="rxpd">0%</b></span></div>'
            '<div class="rxbar"><i class="rxbu"></i><i class="rxbd"></i></div><small class="rxt"></small></div>'
            '<p class="rxm" role="status" aria-live="polite"></p></section>'+_RX_JS)
def _share(a,bottom=False):
    u=f"https://skgnews24.gr/arthra/{a['slug']}"; q=__import__("urllib.parse").parse.quote
    fb=f"https://www.facebook.com/sharer/sharer.php?u={q(u,safe='')}"
    x=f"https://twitter.com/intent/tweet?url={q(u,safe='')}&text={q(a['title'],safe='')}"
    ico_fb='<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path fill="currentColor" d="M14 8V6.5c0-.7.3-1.5 1.5-1.5H17V2h-2.6C11.6 2 11 4 11 5.7V8H9v3h2v11h3V11h2.6l.4-3z"/></svg>'
    ico_x='<svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true"><path fill="currentColor" d="M18.2 2h3.4l-7.4 8.5L23 22h-6.8l-5.3-7-6.1 7H1.4l7.9-9L1 2h7l4.8 6.4L18.2 2zm-1.2 18h1.9L7 4H5z"/></svg>'
    ico_ln='<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" d="M10 14a4.5 4.5 0 0 0 6.4 0l3-3a4.5 4.5 0 0 0-6.4-6.4l-1 1M14 10a4.5 4.5 0 0 0-6.4 0l-3 3a4.5 4.5 0 0 0 6.4 6.4l1-1"/></svg>'
    lab='<span class="shl">Κοινοποίηση:</span>' if bottom else ''
    return (f'<div class="shr{" shb" if bottom else ""}">{lab}<a class="sh s-fb" href="{E(fb)}" target="_blank" rel="noopener" aria-label="Κοινοποίηση στο Facebook">{ico_fb}<span>Facebook</span></a>'
            f'<a class="sh s-x" href="{E(x)}" target="_blank" rel="noopener" aria-label="Κοινοποίηση στο X">{ico_x}<span>X</span></a>'
            f'<button type="button" class="sh s-cp" data-u="{E(u)}" aria-label="Αντιγραφή συνδέσμου">{ico_ln}<span>Αντιγραφή συνδέσμου</span></button></div>')
SHARE_CSS='''<style>.shr{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin-top:14px}.shb{margin-top:28px;padding-top:18px;border-top:1px solid var(--line)}.shl{font-weight:700;margin-right:4px}
.sh{width:auto;height:auto;flex:none;display:inline-flex;align-items:center;gap:8px;min-height:40px;padding:0 14px;border-radius:999px;font:700 14px Inter,sans-serif;border:0;cursor:pointer;color:#fff;text-decoration:none}
.sh.s-fb{background:#1877f2}.sh.s-x{background:#000;border:1px solid #444}.sh.s-cp{background:var(--bg);color:var(--ink);border:1px solid var(--line)}.sh:hover{filter:brightness(1.1)}.sh.ok{background:#16a34a;color:#fff;border-color:#16a34a}</style>
<script>document.addEventListener('click',e=>{const b=e.target.closest('.sh.s-cp');if(!b)return;const u=b.dataset.u,s=b.querySelector('span'),t=s.textContent;
const done=()=>{b.classList.add('ok');s.textContent='Αντιγράφηκε!';setTimeout(()=>{b.classList.remove('ok');s.textContent=t},2000)};
(navigator.clipboard?navigator.clipboard.writeText(u):Promise.reject()).then(done).catch(()=>{const i=document.createElement('input');i.value=u;document.body.appendChild(i);i.select();try{document.execCommand('copy');done()}catch(x){}i.remove()})});</script>'''

try: _EP=json.load(open(f"{OUT}/data/poll.json")).get("endpoint","")
except Exception: _EP=""
def _spon(a):
    sp=a.get("sponsor")
    if not sp: return ""
    return '<div class="spx">'+"".join(f'<a class="spl" href="{E(u)}" target="_blank" rel="sponsored noopener">{E(t)}</a>' for t,u in sp["links"])+f'<p>Το άρθρο είναι χορηγούμενο περιεχόμενο σε συνεργασία με το {E(sp["name"])}.</p></div>'
def _video(a):
    v=a.get("video")
    if not v: return ""
    fb=_re.search(r"facebook\.com/(?:[\w.]+/videos/(?:[^/]*/)?|reel/|watch/\?v=)(\d+)",v.get("u",""))
    if fb:
        _fu=f"https://www.facebook.com/reel/{fb.group(1)}"
        emb="https://www.facebook.com/plugins/video.php?href="+_up.quote(_fu,safe="")+"&show_text=false"
        cap=f'<figcaption>{E(v.get("cap",""))}</figcaption>'
        return f'<figure class="hero vid"><iframe src="{emb}" title="{E(v.get("cap","Βίντεο"))}" loading="lazy" allowfullscreen scrolling="no" allow="autoplay; clipboard-write; encrypted-media; picture-in-picture; web-share" style="width:100%;max-width:400px;aspect-ratio:9/16;border:0;border-radius:12px;display:block;margin:0 auto;background:#000"></iframe>{cap}</figure>'
    tw=_re.search(r"(?:x|twitter)\.com/\w+/status/(\d+)",v.get("u",""))
    if tw:
        cap=f'<figcaption>{E(v.get("cap",""))} · <a href="{E(v["u"])}" rel="noopener" target="_blank">Δείτε το στο X</a></figcaption>'
        return f'<figure class="hero vid"><iframe src="https://platform.twitter.com/embed/Tweet.html?id={tw.group(1)}&amp;lang=el&amp;dnt=true" title="{E(v.get("cap","Βίντεο"))}" allowfullscreen scrolling="no" style="width:100%;max-width:480px;height:{int(v.get("h",705))}px;border:0;display:block;margin:0 auto;background:#fff"></iframe>{cap}</figure>'
    m=_re.search(r"instagram\.com/(?:[\w.]+/)?(reel|p)/([\w-]+)",v.get("u",""))
    if not m: return ""
    emb=f"https://www.instagram.com/{m.group(1)}/{m.group(2)}/embed/"
    cap=f'<figcaption>{E(v.get("cap",""))} · <a href="https://www.instagram.com/{m.group(1)}/{m.group(2)}/" rel="noopener" target="_blank">Δείτε το στο Instagram</a></figcaption>'
    return f'<figure class="hero vid"><iframe src="{emb}" title="{E(v.get("cap","Βίντεο"))}" loading="lazy" allowfullscreen scrolling="no" style="width:100%;max-width:540px;height:760px;border:0;border-radius:12px;display:block;margin:0 auto;background:#fff"></iframe>{cap}</figure>'
for i,a in enumerate(A):
    _cand=([b for b in A if b is not a and b["cat"]==a["cat"]]+[b for b in A if b is not a and b["cat"]!=a["cat"]])[:5]
    _ra_b,others=_cand[0],_cand[1:5]
    _n=len(a["body"]); _rapos=min(_n-2,max(1,_n//2-1)); _adpos=(_n*2//3-1) if _n>=7 else -1
    def _okp(q):  # ποτέ ανάμεσα σε τίτλο ενότητας και το κείμενό του
        while q>0 and a["body"][q].startswith("## "): q-=1
        return q
    _rapos=_okp(_rapos); _adpos=_okp(_adpos) if _adpos>=0 else -1
    if _adpos==_rapos: _adpos=-1
    _rahtml=f'<a class="ra" href="/arthra/{_ra_b["slug"]}"><img src="{E(_ra_b["img"]["u"])}" alt="" loading="lazy"><div><small>Διαβάστε επίσης</small><span>{E(_ra_b["title"])}</span></div></a>' 
    _pub=a.get("pub") or a["date_iso"]+"T00:30:00+02:00"
    _ld={"@context":"https://schema.org","@type":"NewsArticle","headline":a["title"][:110],"description":a["lead"],"image":[a["img"]["u"]],"datePublished":_pub,"dateModified":_pub,"articleSection":a["cat"],"inLanguage":"el","mainEntityOfPage":f"https://skgnews24.gr/arthra/{a['slug']}","author":{"@type":"Organization","name":"Σύνταξη SKG News","url":"https://skgnews24.gr/sxetika"},"publisher":{"@type":"NewsMediaOrganization","name":"SKG News","url":"https://skgnews24.gr/","sameAs":["https://www.facebook.com/skgnews24.gr"],"logo":{"@type":"ImageObject","url":"https://skgnews24.gr/logo.png","width":600,"height":60}}}
    _extra=f'<meta property="article:published_time" content="{_pub}"><meta property="article:section" content="{E(a["cat"])}"><script type="application/ld+json">{json.dumps(_ld,ensure_ascii=False).replace("</","<\\/")}</script>'
    _mv=a.get("mvideo"); _mpos=(_mv.get("pos",len(a["body"])//2)-1) if _mv else -1
    _mhtml=(f'<figure class="hero vid"><video controls playsinline preload="metadata" poster="{E(_mv.get("poster",""))}" style="width:100%;max-width:420px;aspect-ratio:9/16;border-radius:12px;display:block;margin:0 auto;background:#000"><source src="{E(_mv["file"])}" type="video/mp4"></video><figcaption style="text-align:center">{E(_mv.get("cap",""))}</figcaption></figure>') if _mv else ""
    _gal={}
    for g in a.get("gallery",[]):  # έξτρα φωτογραφίες μέσα στο κείμενο: {"u","cap","pos"}
        _gal.setdefault(g.get("pos",1)-1,"")
        _gal[g.get("pos",1)-1]+=f'<figure class="hero"><img src="{E(g["u"])}" alt="{E(g.get("cap",""))}" loading="lazy" style="aspect-ratio:auto;max-height:820px;object-fit:contain;background:transparent"><figcaption>{E(g.get("cap",""))}</figcaption></figure>'
    for v in a.get("videos",[]):  # βίντεο από τη Διαχείριση: {"file","poster","pos","cap"}
        _gal.setdefault(v.get("pos",1)-1,"")
        _gal[v.get("pos",1)-1]+=f'<figure class="hero vid"><video controls playsinline preload="metadata"{(" poster=\""+E(v["poster"])+"\"") if v.get("poster") else ""} style="width:100%;max-height:820px;border-radius:12px;display:block;margin:0 auto;background:#000"><source src="{E(v["file"])}" type="video/mp4"></video>{("<figcaption>"+E(v["cap"])+"</figcaption>") if v.get("cap") else ""}</figure>'
    body="".join((f"<h2 class=\"bh\">{E(p[3:])}</h2>" if p.startswith("## ") else f"<p>{E(p)}</p>")+(ad("../") if j==0 or j==_adpos else "")+(_rahtml if j==_rapos else "")+(_mhtml if j==_mpos else "")+_gal.get(j,"") for j,p in enumerate(a["body"]))
    src=" · ".join(f'<a href="{E(u)}" rel="noopener">{E(n)}</a>' for n,u in a["src"])
    page=head(a["title"],a["lead"],"../",img=a["img"]["u"],url=f"https://skgnews24.gr/arthra/{a['slug']}",typ="article",extra=_extra).replace('<meta name="robots" content="max-image-preview:large">','<meta name="robots" content="noindex,follow">' if thin(a) else '<meta name="robots" content="max-image-preview:large">')+header("../")+'<div class="wrap">'+ad("../")+'</div>'+ART_CSS+SHARE_CSS+f'''
<main class="wrap"><div class="cols" style="border:0;padding-top:0">
<article class="art"><span class="kick">{E(a["cat"])}</span>{('<span class="spb">Χορηγούμενο · σε συνεργασία με '+E(a["sponsor"]["name"])+'</span>') if a.get("sponsor") else ""}<h1>{E(a["title"])}</h1><p class="lead">{E(a["lead"])}</p><div class="meta">SKG News · {E(a["date"])}</div>{_share(a)}
{_video(a)}<figure class="hero"{" style=display:none" if a["img"].get("hide") else ""}><img src="{E(a["img"]["u"])}" alt="{E(a["img"]["cap"])}"><figcaption>{E(a["img"]["cap"])}{"" if a["img"]["cap"].startswith("Γραφικό SKG") and a["img"]["au"]=="SKG News" else " · Φωτ.: "}{"" if a["img"]["cap"].startswith("Γραφικό SKG") and a["img"]["au"]=="SKG News" else (f'<a href="{E(a["img"]["src"])}" rel="noopener">{E(a["img"]["au"])} / Wikimedia Commons</a> ({E(a["img"]["lic"])})' if a["img"].get("src") else E(a["img"]["au"]))}</figcaption></figure>
<div class="body" style="margin-top:24px">{body}</div>{_react(a)}{_spon(a)}{_share(a,True)}
<h2 class="relh">Σχετικά άρθρα</h2><div class="more">{"".join(f'<a href="/arthra/{b["slug"]}"><img src="{E(b["img"]["u"])}" alt="" loading="lazy"><div><small>{E(b["cat"])} · {E(b["date"])}</small><span>{E(b["title"])}</span></div></a>' for b in others)}</div>
</article>
<aside><div class="sticky">{ad("../","box")}</div></aside>
</div></main>
<script>try{{fetch(__EP__+"?action=hit&s={a['slug']}",{{mode:"no-cors",keepalive:true}})}}catch(e){{}}</script>
'''.replace("__EP__",json.dumps(_EP))+footer("../")
    open(f"{OUT}/arthra/{a['slug']}.html","w").write(page)

# ---- index
import sys as _sys; _sys.path.insert(0,f'{OUT}/tools')
from poll_page import poll_body
POLL=poll_body(OUT,embed=True)
import datetime
_today=datetime.date.today().isoformat()
try: _cal=[c for c in json.load(open(f"{OUT}/data/calendar.json")) if c["date"]>=_today]
except Exception: _cal=[]
CAL=('<div class="cal" aria-label="Επόμενες ημερομηνίες" style="margin-bottom:18px">'+"".join(f'<div><b>{E(c["label"])}</b><span>{E(c["day"])}<small>{E(c["text"])}</small></span></div>' for c in _cal)+'</div>') if _cal else ''
L=A[0]
_AU={a["img"]["u"]:a["img"].get("au","") for a in A if a["img"].get("src")}
def _thc(u): return f'<small class="thc">Φωτ.: {E(_AU[u])}</small>' if _AU.get(u) else ""
feed=[{"t":a["title"],"k":a["cat"],"d":a["lead"],"u":f"/arthra/{a['slug']}","im":a["img"]["u"],"id":""} for a in A[1:16]]
_seen=set()
for f in feed:
    c=CATID.get(f["k"],"")
    if c and c not in _seen and c!="politiki": f["id"]=c; _seen.add(c)
def item(f,i):
    idattr=f' id="{f["id"]}"' if f.get("id") else ""
    if "v" in f:
        return f'<article class="story"{idattr}><img src="img/clip{f["v"]}.jpg" alt="" class="vthumb" tabindex="0" data-v="{f["v"]}"><div><span class="kick">{E(f["k"])}</span><h2>{E(f["t"])}</h2><p>{E(f["d"])}</p><button type="button" data-v="{f["v"]}">▶ Δες το βίντεο</button></div></article>'
    return f'<article class="story text"{idattr}><a href="{f["u"]}" class="th"><img src="{E(f["im"])}" alt="" loading="lazy">{_thc(f.get("im",""))}</a><div><span class="kick">{E(f["k"])}</span><h2><a href="{f["u"]}">{E(f["t"])}</a></h2><p>{E(f["d"])}</p><a class="rm" href="{f["u"]}">Διαβάστε περισσότερα →</a></div></article>'
feedhtml="".join(item(f,i)+(ad("") if i in (1,3) else "") for i,f in enumerate(feed))
from home import build_home
idx=build_home(A,E,head,header,footer,ad,POLL,CAL,CATID)
open(f"{OUT}/index.html","w").write(idx)

# ---- category pages
FCM,FCS=open(f"{OUT}/tools/forecast.html").read().split("<!--FCSCRIPT-->")
for cname,cid in CATID.items():
    arts=[a for a in A if a["cat"]==cname]
    lst="".join(item({"t":a["title"],"k":a["date"],"d":a["lead"],"u":f"/arthra/{a['slug']}","im":a["img"]["u"]},i)+(ad("") if i in (1,4) else "") for i,a in enumerate(arts)) or '<p style="padding-block:24px;color:var(--soft)">Σύντομα νέα άρθρα σε αυτή την κατηγορία.</p>'
    pg=head(f"{cname} | SKG News",f"Όλες οι ειδήσεις για {cname} από το SKG News.","",url=f"https://skgnews24.gr/{cid}")+header("")+f'''<div class="wrap">{ad("")}</div>
<style>.story{{display:grid;gap:18px;padding-block:20px;border-bottom:1px solid var(--line)}}.story.text{{grid-template-columns:200px minmax(0,1fr)}}.story .th{{text-decoration:none}}.story .thc{{display:block;font-size:12px;line-height:1.3;margin-top:4px;color:var(--soft);overflow-wrap:anywhere}}.story .th img{{width:100%;aspect-ratio:4/3;object-fit:cover;border-radius:10px;display:block;background:var(--ad)}}@media(max-width:560px){{.story.text{{grid-template-columns:minmax(0,1fr)}}}}.story h2{{font-size:clamp(22px,2.6vw,28px)}}.story h2 a:hover{{color:var(--red)}}.story p{{margin:10px 0 0;color:var(--soft)}}.rm{{display:inline-block;margin-top:10px;font-weight:700;color:var(--red)}}.ch{{padding-block:28px 8px}}.ch h1{{font-size:clamp(34px,5vw,54px)}}.ch p{{color:var(--soft);margin:8px 0 0}}</style>
<main class="wrap"><div class="ch"><h1>{E(cname)}</h1><p>{len(arts)} {"άρθρο" if len(arts)==1 else "άρθρα"}</p></div>{FCM if cid=="kairos" else ""}
<div class="cols"><div>{lst}</div><aside><div class="sticky">{ad("","box")}<h2 class="sec">Δημοφιλή</h2><ol class="most">{"".join(f'<li><a href="/arthra/{b["slug"]}">{E(b["title"])}</a></li>' for b in A[:4])}</ol></div></aside></div></main>
'''+footer("")+(FCS if cid=="kairos" else "")
    open(f"{OUT}/{cid}.html","w").write(pg)

# ---- poll page
import sys; sys.path.insert(0,f'{OUT}/tools')
from poll_page import build_poll
build_poll(OUT,head,header,footer)
_XON=build_xmas(OUT,head,header,footer,E)
build_steile(OUT,head,header,footer,E)

# ---- advertising page
adp=head("Διαφήμιση | SKG News","Διαφημιστείτε στο SKG News: banner, θέσεις στα άρθρα και χορηγούμενα βίντεο.","")+header("")+'''<style>
.hero{padding-block:36px}.hero h1{font-size:clamp(32px,4.6vw,50px);max-width:18ch}.hero p{font-size:18px;color:var(--soft);max-width:60ch}
.pk{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,260px),1fr));gap:18px;margin-block:20px 36px}
.pk div{border:1px solid var(--line);border-radius:14px;padding:22px}.pk h3{font-size:24px;margin-bottom:8px}.pk p{color:var(--soft);margin:0}
.pk b{display:block;color:var(--red);font-size:14px;margin-bottom:8px}
.cf{border-top:3px solid var(--ink);padding-top:24px;max-width:820px}
.cf form{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr));gap:16px}
.cf label{display:grid;gap:6px;font-weight:700;font-size:15px}.cf .full{grid-column:1/-1}
.cf input,.cf select,.cf textarea{font:16px Inter,sans-serif;padding:12px;border:1px solid var(--line);border-radius:8px;background:var(--bg);color:var(--ink);min-height:44px;width:100%}
.cf input:focus-visible,.cf select:focus-visible,.cf textarea:focus-visible{outline:3px solid var(--red);outline-offset:1px}
.cf button{grid-column:1/-1;justify-self:start;font:700 16px Inter,sans-serif;background:var(--red);color:#fff;border:0;border-radius:8px;min-height:48px;padding:0 28px;cursor:pointer}
</style><main class="wrap"><section class="hero"><span class="kick">Διαφήμιση</span><h1>Η επιχείρησή σου μπροστά στους αναγνώστες της Θεσσαλονίκης</h1><p>Το SKG News δημοσιεύει καθημερινά ειδήσεις για τη Θεσσαλονίκη και την Ελλάδα. Διάλεξε τη θέση που ταιριάζει στην επιχείρησή σου.</p></section>
<div class="pk">
<div><b>Σε κάθε σελίδα</b><h3>Banner κορυφής</h3><p>Η πρώτη διαφήμιση που βλέπει ο αναγνώστης, σε υπολογιστή και κινητό.</p></div>
<div><b>Δίπλα στις ειδήσεις</b><h3>Πλαϊνό κουτί</h3><p>Μένει ορατό όσο ο αναγνώστης κατεβαίνει στη σελίδα.</p></div>
<div><b>Μέσα στη ροή</b><h3>Ανάμεσα στα άρθρα</h3><p>Εμφανίζεται ανάμεσα στις ειδήσεις και μέσα στα άρθρα.</p></div>
<div><b>Κάθετο βίντεο</b><h3>Χορηγούμενο βίντεο</h3><p>Βίντεο για την επιχείρησή σου στην ενότητα Βίντεο, έτοιμο και για Reels/TikTok.</p></div>
</div>
<section class="cf" id="forma"><h2 class="sec">Ζητήστε προσφορά</h2><p class="meta" style="margin:0 0 18px">Συμπληρώστε τη φόρμα και θα επικοινωνήσουμε μαζί σας για τιμές και διαθεσιμότητα.</p>
<form action="https://formsubmit.co/vathiotistheo@gmail.com" method="POST">
<input type="hidden" name="_subject" value="Νέο αίτημα διαφήμισης – SKG News">
<input type="hidden" name="_template" value="table">
<input type="hidden" name="_next" value="https://skgnews24.gr/efxaristoume">
<input type="text" name="_honey" style="display:none" tabindex="-1" autocomplete="off">
<label for="f-name">Ονοματεπώνυμο<input id="f-name" name="Ονοματεπώνυμο" required autocomplete="name"></label>
<label for="f-biz">Επιχείρηση<input id="f-biz" name="Επιχείρηση" required autocomplete="organization"></label>
<label for="f-tel">Τηλέφωνο<input id="f-tel" name="Τηλέφωνο" type="tel" required autocomplete="tel"></label>
<label for="f-mail">Email<input id="f-mail" name="email" type="email" required autocomplete="email"></label>
<label for="f-pos" class="full">Θέση που σας ενδιαφέρει<select id="f-pos" name="Θέση"><option>Banner κορυφής</option><option>Πλαϊνό κουτί</option><option>Ανάμεσα στα άρθρα</option><option>Χορηγούμενο βίντεο</option><option>Δεν είμαι σίγουρος/η – θέλω πρόταση</option></select></label>
<label for="f-msg" class="full">Μήνυμα<textarea id="f-msg" name="Μήνυμα" rows="4" placeholder="Πείτε μας λίγα λόγια για την επιχείρησή σας"></textarea></label>
<button type="submit">Αποστολή</button>
</form></section>
</main>'''+footer("")
open(f"{OUT}/diafimisi.html","w").write(adp)

ty=head("Ευχαριστούμε | SKG News","Το αίτημά σας στάλθηκε.","")+header("")+'<main class="wrap" style="padding-block:48px;max-width:760px"><span class="kick">Διαφήμιση</span><h1 style="font-size:clamp(30px,4vw,44px)">Ευχαριστούμε! Λάβαμε το αίτημά σας.</h1><p style="font-size:18px;color:var(--soft)">Θα επικοινωνήσουμε μαζί σας σύντομα για τιμές και διαθεσιμότητα.</p><a href="/" style="display:inline-flex;margin-top:12px;background:var(--red);color:#fff;font-weight:700;border-radius:8px;padding:0 20px;min-height:44px;align-items:center">Πίσω στις ειδήσεις</a></main>'+footer("")
open(f"{OUT}/efxaristoume.html","w").write(ty)
pp=head("Πολιτική απορρήτου | SKG News","Πολιτική απορρήτου και cookies του SKG News.","")+header("")+'''<style>.pp{max-width:760px;padding-block:32px}.pp h1{font-size:clamp(30px,4vw,44px);margin-bottom:18px}.pp h2{font-size:22px;margin:24px 0 8px}.pp p{font-size:17px;line-height:1.7}</style>
<main class="wrap pp"><h1>Πολιτική απορρήτου</h1>
<p>Το SKG News σέβεται την ιδιωτικότητα των επισκεπτών του. Η σελίδα αυτή εξηγεί ποια στοιχεία μπορεί να συλλέγονται όταν επισκέπτεστε το skgnews24.gr.</p>
<h2>Στοιχεία που συλλέγουμε</h2><p>Δεν απαιτείται εγγραφή για να διαβάσετε το site. Προσωπικά στοιχεία συλλέγουμε μόνο όταν τα δίνετε εσείς (newsletter, φόρμα επικοινωνίας, ψηφοφορία). Ο πάροχος φιλοξενίας μπορεί να καταγράφει τεχνικά στοιχεία πρόσβασης (π.χ. διεύθυνση IP, τύπο συσκευής) για λόγους ασφάλειας και λειτουργίας.</p>
<h2>Cookies και διαφημίσεις</h2><p>Στο μέλλον το site μπορεί να προβάλλει διαφημίσεις μέσω τρίτων, όπως το Google AdSense. Οι πάροχοι αυτοί, συμπεριλαμβανομένης της Google, μπορεί να χρησιμοποιούν cookies για να προβάλλουν διαφημίσεις με βάση προηγούμενες επισκέψεις σας σε αυτό ή άλλα sites. Μπορείτε να απενεργοποιήσετε τις εξατομικευμένες διαφημίσεις από τις Ρυθμίσεις διαφημίσεων της Google.</p>
<h2>Φόρμα επικοινωνίας</h2><p>Όταν συμπληρώνετε τη φόρμα στη σελίδα «Διαφήμιση», τα στοιχεία που δίνετε (όνομα, επιχείρηση, τηλέφωνο, email, μήνυμα) αποστέλλονται μέσω της υπηρεσίας FormSubmit στη σύνταξη, μόνο για να απαντήσουμε στο αίτημά σας.</p><h2>Ειδήσεις από αναγνώστες</h2><p>Όταν μας στέλνετε είδηση από τη σελίδα «Στείλε την είδησή σου», τα στοιχεία σας (όνομα αν το δώσετε, email ή τηλέφωνο, περιοχή, περιγραφή και φωτογραφία) αποστέλλονται μέσω της υπηρεσίας FormSubmit στη σύνταξη. Τα χρησιμοποιούμε μόνο για να ελέγξουμε την είδηση και να επικοινωνήσουμε μαζί σας· δεν δημοσιεύουμε τα στοιχεία επικοινωνίας σας.</p><h2>Ψηφοφορία αναγνωστών</h2><p>Στην ψηφοφορία ζητάμε το email σας μόνο για να μετρήσει μία ψήφος ανά άτομο. Μαζί με την ψήφο αποθηκεύουμε μόνο έναν κρυπτογραφημένο κωδικό (hash) του email, όχι το ίδιο το email. Το email αποθηκεύεται χωριστά, χωρίς την ψήφο, μόνο αν επιλέξετε να λαμβάνετε τα νέα μας. Τα στοιχεία αποθηκεύονται σε υπηρεσίες της Google. Για διαγραφή ή ερωτήσεις επικοινωνήστε μαζί μας μέσω της φόρμας στη σελίδα «Διαφήμιση».</p><h2>Καιρός</h2><p>Για να δείχνουμε τον καιρό της περιοχής σας, η σελίδα ζητά από την υπηρεσία BigDataCloud μια κατά προσέγγιση τοποθεσία (πόλη) με βάση τη διεύθυνση IP σας και από την υπηρεσία Open-Meteo την πρόγνωση για αυτή. Δεν αποθηκεύουμε την τοποθεσία σας.</p><h2>Σύνδεσμοι προς άλλα sites</h2><p>Τα άρθρα μας περιέχουν συνδέσμους προς τις πηγές τους. Δεν ευθυνόμαστε για την πολιτική απορρήτου των sites αυτών.</p>
<h2>Newsletter</h2><p>Αν γραφτείτε στο newsletter, αποθηκεύουμε το email σας σε λίστα συνδρομητών (Google Sheet της σύνταξης), μόνο για να σας στέλνουμε τις ειδήσεις της ημέρας. Η εγγραφή γίνεται μόνο με τη ρητή συγκατάθεσή σας. Κάθε email περιέχει σύνδεσμο διαγραφής: με ένα κλικ σταματάτε να λαμβάνετε email. Δεν μοιραζόμαστε τη λίστα με τρίτους.</p>
<h2>Αλλαγές</h2><p>Η πολιτική αυτή μπορεί να ενημερώνεται. Τελευταία ενημέρωση: Δεκέμβριος 2026.</p>
</main>'''+footer("")
open(f"{OUT}/aporrito.html","w").write(pp)
print("built",len(A),"articles")

# ---- sitemap & robots (για Google)
_urls=["https://skgnews24.gr/"]+[f"https://skgnews24.gr/{c}" for c in CATID.values()]+["https://skgnews24.gr/psifoforia","https://skgnews24.gr/newsletter","https://skgnews24.gr/diafimisi","https://skgnews24.gr/sxetika","https://skgnews24.gr/steile"]+(["https://skgnews24.gr/xristougenna"] if _XON else [])
_sm='<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
_sm+="".join(f"<url><loc>{u}</loc><changefreq>hourly</changefreq></url>\n" for u in _urls)
_sm+="".join(f"<url><loc>https://skgnews24.gr/arthra/{a['slug']}</loc><lastmod>{a['date_iso']}</lastmod></url>\n" for a in A if not thin(a))
_sm+="</urlset>\n"
open(f"{OUT}/sitemap.xml","w").write(_sm)
import datetime as _dt
_cut=(_dt.date.today()-_dt.timedelta(days=2)).isoformat()
_ns='<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:news="http://www.google.com/schemas/sitemap-news/0.9">\n'
_ns+="".join(f'<url><loc>https://skgnews24.gr/arthra/{a["slug"]}</loc><news:news><news:publication><news:name>SKG News</news:name><news:language>el</news:language></news:publication><news:publication_date>{a.get("pub") or a["date_iso"]+"T00:30:00+02:00"}</news:publication_date><news:title>{E(a["title"])}</news:title></news:news></url>\n' for a in A if a["date_iso"]>=_cut and not thin(a))
_ns+="</urlset>\n"
open(f"{OUT}/news-sitemap.xml","w").write(_ns)
_ab=head("Ποιοι είμαστε | SKG News","Το SKG News είναι ειδησεογραφικό site από τη Θεσσαλονίκη για όλη την Ελλάδα.","",url="https://skgnews24.gr/sxetika")+header("")+'''<main class="wrap" style="max-width:760px;padding-block:32px"><h1 style="font-size:clamp(32px,5vw,48px)">Ποιοι είμαστε</h1>
<p style="font-size:18px">Το <b>SKG News</b> είναι ειδησεογραφικό site με έδρα τη Θεσσαλονίκη. Καλύπτουμε την επικαιρότητα της Θεσσαλονίκης, της Αθήνας, της επαρχίας, της ομογένειας και τα διεθνή θέματα, καθώς και τον καιρό.</p>
<h2>Η σύνταξη</h2><p>Τα άρθρα γράφονται από τη σύνταξη του SKG News. Διασταυρώνουμε τις πληροφορίες με επίσημες ανακοινώσεις και αξιόπιστα μέσα ενημέρωσης και τις αποδίδουμε με δικά μας λόγια. Οι φωτογραφίες προέρχονται από ελεύθερες πηγές (Wikimedia Commons) και αναφέρεται πάντα ο δημιουργός τους.</p>
<h2>Διορθώσεις</h2><p>Αν εντοπίσετε λάθος σε κάποιο άρθρο, γράψτε μας μέσω της φόρμας και θα το διορθώσουμε το συντομότερο.</p>
<h2>Επικοινωνία</h2><p>Για επικοινωνία, διορθώσεις ή διαφήμιση χρησιμοποιήστε τη <a href="/diafimisi#forma" style="color:var(--red);font-weight:700">φόρμα επικοινωνίας</a>.</p></main>'''+footer("")
open(f"{OUT}/sxetika.html","w").write(_ab)
# ---- Σελίδα Newsletter ----
_nlitems="".join(f'<li><a href="/arthra/{a["slug"]}"><small>{E(a["cat"])}</small>{E(a.get("card_title") or a["title"])}</a></li>' for a in A[:5])
_nl=head("Newsletter | SKG News","Οι σημαντικότερες ειδήσεις από τη Θεσσαλονίκη και όλη την Ελλάδα κάθε πρωί στο email σας. Δωρεάν.","",url="https://skgnews24.gr/newsletter")+header("")+f'''<main class="wrap" style="max-width:760px;padding-block:32px">
<span class="kick">Newsletter</span><h1 style="font-size:clamp(32px,5vw,48px)">Οι ειδήσεις της ημέρας, κάθε πρωί στο email σας</h1>
<p style="font-size:19px;color:var(--soft);margin-top:14px">Κάθε μέρα στις 8:00 σας στέλνουμε ένα σύντομο email με τα σημαντικότερα άρθρα του SKG News από τη Θεσσαλονίκη και όλη την Ελλάδα. Δωρεάν, χωρίς spam.</p>
<ul class="nlwhy"><li><b>Μία φορά τη μέρα</b><span>Ένα email το πρωί, τίποτα παραπάνω.</span></li><li><b>Τα σημαντικά μόνο</b><span>Έως 10 ειδήσεις του τελευταίου 24ώρου.</span></li><li><b>Διαγραφή με ένα κλικ</b><span>Σε κάθε email υπάρχει σύνδεσμος διαγραφής.</span></li></ul>
<a class="nlgo" href="#eggrafi">Γραφτείτε τώρα ↓</a>
<h2 style="margin-top:40px">Τι θα λάβετε, π.χ. σήμερα</h2><ol class="nlprev">{_nlitems}</ol></main>
<style>.nlwhy{{list-style:none;padding:0;margin:28px 0 0;display:grid;grid-template-columns:repeat(3,1fr);gap:12px}}@media(max-width:640px){{.nlwhy{{grid-template-columns:1fr}}}}.nlwhy li{{border:1px solid var(--line);border-radius:12px;padding:16px}}.nlwhy b{{display:block;font-size:17px}}.nlwhy span{{color:var(--soft);font-size:15px}}
.nlgo{{display:inline-flex;align-items:center;min-height:52px;padding:0 24px;margin-top:24px;border-radius:12px;background:var(--red);color:#fff;font-weight:700;font-size:17px}}
.nlprev{{padding-left:22px;margin-top:14px}}.nlprev li{{padding:10px 0;border-bottom:1px solid var(--line)}}.nlprev a{{font-weight:700;font-family:Literata,Georgia,serif;font-size:18px;line-height:1.3}}.nlprev small{{display:block;color:var(--red);font:700 13px Inter,sans-serif}}</style>'''+footer("")
open(f"{OUT}/newsletter.html","w").write(_nl)

# ---- Αναζήτηση: ελαφρύ ευρετήριο + σελίδα /anazitisi ----
def _sthumb(u):
    return u.replace("/1280px-","/330px-") if "/1280px-" in u else u
_SI=[[a["slug"],a.get("card_title") or a["title"],a["cat"],a.get("date",""),a["lead"][:260],_sthumb(a["img"]["u"])] for a in A]
json.dump(_SI,open(f"{OUT}/data/search.json","w"),ensure_ascii=False,separators=(",",":"))
_SICON='<svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><circle cx="10.5" cy="10.5" r="6.5" fill="none" stroke="currentColor" stroke-width="2.4"/><path d="M15.5 15.5 21 21" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"/></svg>'
_SJS=r"""<script>
(function(){
const N=s=>(s||"").toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g,"").replace(/ς/g,"σ");
const H=s=>String(s).replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
const q=new URLSearchParams(location.search).get("q")||"",inp=document.getElementById("sq"),info=document.getElementById("sinfo"),out=document.getElementById("sout"),more=document.getElementById("smore");
inp.value=q;document.querySelectorAll("header .srch input").forEach(i=>i.value=q);
if(!q.trim()){info.textContent="Γράψτε μία ή περισσότερες λέξεις για να βρείτε άρθρα.";inp.focus();return;}
const W=N(q).split(/[\s,.;:!?«»"'()-]+/).filter(w=>w.length>0).map(w=>w.length>4?w.replace(/(εων|ων|ου|οι|ες|ασ|ησ|οσ|εισ|α|ε|η|ι|ο|υ|ω|σ)$/,""):w);
info.textContent="Αναζήτηση…";
fetch("/data/search.json?v="+Math.floor(Date.now()/600000)).then(r=>r.json()).then(D=>{
 const R=[];D.forEach((d,i)=>{const t=N(d[1]),c=N(d[2]),l=N(d[4]);let sc=0;for(const w of W){if(t.includes(w))sc+=3;else if(c.includes(w))sc+=2;else if(l.includes(w))sc+=1;else return;}R.push([sc,i,d]);});
 R.sort((a,b)=>b[0]-a[0]||a[1]-b[1]);
 document.title=q+" – Αναζήτηση | SKG News";
 if(!R.length){info.innerHTML="Δεν βρέθηκαν άρθρα για «"+H(q)+"». Δοκιμάστε λιγότερες ή διαφορετικές λέξεις.";return;}
 info.innerHTML="<b>"+R.length+"</b> "+(R.length==1?"άρθρο":"άρθρα")+" για «"+H(q)+"»";
 let n=0;const show=()=>{out.insertAdjacentHTML("beforeend",R.slice(n,n+20).map(([s,i,d])=>'<a class="sitem" href="/arthra/'+d[0]+'"><img src="'+H(d[5])+'" alt="" loading="lazy" width="150" height="100" onerror="if(this.src.includes(\'/330px-\'))this.src=this.src.replace(\'/330px-\',\'/1280px-\')"><div><small>'+H(d[2])+" · "+H(d[3])+"</small><b>"+H(d[1])+"</b><p>"+H(d[4])+"</p></div></a>").join(""));n+=20;more.hidden=n>=R.length;};
 more.onclick=show;show();
}).catch(()=>{info.textContent="Η αναζήτηση δεν είναι διαθέσιμη αυτή τη στιγμή. Δοκιμάστε ξανά σε λίγο.";});
})();
</script>"""
_sp=(head("Αναζήτηση | SKG News","Αναζητήστε άρθρα του SKG News με λέξεις-κλειδιά.","",url="https://skgnews24.gr/anazitisi")+header("")
 +'<main class="wrap sres" style="max-width:860px;padding-block:28px"><h1 style="font-size:clamp(28px,4.5vw,40px)">Αναζήτηση</h1>'
 +'<form class="srch big" action="/anazitisi" role="search"><input type="search" name="q" id="sq" placeholder="Γράψτε λέξεις, π.χ. Θεσσαλονίκη μετρό" aria-label="Αναζήτηση άρθρων" autocomplete="off"><button type="submit" aria-label="Αναζήτηση">'+_SICON+'</button></form>'
 +'<p id="sinfo" class="sinfo" role="status" aria-live="polite"></p><div id="sout"></div><button id="smore" class="smore" hidden>Περισσότερα αποτελέσματα</button></main>'
 +_SJS+footer(""))
open(f"{OUT}/anazitisi.html","w").write(_sp)
open(f"{OUT}/robots.txt","w").write("User-agent: *\nAllow: /\nDisallow: /kodikas\nDisallow: /tools/\nDisallow: /admin/\n\nSitemap: https://skgnews24.gr/sitemap.xml\nSitemap: https://skgnews24.gr/news-sitemap.xml\n")
_fill_ads()
