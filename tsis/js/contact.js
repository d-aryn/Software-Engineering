/*
 * Contact form: client-side validation, then opens the visitor's email app (mailto).
 * No data is sent to or stored on the server (InfinityFree free hosting blocks PHP mail anyway).
 */
(function () {
  "use strict";

  // Public university address (no phone or personal accounts are published).
  var CONTACT_EMAIL = "d_nursadyk@kbtu.kz";

  var EMAIL_RE = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

  function msg(key) { return window.SiteI18n ? window.SiteI18n.t(key) : key; }

  function validate(form) {
    var errors = {};
    var name = form.name.value.trim();
    var email = form.email.value.trim();
    var message = form.message.value.trim();

    if (!name) errors.name = "contact.err.required";
    if (!email) errors.email = "contact.err.required";
    else if (!EMAIL_RE.test(email)) errors.email = "contact.err.email";
    if (!message) errors.message = "contact.err.required";
    else if (message.length < 10) errors.message = "contact.err.short";

    return errors;
  }

  function showErrors(form, errors) {
    ["name", "email", "message"].forEach(function (field) {
      var input = form[field];
      var out = document.getElementById("cf-" + field + "-error");
      var key = errors[field];
      out.textContent = key ? msg(key) : "";
      out.setAttribute("data-key", key || "");
      input.setAttribute("aria-invalid", key ? "true" : "false");
    });
  }

  document.addEventListener("DOMContentLoaded", function () {
    var form = document.getElementById("contact-form");
    var status = document.getElementById("cf-status");
    if (!form) return;

    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var errors = validate(form);
      showErrors(form, errors);

      var first = Object.keys(errors)[0];
      if (first) {
        // D-08: WebKit did not scroll the focused field into view; it stayed hidden above the sticky header.
        form[first].focus({ preventScroll: true });
        form[first].scrollIntoView({ block: "center" });
        status.textContent = "";
        return;
      }

      var subject = msg("contact.subject").replace("{name}", form.name.value.trim());
      var body = form.message.value.trim() + "\n\n— " + form.name.value.trim() + " <" + form.email.value.trim() + ">";
      status.textContent = msg("contact.ok");
      status.setAttribute("data-key", "contact.ok");
      window.location.href = "mailto:" + CONTACT_EMAIL +
        "?subject=" + encodeURIComponent(subject) +
        "&body=" + encodeURIComponent(body);
    });

    // Re-translate visible messages when the language changes.
    document.addEventListener("languagechange", function () {
      document.querySelectorAll(".contact-form [data-key]").forEach(function (el) {
        var key = el.getAttribute("data-key");
        if (key) el.textContent = msg(key);
      });
    });
  });
})();
