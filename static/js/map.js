/* Travel map (partials/travel_map.html): choose an island by name or pin to
   reveal its routes on the chart and its details in the panel. Without this
   script every island's details stay visible as plain text. */
(() => {
  const root = document.querySelector("[data-tmap]");
  if (!root) return;
  const reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const names = [...root.querySelectorAll(".tmap__name")];
  const pins = [...root.querySelectorAll(".tmap__pin")];
  const routes = [...root.querySelectorAll("[data-routes]")];
  const details = [...root.querySelectorAll("[data-detail]")];
  const overview = root.querySelector("[data-overview]");
  const panel = root.querySelector(".tmap__panel");
  let current = null;

  root.classList.add("is-interactive");

  // Phones: zoom the chart to the islands so their names stay readable.
  const svg = root.querySelector(".tmap__svg");
  const fit = () => {
    if (!svg) return;
    const narrow = window.matchMedia("(max-width: 700px)").matches;
    svg.setAttribute("viewBox", narrow ? "170 95 680 440" : "0 0 900 560");
    svg.querySelectorAll(".tmap__label").forEach((t) => {
      if (t.dataset.short) t.textContent = narrow ? t.dataset.short : t.dataset.name;
      if ("flip" in t.dataset) {
        t.setAttribute("x", narrow ? "-16" : "16");
        t.setAttribute("text-anchor", narrow ? "end" : "start");
      }
    });
  };
  fit();
  window.addEventListener("resize", fit);

  const select = (slug, fromUser) => {
    current = slug === current ? null : slug;
    root.classList.toggle("has-selection", !!current);
    const on = (el, attr) => el.dataset[attr] === current;
    names.forEach((b) => b.setAttribute("aria-pressed", String(on(b, "slug"))));
    pins.forEach((p) => {
      p.classList.toggle("is-active", on(p, "slug"));
      p.setAttribute("aria-pressed", String(on(p, "slug")));
    });
    routes.forEach((g) => g.classList.toggle("is-shown", on(g, "routes")));
    details.forEach((d) => d.classList.toggle("is-active", on(d, "detail")));
    if (overview) overview.hidden = !!current;

    // On narrow screens the details sit below the map: bring them into view.
    if (current && fromUser && window.matchMedia("(max-width: 1000px)").matches && panel) {
      const top = panel.getBoundingClientRect().top;
      if (top > window.innerHeight * 0.75) {
        if (window.CI && window.CI.scrollTo) window.CI.scrollTo(panel, -90);
        else panel.scrollIntoView({ behavior: reduce ? "auto" : "smooth", block: "start" });
      }
    }
  };

  names.forEach((b) => b.addEventListener("click", () => select(b.dataset.slug, true)));
  pins.forEach((p) => {
    p.addEventListener("click", () => select(p.dataset.slug, true));
    p.addEventListener("keydown", (e) => {
      if (e.key === "Enter" || e.key === " ") {
        e.preventDefault();
        select(p.dataset.slug, true);
      }
    });
  });
  root.addEventListener("keydown", (e) => {
    if (e.key === "Escape" && current) select(current, false);
  });

  // A link like /connected-to-the-caribbean?island=grenada#map opens that island.
  const wanted = new URLSearchParams(location.search).get("island");
  select(wanted && root.querySelector(`[data-detail="${CSS.escape(wanted)}"]`) ? wanted : null, false);
})();
