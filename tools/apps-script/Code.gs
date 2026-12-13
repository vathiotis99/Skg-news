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
function doGet(e) {
  var p = (e && e.parameter) || {};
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
