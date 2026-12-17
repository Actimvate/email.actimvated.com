/* Actimvated Email — interactions
   Vanilla JS only. No dependencies. */
(function () {
  'use strict';

  document.documentElement.classList.add('js');

  var $ = function (sel, ctx) { return (ctx || document).querySelector(sel); };
  var $$ = function (sel, ctx) { return Array.prototype.slice.call((ctx || document).querySelectorAll(sel)); };

  /* ---------- Header shadow ---------- */
  var header = $('.site-header');
  if (header) {
    var setHeader = function () {
      header.classList.toggle('is-scrolled', window.scrollY > 8);
    };
    setHeader();
    window.addEventListener('scroll', setHeader, { passive: true });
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
      // Let the browser paint the hidden state before animating in.
      window.requestAnimationFrame(function () {
        mobileNav.classList.add('is-open');
      });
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

    mobileNav.addEventListener('click', function (e) {
      if (e.target.closest('a')) { closeNav(false); }
    });

    document.addEventListener('keydown', function (e) {
      if (!mobileNav.classList.contains('is-open')) { return; }
      if (e.key === 'Escape') {
        e.preventDefault();
        closeNav(true);
        return;
      }
      if (e.key === 'Tab') {
        var items = $$(focusableSel, mobileNav).filter(function (el) { return el.offsetParent !== null; });
        if (!items.length) { return; }
        var first = items[0];
        var last = items[items.length - 1];
        if (e.shiftKey && document.activeElement === first) {
          e.preventDefault(); last.focus();
        } else if (!e.shiftKey && document.activeElement === last) {
          e.preventDefault(); first.focus();
        }
      }
    });

    window.addEventListener('resize', function () {
      if (window.innerWidth >= 960 && mobileNav.classList.contains('is-open')) {
        closeNav(false);
      }
    });
  }

  /* ---------- Email design rail ---------- */
  $$('.rail-wrap').forEach(function (wrap) {
    var rail = $('.rail', wrap);
    if (!rail) { return; }
    var prev = $('[data-rail-prev]', wrap);
    var next = $('[data-rail-next]', wrap);

    var step = function () {
      var item = $('.rail__item', rail);
      if (!item) { return 320; }
      var styles = window.getComputedStyle(rail);
      var gap = parseFloat(styles.columnGap || styles.gap || '16') || 16;
      return item.getBoundingClientRect().width + gap;
    };

    var update = function () {
      var max = rail.scrollWidth - rail.clientWidth - 2;
      if (prev) { prev.disabled = rail.scrollLeft <= 2; }
      if (next) { next.disabled = rail.scrollLeft >= max; }
    };

    if (prev) {
      prev.addEventListener('click', function () {
        rail.scrollBy({ left: -step(), behavior: 'smooth' });
      });
    }
    if (next) {
      next.addEventListener('click', function () {
        rail.scrollBy({ left: step(), behavior: 'smooth' });
      });
    }
    rail.addEventListener('scroll', update, { passive: true });
    window.addEventListener('resize', update);
    update();
  });

  /* ---------- Design lightbox (one dialog per page) ---------- */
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
      dlgCount.textContent = 'Design ' + (current + 1) + ' of ' + designCards.length + ' · ' + (data.note || 'Selected email design work');
      var single = designCards.length < 2;
      dlgPrev.hidden = single;
      dlgNext.hidden = single;
      var stage = $('.design-dialog__stage', dialog);
      if (stage) { stage.scrollTop = 0; }
    };

    var openDialog = function (index, trigger) {
      opener = trigger || null;
      render(index);
      if (typeof dialog.showModal === 'function') {
        dialog.showModal();
      } else {
        dialog.setAttribute('open', '');
      }
      document.body.classList.add('modal-open');
      var closeBtn = $('[data-dialog-close]', dialog);
      if (closeBtn) { closeBtn.focus(); }
    };

    var closeDialog = function () {
      if (typeof dialog.close === 'function') { dialog.close(); }
      else { dialog.removeAttribute('open'); }
    };

    designCards.forEach(function (card, index) {
      card.addEventListener('click', function (e) {
        e.preventDefault();
        openDialog(index, card);
      });
    });

    dialog.addEventListener('close', function () {
      document.body.classList.remove('modal-open');
      if (opener && typeof opener.focus === 'function') { opener.focus(); }
    });

    if (dlgPrev) { dlgPrev.addEventListener('click', function () { render(current - 1); }); }
    if (dlgNext) { dlgNext.addEventListener('click', function () { render(current + 1); }); }

    $$('[data-dialog-close]', dialog).forEach(function (btn) {
      btn.addEventListener('click', closeDialog);
    });

    dialog.addEventListener('click', function (e) {
      if (e.target === dialog) { closeDialog(); }
    });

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
        }
        if (valid) {
          errorEl.textContent = '';
          var help = $('.field__help', wrap);
          if (help && help.id) { el.setAttribute('aria-describedby', help.id); }
          else { el.removeAttribute('aria-describedby'); }
        }
      }
      return valid;
    };

    fields.forEach(function (el) {
      el.addEventListener('blur', function () {
        if (el.value !== '' || el.required) { validateField(el); }
      });
      el.addEventListener('input', function () {
        if (fieldWrap(el) && fieldWrap(el).classList.contains('has-error')) { validateField(el); }
      });
      el.addEventListener('change', function () {
        if (fieldWrap(el) && fieldWrap(el).classList.contains('has-error')) { validateField(el); }
      });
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
        // Keep the button's width so the layout does not jump while the request flies.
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
    var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    if (reduce || !('IntersectionObserver' in window)) {
      reveals.forEach(function (el) { el.classList.add('is-in'); });
    } else {
      var io = new IntersectionObserver(function (entries) {
        entries.forEach(function (entry) {
          if (entry.isIntersecting) {
            entry.target.classList.add('is-in');
            io.unobserve(entry.target);
          }
        });
      }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
      reveals.forEach(function (el) { io.observe(el); });
    }
  }

  /* ---------- Footer year ---------- */
  $$('[data-year]').forEach(function (el) { el.textContent = String(new Date().getFullYear()); });
})();
