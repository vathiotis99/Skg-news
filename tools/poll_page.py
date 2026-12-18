# Δημιουργεί τη σελίδα psifoforia.html. Καλείται από το build_site.py.
import json
def poll_body(OUT, embed=False):
    try: _poll=json.load(open(f"{OUT}/data/poll.json"))
    except Exception: _poll={"endpoint":""}
    PARTIES=[("nd","ΝΔ","Μητσοτάκης"),("elas","ΕΛΑΣ","Τσίπρας"),("pasok","ΠΑΣΟΚ","Ανδρουλάκης"),("syriza","ΣΥΡΙΖΑ","Δούρου"),("ellisi","Ελληνική Λύση","Βελόπουλος"),("plefsi","Πλεύση Ελευθερίας","Κωνσταντοπούλου"),("mera25","ΜέΡΑ25","Βαρουφάκης"),("foni","Φωνή Λογικής","Λατινοπούλου"),("dimokrates","Δημοκράτες","Κασσελάκης")]
    COLS=["#1f5fbf","#d4231b","#2e9e5b","#e08a00","#7a3fb0","#00a3a3","#c2185b","#6d6d6d","#8d6e2f"]
    pj=json.dumps([{"id":i,"n":n,"l":l,"c":COLS[k]} for k,(i,n,l) in enumerate(PARTIES)],ensure_ascii=False)
    b=open(f"{OUT}/tools/poll_body.html",encoding="utf-8").read().replace("__EP__",json.dumps(_poll.get("vote_endpoint") or _poll.get("endpoint",""))).replace("__P__",pj)
    if embed:
        b=b.replace('<main class="wrap pw">','<section class="pw pwe" id="psifoforia" aria-label="Ψηφοφορία αναγνωστών">').replace('</div></main>','</div><p style="margin-top:14px"><a href="/psifoforia" style="font-weight:700;color:var(--red)">Μοιραστείτε την ψηφοφορία →</a></p></section>')
        b=b.replace('<h1>','<h2 class="ph">').replace('</h1>','</h2>')
        b=b.replace('<style>','<style>\n.pwe{max-width:none;border-top:3px solid var(--ink);margin-top:8px}.pwe .ph{font-size:clamp(28px,4vw,42px)}',1)
    return b

def build_poll(OUT, head, header, footer):
    body=poll_body(OUT)
    ph=head("Ποιο κόμμα θα ψηφίζατε σήμερα; Ψηφίστε και δείτε τα αποτελέσματα live","Ψηφοφορία αναγνωστών του SKG News: ΝΔ, ΕΛΑΣ, ΠΑΣΟΚ, ΣΥΡΙΖΑ, Ελληνική Λύση, Πλεύση Ελευθερίας, ΜέΡΑ25, Φωνή Λογικής, Δημοκράτες.","",img="https://thumb.wikimedia.org/wikipedia/commons/thumb/8/85/The_Hellenic_Parliament_and_Syntagma_Square_on_May_24%2C_2019.jpg/1280px-The_Hellenic_Parliament_and_Syntagma_Square_on_May_24%2C_2019.jpg",url="https://skgnews24.gr/psifoforia")+header("")+body+footer("")
    open(f"{OUT}/psifoforia.html","w",encoding="utf-8").write(ph)
