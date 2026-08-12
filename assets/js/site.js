/* ============================================================
   Rohan Gangakhedkar — site behaviour
   No dependencies. Everything degrades to working HTML.
   ============================================================ */
(function () {
  "use strict";

  var reduced = window.matchMedia &&
    window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* ---------- footer year ---------- */
  var yr = document.getElementById("yr");
  if (yr) yr.textContent = new Date().getFullYear();

  /* ---------- reveal on scroll ---------- */
  var reveals = document.querySelectorAll(".reveal");
  if (!("IntersectionObserver" in window) || reduced) {
    Array.prototype.forEach.call(reveals, function (el) { el.classList.add("is-in"); });
  } else {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) { e.target.classList.add("is-in"); io.unobserve(e.target); }
      });
    }, { rootMargin: "0px 0px -8% 0px", threshold: 0.08 });
    Array.prototype.forEach.call(reveals, function (el) { io.observe(el); });
  }

  /* ---------- project cards: load motion only on demand ----------
     The GIFs are multi-megabyte. Nothing animated is fetched until
     the pointer actually asks for it.                              */
  Array.prototype.forEach.call(document.querySelectorAll(".pcard.has-motion"), function (card) {
    var media = card.querySelector(".pcard__motion");
    if (!media) return;
    var loaded = false;

    function wake() {
      if (!loaded) {
        loaded = true;
        if (media.tagName === "VIDEO") {
          var s = document.createElement("source");
          s.src = media.dataset.src;
          s.type = "video/mp4";
          media.appendChild(s);
          media.load();
        } else {
          media.src = media.dataset.src;
        }
      }
      if (media.tagName === "VIDEO") {
        // Set the property, not just the attribute — some browsers only honour
        // the property when deciding whether autoplay is allowed.
        media.muted = true;
        var p = media.play();
        if (p && p.catch) p.catch(function () { /* autoplay blocked; poster stays */ });
      }
    }
    function rest() {
      if (media.tagName === "VIDEO" && !media.paused) media.pause();
    }

    card.addEventListener("mouseenter", wake);
    card.addEventListener("focus", wake);
    card.addEventListener("mouseleave", rest);
    card.addEventListener("blur", rest);
    card.addEventListener("touchstart", wake, { passive: true });
  });
})();
