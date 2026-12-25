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

  // Owner case film: muted motion when it is on screen, sound only after a tap.
  // The sound tap restarts from the beginning so no narration is missed.
  var caseWrap = document.getElementById('inside-video');
  var caseSound = document.getElementById('ownerCaseSound');
  if (caseWrap && caseSound) {
    var casePlayer = null, caseReady = false, caseVisible = false;
    var caseSoundOn = false, caseUserPaused = false, caseExpectPause = false;
    var caseApiLoading = false, caseSoundQueued = false;
    var caseReduced = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

    var casePlayMuted = function () {
      if (!caseReady || !caseVisible || caseSoundOn || caseUserPaused || caseReduced) return;
      casePlayer.mute();
      casePlayer.playVideo();
    };
    var casePause = function () {
      if (!caseReady) return;
      caseExpectPause = true;
      casePlayer.pauseVideo();
    };
    var caseStartWithSound = function () {
      if (!caseReady) { caseSoundQueued = true; caseLoadApi(); return; }
      caseSoundOn = true;
      caseUserPaused = false;
      casePlayer.unMute();
      casePlayer.seekTo(0, true);
      casePlayer.playVideo();
      caseSound.textContent = 'Sound on';
      caseSound.setAttribute('aria-pressed', 'true');
    };
    var caseLoadApi = function () {
      if (caseApiLoading || casePlayer) return;
      caseApiLoading = true;
      var previous = window.onYouTubeIframeAPIReady;
      window.onYouTubeIframeAPIReady = function () {
        if (previous) previous();
        casePlayer = new window.YT.Player('ownerCasePlayer', {
          host: 'https://www.youtube-nocookie.com',
          videoId: '_Bpn34IIRq4',
          playerVars: { autoplay: 0, controls: 1, playsinline: 1, rel: 0 },
          events: {
            onReady: function () {
              caseReady = true;
              casePlayer.getIframe().title = 'Italy events company: quotes and briefs 85 to 90 percent automated';
              casePlayer.mute();
              if (caseSoundQueued) { caseSoundQueued = false; caseStartWithSound(); }
              else casePlayMuted();
            },
            onStateChange: function (e) {
              if (e.data === window.YT.PlayerState.ENDED && !caseSoundOn && caseVisible && !caseReduced) {
                casePlayer.seekTo(0, true);
                casePlayer.playVideo();
              } else if (e.data === window.YT.PlayerState.ENDED && caseSoundOn) {
                caseSound.textContent = 'Watch again with sound';
              } else if (e.data === window.YT.PlayerState.PAUSED) {
                if (caseExpectPause) caseExpectPause = false;
                else if (caseVisible) caseUserPaused = true;
              } else if (e.data === window.YT.PlayerState.PLAYING) {
                caseExpectPause = false;
              }
            }
          }
        });
      };
      var tag = document.createElement('script');
      tag.src = 'https://www.youtube.com/iframe_api';
      document.head.appendChild(tag);
    };

    if ('IntersectionObserver' in window) {
      var caseObserver = new IntersectionObserver(function (entries) {
        entries.forEach(function (entry) {
          if (entry.isIntersecting) caseLoadApi();
          if (entry.intersectionRatio >= 0.55) {
            caseVisible = true;
            casePlayMuted();
          } else {
            caseVisible = false;
            casePause();
          }
        });
      }, { threshold: [0, 0.55], rootMargin: '200px 0px' });
      caseObserver.observe(caseWrap);
    } else {
      caseVisible = true;
      caseLoadApi();
    }

    caseSound.addEventListener('click', function () {
      if (caseSoundOn && caseReady && !casePlayer.isMuted()) {
        caseSoundOn = false;
        casePlayer.mute();
        caseSound.textContent = 'Watch with sound';
        caseSound.setAttribute('aria-pressed', 'false');
        casePlayMuted();
      } else {
        caseStartWithSound();
      }
    });
    document.addEventListener('visibilitychange', function () {
      if (document.hidden) casePause();
      else if (caseSoundOn && caseReady && caseVisible && !caseUserPaused) casePlayer.playVideo();
      else casePlayMuted();
    });
  }

  // The roadmap frame reports its own height.
  window.addEventListener('message', function (e) {
    if (e.origin !== location.origin || !e.data || !e.data.rmEmbedHeight) return;
    var f = document.querySelector('.roadmap-embed iframe');
    if (f) f.style.height = (e.data.rmEmbedHeight + 4) + 'px';
  });
})();
