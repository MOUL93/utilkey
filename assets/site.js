// UtilKey Global Config & UI Helpers
window.UTILKEY_CONFIG = {
  SITE_NAME: "UtilKey",
  SITE_URL: "https://utilkey.com"
};

(function () {
  // Instant ?embed=1 widget mode before paint (for blog iframe embeds)
  if (location.search.indexOf("embed=1") !== -1) {
    document.documentElement.classList.add("is-embed");
  }

  document.addEventListener("DOMContentLoaded", function () {
    // Inject clean attribution bar in ?embed=1 mode
    if (document.documentElement.classList.contains("is-embed")) {
      var isEnEmbed = document.documentElement.lang === "en";
      var credit = document.createElement("div");
      credit.className = "embed-credit";
      credit.innerHTML = isEnEmbed
        ? 'Powered by <a href="' + location.origin + location.pathname + '" target="_blank" rel="noopener">UtilKey (' + location.host + ') — Full Guide &amp; Breakdown ↗</a>'
        : '계산기 제공: <a href="' + location.origin + location.pathname + '" target="_blank" rel="noopener">UtilKey (' + location.host + ') — 전체 해설·가이드 보기 ↗</a>';
      var main = document.querySelector("main.container");
      if (main) main.appendChild(credit);
    }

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

    // Live offline proof badge (Privacy local tools)
    var offBadge = document.getElementById("uk-offline-badge");
    if (offBadge) {
      function updateOnlineBadge() {
        if (navigator.onLine) {
          offBadge.innerHTML = '<span class="live-dot"></span>로컬 엔진 준비 완료 · 서버 전송 <strong>0 Bytes</strong> (지금 와이파이를 꺼도 작동합니다)';
        } else {
          offBadge.innerHTML = '<span class="live-dot"></span>오프라인 모드 확인됨 · 인터넷 없이도 <strong>100% 정상 작동 중</strong>';
        }
      }
      updateOnlineBadge();
      window.addEventListener("online", updateOnlineBadge);
      window.addEventListener("offline", updateOnlineBadge);
    }

    // Manual AdSense slots are conditionally rendered at build time in scripts/build.py
  });
})();

// Global URL Query Sync & 1-Click Share Helper
window.UtilShare = (function () {
  function copyText(text, btn, okText) {
    function done() {
      if (!btn) return;
      if (!btn.dataset.origLabel) btn.dataset.origLabel = btn.textContent;
      btn.textContent = okText || "✓ 복사 완료";
      btn.classList.add("is-copied");
      clearTimeout(btn._copyTimer);
      btn._copyTimer = setTimeout(function () {
        btn.textContent = btn.dataset.origLabel;
        btn.classList.remove("is-copied");
      }, 1800);
    }
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(text).then(done).catch(fallback);
    } else {
      fallback();
    }
    function fallback() {
      var ta = document.createElement("textarea");
      ta.value = text;
      ta.style.position = "fixed";
      ta.style.opacity = "0";
      document.body.appendChild(ta);
      ta.select();
      try { document.execCommand("copy"); } catch (e) {}
      document.body.removeChild(ta);
      done();
    }
  }

  var _dirty = false;
  var _lastSync = null;
  function _markDirty() { _dirty = true; }
  if (typeof document !== "undefined" && document.addEventListener) {
    document.addEventListener("input", _markDirty, true);
    document.addEventListener("change", _markDirty, true);
    document.addEventListener("click", _markDirty, true);
  }

  function hydrate(ids) {
    if (!location.search || !ids || !ids.length) return;
    var params = new URLSearchParams(location.search);
    ids.forEach(function (id) {
      if (!params.has(id)) return;
      var el = document.getElementById(id);
      if (!el) return;
      var val = params.get(id);
      if (el.type === "checkbox") {
        el.checked = (val === "1" || val === "true");
      } else {
        el.value = val;
      }
    });
  }

  function sync(ids, extra, force) {
    if (!ids || !ids.length) return;
    _lastSync = { ids: ids, extra: extra };
    if (!history.replaceState || (!_dirty && !force)) return;
    var params = new URLSearchParams();
    if (location.search.indexOf("embed=1") !== -1) {
      params.set("embed", "1");
    }
    ids.forEach(function (id) {
      var el = document.getElementById(id);
      if (!el) return;
      if (el.type === "checkbox") {
        params.set(id, el.checked ? "1" : "0");
      } else if (el.value !== "") {
        params.set(id, el.value);
      }
    });
    if (extra) {
      Object.keys(extra).forEach(function (k) {
        if (extra[k] != null && extra[k] !== "") params.set(k, String(extra[k]));
      });
    }
    var qs = params.toString();
    var nextUrl = location.pathname + (qs ? "?" + qs : "");
    if (nextUrl === location.pathname + location.search) return;
    try { history.replaceState(null, "", nextUrl); } catch (e) {}
  }

  function bindBar(opts) {
    var isEn = document.documentElement.lang === "en";
    var linkBtn = document.getElementById("uk-copy-link");
    var sumBtn = document.getElementById("uk-copy-summary");
    if (linkBtn) {
      linkBtn.addEventListener("click", function () {
        _dirty = true;
        if (opts && opts.onBeforeCopy) opts.onBeforeCopy();
        else if (_lastSync) sync(_lastSync.ids, _lastSync.extra, true);
        copyText(location.href, linkBtn, isEn ? "✓ Link Copied" : "✓ 조건 링크 복사됨");
      });
    }
    if (sumBtn && opts && typeof opts.getSummary === "function") {
      sumBtn.addEventListener("click", function () {
        _dirty = true;
        if (opts.onBeforeCopy) opts.onBeforeCopy();
        else if (_lastSync) sync(_lastSync.ids, _lastSync.extra, true);
        var body = opts.getSummary();
        var suffix = isEn ? "\nFull Calculator: " : "\n상세 계산: ";
        copyText(body + suffix + location.href, sumBtn, isEn ? "✓ Summary Copied" : "✓ 요약 텍스트 복사됨");
      });
    }
    // Auto-inject 1-click blog iframe embed button into every share-bar
    var actions = document.querySelector(".share-bar .share-actions");
    if (actions && !document.getElementById("uk-copy-embed")) {
      var embBtn = document.createElement("button");
      embBtn.type = "button";
      embBtn.id = "uk-copy-embed";
      embBtn.className = "btn btn-secondary btn-sm";
      embBtn.textContent = isEn ? "Embed Widget (HTML)" : "블로그 퍼가기 (HTML)";
      embBtn.addEventListener("click", function () {
        var cleanUrl = location.origin + location.pathname;
        var fallbackTitle = isEn ? "UtilKey Calculator" : "UtilKey 계산기";
        var title = (document.querySelector("h1.page-title")?.textContent || fallbackTitle).trim();
        var creditPrefix = isEn ? "Calculator by " : "계산기 제공: ";
        var snippet =
          '<iframe src="' + cleanUrl + '?embed=1" title="' + title.replace(/"/g, "") +
          '" style="width:100%;min-height:680px;border:1px solid #E5E7EB;border-radius:14px;" loading="lazy"></iframe>\n' +
          '<p style="font-size:12px;color:#6B7280;margin:6px 0 0;">' + creditPrefix + '<a href="' + cleanUrl +
          '" target="_blank" rel="noopener">' + title + ' (UtilKey)</a></p>';
        copyText(snippet, embBtn, isEn ? "✓ Embed HTML Copied" : "✓ 임베드 HTML 복사됨");
      });
      actions.appendChild(embBtn);
    }
  }

  return { hydrate: hydrate, sync: sync, copyText: copyText, bindBar: bindBar };
})();

// Global 3-Layer Onboarding Helper (Inline ? Popover + Dynamic Next Action Banner)
window.UtilGuide = (function () {
  var pop = null;
  var activeBtn = null;

  function ensurePopover() {
    if (pop) return pop;
    pop = document.createElement("div");
    pop.className = "uk-popover";
    pop.setAttribute("role", "tooltip");
    pop.hidden = true;
    document.body.appendChild(pop);
    return pop;
  }

  function closeTip() {
    if (activeBtn) {
      activeBtn.setAttribute("aria-expanded", "false");
      activeBtn = null;
    }
    if (pop) pop.hidden = true;
  }

  function openTip(btn) {
    var text = btn.getAttribute("data-tip");
    if (!text) return;
    if (activeBtn === btn && pop && !pop.hidden) {
      closeTip();
      return;
    }
    closeTip();
    var el = ensurePopover();
    el.textContent = text;
    el.hidden = false;
    activeBtn = btn;
    btn.setAttribute("aria-expanded", "true");

    var rect = btn.getBoundingClientRect();
    var pw = el.offsetWidth;
    var ph = el.offsetHeight;
    var margin = 12;
    var left = rect.left + rect.width / 2 - pw / 2;
    left = Math.max(margin, Math.min(window.innerWidth - pw - margin, left));
    var top = rect.top - ph - 8;
    if (top < margin) top = rect.bottom + 8;
    el.style.left = Math.round(left) + "px";
    el.style.top = Math.round(top) + "px";
  }

  document.addEventListener("click", function (e) {
    var btn = e.target && e.target.closest ? e.target.closest(".uk-tip[data-tip]") : null;
    if (btn) {
      e.preventDefault();
      e.stopPropagation();
      openTip(btn);
      return;
    }
    if (pop && !pop.hidden && !pop.contains(e.target)) {
      closeTip();
    }
  });

  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape") closeTip();
  });

  window.addEventListener("scroll", closeTip, { passive: true });
  window.addEventListener("resize", closeTip, { passive: true });

  function setNextAction(id, cfg) {
    var box = document.getElementById(id);
    if (!box) return;
    if (!cfg || !cfg.text) {
      box.hidden = true;
      return;
    }
    box.hidden = false;
    box.className = "uk-next-action" + (cfg.tone === "good" ? " is-good" : cfg.tone === "warn" ? " is-warn" : "");
    box.innerHTML = "";
    var msg = document.createElement("div");
    msg.className = "uk-next-msg";
    msg.innerHTML = cfg.text;
    box.appendChild(msg);
    if (cfg.ctaLabel) {
      if (typeof cfg.onCtaClick === "function") {
        var btn = document.createElement("button");
        btn.type = "button";
        btn.className = "uk-next-cta";
        btn.textContent = cfg.ctaLabel;
        btn.addEventListener("click", cfg.onCtaClick);
        box.appendChild(btn);
      } else if (cfg.ctaHref) {
        var a = document.createElement("a");
        a.className = "uk-next-cta";
        a.href = cfg.ctaHref;
        a.textContent = cfg.ctaLabel;
        box.appendChild(a);
      }
    }
  }

  return { setNextAction: setNextAction, closeTip: closeTip };
})();
