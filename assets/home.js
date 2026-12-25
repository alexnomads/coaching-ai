/* AI Coach Alex homepage: nav colour, hero video, roadmap height. */
(function () {
  'use strict';
  var root = document.documentElement;

  // The nav is dark over dark sections, light over the rest.
  var nav = document.getElementById('siteNav');
  var tones = document.querySelectorAll('[data-nav]');
  var queued = false;
  function tone() {
    queued = false;
    for (var i = 0; i < tones.length; i++) {
      var r = tones[i].getBoundingClientRect();
      if (r.top <= 60 && r.bottom > 60) { nav.classList.toggle('sn-dark', tones[i].getAttribute('data-nav') === 'dark'); return; }
    }
  }
  function onScroll() { if (!queued) { queued = true; requestAnimationFrame(tone); } }
  if (nav) {
    window.addEventListener('scroll', onScroll, { passive: true });
    window.addEventListener('resize', onScroll);
    tone();
  }

  // Laptop keyboard.
  var kb = document.querySelector('.lap-kb');
  if (kb) {
    [[1,1,1,1,1,1,1,1,1,1,1,1,1.6],[1.4,1,1,1,1,1,1,1,1,1,1,1,1.2],[1.7,1,1,1,1,1,1,1,1,1,1,1.9],[2.2,1,1,1,1,1,1,1,1,1,2.2],[1.2,1.2,1.2,6,1.2,1.2,1.2]].forEach(function (widths) {
      var row = document.createElement('div');
      row.className = 'lap-row';
      widths.forEach(function (w) { var k = document.createElement('span'); k.className = 'key'; k.style.flexGrow = w; row.appendChild(k); });
      kb.insertBefore(row, kb.lastElementChild);
    });
  }

  // One video and one sound button: in the laptop on wide screens, in the phone frame below that.
  var video = document.getElementById('heroVideo'), sound = document.getElementById('heroSound');
  var phone = document.getElementById('heroPhone'), laptop = document.getElementById('lapVid');
  if (video && sound && phone && laptop) {
    var wide = window.matchMedia('(min-width:1180px)');
    var still = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    var play = function () { var p = video.play(); if (p && p.catch) p.catch(function () {}); };
    var place = function () {
      var home = wide.matches ? laptop : phone;
      if (video.parentNode !== home) { home.appendChild(video); home.appendChild(sound); }
      if (still && video.muted) video.pause(); else play();
    };
    place();
    if (wide.addEventListener) wide.addEventListener('change', place);
    sound.addEventListener('click', function () {
      video.muted = !video.muted;
      sound.setAttribute('aria-pressed', String(!video.muted));
      if (!video.muted) play();
    });
  }

  // The roadmap frame reports its own height.
  window.addEventListener('message', function (e) {
    if (e.origin !== location.origin || !e.data || !e.data.rmEmbedHeight) return;
    var f = document.querySelector('.roadmap-embed iframe');
    if (f) f.style.height = (e.data.rmEmbedHeight + 4) + 'px';
  });
})();
