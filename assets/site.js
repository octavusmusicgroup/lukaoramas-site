var omgLS={get:function(k){try{return localStorage.getItem(k)}catch(e){return null}},set:function(k,v){try{localStorage.setItem(k,v)}catch(e){}}};
(function(){
  var b=document.getElementById('burger'),m=document.getElementById('mnav');
  if(b&&m){b.addEventListener('click',function(){var o=m.classList.toggle('open');b.setAttribute('aria-expanded',o)});}
  var els=document.querySelectorAll('.rv');
  if('IntersectionObserver' in window){
    var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{threshold:.1,rootMargin:'0px 0px -30px 0px'});
    els.forEach(function(el,i){el.style.transitionDelay=(i%4)*70+'ms';io.observe(el)});
  } else els.forEach(function(el){el.classList.add('in')});
  var mail=/^[^\s@]+@[^\s@]+\.[^\s@]+$/;
  var LANG=(document.documentElement.lang||'pt').slice(0,2), T0=Date.now();
  var LIVE=/(^|\.)lukaoramas\.com$|\.vercel\.app$/.test(location.hostname);var I=window.LOI18N||{};
  function labelOf(el){var l=el.id&&document.querySelector('label[for="'+el.id+'"]');var t=(l?l.textContent:(el.getAttribute('aria-label')||el.placeholder||el.id||'')).replace(/\s*\*$/,'').trim();return t}
  function payload(f){
    var fields=[],email='',phone='',name='';
    f.querySelectorAll('input,select,textarea').forEach(function(el){
      if(el.type==='checkbox'||el.type==='hidden'||el.name==='website'||el.closest('.ccp'))return;
      var v=(el.value||'').trim();if(!v)return;
      if(el.type==='tel'){var cc=el.parentNode.querySelector('input[type=hidden]');v=((cc&&cc.value)||'')+' '+v;phone=v.replace(/[^\d+]/g,'')}
      if(el.type==='email')email=v;
      if(/nome|name/i.test(el.id)&&!name)name=v;
      fields.push([labelOf(el),v])});
    var m=f.querySelector('[data-consent=marketing]'),lg=f.querySelector('[data-consent=legal]');
    return {form:f.dataset.form||'form',lang:LANG,page:location.pathname,email:email,name:name,phone:phone,
      items:f.dataset.form==='order'?(window.loCartItems?window.loCartItems():[]):undefined,
      marketing:!!(m&&m.checked),legal:lg?lg.checked:true,fields:fields,
      website:(f.querySelector('input[name=website]')||{}).value||'',elapsed:Date.now()-T0};
  }
  window.omgSend=function(f){
    if(!LIVE)return Promise.resolve(true); /* pré-visualização: não envia */
    return fetch('/api/submit',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify(payload(f))})
      .then(function(r){if(r.ok)return true;return r.json().then(function(d){window.loLastErr=(d.error||r.status)+(d.detail?' · '+d.detail:'');return false},function(){window.loLastErr=String(r.status);return false})}).catch(function(e){window.loLastErr='network';return false});
  };
  function fail(f){var e=f.querySelector('.senderr');if(!e){e=document.createElement('p');e.className='senderr';f.appendChild(e)}
    e.textContent=(I.err||'Error')+(window.loLastErr?' ['+window.loLastErr+']':'')}
  function busy(f,on){var b=f.querySelector('button[type=submit]');if(!b)return;if(on){b.dataset.busy='1';b.disabled=true;b.style.opacity='.6'}else{delete b.dataset.busy;b.disabled=false;b.style.opacity=''}}
  document.querySelectorAll('form').forEach(function(f){var h=document.createElement('input');h.type='text';h.name='website';h.tabIndex=-1;h.autocomplete='off';h.className='hp';h.setAttribute('aria-hidden','true');f.appendChild(h)});
  document.querySelectorAll('form[data-lm]').forEach(function(f){
    f.addEventListener('submit',function(e){e.preventDefault();var i=f.querySelector('input[type=email]'),c=f.querySelector('input[type=checkbox][required]');
      i.classList.toggle('err',!mail.test(i.value));if(c)c.classList.toggle('err',!c.checked);
      if(!mail.test(i.value)){i.focus();return}if(c&&!c.checked){c.focus();return}
      busy(f,true);omgSend(f).then(function(ok){busy(f,false);if(!ok)return fail(f);
        omgLS.set('lo_nl','sub');var p=document.createElement('p');p.className='ok';p.textContent=f.dataset.lm||'Obrigado!';f.replaceWith(p)})});
  });
  document.querySelectorAll('form[data-contact]').forEach(function(f){
    f.addEventListener('submit',function(e){e.preventDefault();var ok=true;
      f.querySelectorAll('[required]').forEach(function(x){var bad=x.type==='checkbox'?!x.checked:(x.type==='email'?!mail.test(x.value):!x.value.trim());x.classList.toggle('err',bad);if(bad&&ok){ok=false;x.focus()}});
      if(!ok)return;
      busy(f,true);omgSend(f).then(function(sent){busy(f,false);if(!sent)return fail(f);
        var er=f.querySelector('.senderr');if(er)er.remove();
        var d=document.createElement('div');d.className='sent';
        d.innerHTML='<h3></h3><p></p>';d.querySelector('h3').textContent=f.dataset.title||'';d.querySelector('p').textContent=f.dataset.contact;
        if(f.closest('.modal,.drawer')){f.hidden=true;f.after(d);if(f.hasAttribute('data-nl'))omgLS.set('lo_nl','sub')}else{f.replaceWith(d);window.scrollTo({top:d.getBoundingClientRect().top+scrollY-120,behavior:'smooth'})}})});
  });
})();
/* ---- telefone com indicativo e bandeira ---- */
(function(){
  var RAW="AF93 AL355 DZ213 AS1684 AD376 AO244 AI1264 AG1268 AR54 AM374 AW297 AU61 AT43 AZ994 BS1242 BH973 BD880 BB1246 BY375 BE32 BZ501 BJ229 BM1441 BT975 BO591 BQ599 BA387 BW267 BR55 IO246 VG1284 BN673 BG359 BF226 BI257 KH855 CM237 CA1 CV238 KY1345 CF236 TD235 CL56 CN86 CO57 KM269 CG242 CD243 CK682 CR506 CI225 HR385 CU53 CW599 CY357 CZ420 DK45 DJ253 DM1767 DO1809 EC593 EG20 SV503 GQ240 ER291 EE372 SZ268 ET251 FK500 FO298 FJ679 FI358 AX358 FR33 GF594 PF689 GA241 GM220 GE995 DE49 GH233 GI350 GR30 GL299 GD1473 GP590 GU1671 GT502 GG44 GN224 GW245 GY592 HT509 HN504 HK852 HU36 IS354 IN91 ID62 IR98 IQ964 IE353 IM44 IL972 IT39 JM1876 JP81 JE44 JO962 KZ7 KE254 KI686 XK383 KW965 KG996 LA856 LV371 LB961 LS266 LR231 LY218 LI423 LT370 LU352 MO853 MG261 MW265 MY60 MV960 ML223 MT356 MH692 MQ596 MR222 MU230 YT262 MX52 FM691 MD373 MC377 MN976 ME382 MS1664 MA212 MZ258 MM95 NA264 NR674 NP977 NL31 NC687 NZ64 NI505 NE227 NG234 NU683 KP850 MK389 MP1670 NO47 OM968 PK92 PW680 PS970 PA507 PG675 PY595 PE51 PH63 PL48 PT351 PR1787 QA974 RE262 RO40 RU7 RW250 BL590 SH290 KN1869 LC1758 MF590 PM508 VC1784 WS685 SM378 ST239 SA966 SN221 RS381 SC248 SL232 SG65 SX1721 SK421 SI386 SB677 SO252 ZA27 KR82 SS211 ES34 LK94 SD249 SR597 SJ47 SE46 CH41 SY963 TW886 TJ992 TZ255 TH66 TL670 TG228 TK690 TO676 TT1868 TN216 TR90 TM993 TC1649 TV688 UG256 UA380 AE971 GB44 US1 UY598 UZ998 VU678 VA39 VE58 VN84 WF681 EH212 YE967 ZM260 ZW263";
  var TOP=["PT","IT","ES","FR","GB","US","CH","DE","BR","MX"];
  var lang=(document.documentElement.lang||"en").slice(0,2), L=false, I2=window.LOI18N||{};
  var names; try{names=new Intl.DisplayNames([document.documentElement.lang||"en"],{type:"region"})}catch(e){names=null}
  var flag=function(c){return String.fromCodePoint.apply(null,c.split("").map(function(x){return 127397+x.charCodeAt(0)}))};
  var list=RAW.split(" ").map(function(s){var c=s.slice(0,2);var n=c;try{n=names?names.of(c):c}catch(e){}return {c:c,d:"+"+s.slice(2),n:n,f:flag(c)}});
  var coll; try{coll=new Intl.Collator(lang)}catch(e){coll={compare:function(a,b){return a<b?-1:a>b?1:0}}}
  list.sort(function(a,b){return coll.compare(a.n,b.n)});
  var top=TOP.map(function(c){return list.filter(function(x){return x.c===c})[0]}).filter(Boolean);
  var ph=I2.search||"Search", none=I2.none||"—";
  document.querySelectorAll("[data-tel]").forEach(function(w,wi){
    var btn=w.querySelector(".cc"), hid=w.querySelector("input[type=hidden]");
    var panel=document.createElement("div");panel.className="ccp";panel.hidden=true;panel.setAttribute("role","dialog");
    var q=document.createElement("input");q.type="search";q.placeholder=ph;q.setAttribute("aria-label",ph);q.autocomplete="off";
    var ul=document.createElement("ul");ul.setAttribute("role","listbox");
    panel.appendChild(q);panel.appendChild(ul);w.appendChild(panel);
    function set(x){btn.innerHTML="";var f=document.createElement("span");f.className="fl";f.textContent=x.f;var d=document.createElement("span");d.textContent=x.d;btn.appendChild(f);btn.appendChild(d);btn.setAttribute("aria-label",x.n+" "+x.d);hid.value=x.d;w.dataset.c=x.c}
    function row(x){var li=document.createElement("li");li.setAttribute("role","option");li.tabIndex=-1;li.dataset.c=x.c;
      var f=document.createElement("span");f.className="fl";f.textContent=x.f;var n=document.createElement("span");n.className="nm";n.textContent=x.n;var d=document.createElement("span");d.className="dc";d.textContent=x.d;
      li.appendChild(f);li.appendChild(n);li.appendChild(d);if(x.c===w.dataset.c)li.setAttribute("aria-selected","true");
      li.addEventListener("click",function(){set(x);close();w.querySelector("input[type=tel]").focus()});
      li.addEventListener("keydown",function(e){if(e.key==="Enter"){e.preventDefault();li.click()}else if(e.key==="ArrowDown"&&li.nextElementSibling){e.preventDefault();li.nextElementSibling.focus()}else if(e.key==="ArrowUp"){e.preventDefault();(li.previousElementSibling&&li.previousElementSibling.tagName==="LI"?li.previousElementSibling:q).focus()}});
      return li}
    function render(){var v=q.value.trim().toLowerCase().replace(/^\+/,"");ul.innerHTML="";
      var src=v?list.filter(function(x){return x.n.toLowerCase().indexOf(v)>-1||x.d.slice(1).indexOf(v)===0||x.c.toLowerCase()===v}):top.concat([null]).concat(list);
      if(!src.length){var e=document.createElement("li");e.className="empty";e.textContent=none;ul.appendChild(e);return}
      src.forEach(function(x){if(x===null){var s=document.createElement("li");s.className="sep";s.setAttribute("aria-hidden","true");ul.appendChild(s)}else ul.appendChild(row(x))})}
    function open(){render();panel.hidden=false;btn.setAttribute("aria-expanded","true");q.value="";render();q.focus()}
    function close(){panel.hidden=true;btn.setAttribute("aria-expanded","false")}
    btn.addEventListener("click",function(){panel.hidden?open():close()});
    q.addEventListener("input",render);
    q.addEventListener("keydown",function(e){if(e.key==="ArrowDown"){var f=ul.querySelector("li[role=option]");if(f){e.preventDefault();f.focus()}}else if(e.key==="Enter"){e.preventDefault();var f2=ul.querySelector("li[role=option]");if(f2)f2.click()}});
    panel.addEventListener("keydown",function(e){if(e.key==="Escape"){close();btn.focus()}});
    document.addEventListener("click",function(e){if(!w.contains(e.target))close()});
    set(list.filter(function(x){return x.c===(w.dataset.default||"PT")})[0]);
  });
})();

/* ---- modais, cookies, newsletter, loja ---- */
(function(){
  var last=null;
  function open(m){if(!m)return;last=document.activeElement;m.hidden=false;document.documentElement.classList.add('lock');
    var f=m.querySelector('input:not([type=hidden]):not([disabled]),button.btn');setTimeout(function(){f&&f.focus()},60)}
  function close(m){if(!m||m.hidden)return;m.hidden=true;if(!document.querySelector('.modal:not([hidden])'))document.documentElement.classList.remove('lock');
    if(m.id==='nlmodal'&&omgLS.get('lo_nl')!=='sub')omgLS.set('lo_nl',String(Date.now()));if(last&&last.focus)last.focus()}
  window.omgModal={open:open,close:close};
  document.querySelectorAll('.modal').forEach(function(m){m.querySelectorAll('[data-close]').forEach(function(x){x.addEventListener('click',function(){close(m)})})});
  document.addEventListener('keydown',function(e){if(e.key==='Escape'){var ms=document.querySelectorAll('.modal:not([hidden])');if(ms.length)close(ms[ms.length-1])}});

  /* cookies */
  var bar=document.getElementById('cookiebar'),cm=document.getElementById('cookiemodal');
  var stored=null;try{stored=JSON.parse(omgLS.get('lo_consent')||'null')}catch(e){}
  window.omgConsent=stored;
  if(!stored&&bar)bar.hidden=false;
  function save(c){c.ts=Date.now();omgLS.set('lo_consent',JSON.stringify(c));window.omgConsent=c;if(bar)bar.hidden=true;close(cm);document.dispatchEvent(new CustomEvent('omg:consent',{detail:c}))}
  document.querySelectorAll('[data-cookie-open]').forEach(function(b){b.addEventListener('click',function(){
    var c=window.omgConsent||{};cm.querySelectorAll('[data-ck]').forEach(function(i){i.checked=!!c[i.dataset.ck]});open(cm)})});
  document.querySelectorAll('[data-cookie]').forEach(function(b){b.addEventListener('click',function(){
    var a=b.dataset.cookie,c={analytics:false,functional:false,marketing:false};
    if(a==='all')c={analytics:true,functional:true,marketing:true};
    if(a==='save')cm.querySelectorAll('[data-ck]').forEach(function(i){c[i.dataset.ck]=i.checked});
    save(c)})});

  /* newsletter 30 s */
  var nl=document.getElementById('nlmodal');
  /* sequência: loja ao 1 min, redes ao 2.º min, lista 22:22 aos 4 min; cada uma no máximo 1x por semana */
  var T0p=Date.now();
  function due(key,days){var v=omgLS.get(key);return !v||(v!=='sub'&&v!=='done'&&Date.now()-Number(v)>days*864e5)}
  function show(m,key,at){if(!m||!due(key,key==='lo_nl'?14:7))return;
    (function tryOpen(){var wait=at-(Date.now()-T0p);
      if(wait>0)return setTimeout(tryOpen,wait);
      if(document.querySelector('.modal:not([hidden])')||document.querySelector('#cookiebar:not([hidden])')||document.hidden)return setTimeout(tryOpen,5000);
      open(m);omgLS.set(key,String(Date.now()))})()}
  show(document.getElementById('storepop'),'lo_pop_store',60000);
  show(document.getElementById('socpop'),'lo_pop_soc',120000);
  if(nl&&!/(contact|store|list)(\.html)?$/.test(location.pathname))show(nl,'lo_nl',240000);
  document.querySelectorAll('.soc-big,#storepop .btn-aqua').forEach(function(a){a.addEventListener('click',function(){var m=a.closest('.modal');omgLS.set(m.id==='socpop'?'lo_pop_soc':'lo_pop_store','done')})});

})();
/* ---- botão de enviar só fica ativo com as caixas obrigatórias marcadas ---- */
(function(){
  document.querySelectorAll('form').forEach(function(f){
    var req=f.querySelectorAll('input[type=checkbox][required]'),btn=f.querySelector('button[type=submit]');
    if(!req.length||!btn)return;
    var L=(document.documentElement.lang||'pt').slice(0,2)==='pt';
    var hint=document.createElement('small');hint.className='needcheck';
    hint.textContent=(window.LOI18N||{}).need||'';
    btn.insertAdjacentElement('afterend',hint);
    function upd(){var ok=[].every.call(req,function(c){return c.checked});btn.disabled=!ok;btn.setAttribute('aria-disabled',String(!ok));hint.hidden=ok}
    req.forEach(function(c){c.addEventListener('change',upd)});
    f.addEventListener('reset',function(){setTimeout(upd,0)});
    f.addEventListener('submit',function(e){if(btn.disabled){e.preventDefault();e.stopImmediatePropagation()}},true);
    upd();
  });
})();

/* ---- Luka Oramas: hero, relógio 22:22, cabeçalho, players, língua ---- */
(function(){
  var I=window.LOI18N||{};
  /* cabeçalho por cima do hero */
  function sc(){document.body.classList.toggle('scrolled',scrollY>40)}
  addEventListener('scroll',sc,{passive:true});sc();
  /* fotos do hero em fundido lento */
  var ps=[].slice.call(document.querySelectorAll('.hpic'));
  var still=matchMedia('(prefers-reduced-motion: reduce)').matches;
  if(ps.length>1&&!still){var k=0;setInterval(function(){if(document.hidden)return;ps[k].classList.remove('on');k=(k+1)%ps.length;ps[k].classList.add('on')},7000)}
  /* relógio do Porto e contagem para as 22:22 */
  var ct=document.getElementById('c-t'),cl=document.getElementById('c-l'),hr=document.getElementById('the-hour');
  if(ct){
    var fmt;try{fmt=new Intl.DateTimeFormat('en-GB',{timeZone:'Europe/Lisbon',hour:'2-digit',minute:'2-digit',hour12:false})}catch(e){fmt=null}
    function tick(){
      var d=new Date(),s=fmt?fmt.format(d):(('0'+d.getHours()).slice(-2)+':'+('0'+d.getMinutes()).slice(-2));
      var h=+s.slice(0,2),m=+s.slice(3,5);ct.textContent=s;
      var now=h*60+m,goal=22*60+22,diff=(goal-now+1440)%1440,is=diff===0;
      document.body.classList.toggle('h2222',is);if(hr)hr.hidden=!is;
      if(is){cl.textContent=(I.now||'').replace('{t}','22:22')}
      else{var hh=Math.floor(diff/60),mm=diff%60;cl.textContent=(I.now||'').replace('{t}',s)+' '+(I.left||'').replace('{h}',(hh?hh+'h ':'')+('0'+mm).slice(-2)+'m')}
    }
    tick();setInterval(tick,15000);
  }
  /* player do Spotify só com consentimento de conteúdo incorporado */
  function loadEmbeds(){document.querySelectorAll('[data-embed]').forEach(function(w){if(w.querySelector('iframe'))return;
    var f=document.createElement('iframe');f.src=w.dataset.embed;f.loading='lazy';f.title='Spotify';f.allow='autoplay; clipboard-write; encrypted-media; fullscreen; picture-in-picture';
    w.innerHTML='';w.appendChild(f)})}
  if(window.omgConsent&&window.omgConsent.marketing)loadEmbeds();
  document.addEventListener('omg:consent',function(e){if(e.detail&&e.detail.marketing)loadEmbeds()});
  document.querySelectorAll('[data-load-embed]').forEach(function(b){b.addEventListener('click',function(){
    var c=window.omgConsent||{};c.marketing=true;c.ts=Date.now();omgLS.set('lo_consent',JSON.stringify(c));window.omgConsent=c;
    loadEmbeds()})});
  /* língua: guardar a escolha; na página inicial EN, propor a língua do navegador na 1.ª visita */
  document.querySelectorAll('[data-lang]').forEach(function(a){a.addEventListener('click',function(){omgLS.set('lo_lang',a.dataset.lang)})});
  if(I.lang==='en'&&document.body.classList.contains('p-index')&&!omgLS.get('lo_lang')&&!/[?&]stay/.test(location.search)){
    var nl=((navigator.languages&&navigator.languages[0])||navigator.language||'en').slice(0,2).toLowerCase();
    if(nl!=='en'&&(I.langs||[]).indexOf(nl)>-1){omgLS.set('lo_lang',nl);var a=document.querySelector('.bar [data-lang="'+nl+'"]');if(a)location.replace(a.href)}
    else omgLS.set('lo_lang','en');
  }
})();

/* ---- saco (carrinho) estilo drawer ---- */
(function(){
  var P=window.LOPROD||{},KEY='lo_cart',dr=document.getElementById('cart');
  function load(){try{var c=JSON.parse(omgLS.get(KEY)||'[]');return Array.isArray(c)?c.filter(function(x){return P[x.id]&&x.qty>0}):[]}catch(e){return[]}}
  var cart=load();
  function save(){omgLS.set(KEY,JSON.stringify(cart));render()}
  function eur(c){return '€'+(c/100).toFixed(2).replace('.',',')}
  window.loCartItems=function(){return cart.map(function(x){return {id:x.id,size:x.size,qty:x.qty}})};
  function render(){
    var n=cart.reduce(function(a,x){return a+x.qty},0),tot=cart.reduce(function(a,x){return a+x.qty*P[x.id].cents},0);
    document.querySelectorAll('[data-cart-n]').forEach(function(e){e.textContent=n});
    document.querySelectorAll('.cartbtn').forEach(function(b){b.classList.toggle('has',n>0)});
    if(!dr)return;
    var ul=dr.querySelector('[data-cart-items]');ul.innerHTML='';
    cart.forEach(function(x,i){var p=P[x.id],li=document.createElement('li');li.className='dr-it';
      li.innerHTML='<img alt=""><div class="dr-it-t"><b></b><span class="muted"></span><div class="qty sm"><button type="button" data-d="-1">−</button><span></span><button type="button" data-d="1">+</button></div></div><div class="dr-it-r"><b></b><button type="button" class="linkbtn rm"></button></div>';
      li.querySelector('img').src=p.img;li.querySelector('.dr-it-t b').textContent=p.name;
      li.querySelector('.dr-it-t .muted').textContent=x.size;li.querySelector('.qty span').textContent=x.qty;
      li.querySelector('.dr-it-r b').textContent=eur(x.qty*p.cents);li.querySelector('.rm').textContent=window.LOREM||'Remove';
      li.querySelectorAll('[data-d]').forEach(function(b){b.addEventListener('click',function(){x.qty=Math.max(1,Math.min(20,x.qty+Number(b.dataset.d)));save()})});
      li.querySelector('.rm').addEventListener('click',function(){cart.splice(i,1);save()});
      ul.appendChild(li)});
    dr.querySelector('[data-cart-total]').textContent=eur(tot);
    dr.querySelector('[data-cart-empty]').hidden=cart.length>0;
    dr.querySelector('[data-cart-sum]').hidden=cart.length===0;
  }
  var last=null;
  function open(){if(!dr)return;last=document.activeElement;var f=dr.querySelector('form'),s=dr.querySelector('.sent');
    if(s&&cart.length){s.remove();f.hidden=false}
    dr.hidden=false;document.documentElement.classList.add('lock');requestAnimationFrame(function(){dr.classList.add('on')});
    setTimeout(function(){var x=dr.querySelector('.x');x&&x.focus()},60)}
  function close(){if(!dr||dr.hidden)return;dr.classList.remove('on');setTimeout(function(){dr.hidden=true;if(!document.querySelector('.modal:not([hidden])'))document.documentElement.classList.remove('lock')},350);if(last&&last.focus)last.focus()}
  window.loCart={open:open,close:close};
  document.querySelectorAll('[data-cart-open]').forEach(function(b){b.addEventListener('click',open)});
  if(dr){dr.querySelectorAll('[data-cart-close]').forEach(function(b){b.addEventListener('click',close)});
    document.addEventListener('keydown',function(e){if(e.key==='Escape'&&!dr.hidden)close()})}
  /* escolher tamanho/quantidade e adicionar */
  document.querySelectorAll('.pick').forEach(function(pk){
    var q=pk.querySelector('input[type=number]');
    pk.querySelectorAll('[data-q]').forEach(function(b){b.addEventListener('click',function(){q.value=Math.max(1,Math.min(20,(+q.value||1)+Number(b.dataset.q)))})});
    pk.querySelector('[data-add]').addEventListener('click',function(){
      var id=pk.dataset.prod,sz=(pk.querySelector('input[type=radio]:checked')||{}).value||'M',n=Math.max(1,Math.min(20,+q.value||1));
      var ex=cart.filter(function(x){return x.id===id&&x.size===sz})[0];
      if(ex)ex.qty=Math.min(20,ex.qty+n);else cart.push({id:id,size:sz,qty:n});
      save();open()});
  });
  /* depois de enviar o pedido, esvaziar o saco */
  var send=window.omgSend;
  window.omgSend=function(f){return send(f).then(function(ok){if(ok&&f.dataset.form==='order'){cart=[];omgLS.set(KEY,'[]');render();dr.querySelector('[data-cart-sum]').hidden=false;dr.querySelector('[data-cart-empty]').hidden=true}return ok})};
  render();
})();
