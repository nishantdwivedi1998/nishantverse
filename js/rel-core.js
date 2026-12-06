/* NishantVerse Engineering Labs: pure reliability maths and synthetic data generators (no DOM).
   Works in the browser (window.RelCore) and in Node (module.exports) for tests. */
(function (root, factory) {
  if (typeof module === "object" && module.exports) module.exports = factory();
  else root.RelCore = factory();
})(typeof self !== "undefined" ? self : this, function () {
  "use strict";
  const K_EV = 8.617e-5;

  /* ---------- random numbers (seeded, reproducible) ---------- */
  function rng(seed) {
    let a = (seed >>> 0) || 1;
    return function () {
      a = (a + 0x6d2b79f5) >>> 0;
      let t = a;
      t = Math.imul(t ^ (t >>> 15), t | 1);
      t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
      return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
  }
  function normal(rand) {
    let u = 0, v = 0;
    while (u === 0) u = rand();
    while (v === 0) v = rand();
    return Math.sqrt(-2 * Math.log(u)) * Math.cos(2 * Math.PI * v);
  }

  /* ---------- special functions ---------- */
  function lgamma(x) {
    const c = [76.18009172947146, -86.50532032941677, 24.01409824083091, -1.231739572450155, 0.1208650973866179e-2, -0.5395239384953e-5];
    let y = x, tmp = x + 5.5;
    tmp -= (x + 0.5) * Math.log(tmp);
    let ser = 1.000000000190015;
    for (let j = 0; j < 6; j++) ser += c[j] / ++y;
    return -tmp + Math.log(2.5066282746310005 * ser / x);
  }
  function betacf(a, b, x) {
    const MAXIT = 200, EPS = 3e-14, FPMIN = 1e-300;
    const qab = a + b, qap = a + 1, qam = a - 1;
    let c = 1, d = 1 - qab * x / qap;
    if (Math.abs(d) < FPMIN) d = FPMIN;
    d = 1 / d;
    let h = d;
    for (let m = 1; m <= MAXIT; m++) {
      const m2 = 2 * m;
      let aa = m * (b - m) * x / ((qam + m2) * (a + m2));
      d = 1 + aa * d; if (Math.abs(d) < FPMIN) d = FPMIN;
      c = 1 + aa / c; if (Math.abs(c) < FPMIN) c = FPMIN;
      d = 1 / d; h *= d * c;
      aa = -(a + m) * (qab + m) * x / ((a + m2) * (qap + m2));
      d = 1 + aa * d; if (Math.abs(d) < FPMIN) d = FPMIN;
      c = 1 + aa / c; if (Math.abs(c) < FPMIN) c = FPMIN;
      d = 1 / d;
      const del = d * c;
      h *= del;
      if (Math.abs(del - 1) < EPS) break;
    }
    return h;
  }
  function betai(a, b, x) {
    if (x <= 0) return 0;
    if (x >= 1) return 1;
    const bt = Math.exp(lgamma(a + b) - lgamma(a) - lgamma(b) + a * Math.log(x) + b * Math.log(1 - x));
    return x < (a + 1) / (a + b + 2) ? bt * betacf(a, b, x) / a : 1 - bt * betacf(b, a, 1 - x) / b;
  }
  /* two-sided p-value of Student's t */
  function tTwoSidedP(t, df) { return betai(df / 2, 0.5, df / (df + t * t)); }
  function bisect(f, lo, hi, it) {
    for (let i = 0; i < (it || 200); i++) { const mid = (lo + hi) / 2; if (f(mid)) hi = mid; else lo = mid; }
    return (lo + hi) / 2;
  }
  function poissonCdf(r, mu) {
    let term = Math.exp(-mu), sum = term;
    for (let i = 1; i <= r; i++) { term *= mu / i; sum += term; }
    return Math.min(1, sum);
  }
  /* chi-square quantile for even degrees of freedom 2r+2 (exact via the Poisson link) */
  function chi2EvenPpf(p, r) { return bisect((x) => 1 - poissonCdf(r, x / 2) >= p, 0, 2000); }
  function binomCdf(x, n, p) {
    if (p <= 0) return 1;
    if (p >= 1) return x >= n ? 1 : 0;
    let s = 0;
    for (let k = 0; k <= x; k++) s += Math.exp(lgamma(n + 1) - lgamma(k + 1) - lgamma(n - k + 1) + k * Math.log(p) + (n - k) * Math.log(1 - p));
    return Math.min(1, s);
  }
  /* exact Clopper-Pearson two-sided interval */
  function clopperPearson(x, n, conf) {
    const a = (1 - conf) / 2;
    const lo = x === 0 ? 0 : bisect((p) => 1 - binomCdf(x - 1, n, p) >= a, 0, 1);
    const hi = x === n ? 1 : bisect((p) => binomCdf(x, n, p) <= a, 0, 1);
    return [lo, hi];
  }

  /* ---------- reliability formulas ---------- */
  function arrheniusAF(ea, tUseC, tStressC) {
    return Math.exp(ea / K_EV * (1 / (tUseC + 273.15) - 1 / (tStressC + 273.15)));
  }
  function fitUpper(failures, deviceHours, cl) { return chi2EvenPpf(cl, failures) / (2 * deviceHours) * 1e9; }
  function successRunN(R, C) { return Math.ceil(Math.log(1 - C) / Math.log(R) - 1e-9); }
  function afrFromFit(fit) { return 1 - Math.exp(-8760 * fit / 1e9); }

  /* ---------- Weibull ---------- */
  function weibullSample(beta, eta, n, rand) {
    const out = [];
    for (let i = 0; i < n; i++) out.push(eta * Math.pow(-Math.log(1 - rand()), 1 / beta));
    return out;
  }
  /* rank regression (y on x) with Johnson adjusted ranks for suspensions and Bernard median ranks */
  function weibullFit(times, suspended) {
    const n = times.length;
    const idx = times.map((t, i) => i).sort((a, b) => times[a] - times[b]);
    let prev = 0;
    const pts = [];
    idx.forEach((i, pos) => {
      if (suspended && suspended[i]) return;
      const rev = n - pos;
      const order = (rev * prev + n + 1) / (rev + 1);
      prev = order;
      pts.push({ t: times[i], F: (order - 0.3) / (n + 0.4) });
    });
    if (pts.length < 2) return null;
    const xs = pts.map((p) => Math.log(p.t)), ys = pts.map((p) => Math.log(-Math.log(1 - p.F)));
    const m = xs.length, mx = xs.reduce((a, b) => a + b) / m, my = ys.reduce((a, b) => a + b) / m;
    let sxy = 0, sxx = 0, syy = 0;
    for (let k = 0; k < m; k++) { sxy += (xs[k] - mx) * (ys[k] - my); sxx += (xs[k] - mx) ** 2; syy += (ys[k] - my) ** 2; }
    const beta = sxy / sxx, b0 = my - beta * mx;
    return { beta, eta: Math.exp(-b0 / beta), r2: (sxy * sxy) / (sxx * syy), points: pts, failures: m };
  }
  function weibullR(t, beta, eta) { return Math.exp(-Math.pow(t / eta, beta)); }
  function bLife(p, beta, eta) { return eta * Math.pow(-Math.log(1 - p), 1 / beta); }
  function percentile(arr, q) {
    const s = arr.slice().sort((a, b) => a - b);
    const pos = (s.length - 1) * q, lo = Math.floor(pos), hi = Math.ceil(pos);
    return s[lo] + (s[hi] - s[lo]) * (pos - lo);
  }
  function weibullBootstrap(times, suspended, B, rand) {
    const n = times.length, betas = [], etas = [];
    for (let b = 0; b < B; b++) {
      const t = [], s = [];
      for (let i = 0; i < n; i++) { const j = Math.floor(rand() * n); t.push(times[j]); s.push(suspended ? suspended[j] : false); }
      const f = weibullFit(t, s);
      if (f && isFinite(f.beta) && f.beta > 0) { betas.push(f.beta); etas.push(f.eta); }
    }
    return { betas, etas, beta: [percentile(betas, 0.05), percentile(betas, 0.95)], eta: [percentile(etas, 0.05), percentile(etas, 0.95)] };
  }
  /* generate a test: n units, Weibull lives, test ends at tEnd (units still alive are suspensions) */
  function weibullTest(beta, eta, n, tEnd, seed) {
    const rand = rng(seed);
    const lives = weibullSample(beta, eta, n, rand);
    const times = lives.map((t) => (tEnd && t > tEnd ? tEnd : t));
    const susp = lives.map((t) => !!(tEnd && t > tEnd));
    return { times, susp };
  }

  /* ---------- NAND educational model (synthetic assumptions, not real product data) ---------- */
  const NAND = {
    SLC: { b0: 1e-8, pe: 50000, rd: 1e6 },
    MLC: { b0: 1e-6, pe: 5000, rd: 3e5 },
    TLC: { b0: 2e-5, pe: 2000, rd: 1e5 },
    QLC: { b0: 1e-4, pe: 800, rd: 5e4 },
  };
  function nandModel(o) {
    const c = NAND[o.type];
    const wear = Math.pow(o.pe / c.pe, 2);
    const af = arrheniusAF(1.1, 40, o.tempC);
    const ret = 0.02 * Math.sqrt(Math.max(0, o.days) * af) * (1 + 3 * o.pe / c.pe);
    const rd = o.reads / c.rd;
    const rber = c.b0 * (1 + 4 * wear) * (1 + ret + rd);
    const limit = 25 * c.b0;
    return { rber, limit, margin: limit / rber, af, terms: { wear: 1 + 4 * wear, retention: ret, readDisturb: rd } };
  }

  /* ---------- SMART synthetic log ---------- */
  const SCENARIOS = ["healthy", "wearout", "thermal", "media"];
  function smartGen(scenario, days, seed) {
    const rand = rng(seed);
    const rows = [];
    let poh = 8000, cycles = 600, dw = 180000, spare = 100, used = 22, media = 0, unsafe = 4;
    for (let d = 0; d < days; d++) {
      const heavy = rand() < 0.15;
      let gb = (heavy ? 900 : 300) + 120 * normal(rand);
      if (scenario === "wearout") gb *= 2.2;
      gb = Math.max(20, gb);
      let temp = 41 + 3 * normal(rand) + (heavy ? 6 : 0);
      if (scenario === "thermal" && d > days * 0.55) temp += 14 + 4 * rand();
      poh += 24; if (rand() < 0.3) cycles += 1;
      if (rand() < 0.01) unsafe += 1;
      dw += gb * 1e9 / 512000;
      used += gb / 2600 * (scenario === "wearout" ? 1.7 : 1);
      if (scenario === "wearout" && d > days * 0.5 && rand() < 0.25) spare -= 1;
      if (scenario === "thermal" && temp > 60 && rand() < 0.35) media += 1;
      if (scenario === "media" && d > days * 0.6 && rand() < 0.45) media += 1 + Math.floor(3 * rand() * (d / days));
      rows.push({ day: d + 1, temp: Math.round(temp), poh, cycles, unsafe, dataUnitsWritten: Math.round(dw), tbWritten: dw * 512000 / 1e12,
        gbToday: gb, spare: Math.max(0, spare), used: Math.min(255, Math.round(used)), media });
    }
    return rows;
  }
  function mean(a) { return a.reduce((s, x) => s + x, 0) / a.length; }
  function sd(a) { const m = mean(a); return Math.sqrt(a.reduce((s, x) => s + (x - m) ** 2, 0) / Math.max(1, a.length - 1)); }
  function pearson(a, b) {
    const ma = mean(a), mb = mean(b);
    let sab = 0, saa = 0, sbb = 0;
    for (let i = 0; i < a.length; i++) { sab += (a[i] - ma) * (b[i] - mb); saa += (a[i] - ma) ** 2; sbb += (b[i] - mb) ** 2; }
    return saa && sbb ? sab / Math.sqrt(saa * sbb) : 0;
  }
  /* rolling z-score of a series against the previous `win` points */
  function rollingZ(series, win, thr) {
    const flags = [];
    for (let i = win; i < series.length; i++) {
      const w = series.slice(i - win, i), m = mean(w), s = sd(w) || 1e-9;
      const z = (series[i] - m) / s;
      if (Math.abs(z) > thr) flags.push({ i, z });
    }
    return flags;
  }
  function smartAnalyze(rows, capacityTB, spareThreshold) {
    const last = rows[rows.length - 1], first = rows[0], days = rows.length;
    const mediaDelta = rows.map((r, i) => (i ? r.media - rows[i - 1].media : 0));
    const temps = rows.map((r) => r.temp);
    const tbPerDay = (last.tbWritten - first.tbWritten) / (days - 1);
    const spareDrop = (first.spare - last.spare) / days * 30;
    const tempFlags = rollingZ(temps, 14, 3);
    const mediaFlags = rollingZ(mediaDelta, 14, 3).filter((f) => f.z > 0);
    const corr = pearson(temps, mediaDelta);
    const notes = [];
    if (last.spare <= spareThreshold) notes.push("Available spare is at or below its threshold: the drive would set a critical warning.");
    else if (spareDrop > 0.5) notes.push("Available spare is falling steadily; plan replacement before it reaches the threshold.");
    if (last.media > first.media) notes.push(`Media and data integrity errors increased by ${last.media - first.media}; any increase needs investigation.`);
    if (Math.max(...temps) >= 70) notes.push("Temperature reached 70 °C or more; check airflow and time spent above the warning threshold.");
    if (Math.abs(corr) > 0.3 && last.media > first.media) notes.push(`Daily media errors correlate with temperature (r = ${corr.toFixed(2)}); a thermal cause is worth testing.`);
    if (last.used > 80) notes.push("Percentage Used is above 80%: the drive is late in its rated endurance.");
    if (!notes.length) notes.push("No warning signs: trends are flat and within normal ranges.");
    return { last, tbPerDay, dwpd: tbPerDay / capacityTB, spareDropPerMonth: spareDrop, tempFlags, mediaFlags, corr, notes, maxTemp: Math.max(...temps) };
  }

  /* ---------- reliability test data (synthetic qualification lot) ---------- */
  function qualGen(n, seed, driftL3, limit) {
    const rand = rng(seed), rows = [];
    for (let i = 0; i < n; i++) {
      const lot = ["L1", "L2", "L3"][i % 3];
      const pre = 10 + normal(rand);
      const d = lot === "L3" ? driftL3 + 0.6 * normal(rand) : 0.4 + 0.4 * normal(rand);
      const post = pre + d + (rand() < 0.02 ? 2.5 + rand() * 2 : 0);
      rows.push({ id: "D" + String(i + 1).padStart(3, "0"), lot, stress: i % 2 ? "HTOL" : "TC", hours: i % 2 ? 1000 : 500, pre, post, delta: post - pre, fail: post > limit });
    }
    return rows;
  }
  function median(a) { return percentile(a, 0.5); }
  function qualAnalyze(rows) {
    const deltas = rows.map((r) => r.delta);
    const med = median(deltas), mad = median(deltas.map((d) => Math.abs(d - med))) * 1.4826 || 1e-9;
    const outliers = rows.filter((r) => Math.abs((r.delta - med) / mad) > 3.5);
    const n = rows.length, md = mean(deltas), s = sd(deltas), t = md / (s / Math.sqrt(n));
    const paired = { t, df: n - 1, p: tTwoSidedP(t, n - 1) };
    const lots = {};
    rows.forEach((r) => { (lots[r.lot] = lots[r.lot] || []).push(r.delta); });
    const lotStats = Object.keys(lots).sort().map((k) => ({ lot: k, n: lots[k].length, mean: mean(lots[k]), sd: sd(lots[k]), fails: rows.filter((r) => r.lot === k && r.fail).length }));
    const worst = lotStats.slice().sort((a, b) => b.mean - a.mean)[0];
    const a = lots[worst.lot], b = rows.filter((r) => r.lot !== worst.lot).map((r) => r.delta);
    const va = sd(a) ** 2 / a.length, vb = sd(b) ** 2 / b.length;
    const tw = (mean(a) - mean(b)) / Math.sqrt(va + vb);
    const dfw = (va + vb) ** 2 / (va * va / (a.length - 1) + vb * vb / (b.length - 1));
    const fails = rows.filter((r) => r.fail).length;
    return { outliers, paired, lotStats, welch: { lot: worst.lot, t: tw, df: dfw, p: tTwoSidedP(tw, dfw) }, fails, n, ci: clopperPearson(fails, n, 0.9) };
  }

  /* ---------- failure analysis decision tree (generic, educational) ---------- */
  const FA_TREE = {
    start: { q: "Can you reproduce the failure on retest?", yes: "repeat", no: "ntf" },
    ntf: { end: "No trouble found (NTF). Do not close it. Retest across temperature and voltage corners, check for intermittent contacts and sockets, review the test log and handling history, and track NTF rate as its own metric. If the unit came from the field, compare the customer's conditions with your test." },
    repeat: { q: "Does the failure correlate with a specific stress or condition (temperature, voltage, a stress test, a workload)?", yes: "stressed", no: "param" },
    stressed: { q: "Did the failure appear only after a stress test such as HTOL, TC or a retention bake?", yes: "mech", no: "cond" },
    mech: { q: "Do several units from different lots show the same signature?", yes: "intrinsic", no: "extrinsic" },
    intrinsic: { end: "Likely a population-level (intrinsic) mechanism. Fit a Weibull or lognormal to the failure times, check β (> 1 suggests wear-out), confirm the mechanism by physical FA, and re-check design margin and acceleration assumptions. This can block qualification: start an 8D." },
    extrinsic: { end: "Likely an extrinsic (defect-driven) failure in a sub-population. Check lot, wafer and position history, do physical FA to find the defect, and look for the process step that created it (occurrence) and why screening missed it (escape)." },
    cond: { end: "Condition-sensitive failure (for example only at hot or low voltage). Run a shmoo plot over voltage and temperature, compare with good units, and check whether it is a marginal design path or a parametric shift. Next experiment: a small DOE over the suspected conditions." },
    param: { q: "Is there a measurable electrical drift (leakage, Vth, resistance, RBER) compared with the baseline or with good units?", yes: "drift", no: "func" },
    drift: { q: "Is the drift seen in most units of the population, or only in this device?", yes: "popdrift", no: "devdrift" },
    popdrift: { end: "Population-level drift: a degradation mechanism is active. Analyse drift versus time at each read-point, extrapolate to end of life with the right model, and check whether limits will be crossed within the mission life." },
    devdrift: { end: "Device-specific drift: an outlier. Use robust statistics to confirm it is an outlier, then do fault isolation (thermal or emission imaging, bit maps for memory) on this unit and compare with a good neighbour." },
    func: { end: "Functional failure without parametric drift. Use logic or scan diagnosis (or bit maps for memory) to localise the failing circuit, then fault isolation and physical analysis. For SSDs, check firmware logs and version first: many system failures have no physical defect." },
  };

  return { K_EV, rng, normal, lgamma, betai, tTwoSidedP, poissonCdf, chi2EvenPpf, binomCdf, clopperPearson, arrheniusAF, fitUpper, successRunN, afrFromFit,
    weibullSample, weibullFit, weibullR, bLife, weibullBootstrap, weibullTest, percentile, NAND, nandModel, SCENARIOS, smartGen, smartAnalyze, pearson, rollingZ,
    mean, sd, qualGen, qualAnalyze, FA_TREE };
});
