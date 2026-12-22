(function(){
  var dlg;
  function open(card,from){
    if(!dlg){dlg=document.createElement('dialog');dlg.className='rv-dlg rv';document.body.appendChild(dlg);
      dlg.addEventListener('click',function(e){if(e.target===dlg||e.target.closest('.rv-x'))dlg.close()});
      dlg.addEventListener('close',function(){document.documentElement.style.overflow='';if(dlg._from)dlg._from.focus({preventScroll:true})});}
    var c=card.cloneNode(true),x=document.createElement('button');
    c.removeAttribute('style');c.removeAttribute('aria-hidden');c.classList.remove('side');
    x.type='button';x.className='rv-x';x.textContent=from.dataset.close+' ✕';
    dlg.replaceChildren(x,c);dlg.setAttribute('aria-label',card.querySelector('.rv-who b').textContent);
    dlg._from=from;document.documentElement.style.overflow='hidden';dlg.showModal();dlg.scrollTop=0;
  }
  document.addEventListener('click',function(e){var b=e.target.closest('.rv-more');if(b)open(b.closest('figure'),b)});
  document.querySelectorAll('.rv-fan').forEach(function(fan){
    var deck=fan.querySelector('.rv-deck'),cards=[].slice.call(deck.children),dots=fan.querySelector('.rv-dots'),cur=0,n=cards.length,mob=matchMedia('(max-width:760px)');
    cards.forEach(function(){dots.appendChild(document.createElement('i'))});
    function lay(){
      cards.forEach(function(el,i){var o=i-cur;if(o>n/2)o-=n;if(o<-n/2)o+=n;var a=Math.abs(o),m=mob.matches,side=o!==0&&!m,b=el.querySelector('.rv-more');
        el.style.transform='translateX('+o*225+'px) translateY('+a*30+'px) rotate('+o*7+'deg) scale('+(1-a*.07)+')';
        el.style.zIndex=20-a;el.style.visibility=a>3?'hidden':'visible';el.classList.toggle('side',side);
        if(side)el.setAttribute('aria-hidden','true');else el.removeAttribute('aria-hidden');if(b)b.tabIndex=side?-1:0;});
      [].forEach.call(dots.children,function(d,i){d.classList.toggle('on',i===cur)});
    }
    function go(i){cur=(i+n)%n;lay()}
    var sx=null,moved=false;
    deck.addEventListener('pointerdown',function(e){sx=e.clientX;moved=false});
    deck.addEventListener('pointerup',function(e){if(sx!==null&&!mob.matches&&Math.abs(e.clientX-sx)>50){moved=true;go(cur+(e.clientX<sx?1:-1))}sx=null});
    deck.addEventListener('click',function(e){if(moved){moved=false;return}var c=e.target.closest('.rv-card');if(c&&c.classList.contains('side'))go(cards.indexOf(c))});
    deck.addEventListener('scroll',function(){if(!mob.matches)return;var mid=deck.scrollLeft+deck.clientWidth/2,best=0,d=1e9;cards.forEach(function(c,i){var x=Math.abs(c.offsetLeft+c.offsetWidth/2-mid);if(x<d){d=x;best=i}});if(best!==cur){cur=best;[].forEach.call(dots.children,function(k,i){k.classList.toggle('on',i===cur)})}},{passive:true});
    fan.querySelector('.rv-prev').onclick=function(){go(cur-1)};fan.querySelector('.rv-next').onclick=function(){go(cur+1)};
    fan.addEventListener('keydown',function(e){if(e.key==='ArrowRight')go(cur+1);if(e.key==='ArrowLeft')go(cur-1)});
    mob.addEventListener('change',lay);lay();
  });
  // homepage: the floating video shrinks to a small circle while the reviews are on screen (not while its sound is on)
  var home=document.querySelector('.rv-home'),phone=document.getElementById('heroPhone');
  if(home&&phone&&'IntersectionObserver' in window){
    var vid=phone.querySelector('video'),btn=document.createElement('button'),inView=false,opened=false;
    btn.type='button';btn.className='rv-phone-open';btn.setAttribute('aria-label',home.dataset.videoLabel);phone.appendChild(btn);
    var set=function(){phone.classList.toggle('rv-mini',inView&&!opened&&!(vid&&!vid.muted))};
    btn.addEventListener('click',function(){opened=true;set()});
    if(vid)vid.addEventListener('volumechange',set);
    new IntersectionObserver(function(es){inView=es[es.length-1].isIntersecting;if(!inView)opened=false;set()},{rootMargin:'-45% 0px 0px 0px'}).observe(home);
  }
})();
