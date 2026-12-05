// Run with: node tests/labs-core.test.js
const L = require("../js/labs-core.js");
const assert = require("assert");
let n = 0;
const t = (name, fn) => { fn(); n++; console.log("ok -", name); };

t("gate truth tables", () => {
  const out = (g) => L.truthTable(g).map((r) => r.outs[0]).join("");
  assert.strictEqual(out("AND"), "0001"); assert.strictEqual(out("OR"), "0111");
  assert.strictEqual(out("NAND"), "1110"); assert.strictEqual(out("NOR"), "1000");
  assert.strictEqual(out("XOR"), "0110"); assert.strictEqual(out("XNOR"), "1001"); assert.strictEqual(out("NOT"), "10");
  assert.strictEqual(out("2:1 MUX"), "00110101"); // S I0 I1 order
  L.truthTable("Full adder").forEach((r) => { const s = r.ins.reduce((a, b) => a + b); assert.deepStrictEqual(r.outs, [s & 1, s >> 1]); });
  L.truthTable("Half adder").forEach((r) => { const s = r.ins[0] + r.ins[1]; assert.deepStrictEqual(r.outs, [s & 1, s >> 1]); });
});
t("number conversions", () => {
  let c = L.convert("-1", 8); assert.strictEqual(c.hex, "FF"); assert.strictEqual(c.signed, -1); assert.strictEqual(c.unsigned, 255);
  c = L.convert("0x3C", 8); assert.strictEqual(c.unsigned, 60); assert.strictEqual(c.bin, "00111100");
  c = L.convert("6", 4); assert.strictEqual(c.gray, "0101");
  c = L.convert("0b1011", 4); assert.strictEqual(c.gray, "1110");
  c = L.convert("-128", 8); assert.strictEqual(c.bin, "10000000");
  c = L.convert("4294967295", 32); assert.strictEqual(c.signed, -1); assert.strictEqual(c.hex, "FFFFFFFF");
  assert.ok(L.convert("256", 8).error);
  for (let i = 0; i < 1024; i++) assert.strictEqual(L.fromGray(L.toGray(i)), i);
});
t("float32", () => {
  assert.strictEqual(L.float32(0.1).hex, "3DCCCCCD");
  const f = L.float32(-2.5); assert.strictEqual(f.hex, "C0200000"); assert.strictEqual(f.sign, 1); assert.strictEqual(f.unbiased, 1); assert.strictEqual(f.mantissa, 1.25);
  assert.strictEqual(L.float32(1).hex, "3F800000");
  assert.strictEqual(L.float32(Infinity).kind, "infinity"); assert.strictEqual(L.float32(NaN).kind, "NaN");
  assert.strictEqual(L.float32(1e-45).kind, "subnormal"); assert.strictEqual(L.float32(0).kind, "zero");
});
t("cache geometry", () => {
  const g = L.cacheGeometry({ size: 16384, block: 64, ways: 1, addrBits: 32 });
  assert.strictEqual(g.sets, 256); assert.strictEqual(g.offsetBits, 6); assert.strictEqual(g.indexBits, 8); assert.strictEqual(g.tagBits, 18);
  assert.ok(L.cacheGeometry({ size: 100, block: 16, ways: 1 }).error);
});
t("cache: conflict misses in direct-mapped, fixed by 2-way", () => {
  const seq = [0, 64, 0, 64];
  let r = L.simulateCache({ size: 64, block: 16, ways: 1, policy: "LRU" }, seq);
  assert.strictEqual(r.hits, 0); assert.strictEqual(r.steps[1].index, 0);
  r = L.simulateCache({ size: 64, block: 16, ways: 2, policy: "LRU" }, seq);
  assert.strictEqual(r.hits, 2);
});
t("cache: LRU vs FIFO differ", () => {
  const A = 0, B = 16, C = 32; const seq = [A, B, A, C, B];
  assert.strictEqual(L.simulateCache({ size: 32, block: 16, ways: 2, policy: "LRU" }, seq).hits, 1);
  assert.strictEqual(L.simulateCache({ size: 32, block: 16, ways: 2, policy: "FIFO" }, seq).hits, 2);
});
t("cache: spatial locality", () => {
  const seq = []; for (let a = 0; a < 64; a += 4) seq.push(a); // 16 word reads, 16-byte blocks
  const r = L.simulateCache({ size: 256, block: 16, ways: 1, policy: "LRU" }, seq);
  assert.strictEqual(r.misses, 4); assert.strictEqual(r.hitRate, 0.75);
});
t("cache: fully associative capacity, LRU thrash", () => {
  const seq = [0, 16, 32, 48, 64, 0, 16, 32, 48, 64]; // 5 blocks cycling through 4 lines
  assert.strictEqual(L.simulateCache({ size: 64, block: 16, ways: "full", policy: "LRU" }, seq).hits, 0);
});
const run = (src, fwd) => L.simulatePipeline(L.parseProgram(src).prog, fwd);
t("pipeline: no hazards", () => {
  const r = run("add x1, x2, x3\nsub x4, x5, x6\nand x7, x8, x9", true);
  assert.strictEqual(r.totalStalls, 0); assert.strictEqual(r.cycles, 7);
});
t("pipeline: ALU-ALU dependence", () => {
  const src = "add x1, x2, x3\nsub x4, x1, x5";
  assert.strictEqual(run(src, true).totalStalls, 0);
  assert.strictEqual(run(src, false).totalStalls, 2);
});
t("pipeline: load-use", () => {
  const src = "lw x1, 0(x2)\nadd x3, x1, x4";
  assert.strictEqual(run(src, true).totalStalls, 1);
  assert.strictEqual(run(src, false).totalStalls, 2);
  assert.strictEqual(run(src, true).cycles, 2 + 4 + 1);
});
t("pipeline: distance matters without forwarding", () => {
  assert.strictEqual(run("add x1, x2, x3\nnop\nsub x4, x1, x5", false).totalStalls, 1);
  assert.strictEqual(run("add x1, x2, x3\nnop\nnop\nsub x4, x1, x5", false).totalStalls, 0);
});
t("pipeline: x0 never causes a hazard, stalls push later instructions", () => {
  assert.strictEqual(run("add x0, x2, x3\nsub x4, x0, x5", false).totalStalls, 0);
  const r = run("lw x1, 0(x2)\nadd x3, x1, x4\nsub x5, x6, x7", true);
  assert.strictEqual(r.rows[2].fetchHold, 1); assert.strictEqual(r.rows[2].EX, r.rows[1].EX + 1);
  assert.strictEqual(r.cycles, 3 + 4 + r.totalStalls);
});
t("pipeline: parse errors", () => {
  assert.ok(L.parseProgram("jump x1").error); assert.ok(L.parseProgram("add x1, x2").error);
});
t("branch predictors on a loop pattern", () => {
  const o = L.parseOutcomes("TTTN TTTN TTTN").list;
  const one = L.predict(o, 1, 0); assert.strictEqual(one.correct, 6);
  const two = L.predict(o, 2, 1); assert.strictEqual(two.correct, 8);
  assert.strictEqual(L.predict(["T", "T", "T"], 2, 3).correct, 3);
  assert.ok(L.parseOutcomes("TXN").error);
});
t("CMOS inverter is symmetric when kn = kp and Vtn = |Vtp|", () => {
  const p = { vdd: 1.2, vtn: 0.4, vtp: 0.4, kn: 1, kp: 1, lambda: 0.05 };
  assert.ok(Math.abs(L.switchingThreshold(p) - 0.6) < 1e-3);
  assert.ok(L.inverterVout(0, p) > 1.19); assert.ok(L.inverterVout(1.2, p) < 0.01);
  const weakP = Object.assign({}, p, { kp: 0.4 });
  assert.ok(L.switchingThreshold(weakP) < 0.6);
  // saturation current = k/2 (Vgs - Vt)^2 (1 + lambda Vds)
  assert.ok(Math.abs(L.nmosId(1.0, 1.0, { vt: 0.4, k: 2, lambda: 0 }) - 0.36) < 1e-12);
});
console.log(`\n${n} test groups passed`);
