// ---------------------------------------------------------------------------
// Saturnine site — small progressive-enhancement script.
// 1. Footer year
// 2. Scroll-reveal for sections
// 3. Fan signup -> posts to a Google Apps Script Web App, which appends
//    the row to a Google Sheet. See /apps-script/Code.gs and README.md
//    for the one-time setup.
// ---------------------------------------------------------------------------

// 1. Footer year
document.getElementById("year").textContent = new Date().getFullYear();

// 2. Scroll reveal
const revealTargets = document.querySelectorAll(
  ".about__card, .about__photo, .lineup__list, .gallery__item, .flyer"
);
revealTargets.forEach((el) => el.classList.add("reveal"));

if ("IntersectionObserver" in window) {
  const io = new IntersectionObserver(
    (entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add("is-visible");
          io.unobserve(entry.target);
        }
      });
    },
    { threshold: 0.15 }
  );
  revealTargets.forEach((el) => io.observe(el));
} else {
  revealTargets.forEach((el) => el.classList.add("is-visible"));
}

// 3. Fan signup
//
// PASTE YOUR GOOGLE APPS SCRIPT WEB APP URL BELOW.
// Instructions are in README.md ("Fan signup / Google Sheet setup").
const SIGNUP_ENDPOINT = "PASTE_YOUR_APPS_SCRIPT_WEB_APP_URL_HERE";

const form = document.getElementById("signup-form");
const status = document.getElementById("signup-status");

form.addEventListener("submit", async (e) => {
  e.preventDefault();

  const name = document.getElementById("name").value.trim();
  const email = document.getElementById("email").value.trim();

  if (!name || !email) {
    setStatus("Fill in your name and email first.", "error");
    return;
  }

  if (SIGNUP_ENDPOINT.startsWith("PASTE_")) {
    setStatus(
      "Signup isn't connected yet — add the Apps Script URL in js/main.js.",
      "error"
    );
    return;
  }

  const submitBtn = form.querySelector(".signup-form__submit");
  submitBtn.disabled = true;
  setStatus("Sending...", "");

  try {
    // Apps Script web apps don't return CORS headers, so the response
    // body can't be read from the browser. We send the request in
    // "no-cors" mode and treat a non-throwing fetch as success — Apps
    // Script still receives and processes the POST normally.
    await fetch(SIGNUP_ENDPOINT, {
      method: "POST",
      mode: "no-cors",
      headers: { "Content-Type": "text/plain" },
      body: JSON.stringify({ name, email, submittedAt: new Date().toISOString() }),
    });

    form.reset();
    setStatus("You're on the list. See you at the next one.", "");
  } catch (err) {
    setStatus("Something went wrong — try again in a bit.", "error");
  } finally {
    submitBtn.disabled = false;
  }
});

function setStatus(message, state) {
  status.textContent = message;
  if (state) {
    status.setAttribute("data-state", state);
  } else {
    status.removeAttribute("data-state");
  }
}
