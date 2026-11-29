#!/usr/bin/env python3
"""Help guide (Personal first): front-page '?' + How-to card + Personal guide, Personal-page '?', first-time guide, Start-here hints. Idempotent."""
import os, sys, json
OUT = sys.argv[1]
T = {
 "en": dict(SET="Settings",DUTY="Duty",ADV="Advance",SD="Save duty",SN="Save name",MD="My Daily Payment",PDF="Generate PDF",FULL="Full day",HALF="Half day",TB="Total Bill"),
 "hi": dict(SET="सेटिंग्स",DUTY="ड्यूटी",ADV="एडवांस",SD="ड्यूटी सेव करें",SN="नाम सेव करें",MD="मेरा दैनिक भुगतान",PDF="PDF बनाएँ",FULL="पूरा दिन",HALF="आधा दिन",TB="कुल बिल"),
 "mr": dict(SET="सेटिंग्ज",DUTY="ड्युटी",ADV="उचल",SD="ड्युटी जतन करा",SN="नाव जतन करा",MD="माझे दैनिक पेमेंट",PDF="PDF तयार करा",FULL="पूर्ण दिवस",HALF="अर्धा दिवस",TB="एकूण बिल"),
 "gu": dict(SET="સેટિંગ્સ",DUTY="ડ્યુટી",ADV="એડવાન્સ",SD="ડ્યુટી સાચવો",SN="નામ સાચવો",MD="મારી દૈનિક ચુકવણી",PDF="PDF બનાવો",FULL="પૂરો દિવસ",HALF="અડધો દિવસ",TB="કુલ બિલ"),
 "pa": dict(SET="ਸੈਟਿੰਗਾਂ",DUTY="ਡਿਊਟੀ",ADV="ਐਡਵਾਂਸ",SD="ਡਿਊਟੀ ਸੰਭਾਲੋ",SN="ਨਾਂ ਸੰਭਾਲੋ",MD="ਮੇਰਾ ਰੋਜ਼ਾਨਾ ਭੁਗਤਾਨ",PDF="PDF ਬਣਾਓ",FULL="ਪੂਰਾ ਦਿਨ",HALF="ਅੱਧਾ ਦਿਨ",TB="ਕੁੱਲ ਬਿੱਲ"),
 "ta": dict(SET="அமைப்புகள்",DUTY="பணி",ADV="முன்பணம்",SD="பணியைச் சேமி",SN="பெயரைச் சேமி",MD="என் தினசரி கட்டணம்",PDF="PDF உருவாக்கு",FULL="முழு நாள்",HALF="அரை நாள்",TB="மொத்த பில்"),
 "te": dict(SET="సెట్టింగ్‌లు",DUTY="డ్యూటీ",ADV="అడ్వాన్స్",SD="డ్యూటీ సేవ్ చేయండి",SN="పేరు సేవ్ చేయండి",MD="నా రోజువారీ చెల్లింపు",PDF="PDF సృష్టించండి",FULL="పూర్తి రోజు",HALF="అర్ధ రోజు",TB="మొత్తం బిల్లు"),
 "kn": dict(SET="ಸೆಟ್ಟಿಂಗ್‌ಗಳು",DUTY="ಡ್ಯೂಟಿ",ADV="ಅಡ್ವಾನ್ಸ್",SD="ಡ್ಯೂಟಿ ಉಳಿಸಿ",SN="ಹೆಸರು ಉಳಿಸಿ",MD="ನನ್ನ ದೈನಂದಿನ ಪಾವತಿ",PDF="PDF ರಚಿಸಿ",FULL="ಪೂರ್ಣ ದಿನ",HALF="ಅರ್ಧ ದಿನ",TB="ಒಟ್ಟು ಬಿಲ್"),
}
K = ["t_how","t_pers","sub","row","s1","s2","s3","s4","got","open","back","h_set","h_duty"]
S = {
 "en": ["How to use BillKarta","How to use Personal","For your own duty and pay","Your own work. Save your name, add duty daily, see your bill and PDF.",
  "Open <b>{SET}</b>. Save your <b>name</b> and your <b>daily payment</b> ({HALF}, {FULL}).",
  "In the <b>{DUTY}</b> tab pick the date, {FULL} or {HALF} and tap <b>{SD}</b>.",
  "Took money in advance? Add it in the <b>{ADV}</b> tab.",
  "See your <b>{TB}</b> and tap <b>{PDF}</b> to share it.",
  "Got it","Open Personal","← Back",
  "\U0001F44B <b>Start here:</b> type your name and tap <b>{SN}</b>. Then set <b>{MD}</b> and go back to the <b>{DUTY}</b> tab.",
  "<b>Step 1:</b> open <b>{SET}</b> and save your name.<br><b>Step 2:</b> pick the date, {FULL} or {HALF}, then tap <b>{SD}</b>."],
 "hi": ["BillKarta कैसे इस्तेमाल करें","Personal कैसे इस्तेमाल करें","अपनी ड्यूटी और कमाई के लिए","आपका अपना काम। नाम सेव करें, रोज़ ड्यूटी जोड़ें, बिल और PDF देखें।",
  "<b>{SET}</b> खोलें। अपना <b>नाम</b> और <b>दैनिक भुगतान</b> ({HALF}, {FULL}) सेव करें।",
  "<b>{DUTY}</b> टैब में तारीख, {FULL} या {HALF} चुनें और <b>{SD}</b> दबाएँ।",
  "एडवांस पैसे लिए? <b>{ADV}</b> टैब में जोड़ें।",
  "अपना <b>{TB}</b> देखें और शेयर करने के लिए <b>{PDF}</b> दबाएँ।",
  "ठीक है","Personal खोलें","← वापस",
  "\U0001F44B <b>यहाँ से शुरू करें:</b> अपना नाम लिखें और <b>{SN}</b> दबाएँ। फिर <b>{MD}</b> सेट करें और <b>{DUTY}</b> टैब पर जाएँ।",
  "<b>स्टेप 1:</b> <b>{SET}</b> खोलकर अपना नाम सेव करें।<br><b>स्टेप 2:</b> तारीख, {FULL} या {HALF} चुनें, फिर <b>{SD}</b> दबाएँ।"],
 "mr": ["BillKarta कसे वापरावे","Personal कसे वापरावे","तुमच्या स्वतःच्या ड्युटी आणि पगारासाठी","तुमचे स्वतःचे काम. नाव जतन करा, रोज ड्युटी जोडा, बिल आणि PDF पहा.",
  "<b>{SET}</b> उघडा. तुमचे <b>नाव</b> आणि <b>दैनिक पेमेंट</b> ({HALF}, {FULL}) जतन करा.",
  "<b>{DUTY}</b> टॅबमध्ये तारीख, {FULL} किंवा {HALF} निवडा आणि <b>{SD}</b> दाबा.",
  "आगाऊ पैसे घेतले? <b>{ADV}</b> टॅबमध्ये जोडा.",
  "तुमचे <b>{TB}</b> पहा आणि शेअर करण्यासाठी <b>{PDF}</b> दाबा.",
  "ठीक आहे","Personal उघडा","← मागे",
  "\U0001F44B <b>येथून सुरू करा:</b> तुमचे नाव लिहा आणि <b>{SN}</b> दाबा. मग <b>{MD}</b> ठरवा आणि <b>{DUTY}</b> टॅबवर जा.",
  "<b>पायरी 1:</b> <b>{SET}</b> उघडून तुमचे नाव जतन करा.<br><b>पायरी 2:</b> तारीख, {FULL} किंवा {HALF} निवडा, मग <b>{SD}</b> दाबा."],
 "gu": ["BillKarta કેવી રીતે વાપરવું","Personal કેવી રીતે વાપરવું","તમારી પોતાની ડ્યુટી અને પગાર માટે","તમારું પોતાનું કામ. નામ સાચવો, રોજ ડ્યુટી ઉમેરો, બિલ અને PDF જુઓ.",
  "<b>{SET}</b> ખોલો. તમારું <b>નામ</b> અને <b>દૈનિક ચુકવણી</b> ({HALF}, {FULL}) સાચવો.",
  "<b>{DUTY}</b> ટેબમાં તારીખ, {FULL} અથવા {HALF} પસંદ કરો અને <b>{SD}</b> દબાવો.",
  "એડવાન્સ પૈસા લીધા? <b>{ADV}</b> ટેબમાં ઉમેરો.",
  "તમારું <b>{TB}</b> જુઓ અને શેર કરવા <b>{PDF}</b> દબાવો.",
  "ઠીક છે","Personal ખોલો","← પાછળ",
  "\U0001F44B <b>અહીંથી શરૂ કરો:</b> તમારું નામ લખો અને <b>{SN}</b> દબાવો. પછી <b>{MD}</b> સેટ કરો અને <b>{DUTY}</b> ટેબ પર જાઓ.",
  "<b>પગલું 1:</b> <b>{SET}</b> ખોલી તમારું નામ સાચવો.<br><b>પગલું 2:</b> તારીખ, {FULL} અથવા {HALF} પસંદ કરો, પછી <b>{SD}</b> દબાવો."],
 "pa": ["BillKarta ਕਿਵੇਂ ਵਰਤੀਏ","Personal ਕਿਵੇਂ ਵਰਤੀਏ","ਤੁਹਾਡੀ ਆਪਣੀ ਡਿਊਟੀ ਅਤੇ ਕਮਾਈ ਲਈ","ਤੁਹਾਡਾ ਆਪਣਾ ਕੰਮ। ਨਾਂ ਸੰਭਾਲੋ, ਰੋਜ਼ ਡਿਊਟੀ ਜੋੜੋ, ਬਿੱਲ ਅਤੇ PDF ਵੇਖੋ।",
  "<b>{SET}</b> ਖੋਲ੍ਹੋ। ਆਪਣਾ <b>ਨਾਂ</b> ਅਤੇ <b>ਰੋਜ਼ਾਨਾ ਭੁਗਤਾਨ</b> ({HALF}, {FULL}) ਸੰਭਾਲੋ।",
  "<b>{DUTY}</b> ਟੈਬ ਵਿੱਚ ਤਾਰੀਖ, {FULL} ਜਾਂ {HALF} ਚੁਣੋ ਅਤੇ <b>{SD}</b> ਦਬਾਓ।",
  "ਐਡਵਾਂਸ ਪੈਸੇ ਲਏ? <b>{ADV}</b> ਟੈਬ ਵਿੱਚ ਜੋੜੋ।",
  "ਆਪਣਾ <b>{TB}</b> ਵੇਖੋ ਅਤੇ ਸਾਂਝਾ ਕਰਨ ਲਈ <b>{PDF}</b> ਦਬਾਓ।",
  "ਠੀਕ ਹੈ","Personal ਖੋਲ੍ਹੋ","← ਪਿੱਛੇ",
  "\U0001F44B <b>ਇੱਥੋਂ ਸ਼ੁਰੂ ਕਰੋ:</b> ਆਪਣਾ ਨਾਂ ਲਿਖੋ ਅਤੇ <b>{SN}</b> ਦਬਾਓ। ਫਿਰ <b>{MD}</b> ਸੈੱਟ ਕਰੋ ਅਤੇ <b>{DUTY}</b> ਟੈਬ 'ਤੇ ਜਾਓ।",
  "<b>ਪਹਿਲਾ ਕਦਮ:</b> <b>{SET}</b> ਖੋਲ੍ਹ ਕੇ ਆਪਣਾ ਨਾਂ ਸੰਭਾਲੋ।<br><b>ਦੂਜਾ ਕਦਮ:</b> ਤਾਰੀਖ, {FULL} ਜਾਂ {HALF} ਚੁਣੋ, ਫਿਰ <b>{SD}</b> ਦਬਾਓ।"],
 "ta": ["BillKarta-வை எப்படி பயன்படுத்துவது","Personal-ஐ எப்படி பயன்படுத்துவது","உங்கள் சொந்த பணி மற்றும் சம்பளத்திற்கு","உங்கள் சொந்த வேலை. பெயரைச் சேமித்து, தினமும் பணி சேர்த்து, பில் மற்றும் PDF பாருங்கள்.",
  "<b>{SET}</b> திறக்கவும். உங்கள் <b>பெயர்</b> மற்றும் <b>தினசரி கட்டணத்தை</b> ({HALF}, {FULL}) சேமிக்கவும்.",
  "<b>{DUTY}</b> தாவலில் தேதி, {FULL} அல்லது {HALF} தேர்ந்தெடுத்து <b>{SD}</b> அழுத்தவும்.",
  "முன்பணம் வாங்கினீர்களா? <b>{ADV}</b> தாவலில் சேர்க்கவும்.",
  "உங்கள் <b>{TB}</b> பார்த்து, பகிர <b>{PDF}</b> அழுத்தவும்.",
  "சரி","Personal திற","← பின்",
  "\U0001F44B <b>இங்கே தொடங்குங்கள்:</b> உங்கள் பெயரை எழுதி <b>{SN}</b> அழுத்தவும். பிறகு <b>{MD}</b> அமைத்து <b>{DUTY}</b> தாவலுக்குச் செல்லவும்.",
  "<b>படி 1:</b> <b>{SET}</b> திறந்து உங்கள் பெயரைச் சேமிக்கவும்.<br><b>படி 2:</b> தேதி, {FULL} அல்லது {HALF} தேர்ந்தெடுத்து <b>{SD}</b> அழுத்தவும்."],
 "te": ["BillKarta ఎలా వాడాలి","Personal ఎలా వాడాలి","మీ స్వంత డ్యూటీ మరియు జీతం కోసం","మీ స్వంత పని. పేరు సేవ్ చేసి, రోజూ డ్యూటీ జోడించి, బిల్లు మరియు PDF చూడండి.",
  "<b>{SET}</b> తెరవండి. మీ <b>పేరు</b> మరియు <b>రోజువారీ చెల్లింపు</b> ({HALF}, {FULL}) సేవ్ చేయండి.",
  "<b>{DUTY}</b> ట్యాబ్‌లో తేదీ, {FULL} లేదా {HALF} ఎంచుకుని <b>{SD}</b> నొక్కండి.",
  "అడ్వాన్స్ డబ్బు తీసుకున్నారా? <b>{ADV}</b> ట్యాబ్‌లో జోడించండి.",
  "మీ <b>{TB}</b> చూడండి, షేర్ చేయడానికి <b>{PDF}</b> నొక్కండి.",
  "సరే","Personal తెరవండి","← వెనుకకు",
  "\U0001F44B <b>ఇక్కడ ప్రారంభించండి:</b> మీ పేరు రాసి <b>{SN}</b> నొక్కండి. తర్వాత <b>{MD}</b> సెట్ చేసి <b>{DUTY}</b> ట్యాబ్‌కు వెళ్లండి.",
  "<b>దశ 1:</b> <b>{SET}</b> తెరిచి మీ పేరు సేవ్ చేయండి.<br><b>దశ 2:</b> తేదీ, {FULL} లేదా {HALF} ఎంచుకుని <b>{SD}</b> నొక్కండి."],
 "kn": ["BillKarta ಹೇಗೆ ಬಳಸುವುದು","Personal ಹೇಗೆ ಬಳಸುವುದು","ನಿಮ್ಮ ಸ್ವಂತ ಡ್ಯೂಟಿ ಮತ್ತು ಸಂಬಳಕ್ಕಾಗಿ","ನಿಮ್ಮ ಸ್ವಂತ ಕೆಲಸ. ಹೆಸರು ಉಳಿಸಿ, ಪ್ರತಿದಿನ ಡ್ಯೂಟಿ ಸೇರಿಸಿ, ಬಿಲ್ ಮತ್ತು PDF ನೋಡಿ.",
  "<b>{SET}</b> ತೆರೆಯಿರಿ. ನಿಮ್ಮ <b>ಹೆಸರು</b> ಮತ್ತು <b>ದೈನಂದಿನ ಪಾವತಿ</b> ({HALF}, {FULL}) ಉಳಿಸಿ.",
  "<b>{DUTY}</b> ಟ್ಯಾಬ್‌ನಲ್ಲಿ ದಿನಾಂಕ, {FULL} ಅಥವಾ {HALF} ಆಯ್ಕೆ ಮಾಡಿ <b>{SD}</b> ಒತ್ತಿ.",
  "ಮುಂಗಡ ಹಣ ತೆಗೆದುಕೊಂಡಿದ್ದೀರಾ? <b>{ADV}</b> ಟ್ಯಾಬ್‌ನಲ್ಲಿ ಸೇರಿಸಿ.",
  "ನಿಮ್ಮ <b>{TB}</b> ನೋಡಿ, ಹಂಚಿಕೊಳ್ಳಲು <b>{PDF}</b> ಒತ್ತಿ.",
  "ಸರಿ","Personal ತೆರೆಯಿರಿ","← ಹಿಂದೆ",
  "\U0001F44B <b>ಇಲ್ಲಿಂದ ಪ್ರಾರಂಭಿಸಿ:</b> ನಿಮ್ಮ ಹೆಸರು ಬರೆದು <b>{SN}</b> ಒತ್ತಿ. ನಂತರ <b>{MD}</b> ಹೊಂದಿಸಿ ಮತ್ತು <b>{DUTY}</b> ಟ್ಯಾಬ್‌ಗೆ ಹೋಗಿ.",
  "<b>ಹಂತ 1:</b> <b>{SET}</b> ತೆರೆದು ನಿಮ್ಮ ಹೆಸರು ಉಳಿಸಿ.<br><b>ಹಂತ 2:</b> ದಿನಾಂಕ, {FULL} ಅಥವಾ {HALF} ಆಯ್ಕೆ ಮಾಡಿ, ನಂತರ <b>{SD}</b> ಒತ್ತಿ."],
}
D = {}
for lg, vals in S.items():
    assert len(vals) == len(K), lg
    D[lg] = {k: v for k, v in zip(K, vals)}
    for k in K:
        for a, b in T[lg].items():
            D[lg][k] = D[lg][k].replace("{%s}" % a, b)
DJ = json.dumps(D, ensure_ascii=False).replace("</", "<\\/")

COMMON = r"""
var D=%s;
function L(){var l='en';try{l=localStorage.getItem('dutylog.lang')||'en'}catch(e){}return D[l]||D.en}
function ST(){if(document.getElementById('bkhs'))return;var s=document.createElement('style');s.id='bkhs';s.textContent='.bkhq{position:absolute;z-index:30;width:32px;height:32px;border-radius:50%%;border:1px solid rgba(244,213,141,.8);background:rgba(20,17,10,.78);color:#f4d58d;font:700 16px Poppins,system-ui,sans-serif;padding:0;display:grid;place-items:center;cursor:pointer;-webkit-tap-highlight-color:transparent}.bkhq::after{content:"";position:absolute;inset:-8px}.bkhov{position:fixed;inset:0;z-index:99990;background:rgba(0,0,0,.72);display:grid;place-items:center;font-family:Poppins,system-ui,sans-serif;padding:14px}.bkhc{width:100%%;max-width:340px;max-height:92vh;overflow:auto;background:#fff8e6;border-radius:26px;padding:20px 18px 18px;color:#1b1608;box-shadow:0 20px 60px rgba(0,0,0,.5)}.bkhbar{display:flex;justify-content:space-between;align-items:center;margin-bottom:10px;min-height:30px}.bkhb{font-weight:600;font-size:14px;color:#8a6a20;background:none;border:0;padding:6px 2px;font-family:inherit}.bkhx{width:30px;height:30px;border-radius:50%%;background:#efe3c4;border:0;font-weight:700;font-size:14px;color:#1b1608}.bkhh{text-align:center;margin-bottom:12px}.bkhh .e{font-size:42px}.bkhh h3{margin:4px 0 2px;font-size:20px;font-weight:700}.bkhh p{margin:0;font-size:12.5px;color:#6a5a38}.bkhs{display:flex;gap:12px;align-items:flex-start;margin-bottom:12px}.bkhn{width:30px;height:30px;border-radius:50%%;background:linear-gradient(135deg,#f4d58d,#d4a03c);display:grid;place-items:center;font-weight:700;font-size:14px;flex:none}.bkht{font-size:14px;line-height:1.5;color:#3d321a;padding-top:3px}.bkhr{display:flex;gap:12px;align-items:flex-start;width:100%%;text-align:left;padding:11px 12px;border-radius:16px;background:#fff;margin-bottom:9px;border:1px solid #eadcb5;font-family:inherit;cursor:pointer}.bkhr .i{font-size:26px;width:40px;height:40px;border-radius:12px;background:#f6ead0;display:grid;place-items:center;flex:none}.bkhr b{display:block;font-size:14.5px;color:#1b1608}.bkhr span{display:block;font-size:12.5px;line-height:1.45;color:#5a4d30;margin-top:2px}.bkhg{display:block;width:100%%;margin-top:12px;padding:13px;border-radius:14px;border:0;background:linear-gradient(135deg,#f4d58d,#d4a03c);font:700 14px Poppins,system-ui,sans-serif;color:#1b1608;text-align:center}.bkhint{margin:10px 0 14px;padding:12px 14px;border-radius:16px;background:#fff3cf;border:1.5px dashed #d4962a;color:#4a3300;font:500 13px/1.5 Poppins,system-ui,sans-serif}';document.head.appendChild(s)}
function E(t,c,h){var e=document.createElement(t);if(c)e.className=c;if(h!=null)e.innerHTML=h;return e}
function personalCard(ov,onBack,onOpen){var d=L(),c=ov.querySelector('.bkhc');c.innerHTML='';var bar=E('div','bkhbar');
 var left=E('div');if(onBack){var b=E('button','bkhb',d.back);b.type='button';b.onclick=onBack;left.appendChild(b)}bar.appendChild(left);
 var x=E('button','bkhx','✕');x.type='button';x.setAttribute('aria-label','Close');x.onclick=function(){close(ov)};bar.appendChild(x);c.appendChild(bar);
 c.appendChild(E('div','bkhh','<div class="e">👤</div><h3>'+d.t_pers+'</h3><p>'+d.sub+'</p>'));
 ['s1','s2','s3','s4'].forEach(function(k,i){c.appendChild(E('div','bkhs','<div class="bkhn">'+(i+1)+'</div><div class="bkht">'+d[k]+'</div>'))});
 var g=E('button','bkhg',onOpen?d.open:d.got);g.type='button';g.onclick=function(){close(ov);if(onOpen)onOpen()};c.appendChild(g)}
function close(ov){if(ov&&ov.parentNode)ov.parentNode.removeChild(ov);if(ov&&ov._cb)ov._cb()}
function mk(cb){ST();var ov=E('div','bkhov');ov.appendChild(E('div','bkhc'));ov._cb=cb;ov.addEventListener('click',function(e){if(e.target===ov)close(ov)});document.body.appendChild(ov);return ov}
"""

FRONT = r"""<script>/* BK-HELP */
(function(){try{
""" + COMMON + r"""
function openPersonal(){location.href='../Work/index.html'}
function howto(cb){var ov=mk(cb);function list(){var d=L(),c=ov.querySelector('.bkhc');c.innerHTML='';var bar=E('div','bkhbar','<div style="font-weight:700;font-size:19px">'+d.t_how+'</div>');
 var x=E('button','bkhx','✕');x.type='button';x.onclick=function(){close(ov)};bar.appendChild(x);c.appendChild(bar);
 var r=E('button','bkhr','<div class="i">👤</div><div><b>Personal</b><span>'+d.row+'</span></div>');r.type='button';r.onclick=function(){personalCard(ov,list,openPersonal)};c.appendChild(r);
 var g=E('button','bkhg',d.got);g.type='button';g.onclick=function(){close(ov)};c.appendChild(g)}
 list()}
var b=E('button','bkhq','?');b.type='button';b.setAttribute('aria-label','Help');b.style.cssText='position:fixed;top:12px;left:12px;z-index:20';b.onclick=function(){howto()};document.body.appendChild(b);ST();
var seen=0;try{seen=localStorage.getItem('bk.help.v1')}catch(e){}
if(!seen){var old=0;try{['dutylog.v1','momlog.v1','dutyName','dutyRates','dutyPhone','dutylog.mname'].forEach(function(k){if(localStorage.getItem(k))old=1})}catch(e){}
 try{localStorage.setItem('bk.help.v1','1')}catch(e){}
 if(!old)setTimeout(function(){var ov=document.getElementById('bkLangOv');if(ov&&ov.classList.contains('show')){var t=setInterval(function(){if(!ov.classList.contains('show')){clearInterval(t);setTimeout(function(){howto()},300)}},400)}else howto()},500)}
}catch(e){}})();
</script>"""

WORK = r"""<script>/* BK-HELP */
(function(){try{
""" + COMMON + r"""
function named(){try{return !!(localStorage.getItem('dutyName')||'').trim()}catch(e){return false}}
var hero=document.querySelector('header.hero .hero-in')||document.querySelector('header.hero');
if(hero){if(getComputedStyle(hero).position==='static')hero.style.position='relative';var b=E('button','bkhq','?');b.type='button';b.setAttribute('aria-label','Help');b.style.cssText='top:50%;right:.8rem;transform:translateY(-50%);pointer-events:auto';b.onclick=function(){var ov=mk();personalCard(ov,null,null)};hero.appendChild(b);ST()}
var h1=null,h2=null;
function hints(){var d=L();
 if(named()){if(h1&&h1.parentNode)h1.parentNode.removeChild(h1);if(h2&&h2.parentNode)h2.parentNode.removeChild(h2);h1=h2=null;return}
 var a=document.getElementById('addh'),m=document.getElementById('mycard');
 if(a&&!h1){h1=E('div','bkhint');a.insertAdjacentElement('afterend',h1)}
 if(m&&!h2){h2=E('div','bkhint');m.parentNode.insertBefore(h2,m)}
 if(h1)h1.innerHTML=d.h_duty;if(h2)h2.innerHTML=d.h_set}
ST();hints();
setTimeout(function(){try{var nm=named(),tb=document.querySelector('.tab[data-tab="'+(nm?'duty':'set')+'"]');if(tb)tb.click();
 var el=nm?(document.getElementById('addh')||{}).parentElement:document.getElementById('mycard');if(nm&&el&&!el.classList.contains('card'))el=document.getElementById('addh').closest('.card');
 if(el){el.style.animationIterationCount=nm?'2':'3';el.classList.remove('mcflash');void el.offsetWidth;el.classList.add('mcflash');setTimeout(function(){el.classList.remove('mcflash');el.style.animationIterationCount=''},2600)}}catch(e){}},400);
document.addEventListener('click',function(){setTimeout(hints,80)},true);
document.addEventListener('input',function(){setTimeout(hints,80)},true);
}catch(e){}})();
</script>"""

def patch(path, block, anchor):
    f = open(path, encoding="utf-8").read()
    if "BK-HELP" in f:
        print("help: already patched", path); return
    assert f.count(anchor) == 1, (path, f.count(anchor))
    f = f.replace(anchor, block.replace("%s", DJ, 1) .replace("%%", "%") + anchor)
    open(path, "w", encoding="utf-8").write(f)
    print("help: patched", path)

patch(os.path.join(OUT, "frontpage", "index.html"), FRONT, "</body>")
patch(os.path.join(OUT, "Work", "index.html"), WORK, "</body>")
