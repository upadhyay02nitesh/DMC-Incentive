/* What We Do: turns the stacked event-type panels into a chooser.
   Without JS every panel stays visible (the server renders them all). */
(() => {
  const root = document.querySelector("[data-svc]");
  if (!root) return;
  const tabsEl = root.querySelector("[data-svc-tabs]");
  const tabs = Array.from(root.querySelectorAll("[data-svc-tab]"));
  const panels = Array.from(root.querySelectorAll("[data-svc-panel]"));
  if (!tabsEl || !tabs.length) return;

  root.classList.add("is-enhanced");
  tabsEl.hidden = false;

  const select = (id, focus) => {
    tabs.forEach((t) => {
      const on = t.dataset.svcTab === id;
      t.setAttribute("aria-selected", on ? "true" : "false");
      t.tabIndex = on ? 0 : -1;
      if (on && focus) t.focus();
    });
    panels.forEach((p) => {
      const on = p.id === id;
      p.classList.toggle("is-active", on);
      p.hidden = !on;
    });
  };

  tabs.forEach((t, i) => {
    t.addEventListener("click", () => select(t.dataset.svcTab));
    // Hover previews on pointer devices, so the page answers the cursor.
    t.addEventListener("mouseenter", () => {
      if (window.matchMedia("(hover: hover)").matches) select(t.dataset.svcTab);
    });
    t.addEventListener("keydown", (e) => {
      let j = null;
      if (e.key === "ArrowDown" || e.key === "ArrowRight") j = (i + 1) % tabs.length;
      if (e.key === "ArrowUp" || e.key === "ArrowLeft") j = (i - 1 + tabs.length) % tabs.length;
      if (e.key === "Home") j = 0;
      if (e.key === "End") j = tabs.length - 1;
      if (j === null) return;
      e.preventDefault();
      select(tabs[j].dataset.svcTab, true);
    });
  });

  // Homepage links land on /designed-around-you#destination-weddings etc.
  const fromHash = () => {
    const id = decodeURIComponent(window.location.hash.slice(1));
    if (panels.some((p) => p.id === id)) {
      select(id);
      const section = document.getElementById("what-we-plan");
      if (section) {
        if (window.CI && window.CI.scrollTo) window.CI.scrollTo(section, -40);
        else section.scrollIntoView();
      }
      return true;
    }
    return false;
  };
  if (!fromHash()) select(tabs[0].dataset.svcTab);
  window.addEventListener("hashchange", fromHash);
})();
