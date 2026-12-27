"""Αρχική σελίδα SKG News: κεντρικό θέμα, ροή/δημοφιλή, επικαιρότητα, ενότητες ανά κατηγορία."""

CSS = """<style>
.hz{display:grid;grid-template-columns:minmax(0,2fr) minmax(0,1fr);gap:18px;margin-block:20px 28px}
.hm{position:relative;display:flex;flex-direction:column;border-radius:16px;overflow:hidden;background:#111;color:#fff}
.hm img{display:block;width:100%;aspect-ratio:16/9;height:auto;object-fit:cover;object-position:center 25%}
.hm .bx{position:relative;margin:-36px clamp(14px,3vw,28px) clamp(14px,3vw,28px);background:linear-gradient(135deg,#d4231b,#9b1610);padding:clamp(16px,2.4vw,26px);border-radius:12px;box-shadow:0 10px 30px rgba(0,0,0,.35)}
.hm .bx span{font-size:13px;font-weight:800;letter-spacing:.06em;text-transform:uppercase;opacity:.9}
.hm .bx h1{font-size:clamp(24px,3vw,38px);margin:6px 0 0;color:#fff}
.hm .bx p{margin:10px 0 0;font-size:15px;opacity:.92;max-width:62ch}
.hm small{position:absolute;right:10px;top:8px;font-size:11px;opacity:.75;background:rgba(0,0,0,.4);padding:2px 6px;border-radius:4px}
.hs{display:grid;gap:18px;grid-template-rows:1fr 1fr}
.hs a{position:relative;border-radius:16px;overflow:hidden;display:block;min-height:210px;background:#111;color:#fff}
.hs img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.hs div{position:absolute;inset:auto 0 0 0;padding:16px;background:linear-gradient(transparent,rgba(0,0,0,.88) 50%)}
.hs span{background:var(--red);font-size:12px;font-weight:800;padding:2px 8px;border-radius:4px;text-transform:uppercase;letter-spacing:.04em}
.hs h2{font-size:clamp(18px,1.6vw,22px);margin:8px 0 0;color:#fff}
.hm:hover h1,.hs a:hover h2{text-decoration:underline;text-decoration-thickness:2px;text-underline-offset:4px}
@media(max-width:860px){.hz{grid-template-columns:minmax(0,1fr)}.hs{grid-template-columns:1fr 1fr;grid-template-rows:auto}}
@media(max-width:560px){.hs{grid-template-columns:minmax(0,1fr)}.hm .bx{margin-inline:12px}.hm .bx p{display:none}}
.band{display:grid;grid-template-columns:320px minmax(0,1fr);gap:clamp(20px,3vw,36px);border-top:1px solid var(--line);padding-top:24px;margin-bottom:28px}
@media(max-width:860px){.band{grid-template-columns:minmax(0,1fr)}}
.tabs{display:flex;gap:6px;margin-bottom:6px}
.tabs button{font:700 14px Inter,sans-serif;border:1px solid var(--line);background:var(--bg);color:var(--soft);border-radius:999px;padding:0 16px;min-height:40px;cursor:pointer;display:flex;align-items:center;gap:8px}
.tabs button[aria-selected=true]{color:var(--ink);border-color:var(--ink)}
.tabs button::before{content:"";width:8px;height:8px;border-radius:50%;background:var(--line)}
.tabs button[aria-selected=true]::before{background:var(--red)}
.rl{list-style:none;margin:0;padding:0;max-height:620px;overflow:auto}
.rl li{border-bottom:1px solid var(--line);padding-block:12px}
.rl time,.cd time{display:block;color:var(--red);font-size:12px;font-weight:700;margin-bottom:4px}
.rl a{font-weight:600;line-height:1.4;font-size:15px;display:grid;grid-template-columns:minmax(0,1fr) 96px;gap:12px;align-items:start}.rl a:hover{color:var(--red)}
.rl img{width:96px;height:72px;object-fit:cover;border-radius:8px;background:var(--line)}
.rl b{color:var(--red);font:800 22px/1 Literata,serif;float:left;margin:2px 10px 0 0}
.sh{display:flex;align-items:center;justify-content:space-between;gap:12px;margin:0 0 14px}
.sh h2{font-size:clamp(22px,2.4vw,28px);margin:0;display:flex;align-items:center;gap:10px}
.sh h2::before{content:"";width:12px;height:12px;border-radius:50%;background:var(--red)}
.sh a{font-weight:700;color:var(--red);font-size:14px;white-space:nowrap}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,220px),1fr));gap:20px}
.cd a{display:block}
.cd img{width:100%;aspect-ratio:16/10;object-fit:cover;border-radius:12px;display:block;background:var(--ad);margin-bottom:10px}
.cd .pc{display:block;font-size:11px;line-height:1.3;color:var(--soft);margin:-5px 0 6px;overflow-wrap:anywhere}.hs .pc{display:block;font-size:11px;opacity:.8;margin-top:4px}
.cd h3{font:700 18px/1.3 Literata,serif;margin:0}
.cd a:hover h3{color:var(--red)}
.cd .ck{font-size:12px;font-weight:800;text-transform:uppercase;letter-spacing:.04em;color:var(--soft)}
.cs{border-top:1px solid var(--line);padding-top:24px;margin-bottom:30px}
.cs .grid{grid-template-columns:repeat(auto-fill,minmax(min(100%,240px),1fr))}
.cs .cd.big{grid-column:span 2}
.cs .cd.big h3{font-size:24px}
@media(max-width:560px){.cs .cd.big{grid-column:auto}}
.two{display:grid;grid-template-columns:minmax(0,1fr) 300px;gap:clamp(20px,4vw,48px)}
@media(max-width:860px){.two{grid-template-columns:minmax(0,1fr)}}
</style>"""


def _xstrip():
    from extra_pages import xmas_on, XMAS_END
    if not xmas_on(): return ''
    return ('<div class="wrap xmn" data-until="' + XMAS_END.isoformat() + '"><a href="/xristougenna" style="display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap;margin-top:14px;padding:14px 18px;border-radius:12px;background:linear-gradient(135deg,#7a0f0b,#d4231b 60%,#0f5132);color:#fff">'
            '<span><b style="font-size:18px">🎄 Οδηγός Γιορτών Θεσσαλονίκης</b><br><span style="opacity:.9">Εκδηλώσεις, χωριά, Πρωτοχρονιά, Φώτα και ωράριο καταστημάτων</span></span>'
            '<span style="font-weight:700;background:#fff;color:#d4231b;border-radius:8px;padding:8px 14px">Δες τον οδηγό</span></a></div>')

# Όνομα site για τη Google (developers.google.com/search/docs/appearance/site-names) – μόνο στην αρχική
SITE_LD = '<script type="application/ld+json">{"@context":"https://schema.org","@type":"WebSite","name":"SKG News","alternateName":["SKGNews","SKG News 24","skgnews24.gr"],"url":"https://skgnews24.gr/"}</script>'


def build_home(A, E, head, header, footer, ad, POLL, CAL, CATID):
    u = lambda a: f"/arthra/{a['slug']}"
    L, S = A[0], A[1:3]
    def pc(a):  # όνομα φωτογράφου κάτω από τη μικρογραφία
        return f'<small class="pc">Φωτ.: {E(a["img"]["au"])}</small>' if a["img"].get("src") else ""

    cred = lambda a: f'Φωτ.: {E(a["img"]["au"])} / Wikimedia Commons ({E(a["img"]["lic"])})' if a["img"].get("src") else f'Φωτ.: {E(a["img"]["au"])}'

    hero = f'''<section class="hz" aria-label="Κύρια θέματα">
<a class="hm" href="{u(L)}"><img src="{E(L["img"]["u"])}" alt="{E(L["img"]["cap"])}"><small>{cred(L)}</small>
<div class="bx"><span>{E(L["cat"])}</span><h1>{E(L["title"])}</h1><p>{E(L["lead"])}</p></div></a>
<div class="hs">{"".join(f'<a href="{u(a)}"><img src="{E(a["img"]["u"])}" alt="" loading="lazy"><div><span>{E(a["cat"])}</span><h2>{E(a["title"])}</h2>{pc(a)}</div></a>' for a in S)}</div>
</section>'''

    # μικρή φωτογραφία δίπλα σε κάθε άρθρο της Ροής/Δημοφιλών (thumbnail 330px των Commons, αλλιώς η κανονική)
    th = lambda a: E(a["img"]["u"].replace("/1280px-", "/330px-") if "thumb.wikimedia.org" in a["img"]["u"] else a["img"]["u"])
    roi = "".join(f'<li><a href="{u(a)}"><span class="rt"><time>{E(a["date"])}</time>{E(a["title"])}</span><img src="{th(a)}" alt="" loading="lazy" width="96" height="72" onerror="this.onerror=null;this.src=\'{E(a["img"]["u"])}\'"></a></li>' for a in A[:14])
    pop = "".join(f'<li><a href="{u(a)}"><span class="rt"><b>{k+1}</b>{E(a["title"])}</span><img src="{th(a)}" alt="" loading="lazy" width="96" height="72" onerror="this.onerror=null;this.src=\'{E(a["img"]["u"])}\'"></a></li>' for k, a in enumerate(A[:8]))

    def card(a, big=False, kick=True):
        return (f'<article class="cd{" big" if big else ""}"><a href="{u(a)}"><img src="{E(a["img"]["u"])}" alt="" loading="lazy">{pc(a)}'
                f'<time>{E(a["date"])}{(" · <span class=ck>" + E(a["cat"]) + "</span>") if kick else ""}{" · <span class=ck>Χορηγούμενο</span>" if a.get("sponsor") else ""}</time><h3>{E(a["title"])}</h3></a></article>')

    import datetime as _dtm
    _now = _dtm.datetime.now(_dtm.timezone.utc)
    pins = [a for a in A if a.get("pin_until") and _now <= _dtm.datetime.fromisoformat(a["pin_until"])]  # χορηγούμενα: καρφιτσωμένα πρώτα στην Επικαιρότητα
    epik = "".join(card(a) for a in (pins + [a for a in A[3:12] if a not in pins])[:6])
    band = f'''<section class="band">
<div><div class="tabs" role="tablist"><button role="tab" aria-selected="true" aria-controls="t1" id="b1">Ροή ειδήσεων</button><button role="tab" aria-selected="false" aria-controls="t2" id="b2">Δημοφιλή</button></div>
<ol class="rl" id="t1" role="tabpanel" aria-labelledby="b1">{roi}</ol><ol class="rl" id="t2" role="tabpanel" aria-labelledby="b2" hidden>{pop}</ol></div>
<div><div class="sh"><h2>Επικαιρότητα</h2></div><div class="grid">{epik}</div></div>
</section>'''

    order = ["Θεσσαλονίκη", "Πολιτική", "Αθήνα", "Επαρχία", "Διεθνή", "Ομογένεια", "Καιρός", "Κοινωνία", "Οικονομία"]
    secs = ""
    for c in order:
        arts = [a for a in A if a["cat"] == c][:5]
        if not arts or c not in CATID:
            continue
        secs += (f'<section class="cs" id="{CATID[c]}"><div class="sh"><h2>{E(c)}</h2><a href="/{CATID[c]}">Όλα τα άρθρα →</a></div>'
                 f'<div class="grid">{"".join(card(a, big=(k == 0 and len(arts) > 2), kick=False) for k, a in enumerate(arts))}</div></section>')
        if c in ("Αθήνα", "Ομογένεια"):
            secs += ad("")

    import json as _j
    try: _ep = _j.load(open(__import__("os").path.join(__import__("os").path.dirname(__file__), "..", "data", "poll.json"))).get("endpoint", "")
    except Exception: _ep = ""
    _mini = [{"s": a["slug"], "c": a["cat"], "t": a["title"], "l": a["lead"], "i": a["img"]["u"], "a": a["img"]["cap"],
              "f": (f'Φωτ.: {a["img"]["au"]} / Wikimedia Commons ({a["img"]["lic"]})' if a["img"].get("src") else f'Φωτ.: {a["img"]["au"]}')} for a in A[:40]]
    topjs = ("<script>{const EP=" + _j.dumps(_ep) + ",AR=" + _j.dumps(_mini, ensure_ascii=False).replace("</", "<\\/") + r""";
if(EP)fetch(EP+"?action=top").then(r=>r.json()).then(d=>{
 const i=AR.findIndex(a=>a.s===d.top); if(i<1||!d.views)return;
 const T=AR[i],h=document.querySelector('.hm');if(!h)return;
 h.href="/arthra/"+T.s;const im=h.querySelector('img');im.src=T.i;im.alt=T.a;h.querySelector('small').textContent=T.f;
 h.querySelector('.bx span').textContent=T.c+" · Δημοφιλέστερο της ώρας";h.querySelector('h1').textContent=T.t;h.querySelector('.bx p').textContent=T.l;
 const rest=AR.filter(a=>a.s!==T.s);
 document.querySelectorAll('.hs a').forEach((x,k)=>{const R=rest[k];if(!R)return;x.href="/arthra/"+R.s;x.querySelector('img').src=R.i;x.querySelector('span').textContent=R.c;x.querySelector('h2').textContent=R.t});
}).catch(()=>{})}</script>""")
    js = topjs + '''<script>{const t=[...document.querySelectorAll('.tabs [role=tab]')];t.forEach(b=>b.onclick=()=>{t.forEach(x=>{const on=x===b;x.setAttribute('aria-selected',on);document.getElementById(x.getAttribute('aria-controls')).hidden=!on})})}</script>'''

    return (head("SKG News – Ειδήσεις από τη Θεσσαλονίκη και όλη την Ελλάδα", "Τα τελευταία νέα από τη Θεσσαλονίκη και όλη την Ελλάδα: πολιτική, κοινωνία, οικονομία, καιρός, ομογένεια και διεθνή. Συνεχής ενημέρωση.", "", img=L["img"]["u"], url="https://skgnews24.gr/", extra=SITE_LD) + header("") + _xstrip()
            + '<div class="wrap">' + ad("") + '</div>' + CSS
            + f'<main class="wrap">{hero}{band}{ad("")}{POLL}'
            + f'<div class="two"><div>{secs}</div><aside><div class="sticky">{CAL}{ad("","box")}{ad("","box")}</div></aside></div>'
            + '</main>' + js + footer(""))
