// Tests for js/rel-core.js: node tests/rel-core.test.js
const R = require("../js/rel-core.js");
let groups = 0;
const near = (a, b, tol, msg) => { if (!(Math.abs(a - b) <= tol)) throw new Error(`${msg}: ${a} vs ${b}`); };
function group(name, fn) { fn(); groups++; }

group("arrhenius", () => near(R.arrheniusAF(0.7, 55, 125), 77.7, 0.5, "AF 0.7eV 55->125"));
group("chi-square even dof", () => {
  near(R.chi2EvenPpf(0.6, 0), 1.8326, 0.001, "chi2 0.6 dof2");
  near(R.chi2EvenPpf(0.9, 0), 4.6052, 0.001, "chi2 0.9 dof2");
  near(R.chi2EvenPpf(0.6, 1), 4.0446, 0.001, "chi2 0.6 dof4");
  near(R.chi2EvenPpf(0.9, 1), 7.7794, 0.001, "chi2 0.9 dof4");
});
group("FIT bound", () => {
  const T = 231 * 1000 * R.arrheniusAF(0.7, 55, 125);
  near(R.fitUpper(0, T, 0.6), 51, 1, "FIT 60%");
  near(R.fitUpper(0, T, 0.9), 128, 1.5, "FIT 90%");
});
group("success run", () => { if (R.successRunN(0.99, 0.9) !== 230) throw new Error("n"); if (R.successRunN(0.9, 0.9) !== 22) throw new Error("n2"); });
group("weibull fit", () => {
  const rand = R.rng(3), t = R.weibullSample(2, 1000, 2000, rand);
  const f = R.weibullFit(t);
  near(f.beta, 2, 0.15, "beta"); near(f.eta, 1000, 40, "eta");
  near(R.weibullR(1000, 2, 1000), Math.exp(-1), 1e-12, "R(eta)");
});
group("johnson ranks without suspensions equal order", () => {
  const f = R.weibullFit([5, 1, 3, 2, 4]);
  near(f.points[0].F, (1 - 0.3) / 5.4, 1e-12, "first rank"); near(f.points[4].F, (5 - 0.3) / 5.4, 1e-12, "last rank");
});
group("suspensions shift ranks", () => {
  const f = R.weibullFit([1, 2, 3, 4], [false, true, false, false]);
  near(f.points[1].F, ((2 * 1 + 5) / 3 - 0.3) / 4.4, 1e-12, "adjusted rank after suspension");
});
group("clopper-pearson", () => {
  const ci = R.clopperPearson(0, 231, 0.9);
  near(ci[1], 1 - Math.pow(0.05, 1 / 231), 1e-6, "upper for 0 fails");
  const c2 = R.clopperPearson(5, 100, 0.95); near(c2[0], 0.0164, 0.0005, "lo"); near(c2[1], 0.1128, 0.0005, "hi");
});
group("t distribution", () => { near(R.tTwoSidedP(2.0, 10), 0.0734, 0.0005, "p t=2 df=10"); near(R.tTwoSidedP(0, 5), 1, 1e-9, "p t=0"); });
group("nand model monotonic", () => {
  const a = R.nandModel({ type: "TLC", pe: 500, days: 30, tempC: 40, reads: 0 });
  const b = R.nandModel({ type: "TLC", pe: 1500, days: 30, tempC: 40, reads: 0 });
  const c = R.nandModel({ type: "TLC", pe: 1500, days: 30, tempC: 70, reads: 0 });
  const d = R.nandModel({ type: "TLC", pe: 1500, days: 30, tempC: 70, reads: 200000 });
  if (!(a.rber < b.rber && b.rber < c.rber && c.rber < d.rber)) throw new Error("not monotonic");
  near(R.nandModel({ type: "QLC", pe: 0, days: 0, tempC: 40, reads: 0 }).margin, 25, 1e-9, "fresh margin");
});
group("smart scenarios", () => {
  const h = R.smartAnalyze(R.smartGen("healthy", 120, 11), 1, 10);
  const m = R.smartAnalyze(R.smartGen("media", 120, 11), 1, 10);
  const w = R.smartAnalyze(R.smartGen("wearout", 120, 11), 1, 10);
  if (h.last.media !== 0) throw new Error("healthy has media errors");
  if (!(m.last.media > 10)) throw new Error("media scenario too quiet");
  if (!(w.last.spare < 100 && w.dwpd > h.dwpd)) throw new Error("wearout");
  if (!h.notes[0].startsWith("No warning")) throw new Error("healthy notes");
});
group("qual analysis finds the drifting lot", () => {
  const rows = R.qualGen(150, 5, 1.6, 13);
  const a = R.qualAnalyze(rows);
  if (a.welch.lot !== "L3" || !(a.welch.p < 0.001)) throw new Error("welch");
  if (!(a.paired.p < 0.001)) throw new Error("paired");
});
group("fa tree is closed", () => {
  for (const [k, v] of Object.entries(R.FA_TREE)) {
    if (v.end) continue;
    if (!R.FA_TREE[v.yes] || !R.FA_TREE[v.no]) throw new Error("dangling " + k);
  }
});
console.log(`${groups} test groups passed`);
