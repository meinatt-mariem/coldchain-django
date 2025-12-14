const form = document.getElementById("loginForm");
const msg = document.getElementById("msg");

form.addEventListener("submit", (e) => {
  e.preventDefault();

  const u = document.getElementById("username").value.trim();
  const p = document.getElementById("password").value.trim();

  if (!u || !p) {
    msg.textContent = "Veuillez remplir tous les champs.";
    return;
  }

  // مؤقتاً: ندوزو للداشبورد باش نكملو الواجهة
  window.location.href = "/dashboard/";
});
