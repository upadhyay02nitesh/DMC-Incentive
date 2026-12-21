/* Experiences page: one shared photo viewer for every experience's gallery.
   Without JS (or without <dialog>) the photos stay plain links to the images. */
(() => {
  const box = document.getElementById("lightbox");
  if (!box || typeof box.showModal !== "function") return;
  // The viewer's <img> is created here, so the page never ships an empty image tag.
  const img = document.createElement("img");
  img.className = "lightbox__img";
  img.decoding = "async";
  box.querySelector(".lightbox__stage").prepend(img);
  const cap = box.querySelector(".lightbox__caption");
  const title = box.querySelector(".lightbox__title");
  const count = box.querySelector(".lightbox__count");
  const prev = box.querySelector("[data-lightbox-prev]");
  const next = box.querySelector("[data-lightbox-next]");
  const reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  let items = [];
  let index = 0;
  let opener = null;

  const show = (i) => {
    index = (i + items.length) % items.length;
    const item = items[index];
    box.classList.remove("is-shown");
    img.src = item.src;
    img.alt = item.alt;
    cap.textContent = item.alt;
    count.textContent = items.length > 1 ? `${index + 1} / ${items.length}` : "";
    const single = items.length < 2;
    prev.hidden = single;
    next.hidden = single;
    // Re-trigger the fade for each photo.
    requestAnimationFrame(() => box.classList.add("is-shown"));
    // Warm the next photo so arrowing through feels instant.
    if (!single) new Image().src = items[(index + 1) % items.length].src;
  };

  document.querySelectorAll("[data-gallery]").forEach((root) => {
    const tpl = root.querySelector("template[data-gallery-items]");
    if (!tpl) return;
    const list = Array.from(tpl.content.querySelectorAll("img")).map((el) => ({ src: el.getAttribute("src"), alt: el.getAttribute("alt") || "" }));
    root.querySelectorAll("[data-gallery-open]").forEach((trigger) => {
      trigger.hidden = false;
      trigger.addEventListener("click", (e) => {
        e.preventDefault();
        items = list;
        opener = trigger;
        title.textContent = root.dataset.galleryTitle || "";
        show(parseInt(trigger.dataset.galleryOpen, 10) || 0);
        box.showModal();
        if (window.CI && window.CI.lenis) window.CI.lenis.stop();
      });
    });
  });

  const close = () => box.close();
  box.addEventListener("close", () => {
    if (window.CI && window.CI.lenis) window.CI.lenis.start();
    if (opener) opener.focus({ preventScroll: true });
  });
  box.querySelector("[data-lightbox-close]").addEventListener("click", close);
  prev.addEventListener("click", () => show(index - 1));
  next.addEventListener("click", () => show(index + 1));
  // A click on the dark backdrop (the dialog itself, not its contents) closes it.
  box.addEventListener("click", (e) => { if (e.target === box) close(); });
  box.addEventListener("keydown", (e) => {
    if (e.key === "ArrowLeft") { e.preventDefault(); show(index - 1); }
    if (e.key === "ArrowRight") { e.preventDefault(); show(index + 1); }
  });

  // Swipe on phones.
  let x0 = null;
  box.addEventListener("touchstart", (e) => { x0 = e.touches[0].clientX; }, { passive: true });
  box.addEventListener("touchend", (e) => {
    if (x0 === null) return;
    const dx = e.changedTouches[0].clientX - x0;
    x0 = null;
    if (Math.abs(dx) > 45 && items.length > 1) show(index + (dx < 0 ? 1 : -1));
  }, { passive: true });

  if (reduce) box.classList.add("is-static");
})();
