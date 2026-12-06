/*
 * Language switching.
 * Order of choice: ?lang= in the URL  ->  saved choice (localStorage)  ->  browser language  ->  Kazakh.
 * Elements opt in with:
 *   data-i18n="key"                      -> textContent
 *   data-i18n-attr="attr:key;attr2:key2" -> attributes (aria-label, content, ...)
 */
(function () {
  "use strict";

  var SUPPORTED = ["kk", "ru", "en"];
  var DEFAULT_LANG = "kk";
  var STORAGE_KEY = "lang";

  function readStored() {
    try { return localStorage.getItem(STORAGE_KEY); } catch (e) { return null; }
  }

  function store(lang) {
    try { localStorage.setItem(STORAGE_KEY, lang); } catch (e) { /* private mode: ignore */ }
  }

  function detectLang() {
    var fromUrl = new URLSearchParams(window.location.search).get("lang");
    if (SUPPORTED.indexOf(fromUrl) !== -1) return fromUrl;

    var stored = readStored();
    if (SUPPORTED.indexOf(stored) !== -1) return stored;

    var browser = (navigator.language || "").slice(0, 2).toLowerCase();
    if (SUPPORTED.indexOf(browser) !== -1) return browser;

    return DEFAULT_LANG;
  }

  function t(lang, key) {
    var dict = window.I18N && window.I18N[lang];
    if (dict && Object.prototype.hasOwnProperty.call(dict, key)) return dict[key];
    var en = window.I18N && window.I18N.en;
    if (en && Object.prototype.hasOwnProperty.call(en, key)) return en[key];
    return null; // keep the HTML fallback text
  }

  function apply(lang) {
    document.documentElement.lang = lang;

    document.querySelectorAll("[data-i18n]").forEach(function (el) {
      var value = t(lang, el.getAttribute("data-i18n"));
      if (value !== null) el.textContent = value;
    });

    document.querySelectorAll("[data-i18n-attr]").forEach(function (el) {
      el.getAttribute("data-i18n-attr").split(";").forEach(function (pair) {
        var parts = pair.split(":");
        if (parts.length !== 2) return;
        var value = t(lang, parts[1].trim());
        if (value !== null) el.setAttribute(parts[0].trim(), value);
      });
    });

    document.querySelectorAll("[data-lang]").forEach(function (btn) {
      btn.setAttribute("aria-pressed", String(btn.getAttribute("data-lang") === lang));
    });

    // Keep the language in the address bar so a copied link opens in the same language.
    var url = new URL(window.location.href);
    url.searchParams.set("lang", lang);
    history.replaceState(null, "", url);

    // Also carry it on internal links, so the choice survives even when localStorage is blocked (RV-01).
    document.querySelectorAll("a[href]").forEach(function (a) {
      var raw = a.getAttribute("href");
      if (/^(#|mailto:|tel:)/i.test(raw)) return; // absolute same-site links are kept: they are re-tagged on every switch
      var target = new URL(raw, window.location.href);
      if (target.origin !== window.location.origin || !/\.html$/.test(target.pathname)) return;
      target.searchParams.set("lang", lang);
      a.setAttribute("href", target.href);
    });

    document.dispatchEvent(new CustomEvent("languagechange", { detail: { lang: lang } }));
  }

  function setLang(lang) {
    if (SUPPORTED.indexOf(lang) === -1) return;
    store(lang);
    apply(lang);
  }

  window.SiteI18n = {
    t: function (key) { return t(document.documentElement.lang, key); },
    setLang: setLang
  };

  document.addEventListener("DOMContentLoaded", function () {
    document.querySelectorAll("[data-lang]").forEach(function (btn) {
      btn.addEventListener("click", function () { setLang(btn.getAttribute("data-lang")); });
    });
    var lang = detectLang();
    store(lang);
    apply(lang);
  });
})();
