/* Actimvated Email: interactions (v2)
   Vanilla JS only. No dependencies. */
(function () {
  'use strict';

  document.documentElement.classList.add('js');

  var $ = function (sel, ctx) { return (ctx || document).querySelector(sel); };
  var $$ = function (sel, ctx) { return Array.prototype.slice.call((ctx || document).querySelectorAll(sel)); };
  var reduceMotion = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var touchMode = function () { return window.matchMedia('(hover: none), (max-width: 760px)').matches; };

  /* ---------- Deferred images: load just before they enter the viewport ---------- */
  var deferredImgs = $$('img[data-defer-src]');
  if (deferredImgs.length) {
    var revealDeferred = function (img) {
      var src = img.getAttribute('data-defer-src');
      if (!src) { return; }
      img.src = src;
      img.removeAttribute('data-defer-src');
    };
    if ('IntersectionObserver' in window) {
      var deferredIO = new IntersectionObserver(function (entries, obs) {
        entries.forEach(function (entry) {
          if (entry.isIntersecting) { revealDeferred(entry.target); obs.unobserve(entry.target); }
        });
      }, { rootMargin: '400px 0px' });
      deferredImgs.forEach(function (img) { deferredIO.observe(img); });
    } else {
      deferredImgs.forEach(revealDeferred);
    }
  }

  /* ---------- Header shadow ---------- */
  var header = $('.site-header');
  if (header) {
    var setHeader = function () { header.classList.toggle('is-scrolled', window.scrollY > 12); };
    setHeader();
    window.addEventListener('scroll', setHeader, { passive: true });
  }

  /* ---------- Trust marquee: start in view, pause on hover and via toggle ---------- */
  var trustBand = $('.trust-band');
  if (trustBand) {
    var startTrust = function () { trustBand.classList.add('is-running'); };
    if ('IntersectionObserver' in window) {
      var trustIO = new IntersectionObserver(function (entries, obs) {
        entries.forEach(function (entry) {
          if (entry.isIntersecting) { startTrust(); obs.disconnect(); }
        });
      }, { threshold: 0.05 });
      trustIO.observe(trustBand);
    } else {
      startTrust();
    }
    $$('[data-trust-toggle]', trustBand).forEach(function (btn) {
      btn.addEventListener('click', function () {
        var paused = btn.getAttribute('aria-pressed') === 'true';
        btn.setAttribute('aria-pressed', String(!paused));
        btn.setAttribute('aria-label', paused ? 'Pause logo scrolling' : 'Play logo scrolling');
        trustBand.classList.toggle('is-paused', !paused);
      });
    });
  }

  /* ---------- Mobile navigation ---------- */
  var navToggle = $('.nav-toggle');
  var mobileNav = $('#mobile-nav');
  if (navToggle && mobileNav) {
    var lastFocus = null;
    var focusableSel = 'a[href], button:not([disabled]), input, select, textarea, [tabindex]:not([tabindex="-1"])';

    var openNav = function () {
      lastFocus = document.activeElement;
      mobileNav.hidden = false;
      window.requestAnimationFrame(function () { mobileNav.classList.add('is-open'); });
      navToggle.setAttribute('aria-expanded', 'true');
      navToggle.setAttribute('aria-label', 'Close menu');
      document.body.classList.add('modal-open');
      var first = $('a, button', mobileNav);
      if (first) { first.focus(); }
    };

    var closeNav = function (returnFocus) {
      mobileNav.classList.remove('is-open');
      navToggle.setAttribute('aria-expanded', 'false');
      navToggle.setAttribute('aria-label', 'Open menu');
      document.body.classList.remove('modal-open');
      window.setTimeout(function () {
        if (!mobileNav.classList.contains('is-open')) { mobileNav.hidden = true; }
      }, 180);
      if (returnFocus && lastFocus && typeof lastFocus.focus === 'function') { lastFocus.focus(); }
      else if (returnFocus) { navToggle.focus(); }
    };

    navToggle.addEventListener('click', function () {
      var open = navToggle.getAttribute('aria-expanded') === 'true';
      if (open) { closeNav(true); } else { openNav(); }
    });

    mobileNav.addEventListener('click', function (e) { if (e.target.closest('a')) { closeNav(false); } });

    document.addEventListener('keydown', function (e) {
      if (!mobileNav.classList.contains('is-open')) { return; }
      if (e.key === 'Escape') { e.preventDefault(); closeNav(true); return; }
      if (e.key === 'Tab') {
        var items = $$(focusableSel, mobileNav).filter(function (el) { return el.offsetParent !== null; });
        if (!items.length) { return; }
        var first = items[0];
        var last = items[items.length - 1];
        if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
        else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
      }
    });

    window.addEventListener('resize', function () {
      if (window.innerWidth >= 1020 && mobileNav.classList.contains('is-open')) { closeNav(false); }
    });
  }

  /* ---------- Scroll-driven hero gallery ---------- */
  var hero = $('[data-hero-scroll]');
  if (hero) {
    var tracks = $$('[data-hero-track]', hero);
    var gallery = $('[data-hero-gallery]', hero);
    var heroMeter = $('[data-hero-progress]', hero);
    var heroDistances = [];
    var ticking = false;
    var desktopHero = function () { return window.matchMedia('(min-width: 1100px)').matches; };

    var measureHero = function () {
      if (!gallery) { return; }
      var gh = gallery.clientHeight;
      heroDistances = tracks.map(function (track) {
        var start = parseFloat(track.getAttribute('data-start') || '0') || 0;
        // Pull each column far enough that its final design reaches the bottom of the frame.
        return Math.max(0, track.scrollHeight - gh + start + 80);
      });
    };

    var updateHero = function () {
      ticking = false;
      if (!gallery) { return; }
      var rect = hero.getBoundingClientRect();
      var vh = window.innerHeight || 800;
      var p;
      if (desktopHero()) {
        var total = rect.height - vh;
        p = total > 0 ? (-rect.top) / total : 0;
      } else {
        p = (-rect.top) / Math.max(1, rect.height);
      }
      p = Math.max(0, Math.min(1, p));
      if (reduceMotion) { p = 0; }
      hero.style.setProperty('--hp', p.toFixed(4));
      if (heroMeter) { heroMeter.style.transform = 'scaleX(' + p.toFixed(4) + ')'; }
      if (!reduceMotion) {
        tracks.forEach(function (track, i) {
          var distance = heroDistances[i] || 0;
          track.style.transform = 'translate3d(0,' + (-p * distance).toFixed(1) + 'px,0)';
        });
      }
    };

    var requestHero = function () {
      if (!ticking) {
        ticking = true;
        window.requestAnimationFrame(updateHero);
      }
    };

    var refreshHero = function () {
      measureHero();
      updateHero();
    };

    refreshHero();

    // Below-the-fold hero columns load on the first scroll (or straight away for deep links).
    var heroLazy = $$('[data-hero-lazy]', hero);
    var heroLazyOnScroll;
    var loadHeroLazy = function () {
      if (!heroLazy.length) { return; }
      heroLazy.forEach(function (img) {
        if (img.getAttribute('data-src')) { img.src = img.getAttribute('data-src'); }
        if (img.getAttribute('data-srcset')) { img.srcset = img.getAttribute('data-srcset'); }
        if (img.getAttribute('data-sizes')) { img.sizes = img.getAttribute('data-sizes'); }
        img.removeAttribute('data-hero-lazy');
        img.removeAttribute('data-src');
        img.removeAttribute('data-srcset');
        img.removeAttribute('data-sizes');
      });
      window.removeEventListener('scroll', heroLazyOnScroll);
      heroLazy = [];
    };
    heroLazyOnScroll = function () {
      if (window.scrollY > 4) { loadHeroLazy(); }
    };
    if (heroLazy.length) {
      if (window.scrollY > 4 || window.location.hash) { loadHeroLazy(); }
      else { window.addEventListener('scroll', heroLazyOnScroll, { passive: true }); }
    }

    window.addEventListener('scroll', requestHero, { passive: true });
    window.addEventListener('resize', refreshHero);
    window.addEventListener('load', refreshHero);
    if (document.fonts && document.fonts.ready) { document.fonts.ready.then(refreshHero).catch(function () {}); }
  }

  /* ---------- Work rail: mouse drag, arrows, counter ---------- */
  $$('[data-work-rail]').forEach(function (rail) {
    var cards = $$('[data-design]', rail);
    var prev = $('[data-rail-prev]');
    var next = $('[data-rail-next]');
    var count = $('[data-rail-count]');
    var down = false;
    var startX = 0;
    var startLeft = 0;
    var moved = 0;
    var suppressClick = false;
    var pointerId = null;

    var step = function () {
      var first = $('.work-card', rail);
      if (!first) { return 340; }
      var styles = window.getComputedStyle(rail);
      var gap = parseFloat(styles.columnGap || '16') || 16;
      return first.getBoundingClientRect().width + gap;
    };

    var updateRail = function () {
      var max = Math.max(0, rail.scrollWidth - rail.clientWidth - 2);
      if (prev) { prev.disabled = rail.scrollLeft <= 2; }
      if (next) { next.disabled = rail.scrollLeft >= max - 2; }
      if (count && cards.length) {
        var index = Math.round(rail.scrollLeft / step());
        index = Math.max(0, Math.min(cards.length - 1, index));
        count.textContent = ('0' + (index + 1)).slice(-2) + ' / ' + ('0' + cards.length).slice(-2);
      }
    };

    if (prev) { prev.addEventListener('click', function () { rail.scrollBy({ left: -step(), behavior: 'smooth' }); }); }
    if (next) { next.addEventListener('click', function () { rail.scrollBy({ left: step(), behavior: 'smooth' }); }); }

    rail.addEventListener('pointerdown', function (e) {
      if (e.pointerType !== 'mouse' || e.button !== 0) { return; }
      if (e.target.closest('button, a')) { return; }
      if (touchMode() && e.target.closest('.work-viewport')) { return; }
      down = true;
      moved = 0;
      startX = e.clientX;
      startLeft = rail.scrollLeft;
      pointerId = e.pointerId;
      rail.classList.add('is-dragging');
      try { rail.setPointerCapture(pointerId); } catch (err) {}
    });

    rail.addEventListener('pointermove', function (e) {
      if (!down || e.pointerId !== pointerId) { return; }
      var dx = e.clientX - startX;
      if (Math.abs(dx) > 3) { moved = 1; }
      rail.scrollLeft = startLeft - dx;
    });

    var endDrag = function (e) {
      if (!down || (e && e.pointerId !== pointerId)) { return; }
      down = false;
      rail.classList.remove('is-dragging');
      if (moved) {
        suppressClick = true;
        window.setTimeout(function () { suppressClick = false; }, 80);
      }
      if (pointerId !== null) { try { rail.releasePointerCapture(pointerId); } catch (err) {} }
      pointerId = null;
    };

    rail.addEventListener('pointerup', endDrag);
    rail.addEventListener('pointercancel', endDrag);
    rail.addEventListener('lostpointercapture', function () { down = false; rail.classList.remove('is-dragging'); });

    rail.addEventListener('click', function (e) {
      if (suppressClick) { e.preventDefault(); e.stopPropagation(); suppressClick = false; }
    }, true);

    // Keyboard arrows when the rail itself has focus.
    rail.addEventListener('keydown', function (e) {
      if (e.target !== rail) { return; }
      if (e.key === 'ArrowRight') { e.preventDefault(); rail.scrollBy({ left: step(), behavior: 'smooth' }); }
      if (e.key === 'ArrowLeft') { e.preventDefault(); rail.scrollBy({ left: -step(), behavior: 'smooth' }); }
    });

    rail.addEventListener('scroll', updateRail, { passive: true });
    window.addEventListener('resize', updateRail);
    updateRail();

    // Touch / small-screen cards open the full design when their preview is tapped.
    cards.forEach(function (card) {
      var viewport = $('.work-viewport', card);
      if (!viewport) { return; }
      viewport.addEventListener('click', function () {
        if (!touchMode()) { return; }
        var open = $('.open-design', card);
        if (open) { open.click(); }
      });
      viewport.addEventListener('keydown', function (e) {
        if (!touchMode()) { return; }
        if (e.key === 'Enter' || e.key === ' ') {
          e.preventDefault();
          var open = $('.open-design', card);
          if (open) { open.click(); }
        }
      });
    });
  });

  /* ---------- Design dialog ---------- */
  var dialog = $('#design-dialog');
  var designCards = $$('[data-design]');
  if (dialog && designCards.length) {
    var dlgImg = $('[data-dialog-img]', dialog);
    var dlgTitle = $('[data-dialog-title]', dialog);
    var dlgType = $('[data-dialog-type]', dialog);
    var dlgCount = $('[data-dialog-count]', dialog);
    var dlgPrev = $('[data-dialog-prev]', dialog);
    var dlgNext = $('[data-dialog-next]', dialog);
    var current = 0;
    var opener = null;

    var render = function (index) {
      current = (index + designCards.length) % designCards.length;
      var card = designCards[current];
      var data = card.dataset;
      dlgImg.src = data.full || data.src;
      dlgImg.alt = data.alt || '';
      dlgTitle.textContent = data.brand || '';
      dlgType.textContent = data.type || '';
      dlgCount.textContent = 'Design ' + (current + 1) + ' of ' + designCards.length + ' · Email shown in full';
      var single = designCards.length < 2;
      dlgPrev.hidden = single;
      dlgNext.hidden = single;
      var stage = $('.design-dialog__stage', dialog);
      if (stage) { stage.scrollTop = 0; }
    };

    var openDialog = function (index, trigger) {
      opener = trigger || null;
      render(index);
      if (typeof dialog.showModal === 'function') { dialog.showModal(); }
      else { dialog.setAttribute('open', ''); }
      document.body.classList.add('modal-open');
      var closeBtn = $('[data-dialog-close]', dialog);
      if (closeBtn) { closeBtn.focus(); }
    };

    var closeDialog = function () {
      if (typeof dialog.close === 'function') { dialog.close(); }
      else { dialog.removeAttribute('open'); }
    };

    designCards.forEach(function (card, index) {
      var openBtn = $('.open-design', card);
      if (openBtn) {
        openBtn.addEventListener('click', function (e) {
          e.preventDefault();
          openDialog(index, openBtn);
        });
      }
    });

    dialog.addEventListener('close', function () {
      document.body.classList.remove('modal-open');
      if (opener && typeof opener.focus === 'function') { opener.focus(); }
    });

    if (dlgPrev) { dlgPrev.addEventListener('click', function () { render(current - 1); }); }
    if (dlgNext) { dlgNext.addEventListener('click', function () { render(current + 1); }); }
    $$('[data-dialog-close]', dialog).forEach(function (btn) { btn.addEventListener('click', closeDialog); });
    dialog.addEventListener('click', function (e) { if (e.target === dialog) { closeDialog(); } });
    dialog.addEventListener('keydown', function (e) {
      if (e.key === 'ArrowLeft') { e.preventDefault(); render(current - 1); }
      if (e.key === 'ArrowRight') { e.preventDefault(); render(current + 1); }
    });
  }

  /* ---------- Contact form ---------- */
  var form = $('[data-contact-form]');
  if (form) {
    var status = $('[data-form-status]', form);
    var submitBtn = $('button[type="submit"]', form);
    var fields = $$('input, select, textarea', form).filter(function (el) {
      return el.type !== 'hidden' && el.type !== 'submit' && !el.hasAttribute('data-ignore');
    });
    var fieldWrap = function (el) { return el.closest('.field'); };

    var messageFor = function (el) {
      if (el.validity.valueMissing) {
        if (el.tagName === 'SELECT') { return 'Please choose one option.'; }
        return 'Please fill this in so I can reply.';
      }
      if (el.validity.typeMismatch && el.type === 'email') { return 'That email looks incomplete. Check for a typo?'; }
      if (el.validity.typeMismatch && el.type === 'url') { return 'Please include the full address, starting with https://'; }
      return el.validationMessage || 'Please check this field.';
    };

    var validateField = function (el) {
      var wrap = fieldWrap(el);
      if (!wrap) { return el.checkValidity(); }
      var errorEl = $('.field__error', wrap);
      var valid = el.checkValidity();
      wrap.classList.toggle('has-error', !valid);
      el.setAttribute('aria-invalid', valid ? 'false' : 'true');
      if (errorEl) {
        if (!valid) {
          errorEl.textContent = messageFor(el);
          if (!errorEl.id) { errorEl.id = 'err-' + el.id; }
          el.setAttribute('aria-describedby', errorEl.id);
        } else {
          errorEl.textContent = '';
          var help = $('.field__help', wrap);
          if (help && help.id) { el.setAttribute('aria-describedby', help.id); }
          else { el.removeAttribute('aria-describedby'); }
        }
      }
      return valid;
    };

    fields.forEach(function (el) {
      el.addEventListener('blur', function () { if (el.value !== '' || el.required) { validateField(el); } });
      el.addEventListener('input', function () { if (fieldWrap(el) && fieldWrap(el).classList.contains('has-error')) { validateField(el); } });
      el.addEventListener('change', function () { if (fieldWrap(el) && fieldWrap(el).classList.contains('has-error')) { validateField(el); } });
    });

    form.addEventListener('submit', function (e) {
      var firstInvalid = null;
      fields.forEach(function (el) {
        var ok = validateField(el);
        if (!ok && !firstInvalid) { firstInvalid = el; }
      });
      if (firstInvalid) {
        e.preventDefault();
        if (status) {
          status.hidden = false;
          status.textContent = 'Almost there. Please fix the highlighted field' + (fields.filter(function (el) { return !el.checkValidity(); }).length > 1 ? 's' : '') + ' above, then send again.';
        }
        firstInvalid.focus();
        return;
      }
      if (status) { status.hidden = true; }
      if (submitBtn) {
        submitBtn.style.minWidth = submitBtn.getBoundingClientRect().width + 'px';
        submitBtn.classList.add('is-loading');
        submitBtn.disabled = true;
        submitBtn.setAttribute('aria-busy', 'true');
        submitBtn.innerHTML = 'Sending your request…';
      }
    });
  }

  /* ---------- Reveal on scroll ---------- */
  var reveals = $$('.reveal');
  if (reveals.length) {
    if (reduceMotion || !('IntersectionObserver' in window)) {
      reveals.forEach(function (el) { el.classList.add('is-in'); });
    } else {
      var io = new IntersectionObserver(function (entries) {
        entries.forEach(function (entry) {
          if (entry.isIntersecting) {
            entry.target.classList.add('is-in');
            io.unobserve(entry.target);
          }
        });
      }, { rootMargin: '0px 0px -7% 0px', threshold: 0.06 });
      reveals.forEach(function (el) { io.observe(el); });
    }
  }

  /* ---------- Footer year ---------- */
  $$('[data-year]').forEach(function (el) { el.textContent = String(new Date().getFullYear()); });
})();
