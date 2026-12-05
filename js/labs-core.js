/* NishantVerse Labs: the pure logic behind each simulator.
   No DOM code here, so the same file can be unit-tested with Node. */
(function (root) {
  "use strict";

  /* ---------- logic gates ---------- */
  const GATES = {
    AND: { n: 2, f: (a, b) => a & b },
    OR: { n: 2, f: (a, b) => a | b },
    NOT: { n: 1, f: (a) => 1 - a },
    NAND: { n: 2, f: (a, b) => 1 - (a & b) },
    NOR: { n: 2, f: (a, b) => 1 - (a | b) },
    XOR: { n: 2, f: (a, b) => a ^ b },
    XNOR: { n: 2, f: (a, b) => 1 - (a ^ b) },
  };
  // Circuits with named inputs and outputs.
  const CIRCUITS = {
    "Half adder": { ins: ["A", "B"], outs: ["Sum", "Carry"], f: (a, b) => [a ^ b, a & b] },
    "Full adder": { ins: ["A", "B", "Cin"], outs: ["Sum", "Cout"], f: (a, b, c) => [a ^ b ^ c, (a & b) | (c & (a ^ b))] },
    "2:1 MUX": { ins: ["S", "I0", "I1"], outs: ["Y"], f: (s, i0, i1) => [s ? i1 : i0] },
  };
  Object.keys(GATES).forEach((g) => {
    const d = GATES[g];
    CIRCUITS[g] = { ins: d.n === 1 ? ["A"] : ["A", "B"], outs: ["Y"], f: (...x) => [d.f(...x)] };
  });
  function truthTable(name) {
    const c = CIRCUITS[name];
    const rows = [];
    const n = c.ins.length;
    for (let v = 0; v < 1 << n; v++) {
      const bits = [];
      for (let i = n - 1; i >= 0; i--) bits.push((v >> i) & 1);
      rows.push({ ins: bits, outs: c.f(...bits) });
    }
    return rows;
  }

  /* ---------- number systems ---------- */
  function mask(width) { return width === 32 ? 0xffffffff : (1 << width) - 1; }
  // Parse "123", "-5", "0x1f", "0b1010" into an unsigned pattern of `width` bits.
  function parseInteger(text, width) {
    const t = String(text).trim().toLowerCase().replace(/_/g, "");
    if (!t) return null;
    let v;
    if (/^-?0x[0-9a-f]+$/.test(t)) v = parseInt(t.replace("0x", ""), 16) * (t[0] === "-" ? 1 : 1);
    else if (/^-?0b[01]+$/.test(t)) v = parseInt(t.replace("0b", ""), 2);
    else if (/^-?\d+$/.test(t)) v = parseInt(t, 10);
    else return null;
    if (t[0] === "-" && v > 0) v = -v;
    const min = -Math.pow(2, width - 1), max = Math.pow(2, width) - 1;
    if (v < min || v > max) return { error: `Out of range for ${width} bits (${min} to ${max}).` };
    return { bits: (v < 0 ? Math.pow(2, width) + v : v) >>> 0 };
  }
  function toBin(u, width) { return (u >>> 0).toString(2).padStart(width, "0").slice(-width); }
  function toHex(u, width) { return (u >>> 0).toString(16).toUpperCase().padStart(width / 4, "0"); }
  function signed(u, width) { return u >= Math.pow(2, width - 1) ? u - Math.pow(2, width) : u; }
  function toGray(u) { return (u ^ (u >>> 1)) >>> 0; }
  function fromGray(g) { let b = 0; for (let x = g >>> 0; x; x >>>= 1) b ^= x; return b >>> 0; }
  function convert(text, width) {
    const p = parseInteger(text, width);
    if (!p || p.error) return p;
    const u = p.bits & mask(width);
    const u2 = u >>> 0;
    return {
      unsigned: u2, signed: signed(u2, width), bin: toBin(u2, width), hex: toHex(u2, width),
      gray: toBin(toGray(u2) & mask(width), width), grayDecoded: fromGray(u2) & mask(width),
      ones: toBin(~u2 & mask(width), width),
    };
  }
  function float32(x) {
    const buf = new DataView(new ArrayBuffer(4));
    buf.setFloat32(0, x);
    const bits = buf.getUint32(0) >>> 0;
    const sign = bits >>> 31, exp = (bits >>> 23) & 0xff, frac = bits & 0x7fffff;
    let kind = "normal", value;
    if (exp === 0xff) kind = frac ? "NaN" : "infinity";
    else if (exp === 0) kind = frac ? "subnormal" : "zero";
    value = buf.getFloat32(0);
    return {
      bits, hex: toHex(bits, 32), bin: toBin(bits, 32), sign, exp, frac, kind, stored: value,
      unbiased: kind === "subnormal" ? -126 : exp - 127,
      mantissa: kind === "normal" ? 1 + frac / 8388608 : frac / 8388608,
      error: Number.isFinite(x) ? value - x : 0,
    };
  }

  /* ---------- cache ---------- */
  function log2i(n) { const l = Math.log2(n); return Number.isInteger(l) ? l : null; }
  function cacheGeometry(cfg) {
    const blocks = cfg.size / cfg.block;
    const ways = cfg.ways === "full" ? blocks : cfg.ways;
    const sets = blocks / ways;
    const off = log2i(cfg.block), idx = log2i(sets);
    if (off === null || idx === null || !Number.isInteger(sets) || sets < 1) return { error: "Size, block size and ways must be powers of two, with size ≥ block × ways." };
    const addrBits = cfg.addrBits || 16;
    return { blocks, ways, sets, offsetBits: off, indexBits: idx, tagBits: addrBits - off - idx, addrBits };
  }
  function parseAddresses(text) {
    const out = [];
    for (const tok of String(text).split(/[\s,;]+/).filter(Boolean)) {
      const t = tok.toLowerCase();
      const v = t.startsWith("0x") ? parseInt(t.slice(2), 16) : /^\d+$/.test(t) ? parseInt(t, 10) : NaN;
      if (!Number.isFinite(v) || v < 0) return { error: `I could not read "${tok}". Use decimal (64) or hex (0x40).` };
      out.push(v);
    }
    return { list: out };
  }
  function simulateCache(cfg, addresses) {
    const g = cacheGeometry(cfg);
    if (g.error) return g;
    const sets = Array.from({ length: g.sets }, () => []); // each: [{tag, last, inserted}]
    const steps = [];
    let hits = 0, t = 0;
    for (const a of addresses) {
      t++;
      if (a >= Math.pow(2, g.addrBits)) return { error: `Address ${a} does not fit in ${g.addrBits} bits.` };
      const offset = a & (cfg.block - 1);
      const block = Math.floor(a / cfg.block);
      const index = block % g.sets;
      const tag = Math.floor(block / g.sets);
      const set = sets[index];
      const line = set.find((l) => l.tag === tag);
      let hit = false, evicted = null;
      if (line) { hit = true; hits++; line.last = t; }
      else {
        if (set.length >= g.ways) {
          const key = cfg.policy === "FIFO" ? "inserted" : "last";
          let victim = 0;
          set.forEach((l, i) => { if (l[key] < set[victim][key]) victim = i; });
          evicted = set[victim].tag;
          set.splice(victim, 1);
        }
        set.push({ tag, last: t, inserted: t });
      }
      steps.push({ addr: a, tag, index, offset, hit, evicted });
    }
    const contents = sets.map((s) => s.slice().sort((x, y) => x.inserted - y.inserted).map((l) => l.tag));
    return { geometry: g, steps, hits, misses: addresses.length - hits, hitRate: addresses.length ? hits / addresses.length : 0, contents };
  }

  /* ---------- 5-stage pipeline ---------- */
  const ALU_OPS = ["add", "sub", "and", "or", "xor", "slt", "sll", "srl", "mul"];
  function parseProgram(text) {
    const prog = [];
    const lines = String(text).split("\n");
    for (let ln = 0; ln < lines.length; ln++) {
      const raw = lines[ln].replace(/#.*$/, "").trim();
      if (!raw) continue;
      const m = raw.toLowerCase().match(/^([a-z]+)\s*(.*)$/);
      const op = m[1], args = m[2].split(/\s*,\s*/).filter(Boolean);
      const reg = (s) => { const r = /^x([0-9]|[12][0-9]|3[01])$/.exec(s || ""); return r ? parseInt(r[1], 10) : null; };
      const mem = (s) => { const r = /^-?\d+\((x\d+)\)$/.exec(s || ""); return r ? reg(r[1]) : null; };
      let ins = null;
      if (op === "nop" && args.length === 0) ins = { dst: null, src: [] };
      else if (ALU_OPS.includes(op) && args.length === 3 && [0, 1, 2].every((i) => reg(args[i]) !== null)) ins = { dst: reg(args[0]), src: [reg(args[1]), reg(args[2])] };
      else if (op === "addi" && args.length === 3 && reg(args[0]) !== null && reg(args[1]) !== null && /^-?\d+$/.test(args[2])) ins = { dst: reg(args[0]), src: [reg(args[1])] };
      else if (op === "lw" && args.length === 2 && reg(args[0]) !== null && mem(args[1]) !== null) ins = { dst: reg(args[0]), src: [mem(args[1])], load: true };
      else if (op === "sw" && args.length === 2 && reg(args[0]) !== null && mem(args[1]) !== null) ins = { dst: null, src: [reg(args[0]), mem(args[1])] };
      if (!ins) return { error: `Line ${ln + 1}: I don't understand "${raw}". Use add/sub/and/or/xor/addi/lw/sw/nop, e.g. add x1, x2, x3 or lw x1, 0(x2).` };
      if (ins.dst === 0) ins.dst = null; // writes to x0 are discarded
      ins.text = raw; ins.op = op;
      prog.push(ins);
    }
    if (!prog.length) return { error: "Enter at least one instruction." };
    if (prog.length > 12) return { error: "Please keep it to 12 instructions or fewer." };
    return { prog };
  }
  /* Classic in-order 5-stage pipeline. Register file writes in the first half of a
     cycle and reads in the second half, so WB and ID can share a cycle.
     Without forwarding: a consumer reads in ID, which must be no earlier than the producer's WB.
     With forwarding: ALU results reach EX the next cycle; load data only after MEM (load-use stall). */
  function simulatePipeline(prog, forwarding) {
    const rows = [];
    for (let i = 0; i < prog.length; i++) {
      const ins = prog[i], prev = rows[i - 1];
      const IF = prev ? prev.ID : 1;
      const ID = prev ? Math.max(IF + 1, prev.EX) : 2;
      let need = ID + 1, cause = null;
      for (const r of ins.src) {
        if (r === 0) continue;
        for (let j = i - 1; j >= 0; j--) {
          if (prog[j].dst !== r) continue;
          const p = rows[j];
          const req = forwarding ? (prog[j].load ? p.MEM + 1 : p.EX + 1) : p.WB + 1;
          if (req > need) { need = req; cause = { reg: r, from: j, load: !!prog[j].load }; }
          break; // only the latest writer matters
        }
      }
      const EX = Math.max(ID + 1, prev ? prev.EX + 1 : 0, need);
      const stalls = EX - (ID + 1);
      rows.push({ IF, ID, EX, MEM: EX + 1, WB: EX + 2, stalls, cause: stalls > 0 ? cause : null, fetchHold: ID - (IF + 1) });
    }
    const totalStalls = rows.reduce((s, r) => s + r.stalls, 0);
    const cycles = rows[rows.length - 1].WB;
    // grid[i][c] = stage label for instruction i in cycle c (1-based)
    const grid = rows.map((r) => {
      const cells = {};
      for (let c = r.IF; c < r.ID; c++) cells[c] = c === r.IF ? "IF" : "IF*";
      for (let c = r.ID; c < r.EX; c++) cells[c] = c === r.ID ? "ID" : "stall";
      cells[r.EX] = "EX"; cells[r.MEM] = "MEM"; cells[r.WB] = "WB";
      return cells;
    });
    return { rows, grid, cycles, totalStalls, cpi: cycles / prog.length, steadyCpi: (prog.length + totalStalls) / prog.length };
  }

  /* ---------- branch predictors ---------- */
  function parseOutcomes(text) {
    const s = String(text).toUpperCase().replace(/[\s,]/g, "");
    if (!s || /[^TN]/.test(s)) return { error: "Use only T (taken) and N (not taken), for example TTTN TTTN." };
    return { list: s.split("") };
  }
  function predict(outcomes, kind, init) {
    // 1-bit: state 0 = N, 1 = T. 2-bit: 0 strong N, 1 weak N, 2 weak T, 3 strong T.
    let state = init;
    const steps = [];
    let correct = 0;
    for (const o of outcomes) {
      const taken = o === "T";
      const guess = kind === 1 ? state === 1 : state >= 2;
      const ok = guess === taken;
      if (ok) correct++;
      const before = state;
      if (kind === 1) state = taken ? 1 : 0;
      else state = taken ? Math.min(3, state + 1) : Math.max(0, state - 1);
      steps.push({ outcome: o, guess: guess ? "T" : "N", ok, before, after: state });
    }
    return { steps, correct, total: outcomes.length, accuracy: outcomes.length ? correct / outcomes.length : 0 };
  }

  /* ---------- MOSFET and CMOS inverter (long-channel square law) ---------- */
  function nmosId(vgs, vds, p) {
    const vov = vgs - p.vt;
    if (vov <= 0 || vds <= 0) return 0;
    const clm = 1 + p.lambda * vds;
    return vds < vov ? p.k * (vov * vds - vds * vds / 2) * clm : 0.5 * p.k * vov * vov * clm;
  }
  function inverterVout(vin, p) {
    // Solve Idn(vin, vout) = Idp(VDD - vin, VDD - vout) for vout by bisection.
    const n = { vt: p.vtn, k: p.kn, lambda: p.lambda }, q = { vt: p.vtp, k: p.kp, lambda: p.lambda };
    const f = (vo) => nmosId(vin, vo, n) - nmosId(p.vdd - vin, p.vdd - vo, q);
    let lo = 0, hi = p.vdd;
    for (let i = 0; i < 60; i++) {
      const mid = (lo + hi) / 2;
      if (f(mid) > 0) hi = mid; else lo = mid;
    }
    return (lo + hi) / 2;
  }
  function switchingThreshold(p) {
    let lo = 0, hi = p.vdd;
    for (let i = 0; i < 60; i++) {
      const mid = (lo + hi) / 2;
      if (inverterVout(mid, p) > mid) lo = mid; else hi = mid;
    }
    return (lo + hi) / 2;
  }

  const api = { GATES, CIRCUITS, truthTable, parseInteger, convert, toGray, fromGray, float32, cacheGeometry, parseAddresses, simulateCache,
    parseProgram, simulatePipeline, parseOutcomes, predict, nmosId, inverterVout, switchingThreshold };
  if (typeof module !== "undefined" && module.exports) module.exports = api;
  else root.LabsCore = api;
})(typeof window !== "undefined" ? window : this);
