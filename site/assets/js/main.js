/* Levin Contracting — interactions. Vanilla, dependency-free, performance-first. */
(function () {
  "use strict";

  /* Sticky header shadow */
  var header = document.querySelector("[data-header]");
  if (header) {
    var onScroll = function () {
      header.classList.toggle("is-scrolled", window.scrollY > 8);
    };
    window.addEventListener("scroll", onScroll, { passive: true });
    onScroll();
  }

  /* Mobile nav */
  var navToggle = document.querySelector("[data-nav-toggle]");
  if (navToggle) {
    navToggle.addEventListener("click", function () {
      var open = document.body.classList.toggle("nav-open");
      navToggle.setAttribute("aria-expanded", open ? "true" : "false");
      navToggle.setAttribute("aria-label", open ? "Close menu" : "Open menu");
    });
  }

  /* Dropdowns (click for touch/keyboard; hover handled in CSS) */
  document.querySelectorAll("[data-drop-toggle]").forEach(function (btn) {
    btn.addEventListener("click", function (e) {
      e.stopPropagation();
      var li = btn.closest(".has-drop");
      var open = li.classList.toggle("is-open");
      btn.setAttribute("aria-expanded", open ? "true" : "false");
      document.querySelectorAll(".has-drop.is-open").forEach(function (other) {
        if (other !== li) {
          other.classList.remove("is-open");
          other.querySelector("button").setAttribute("aria-expanded", "false");
        }
      });
    });
  });
  document.addEventListener("click", function () {
    document.querySelectorAll(".has-drop.is-open").forEach(function (li) {
      li.classList.remove("is-open");
      li.querySelector("button").setAttribute("aria-expanded", "false");
    });
  });

  /* Scroll reveal */
  if ("IntersectionObserver" in window) {
    var io = new IntersectionObserver(
      function (entries) {
        entries.forEach(function (entry) {
          if (entry.isIntersecting) {
            entry.target.classList.add("is-visible");
            io.unobserve(entry.target);
          }
        });
      },
      { rootMargin: "0px 0px -8% 0px", threshold: 0.08 }
    );
    document.querySelectorAll(".reveal").forEach(function (el) { io.observe(el); });
  } else {
    document.querySelectorAll(".reveal").forEach(function (el) { el.classList.add("is-visible"); });
  }

  /* Estimate forms: validate then hand off to thank-you page.
     Production: point action at your form handler (Netlify Forms, Formspree,
     or CRM webhook) — see README. */
  document.querySelectorAll("[data-estimate-form]").forEach(function (form) {
    form.addEventListener("submit", function (e) {
      if (!form.checkValidity()) return; // browser shows native messages
      e.preventDefault();
      var btn = form.querySelector('button[type="submit"]');
      if (btn) { btn.disabled = true; btn.textContent = "Sending…"; }
      /* If a real endpoint is configured via data-endpoint, POST there first. */
      var endpoint = form.getAttribute("data-endpoint");
      var finish = function () { window.location.href = "/thank-you/"; };
      if (endpoint) {
        fetch(endpoint, { method: "POST", body: new FormData(form) })
          .then(finish)
          .catch(finish);
      } else {
        setTimeout(finish, 350);
      }
    });
  });

  /* Gallery lightbox */
  var lightbox = document.querySelector("[data-lightbox]");
  if (lightbox) {
    var lbImg = lightbox.querySelector("img");
    var lbCap = lightbox.querySelector(".lightbox__cap");
    document.querySelectorAll("[data-gallery-item]").forEach(function (item) {
      item.addEventListener("click", function () {
        var img = item.querySelector("img");
        lbImg.src = img.currentSrc || img.src;
        lbImg.alt = img.alt;
        if (lbCap) lbCap.textContent = item.getAttribute("data-caption") || img.alt;
        lightbox.classList.add("is-open");
        document.body.style.overflow = "hidden";
      });
    });
    var close = function () {
      lightbox.classList.remove("is-open");
      document.body.style.overflow = "";
    };
    lightbox.addEventListener("click", function (e) {
      if (e.target === lightbox || e.target.closest(".lightbox__close")) close();
    });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape") close();
    });
  }
})();
