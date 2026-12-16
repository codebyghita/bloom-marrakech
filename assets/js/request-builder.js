/* Shared request builder: flowers + stems -> live summary -> WhatsApp message.
   Used by riads, restaurants and hotels. No prices, nothing is saved. */
(function () {
  "use strict";

  var root = document.getElementById("request-builder");
  if (!root) return;

  var t = root.dataset;
  var arrangementsEl = document.getElementById("arrangements");
  var template = document.getElementById("arrangement-template");
  var addBtn = document.getElementById("add-arrangement");
  var summaryEl = document.getElementById("summary-body");
  var sendBtn = document.getElementById("send-request");
  var hint = document.getElementById("form-hint");
  var venueInput = document.getElementById("venue-name");
  var dateInput = document.getElementById("event-date");
  var scheduleSelect = document.getElementById("schedule-select");

  var ACTIVE_AREA = ["bg-dusty-rose", "text-canvas-ivory", "border-dusty-rose"];
  var IDLE_AREA = ["text-charcoal-deep/70", "border-antique-gold/40", "hover:bg-powder-pink/40"];

  function clamp(n) {
    if (isNaN(n) || n < 0) return 0;
    return Math.min(n, 999);
  }

  function addArrangement() {
    var card = template.content.firstElementChild.cloneNode(true);
    var firstChip = card.querySelector(".area-chip");
    if (firstChip) {
      firstChip.classList.add.apply(firstChip.classList, ACTIVE_AREA);
      firstChip.classList.remove.apply(firstChip.classList, IDLE_AREA);
      firstChip.setAttribute("aria-pressed", "true");
    }
    arrangementsEl.appendChild(card);
    refreshControls();
    update();
  }

  function refreshControls() {
    var cards = arrangementsEl.querySelectorAll(".arrangement-card");
    cards.forEach(function (card, i) {
      var title = card.querySelector(".arrangement-title");
      if (title) title.textContent = t.labelArrangement + " " + (i + 1);
      var remove = card.querySelector(".remove-arrangement");
      if (remove) remove.classList.toggle("invisible", cards.length < 2);
    });
  }

  function selectArea(chip) {
    var card = chip.closest(".arrangement-card");
    card.querySelectorAll(".area-chip").forEach(function (other) {
      other.classList.remove.apply(other.classList, ACTIVE_AREA);
      other.classList.add.apply(other.classList, IDLE_AREA);
      other.setAttribute("aria-pressed", "false");
    });
    chip.classList.add.apply(chip.classList, ACTIVE_AREA);
    chip.classList.remove.apply(chip.classList, IDLE_AREA);
    chip.setAttribute("aria-pressed", "true");
    update();
  }

  function toggleChoice(card) {
    var checked = card.querySelector(".florist-choice").checked;
    card.querySelector(".flowers-wrap").classList.toggle("opacity-40", checked);
    card.querySelector(".flowers-wrap").classList.toggle("pointer-events-none", checked);
    card.querySelector(".other-wrap").classList.toggle("opacity-40", checked);
    card.querySelector(".other-wrap").classList.toggle("pointer-events-none", checked);
  }

  function readArrangements() {
    return Array.prototype.map.call(
      arrangementsEl.querySelectorAll(".arrangement-card"),
      function (card, i) {
        var active = card.querySelector('.area-chip[aria-pressed="true"]');
        var choice = card.querySelector(".florist-choice").checked;
        var flowers = [];

        if (!choice) {
          card.querySelectorAll(".qty-input").forEach(function (input) {
            var qty = clamp(parseInt(input.value, 10));
            if (qty > 0) flowers.push({ name: input.dataset.flowerLabel, qty: qty });
          });

          var otherName = card.querySelector(".other-name").value.trim();
          var otherQty = clamp(parseInt(card.querySelector(".other-qty").value, 10));
          if (otherName && otherQty > 0) flowers.push({ name: otherName, qty: otherQty });
        }

        var total = flowers.reduce(function (sum, f) {
          return sum + f.qty;
        }, 0);

        return {
          index: i + 1,
          area: active ? active.dataset.area : "",
          choice: choice,
          flowers: flowers,
          total: total,
        };
      }
    );
  }

  function formatDate(value) {
    if (!value) return "";
    var parts = value.split("-");
    if (parts.length !== 3) return value;
    return parts[2] + "/" + parts[1] + "/" + parts[0];
  }

  function scheduleLabel() {
    if (!scheduleSelect || scheduleSelect.selectedIndex < 0) return "";
    var option = scheduleSelect.options[scheduleSelect.selectedIndex];
    return option.dataset.msg || option.textContent.trim();
  }

  function line(className, text) {
    var p = document.createElement("p");
    p.className = className;
    p.textContent = text;
    return p;
  }

  function renderSummary() {
    var arrangements = readArrangements();
    var venue = venueInput.value.trim();
    var date = formatDate(dateInput.value);
    var grandTotal = arrangements.reduce(function (sum, a) {
      return sum + a.total;
    }, 0);
    var hasFlowers = arrangements.some(function (a) {
      return a.total > 0 || a.choice;
    });

    summaryEl.textContent = "";

    if (!venue && !date && !hasFlowers) {
      summaryEl.appendChild(line("font-body-sm text-body-sm text-charcoal-deep/50 italic", t.labelEmpty));
      return;
    }

    if (venue) summaryEl.appendChild(line("font-body-sm text-body-sm text-charcoal-deep", t.venueWord + ": " + venue));
    if (date) {
      summaryEl.appendChild(
        line("font-body-sm text-body-sm text-charcoal-deep/80", t.dateWord + ": " + date + (scheduleLabel() ? " \u2014 " + scheduleLabel() : ""))
      );
    }

    arrangements.forEach(function (a) {
      if (a.total === 0 && !a.choice) return;

      var heading = t.labelArrangement + " " + a.index + (a.area ? " \u00b7 " + a.area : "");
      summaryEl.appendChild(line("mt-3 font-label-caps text-label-caps uppercase tracking-widest text-antique-gold font-semibold", heading));

      if (a.choice) {
        summaryEl.appendChild(line("font-body-sm text-body-sm text-charcoal-deep/75", "\u2022 " + t.labelFlorist));
      } else {
        a.flowers.forEach(function (f) {
          summaryEl.appendChild(
            line("font-body-sm text-body-sm text-charcoal-deep/75", "\u2022 " + f.name + " \u2014 " + f.qty + " " + t.labelStems)
          );
        });
      }
    });

    if (hasFlowers) {
      var totalRow = document.createElement("div");
      totalRow.className = "mt-4 pt-3 border-t border-antique-gold/25 flex items-center justify-between";
      var label = document.createElement("span");
      label.className = "font-label-caps text-label-caps uppercase tracking-widest text-charcoal-deep/60";
      label.textContent = t.labelTotal;
      var value = document.createElement("span");
      value.className = "font-title text-title text-dusty-rose font-semibold";
      value.textContent = grandTotal + " " + t.labelStems;
      totalRow.appendChild(label);
      totalRow.appendChild(value);
      summaryEl.appendChild(totalRow);
    }
  }

  function buildMessage() {
    var arrangements = readArrangements();
    var venue = venueInput.value.trim();
    var date = formatDate(dateInput.value);
    var grandTotal = arrangements.reduce(function (sum, a) {
      return sum + a.total;
    }, 0);
    var lines = [t.intro, ""];

    lines.push(t.venueWord + ": " + venue);
    lines.push(t.dateWord + ": " + date + (scheduleLabel() ? " \u2014 " + scheduleLabel() : ""));
    lines.push("");

    arrangements.forEach(function (a) {
      if (a.total === 0 && !a.choice) return;
      lines.push(t.labelArrangement + " " + a.index + (a.area ? " \u00b7 " + a.area : ""));
      if (a.choice) {
        lines.push("- " + t.labelFlorist);
      } else {
        a.flowers.forEach(function (f) {
          lines.push("- " + f.name + ": " + f.qty + " " + t.labelStems);
        });
      }
      lines.push("");
    });

    lines.push(t.labelTotal + ": " + grandTotal + " " + t.labelStems);
    lines.push("", t.msgThanks);

    return lines.join("\n");
  }

  function sendUrl() {
    return t.whatsapp + "?text=" + encodeURIComponent(buildMessage());
  }

  /* The link is kept ready at all times, so a normal click works even if a
     popup blocker would have refused window.open(). */
  function refreshLink() {
    if (sendBtn && sendBtn.tagName === "A") {
      sendBtn.href = sendUrl();
    }
  }

  function update() {
    renderSummary();
    refreshLink();
    if (!hint.classList.contains("hidden") && venueInput.value.trim() && dateInput.value) {
      hint.classList.add("hidden");
      venueInput.classList.remove("ring-2", "ring-dusty-rose/60");
      dateInput.classList.remove("ring-2", "ring-dusty-rose/60");
    }
  }

  function send(event) {
    var venue = venueInput.value.trim();
    var date = dateInput.value;

    if (!venue || !date) {
      if (event) event.preventDefault();
      hint.classList.remove("hidden");
      if (!venue) venueInput.classList.add("ring-2", "ring-dusty-rose/60");
      if (!date) dateInput.classList.add("ring-2", "ring-dusty-rose/60");
      (!venue ? venueInput : dateInput).focus();
      return;
    }

    if (sendBtn.tagName === "A") {
      sendBtn.href = sendUrl();
      return;
    }
    window.open(sendUrl(), "_blank", "noopener");
  }

  /* Events */
  arrangementsEl.addEventListener("click", function (event) {
    var step = event.target.closest(".step-btn");
    if (step) {
      var input = step.parentElement.querySelector(".qty-input");
      input.value = clamp(parseInt(input.value, 10) + parseInt(step.dataset.step, 10));
      update();
      return;
    }

    var chip = event.target.closest(".area-chip");
    if (chip) {
      selectArea(chip);
      return;
    }

    var remove = event.target.closest(".remove-arrangement");
    if (remove) {
      var card = remove.closest(".arrangement-card");
      if (arrangementsEl.children.length > 1) {
        card.remove();
        refreshControls();
        update();
      }
    }
  });

  arrangementsEl.addEventListener("input", function (event) {
    if (event.target.matches(".qty-input, .other-qty")) {
      event.target.value = clamp(parseInt(event.target.value, 10));
    }
    if (event.target.matches(".qty-input, .other-qty, .other-name")) update();
  });

  arrangementsEl.addEventListener("change", function (event) {
    if (event.target.matches(".florist-choice")) {
      toggleChoice(event.target.closest(".arrangement-card"));
      update();
    }
  });

  addBtn.addEventListener("click", addArrangement);
  sendBtn.addEventListener("click", send);
  venueInput.addEventListener("input", update);
  dateInput.addEventListener("change", update);
  if (scheduleSelect) scheduleSelect.addEventListener("change", update);

  if (dateInput) dateInput.min = new Date().toISOString().slice(0, 10);

  addArrangement();
  refreshControls();
  update();
})();
