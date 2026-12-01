#!/usr/bin/env python3
"""Personal page (Work) only. Run after patch_reminder.py.
Deleting one duty or one advance now also moves it to Trash and shows an UNDO bar (about 6 s).
Trash rows for a single item show what it was (Duty / Advance, date, place, type)."""
import json, os, sys
root = sys.argv[1]
fp = os.path.join(root, "Work", "index.html")
f = open(fp, encoding="utf-8").read()
if "BK-UNDO" in f:
    print("undo: already patched"); sys.exit(0)
def rep(a, b):
    global f
    assert f.count(a) == 1, (f.count(a), a[:90])
    f = f.replace(a, b)

LG = ["mr", "hi", "gu", "pa", "ta", "te", "kn"]
TR = {
 "Undo": ["पूर्ववत करा", "पूर्ववत करें", "પૂર્વવત્ કરો", "ਅਣਕੀਤਾ ਕਰੋ", "செயல்தவிர்", "చర్యరద్దు చేయి", "ರದ್ದುಮಾಡಿ"],
 "Duty deleted": ["ड्युटी हटवली", "ड्यूटी हटाई गई", "ડ્યુટી કાઢી નાખી", "ਡਿਊਟੀ ਹਟਾਈ ਗਈ", "பணி நீக்கப்பட்டது", "డ్యూటీ తొలగించబడింది", "ಡ್ಯೂಟಿ ಅಳಿಸಲಾಗಿದೆ"],
 "Advance deleted": ["उचल हटवली", "एडवांस हटाया गया", "એડવાન્સ કાઢી નાખ્યો", "ਐਡਵਾਂਸ ਹਟਾਇਆ ਗਿਆ", "முன்பணம் நீக்கப்பட்டது", "అడ్వాన్స్ తొలగించబడింది", "ಅಡ್ವಾನ್ಸ್ ಅಳಿಸಲಾಗಿದೆ"],
 "Deleted": ["हटवले", "हटाया", "કાઢી નાખ્યું", "ਮਿਟਾਇਆ", "நீக்கப்பட்டது", "తొలగించబడింది", "ಅಳಿಸಲಾಗಿದೆ"],
}
ins = ""
for k, v in TR.items():
    assert '"%s":{' % k not in f, k
    ins += json.dumps(k, ensure_ascii=False) + ":" + json.dumps(dict(zip(LG, v)), ensure_ascii=False, separators=(",", ":")) + ","
rep("var I18N_S = {", "var I18N_S = {" + ins)

# advance delete
rep("""      advances = advances.filter(function(a){ return a.id !== date; });
      saveAdv();
      aMsg.textContent = T('adv_removed');
      render();
      return;""", """      var goneA = advances.filter(function(a){ return a.id === date; })[0];
      advances = advances.filter(function(a){ return a.id !== date; });
      saveAdv();
      aMsg.textContent = T('adv_removed');
      render();
      if (goneA) bkTrashOne('adv', goneA);
      return;""")
# duty delete
rep("""    entries = entries.filter(function(e){ return e.id !== date; });
    save();
    msgEl.textContent = T('removed', {date: gone ? fmtNum(gone.date) : T('entry')});
    render();""", """    entries = entries.filter(function(e){ return e.id !== date; });
    save();
    msgEl.textContent = T('removed', {date: gone ? fmtNum(gone.date) : T('entry')});
    render();
    if (gone) bkTrashOne('duty', gone);""")
# trash row text
rep("      meta.textContent = T('tr_meta', {n: t.entries.length, a: t.advances.length, date: fmtNum(t.deletedAt)});",
"""      meta.textContent = bkTrashText(t);""")

FN = r"""  /* BK-UNDO */
  var bkUndoTimer = null;
  function bkTrashText(t){
    var d = S('Deleted') + ' ' + fmtNum(t.deletedAt);
    if (t.entries.length + t.advances.length === 1) {
      if (t.entries.length) { var e = t.entries[0]; return S('Duty') + ' · ' + fmtNum(e.date) + ' · ' + e.location + ' · ' + S(e.type === 'full' ? 'Full day' : 'Half day') + ' · ' + d; }
      var a = t.advances[0]; return S('Advance') + ' · ' + fmtNum(a.date) + ' · ' + money(a.amount) + ' · ' + d;
    }
    return T('tr_meta', {n: t.entries.length, a: t.advances.length, date: fmtNum(t.deletedAt)});
  }
  function bkHideUndo(){ var o = document.getElementById('bkundo'); if (o) o.remove(); if (bkUndoTimer) { clearTimeout(bkUndoTimer); bkUndoTimer = null; } }
  function bkTrashOne(kind, item){
    var t = {id: uid(), deletedAt: today(), entries: kind === 'duty' ? [item] : [], advances: kind === 'adv' ? [item] : []};
    trash.push(t); saveTrash(); renderTrash();
    bkHideUndo();
    var bar = document.createElement('div'); bar.id = 'bkundo'; bar.setAttribute('role', 'status'); bar.setAttribute('aria-live', 'polite');
    bar.style.cssText = 'position:fixed;left:14px;right:14px;bottom:calc(env(safe-area-inset-bottom,0px) + 18px);z-index:2000;background:#241d3d;color:#fff;border-radius:16px;padding:12px 14px 12px 18px;display:flex;align-items:center;justify-content:space-between;gap:12px;box-shadow:0 10px 30px rgba(0,0,0,.5);font-size:15px;font-weight:600';
    var tx = document.createElement('span');
    tx.textContent = S(kind === 'duty' ? 'Duty deleted' : 'Advance deleted') + ' (' + fmtNum(item.date) + ')';
    var u = document.createElement('button'); u.type = 'button'; u.textContent = S('Undo');
    u.style.cssText = 'flex:none;border:0;background:#fff;color:#4338ca;font:inherit;font-weight:800;padding:9px 18px;border-radius:999px;cursor:pointer;min-height:40px';
    u.addEventListener('click', function(){ bkHideUndo(); restoreTrash(t); });
    bar.appendChild(tx); bar.appendChild(u); document.body.appendChild(bar);
    bkUndoTimer = setTimeout(bkHideUndo, 6000);
  }
"""
rep("  function renderTrash(){", FN + "  function renderTrash(){")
open(fp, "w", encoding="utf-8").write(f)
print("undo: patched")
