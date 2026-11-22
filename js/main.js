(function () {
  const header = document.querySelector(".site-header");
  const toggle = document.querySelector(".menu-toggle");
  const nav = document.querySelector("nav.primary");

  if (header) {
    const onScroll = () => header.classList.toggle("is-scrolled", window.scrollY > 8);
    onScroll();
    window.addEventListener("scroll", onScroll, { passive: true });
  }

  if (toggle && nav) {
    const close = () => {
      nav.classList.remove("is-open");
      toggle.setAttribute("aria-expanded", "false");
    };
    toggle.addEventListener("click", () => {
      const open = nav.classList.toggle("is-open");
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
    });
    nav.querySelectorAll("a").forEach((a) => a.addEventListener("click", close));
    document.addEventListener("keydown", (e) => {
      if (e.key === "Escape") close();
    });
  }

  document.querySelectorAll("[data-copy]").forEach((btn) => {
    btn.addEventListener("click", async () => {
      const sel = btn.getAttribute("data-copy");
      const el = sel ? document.querySelector(sel) : btn.parentElement.querySelector("code");
      const text = el ? el.textContent : "";
      try {
        await navigator.clipboard.writeText(text);
        const prev = btn.textContent;
        btn.textContent = "Copied";
        setTimeout(() => { btn.textContent = prev; }, 1600);
      } catch (_) {
        btn.textContent = "Copy failed";
      }
    });
  });

  const search = document.querySelector("[data-glossary-search]");
  if (search) {
    const items = Array.from(document.querySelectorAll("[data-glossary-item]"));
    const empty = document.querySelector("[data-glossary-empty]");
    const run = () => {
      const q = search.value.trim().toLowerCase();
      let n = 0;
      items.forEach((item) => {
        const hit = !q || (item.getAttribute("data-terms") || item.textContent).toLowerCase().includes(q);
        item.classList.toggle("hidden", !hit);
        if (hit) n += 1;
      });
      if (empty) empty.classList.toggle("hidden", n > 0);
    };
    search.addEventListener("input", run);
  }

  const ask = document.querySelector("[data-ask-form]");
  if (ask) {
    ask.addEventListener("submit", (e) => {
      e.preventDefault();
    });
  }
})();
