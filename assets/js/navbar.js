document.addEventListener("DOMContentLoaded", function () {
  var toggleBtn = document.getElementById("mobile-menu-toggle");
  var menuIcon = document.getElementById("mobile-menu-icon");
  var menuPanel = document.getElementById("mobile-nav-panel");

  if (!toggleBtn || !menuIcon || !menuPanel) {
    return;
  }

  function setMenuOpen(isOpen) {
    menuPanel.classList.toggle("hidden", !isOpen);
    toggleBtn.setAttribute("aria-expanded", isOpen ? "true" : "false");
    menuIcon.textContent = isOpen ? "close" : "menu";
  }

  toggleBtn.addEventListener("click", function () {
    var currentlyOpen = toggleBtn.getAttribute("aria-expanded") === "true";
    setMenuOpen(!currentlyOpen);
  });

  menuPanel.querySelectorAll("a").forEach(function (link) {
    link.addEventListener("click", function () {
      setMenuOpen(false);
    });
  });

  document.addEventListener("keydown", function (event) {
    if (event.key === "Escape" && toggleBtn.getAttribute("aria-expanded") === "true") {
      setMenuOpen(false);
    }
  });
});
