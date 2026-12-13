# SKG News – πώς προστίθεται άρθρο

1. Πρόσθεσε ένα αντικείμενο στο `data/articles.json` (slug, cat, date, date_iso, order, title, lead, body[], src[[όνομα,url]], img{u,cap,au,lic,src}).
   - Κατηγορίες: Πολιτική, Θεσσαλονίκη, Αθήνα, Επαρχία, Οικονομία, Κοινωνία, Καιρός.
   - Φωτογραφίες μόνο με ελεύθερη άδεια (Wikimedia Commons) και αναφορά δημιουργού/άδειας.
   - Κείμενο πάντα πρωτότυπο, με δικά μας λόγια· ποτέ αντιγραφή από άλλα sites.
2. (Προαιρετικά) ενημέρωσε το `data/calendar.json` με επερχόμενες ημερομηνίες.
3. Τρέξε `python3 tools/build_site.py` και κάνε commit + push στο `main`.

## Ψηφοφορία
- Σελίδα: psifoforia.html (από tools/poll_page.py + tools/poll_body.html).
- Ψήφοι: Google Sheet με τον κώδικα tools/apps-script/Code.gs. Το URL της Εφαρμογής ιστού μπαίνει στο data/poll.json ("endpoint").
