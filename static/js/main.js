const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)");
document.getElementById("year").textContent = new Date().getFullYear();

const localTime = document.getElementById("localTime");
const pacificTime = new Intl.DateTimeFormat("en-US", {
  timeZone: "America/Los_Angeles", hour: "numeric", minute: "2-digit", timeZoneName: "short",
});
function updateTime() {
  localTime.textContent = pacificTime.format(new Date());
}
updateTime();
setInterval(updateTime, 15000);

const menuButton = document.getElementById("menuBtn");
const nav = document.getElementById("mobileNav");
const compact = window.matchMedia("(max-width: 800px)");

function setMenu(open) {
  menuButton.hidden = !compact.matches;
  nav.hidden = compact.matches && !open;
  menuButton.setAttribute("aria-expanded", String(open));
  menuButton.textContent = open ? "Close" : "Menu";
  if (open) nav.querySelector("a").focus();
}
setMenu(false);
compact.addEventListener("change", () => setMenu(false));
menuButton.addEventListener("click", () => setMenu(nav.hidden));
document.addEventListener("click", (event) => {
  if (!menuButton.contains(event.target)) setMenu(false);
});
document.addEventListener("focusin", (event) => {
  if (!nav.contains(event.target) && event.target !== menuButton) setMenu(false);
});
document.addEventListener("keydown", (event) => {
  if (event.key === "Escape" && compact.matches && !nav.hidden) {
    setMenu(false);
    menuButton.focus();
  }
});

const navLinks = [...nav.querySelectorAll("a")];
const sections = navLinks.map((link) => document.querySelector(link.hash));
const progress = document.getElementById("scrollProgress");
let current;
let pending = false;

function updateScroll() {
  pending = false;
  const extent = document.documentElement.scrollHeight - innerHeight;
  progress.style.transform = 'scaleX(' + Math.max(0, Math.min(scrollY / extent, 1)) + ')';
  const index = scrollY >= extent - 2 ? sections.length - 1 :
    sections.filter((section) => section.getBoundingClientRect().top <= innerHeight * 0.32).length - 1;
  if (current === index) return;
  navLinks[current]?.removeAttribute("aria-current");
  navLinks[index]?.setAttribute("aria-current", "location");
  current = index;
}
function scheduleUpdate() {
  if (!pending) requestAnimationFrame(updateScroll);
  pending = true;
}
window.addEventListener("scroll", scheduleUpdate, { passive: true });
window.addEventListener("resize", scheduleUpdate);
document.addEventListener("toggle", scheduleUpdate, true);
updateScroll();

if (!reduceMotion.matches && "IntersectionObserver" in window) {
  const observer = new IntersectionObserver((entries) => {
    entries.forEach((entry) => {
      if (!entry.isIntersecting) return;
      entry.target.classList.add("in");
      observer.unobserve(entry.target);
    });
  });
  document.querySelectorAll(".reveal").forEach((item) => observer.observe(item));
}
/* Keyboard-operable project evidence explorers. */
document.querySelectorAll("[data-evidence-explorer]").forEach((explorer) => {
  const tabs = [...explorer.querySelectorAll("[data-evidence-tab]")];
  const panels = [...explorer.querySelectorAll("[data-evidence-panel]")];

  function selectTab(index, moveFocus = false) {
    tabs.forEach((tab, tabIndex) => {
      const selected = tabIndex === index;
      tab.setAttribute("aria-selected", String(selected));
      tab.tabIndex = selected ? 0 : -1;
      panels[tabIndex].hidden = !selected;
    });
    if (moveFocus && !reduceMotion.matches) {
      const activePanel = panels[index];
      activePanel.classList.remove("is-entering");
      window.requestAnimationFrame(() => activePanel.classList.add("is-entering"));
      activePanel.addEventListener("animationend", () => activePanel.classList.remove("is-entering"), { once: true });
    }
    if (moveFocus) tabs[index].focus();
  }

  explorer.querySelector("[role=tablist]").hidden = false;
  selectTab(0);
  tabs.forEach((tab, index) => {
    tab.addEventListener("click", () => selectTab(index, true));
    tab.addEventListener("keydown", (event) => {
      let next = index;
      if (event.key === "ArrowRight") next = (index + 1) % tabs.length;
      else if (event.key === "ArrowLeft") next = (index - 1 + tabs.length) % tabs.length;
      else if (event.key === "Home") next = 0;
      else if (event.key === "End") next = tabs.length - 1;
      else return;
      event.preventDefault();
      selectTab(next, true);
    });
  });
});

/* Formspree enhancement; native form submission remains the fallback. */
const contactForm = document.getElementById("contactForm");
const formMessage = document.getElementById("formMsg");

contactForm?.addEventListener("submit", async (event) => {
  if (!contactForm.hasAttribute("action")) return;
  event.preventDefault();

  const submitButton = contactForm.querySelector('button[type="submit"]');
  const originalLabel = submitButton.innerHTML;
  submitButton.disabled = true;
  submitButton.textContent = "Sending…";
  if (formMessage) formMessage.textContent = "";

  try {
    const response = await fetch(contactForm.action, {
      method: "POST",
      body: new FormData(contactForm),
      headers: { Accept: "application/json" },
    });
    if (!response.ok) throw new Error("Form submission failed");
    contactForm.reset();
    if (formMessage) formMessage.textContent = "Thanks—your message is on its way.";
  } catch {
    if (formMessage) {
      formMessage.textContent = "Couldn’t send your message. Please use the email link instead.";
    }
  } finally {
    submitButton.disabled = false;
    submitButton.innerHTML = originalLabel;
  }
});
