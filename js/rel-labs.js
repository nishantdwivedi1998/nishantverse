/* NishantVerse Engineering Labs: page wiring. Maths lives in rel-core.js. All data is synthetic. */
(function () {
  "use strict";
  const R = window.RelCore;
  if (!R) return;
  const $ = (sel, root) => (root || document).querySelector(sel);
  const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  const num = (el, lo, hi, def) => { const v = parseFloat(el.value); return isFinite(v) ? Math.min(hi, Math.max(lo, v)) : def; };
  const fmt = (x, d) => (Math.abs(x) >= 1e5 || (Math.abs(x) < 1e-3 && x !== 0) ? x.toExponential(d === undefined ? 2 : d) : x.toLocaleString("en-US", { maximumFractionDigits: d === undefined ? 2 : d }));
  const stat = (label, val) => `<span>${label} <b>${val}</b></span>`;

  /* Small SVG line chart. series: [{pts:[[x,y]], cls, dots}] ; options: logY, logX, hlines, band, xLabel, yLabel */
  function chart(o) {
    const W = 640, H = o.h || 260, L = 58, Rr = 14, T = 14, B = 40;
    const tx = (v) => (o.logX ? Math.log10(v) : v), ty = (v) => (o.logY ? Math.log10(v) : v);
    let xs = [], ys = [];
    o.series.forEach((s) => s.pts.forEach((p) => { xs.push(tx(p[0])); ys.push(ty(p[1])); }));
    (o.hlines || []).forEach((h) => ys.push(ty(h.y)));
    if (o.band) o.band.forEach((p) => { ys.push(ty(p[1])); ys.push(ty(p[2])); });
    xs = xs.filter(isFinite); ys = ys.filter(isFinite);
    let x0 = Math.min(...xs), x1 = Math.max(...xs), y0 = o.y0 !== undefined ? o.y0 : Math.min(...ys), y1 = o.y1 !== undefined ? o.y1 : Math.max(...ys);
    if (x1 === x0) x1 = x0 + 1;
    if (y1 === y0) { y1 = y0 + 1; }
    const pad = (y1 - y0) * 0.06; if (o.y0 === undefined) y0 -= pad; if (o.y1 === undefined) y1 += pad;
    const X = (v) => L + (tx(v) - x0) / (x1 - x0) * (W - L - Rr), Y = (v) => T + (1 - (ty(v) - y0) / (y1 - y0)) * (H - T - B);
    const tick = (v, log) => (log ? fmt(Math.pow(10, v), 1) : fmt(v, 1));
    let s = `<svg class="rchart" viewBox="0 0 ${W} ${H}" role="img" aria-label="${esc(o.label || "chart")}">`;
    for (let i = 0; i <= 4; i++) {
      const yv = y0 + (y1 - y0) * i / 4, yy = T + (1 - i / 4) * (H - T - B);
      s += `<path class="rc-grid" d="M${L} ${yy.toFixed(1)}H${W - Rr}"/><text class="rc-t" x="${L - 6}" y="${(yy + 4).toFixed(1)}" text-anchor="end">${tick(yv, o.logY)}</text>`;
    }
    for (let i = 0; i <= 4; i++) {
      const xv = x0 + (x1 - x0) * i / 4, xx = L + i / 4 * (W - L - Rr);
      s += `<text class="rc-t" x="${xx.toFixed(1)}" y="${H - B + 16}" text-anchor="middle">${tick(xv, o.logX)}</text>`;
    }
    s += `<path class="rc-axis" d="M${L} ${T}V${H - B}H${W - Rr}"/>`;
    if (o.xLabel) s += `<text class="rc-t" x="${(L + W) / 2}" y="${H - 4}" text-anchor="middle">${esc(o.xLabel)}</text>`;
    if (o.yLabel) s += `<text class="rc-t" x="12" y="${T + (H - T - B) / 2}" text-anchor="middle" transform="rotate(-90 12 ${T + (H - T - B) / 2})">${esc(o.yLabel)}</text>`;
    if (o.band && o.band.length) {
      const up = o.band.map((p) => `${X(p[0]).toFixed(1)} ${Y(p[2]).toFixed(1)}`), dn = o.band.slice().reverse().map((p) => `${X(p[0]).toFixed(1)} ${Y(p[1]).toFixed(1)}`);
      s += `<path class="rc-band" d="M${up.join("L")}L${dn.join("L")}Z"/>`;
    }
    (o.hlines || []).forEach((h) => { const yy = Y(h.y).toFixed(1); s += `<path class="${h.cls || "rc-limit"}" d="M${L} ${yy}H${W - Rr}"/><text class="rc-t rc-tl" x="${W - Rr - 4}" y="${yy - 5}" text-anchor="end">${esc(h.label || "")}</text>`; });
    o.series.forEach((se) => {
      const pts = se.pts.filter((p) => isFinite(tx(p[0])) && isFinite(ty(p[1])));
      if (!pts.length) return;
      if (!se.dots) s += `<path class="${se.cls}" d="M${pts.map((p) => `${X(p[0]).toFixed(1)} ${Y(p[1]).toFixed(1)}`).join("L")}"/>`;
      else pts.forEach((p) => { s += `<circle class="${se.cls}" cx="${X(p[0]).toFixed(1)}" cy="${Y(p[1]).toFixed(1)}" r="${se.r || 3.5}"/>`; });
    });
    (o.marks || []).forEach((m) => { s += `<circle class="rc-mark" cx="${X(m[0]).toFixed(1)}" cy="${Y(m[1]).toFixed(1)}" r="6"/>`; });
    if (o.legend) s += `<text class="rc-t" x="${L + 8}" y="${T + 14}">${esc(o.legend)}</text>`;
    return s + "</svg>";
  }

  /* ---------- Lab: Weibull ---------- */
  const wl = $("#lab-weibull");
  if (wl) {
    const f = (n) => $(`[data-w-${n}]`, wl), out = $("[data-w-out]", wl), plots = $("[data-w-plots]", wl);
    const run = () => {
      const beta = num(f("beta"), 0.3, 8, 2), eta = num(f("eta"), 10, 1e6, 1000), n = Math.round(num(f("n"), 5, 300, 30));
      const tEnd = num(f("end"), 0, 1e7, 0), seed = Math.round(num(f("seed"), 1, 99999, 7)), cmp = f("cmp").checked;
      const beta2 = num(f("beta2"), 0.3, 8, 0.7), eta2 = num(f("eta2"), 10, 1e6, 3000);
      const pops = [{ name: "A", beta, eta, cls: "a" }].concat(cmp ? [{ name: "B", beta: beta2, eta: eta2, cls: "b" }] : []);
      let html = "", wsSeries = [], rSeries = [], band = null, tMax = 0;
      for (let k = 0; k < pops.length; k++) {
        const p = pops[k], d = R.weibullTest(p.beta, p.eta, n, tEnd, seed + k * 101), fit = R.weibullFit(d.times, d.susp);
        if (!fit) { html += `<p class="lab-error">Population ${p.name}: fewer than 2 failures before the test end. Increase the test time.</p>`; continue; }
        const bs = R.weibullBootstrap(d.times, d.susp, 300, R.rng(seed + 9 + k));
        const sus = d.susp.filter(Boolean).length;
        html += `<div class="lab-stats"><span class="pill pill-${p.cls}">Population ${p.name}</span>${stat("failures", fit.failures)}${stat("suspended", sus)}${stat("β fit", fit.beta.toFixed(2))}${stat("90% CI β", bs.beta.map((x) => x.toFixed(2)).join(" – "))}${stat("η fit", fmt(fit.eta, 0) + " h")}${stat("90% CI η", bs.eta.map((x) => fmt(x, 0)).join(" – "))}${stat("B10", fmt(R.bLife(0.1, fit.beta, fit.eta), 0) + " h")}${stat("R²", fit.r2.toFixed(3))}</div>`;
        const xs = fit.points.map((q) => q.t), lo = Math.min(...xs), hi = Math.max(...xs);
        wsSeries.push({ pts: fit.points.map((q) => [q.t, Math.log(-Math.log(1 - q.F))]), cls: "rc-dot-" + p.cls, dots: true });
        wsSeries.push({ pts: [lo, hi].map((t) => [t, fit.beta * Math.log(t / fit.eta)]), cls: "rc-line-" + p.cls });
        tMax = Math.max(tMax, R.bLife(0.99, fit.beta, fit.eta));
        p.fit = fit; p.bs = bs;
      }
      const grid = Array.from({ length: 50 }, (_, i) => (i + 0.5) / 50 * (tMax || 1));
      pops.forEach((p, k) => {
        if (!p.fit) return;
        rSeries.push({ pts: grid.map((t) => [t, R.weibullR(t, p.fit.beta, p.fit.eta)]), cls: "rc-line-" + p.cls });
        if (k === 0) band = grid.map((t) => { const rs = p.bs.betas.map((b, i) => R.weibullR(t, b, p.bs.etas[i])); return [t, R.percentile(rs, 0.05), R.percentile(rs, 0.95)]; });
      });
      out.innerHTML = html;
      plots.innerHTML = wsSeries.length ? `<div class="chart-pair"><figure>${chart({ series: wsSeries, logX: true, xLabel: "time (h, log scale)", yLabel: "ln(−ln(1−F))", label: "Weibull probability plot" })}<figcaption>Weibull plot: the slope is β. Points use median ranks (Johnson-adjusted when units are suspended).</figcaption></figure>`
        + `<figure>${chart({ series: rSeries, band, y0: 0, y1: 1, xLabel: "time (h)", yLabel: "reliability R(t)", label: "Reliability versus time" })}<figcaption>Reliability R(t) with a 90% bootstrap band for population A.</figcaption></figure></div>` : "";
    };
    wl.addEventListener("input", run); wl.addEventListener("change", run); run();
  }

  /* ---------- Lab: FIT and acceleration ---------- */
  const fl = $("#lab-fit");
  if (fl) {
    const f = (n) => $(`[data-f-${n}]`, fl), out = $("[data-f-out]", fl), sr = $("[data-f-sr]", fl);
    const run = () => {
      const units = Math.round(num(f("units"), 1, 1e7, 231)), hours = num(f("hours"), 1, 1e6, 1000), fails = Math.round(num(f("fails"), 0, 50, 0));
      const ea = num(f("ea"), 0.05, 2, 0.7), tu = num(f("tuse"), -40, 200, 55), ts = num(f("tstress"), -40, 300, 125), extra = num(f("extra"), 1, 1e6, 1);
      const af = R.arrheniusAF(ea, tu, ts) * extra, T = units * hours * af;
      const rows = [0.6, 0.9, 0.95].map((cl) => { const fit = R.fitUpper(fails, T, cl); return `<tr><td>${cl * 100}%</td><td>${fmt(fit, 1)}</td><td>${fmt(1e9 / fit / 8760, 0)} years</td><td>${(R.afrFromFit(fit) * 100).toFixed(4)}%</td></tr>`; }).join("");
      out.innerHTML = `<div class="lab-stats">${stat("Arrhenius AF", fmt(R.arrheniusAF(ea, tu, ts), 1))}${stat("total AF", fmt(af, 1))}${stat("equivalent device-hours", fmt(T, 3))}${stat("point estimate", fails ? fmt(fails / T * 1e9, 1) + " FIT" : "n/a with 0 failures")}</div>`
        + `<div class="table-wrap"><table class="lab-table"><thead><tr><th>Confidence</th><th>FIT (upper bound)</th><th>MTTF</th><th>AFR</th></tr></thead><tbody>${rows}</tbody></table></div>`
        + (ts <= tu ? `<p class="lab-error">Stress temperature should be higher than use temperature.</p>` : "");
      const Rt = num(f("r"), 0.5, 0.99999, 0.99), C = num(f("c"), 0.5, 0.999, 0.9);
      sr.innerHTML = `${stat("units needed with zero failures", R.successRunN(Rt, C).toLocaleString("en-US"))} <span class="small muted">n = ln(1 − C) / ln(R)</span>`;
    };
    fl.addEventListener("input", run); fl.addEventListener("change", run); run();
  }

  /* ---------- Lab: NAND ---------- */
  const nl = $("#lab-nand");
  if (nl) {
    const f = (n) => $(`[data-n-${n}]`, nl), out = $("[data-n-out]", nl), plot = $("[data-n-plot]", nl), peLab = $("[data-n-pelabel]", nl);
    const run = () => {
      const type = f("type").value, c = R.NAND[type];
      const pe = Math.round(num(f("pe"), 0, 2, 0.5) * c.pe), days = num(f("days"), 0, 3650, 365), tempC = num(f("temp"), 0, 125, 40), reads = num(f("reads"), 0, 1e7, 0);
      peLab.textContent = pe.toLocaleString("en-US") + " P/E cycles (" + Math.round(pe / c.pe * 100) + "% of the model's rated cycles)";
      const m = R.nandModel({ type, pe, days, tempC, reads });
      const status = m.margin >= 2 ? ["ok", "Comfortable margin"] : m.margin >= 1 ? ["warn", "Thin margin: refresh or retire soon"] : ["bad", "Beyond the ECC limit: uncorrectable errors expected"];
      out.innerHTML = `<div class="lab-stats">${stat("RBER", m.rber.toExponential(2))}${stat("ECC limit (model)", m.limit.toExponential(2))}${stat("margin", m.margin.toFixed(2) + "×")}<span class="pill pill-${status[0]}">${status[1]}</span></div>`
        + `<div class="lab-stats small">${stat("wear factor", m.terms.wear.toFixed(2) + "×")}${stat("retention term", m.terms.retention.toFixed(2))}${stat("read-disturb term", m.terms.readDisturb.toFixed(2))}${stat("bake AF vs 40 °C (Ea 1.1 eV)", fmt(m.af, 1))}</div>`;
      const grid = Array.from({ length: 41 }, (_, i) => i / 40 * 2 * c.pe);
      plot.innerHTML = chart({ logY: true, xLabel: "P/E cycles", yLabel: "RBER (log)", label: "RBER versus P/E cycles",
        series: [{ pts: grid.map((p) => [p, R.nandModel({ type, pe: p, days: 0, tempC: 40, reads: 0 }).rber]), cls: "rc-line-b" },
                 { pts: grid.map((p) => [p, R.nandModel({ type, pe: p, days, tempC, reads }).rber]), cls: "rc-line-a" }],
        hlines: [{ y: m.limit, label: "ECC correction limit (model)" }], marks: [[pe, m.rber]] })
        + `<p class="small muted">Blue: fresh data (no retention, no reads). Green: your retention, temperature and read settings. Dot: current P/E count.</p>`;
    };
    nl.addEventListener("input", run); nl.addEventListener("change", run); run();
  }

  /* ---------- Lab: SMART ---------- */
  const sl = $("#lab-smart");
  if (sl) {
    const f = (n) => $(`[data-s-${n}]`, sl), out = $("[data-s-out]", sl), plots = $("[data-s-plots]", sl);
    const run = () => {
      const sc = f("scenario").value, cap = num(f("cap"), 0.25, 32, 1), seed = Math.round(num(f("seed"), 1, 99999, 11));
      const rows = R.smartGen(sc, 120, seed), a = R.smartAnalyze(rows, cap, 10), L = a.last;
      const kv = [["Power On Hours", L.poh.toLocaleString("en-US")], ["Power Cycles", L.cycles], ["Unsafe Shutdowns", L.unsafe], ["Data Units Written", L.dataUnitsWritten.toLocaleString("en-US") + " (" + L.tbWritten.toFixed(1) + " TB)"],
        ["Available Spare / Threshold", L.spare + "% / 10%"], ["Percentage Used", L.used + "%"], ["Media and Data Integrity Errors", L.media], ["Composite Temperature (latest / max)", L.temp + " °C / " + a.maxTemp + " °C"]];
      out.innerHTML = `<div class="grid-kv"><table class="lab-kv"><tbody>${kv.map((r) => `<tr><th>${r[0]}</th><td>${r[1]}</td></tr>`).join("")}</tbody></table>`
        + `<div><div class="lab-stats">${stat("writes per day", a.tbPerDay.toFixed(2) + " TB")}${stat("DWPD", a.dwpd.toFixed(2))}${stat("spare used per month", a.spareDropPerMonth.toFixed(2) + "%")}${stat("temp vs daily media errors r", a.corr.toFixed(2))}${stat("anomalies (temp / media)", a.tempFlags.length + " / " + a.mediaFlags.length)}</div>`
        + `<p class="lab-label">Engineering interpretation</p><ul class="lab-notes">${a.notes.map((n) => `<li>${esc(n)}</li>`).join("")}</ul></div></div>`;
      const day = (k) => rows.map((r) => [r.day, r[k]]);
      const mk = (flags, k) => flags.map((fl) => [rows[fl.i].day, rows[fl.i][k]]);
      plots.innerHTML = `<div class="chart-grid">`
        + `<figure>${chart({ h: 200, series: [{ pts: day("temp"), cls: "rc-line-a" }], marks: mk(a.tempFlags, "temp"), xLabel: "day", yLabel: "°C", label: "Temperature" })}<figcaption>Composite temperature; dots are rolling z-score anomalies (|z| &gt; 3, 14-day window).</figcaption></figure>`
        + `<figure>${chart({ h: 200, series: [{ pts: day("spare"), cls: "rc-line-b" }], hlines: [{ y: 10, label: "threshold" }], y0: 0, y1: 105, xLabel: "day", yLabel: "%", label: "Available spare" })}<figcaption>Available spare against its threshold.</figcaption></figure>`
        + `<figure>${chart({ h: 200, series: [{ pts: day("media"), cls: "rc-line-r" }], marks: mk(a.mediaFlags, "media"), xLabel: "day", yLabel: "count", label: "Media errors" })}<figcaption>Cumulative media and data integrity errors.</figcaption></figure>`
        + `<figure>${chart({ h: 200, series: [{ pts: day("tbWritten"), cls: "rc-line-a" }], xLabel: "day", yLabel: "TB", label: "Data written" })}<figcaption>Total data written (from Data Units Written).</figcaption></figure></div>`;
    };
    sl.addEventListener("input", run); sl.addEventListener("change", run); run();
  }

  /* ---------- Lab: qualification test data ---------- */
  const ql = $("#lab-qualdata");
  if (ql) {
    const f = (n) => $(`[data-q-${n}]`, ql), out = $("[data-q-out]", ql), plot = $("[data-q-plot]", ql), tbl = $("[data-q-table]", ql);
    const run = () => {
      const n = Math.round(num(f("n"), 30, 600, 150)), drift = num(f("drift"), 0, 4, 1.5), limit = num(f("limit"), 10.5, 30, 13), seed = Math.round(num(f("seed"), 1, 99999, 5));
      const rows = R.qualGen(n, seed, drift, limit), a = R.qualAnalyze(rows);
      const p = (x) => (x < 1e-4 ? "&lt; 0.0001" : x.toFixed(4));
      out.innerHTML = `<div class="table-wrap"><table class="lab-table"><thead><tr><th>Lot</th><th>Units</th><th>Mean drift (nA)</th><th>SD</th><th>Failures</th></tr></thead><tbody>`
        + a.lotStats.map((s) => `<tr><td>${s.lot}</td><td>${s.n}</td><td>${s.mean.toFixed(2)}</td><td>${s.sd.toFixed(2)}</td><td>${s.fails}</td></tr>`).join("") + `</tbody></table></div>`
        + `<div class="lab-stats">${stat("paired t (post vs pre)", a.paired.t.toFixed(2) + ", p " + p(a.paired.p))}${stat(`Welch t (${a.welch.lot} vs rest)`, a.welch.t.toFixed(2) + ", p " + p(a.welch.p))}${stat("failures", a.fails + " / " + a.n)}${stat("90% CI failure fraction", (a.ci[0] * 100).toFixed(2) + "% – " + (a.ci[1] * 100).toFixed(2) + "%")}${stat("outliers (robust |z| &gt; 3.5)", a.outliers.length)}</div>`
        + `<p class="lab-label">Draft conclusion</p><p class="small">Leakage ${a.paired.p < 0.05 ? "increased significantly" : "did not change significantly"} after stress. Lot ${a.welch.lot} ${a.welch.p < 0.05 ? "drifted significantly more than the other lots" : "is not significantly different from the others"}. ${a.fails} of ${a.n} units crossed the ${limit} nA criterion (90% CI ${(a.ci[0] * 100).toFixed(1)}% to ${(a.ci[1] * 100).toFixed(1)}%). ${a.outliers.length ? "Outliers: " + a.outliers.slice(0, 6).map((r) => r.id + " (" + r.lot + ")").join(", ") + (a.outliers.length > 6 ? "…" : "") + " → send to FA." : "No outliers."} Limitations: synthetic data, one measured parameter, the failure limit is an assumption, and statistical significance is not the same as a reliability risk.</p>`;
      const lots = ["L1", "L2", "L3"], jit = R.rng(seed + 1);
      plot.innerHTML = chart({ h: 230, xLabel: "lot (L1, L2, L3)", yLabel: "post-test leakage (nA)", label: "Post-test leakage by lot",
        series: lots.map((L, k) => ({ pts: rows.filter((r) => r.lot === L).map((r) => [k + 1 + (jit() - 0.5) * 0.5, r.post]), cls: "rc-dot-" + ["a", "b", "c"][k], dots: true, r: 2.6 })),
        hlines: [{ y: limit, label: "failure criterion" }] });
      tbl.innerHTML = `<thead><tr><th>Device ID</th><th>Lot</th><th>Stress</th><th>Duration (h)</th><th>Pre (nA)</th><th>Post (nA)</th><th>Failure</th></tr></thead><tbody>`
        + rows.slice(0, 12).map((r) => `<tr><td>${r.id}</td><td>${r.lot}</td><td>${r.stress}</td><td>${r.hours}</td><td>${r.pre.toFixed(2)}</td><td>${r.post.toFixed(2)}</td><td>${r.fail ? "FAIL" : "pass"}</td></tr>`).join("") + "</tbody>";
    };
    ql.addEventListener("input", run); ql.addEventListener("change", run); run();
  }

  /* ---------- Lab: FA decision tree ---------- */
  const fa = $("#lab-fa");
  if (fa) {
    const box = $("[data-fa-box]", fa), trail = $("[data-fa-trail]", fa);
    let path = [{ node: "start", ans: null }];
    const draw = () => {
      const cur = R.FA_TREE[path[path.length - 1].node];
      trail.innerHTML = path.slice(0, -1).map((p, i) => `<li>${esc(R.FA_TREE[p.node].q)} <b>${path[i + 1].ans}</b></li>`).join("");
      box.innerHTML = cur.end
        ? `<p class="fa-end"><strong>Suggested next step:</strong> ${esc(cur.end)}</p><div class="actions"><button type="button" class="btn btn-ghost" data-fa="back">Back</button><button type="button" class="btn btn-primary" data-fa="restart">Start again</button></div>`
        : `<p class="fa-q">${esc(cur.q)}</p><div class="actions"><button type="button" class="btn btn-primary" data-fa="yes">Yes</button><button type="button" class="btn btn-ghost" data-fa="no">No</button>${path.length > 1 ? '<button type="button" class="btn btn-ghost" data-fa="back">Back</button>' : ""}</div>`;
    };
    fa.addEventListener("click", (e) => {
      const b = e.target.closest("[data-fa]"); if (!b) return;
      const act = b.dataset.fa, cur = R.FA_TREE[path[path.length - 1].node];
      if (act === "restart") path = [{ node: "start", ans: null }];
      else if (act === "back") { if (path.length > 1) path.pop(); }
      else path.push({ node: cur[act], ans: act === "yes" ? "Yes" : "No" });
      draw();
    });
    draw();
  }
})();
