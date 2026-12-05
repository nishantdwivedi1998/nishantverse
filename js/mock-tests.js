/* NishantVerse mock tests: timed, random draw from a bank, best score kept in localStorage. */
(function () {
  "use strict";
  const TESTS = window.MOCK_TESTS || [];
  const list = document.querySelector("[data-mock-list]"), run = document.querySelector("[data-mock-run]");
  if (!list || !run || !TESTS.length) return;
  const KEY = "nv-mock-best";
  const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  // Show `code` spans for text wrapped in backticks, everything else escaped.
  const fmt = (s) => esc(s).replace(/`([^`]+)`/g, "<code>$1</code>");
  const loadBest = () => { try { return JSON.parse(localStorage.getItem(KEY)) || {}; } catch (_) { return {}; } };
  const saveBest = (d) => { try { localStorage.setItem(KEY, JSON.stringify(d)); } catch (_) { /* storage blocked */ } };
  const mmss = (s) => `${Math.floor(s / 60)}:${String(s % 60).padStart(2, "0")}`;
  const shuffle = (a) => { for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };

  const paintBest = () => {
    const best = loadBest();
    list.querySelectorAll("[data-best]").forEach((el) => {
      const b = best[el.getAttribute("data-best")];
      el.textContent = b ? `Best: ${b.score}/${b.total} (${Math.round((100 * b.score) / b.total)}%) in ${mmss(b.secs)}, on ${b.date}` : "Not attempted yet";
    });
  };

  let timer = null;
  const start = (slug) => {
    const t = TESTS.find((x) => x.slug === slug);
    if (!t) return;
    // Draw questions, then shuffle each question's options (keeping track of the right one).
    const qs = shuffle(t.qs.slice()).slice(0, t.count).map(([q, opts, a, exp]) => {
      const order = shuffle(opts.map((_, i) => i));
      return { q, opts: order.map((i) => opts[i]), a: order.indexOf(a), exp };
    });
    const answers = new Array(qs.length).fill(-1);
    const began = Date.now(), limit = t.minutes * 60;
    list.hidden = true; run.hidden = false;
    run.innerHTML = `<div class="mock-bar"><strong>${esc(t.title)}</strong><span class="mock-progress" data-progress>0/${qs.length} answered</span><span class="mock-timer" data-timer role="timer" aria-live="off">${mmss(limit)}</span></div>
      <ol class="mock-qs">${qs.map((x, i) => `<li class="mock-q" id="mq${i}"><p class="mock-question">${fmt(x.q)}</p><div class="mock-opts" role="radiogroup">${x.opts.map((o, j) => `<label class="mock-opt"><input type="radio" name="mq${i}" value="${j}"><span>${fmt(o)}</span></label>`).join("")}</div></li>`).join("")}</ol>
      <div class="mock-actions"><button type="button" class="btn btn-primary" data-submit>Submit test</button><button type="button" class="btn btn-ghost" data-quit>Quit without saving</button></div>`;
    run.scrollIntoView({ behavior: "smooth", block: "start" });
    const timerEl = run.querySelector("[data-timer]"), prog = run.querySelector("[data-progress]");
    run.querySelectorAll("input[type=radio]").forEach((inp) => inp.addEventListener("change", () => {
      answers[+inp.name.slice(2)] = +inp.value;
      prog.textContent = `${answers.filter((a) => a >= 0).length}/${qs.length} answered`;
    }));
    const finish = (timedOut) => {
      clearInterval(timer); timer = null;
      const secs = Math.min(limit, Math.round((Date.now() - began) / 1000));
      const score = answers.reduce((s, a, i) => s + (a === qs[i].a ? 1 : 0), 0);
      const best = loadBest(), prev = best[slug];
      const isBest = !prev || score > prev.score || (score === prev.score && secs < prev.secs);
      if (isBest) { best[slug] = { score, total: qs.length, secs, date: new Date().toISOString().slice(0, 10) }; saveBest(best); }
      const pctScore = Math.round((100 * score) / qs.length);
      const review = qs.map((x, i) => {
        const mine = answers[i], ok = mine === x.a;
        return `<li class="mock-review ${ok ? "ok" : "bad"}"><p class="mock-question">${fmt(x.q)}</p>
          <p><span class="tag ${ok ? "tag-ok" : "tag-bad"}">${ok ? "Correct" : mine < 0 ? "Not answered" : "Wrong"}</span>${!ok && mine >= 0 ? ` Your answer: ${fmt(x.opts[mine])}.` : ""}</p>
          <p><strong>Correct answer:</strong> ${fmt(x.opts[x.a])}</p><p class="muted">${fmt(x.exp)}</p></li>`;
      }).join("");
      run.innerHTML = `<section class="mock-result" aria-live="polite"><h2>${esc(t.title)}: ${score}/${qs.length} (${pctScore}%)</h2>
        <p class="lab-stats"><span>Time taken <b>${mmss(secs)}</b> of ${mmss(limit)}</span><span>Correct <b>${score}</b></span><span>Wrong <b>${answers.filter((a, i) => a >= 0 && a !== qs[i].a).length}</b></span><span>Skipped <b>${answers.filter((a) => a < 0).length}</b></span></p>
        ${timedOut ? '<p class="callout callout-note"><strong>Time up:</strong> the test was submitted automatically.</p>' : ""}
        ${isBest ? '<p class="callout callout-tip"><strong>New best score</strong> for this test, saved in this browser.</p>' : `<p class="muted">Your best is still ${prev.score}/${prev.total}.</p>`}
        <div class="mock-actions"><button type="button" class="btn btn-primary" data-retry>Try a new set</button><button type="button" class="btn btn-ghost" data-back>All tests</button></div>
        <h3>Answers and explanations</h3><ol class="mock-qs">${review}</ol>
        <div class="mock-actions"><button type="button" class="btn btn-primary" data-retry>Try a new set</button><button type="button" class="btn btn-ghost" data-back>All tests</button></div></section>`;
      run.querySelectorAll("[data-retry]").forEach((b) => b.addEventListener("click", () => start(slug)));
      run.querySelectorAll("[data-back]").forEach((b) => b.addEventListener("click", back));
      run.scrollIntoView({ behavior: "smooth", block: "start" });
    };
    const tick = () => {
      const left = limit - Math.floor((Date.now() - began) / 1000);
      timerEl.textContent = mmss(Math.max(0, left));
      timerEl.classList.toggle("is-low", left <= 60);
      if (left <= 0) finish(true);
    };
    clearInterval(timer);
    timer = setInterval(tick, 1000);
    run.querySelector("[data-submit]").addEventListener("click", () => {
      const left = answers.filter((a) => a < 0).length;
      if (left && !window.confirm(`${left} question${left > 1 ? "s are" : " is"} not answered. Submit anyway?`)) return;
      finish(false);
    });
    run.querySelector("[data-quit]").addEventListener("click", () => { if (window.confirm("Quit this test? Nothing will be saved.")) back(); });
  };
  const back = () => {
    clearInterval(timer); timer = null;
    run.hidden = true; run.innerHTML = ""; list.hidden = false; paintBest();
    list.scrollIntoView({ behavior: "smooth", block: "start" });
  };
  list.addEventListener("click", (e) => { const b = e.target.closest("[data-start]"); if (b) start(b.getAttribute("data-start")); });
  paintBest();
})();
