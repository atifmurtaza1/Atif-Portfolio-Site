// Keep the footer year current.
document.querySelectorAll("[data-year]").forEach(function (el) {
  el.textContent = new Date().getFullYear();
});

// Prevent double submission of forms.
document.querySelectorAll("form[method='post']").forEach(function (form) {
  form.addEventListener("submit", function () {
    var button = form.querySelector("button[type='submit']");
    if (button) {
      button.disabled = true;
      button.textContent = "Sending...";
    }
  });
});
