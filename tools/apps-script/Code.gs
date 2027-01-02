// SKG News – Ψηφοφορία αναγνωστών (Google Apps Script)
// Νέο έργο στο script.google.com, επικόλληση, Ανάπτυξη ως Εφαρμογή ιστού (Πρόσβαση: Οποιοσδήποτε).
// Το Google Sheet «SKG News Ψηφοφορία» δημιουργείται αυτόματα στο Drive σας με την πρώτη χρήση.
var OPTIONS = ['nd','elas','pasok','syriza','ellisi','plefsi','mera25','foni','dimokrates'];
var SALT = 'skgnews24-poll-1';

function sheet_(name, header) {
  var props = PropertiesService.getScriptProperties();
  var id = props.getProperty('SHEET_ID'), ss;
  if (id) { ss = SpreadsheetApp.openById(id); }
  else { ss = SpreadsheetApp.create('SKG News Ψηφοφορία'); props.setProperty('SHEET_ID', ss.getId()); }
  var sh = ss.getSheetByName(name);
  if (!sh) { sh = ss.insertSheet(name); sh.appendRow(header); }
  return sh;
}
function hash_(email) {
  var raw = Utilities.computeDigest(Utilities.DigestAlgorithm.SHA_256, SALT + email);
  return raw.map(function (b) { return ('0' + (b & 255).toString(16)).slice(-2); }).join('');
}
function results_() {
  var counts = {}; OPTIONS.forEach(function (o) { counts[o] = 0; });
  var data = sheet_('Votes', ['Ώρα', 'Κωδικός email', 'Επιλογή']).getDataRange().getValues();
  for (var i = 1; i < data.length; i++) { if (counts.hasOwnProperty(data[i][2])) counts[data[i][2]]++; }
  var total = 0; for (var k in counts) total += counts[k];
  return { total: total, counts: counts };
}
function out_(obj) {
  return ContentService.createTextOutput(JSON.stringify(obj)).setMimeType(ContentService.MimeType.JSON);
}
// ---- Προβολές άρθρων (για το κεντρικό θέμα της αρχικής) ----
function hit_(slug) {
  if (!/^[a-z0-9-]{3,120}$/.test(slug)) return out_({ error: 'slug' });
  var lock = LockService.getScriptLock(); lock.waitLock(10000);
  try {
    var sh = sheet_('Views', ['Ώρα', 'Άρθρο']);
    if (totals_().getLastRow() < 2) seedTotals_(sh);
    sh.appendRow([new Date(), slug]);
    if (sh.getLastRow() > 25000) sh.deleteRows(2, 5000); // κρατάμε μόνο τις πρόσφατες (τα σύνολα μένουν στο ViewTotals)
    bump_(slug);
  } finally { lock.releaseLock(); }
  return out_({ ok: true });
}
// ---- Στατιστικά: συνολικές προβολές ανά άρθρο (δεν σβήνονται ποτέ) ----
function totals_() { return sheet_('ViewTotals', ['Άρθρο', 'Προβολές']); }
function seedTotals_(views) {
  var last = views.getLastRow(), counts = {};
  if (last > 1) views.getRange(2, 2, last - 1, 1).getValues().forEach(function (r) { if (r[0]) counts[r[0]] = (counts[r[0]] || 0) + 1; });
  var rows = Object.keys(counts).map(function (k) { return [k, counts[k]]; });
  if (rows.length) totals_().getRange(2, 1, rows.length, 2).setValues(rows);
}
function bump_(slug) {
  var sh = totals_(), cache = CacheService.getScriptCache(), key = 'row:' + slug, row = +cache.get(key) || 0;
  if (row && sh.getRange(row, 1).getValue() !== slug) row = 0;
  if (!row) { var f = sh.getRange('A:A').createTextFinder(slug).matchEntireCell(true).findNext(); row = f ? f.getRow() : 0; }
  if (!row) { sh.appendRow([slug, 0]); row = sh.getLastRow(); }
  var c = sh.getRange(row, 2); c.setValue((+c.getValue() || 0) + 1);
  cache.put(key, String(row), 21600);
}
function stats_() {
  var cache = CacheService.getScriptCache(), c = cache.get('stats');
  if (c) return ContentService.createTextOutput(c).setMimeType(ContentService.MimeType.JSON);
  var res = { a: {}, site: { d: 0, h: 0, hours: [] } }, now = Date.now(), H = 3600 * 1000;
  for (var i = 0; i < 24; i++) res.site.hours.push(0);
  var t = totals_(), tl = t.getLastRow();
  if (tl > 1) t.getRange(2, 1, tl - 1, 2).getValues().forEach(function (r) { if (r[0]) res.a[r[0]] = { t: +r[1] || 0, d: 0, h: 0, hours: null }; });
  var v = sheet_('Views', ['Ώρα', 'Άρθρο']), vl = v.getLastRow();
  if (vl > 1) {
    var start = Math.max(2, vl - 24999), rows = v.getRange(start, 1, vl - start + 1, 2).getValues();
    rows.forEach(function (r) {
      if (!(r[0] instanceof Date)) return;
      var age = now - r[0].getTime(); if (age > 24 * H || age < 0) return;
      var x = res.a[r[1]] || (res.a[r[1]] = { t: 0, d: 0, h: 0, hours: null }), b = 23 - Math.floor(age / H);
      x.d++; res.site.d++;
      if (age < H) { x.h++; res.site.h++; }
      if (!x.hours) { x.hours = []; for (var j = 0; j < 24; j++) x.hours.push(0); }
      x.hours[b]++; res.site.hours[b]++;
    });
  }
  res.at = new Date().toISOString();
  var json = JSON.stringify(res);
  try { cache.put('stats', json, 60); } catch (e) {}
  return ContentService.createTextOutput(json).setMimeType(ContentService.MimeType.JSON);
}
function top_() {
  var cache = CacheService.getScriptCache(), c = cache.get('top');
  if (c) return ContentService.createTextOutput(c).setMimeType(ContentService.MimeType.JSON);
  var sh = sheet_('Views', ['Ώρα', 'Άρθρο']), last = sh.getLastRow(), counts = {};
  if (last > 1) {
    var start = Math.max(2, last - 4000), rows = sh.getRange(start, 1, last - start + 1, 2).getValues();
    var since = Date.now() - 3600 * 1000;
    rows.forEach(function (r) { if (r[0] instanceof Date && r[0].getTime() >= since) counts[r[1]] = (counts[r[1]] || 0) + 1; });
  }
  var best = '', n = 0; for (var k in counts) if (counts[k] > n) { best = k; n = counts[k]; }
  var json = JSON.stringify({ top: best, views: n });
  cache.put('top', json, 60);
  return ContentService.createTextOutput(json).setMimeType(ContentService.MimeType.JSON);
}

// ---- Συμφωνώ / Διαφωνώ ανά άρθρο (κουμπιά κάτω από κάθε άρθρο) ----
function reacts_() { return sheet_('Reactions', ['Άρθρο', 'Συμφωνώ', 'Διαφωνώ']); }
function reactRow_(sh, slug, create) {
  var cache = CacheService.getScriptCache(), key = 'rxrow:' + slug, row = +cache.get(key) || 0;
  if (row && sh.getRange(row, 1).getValue() !== slug) row = 0;
  if (!row) { var f = sh.getRange('A:A').createTextFinder(slug).matchEntireCell(true).findNext(); row = f ? f.getRow() : 0; }
  if (!row && create) { sh.appendRow([slug, 0, 0]); row = sh.getLastRow(); }
  if (row) cache.put(key, String(row), 21600);
  return row;
}
function reactGet_(slug) {
  if (!/^[a-z0-9-]{3,120}$/.test(slug)) return out_({ error: 'slug' });
  var cache = CacheService.getScriptCache(), c = cache.get('rx:' + slug);
  if (c) return out_(JSON.parse(c));
  var sh = reacts_(), row = reactRow_(sh, slug, false), res = { ok: true, up: 0, down: 0 };
  if (row) { var v = sh.getRange(row, 2, 1, 2).getValues()[0]; res.up = +v[0] || 0; res.down = +v[1] || 0; }
  cache.put('rx:' + slug, JSON.stringify(res), 300);
  return out_(res);
}
function react_(p) {
  var slug = String(p.s || ''), v = String(p.v || ''), prev = String(p.prev || '');
  if (!/^[a-z0-9-]{3,120}$/.test(slug)) return out_({ error: 'slug' });
  if (['up', 'down'].indexOf(v) < 0 || ['', 'up', 'down'].indexOf(prev) < 0) return out_({ error: 'v' });
  if (v === prev) return reactGet_(slug);
  var res, lock = LockService.getScriptLock(); lock.waitLock(10000);
  try {
    var sh = reacts_(), row = reactRow_(sh, slug, true), r = sh.getRange(row, 2, 1, 2), x = r.getValues()[0];
    var up = +x[0] || 0, down = +x[1] || 0;
    if (v === 'up') up++; else down++;
    if (prev === 'up') up = Math.max(0, up - 1); else if (prev === 'down') down = Math.max(0, down - 1);
    r.setValues([[up, down]]);
    res = { ok: true, up: up, down: down };
    CacheService.getScriptCache().put('rx:' + slug, JSON.stringify(res), 300);
  } finally { lock.releaseLock(); }
  return out_(res);
}

function doGet(e) {
  var p = (e && e.parameter) || {};
  if (p.action === 'hit') return hit_(String(p.s || ''));
  if (p.action === 'subscribe') return subscribe_(p);
  if (p.action === 'unsub') return unsub_(p);
  if (p.action === 'top') return top_();
  if (p.action === 'stats') return stats_();
  if (p.action === 'react') return react_(p);
  if (p.action === 'reacts') return reactGet_(String(p.s || ''));
  if (p.action !== 'vote') return out_(results_());
  var email = String(p.email || '').trim().toLowerCase();
  var choice = String(p.choice || '');
  if (!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email) || email.length > 200) return out_({ error: 'email' });
  if (OPTIONS.indexOf(choice) < 0) return out_({ error: 'choice' });
  if (p.consent !== '1') return out_({ error: 'consent' });
  var lock = LockService.getScriptLock(); lock.waitLock(10000);
  try {
    var votes = sheet_('Votes', ['Ώρα', 'Κωδικός email', 'Επιλογή']);
    var h = hash_(email);
    var hashes = votes.getRange(1, 2, votes.getLastRow(), 1).getValues();
    for (var i = 0; i < hashes.length; i++) { if (hashes[i][0] === h) { var r = results_(); r.already = true; return out_(r); } }
    votes.appendRow([new Date(), h, choice]);
    if (p.news === '1') sheet_('Emails', ['Ώρα', 'Email']).appendRow([new Date(), email]);
  } finally { lock.releaseLock(); }
  var res = results_(); res.ok = true; return out_(res);
}

// Τρέξτε αυτή μία φορά από τον editor για να δημιουργηθεί το Sheet και να δοθούν οι άδειες.
function setup() { results_(); Logger.log(SpreadsheetApp.openById(PropertiesService.getScriptProperties().getProperty('SHEET_ID')).getUrl()); }


// ---- Newsletter SKG News ----
var SITE = 'https://skgnews24.gr';
function subs_() { return sheet_('Newsletter', ['Ώρα', 'Email', 'Κωδικός', 'Κατάσταση']); }
function token_(email) { return hash_('nl:' + email).slice(0, 16); }
function subscribe_(p) {
  var email = String(p.email || '').trim().toLowerCase();
  if (!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email) || email.length > 200) return out_({ error: 'email' });
  if (p.consent !== '1') return out_({ error: 'consent' });
  var lock = LockService.getScriptLock(); lock.waitLock(10000);
  try {
    var sh = subs_(), data = sh.getDataRange().getValues();
    for (var i = 1; i < data.length; i++) {
      if (data[i][1] === email) {
        if (data[i][3] === 'ενεργό') return out_({ ok: true, already: true });
        sh.getRange(i + 1, 4).setValue('ενεργό'); welcome_(email); return out_({ ok: true });
      }
    }
    sh.appendRow([new Date(), email, token_(email), 'ενεργό']);
  } finally { lock.releaseLock(); }
  welcome_(email);
  return out_({ ok: true });
}
function unsubLink_(email) { return ScriptApp.getService().getUrl() + '?action=unsub&e=' + encodeURIComponent(email) + '&t=' + token_(email); }
function unsub_(p) {
  var email = String(p.e || '').trim().toLowerCase(), ok = false;
  if (email && p.t === token_(email)) {
    var sh = subs_(), data = sh.getDataRange().getValues();
    for (var i = 1; i < data.length; i++) if (data[i][1] === email) { sh.getRange(i + 1, 4).setValue('διαγραφή'); ok = true; }
  }
  return HtmlService.createHtmlOutput('<div style="font-family:sans-serif;max-width:480px;margin:60px auto;text-align:center"><h2 style="color:#d4231b">SKG News</h2><p>' +
    (ok ? 'Η διεύθυνσή σας αφαιρέθηκε από το newsletter. Δεν θα λάβετε άλλα email.' : 'Ο σύνδεσμος δεν είναι έγκυρος.') + '</p><p><a href="' + SITE + '">Επιστροφή στο SKG News</a></p></div>').setTitle('SKG News – Newsletter');
}
function shell_(inner, email) {
  return '<div style="background:#f4f4f5;padding:24px 0;font-family:Arial,sans-serif"><div style="max-width:600px;margin:0 auto;background:#fff;border-radius:12px;overflow:hidden">' +
    '<div style="background:#d4231b;color:#fff;padding:18px 24px;font-size:26px;font-weight:800">SKG News</div><div style="padding:20px 24px">' + inner + '</div>' +
    '<div style="padding:16px 24px;font-size:12px;color:#777;border-top:1px solid #eee">Λαμβάνετε αυτό το email επειδή γραφτήκατε στο newsletter του <a href="' + SITE + '">skgnews24.gr</a>. ' +
    '<a href="' + unsubLink_(email) + '">Διαγραφή από τη λίστα</a></div></div></div>';
}
function welcome_(email) {
  try {
    MailApp.sendEmail({ to: email, name: 'SKG News', subject: 'Καλώς ήρθατε στο newsletter του SKG News',
      htmlBody: shell_('<h2 style="margin:0 0 10px">Ευχαριστούμε για την εγγραφή!</h2><p>Κάθε πρωί θα λαμβάνετε τις σημαντικότερες ειδήσεις από τη Θεσσαλονίκη και όλη την Ελλάδα.</p><p><a href="' + SITE + '" style="background:#d4231b;color:#fff;padding:10px 18px;border-radius:8px;text-decoration:none;font-weight:700">Διαβάστε τις ειδήσεις</a></p>', email) });
  } catch (e) {}
}
// Καθημερινή αποστολή με τα άρθρα των τελευταίων 24 ωρών.
// Το Gmail επιτρέπει 100 email τη μέρα. Προηγούνται όσοι δεν έχουν λάβει (ή έλαβαν παλαιότερα),
// κανείς δεν λαμβάνει δεύτερο μέσα σε 20 ώρες, και αν τελειώσει το όριο η αποστολή συνεχίζει μόνη της κάθε ώρα ως τις 21:00.
var NL_GAP = 20 * 3600 * 1000;
function dailyNewsletter() { return sendNewsletter_(Date.now() - NL_GAP); }
function resumeNewsletter() {
  var cut = +PropertiesService.getScriptProperties().getProperty('NL_CUT') || (Date.now() - NL_GAP);
  return sendNewsletter_(cut);
}
function clearResume_() {
  ScriptApp.getProjectTriggers().forEach(function (t) { if (t.getHandlerFunction() === 'resumeNewsletter') ScriptApp.deleteTrigger(t); });
}
// Στήλη 5 του φύλλου Newsletter: πότε έλαβε τελευταία φορά ο καθένας.
function nlRows_() {
  var sh = subs_(), props = PropertiesService.getScriptProperties();
  if (sh.getRange(1, 5).getValue() !== 'Τελευταία αποστολή') {
    sh.getRange(1, 5).setValue('Τελευταία αποστολή');
    // Μία φορά: η τελευταία αποστολή με τον παλιό κώδικα πήγε στους πρώτους ενεργούς της λίστας.
    var last = null; try { last = JSON.parse(props.getProperty('NL_LAST') || 'null'); } catch (e) {}
    if (last && last.sent) {
      var at = new Date(last.at), left = last.sent, d = sh.getDataRange().getValues();
      for (var i = 1; i < d.length && left > 0; i++) {
        if (d[i][3] !== 'ενεργό' || (d[i][0] instanceof Date && d[i][0] > at)) continue;
        sh.getRange(i + 1, 5).setValue(at); left--;
      }
    }
    SpreadsheetApp.flush();
  }
  return sh.getDataRange().getValues().map(function (r, i) {
    return { row: i + 1, email: r[1], status: r[3], last: r[4] instanceof Date ? r[4].getTime() : 0 };
  }).slice(1);
}
function sendNewsletter_(cut) {
  var props = PropertiesService.getScriptProperties(), run = +props.getProperty('NL_RUN') || 0;
  if (Date.now() - run < 7 * 60 * 1000) return 0; // τρέχει ήδη άλλη αποστολή
  props.setProperty('NL_RUN', String(Date.now()));
  try { return sendRound_(cut, props); } finally { props.deleteProperty('NL_RUN'); }
}
function sendRound_(cut, props) {
  clearResume_();
  var arts = JSON.parse(UrlFetchApp.fetch(SITE + '/data/articles.json?' + Date.now()).getContentText());
  var since = Date.now() - 24 * 3600 * 1000;
  arts = arts.filter(function (a) { return a.pub && new Date(a.pub).getTime() >= since; })
             .sort(function (a, b) { return new Date(b.pub) - new Date(a.pub); }).slice(0, 10);
  if (!arts.length) return 0;
  var items = arts.map(function (a, i) {
    var u = SITE + '/arthra/' + a.slug;
    return (i === 0 ? '<a href="' + u + '"><img src="' + (/^https?:/.test(a.img.u) ? a.img.u : SITE + a.img.u) + '" style="width:100%;border-radius:10px;display:block" alt=""></a>' : '') +
      '<div style="padding:14px 0;border-bottom:1px solid #eee"><div style="color:#d4231b;font-size:12px;font-weight:700;text-transform:uppercase">' + a.cat + '</div>' +
      '<a href="' + u + '" style="color:#111;text-decoration:none;font-size:' + (i === 0 ? 22 : 17) + 'px;font-weight:700;line-height:1.3">' + a.title + '</a>' +
      (i < 3 ? '<p style="margin:6px 0 0;color:#555;font-size:14px">' + a.lead + '</p>' : '') + '</div>';
  }).join('');
  var subject = 'SKG News: ' + arts[0].title;
  var sh = subs_(), sent = 0, full = false;
  var queue = nlRows_().filter(function (x) { return x.status === 'ενεργό' && x.last < cut; })
                       .sort(function (a, b) { return a.last - b.last || a.row - b.row; });
  for (var i = 0; i < queue.length; i++) {
    if (MailApp.getRemainingDailyQuota() < 1) { full = true; break; }
    try {
      MailApp.sendEmail({ to: queue[i].email, name: 'SKG News', subject: subject, htmlBody: shell_('<h2 style="margin:0 0 6px">Οι ειδήσεις της ημέρας</h2>' + items, queue[i].email) });
      sh.getRange(queue[i].row, 5).setValue(new Date()); sent++;
    } catch (e) {}
  }
  if (full && +Utilities.formatDate(new Date(), 'Europe/Athens', 'H') < 21) {
    props.setProperty('NL_CUT', String(cut));
    ScriptApp.newTrigger('resumeNewsletter').timeBased().after(3600 * 1000).create();
  }
  Logger.log('Στάλθηκαν: ' + sent + ', απομένουν: ' + (queue.length - sent));
  if (!sent) return 0;
  props.setProperty('NL_LAST', JSON.stringify({ at: new Date().toISOString(), sent: sent, title: arts[0].title }));
  return sent;
}
// Τρέξτε μία φορά από τον editor: στήνει την καθημερινή αποστολή στις 8:00 (ώρα Ελλάδας).
function setupNewsletter() {
  ScriptApp.getProjectTriggers().forEach(function (t) { if (t.getHandlerFunction() === 'dailyNewsletter') ScriptApp.deleteTrigger(t); });
  ScriptApp.newTrigger('dailyNewsletter').timeBased().atHour(8).everyDays(1).inTimezone('Europe/Athens').create();
}

// ---- Διαχείριση (από skgnews24.gr/admin) ----
// Ο διαχειριστής ταυτοποιείται με το ίδιο κλειδί GitHub που χρησιμοποιεί η σελίδα /admin.
var REPO = 'vathiotis99/skg-news';
function isAdmin_(tok) {
  if (!tok || tok.length > 300) return false;
  var cache = CacheService.getScriptCache(), key = 'adm:' + hash_('gh:' + tok).slice(0, 32);
  if (cache.get(key) === '1') return true;
  try {
    var r = UrlFetchApp.fetch('https://api.github.com/repos/' + REPO, { headers: { Authorization: 'Bearer ' + tok, Accept: 'application/vnd.github+json' }, muteHttpExceptions: true });
    if (r.getResponseCode() !== 200) return false;
    var ok = !!(JSON.parse(r.getContentText()).permissions || {}).push;
    if (ok) cache.put(key, '1', 600);
    return ok;
  } catch (e) { return false; }
}
function doPost(e) {
  var p = {}; try { p = JSON.parse(e.postData.contents); } catch (x) {}
  if (!isAdmin_(String(p.tok || ''))) return out_({ error: 'auth' });
  if (p.action === 'nl_stats') {
    var rows = subs_().getDataRange().getValues().slice(1), list = rows.map(function (r) {
      return { e: r[1], d: r[0] instanceof Date ? r[0].toISOString() : String(r[0]), s: r[3] };
    }).reverse();
    var last = null; try { last = JSON.parse(PropertiesService.getScriptProperties().getProperty('NL_LAST') || 'null'); } catch (x) {}
    return out_({ ok: true, active: list.filter(function (x) { return x.s === 'ενεργό'; }).length, unsub: list.filter(function (x) { return x.s !== 'ενεργό'; }).length,
      list: list, last: last, quota: MailApp.getRemainingDailyQuota() });
  }
  if (p.action === 'nl_test') {
    var to = String(p.email || '').trim().toLowerCase();
    if (!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(to)) return out_({ error: 'email' });
    return out_({ ok: true, sent: sendDigest_([to]) });
  }
  if (p.action === 'nl_send') return out_({ ok: true, sent: dailyNewsletter() || 0 });
  if (p.action === 'nl_remove') {
    var em = String(p.email || '').trim().toLowerCase(), sh = subs_(), data = sh.getDataRange().getValues();
    for (var i = 1; i < data.length; i++) if (data[i][1] === em) sh.getRange(i + 1, 4).setValue('διαγραφή');
    return out_({ ok: true });
  }
  return out_({ error: 'action' });
}
// Δοκιμαστικό: στέλνει το σημερινό newsletter μόνο στις διευθύνσεις που δίνονται.
function sendDigest_(emails) {
  var arts = JSON.parse(UrlFetchApp.fetch(SITE + '/data/articles.json?' + Date.now()).getContentText());
  arts = arts.filter(function (a) { return a.pub; }).sort(function (a, b) { return new Date(b.pub) - new Date(a.pub); }).slice(0, 10);
  var items = arts.map(function (a, i) {
    var u = SITE + '/arthra/' + a.slug, img = /^https?:/.test(a.img.u) ? a.img.u : SITE + a.img.u;
    return (i === 0 ? '<a href="' + u + '"><img src="' + img + '" style="width:100%;border-radius:10px;display:block" alt=""></a>' : '') +
      '<div style="padding:14px 0;border-bottom:1px solid #eee"><div style="color:#d4231b;font-size:12px;font-weight:700;text-transform:uppercase">' + a.cat + '</div>' +
      '<a href="' + u + '" style="color:#111;text-decoration:none;font-size:' + (i === 0 ? 22 : 17) + 'px;font-weight:700;line-height:1.3">' + a.title + '</a>' +
      (i < 3 ? '<p style="margin:6px 0 0;color:#555;font-size:14px">' + a.lead + '</p>' : '') + '</div>';
  }).join(''), n = 0;
  emails.forEach(function (to) {
    MailApp.sendEmail({ to: to, name: 'SKG News', subject: '[Δοκιμή] SKG News: ' + arts[0].title, htmlBody: shell_('<h2 style="margin:0 0 6px">Οι ειδήσεις της ημέρας</h2>' + items, to) }); n++;
  });
  return n;
}
