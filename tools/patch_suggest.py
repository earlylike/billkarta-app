#!/usr/bin/env python3
"""Location suggestions on Personal (Work), Duty Manager (forall) and Senior Manager (mom).
Shows only places the person already saved, matching what they type, in a card ABOVE the Location box (names only).
Replaces the browser's own <datalist> dropdown."""
import os, sys
root = sys.argv[1]
SRC = {
    "Work": "function(){var a=[];try{(JSON.parse(localStorage.getItem('dutyEntries'))||[]).forEach(function(e){if(e&&e.location)a.push(String(e.location))})}catch(x){}return a}",
    "forall": "function(){var a=[];try{((JSON.parse(localStorage.getItem('dutylog.v1'))||{}).records||[]).forEach(function(r){if(r&&r.loc)a.push(String(r.loc))})}catch(x){}return a}",
    "mom": "function(){var a=[];try{((JSON.parse(localStorage.getItem('momlog.v1'))||{}).records||[]).forEach(function(r){if(r&&r.loc)a.push(String(r.loc))})}catch(x){}return a}",
}
JS = r"""<script>/* BK-SUGGEST */
(function(){
  var inp=document.getElementById('loc'); if(!inp) return;
  var src=__SRC__;
  var box=document.createElement('div'); box.setAttribute('role','listbox');
  box.style.cssText='position:absolute;left:0;right:0;z-index:50;background:#fff;border-radius:18px;box-shadow:0 -8px 28px rgba(20,12,60,.35);border:2px solid #4338ca;overflow:hidden;display:none';
  var par=inp.parentElement; if(getComputedStyle(par).position==='static') par.style.position='relative';
  par.appendChild(box);
  function hide(){ box.style.display='none'; inp.style.borderColor=''; }
  function esc(s){ return s.replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]}); }
  function show(){
    var q=inp.value.trim(); if(!q){ hide(); return; }
    var ql=q.toLowerCase(), count={}, name={};
    src().forEach(function(l){ var t=l.trim(), k=t.toLowerCase(); if(!t) return; count[k]=(count[k]||0)+1; if(!name[k]) name[k]=t; });
    var list=Object.keys(count).filter(function(k){ return k.indexOf(ql)===0 && k!==ql; })
      .sort(function(a,b){ return count[b]-count[a] || (name[a]<name[b]?-1:1); }).slice(0,5);
    if(!list.length){ hide(); return; }
    box.innerHTML=list.map(function(k,i){ var n=name[k];
      return '<div role="option" data-v="'+esc(n)+'" style="padding:.85rem 1.1rem;'+(i?'border-top:1px solid #eee;':'')+'color:#1b1608;font-size:1rem;line-height:1.3;cursor:pointer"><b style="color:#4338ca;font-weight:800">'+esc(n.slice(0,q.length))+'</b>'+esc(n.slice(q.length))+'</div>'; }).join('');
    box.style.bottom=(par.offsetHeight-inp.offsetTop+6)+'px';
    box.style.display='block'; inp.style.borderColor='#4338ca';
  }
  function pick(e){
    var t=e.target.closest('[data-v]'); if(!t) return;
    e.preventDefault(); inp.value=t.getAttribute('data-v'); hide();
    inp.dispatchEvent(new Event('input',{bubbles:true})); inp.dispatchEvent(new Event('change',{bubbles:true}));
  }
  box.addEventListener('mousedown',pick); box.addEventListener('touchstart',pick,{passive:false});
  inp.addEventListener('input',show); inp.addEventListener('focus',show);
  inp.addEventListener('blur',function(){ setTimeout(hide,200); });
  inp.addEventListener('keydown',function(e){ if(e.key==='Escape') hide(); });
})();
</script>
"""
for page, src in SRC.items():
    fp = os.path.join(root, page, "index.html")
    f = open(fp, encoding="utf-8").read()
    if "BK-SUGGEST" in f:
        print("suggest: already patched", page); continue
    for a, b in (('id="loc" list="locs"', 'id="loc"'), ('id="eloc" list="locs"', 'id="eloc"')):
        f = f.replace(a, b)
    i = f.rindex("</body>")
    f = f[:i] + JS.replace("__SRC__", src) + f[i:]
    open(fp, "w", encoding="utf-8").write(f)
    print("suggest: patched", page)
