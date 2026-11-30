#!/usr/bin/env python3
"""Personal page (Work) only. Run after patch_personal.py.
 - Duty tab: 'Duty Calendar' card (view-only): Full day / Half day / red X for a day with no duty, month arrows,
   month summary with 'Bill Payment = Rs. ...'
 - Settings tab: 'Daily Reminder' card (switch + time). Talks to AndroidBridge.setReminder; skipped when the app bridge is missing."""
import json, os, sys
root = sys.argv[1]
fp = os.path.join(root, "Work", "index.html")
f = open(fp, encoding="utf-8").read()
if "BK-CAL" in f:
    print("calendar: already patched"); sys.exit(0)

def rep(a, b, n=1):
    global f
    assert f.count(a) == n, (f.count(a), a[:100])
    f = f.replace(a, b)

LG = ["mr", "hi", "gu", "pa", "ta", "te", "kn"]
TR = {
 "Duty Calendar": ["ड्युटी कॅलेंडर", "ड्यूटी कैलेंडर", "ડ્યુટી કેલેન્ડર", "ਡਿਊਟੀ ਕੈਲੰਡਰ", "பணி நாட்காட்டி", "డ్యూటీ క్యాలెండర్", "ಡ್ಯೂಟಿ ಕ್ಯಾಲೆಂಡರ್"],
 "No duty": ["ड्युटी नाही", "ड्यूटी नहीं", "ડ્યુટી નથી", "ਡਿਊਟੀ ਨਹੀਂ", "பணி இல்லை", "డ్యూటీ లేదు", "ಡ್ಯೂಟಿ ಇಲ್ಲ"],
 "Total pay": ["एकूण पगार", "कुल वेतन", "કુલ પગાર", "ਕੁੱਲ ਤਨਖਾਹ", "மொத்த ஊதியம்", "మొత్తం జీతం", "ಒಟ್ಟು ವೇತನ"],
 "Bill Payment": ["बिल पेमेंट", "बिल भुगतान", "બિલ ચુકવણી", "ਬਿੱਲ ਭੁਗਤਾਨ", "பில் கட்டணம்", "బిల్లు చెల్లింపు", "ಬಿಲ್ ಪಾವತಿ"],
 "Previous month": ["मागील महिना", "पिछला महीना", "પાછલો મહિનો", "ਪਿਛਲਾ ਮਹੀਨਾ", "முந்தைய மாதம்", "మునుపటి నెల", "ಹಿಂದಿನ ತಿಂಗಳು"],
 "Next month": ["पुढील महिना", "अगला महीना", "આગલો મહિનો", "ਅਗਲਾ ਮਹੀਨਾ", "அடுத்த மாதம்", "తదుపరి నెల", "ಮುಂದಿನ ತಿಂಗಳು"],
 "Daily Reminder": ["रोजची आठवण", "रोज़ की याद", "રોજનું રિમાઇન્ડર", "ਰੋਜ਼ਾਨਾ ਯਾਦ-ਪੱਤਰ", "தினசரி நினைவூட்டல்", "రోజువారీ రిమైండర్", "ದೈನಂದಿನ ರಿಮೈಂಡರ್"],
 "Remind me to save my duty every day": ["रोज माझी ड्युटी जतन करायची आठवण करा", "रोज़ मुझे ड्यूटी सेव करने की याद दिलाएँ", "રોજ મને ડ્યુટી સાચવવાનું યાદ અપાવો", "ਰੋਜ਼ ਮੈਨੂੰ ਡਿਊਟੀ ਸੰਭਾਲਣ ਦੀ ਯਾਦ ਦਿਵਾਓ", "தினமும் என் பணியைச் சேமிக்க நினைவூட்டு", "ప్రతిరోజూ నా డ్యూటీ సేవ్ చేయమని గుర్తు చేయండి", "ಪ್ರತಿದಿನ ನನ್ನ ಡ್ಯೂಟಿ ಉಳಿಸಲು ನೆನಪಿಸಿ"],
 "Reminder time": ["आठवणीची वेळ", "याद का समय", "રિમાઇન્ડરનો સમય", "ਯਾਦ-ਪੱਤਰ ਦਾ ਸਮਾਂ", "நினைவூட்டல் நேரம்", "రిమైండర్ సమయం", "ರಿಮೈಂಡರ್ ಸಮಯ"],
 "Reminder is on. You will get a notification every day at {t}.": ["आठवण सुरू आहे. रोज {t} ला सूचना मिळेल.", "याद चालू है। रोज़ {t} पर सूचना मिलेगी।", "રિમાઇન્ડર ચાલુ છે. રોજ {t} એ સૂચના મળશે.", "ਯਾਦ-ਪੱਤਰ ਚਾਲੂ ਹੈ। ਰੋਜ਼ {t} ਤੇ ਸੂਚਨਾ ਮਿਲੇਗੀ।", "நினைவூட்டல் இயங்குகிறது. தினமும் {t} மணிக்கு அறிவிப்பு வரும்.", "రిమైండర్ ఆన్‌లో ఉంది. ప్రతిరోజూ {t} కి నోటిఫికేషన్ వస్తుంది.", "ರಿಮೈಂಡರ್ ಆನ್ ಆಗಿದೆ. ಪ್ರತಿದಿನ {t} ಕ್ಕೆ ಅಧಿಸೂಚನೆ ಬರುತ್ತದೆ."],
 "Reminder is off.": ["आठवण बंद आहे.", "याद बंद है।", "રિમાઇન્ડર બંધ છે.", "ਯਾਦ-ਪੱਤਰ ਬੰਦ ਹੈ।", "நினைவூட்டல் அணைக்கப்பட்டுள்ளது.", "రిమైండర్ ఆఫ్‌లో ఉంది.", "ರಿಮೈಂಡರ್ ಆಫ್ ಆಗಿದೆ."],
 "Please allow notifications for BillKarta to get the reminder.": ["आठवण मिळण्यासाठी BillKarta ला सूचनांची परवानगी द्या.", "याद पाने के लिए BillKarta को सूचनाओं की अनुमति दें।", "રિમાઇન્ડર મેળવવા BillKarta ને સૂચનાઓની મંજૂરી આપો.", "ਯਾਦ-ਪੱਤਰ ਲਈ BillKarta ਨੂੰ ਸੂਚਨਾਵਾਂ ਦੀ ਇਜਾਜ਼ਤ ਦਿਓ।", "நினைவூட்டல் பெற BillKarta-க்கு அறிவிப்பு அனுமதி வழங்கவும்.", "రిమైండర్ రావడానికి BillKarta కు నోటిఫికేషన్ అనుమతి ఇవ్వండి.", "ರಿಮೈಂಡರ್ ಪಡೆಯಲು BillKarta ಗೆ ಅಧಿಸೂಚನೆ ಅನುಮತಿ ನೀಡಿ."],
 "Save today's duty": ["आजची ड्युटी जतन करा", "आज की ड्यूटी सेव करें", "આજની ડ્યુટી સાચવો", "ਅੱਜ ਦੀ ਡਿਊਟੀ ਸੰਭਾਲੋ", "இன்றைய பணியைச் சேமி", "నేటి డ్యూటీ సేవ్ చేయండి", "ಇಂದಿನ ಡ್ಯೂಟಿ ಉಳಿಸಿ"],
 "Add today's duty in BillKarta before you forget.": ["विसरण्याआधी आजची ड्युटी BillKarta मध्ये जोडा.", "भूलने से पहले आज की ड्यूटी BillKarta में जोड़ें।", "ભૂલી જાઓ તે પહેલાં આજની ડ્યુટી BillKarta માં ઉમેરો.", "ਭੁੱਲਣ ਤੋਂ ਪਹਿਲਾਂ ਅੱਜ ਦੀ ਡਿਊਟੀ BillKarta ਵਿੱਚ ਜੋੜੋ।", "மறப்பதற்கு முன் இன்றைய பணியை BillKarta-வில் சேர்க்கவும்.", "మర్చిపోకముందే నేటి డ్యూటీని BillKarta లో జోడించండి.", "ಮರೆಯುವ ಮುನ್ನ ಇಂದಿನ ಡ್ಯೂಟಿಯನ್ನು BillKarta ದಲ್ಲಿ ಸೇರಿಸಿ."],
}
ins = ""
for k, v in TR.items():
    assert '"%s":{' % k not in f, k
    ins += json.dumps(k, ensure_ascii=False) + ":" + json.dumps(dict(zip(LG, v)), ensure_ascii=False, separators=(",", ":")) + ","
rep("var I18N_S = {", "var I18N_S = {" + ins)

CAL = '''<section class="card" id="calcard" aria-labelledby="calh"><!-- BK-CAL -->
    <h2 class="ratesh" id="calh"><span class="ratesh-ic" aria-hidden="true"><svg viewBox="0 0 24 24"><rect x="3.5" y="5" width="17" height="15.5" rx="3"/><path d="M3.5 10h17M8 3v4M16 3v4"/></svg></span><span class="ratesh-t">Duty Calendar</span></h2>
    <div class="cal-nav"><button type="button" id="cal-prev" aria-label="Previous month">&#8249;</button><b id="cal-title"></b><button type="button" id="cal-next" aria-label="Next month">&#8250;</button></div>
    <div class="cal-grid" id="cal-grid"></div>
    <div class="cal-leg"><span><i class="cal-full"></i><em data-k="Full day">Full day</em></span><span><i class="cal-half"></i><em data-k="Half day">Half day</em></span><span><i class="cal-no">&#10060;</i><em data-k="No duty">No duty</em></span></div>
    <div class="cal-sum" id="cal-sum"></div>
  </section>

  '''
# calendar goes after "All Entries", before the Advance details
rep('  <details class="card" id="adv">', CAL + '<details class="card" id="adv">')

BELL = '<svg viewBox="0 0 24 24"><path d="M6 16v-4.5a6 6 0 0112 0V16l1.5 2h-15L6 16zM10 20.5a2 2 0 004 0"/></svg>'
REM = '''<div class="card" id="remcard" hidden><!-- BK-CAL -->
    <h2 class="ratesh"><span class="ratesh-ic" aria-hidden="true">%s</span><span class="ratesh-t">Daily Reminder</span></h2>
    <label class="rem-row" for="rem-on"><span>Remind me to save my duty every day</span><input type="checkbox" id="rem-on" role="switch"></label>
    <label class="lbl" for="rem-time">Reminder time</label>
    <input type="time" class="name" id="rem-time" value="20:00">
    <p class="msg" id="rem-msg" role="status" aria-live="polite"></p>
  </div>
''' % BELL
# inside Settings, right before the Backup card
rep('<div class="card" id="bkcard">', REM + '<div class="card" id="bkcard">')

CSS = '''
/* BK-CAL */
#calcard{--tint:#ece6ff}#remcard{--tint:#ffe9c7}
.cal-nav{display:flex;justify-content:space-between;align-items:center;margin:.2rem 0 .7rem}
.cal-nav b{font-size:1.1rem}
.cal-nav button{width:38px;height:38px;border-radius:50%;border:0;background:#fff;color:#1b1608;font-size:20px;font-weight:700;cursor:pointer;line-height:1}
.cal-nav button:disabled{opacity:.35;cursor:default}
.cal-grid{display:grid;grid-template-columns:repeat(7,1fr);gap:5px}
.cal-dh{text-align:center;font-weight:700;font-size:.7rem;opacity:.7;padding-bottom:2px}
.cal-d{aspect-ratio:1;border-radius:12px;display:grid;place-items:center;font-weight:800;font-size:.95rem;position:relative;border:2px solid transparent;color:#1b1608;background:rgba(255,255,255,.55)}
.cal-d.full{background:linear-gradient(135deg,#16a34a,#22c55e);color:#fff}
.cal-d.half{background:linear-gradient(90deg,#f59e0b 50%,#fff 50%);border-color:#f59e0b}
.cal-d.no{background:#fff}
.cal-d.no b{position:absolute;top:3px;left:6px;font-size:.62rem;font-weight:800;opacity:.8}
.cal-d.no::after{content:"\\274C";position:absolute;font-size:1.1rem;bottom:3px}
.cal-d.fut{opacity:.55}
.cal-d.none{visibility:hidden}
.cal-leg{display:flex;gap:.8rem;flex-wrap:wrap;margin:.8rem 0;font-size:.75rem;font-weight:600}
.cal-leg i{display:inline-block;width:16px;height:16px;border-radius:4px;vertical-align:middle;margin-right:.3rem;font-style:normal;font-size:.65rem;text-align:center;line-height:16px;background:#fff;border:1.5px solid #e5e1f3}
.cal-leg i.cal-full{background:#22c55e;border:0}.cal-leg i.cal-half{background:linear-gradient(90deg,#f59e0b 50%,#fff 50%);border-color:#f59e0b}
.cal-leg em{font-style:normal}
.cal-sum{background:#fff;color:#1b1608;border-radius:16px;padding:.85rem 1rem;font-weight:700;font-size:.9rem;line-height:1.7}
.cal-sum .bal{color:#4338ca;font-size:1rem}
.rem-row{display:flex;align-items:center;justify-content:space-between;gap:1rem;font-weight:600;margin-bottom:.9rem}
.rem-row input{appearance:none;-webkit-appearance:none;width:52px;height:30px;flex:none;border-radius:999px;background:#c9c3dd;position:relative;cursor:pointer;transition:background .2s;margin:0}
.rem-row input::after{content:"";position:absolute;top:3px;left:3px;width:24px;height:24px;border-radius:50%;background:#fff;box-shadow:0 1px 3px rgba(0,0,0,.35);transition:transform .2s}
.rem-row input:checked{background:#16a34a}.rem-row input:checked::after{transform:translateX(22px)}
'''
rep("</head>", "<style>" + CSS + "</style></head>")

JS = r'''
  /* BK-CAL: view-only duty calendar + daily reminder */
  var calY = null, calM = null, calLang = null, remBridge = (typeof window.AndroidBridge !== 'undefined' && window.AndroidBridge && window.AndroidBridge.setReminder);
  var CAL_LOC = {en:'en-IN', mr:'mr-IN', hi:'hi-IN', gu:'gu-IN', pa:'pa-IN', ta:'ta-IN', te:'te-IN', kn:'kn-IN'};
  function pad2(n){ return (n < 10 ? '0' : '') + n; }
  function isoOf(y, m, d){ return y + '-' + pad2(m + 1) + '-' + pad2(d); }
  function rs(n){ return (n < 0 ? '-' : '') + 'Rs. ' + Math.abs(n).toLocaleString('en-IN'); }
  function calLimits(){
    var now = new Date(), cur = now.getFullYear() * 12 + now.getMonth(), first = null;
    entries.forEach(function(e){ if (!first || e.date < first) first = e.date; });
    var lo = cur - 24, hi = cur + 12;
    if (first) lo = Math.min(lo, (+first.slice(0, 4)) * 12 + (+first.slice(5, 7)) - 1);
    return {minY: Math.floor(lo / 12), minM: lo % 12, maxY: Math.floor(hi / 12), maxM: hi % 12, first: first, curY: now.getFullYear(), curM: now.getMonth()};
  }
  function renderCal(){
    var card = document.getElementById('calcard'); if (!card) return;
    var L = calLimits(), loc = (CAL_LOC[lang] || 'en-IN') + '-u-nu-latn';
    if (calY === null) { calY = L.curY; calM = L.curM; }
    if (calY * 12 + calM > L.maxY * 12 + L.maxM) { calY = L.maxY; calM = L.maxM; }
    if (calY * 12 + calM < L.minY * 12 + L.minM) { calY = L.minY; calM = L.minM; }
    document.getElementById('cal-title').textContent = new Date(calY, calM, 1).toLocaleDateString(loc, {month: 'long', year: 'numeric'});
    document.getElementById('cal-prev').disabled = calY * 12 + calM <= L.minY * 12 + L.minM;
    document.getElementById('cal-next').disabled = calY * 12 + calM >= L.maxY * 12 + L.maxM;
    var n = new Date(calY, calM + 1, 0).getDate(), first = new Date(calY, calM, 1).getDay(), todayIso = today();
    var byDay = {}, F = 0, H = 0, N = 0, pay = 0;
    entries.forEach(function(e){
      if (e.date.slice(0, 7) !== calY + '-' + pad2(calM + 1)) return;
      var d = +e.date.slice(8, 10); (byDay[d] = byDay[d] || []).push(e);
      if (e.type === 'full') { F++; pay += rates.full; } else { H++; pay += rates.half; }
    });
    var adv = 0;
    advances.forEach(function(a){ if (a.date.slice(0, 7) === calY + '-' + pad2(calM + 1)) adv += a.amount; });
    var h = '';
    for (var i = 0; i < 7; i++) h += '<div class="cal-dh">' + new Date(2023, 0, 1 + i).toLocaleDateString(loc, {weekday: 'short'}) + '</div>';
    for (var k = 0; k < first; k++) h += '<div class="cal-d none"></div>';
    for (var d = 1; d <= n; d++) {
      var list = byDay[d], iso = isoOf(calY, calM, d), cls, inner = d;
      if (list) cls = list.some(function(e){ return e.type === 'full'; }) ? 'full' : 'half';
      else if (L.first && iso >= L.first && iso <= todayIso) { cls = 'no'; inner = '<b>' + d + '</b>'; N++; }
      else cls = 'fut';
      h += '<div class="cal-d ' + cls + '">' + inner + '</div>';
    }
    document.getElementById('cal-grid').innerHTML = h;
    [].forEach.call(card.querySelectorAll('.cal-leg em'), function(e){ e.textContent = S(e.getAttribute('data-k')); });
    document.getElementById('cal-prev').setAttribute('aria-label', S('Previous month'));
    document.getElementById('cal-next').setAttribute('aria-label', S('Next month'));
    document.getElementById('cal-sum').innerHTML =
      S('Full day') + ': ' + F + ' · ' + S('Half day') + ': ' + H + ' · ' + S('No duty') + ': ' + N + '<br>' +
      S('Total pay') + ' ' + rs(pay) + ' · ' + S('Advance paid') + ' ' + rs(adv) + '<br>' +
      '<span class="bal">' + S('Bill Payment') + ' = ' + rs(pay - adv) + '</span>';
    if (calLang !== lang) { calLang = lang; remPush(); }
    if (remBridge) { try { window.AndroidBridge.reminderDone(entries.some(function(e){ return e.date === todayIso; }) ? todayIso : ''); } catch (err) {} }
  }
  document.getElementById('cal-prev').addEventListener('click', function(){ calM--; if (calM < 0) { calM = 11; calY--; } renderCal(); });
  document.getElementById('cal-next').addEventListener('click', function(){ calM++; if (calM > 11) { calM = 0; calY++; } renderCal(); });

  var remOn = document.getElementById('rem-on'), remTime = document.getElementById('rem-time'), remMsg = document.getElementById('rem-msg'), remCard = document.getElementById('remcard');
  function remLoad(){ try { var r = JSON.parse(localStorage.getItem('bk.rem.v1')); if (r && /^\d\d:\d\d$/.test(r.t)) return {on: !!r.on, t: r.t}; } catch (err) {} return {on: false, t: '20:00'}; }
  function remSave(){ try { localStorage.setItem('bk.rem.v1', JSON.stringify({on: remOn.checked, t: remTime.value || '20:00'})); } catch (err) {} }
  function t12(v){ var a = v.split(':'), h = +a[0]; return ((h % 12) || 12) + ':' + a[1] + ' ' + (h < 12 ? 'AM' : 'PM'); }
  function remText(st){
    if (st === 'perm') return S('Please allow notifications for BillKarta to get the reminder.');
    return remOn.checked ? S('Reminder is on. You will get a notification every day at {t}.').split('{t}').join(t12(remTime.value || '20:00')) : S('Reminder is off.');
  }
  function remPush(){
    if (!remBridge || !remOn) return 'off';
    var t = (remTime.value || '20:00').split(':'), st = 'off';
    try { st = window.AndroidBridge.setReminder(remOn.checked, +t[0], +t[1], S("Save today's duty"), S("Add today's duty in BillKarta before you forget.")); } catch (err) {}
    remMsg.textContent = remText(st); remMsg.className = 'msg' + (st === 'perm' ? ' err' : '');
    return st;
  }
  if (remBridge && remCard) {
    remCard.hidden = false;
    var rs0 = remLoad(); remOn.checked = rs0.on; remTime.value = rs0.t; remMsg.textContent = remText('');
    remOn.addEventListener('change', function(){ remSave(); remPush(); });
    remTime.addEventListener('change', function(){ remSave(); if (remOn.checked) remPush(); else remMsg.textContent = remText(''); });
    document.addEventListener('visibilitychange', function(){
      if (document.hidden || !remOn.checked) return;
      try { var st = window.AndroidBridge.reminderStatus(); remMsg.textContent = remText(st); remMsg.className = 'msg' + (st === 'perm' ? ' err' : ''); } catch (err) {}
    });
  }
'''
rep("  loadLang();\n  applyStatic();", JS + "  loadLang();\n  applyStatic();")
rep("    renderAdv();\n    renderRem();\n  }", "    renderAdv();\n    renderRem();\n    renderCal();\n  }")
open(fp, "w", encoding="utf-8").write(f)
print("calendar: patched")
