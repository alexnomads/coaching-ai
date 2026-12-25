/* AI Coach Alex: cookie consent.
   Two optional categories, chosen separately by the visitor:
     analytics -> Google Analytics 4
     ads       -> Google Ads tag and the Meta Pixel
   Google Tag Manager loads only if at least one category is allowed, and Google
   consent mode tells its tags which categories are allowed. Until the visitor
   chooses, calls to gtag() and fbq() wait in a queue and are never sent.
   The choice is stored in localStorage for 12 months. */
(function () {
  var KEY = 'aca_consent', MAX_AGE = 365 * 24 * 3600 * 1000;
  var GTM = 'GTM-T93CHX6Z', ADS = 'AW-18591414066', GA4 = 'G-KL6X6FVDWQ';
  var loaded = null; /* the choice the trackers were loaded with */

  /* Stored value: {c:{a:bool,m:bool},t:time}. Older values 'granted' and
     'denied' mean all or nothing. */
  function norm(c) {
    if (c === 'granted') return { a: true, m: true };
    if (c === 'denied') return { a: false, m: false };
    if (c && typeof c === 'object') return { a: !!c.a, m: !!c.m };
    return null;
  }
  function read() {
    try {
      var v = JSON.parse(localStorage.getItem(KEY) || 'null');
      if (v && v.c && Date.now() - v.t < MAX_AGE) return norm(v.c);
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
  /* Drop queued gtag('config', id) calls for a category the visitor refused,
     so gtag.js never sends anything for that id. */
  function dropConfig(prefix) {
    var dl = window.dataLayer || [];
    for (var i = dl.length - 1; i >= 0; i--) {
      var e = dl[i];
      if (e && e[0] === 'config' && typeof e[1] === 'string' && e[1].indexOf(prefix) === 0) dl.splice(i, 1);
    }
  }
  /* Make sure every page reports its visit to GA4, also pages whose head only
     configures Google Ads. */
  function ensureGa4() {
    var dl = window.dataLayer;
    for (var i = 0; i < dl.length; i++) {
      if (dl[i] && dl[i][0] === 'config' && dl[i][1] === GA4) return;
    }
    gtag('config', GA4);
  }
  /* The pages announce clicks and sign-ups with dataLayer.push({event: ...}).
     GA4 does not read those by itself, so pass each one on. Email never goes. */
  function toGa4(e) {
    if (!e || typeof e.event !== 'string' || e.event.indexOf('gtm.') === 0) return;
    var out = { send_to: GA4 }, copy = function (o) {
      for (var k in o) {
        if (k !== 'event' && k.indexOf('email') < 0 && /^(string|number|boolean)$/.test(typeof o[k])) out[k] = o[k];
      }
    };
    copy(e);
    if (e.ecommerce) { copy(e.ecommerce); if (e.ecommerce.items) out.items = e.ecommerce.items; }
    gtag('event', e.event, out);
  }
  function forwardEvents() {
    var dl = window.dataLayer, push = dl.push;
    dl.slice().forEach(toGa4);
    dl.push = function () {
      var r = push.apply(dl, arguments);
      for (var i = 0; i < arguments.length; i++) toGa4(arguments[i]);
      return r;
    };
  }
  function load(c) {
    if (loaded || !(c.a || c.m)) return;
    loaded = c;
    window.dataLayer = window.dataLayer || [];
    if (!c.a) dropConfig('G-');
    if (!c.m) dropConfig('AW-');
    if (typeof gtag === 'function') {
      var g = c.m ? 'granted' : 'denied';
      gtag('consent', 'update', {
        analytics_storage: c.a ? 'granted' : 'denied',
        ad_storage: g, ad_user_data: g, ad_personalization: g
      });
      if (c.a) { ensureGa4(); forwardEvents(); }
    }
    window.dataLayer.push({ 'gtm.start': new Date().getTime(), event: 'gtm.js' });
    add('https://www.googletagmanager.com/gtm.js?id=' + GTM);
    if (c.a) add('https://www.googletagmanager.com/gtag/js?id=' + GA4);
    if (c.m) {
      add('https://www.googletagmanager.com/gtag/js?id=' + ADS);
      add('https://connect.facebook.net/en_US/fbevents.js');
    }
  }

  /* Free next step inside a blog post. */
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a[data-free]');
    if (a) (window.dataLayer = window.dataLayer || []).push({
      event: 'click_free_step', cta_page: location.pathname, cta_target: a.getAttribute('href'), cta_id: a.dataset.free
    });
  }, true);

  var lang = (document.documentElement.lang || 'en').slice(0, 2).toLowerCase();
  var T = {
    en: { t: 'Analytics and ad cookies (Google, Meta), only if you agree.',
          a: 'Accept all', r: 'Reject all', c: 'Choose', s: 'Save choice',
          an: 'Analytics', ad: 'How many people visit and which pages they read (Google Analytics)',
          mn: 'Ads', md: 'Which ads lead to enquiries (Google Ads, Meta)',
          p: 'Privacy policy', u: '/privacy.html' },
    es: { t: 'Cookies de analítica y publicidad (Google, Meta), solo si aceptas.',
          a: 'Aceptar todo', r: 'Rechazar todo', c: 'Elegir', s: 'Guardar',
          an: 'Analítica', ad: 'Cuántas personas visitan y qué páginas leen (Google Analytics)',
          mn: 'Publicidad', md: 'Qué anuncios traen consultas (Google Ads, Meta)',
          p: 'Política de privacidad', u: '/politica-de-privacidad.es.html' },
    it: { t: 'Cookie di analisi e pubblicità (Google, Meta), solo se accetti.',
          a: 'Accetta tutto', r: 'Rifiuta tutto', c: 'Scegli', s: 'Salva',
          an: 'Analisi', ad: 'Quante persone visitano e quali pagine leggono (Google Analytics)',
          mn: 'Pubblicità', md: 'Quali annunci portano richieste (Google Ads, Meta)',
          p: 'Informativa privacy', u: '/informativa-privacy.it.html' }
  };
  T = T[lang] || T.en;

  function decide(b, c) {
    save(c); b.remove();
    /* Trackers can't be unloaded or reconfigured cleanly: if anything was already
       loaded and the choice changed, reload so the page starts from the new choice. */
    if (loaded) { if (loaded.a !== c.a || loaded.m !== c.m) location.reload(); return; }
    load(c);
  }

  function banner(open, cur) {
    if (document.getElementById('aca-consent')) return;
    cur = cur || { a: false, m: false };
    var b = document.createElement('div');
    b.id = 'aca-consent'; b.setAttribute('role', 'dialog'); b.setAttribute('aria-label', T.p);
    b.innerHTML =
      '<style>#aca-consent{position:fixed;left:12px;bottom:12px;z-index:10000;max-width:360px;' +
      'background:#0d0c0a;color:#f8f6f1;border:1.5px solid #9fe870;border-radius:10px;padding:10px 12px;' +
      'font:12.5px/1.4 Inter,-apple-system,Segoe UI,sans-serif;box-shadow:0 6px 24px rgba(0,0,0,.3)}' +
      '#aca-consent p{margin:0 0 8px}#aca-consent a{color:#9fe870;text-decoration:underline}' +
      '#aca-consent .b{display:flex;gap:8px}#aca-consent button{flex:1;font:inherit;font-weight:700;border-radius:7px;' +
      'padding:6px 10px;cursor:pointer;border:1.5px solid #9fe870;background:#9fe870;color:#0d0c0a}' +
      '#aca-consent button.c{flex:0 0 auto;background:transparent;color:#9fe870}' +
      '#aca-consent .o{display:none;margin:0 0 8px}#aca-consent.open .o{display:block}' +
      '#aca-consent.open .c{display:none}' +
      '#aca-consent label{display:flex;gap:8px;align-items:flex-start;margin:0 0 6px;cursor:pointer}' +
      '#aca-consent label span{opacity:.8}#aca-consent input{margin:2px 0 0;accent-color:#9fe870}' +
      '#aca-consent .k{display:none}#aca-consent.open .k{display:block}' +
      '@media (max-width:480px){#aca-consent{right:12px;max-width:none}}</style>' +
      '<p>' + T.t + ' <a href="' + T.u + '">' + T.p + '</a></p>' +
      '<div class="o">' +
      '<label><input type="checkbox" class="ia"' + (cur.a ? ' checked' : '') + '><div><b>' + T.an + '</b><br><span>' + T.ad + '</span></div></label>' +
      '<label><input type="checkbox" class="im"' + (cur.m ? ' checked' : '') + '><div><b>' + T.mn + '</b><br><span>' + T.md + '</span></div></label>' +
      '</div>' +
      '<div class="b"><button type="button" class="n">' + T.r + '</button>' +
      '<button type="button" class="c">' + T.c + '</button>' +
      '<button type="button" class="k">' + T.s + '</button>' +
      '<button type="button" class="y">' + T.a + '</button></div>';
    if (open) b.className = 'open';
    b.querySelector('.y').onclick = function () { decide(b, { a: true, m: true }); };
    b.querySelector('.n').onclick = function () { decide(b, { a: false, m: false }); };
    b.querySelector('.c').onclick = function () { b.className = 'open'; b.querySelector('.ia').focus(); };
    b.querySelector('.k').onclick = function () {
      decide(b, { a: b.querySelector('.ia').checked, m: b.querySelector('.im').checked });
    };
    document.body.appendChild(b);
  }

  /* Reopen the choice with the current settings shown, e.g. from the footer. */
  window.acaConsentReset = function () { banner(true, read()); };

  var c = read();
  if (c) { load(c); return; }
  if (window.top !== window.self) return; /* embedded copies never show the banner */
  if (document.body) banner(); else document.addEventListener('DOMContentLoaded', function () { banner(); });
})();
