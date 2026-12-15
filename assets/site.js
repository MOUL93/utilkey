// UtilKey Global Config & UI Helpers
window.UTILKEY_CONFIG = {
  SITE_NAME: "UtilKey",
  SITE_URL: "https://utilkey.com",
  ADSENSE_CLIENT_ID: "ca-pub-2578674255294079",
  ADSENSE_SLOT_TOP: "",
  ADSENSE_SLOT_MID: ""
};

(function () {
  document.addEventListener("DOMContentLoaded", function () {
    // Mobile menu toggle
    var btn = document.getElementById("uk-mobile-btn");
    var nav = document.getElementById("uk-mobile-nav");
    if (btn && nav) {
      btn.addEventListener("click", function () {
        var open = nav.classList.toggle("open");
        btn.setAttribute("aria-expanded", open ? "true" : "false");
      });
    }

    // Contact form confirmation state (?sent=1)
    var sentBanner = document.getElementById("uk-contact-sent");
    if (sentBanner && location.search.indexOf("sent=1") !== -1) {
      sentBanner.classList.remove("hidden");
    }

    // Home/Hub search & category filtering
    var searchInput = document.getElementById("uk-tool-search");
    var filterBtns = document.querySelectorAll("[data-filter]");
    var cards = document.querySelectorAll("[data-category]");
    var activeCat = "all";

    function applyFilter() {
      var q = searchInput ? searchInput.value.trim().toLowerCase() : "";
      cards.forEach(function (card) {
        var cat = card.getAttribute("data-category") || "";
        var text = (card.textContent || "").toLowerCase();
        var catOk = activeCat === "all" || cat === activeCat;
        var qOk = !q || text.indexOf(q) !== -1;
        card.classList.toggle("hidden", !(catOk && qOk));
      });
    }

    if (searchInput) {
      searchInput.addEventListener("input", applyFilter);
      // Cmd+K / Ctrl+K / '/' shortcut focuses tool search (Linear / Raycast UX)
      document.addEventListener("keydown", function (e) {
        if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === "k") {
          e.preventDefault();
          searchInput.focus();
          searchInput.select();
        }
      });
    }
    filterBtns.forEach(function (b) {
      b.addEventListener("click", function () {
        activeCat = b.getAttribute("data-filter") || "all";
        filterBtns.forEach(function (x) { x.classList.toggle("active", x === b); });
        applyFilter();
      });
    });

    // Optional manual ad slots (script tag is already statically placed in <head>)
    var cfg = window.UTILKEY_CONFIG;
    if (cfg.ADSENSE_CLIENT_ID) {
      document.querySelectorAll(".uk-ad-slot").forEach(function (box) {
        var slotId = box.dataset.slotType === "mid" ? cfg.ADSENSE_SLOT_MID : cfg.ADSENSE_SLOT_TOP;
        if (!slotId) return;
        box.classList.add("is-active");
        box.innerHTML =
          '<ins class="adsbygoogle" style="display:block" data-ad-client="' +
          cfg.ADSENSE_CLIENT_ID +
          '" data-ad-slot="' +
          slotId +
          '" data-ad-format="auto" data-full-width-responsive="true"></ins>';
        try { (window.adsbygoogle = window.adsbygoogle || []).push({}); } catch (e) {}
      });
    }
  });
})();
