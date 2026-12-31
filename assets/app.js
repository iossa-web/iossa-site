(function () {
  var d = document, root = d.documentElement;
  var ui = {};
  try { ui = JSON.parse(d.getElementById('ui').textContent); } catch (e) {}

  /* lingua: pulsanti + titolo/descrizione */
  function setLang(l, store) {
    root.lang = l;
    try { if (store) localStorage.setItem('lang', l); } catch (e) {}
    var m = d.querySelector('meta[name="description"]');
    if (m && ui.desc) m.setAttribute('content', ui.desc[l]);
    [].forEach.call(d.querySelectorAll('.langs button'), function (b) {
      b.setAttribute('aria-pressed', b.dataset.lang === l ? 'true' : 'false');
    });
    updateClamps();
  }
  [].forEach.call(d.querySelectorAll('.langs button'), function (b) {
    b.addEventListener('click', function () { setLang(b.dataset.lang, true); });
  });

  /* menu */
  var btn = d.querySelector('.menu-btn'), menu = d.getElementById('menu');
  function toggle(open) {
    btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    menu.hidden = !open;
    d.body.classList.toggle('menu-open', open);
  }
  if (btn && menu) {
    btn.addEventListener('click', function () { toggle(menu.hidden); });
    menu.addEventListener('click', function (e) { if (e.target.closest('a')) toggle(false); });
    d.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !menu.hidden) toggle(false); });
  }

  /* embed YouTube solo al tocco */
  d.addEventListener('click', function (e) {
    var a = e.target.closest('a.yt');
    if (!a || e.metaKey || e.ctrlKey) return;
    e.preventDefault();
    var src = a.dataset.id
      ? 'https://www.youtube-nocookie.com/embed/' + a.dataset.id + '?autoplay=1&rel=0&enablejsapi=1&origin='+encodeURIComponent(location.origin)
      : 'https://www.youtube-nocookie.com/embed/videoseries?list=' + a.dataset.list + '&autoplay=1&rel=0';
    var f = d.createElement('iframe');
    f.src = src; f.title = a.getAttribute('aria-label') || 'YouTube';
    f.allow = 'accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; fullscreen';
    f.allowFullscreen = true;
    a.replaceWith(f);
    f.parentNode.classList.add('yt');
    f.parentNode.classList.remove('pl');
  });

  /* testi comprimibili: pulsante solo se il testo eccede */
  var clamps = [].slice.call(d.querySelectorAll('[data-clamp]'));
  clamps.forEach(function (c) {
    var b = d.createElement('button');
    b.type = 'button'; b.className = 'more'; b.hidden = true;
    c.after(b); c._b = b;
    b.addEventListener('click', function () {
      var open = c.classList.toggle('open');
      b.textContent = ui[open ? 'less' : 'more'][root.lang];
      b.setAttribute('aria-expanded', open);
    });
  });
  function updateClamps() {
    clamps.forEach(function (c) {
      var b = c._b, open = c.classList.contains('open');
      c.classList.remove('open', 'nolimit');
      var over = c.scrollHeight > c.clientHeight + 4;
      if (open) c.classList.add('open');
      b.hidden = !over && !open;
      b.textContent = ui[open ? 'less' : 'more'][root.lang];
    });
  }
  setLang(root.lang, false);
  window.addEventListener('load', updateClamps);
  window.addEventListener('resize', updateClamps);

  /* carosello discografia */
  [].forEach.call(d.querySelectorAll('[data-dcar]'), function (car) {
    var tr = car.querySelector('.dtrack'), sl = [].slice.call(tr.children), dots = [].slice.call(car.parentNode.querySelectorAll('.ddots i'));
    function cur() {
      var c = tr.scrollLeft + tr.clientWidth / 2, best = 0, bd = 1e9;
      sl.forEach(function (s, i) { var dd = Math.abs(s.offsetLeft + s.offsetWidth / 2 - c); if (dd < bd) { bd = dd; best = i; } });
      return best;
    }
    function upd() { var n = cur(); dots.forEach(function (x, i) { x.className = i === n ? 'on' : ''; }); }
    function go(i) {
      i = Math.max(0, Math.min(sl.length - 1, i)); var s = sl[i];
      tr.scrollTo({ left: s.offsetLeft + s.offsetWidth / 2 - tr.clientWidth / 2, behavior: 'smooth' });
    }
    tr.addEventListener('scroll', function () { window.requestAnimationFrame(upd); }, { passive: true });
    var p = car.querySelector('.prev'), n = car.querySelector('.next');
    if (p) p.addEventListener('click', function () { go(cur() - 1); });
    if (n) n.addEventListener('click', function () { go(cur() + 1); });
    upd();
  });

  /* video slide: parte solo quando visibile */
  (function () {
    var vs = d.querySelectorAll('.ds-vid');
    if (!vs.length || !('IntersectionObserver' in window)) return;
    var rm = window.matchMedia && matchMedia('(prefers-reduced-motion:reduce)').matches;
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (rm) return; if (e.isIntersecting) { var p = e.target.play(); if (p && p.catch) p.catch(function () {}); } else e.target.pause(); });
    }, { threshold: 0.4 });
    [].forEach.call(vs, function (v) { io.observe(v); });
  })();

  /* sfondo band: un solo video in loop, caricato quando la sezione si avvicina */
  (function () {
    var v = d.querySelector('.reelbg video');
    var rm = window.matchMedia && matchMedia('(prefers-reduced-motion:reduce)').matches;
    if (!v || rm || !('IntersectionObserver' in window)) return;
    new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        if (e.isIntersecting) {
          if (!v.getAttribute('src')) v.setAttribute('src', v.getAttribute('data-src'));
          var p = v.play(); if (p && p.catch) p.catch(function () {});
        } else v.pause();
      });
    }, { rootMargin: '300px 0px' }).observe(v);
  })();

  /* reel YouTube: miniature, anteprima al passaggio del mouse, player al clic */
  (function () {
    var hv = window.matchMedia && matchMedia('(hover:hover)').matches;
    [].forEach.call(d.querySelectorAll('.yv'), function (b) {
      var pv = null, tm = null;
      function stop() { clearTimeout(tm); if (pv) { pv.remove(); pv = null; b.classList.remove('pv'); } }
      if (hv) {
        b.addEventListener('mouseenter', function () {
          tm = setTimeout(function () {
            var id = b.dataset.id;
            pv = d.createElement('iframe');
            pv.src = 'https://www.youtube-nocookie.com/embed/' + id + '?autoplay=1&mute=1&controls=0&playsinline=1&rel=0&modestbranding=1&disablekb=1' + (b.dataset.short ? '' : '&start=40&end=52') + '&loop=1&playlist=' + id;
            pv.setAttribute('tabindex', '-1'); pv.setAttribute('aria-hidden', 'true'); pv.allow = 'autoplay';
            b.appendChild(pv); b.classList.add('pv');
          }, 350);
        });
        b.addEventListener('mouseleave', stop);
      }
      function ytu(f){var n=0,dn=0;function p(c,a){try{f.contentWindow.postMessage(JSON.stringify({event:'command',func:c,args:a||[]}),'*')}catch(x){}}addEventListener('message',function(e){if(e.source!==f.contentWindow||dn)return;var d;try{d=JSON.parse(e.data)}catch(x){return}if(d&&d.info&&d.info.muted===true){dn=1;p('unMute');p('setVolume',[100])}});f.addEventListener('load',function(){var t=setInterval(function(){try{f.contentWindow.postMessage(JSON.stringify({event:'listening',id:1,channel:'widget'}),'*')}catch(x){}if(++n>10)clearInterval(t)},500)})}
      b.addEventListener('click', function () {
        stop(); var o=window.__ytA;if(o&&o.isConnected&&o._b)o.replaceWith(o._b);
        var f = d.createElement('iframe');
        f.src = 'https://www.youtube-nocookie.com/embed/' + b.dataset.id + '?autoplay=1&rel=0&enablejsapi=1&origin='+encodeURIComponent(location.origin);
        f.allow = 'autoplay; encrypted-media; picture-in-picture; fullscreen'; f.allowFullscreen = true; f.title = 'YouTube';
        f.className = 'ar-yt ar-if' + (b.dataset.short ? ' ar-sh' : '');
        b.replaceWith(f); f._b = b; window.__ytA = f; ytu(f);
      });
    });
    [].forEach.call(d.querySelectorAll('.bcarw'), function (w) {
      var t = w.querySelector('.bcar');
      [].forEach.call(w.querySelectorAll('.bar'), function (b) {
        b.addEventListener('click', function () { t.scrollBy({ left: (+b.dataset.d) * Math.max(240, t.clientWidth * 0.7), behavior: 'smooth' }); });
      });
    });
  })();

  /* barra in alto: trasparente in cima, sfumata dopo lo scroll */
  (function () {
    var top = d.querySelector('.top');
    if (!top) return;
    function f() { top.classList.toggle('sc', (window.scrollY || root.scrollTop) > 24); }
    window.addEventListener('scroll', f, { passive: true }); f();
  })();

  var dlg = d.getElementById('streaming');
  if (dlg && dlg.showModal) {
    d.addEventListener('click', function (e) {
      var l = e.target.closest('a[href="#streaming"]');
      if (l) { e.preventDefault(); dlg.showModal(); return; }
      if (e.target === dlg || e.target.closest('.st-x')) dlg.close();
    });
  }

  /* form contatti */
  (function () {
    var f = d.getElementById('lead'), m = d.getElementById('lmsg');
    if (!f) return;
    function opts() { var l = root.lang; [].forEach.call(f.svc.options, function (o) { o.textContent = o.getAttribute('data-' + l); }); }
    opts(); new MutationObserver(opts).observe(root, { attributes: true, attributeFilter: ['lang'] });
    [].forEach.call(d.querySelectorAll('[data-svc]'), function (a) {
      a.addEventListener('click', function () { f.svc.value = a.getAttribute('data-svc'); });
    });
    function say(k, ok) {
      var fm = ui.fm || {}; if (!fm[k]) return;
      m.hidden = false; m.className = 'fmsg ' + (ok ? 'ok' : 'er');
      m.innerHTML = ['en', 'it', 'es'].map(function (l) { return '<span class="l" lang="' + l + '">' + fm[k][l] + '</span>'; }).join('');
    }
    f.addEventListener('submit', function (e) {
      e.preventDefault();
      if (f.website.value) return;
      if (!f.name.value.trim() || !/^\S+@\S+\.\S+$/.test(f.email.value) || !f.ok.checked) { say('f_err', false); return; }
      var o = { name: f.name.value, email: f.email.value, service: f.svc.value, msg: f.msg.value, website: f.website.value, lang: root.lang, source: 'iossa.me' };
      var ep = f.getAttribute('data-endpoint');
      if (!ep) {
        var sv = f.svc.options[f.svc.selectedIndex].textContent;
        location.href = 'mailto:' + f.getAttribute('data-mail') + '?subject=' + encodeURIComponent('iossa.me — ' + sv) +
          '&body=' + encodeURIComponent(o.msg + '\n\n' + o.name + ' <' + o.email + '>');
        return;
      }
      fetch(ep, { method: 'POST', headers: { 'Content-Type': 'text/plain;charset=utf-8' }, body: JSON.stringify(o) })
        .then(function (r) { return r.json(); })
        .then(function (j) { if (j && j.ok) { say('f_done', true); f.reset(); } else say('f_err', false); })
        .catch(function () { say('f_err', false); });
    });
  })();

  /* recensioni */
  (function () {
    var r = d.querySelector('[data-revs]'); if (!r) return;
    function chk(){ r.querySelectorAll('.rev:not(.open)').forEach(function(c){ var b=c.querySelector('blockquote'); c.classList.toggle('cl', b.scrollHeight > b.clientHeight + 2); }); }
    r.addEventListener('click', function(e){ var t=e.target.closest('.rmore,.rless'); if(!t) return; var c=t.closest('.rev'); c.classList.toggle('open'); if(!c.classList.contains('open')) chk(); });
    var dt = r.closest('details'); if (dt) dt.addEventListener('toggle', chk);
    chk(); window.addEventListener('resize', chk); if (document.fonts && document.fonts.ready) document.fonts.ready.then(chk);
    new MutationObserver(chk).observe(d.documentElement,{attributes:true,attributeFilter:['lang']});
    function step(dir) { var c = r.firstElementChild; r.scrollBy({ left: dir * Math.max(c.getBoundingClientRect().width + 14, r.clientWidth * 0.85), behavior: 'smooth' }); }
    var p = d.querySelector('.rv-prev'), n = d.querySelector('.rv-next');
    if (p) p.addEventListener('click', function () { step(-1); });
    if (n) n.addEventListener('click', function () { step(1); });
  })();
})();
