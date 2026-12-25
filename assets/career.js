/* AI career coach page: video sound, role check, review list, roadmap height. */
(function () {
  'use strict';
  var video = document.getElementById('ccVideo'), sound = document.getElementById('ccSnd');
  if (video && sound) {
    if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) { video.autoplay = false; video.pause(); }
    sound.addEventListener('click', function () {
      video.muted = !video.muted;
      sound.setAttribute('aria-pressed', String(!video.muted));
      if (!video.muted) { var p = video.play(); if (p && p.catch) p.catch(function () {}); }
    });
  }

  var quick = document.querySelector('.cc-quick');
  if (quick) {
    var levels = JSON.parse(quick.getAttribute('data-lv')), chips = quick.querySelectorAll('.qk-chip');
    var put = function (sel, text) { quick.querySelector(sel).textContent = text; };
    chips.forEach(function (chip) {
      chip.addEventListener('click', function () {
        chips.forEach(function (c) { c.setAttribute('aria-pressed', String(c === chip)); });
        var r = +chip.dataset.r;
        put('.qk-num', r + '%');
        put('.qk-lv', r >= 85 ? levels[0] : r >= 70 ? levels[1] : r >= 55 ? levels[2] : levels[3]);
        put('.qk-a', chip.dataset.a); put('.qk-b', chip.dataset.b); put('.qk-c', chip.dataset.c);
      });
    });
  }

  // Without this script every review is visible.
  var grid = document.querySelector('.cc .hc-grid'), more = document.getElementById('hcMore');
  if (grid && more) {
    grid.classList.add('short');
    more.hidden = false;
    more.addEventListener('click', function () {
      grid.classList.remove('short');
      more.hidden = true;
      var next = grid.children[3];
      next.setAttribute('tabindex', '-1');
      next.focus({ preventScroll: true });
    });
  }

  window.addEventListener('message', function (e) {
    if (e.origin !== location.origin || !e.data || !e.data.rmEmbedHeight) return;
    var f = document.querySelector('.cc-road iframe');
    if (f) f.style.height = (e.data.rmEmbedHeight + 4) + 'px';
  });
})();
