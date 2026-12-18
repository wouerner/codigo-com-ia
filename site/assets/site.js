(function () {
  "use strict";

  // ---- Checklists saved in the browser -------------------------------
  var checks = document.querySelectorAll("input.progress-check");
  if (checks.length) {
    var prefix = "curso-ia:";
    checks.forEach(function (box) {
      var key = prefix + box.getAttribute("data-key");
      try {
        if (localStorage.getItem(key) === "1") box.checked = true;
      } catch (e) {}
      box.addEventListener("change", function () {
        try {
          if (box.checked) localStorage.setItem(key, "1");
          else localStorage.removeItem(key);
        } catch (e) {}
      });
    });
  }

  // ---- Tema claro / escuro -------------------------------------------
  var themeBtn = document.getElementById("theme-toggle");
  function isDark() {
    return document.documentElement.getAttribute("data-theme") === "dark";
  }
  function paintThemeButton() {
    if (!themeBtn) return;
    var dark = isDark();
    themeBtn.innerHTML = '<span aria-hidden="true">' + (dark ? "\u2600" : "\u263E") + "</span>";
    themeBtn.setAttribute("aria-label", dark ? "Ativar tema claro" : "Ativar tema escuro");
    themeBtn.setAttribute("title", dark ? "Tema claro" : "Tema escuro");
    themeBtn.setAttribute("aria-pressed", dark ? "true" : "false");
    var meta = document.querySelector('meta[name="theme-color"]');
    if (meta) meta.setAttribute("content", dark ? "#111419" : "#16181c");
  }
  paintThemeButton();
  if (themeBtn) {
    themeBtn.addEventListener("click", function () {
      var next = isDark() ? "light" : "dark";
      if (next === "dark") document.documentElement.setAttribute("data-theme", "dark");
      else document.documentElement.removeAttribute("data-theme");
      try { localStorage.setItem("curso-ia-theme", next); } catch (e) {}
      paintThemeButton();
    });
  }

  // ---- Slides --------------------------------------------------------
  var slides = Array.prototype.slice.call(document.querySelectorAll(".slide"));
  if (!slides.length) return;

  var pick = document.getElementById("deck-pick");
  var counter = document.getElementById("counter");
  var progress = document.getElementById("progress");
  var prev = document.getElementById("prev");
  var next = document.getElementById("next");
  var deckLink = document.getElementById("deck-link");

  function deckOf(n) {
    return slides.filter(function (s) { return Number(s.getAttribute("data-deck")) === n; });
  }

  var currentDeck = 1;
  var currentIdx = 0;

  function show(deck, idx, updateHash) {
    var list = deckOf(deck);
    if (!list.length) { deck = 1; list = deckOf(1); }
    currentDeck = deck;
    currentIdx = Math.max(0, Math.min(idx, list.length - 1));
    slides.forEach(function (s) { s.classList.remove("active"); });
    var active = list[currentIdx];
    active.classList.add("active");
    if (counter) counter.textContent = (currentIdx + 1) + " / " + list.length;
    if (progress) progress.style.width = (((currentIdx + 1) / list.length) * 100) + "%";
    if (pick) pick.value = String(deck);
    if (deckLink) {
      deckLink.innerHTML = '<a href="semana-' + deck + '.html">Página da Semana ' + deck + "</a>";
    }
    if (updateHash !== false) {
      var target = "#s" + deck + "-" + currentIdx;
      if (location.hash !== target) {
        try { history.replaceState(null, "", target); } catch (e) { location.hash = target; }
      }
    }
  }

  function parseHash() {
    var m = /^#s(\d+)-(\d+)$/.exec(location.hash);
    if (m) return { deck: Number(m[1]), idx: Number(m[2]) };
    return null;
  }

  function step(delta) {
    var list = deckOf(currentDeck);
    var nextIdx = currentIdx + delta;
    if (nextIdx < 0) {
      if (currentDeck > 1) show(currentDeck - 1, 9999);
      return;
    }
    if (nextIdx >= list.length) {
      if (currentDeck < 8) show(currentDeck + 1, 0);
      return;
    }
    show(currentDeck, nextIdx);
  }

  if (pick) {
    pick.addEventListener("change", function () {
      show(Number(pick.value), 0);
    });
  }
  if (prev) prev.addEventListener("click", function () { step(-1); });
  if (next) next.addEventListener("click", function () { step(1); });

  document.addEventListener("keydown", function (ev) {
    if (ev.target && /SELECT|INPUT|TEXTAREA/.test(ev.target.tagName)) return;
    if (ev.key === "ArrowRight" || ev.key === "PageDown" || ev.key === " ") { ev.preventDefault(); step(1); }
    else if (ev.key === "ArrowLeft" || ev.key === "PageUp") { ev.preventDefault(); step(-1); }
    else if (ev.key === "Home") { ev.preventDefault(); show(currentDeck, 0); }
    else if (ev.key === "End") { ev.preventDefault(); show(currentDeck, 9999); }
    else if (ev.key === "Escape") { location.href = "index.html"; }
  });

  window.addEventListener("hashchange", function () {
    var p = parseHash();
    if (p) show(p.deck, p.idx, false);
  });

  var start = parseHash();
  show(start ? start.deck : 1, start ? start.idx : 0, false);
})();
