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

  // On mobile the full menu is shown expanded, so the group's top link is just
  // a heading (href="#"). Stop it jumping to the top of the page when tapped.
  document.querySelectorAll('.primary-nav .has-sub > a').forEach(function (a) {
    a.addEventListener('click', function (e) {
      var href = a.getAttribute('href') || '';
      if (window.matchMedia('(max-width: 1023px)').matches && href.charAt(href.length - 1) === '#') {
        e.preventDefault();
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

  // ---- Booking form → Netlify Forms (AJAX submit, stays on page) ----
  //      Falls back to a normal POST (action="/booking-success.html") if JS is off.
  var form = document.querySelector('#booking-form');
  if (form) {
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if (!form.reportValidity()) return;
      var status = document.querySelector('#form-status');
      var btn = form.querySelector('button[type="submit"]');
      if (btn) { btn.disabled = true; btn.textContent = 'Sending…'; }
      var body = new URLSearchParams(new FormData(form)).toString();
      fetch('/', {
        method: 'POST',
        headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
        body: body
      }).then(function (r) {
        if (!r.ok) throw new Error('Bad response');
        if (status) {
          status.hidden = false;
          status.textContent = 'Thanks — your enquiry has been sent. We’ll be in touch shortly. Prefer to talk now? Call 01845 537 766.';
          status.scrollIntoView({ behavior: 'smooth', block: 'center' });
        }
        form.reset();
      }).catch(function () {
        if (status) {
          status.hidden = false;
          status.textContent = 'Sorry — something went wrong sending your enquiry. Please call 01845 537 766 or email action@yorkshire-outdoors.co.uk.';
        }
      }).then(function () {
        if (btn) { btn.disabled = false; btn.textContent = 'Send enquiry'; }
      });
    });
  }
})();
