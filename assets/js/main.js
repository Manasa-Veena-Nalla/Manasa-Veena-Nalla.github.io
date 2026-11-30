(function(){
  var btn=document.querySelector('.menu-btn'),menu=document.querySelector('.nav ul');
  if(btn&&menu){btn.addEventListener('click',function(){var o=menu.classList.toggle('open');btn.setAttribute('aria-expanded',o?'true':'false');});}

  var reduce=window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var els=document.querySelectorAll('.reveal');
  if(reduce||!('IntersectionObserver' in window)){els.forEach(function(e){e.classList.add('in');});}
  else{
    var io=new IntersectionObserver(function(entries){entries.forEach(function(en){if(en.isIntersecting){en.target.classList.add('in');io.unobserve(en.target);}});},{threshold:.12,rootMargin:'0px 0px -40px 0px'});
    els.forEach(function(e){io.observe(e);});
  }

  var filters=document.querySelectorAll('.filter');
  filters.forEach(function(f){
    f.addEventListener('click',function(){
      filters.forEach(function(x){x.classList.remove('active');x.setAttribute('aria-pressed','false');});
      f.classList.add('active');f.setAttribute('aria-pressed','true');
      var cat=f.getAttribute('data-filter');
      document.querySelectorAll('.project-grid .card').forEach(function(c){
        var show=cat==='all'||c.getAttribute('data-category')===cat;
        c.classList.toggle('hide',!show);
        if(show&&!reduce){c.classList.remove('fade-in');void c.offsetWidth;c.classList.add('fade-in');}
      });
    });
  });
})();
