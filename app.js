(function () {
  "use strict";

  /* ---------- Language ---------- */
  var langBtn = document.getElementById("langBtn");
  function applyLang(lang) {
    document.documentElement.lang = lang;
    document.documentElement.dir = lang === "ar" ? "rtl" : "ltr";
    if (langBtn) langBtn.textContent = lang === "ar" ? "EN" : "AR";
    try { localStorage.setItem("lang", lang); } catch (e) {}
  }
  if (langBtn) {
    applyLang(document.documentElement.lang === "en" ? "en" : "ar");
    langBtn.addEventListener("click", function () {
      applyLang(document.documentElement.lang === "ar" ? "en" : "ar");
    });
  }

  /* ---------- Sticky header shadow ---------- */
  var hdr = document.getElementById("hdr");
  if (hdr) {
    var onScroll = function () {
      hdr.classList.toggle("is-stuck", window.scrollY > 8);
    };
    window.addEventListener("scroll", onScroll, { passive: true });
    onScroll();
  }

  /* ---------- Reveal on scroll ---------- */
  var reveals = [].slice.call(document.querySelectorAll(".reveal"));
  if ("IntersectionObserver" in window && reveals.length) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add("in"); io.unobserve(en.target); }
      });
    }, { rootMargin: "0px 0px -8% 0px", threshold: 0.08 });
    reveals.forEach(function (el) { io.observe(el); });
  } else {
    reveals.forEach(function (el) { el.classList.add("in"); });
  }

  /* ---------- Project filters ---------- */
  var grid = document.getElementById("grid");
  if (!grid) return;

  var cards = [].slice.call(grid.querySelectorAll(".card"));
  var chips = [].slice.call(document.querySelectorAll("[data-area-btn]"));
  var fDev = document.getElementById("fDev");
  var fPrice = document.getElementById("fPrice");
  var fSort = document.getElementById("fSort");
  var fSearch = document.getElementById("fSearch");
  var countEl = document.getElementById("count");
  var emptyEl = document.getElementById("empty");

  var state = { area: "all", dev: "all", min: 0, max: Infinity, q: "", sort: "price-asc" };

  function txt(ar, en) {
    return document.documentElement.lang === "en" ? en : ar;
  }

  function apply() {
    var shown = 0;
    cards.forEach(function (c) {
      var price = parseInt(c.dataset.price, 10) || 0;
      var ok = (state.area === "all" || c.dataset.area === state.area) &&
               (state.dev === "all" || c.dataset.dev === state.dev) &&
               price >= state.min && price <= state.max &&
               (state.q === "" || (c.dataset.name || "").toLowerCase().indexOf(state.q) > -1);
      c.hidden = !ok;
      if (ok) shown++;
    });
    if (emptyEl) emptyEl.hidden = shown !== 0;
    if (countEl) {
      countEl.textContent = shown + " " + txt("مشروع معروض من " + cards.length, "of " + cards.length + " projects shown");
    }
  }

  function sortCards() {
    var arr = cards.slice();
    arr.sort(function (a, b) {
      var pa = parseInt(a.dataset.price, 10) || 0, pb = parseInt(b.dataset.price, 10) || 0;
      var ya = parseInt(a.dataset.year, 10) || 0, yb = parseInt(b.dataset.year, 10) || 0;
      if (state.sort === "price-desc") return pb - pa;
      if (state.sort === "year-asc") return ya - yb;
      return pa - pb;
    });
    arr.forEach(function (c) { grid.appendChild(c); });
  }

  chips.forEach(function (b) {
    b.addEventListener("click", function () {
      chips.forEach(function (x) { x.classList.remove("is-on"); });
      b.classList.add("is-on");
      state.area = b.dataset.areaBtn;
      apply();
    });
  });

  if (fDev) fDev.addEventListener("change", function () { state.dev = fDev.value; apply(); });
  if (fPrice) fPrice.addEventListener("change", function () {
    var v = fPrice.value;
    if (v === "all") { state.min = 0; state.max = Infinity; }
    else { var parts = v.split("-"); state.min = parseInt(parts[0], 10); state.max = parseInt(parts[1], 10); }
    apply();
  });
  if (fSort) fSort.addEventListener("change", function () { state.sort = fSort.value; sortCards(); });
  if (fSearch) fSearch.addEventListener("input", function () {
    state.q = fSearch.value.trim().toLowerCase();
    apply();
  });

  sortCards();
  apply();
})();
