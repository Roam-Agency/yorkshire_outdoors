/* Yorkshire Outdoors — shared interactions */
(function () {
  // ---- Mobile nav drawer ----
  var toggle = document.querySelector('.nav-toggle');
  var nav = document.querySelector('.primary-nav');
  var scrim = document.querySelector('.nav-scrim');

  function setNav(open) {
    if (!nav) return;
    nav.classList.toggle('open', open);
    if (scrim) scrim.classList.toggle('show', open);
    if (toggle) toggle.setAttribute('aria-expanded', String(open));
    document.body.style.overflow = open ? 'hidden' : '';
  }
  if (toggle) toggle.addEventListener('click', function () {
    setNav(!nav.classList.contains('open'));
  });
  if (scrim) scrim.addEventListener('click', function () { setNav(false); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') setNav(false); });

  // On mobile, tapping a group label expands its sublist
  document.querySelectorAll('.primary-nav .has-sub > a').forEach(function (a) {
    a.addEventListener('click', function (e) {
      if (window.matchMedia('(max-width: 1023px)').matches && a.getAttribute('href') === '#') {
        e.preventDefault();
        var sub = a.parentNode.querySelector('.sub');
        if (sub) sub.style.display = sub.style.display === 'block' ? 'none' : 'block';
      }
    });
  });

  // ---- Scroll reveal ----
  var els = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window && els.length) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); }
      });
    }, { threshold: 0.12 });
    els.forEach(function (el) { io.observe(el); });
  } else {
    els.forEach(function (el) { el.classList.add('in'); });
  }

  // ---- Video fallback: if a <video> can't load its source, show the
  //      sibling .media-ph placeholder so layout never collapses. ----
  document.querySelectorAll('video').forEach(function (v) {
    function fail() {
      var ph = v.parentNode.querySelector('.media-ph');
      if (ph) { ph.style.display = 'grid'; }
      v.style.display = 'none';
    }
    v.addEventListener('error', fail, true);
    // <source> error doesn't always bubble; check shortly after load
    setTimeout(function () {
      if (v.readyState === 0) fail();
    }, 1200);
  });

  // ---- Booking form (demo: no backend yet) ----
  var form = document.querySelector('#booking-form');
  if (form) {
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var status = document.querySelector('#form-status');
      if (status) {
        status.hidden = false;
        status.textContent = 'Thanks — your enquiry is ready to send. (Demo form: connect Netlify Forms or Formspree to go live.) Prefer to talk now? Call 01845 537 766.';
        status.scrollIntoView({ behavior: 'smooth', block: 'center' });
      }
      form.reset();
    });
  }
})();
