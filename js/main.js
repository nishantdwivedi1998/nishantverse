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

  document.querySelectorAll("[data-copy], pre > .copy-btn").forEach((btn) => {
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


  /* ---------- progress (saved only in this browser) ---------- */
  const KEY = "nv-progress";
  const load = () => {
    try { return JSON.parse(localStorage.getItem(KEY)) || {}; } catch (_) { return {}; }
  };
  const save = (d) => { try { localStorage.setItem(KEY, JSON.stringify(d)); } catch (_) { /* storage blocked */ } };
  const paint = () => {
    const done = load();
    document.querySelectorAll("a[data-lesson]").forEach((a) => a.classList.toggle("is-done", !!done[a.getAttribute("data-lesson")]));
    const count = (course) => Object.keys(done).filter((k) => k.startsWith(course + "/")).length;
    document.querySelectorAll("[data-course-bar]").forEach((bar) => {
      const c = bar.getAttribute("data-course-bar");
      const total = parseInt(bar.getAttribute("data-total"), 10) || 1;
      const n = count(c);
      const fill = bar.querySelector("span");
      if (fill) fill.style.width = Math.min(100, (n / total) * 100) + "%";
      bar.setAttribute("role", "progressbar");
      bar.setAttribute("aria-valuemin", "0");
      bar.setAttribute("aria-valuemax", String(total));
      bar.setAttribute("aria-valuenow", String(n));
      bar.setAttribute("aria-label", "Lessons completed");
      const txt = document.querySelector('[data-course-text="' + c + '"]');
      if (txt) txt.textContent = n ? n + " of " + total + " lessons completed (saved in this browser)" : "";
    });
    document.querySelectorAll("[data-course-progress]").forEach((el) => {
      const c = el.getAttribute("data-course-progress");
      const total = document.querySelectorAll('.toc-lessons a[data-lesson^="' + c + '/"]').length;
      const n = count(c);
      el.textContent = n ? n + "/" + total + " ✓" : "";
    });
    const art = document.querySelector("article.lesson[data-lesson-id]");
    if (art) {
      const id = art.getAttribute("data-lesson-id");
      const flag = art.querySelector(".done-flag");
      const btn = art.querySelector(".mark-done");
      if (flag) flag.hidden = !done[id];
      if (btn) {
        btn.classList.toggle("is-done", !!done[id]);
        btn.textContent = done[id] ? "✓ Completed — click to undo" : "Mark lesson as complete";
        btn.setAttribute("aria-pressed", done[id] ? "true" : "false");
      }
    }
  };
  document.querySelectorAll(".mark-done").forEach((btn) => {
    btn.addEventListener("click", () => {
      const id = btn.getAttribute("data-lesson");
      const d = load();
      if (d[id]) delete d[id]; else d[id] = Date.now();
      save(d);
      paint();
    });
  });
  paint();

  /* collapse the course contents on small screens */
  const toc = document.querySelector(".toc-box");
  if (toc && window.matchMedia("(max-width: 960px)").matches) toc.removeAttribute("open");

  /* ---------- quizzes ---------- */
  document.querySelectorAll(".quiz").forEach((quiz) => {
    const qs = Array.from(quiz.querySelectorAll(".quiz-q"));
    const score = quiz.querySelector(".quiz-score");
    let answered = 0, right = 0;
    qs.forEach((q) => {
      const opts = Array.from(q.querySelectorAll(".quiz-opt"));
      opts.forEach((opt) => {
        opt.addEventListener("click", () => {
          const ok = opt.getAttribute("data-correct") === "1";
          opts.forEach((o) => {
            o.disabled = true;
            if (o.getAttribute("data-correct") === "1") o.classList.add("is-right");
          });
          if (!ok) opt.classList.add("is-wrong");
          opt.setAttribute("aria-label", (ok ? "Correct: " : "Not quite: ") + opt.textContent);
          const exp = q.querySelector(".quiz-exp");
          if (exp) exp.hidden = false;
          answered += 1; if (ok) right += 1;
          if (score) score.textContent = answered === qs.length
            ? "Score: " + right + " / " + qs.length + (right === qs.length ? " — great job!" : " — review the lesson and try again later.")
            : right + " correct so far";
        });
      });
    });
  });

  /* ---------- click-to-load YouTube (no cookies until played) ---------- */
  document.querySelectorAll(".video-facade[data-yt]").forEach((btn) => {
    btn.addEventListener("click", () => {
      const id = btn.getAttribute("data-yt");
      const f = document.createElement("iframe");
      f.src = "https://www.youtube-nocookie.com/embed/" + encodeURIComponent(id) + "?autoplay=1&rel=0";
      f.title = btn.getAttribute("aria-label") || "YouTube video";
      f.allow = "accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture";
      f.allowFullscreen = true;
      f.loading = "lazy";
      btn.replaceWith(f);
    });
  });

  /* ---------- news filter ---------- */
  const filters = Array.from(document.querySelectorAll("[data-news-filter]"));
  filters.forEach((b) => b.addEventListener("click", () => {
    const t = b.getAttribute("data-news-filter");
    filters.forEach((x) => x.classList.toggle("is-active", x === b));
    document.querySelectorAll(".news-card[data-topic]").forEach((c) => {
      c.classList.toggle("hidden", !!t && c.getAttribute("data-topic") !== t);
    });
  }));

  /* ---------- site search ---------- */
  const box = document.querySelector("[data-site-search]");
  if (box) {
    const out = document.querySelector("[data-search-results]");
    const status = document.querySelector("[data-search-status]");
    const form = document.querySelector("[data-site-search-form]");
    let index = null;
    const escHtml = (s) => s.replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
    const snippet = (text, words) => {
      const low = text.toLowerCase();
      let pos = -1;
      words.forEach((w) => { const i = low.indexOf(w); if (i >= 0 && (pos < 0 || i < pos)) pos = i; });
      const start = Math.max(0, pos - 60);
      let s = (start > 0 ? "…" : "") + text.slice(start, start + 180) + (text.length > start + 180 ? "…" : "");
      s = escHtml(s);
      words.forEach((w) => {
        if (w.length < 2) return;
        s = s.replace(new RegExp("(" + w.replace(/[.*+?^${}()|[\]\\]/g, "\\$&") + ")", "ig"), "<mark>$1</mark>");
      });
      return s;
    };
    const run = () => {
      const q = box.value.trim().toLowerCase();
      const url = new URL(window.location.href);
      if (q) url.searchParams.set("q", box.value.trim()); else url.searchParams.delete("q");
      history.replaceState(null, "", url);
      if (q.length < 2) { out.innerHTML = ""; status.textContent = "Type at least 2 letters."; return; }
      if (!index) { status.textContent = "Loading…"; return; }
      const words = q.split(/\s+/).filter(Boolean);
      const hits = [];
      index.forEach((e) => {
        const t = e.t.toLowerCase(), h = (e.h || []).join(" ").toLowerCase(), x = (e.x || "").toLowerCase();
        let score = 0, all = true;
        words.forEach((w) => {
          let s = 0;
          if (t.includes(w)) s += 10;
          if (h.includes(w)) s += 4;
          if (x.includes(w)) s += 1 + Math.min(3, x.split(w).length - 2);
          if (!s) all = false;
          score += s;
        });
        if (all && score) { if (t.includes(q)) score += 15; hits.push([score, e]); }
      });
      hits.sort((a, b) => b[0] - a[0]);
      const top = hits.slice(0, 30);
      status.textContent = hits.length ? hits.length + " result" + (hits.length > 1 ? "s" : "") + (hits.length > 30 ? " (showing top 30)" : "") : "No results. Try a shorter or different word.";
      out.innerHTML = top.map(([, e]) =>
        '<li><a href="' + escHtml(e.u) + '"><small>' + escHtml(e.c) + "</small><strong>" + escHtml(e.t) + "</strong><p>" + snippet(e.x || "", words) + "</p></a></li>"
      ).join("");
    };
    fetch("search-index.json").then((r) => r.json()).then((d) => { index = d; run(); })
      .catch(() => { status.textContent = "Search index could not be loaded."; });
    box.addEventListener("input", run);
    if (form) form.addEventListener("submit", (e) => { e.preventDefault(); run(); });
    const q0 = new URL(window.location.href).searchParams.get("q");
    if (q0) box.value = q0;
  }

  const ask = document.querySelector("[data-ask-form]");
  if (ask) {
    ask.addEventListener("submit", (e) => {
      e.preventDefault();
    });
  }
})();
