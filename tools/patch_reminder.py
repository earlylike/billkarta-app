#!/usr/bin/env python3
"""Personal page (Work) only. Run after patch_personal.py.
 - Settings tab: 'Daily Reminder' card (switch + time + test button).
 Talks to AndroidBridge.setReminder; skipped when the app bridge is missing."""
import json, os, sys
root = sys.argv[1]
fp = os.path.join(root, "Work", "index.html")
f = open(fp, encoding="utf-8").read()
if "BK-REM" in f:
    print("reminder: already patched"); sys.exit(0)

def rep(a, b, n=1):
    global f
    assert f.count(a) == n, (f.count(a), a[:100])
    f = f.replace(a, b)

LG = ["mr", "hi", "gu", "pa", "ta", "te", "kn"]
TR = {
 "Daily Reminder": ["रोजची आठवण", "रोज़ की याद", "રોજનું રિમાઇન્ડર", "ਰੋਜ਼ਾਨਾ ਯਾਦ-ਪੱਤਰ", "தினசரி நினைவூட்டல்", "రోజువారీ రిమైండర్", "ದೈನಂದಿನ ರಿಮೈಂಡರ್"],
 "Remind me to save my duty every day": ["रोज माझी ड्युटी जतन करायची आठवण करा", "रोज़ मुझे ड्यूटी सेव करने की याद दिलाएँ", "રોજ મને ડ્યુટી સાચવવાનું યાદ અપાવો", "ਰੋਜ਼ ਮੈਨੂੰ ਡਿਊਟੀ ਸੰਭਾਲਣ ਦੀ ਯਾਦ ਦਿਵਾਓ", "தினமும் என் பணியைச் சேமிக்க நினைவூட்டு", "ప్రతిరోజూ నా డ్యూటీ సేవ్ చేయమని గుర్తు చేయండి", "ಪ್ರತಿದಿನ ನನ್ನ ಡ್ಯೂಟಿ ಉಳಿಸಲು ನೆನಪಿಸಿ"],
 "Send test reminder now": ["आत्ताच चाचणी आठवण पाठवा", "अभी टेस्ट रिमाइंडर भेजें", "હમણાં ટેસ્ટ રિમાઇન્ડર મોકલો", "ਹੁਣੇ ਟੈਸਟ ਯਾਦ-ਪੱਤਰ ਭੇਜੋ", "இப்போதே சோதனை நினைவூட்டலை அனுப்பு", "ఇప్పుడే టెస్ట్ రిమైండర్ పంపండి", "ಈಗಲೇ ಪರೀಕ್ಷಾ ರಿಮೈಂಡರ್ ಕಳುಹಿಸಿ"],
 "Notifications are blocked for BillKarta. Turn them on in phone Settings > Apps > BillKarta > Notifications.": ["BillKarta च्या सूचना बंद आहेत. फोन सेटिंग्ज > अॅप्स > BillKarta > सूचना मध्ये चालू करा.", "BillKarta की सूचनाएँ बंद हैं। फ़ोन सेटिंग्स > ऐप्स > BillKarta > सूचनाएँ में चालू करें।", "BillKarta ની સૂચનાઓ બંધ છે. ફોન સેટિંગ્સ > એપ્સ > BillKarta > સૂચનાઓ માં ચાલુ કરો.", "BillKarta ਦੀਆਂ ਸੂਚਨਾਵਾਂ ਬੰਦ ਹਨ। ਫ਼ੋਨ ਸੈਟਿੰਗਾਂ > ਐਪਾਂ > BillKarta > ਸੂਚਨਾਵਾਂ ਵਿੱਚ ਚਾਲੂ ਕਰੋ।", "BillKarta அறிவிப்புகள் முடக்கப்பட்டுள்ளன. போன் அமைப்புகள் > பயன்பாடுகள் > BillKarta > அறிவிப்புகளில் இயக்கவும்.", "BillKarta నోటిఫికేషన్లు ఆఫ్‌లో ఉన్నాయి. ఫోన్ సెట్టింగ్‌లు > యాప్‌లు > BillKarta > నోటిఫికేషన్లలో ఆన్ చేయండి.", "BillKarta ಅಧಿಸೂಚನೆಗಳು ಆಫ್ ಆಗಿವೆ. ಫೋನ್ ಸೆಟ್ಟಿಂಗ್ಸ್ > ಆ್ಯಪ್ಸ್ > BillKarta > ಅಧಿಸೂಚನೆಗಳಲ್ಲಿ ಆನ್ ಮಾಡಿ."],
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

BELL = '<svg viewBox="0 0 24 24"><path d="M6 16v-4.5a6 6 0 0112 0V16l1.5 2h-15L6 16zM10 20.5a2 2 0 004 0"/></svg>'
REM = '''<div class="card" id="remcard" hidden><!-- BK-REM -->
    <h2 class="ratesh"><span class="ratesh-ic" aria-hidden="true">%s</span><span class="ratesh-t">Daily Reminder</span></h2>
    <label class="rem-row" for="rem-on"><span>Remind me to save my duty every day</span><input type="checkbox" id="rem-on" role="switch"></label>
    <label class="lbl" for="rem-time">Reminder time</label>
    <input type="time" class="name" id="rem-time" value="20:00">
    <button type="button" class="btn ghost" id="rem-test">Send test reminder now</button>
    <p class="msg" id="rem-msg" role="status" aria-live="polite"></p>
  </div>
''' % BELL
# inside Settings, right before the Backup card
rep('<div class="card" id="bkcard">', REM + '<div class="card" id="bkcard">')

CSS = '''
/* BK-REM */
#remcard{--tint:#ffe9c7}
.rem-row{display:flex;align-items:center;justify-content:space-between;gap:1rem;font-weight:600;margin-bottom:.9rem}
.rem-row input{appearance:none;-webkit-appearance:none;width:52px;height:30px;flex:none;border-radius:999px;background:#c9c3dd;position:relative;cursor:pointer;transition:background .2s;margin:0}
.rem-row input::after{content:"";position:absolute;top:3px;left:3px;width:24px;height:24px;border-radius:50%;background:#fff;box-shadow:0 1px 3px rgba(0,0,0,.35);transition:transform .2s}
.rem-row input:checked{background:#16a34a}.rem-row input:checked::after{transform:translateX(22px)}
#remcard .btn{width:100%;margin-top:.8rem}
'''
rep("</head>", "<style>" + CSS + "</style></head>")

JS = r'''
  /* BK-REM: daily reminder to save duty */
  var remBridge = (typeof window.AndroidBridge !== 'undefined' && window.AndroidBridge && window.AndroidBridge.setReminder);
  var remOn = document.getElementById('rem-on'), remTime = document.getElementById('rem-time'), remMsg = document.getElementById('rem-msg'), remCard = document.getElementById('remcard'), remTest = document.getElementById('rem-test'), remLang = null;
  function remLoad(){ try { var r = JSON.parse(localStorage.getItem('bk.rem.v1')); if (r && /^\d\d:\d\d$/.test(r.t)) return {on: !!r.on, t: r.t}; } catch (err) {} return {on: false, t: '20:00'}; }
  function remSave(){ try { localStorage.setItem('bk.rem.v1', JSON.stringify({on: remOn.checked, t: remTime.value || '20:00'})); } catch (err) {} }
  function t12(v){ var a = v.split(':'), h = +a[0]; return ((h % 12) || 12) + ':' + a[1] + ' ' + (h < 12 ? 'AM' : 'PM'); }
  function remText(st){
    if (st === 'perm') return S('Please allow notifications for BillKarta to get the reminder.');
    if (st === 'blocked') return S('Notifications are blocked for BillKarta. Turn them on in phone Settings > Apps > BillKarta > Notifications.');
    return remOn.checked ? S('Reminder is on. You will get a notification every day at {t}.').split('{t}').join(t12(remTime.value || '20:00')) : S('Reminder is off.');
  }
  function remShow(st){ remMsg.textContent = remText(st); remMsg.className = 'msg' + (st === 'perm' || st === 'blocked' ? ' err' : ''); }
  function remPush(){
    var t = (remTime.value || '20:00').split(':'), st = 'off';
    try { st = window.AndroidBridge.setReminder(remOn.checked, +t[0], +t[1], S("Save today's duty"), S("Add today's duty in BillKarta before you forget.")); } catch (err) {}
    remShow(st); return st;
  }
  if (remBridge && remCard) {
    remCard.hidden = false;
    var rs0 = remLoad(); remOn.checked = rs0.on; remTime.value = rs0.t; remShow('');
    remLang = lang; if (remOn.checked) remPush();
    remOn.addEventListener('change', function(){ remSave(); remPush(); });
    remTime.addEventListener('change', function(){ remSave(); if (remOn.checked) remPush(); else remShow(''); });
    remTest.addEventListener('click', function(){
      var st = 'off';
      try { st = window.AndroidBridge.testReminder(S("Save today's duty"), S("Add today's duty in BillKarta before you forget.")); } catch (err) {}
      if (st === 'ok') { remMsg.textContent = ''; } else { remShow(st); }
    });
    document.addEventListener('visibilitychange', function(){
      if (document.hidden || !remOn.checked) return;
      try { remShow(window.AndroidBridge.reminderStatus()); } catch (err) {}
    });
    setInterval(function(){ if (remLang !== lang) { remLang = lang; if (remOn.checked) remPush(); } }, 1500);
  }
'''
rep("  loadLang();\n  applyStatic();", JS + "  loadLang();\n  applyStatic();")
open(fp, "w", encoding="utf-8").write(f)
print("reminder: patched")
