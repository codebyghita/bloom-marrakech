/* Bouquet page: delivery fee by zone, live total, card message counter,
   and the WhatsApp reservation message. Nothing is saved on the site. */
(function () {
  "use strict";

  var form = document.getElementById("order-form");
  if (!form) {
    return;
  }

  var t = form.dataset;
  var zoneSelect = document.getElementById("delivery-zone");
  var dateInput = document.getElementById("delivery-date");
  var nameInput = document.getElementById("full-name");
  var phoneInput = document.getElementById("phone");
  var addressInput = document.getElementById("address");
  var message = document.getElementById("card-message");
  var messageCount = document.getElementById("card-message-count");
  var sumDelivery = document.getElementById("sum-delivery-value");
  var sumTotal = document.getElementById("sum-total-value");
  var orderBody = document.getElementById("order-body");
  var confirmed = document.getElementById("order-confirmed");
  var recap = document.getElementById("order-recap");
  var fallback = document.getElementById("wa-fallback");
  var reserveLink = document.getElementById("wa-reserve");

  var basePrice = Number(t.price) || 0;
  var currency = t.mad || " MAD";
  var labelZoneNone = t.labelZoneNone || "";
  var bouquetName = t.bouquetName || "";
  var whatsapp = t.whatsapp || "";
  var separator = t.recapSep || " \u00b7 ";

  function money(amount) {
    /* U+2066 / U+2069 isolate the price, otherwise Arabic pages show
       "MAD 810" instead of "810 MAD". */
    return "\u2066" + String(amount).replace(/\B(?=(\d{3})+(?!\d))/g, "\u00a0") + currency + "\u2069";
  }

  function selectedZone() {
    if (!zoneSelect || !zoneSelect.value) {
      return null;
    }
    return zoneSelect.options[zoneSelect.selectedIndex];
  }

  function currentFee() {
    var option = selectedZone();
    if (!option) {
      return null;
    }
    var fee = Number(option.getAttribute("data-fee"));
    return isNaN(fee) ? 0 : fee;
  }

  function formatDate(value) {
    if (!value) {
      return "";
    }
    var parts = value.split("-");
    if (parts.length !== 3) {
      return value;
    }
    return parts[2] + "/" + parts[1] + "/" + parts[0];
  }

  function cardDesign() {
    var checked = form.querySelector('input[name="card-design"]:checked');
    if (!checked) {
      return "";
    }
    var label = checked.closest("label");
    var name = label ? label.querySelector("span.block") : null;
    return name ? name.textContent.trim() : "";
  }

  function valueOf(input) {
    return input ? input.value.trim() : "";
  }

  function todayISO() {
    var now = new Date();
    var month = String(now.getMonth() + 1);
    var day = String(now.getDate());
    return now.getFullYear() + "-" + (month.length < 2 ? "0" + month : month) + "-" + (day.length < 2 ? "0" + day : day);
  }

  function render() {
    var option = selectedZone();
    var fee = currentFee();
    var total = basePrice + (fee || 0);

    if (sumDelivery) {
      sumDelivery.textContent = option ? option.textContent : labelZoneNone;
      if (option) {
        sumDelivery.classList.remove("text-charcoal-deep/45");
      } else {
        sumDelivery.classList.add("text-charcoal-deep/45");
      }
    }
    if (sumTotal) {
      sumTotal.textContent = money(total);
    }
  }

  function buildMessage() {
    var option = selectedZone();
    var total = basePrice + (currentFee() || 0);
    var lines = [t.intro || "", ""];

    lines.push((t.labelBouquet || "") + ": " + bouquetName);
    lines.push((t.labelPrice || "") + ": " + money(basePrice));
    if (option) {
      lines.push((t.labelDelivery || "") + ": " + option.textContent.trim());
    }
    lines.push((t.labelTotal || "") + ": " + money(total));
    if (dateInput && dateInput.value) {
      lines.push((t.labelDate || "") + ": " + formatDate(dateInput.value));
    }
    lines.push((t.labelName || "") + ": " + valueOf(nameInput));
    lines.push((t.labelPhone || "") + ": " + valueOf(phoneInput));
    lines.push((t.labelAddress || "") + ": " + valueOf(addressInput));

    var design = cardDesign();
    if (design) {
      lines.push((t.labelCard || "") + ": " + design);
    }
    if (valueOf(message)) {
      lines.push((t.labelMessage || "") + ": " + valueOf(message));
    }

    lines.push("");
    lines.push((t.labelPayment || "") + ": " + (t.paymentValue || ""));
    if (t.thanks) {
      lines.push("", t.thanks);
    }

    return lines.join("\n");
  }

  function buildUrl() {
    return whatsapp + "?text=" + encodeURIComponent(buildMessage());
  }

  function refreshLink() {
    if (reserveLink) {
      reserveLink.href = buildUrl();
    }
  }

  function updateConfirmation() {
    var option = selectedZone();
    var total = basePrice + (currentFee() || 0);
    var parts = [bouquetName, money(total)];

    if (option) {
      parts.push(option.textContent.trim());
    }
    if (dateInput && dateInput.value) {
      parts.push(formatDate(dateInput.value));
    }

    if (recap) {
      recap.textContent = parts.join(separator);
    }
    if (orderBody) {
      orderBody.classList.add("hidden");
    }
    if (confirmed) {
      confirmed.classList.remove("hidden");
      confirmed.scrollIntoView({ behavior: "smooth", block: "center" });
    }
    if (fallback) {
      fallback.href = buildUrl();
    }
  }

  if (dateInput) {
    dateInput.min = todayISO();
  }

  if (zoneSelect) {
    zoneSelect.addEventListener("change", render);
  }

  if (message && messageCount) {
    var max = message.getAttribute("maxlength") || "200";
    var updateCount = function () {
      messageCount.textContent = message.value.length + " / " + max;
    };
    message.addEventListener("input", updateCount);
    updateCount();
  }

  /* Keep the real link up to date, so a normal click always works
     (no popup blocker, no window.open). */
  form.addEventListener("input", refreshLink);
  form.addEventListener("change", refreshLink);

  if (reserveLink) {
    reserveLink.addEventListener("click", function (event) {
      if (typeof form.checkValidity === "function" && !form.checkValidity()) {
        event.preventDefault();
        if (typeof form.reportValidity === "function") {
          form.reportValidity();
        }
        return;
      }
      reserveLink.href = buildUrl();
      updateConfirmation();
    });
  }

  /* Enter key in the form: same validation, opens in the same tab. */
  form.addEventListener("submit", function (event) {
    event.preventDefault();
    if (typeof form.checkValidity === "function" && !form.checkValidity()) {
      if (typeof form.reportValidity === "function") {
        form.reportValidity();
      }
      return;
    }
    updateConfirmation();
    window.location.assign(buildUrl());
  });

  render();
  refreshLink();
})();
