/* Главная в обычном HTML (30.10.2026, Коля): то, что раньше делал шаблон на React, — меню, интро в логотипе,
   кадр вместо видео при «уменьшении движения», кнопки поля «кому мы полезны» */
(function(){
  var reduce=false;try{reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;}catch(e){}
  /* интро: «Живи Музыкой!» через 2,5 с растворяется в логотип; в тот же момент заставка хиро растворяется в видео.
     Если видео к этому времени ещё не готово, заставка ждёт первого кадра и растворяется так же. */
  var intro=document.querySelector('img[data-intro]'),logo=document.querySelector('img[data-logo]'),introDone=false,swapped=false;
  function showLogo(){if(intro)intro.style.opacity='0';if(logo)logo.style.opacity='1';introDone=true;heroTry();}
  function heroTry(){
    var v=document.querySelector('video[data-lazy-hero]'),ov=document.querySelector('img[data-hero-ov]');
    if(!introDone||swapped||!v||!ov||!v.getAttribute('data-loading'))return;
    swapped=true;
    function fade(){ov.style.opacity='0';}
    if(!v.paused&&v.currentTime>0)fade();else v.addEventListener('playing',fade,{once:true});
    try{v.currentTime=0;}catch(e){}
    var p=v.play();if(p&&p.catch)p.catch(function(){});
  }
  window.__heroTry=heroTry;
  if(reduce)showLogo();else setTimeout(showLogo,2500);
  /* хиро: при «уменьшении движения» — статичный кадр вместо видео */
  if(reduce){var tp=document.querySelector('template[data-hero-photo]'),hv=document.querySelector('#hero video');
    if(tp&&hv){hv.parentNode.replaceChild(tp.content.cloneNode(true),hv);}}
  /* мега-меню */
  var mm=document.querySelector('.mm-overlay'),mb=document.querySelector('[data-mm-toggle]');
  function menu(o){if(!mm||!mb)return;mm.hidden=!o;mb.setAttribute('aria-expanded',o?'true':'false');}
  if(mb)mb.addEventListener('click',function(){menu(mm.hidden);});
  document.addEventListener('click',function(e){if(e.target.closest&&e.target.closest('[data-mm-close]'))menu(false);});
  /* поле «кому мы полезны»: кнопка проявляет надписи своей группы, повторное нажатие — снимает выбор */
  var fld=document.querySelector('.fld'),grp=null;
  function field(g){grp=g;
    if(fld)fld.className=g?'fld fld-on':'fld';
    [].forEach.call(document.querySelectorAll('.field-item'),function(a){var on=!!g&&a.classList.contains('fg-'+g);
      a.classList.toggle('revealed',on);a.classList.toggle('blurred',!on);
      a.setAttribute('tabindex',on?'0':'-1');a.setAttribute('aria-hidden',on?'false':'true');
      a.style.transform='translate(-50%,-50%) scale('+(on?1.06:1)+')';});
    [].forEach.call(document.querySelectorAll('[data-fg]'),function(b){var on=b.getAttribute('data-fg')===g;
      b.className=on?'field-btn field-btn-active':'field-btn';b.setAttribute('aria-pressed',on?'true':'false');});}
  [].forEach.call(document.querySelectorAll('[data-fg]'),function(b){b.addEventListener('click',function(){var g=b.getAttribute('data-fg');field(grp===g?null:g);});});
})();