document.addEventListener("DOMContentLoaded", () => {
  const toggle = document.getElementById("navToggle");
  const menu = document.getElementById("navMenu");
  if (toggle && menu) {
    toggle.addEventListener("click", () => {
      menu.classList.toggle("open");
    });
  }

  const newsletterForm = document.getElementById("newsletterForm");
  const newsletterMsg = document.getElementById("newsletterMsg");
  if (newsletterForm && newsletterMsg) {
    newsletterForm.addEventListener("submit", async (e) => {
      e.preventDefault();
      const formData = new FormData(newsletterForm);
      try {
        const res = await fetch(newsletterForm.action, {
          method: "POST",
          body: formData,
          headers: { "X-Requested-With": "XMLHttpRequest" },
        });
        const data = await res.json();
        newsletterMsg.textContent = data.message;
        newsletterMsg.style.color = data.ok ? "#6ee7b7" : "#fca5a5";
        if (data.ok) newsletterForm.reset();
      } catch {
        newsletterForm.submit();
      }
    });
  }
});
