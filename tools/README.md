# SKG News – πώς προστίθεται άρθρο

1. Πρόσθεσε ένα αντικείμενο στο `data/articles.json` (slug, cat, date, date_iso, order, title, lead, body[], src[[όνομα,url]], img{u,cap,au,lic,src}).
   - Κατηγορίες: Πολιτική, Θεσσαλονίκη, Κοινωνία, Καιρός (ή νέα).
   - Φωτογραφίες μόνο με ελεύθερη άδεια (Wikimedia Commons) και αναφορά δημιουργού/άδειας.
   - Κείμενο πάντα πρωτότυπο, με δικά μας λόγια· ποτέ αντιγραφή από άλλα sites.
2. (Προαιρετικά) ενημέρωσε το `data/calendar.json` με επερχόμενες ημερομηνίες.
3. Τρέξε `python3 tools/build_site.py` και κάνε commit + push στο `main`.
