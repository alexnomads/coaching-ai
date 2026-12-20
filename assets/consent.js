/* AI Coach Alex: cookie consent.
   Google Tag Manager, Google Analytics 4, the Meta Pixel and the Google Ads tag load only after the
   visitor accepts. Until then, calls to gtag() and fbq() wait in a queue and are
   never sent. The choice is stored in localStorage for 12 months. */
(function () {
  var KEY = 'aca_consent', MAX_AGE = 365 * 24 * 3600 * 1000;
  var GTM = 'GTM-T93CHX6Z', ADS = 'AW-18591414066', GA4 = 'G-KL6X6FVDWQ';
  var loaded = false;

  function read() {
    try {
      var v = JSON.parse(localStorage.getItem(KEY) || 'null');
      if (v && v.c && Date.now() - v.t < MAX_AGE) return v.c;
    } catch (e) {}
    return null;
  }
  function save(c) {
    try { localStorage.setItem(KEY, JSON.stringify({ c: c, t: Date.now() })); } catch (e) {}
  }
  function add(src) {
    var s = document.createElement('script'); s.async = true; s.src = src;
    document.head.appendChild(s);
  }
  function load() {
    if (loaded) return; loaded = true;
    window.dataLayer = window.dataLayer || [];
    if (typeof gtag === 'function') {
      gtag('consent', 'update', { ad_storage: 'granted', analytics_storage: 'granted', ad_user_data: 'granted', ad_personalization: 'granted' });
    }
    window.dataLayer.push({ 'gtm.start': new Date().getTime(), event: 'gtm.js' });
    add('https://www.googletagmanager.com/gtm.js?id=' + GTM);
    add('https://www.googletagmanager.com/gtag/js?id=' + ADS);
    add('https://www.googletagmanager.com/gtag/js?id=' + GA4);
    add('https://connect.facebook.net/en_US/fbevents.js');
  }

  var lang = (document.documentElement.lang || 'en').slice(0, 2).toLowerCase();
  var T = {
    en: { t: 'Analytics and ad cookies (Google, Meta), only if you agree.',
          a: 'Accept', r: 'Reject', p: 'Privacy policy', u: '/privacy.html' },
    es: { t: 'Cookies de analítica y publicidad (Google, Meta), solo si aceptas.',
          a: 'Aceptar', r: 'Rechazar', p: 'Política de privacidad', u: '/politica-de-privacidad.es.html' },
    it: { t: 'Cookie di analisi e pubblicità (Google, Meta), solo se accetti.',
          a: 'Accetta', r: 'Rifiuta', p: 'Informativa privacy', u: '/informativa-privacy.it.html' }
  };
  T = T[lang] || T.en;

  function banner() {
    if (document.getElementById('aca-consent')) return;
    var b = document.createElement('div');
    b.id = 'aca-consent'; b.setAttribute('role', 'dialog'); b.setAttribute('aria-label', T.p);
    b.innerHTML =
      '<style>#aca-consent{position:fixed;left:12px;bottom:12px;z-index:10000;max-width:360px;' +
      'background:#0d0c0a;color:#f8f6f1;border:1.5px solid #9fe870;border-radius:10px;padding:10px 12px;' +
      'font:12.5px/1.4 Inter,-apple-system,Segoe UI,sans-serif;box-shadow:0 6px 24px rgba(0,0,0,.3)}' +
      '#aca-consent p{margin:0 0 8px}#aca-consent a{color:#9fe870;text-decoration:underline}' +
      '#aca-consent .b{display:flex;gap:8px}#aca-consent button{flex:1;font:inherit;font-weight:700;border-radius:7px;' +
      'padding:6px 10px;cursor:pointer;border:1.5px solid #9fe870;background:#9fe870;color:#0d0c0a}' +
      '@media (max-width:480px){#aca-consent{right:12px;max-width:none}}</style>' +
      '<p>' + T.t + ' <a href="' + T.u + '">' + T.p + '</a></p>' +
      '<div class="b"><button type="button" class="n">' + T.r + '</button><button type="button" class="y">' + T.a + '</button></div>';
    b.querySelector('.y').onclick = function () { save('granted'); b.remove(); load(); };
    b.querySelector('.n').onclick = function () { save('denied'); b.remove(); };
    document.body.appendChild(b);
  }

  /* Reopen the choice, e.g. from the privacy page. */
  window.acaConsentReset = function () {
    try { localStorage.removeItem(KEY); } catch (e) {}
    if (loaded) { location.reload(); return; }
    banner();
  };

  var c = read();
  if (c === 'granted') { load(); return; }
  if (c === 'denied') return;
  if (window.top !== window.self) return; /* embedded copies never show the banner */
  if (document.body) banner(); else document.addEventListener('DOMContentLoaded', banner);
})();
