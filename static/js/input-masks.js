/* Global input masks for Brazilian formats */
(function () {
  function onlyDigits(value) {
    return String(value || "").replace(/\D/g, "");
  }

  function formatBrDate(value) {
    var digits = onlyDigits(value).slice(0, 8);
    if (digits.length <= 2) return digits;
    if (digits.length <= 4) return digits.slice(0, 2) + "/" + digits.slice(2);
    return digits.slice(0, 2) + "/" + digits.slice(2, 4) + "/" + digits.slice(4);
  }

  function formatBrPhone(value) {
    var digits = onlyDigits(value).slice(0, 11);
    if (digits.length <= 2) return digits ? "(" + digits : "";
    if (digits.length <= 6) return "(" + digits.slice(0, 2) + ") " + digits.slice(2);
    if (digits.length <= 10) {
      return "(" + digits.slice(0, 2) + ") " + digits.slice(2, 6) + "-" + digits.slice(6);
    }
    return "(" + digits.slice(0, 2) + ") " + digits.slice(2, 7) + "-" + digits.slice(7);
  }

  function applyMasks(root) {
    var scope = root || document;
    scope.querySelectorAll('input[data-mask="br-date"]').forEach(function (input) {
      input.addEventListener("input", function () {
        input.value = formatBrDate(input.value);
      });
    });

    scope.querySelectorAll('input[data-mask="br-phone"]').forEach(function (input) {
      input.addEventListener("input", function () {
        input.value = formatBrPhone(input.value);
      });
    });
  }

  document.addEventListener("DOMContentLoaded", function () {
    applyMasks(document);
  });

  document.body.addEventListener("htmx:afterSwap", function (event) {
    applyMasks(event.target);
  });
})();
