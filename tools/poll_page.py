# Δημιουργεί τη σελίδα psifoforia.html. Καλείται από το build_site.py.
import json
def build_poll(OUT, head, header, footer):
    try: _poll=json.load(open(f"{OUT}/data/poll.json"))
    except Exception: _poll={"endpoint":""}
    PARTIES=[("nd","ΝΔ","Μητσοτάκης"),("elas","ΕΛΑΣ","Τσίπρας"),("pasok","ΠΑΣΟΚ","Ανδρουλάκης"),("syriza","ΣΥΡΙΖΑ","Δούρου"),("ellisi","Ελληνική Λύση","Βελόπουλος"),("plefsi","Πλεύση Ελευθερίας","Κωνσταντοπούλου"),("mera25","ΜέΡΑ25","Βαρουφάκης"),("foni","Φωνή Λογικής","Λατινοπούλου"),("dimokrates","Δημοκράτες","Κασσελάκης")]
    COLS=["#1f5fbf","#d4231b","#2e9e5b","#e08a00","#7a3fb0","#00a3a3","#c2185b","#6d6d6d","#8d6e2f"]
    pj=json.dumps([{"id":i,"n":n,"l":l,"c":COLS[k]} for k,(i,n,l) in enumerate(PARTIES)],ensure_ascii=False)
    body=open(f"{OUT}/tools/poll_body.html",encoding="utf-8").read().replace("__EP__",json.dumps(_poll.get("endpoint",""))).replace("__P__",pj)
    ph=head("Ψηφοφορία αναγνωστών | SKG News","Ποιο κόμμα θα ψηφίζατε αν γίνονταν σήμερα εκλογές; Ψηφίστε στην ψηφοφορία αναγνωστών του SKG News.","")+header("")+body+footer("")
    open(f"{OUT}/psifoforia.html","w",encoding="utf-8").write(ph)
