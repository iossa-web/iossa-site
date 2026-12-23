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
      ? 'https://www.youtube-nocookie.com/embed/' + a.dataset.id + '?autoplay=1&rel=0'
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
})();
