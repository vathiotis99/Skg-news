# Έξτρα σελίδες: «Στείλε την είδησή σου» (μόνιμη) και Οδηγός Γιορτών (προσωρινή, ως 6/1/2027).
import os, datetime as _dt
from zoneinfo import ZoneInfo

ATH = ZoneInfo("Europe/Athens")
XMAS_END = _dt.datetime(2027, 1, 7, 0, 0, tzinfo=ATH)  # ο οδηγός κατεβαίνει στο τέλος της 6ης Ιανουαρίου


def xmas_on(now=None):
    now = now or _dt.datetime.now(ATH)
    return now < XMAS_END


# ---------------- Οδηγός Γιορτών ----------------
AGENDA = [
    ("Κυριακή 20 Δεκεμβρίου", [
        ("10:30", "SANTA SUP: κουπί με σανίδες ντυμένοι Άγιοι Βασίληδες", "Συνάντηση μπροστά στο Βασιλικό Θέατρο, εκκίνηση 11:00"),
        ("11:00", "Κυνήγι του χαμένου θησαυρού του Άγιου Βασίλη", "Ιστορική Αγορά Καπάνι"),
        ("12:00", "«Συμφωνία Χριστουγέννων»", "Ιστορικό κέντρο"),
        ("17:00", "Φαναράκια στο πάρκο", "Πάρκο Κρήτης – Μηνά Πατρικίου (Ε΄ Δημ. Κοινότητα)"),
        ("18:00", "Christmas in Motion – ο Καρυοθραύστης αλλιώς", "Γυάλινη Πινακοθήκη, Νέα Παραλία"),
        ("19:00", "Παραδοσιακό χριστουγεννιάτικο γλέντι και στις 20:00 συναυλία με τους BALKAN", "Πάρκο για Όλους, Άνω Τούμπα"),
        ("19:30", "Christmas Tango Weekend (και το Σάββατο 19/12)", "Δημαρχείο, Αίθουσα Μ. Αναγνωστάκη"),
        ("19:30", "Χριστουγεννιάτικη συναυλία «Από το σκοτάδι στο φως»", "Βαφοπούλειο Πνευματικό Κέντρο"),
    ]),
    ("Δευτέρα 21 Δεκεμβρίου", [
        ("18:00", "«Φον Κουραμπιές εναντίον Κόμη Μελομακαρόνη» (για παιδιά)", "Κεντρική Δημοτική Βιβλιοθήκη"),
        ("19:00", "Ρεσιτάλ σπουδαστών Κρατικού Ωδείου", "Δημοτική Πινακοθήκη – Casa Bianca"),
    ]),
    ("Τρίτη 22 Δεκεμβρίου", [
        ("10:00", "«Τα Χριστούγεννα των παραμυθιών»", "Κεντρική Δημοτική Βιβλιοθήκη"),
        ("18:00", "«Ο Καρυοθραύστης στην Πινακοθήκη» (και 19:00)", "Casa Bianca"),
    ]),
    ("Τετάρτη 23 Δεκεμβρίου", [
        ("11:00", "Παράσταση «Πώς ο Βασίλης έγινε ο Άη Βασίλης» και στις 11:30 κάλαντα από τη χορωδία", "Βαφοπούλειο Πνευματικό Κέντρο"),
        ("19:00", "«Μια φορά κι ένα όνειρο…» – τραγούδια από μιούζικαλ (από 2 ετών)", "Casa Bianca"),
    ]),
    ("Κυριακή 27 Δεκεμβρίου", [
        ("11:00", "Τα Χάλκινα της Γουμένισσας (και 13:15)", "Άνω Τούμπα, Πάρκο για Όλους & Κάτω Τούμπα, Πάρκο Αγ. Θεράποντα"),
        ("13:00", "«Τα 10 μπουζούκια της Δόμνας»", "Πλατεία Αριστοτέλους"),
        ("18:00", "Η πιο φωτεινή μοτοβόλτα της χρονιάς (εκκίνηση 19:00)", "Συνάντηση στο Δημαρχείο"),
        ("19:00", "Παραδοσιακό γλέντι και στις 20:00 συναυλία με τους BALKAN", "Τούμπα"),
    ]),
    ("Δευτέρα 28 – Τετάρτη 30 Δεκεμβρίου", [
        ("19:00", "28/12 «Ο έρωτας του ποιητή» · 29/12 όπερα «Δώδεκα ευχές» · 30/12 ρεσιτάλ σπουδαστών", "Casa Bianca"),
        ("21:00", "29/12 The Italian Tenors – «Bel Canto Christmas»", "Μέγαρο Μουσικής Θεσσαλονίκης"),
        ("20:00", "30/12 «Στην πόλη των αγγέλων»", "Αίθουσα Τελετών ΑΠΘ"),
    ]),
    ("Πέμπτη 31 Δεκεμβρίου – Παραμονή Πρωτοχρονιάς", [
        ("20:00", "Μεγάλη γιορτή για το 2027 με Max Cooper, Brina Knauss, ISON, Symmetric και laser show (δωρεάν)", "Λευκός Πύργος"),
    ]),
    ("Τετάρτη 6 Ιανουαρίου – Θεοφάνεια", [
        ("Πρωί", "Αγιασμός των υδάτων και κατάδυση του Τιμίου Σταυρού", "Α΄ προβλήτα λιμανιού (όπως τα τελευταία χρόνια)"),
    ]),
]

PLACES = [
    ("Χριστουγεννιάτικο χωριό Εμπορικού Συλλόγου", "Πίσω από το άγαλμα του Βενιζέλου", "Ως 7 Ιανουαρίου",
     "56 ξύλινα σπιτάκια με δώρα, φαγητό και ποτό, παγοδρόμιο, καρουζέλ και παιχνίδια για παιδιά. Μουσικά σχήματα παίζουν στους γύρω δρόμους."),
    ("Χριστουγεννιάτικη Αγορά", "Οδός Αριστοτέλους – Πλατεία Δικαστηρίων", "Όλες τις γιορτές",
     "Η αγορά στον πεζόδρομο της Αριστοτέλους, δίπλα στο 18μετρο έλατο της πλατείας."),
    ("Αστερόκοσμος 2026–2027", "ΔΕΘ – Helexpo", "Όλες τις γιορτές",
     "Το χριστουγεννιάτικο πάρκο της ΔΕΘ, για οικογένειες με παιδιά."),
    ("Παραμυθοχώρα", "Pozar Park, Λουτρά Πόζαρ", "Όλες τις γιορτές",
     "Χριστουγεννιάτικο χωριό στα Λουτρά Πόζαρ, για μια εκδρομή έξω από την πόλη."),
    ("Χωριό Καλαμαριάς", "Μπροστά στον σταθμό του Μετρό «Πόντου»", "Ως 7 Ιανουαρίου",
     "Ξύλινα σπιτάκια, καρουζέλ, παιδικές παραστάσεις και ξυλοπόδαροι."),
    ("«Μαγική Πόλη»", "Ελαιόρεμα, Πυλαία", "Όλες τις γιορτές",
     "Το σπίτι του Άγιου Βασίλη, εργαστήρια, παραστάσεις και μουσική."),
    ("Έκθεση «Χριστουγεννιάτικα όνειρα»", "Γυάλινη Πινακοθήκη, Νέα Παραλία", "Ως 23 Ιανουαρίου",
     "Ζωγραφική και παλιά παιχνίδια."),
]

HOURS = [
    ("Δευτ. 21 – Τετ. 23/12", "10:00 – 21:00"),
    ("Πέμ. 24/12 (Παραμονή)", "10:00 – 18:00"),
    ("Παρ. 25 & Σάβ. 26/12", "Κλειστά"),
    ("Κυρ. 27/12", "Ανοιχτά"),
    ("Δευτ. 28 – Τετ. 30/12", "10:00 – 21:00"),
    ("Πέμ. 31/12 (Παραμονή)", "10:00 – 18:00"),
    ("Παρ. 1 – Κυρ. 3/1", "Κλειστά"),
]

SOURCES = [
    ("Δήμος Θεσσαλονίκης – Χριστούγεννα 2026", "https://thessaloniki.gr/xristougenna2026/"),
    ("ThessalonikiGuide – Πρόγραμμα εκδηλώσεων Δήμου", "https://www.thessalonikiguide.gr/event/xristougenna-ekdilwseis-dimos-thessalonikis/"),
    ("Alpha Free Press – Στολισμός και χωριά", "https://www.alphafreepress.gr/2026/11/22/ellada/xristougenna-sti-thessaloniki-2026-entyposiakos-stolismos-xoria-kai-megales-synaylies/"),
    ("Forin – Εορταστικό ωράριο ΕΣΘ", "https://www.forin.gr/articles/article/93484/esth-to-sabbato-12-12-ksekina-to-eortastiko-wrario-twn-emporikwn-katasthmatwn-ths-thessalonikhs"),
    ("Makedonika Nea – Πρωτοχρονιά στον Λευκό Πύργο", "https://www.makedonikanea.gr/politismos/i-thessaloniki-ypodehetai-2027-ston-leyko-pyrgo-me-moysiki-kai-entyposiako-laser-show"),
]

XCSS = """<style>
.xh{background:linear-gradient(135deg,#7a0f0b,#d4231b 55%,#0f5132);color:#fff;border-radius:18px;padding:clamp(24px,5vw,48px);margin-block:24px;position:relative;overflow:hidden}
.xh:after{content:"";position:absolute;inset:0;background:radial-gradient(circle at 15% 20%,#fff3 0 2px,transparent 3px),radial-gradient(circle at 70% 35%,#fff4 0 2px,transparent 3px),radial-gradient(circle at 40% 80%,#fff3 0 2px,transparent 3px);background-size:120px 120px;pointer-events:none}
.xh h1{color:#fff;font-size:clamp(32px,5.4vw,58px);max-width:16ch}.xh p{font-size:18px;max-width:60ch;opacity:.95;margin:14px 0 0}.xh small{display:block;margin-top:12px;opacity:.85}
.xchips{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 8px}.xchips a{border:1px solid var(--line);border-radius:999px;padding:8px 14px;font-weight:700;font-size:15px}.xchips a:hover{border-color:var(--red);color:var(--red)}
.xs{padding-block:22px;border-top:3px solid var(--ink);margin-top:26px}.xs h2{font-size:clamp(26px,3.2vw,36px);margin-bottom:14px}
.xday{margin:18px 0 6px;font:800 18px Inter,sans-serif;color:var(--red)}
.xev{display:grid;grid-template-columns:64px minmax(0,1fr);gap:12px;padding:10px 0;border-bottom:1px solid var(--line)}.xev b{font-variant-numeric:tabular-nums}.xev span{display:block;color:var(--soft);font-size:15px}
.xp{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,280px),1fr));gap:14px}.xp div{border:1px solid var(--line);border-radius:14px;padding:18px}.xp h3{font-size:21px}.xp em{display:inline-block;font-style:normal;font-weight:700;font-size:13px;color:#fff;background:#0f5132;border-radius:6px;padding:2px 8px;margin:8px 0}.xp small{display:block;color:var(--soft);font-weight:700}.xp p{margin:6px 0 0;color:var(--soft)}
.xt{width:100%;border-collapse:collapse;max-width:640px}.xt td{padding:10px 8px;border-bottom:1px solid var(--line)}.xt td+td{text-align:right;font-weight:700}
.xbox{background:var(--ad);border-radius:14px;padding:20px;margin-top:10px}.xbox p{margin:6px 0 0}
.xsrc{font-size:14px;color:var(--soft)}.xsrc a{text-decoration:underline}
.xcta{display:inline-flex;align-items:center;min-height:48px;padding:0 22px;border-radius:10px;background:var(--red);color:#fff;font-weight:700;margin-top:12px}
</style>"""


def build_xmas(OUT, head, header, footer, E):
    path = f"{OUT}/xristougenna.html"
    if not xmas_on():
        if os.path.exists(path):
            os.remove(path)
        return False
    ag = "".join(
        f'<div class="xday">{E(d)}</div>' + "".join(
            f'<div class="xev"><b>{E(t)}</b><div>{E(w)}<span>{E(p)}</span></div></div>' for t, w, p in evs)
        for d, evs in AGENDA)
    pl = "".join(
        f'<div><h3>{E(n)}</h3><em>{E(when)}</em><small>{E(where)}</small><p>{E(txt)}</p></div>'
        for n, where, when, txt in PLACES)
    hr = "".join(f'<tr><td>{E(d)}</td><td>{E(h)}</td></tr>' for d, h in HOURS)
    src = " · ".join(f'<a href="{E(u)}" target="_blank" rel="noopener">{E(n)}</a>' for n, u in SOURCES)
    desc = "Οδηγός Γιορτών Θεσσαλονίκης 2026-27: εκδηλώσεις μέρα με τη μέρα, χριστουγεννιάτικα χωριά, Πρωτοχρονιά στον Λευκό Πύργο, Φώτα και εορταστικό ωράριο καταστημάτων."
    pg = head("Οδηγός Γιορτών Θεσσαλονίκης 2026-27 | SKG News", desc, "", url="https://skgnews24.gr/xristougenna") + header("") + XCSS + f'''
<script>if(Date.now()>={int(XMAS_END.timestamp()*1000)})location.replace('/');</script>
<main class="wrap" style="max-width:980px">
<section class="xh"><span class="kick" style="color:#fff;opacity:.9">Οδηγός Γιορτών</span><h1>Χριστούγεννα και Πρωτοχρονιά στη Θεσσαλονίκη</h1>
<p>Τι γίνεται στην πόλη ως τα Φώτα: εκδηλώσεις μέρα με τη μέρα, χριστουγεννιάτικα χωριά, η γιορτή της Πρωτοχρονιάς και το ωράριο των καταστημάτων.</p>
<small>Ενημερώνεται συνεχώς · Διαθέσιμος ως τις 6 Ιανουαρίου 2027</small></section>
<nav class="xchips" aria-label="Ενότητες οδηγού"><a href="#programma">Πρόγραμμα</a><a href="#xoria">Χωριά & αγορές</a><a href="#protoxronia">Πρωτοχρονιά</a><a href="#fota">Φώτα</a><a href="#orario">Ωράριο καταστημάτων</a></nav>
<section class="xs" id="programma"><h2>Το πρόγραμμα μέρα με τη μέρα</h2>{ag}
<p class="xsrc" style="margin-top:12px">Οι ώρες είναι όπως τις ανακοίνωσαν οι διοργανωτές και μπορεί να αλλάξουν. Οι περισσότερες εκδηλώσεις του Δήμου είναι με ελεύθερη είσοδο.</p></section>
<section class="xs" id="xoria"><h2>Χριστουγεννιάτικα χωριά & αγορές</h2><div class="xp">{pl}</div></section>
<section class="xs" id="protoxronia"><h2>Πρωτοχρονιά στον Λευκό Πύργο</h2><div class="xbox"><b>Πέμπτη 31 Δεκεμβρίου, από τις 20:00 · Ελεύθερη είσοδος</b>
<p>Για τρίτη χρονιά η πόλη αλλάζει τον χρόνο μπροστά στον Λευκό Πύργο. Παίζουν ο Max Cooper, η Brina Knauss, ο ISON και ο Symmetric, με φωτισμούς και laser show ως την αντίστροφη μέτρηση για το 2027.</p></div></section>
<section class="xs" id="fota"><h2>Φώτα: ο αγιασμός των υδάτων</h2><div class="xbox"><b>Τετάρτη 6 Ιανουαρίου</b>
<p>Τα τελευταία χρόνια η κατάδυση του Σταυρού στη Θεσσαλονίκη γίνεται στην Α΄ προβλήτα του λιμανιού, μετά τη λιτανεία από τον μητροπολιτικό ναό του Αγίου Γρηγορίου Παλαμά. Θα ενημερώσουμε για την ακριβή ώρα μόλις ανακοινωθεί.</p></div></section>
<section class="xs" id="orario"><h2>Εορταστικό ωράριο καταστημάτων</h2><table class="xt">{hr}</table>
<p class="xsrc">Σύμφωνα με τον Εμπορικό Σύλλογο Θεσσαλονίκης. Το ωράριο είναι προαιρετικό, κάθε κατάστημα μπορεί να το προσαρμόσει.</p></section>
<section class="xs"><h2>Οργανώνετε εκδήλωση;</h2><p>Στείλτε μας τις λεπτομέρειες και θα την προσθέσουμε στον οδηγό.</p><a class="xcta" href="/steile">Στείλτε μας</a></section>
<p class="xsrc" style="margin-top:28px">Πηγές: {src}</p>
</main>''' + footer("")
    open(path, "w").write(pg)
    return True


# ---------------- Στείλε την είδησή σου ----------------
def build_steile(OUT, head, header, footer, E):
    css = """<style>
.sh{padding-block:32px}.sh h1{font-size:clamp(32px,4.6vw,50px);max-width:18ch}.sh p{font-size:18px;color:var(--soft);max-width:62ch}
.sw{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,220px),1fr));gap:12px;margin:8px 0 28px}.sw div{border:1px solid var(--line);border-radius:12px;padding:16px}.sw b{display:block;font-size:17px}.sw span{color:var(--soft);font-size:15px}
.cf{border-top:3px solid var(--ink);padding-top:24px;max-width:820px}
.cf form{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr));gap:16px}
.cf label{display:grid;gap:6px;font-weight:700;font-size:15px}.cf .full{grid-column:1/-1}.cf small{font-weight:500;color:var(--soft)}
.cf input,.cf select,.cf textarea{font:16px Inter,sans-serif;padding:12px;border:1px solid var(--line);border-radius:8px;background:var(--bg);color:var(--ink);min-height:44px;width:100%}
.cf input:focus-visible,.cf select:focus-visible,.cf textarea:focus-visible{outline:3px solid var(--red);outline-offset:1px}
.cf .ck{display:flex;gap:10px;align-items:flex-start;font-weight:500}.cf .ck input{width:22px;min-height:22px;margin-top:2px;flex:none}
.cf button{grid-column:1/-1;justify-self:start;font:700 16px Inter,sans-serif;background:var(--red);color:#fff;border:0;border-radius:8px;min-height:48px;padding:0 28px;cursor:pointer}
.fm{grid-column:1/-1;color:var(--red);font-weight:700;margin:0}
</style>"""
    pg = head("Στείλε την είδησή σου | SKG News", "Είδες κάτι στη γειτονιά σου; Στείλε στο SKG News φωτογραφία και λίγα λόγια για ό,τι συμβαίνει στη Θεσσαλονίκη.", "", url="https://skgnews24.gr/steile") + header("") + css + '''<main class="wrap">
<section class="sh"><span class="kick">Στείλε την είδησή σου</span><h1>Είδες κάτι στη γειτονιά σου; Πες το μας.</h1>
<p>Ένα πρόβλημα στον δρόμο σου, μια εκδήλωση, κάτι που πρέπει να μάθει η πόλη. Στείλε μας φωτογραφία και λίγα λόγια, και η σύνταξη θα το ελέγξει πριν το δημοσιεύσει.</p></section>
<div class="sw"><div><b>1. Γράψε τι συνέβη</b><span>Πού, πότε και τι είδες.</span></div><div><b>2. Πρόσθεσε φωτογραφία</b><span>Αν έχεις. Μόνο δικές σου λήψεις.</span></div><div><b>3. Το ελέγχουμε</b><span>Διασταυρώνουμε πριν δημοσιεύσουμε.</span></div></div>
<section class="cf" id="forma"><h2 class="sec">Η είδησή σου</h2>
<form id="stf" action="https://formsubmit.co/vathiotistheo@gmail.com" method="POST" enctype="multipart/form-data">
<input type="hidden" name="_subject" value="Νέα είδηση από αναγνώστη – SKG News">
<input type="hidden" name="_template" value="table">
<input type="hidden" name="_next" value="https://skgnews24.gr/efxaristoume-eidisi">
<input type="text" name="_honey" style="display:none" tabindex="-1" autocomplete="off">
<label for="s-name">Όνομα <small>(προαιρετικό)</small><input id="s-name" name="Όνομα" autocomplete="name"></label>
<label for="s-mail">Email ή τηλέφωνο <small>(για να σε ρωτήσουμε κάτι)</small><input id="s-mail" name="Επικοινωνία" required></label>
<label for="s-area">Περιοχή<input id="s-area" name="Περιοχή" required placeholder="π.χ. Καλαμαριά, Τούμπα, κέντρο"></label>
<label for="s-cat">Θέμα<select id="s-cat" name="Θέμα"><option>Πρόβλημα στη γειτονιά</option><option>Ατύχημα / κίνηση</option><option>Εκδήλωση</option><option>Καιρός</option><option>Κάτι άλλο</option></select></label>
<label for="s-msg" class="full">Τι συνέβη;<textarea id="s-msg" name="Περιγραφή" rows="5" required placeholder="Πού, πότε και τι είδες"></textarea></label>
<label for="s-img" class="full">Φωτογραφία <small>(προαιρετικό, έως 5 MB)</small><input id="s-img" name="attachment" type="file" accept="image/*"></label>
<label class="ck full"><input type="checkbox" name="Άδεια δημοσίευσης" value="Ναι" required><span>Η φωτογραφία είναι δική μου λήψη και επιτρέπω στο SKG News να τη δημοσιεύσει. Διάβασα την <a href="/aporrito" style="color:var(--red);font-weight:700">πολιτική απορρήτου</a>.</span></label>
<p class="fm" role="status" aria-live="polite"></p>
<button type="submit">Αποστολή</button>
</form>
<p class="meta" style="margin-top:18px;color:var(--soft)">Έχεις βίντεο; Στείλ' το μας με μήνυμα στη <a href="https://m.me/skgnews24.gr" target="_blank" rel="noopener" style="color:var(--red);font-weight:700">σελίδα μας στο Facebook</a>.</p>
<p class="meta" style="color:var(--soft)">Αν κάποιος κινδυνεύει, κάλεσε πρώτα το 112.</p></section>
</main>
<script>{const f=document.getElementById('stf');f.addEventListener('submit',e=>{const i=f.querySelector('#s-img'),m=f.querySelector('.fm');if(i.files[0]&&i.files[0].size>5*1024*1024){e.preventDefault();m.textContent='Η φωτογραφία είναι πάνω από 5 MB. Διάλεξε μικρότερη.'}})}</script>''' + footer("")
    open(f"{OUT}/steile.html", "w").write(pg)
    ty = head("Ευχαριστούμε | SKG News", "Λάβαμε την είδησή σου.", "") + header("") + '<main class="wrap" style="padding-block:48px;max-width:760px"><span class="kick">Στείλε την είδησή σου</span><h1 style="font-size:clamp(30px,4vw,44px)">Ευχαριστούμε! Λάβαμε την είδησή σου.</h1><p style="font-size:18px;color:var(--soft)">Η σύνταξη θα την ελέγξει και, αν χρειαστεί, θα επικοινωνήσουμε μαζί σου.</p><a href="/" style="display:inline-flex;margin-top:12px;background:var(--red);color:#fff;font-weight:700;border-radius:8px;min-height:48px;align-items:center;padding:0 24px">Στην αρχική</a></main>' + footer("")
    open(f"{OUT}/efxaristoume-eidisi.html", "w").write(ty)
