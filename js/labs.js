/* NishantVerse Labs: page wiring. Logic lives in labs-core.js. */
(function () {
  "use strict";
  const L = window.LabsCore;
  if (!L) return;
  const $ = (sel, root) => (root || document).querySelector(sel);
  const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  const pct = (x) => (100 * x).toFixed(1).replace(/\.0$/, "") + "%";
  const hex = (n, w) => "0x" + n.toString(16).toUpperCase().padStart(w || 4, "0");

  /* ---------- logic gates ---------- */
  const gl = $("#lab-gates");
  if (gl) {
    const pick = $("[data-g-pick]", gl), insBox = $("[data-g-ins]", gl), outsBox = $("[data-g-outs]", gl), table = $("[data-g-table]", gl), eq = $("[data-g-eq]", gl);
    const EQ = { AND: "Y = A · B", OR: "Y = A + B", NOT: "Y = A'", NAND: "Y = (A · B)'", NOR: "Y = (A + B)'", XOR: "Y = A ⊕ B", XNOR: "Y = (A ⊕ B)'",
      "Half adder": "Sum = A ⊕ B, Carry = A · B", "Full adder": "Sum = A ⊕ B ⊕ Cin, Cout = A·B + Cin·(A ⊕ B)", "2:1 MUX": "Y = S'·I0 + S·I1" };
    let name = "AND", vals = [0, 0, 0];
    Object.keys(L.CIRCUITS).forEach((k) => {
      const b = document.createElement("button");
      b.type = "button"; b.className = "chip-btn"; b.textContent = k; b.dataset.name = k;
      pick.appendChild(b);
    });
    const draw = () => {
      const c = L.CIRCUITS[name];
      pick.querySelectorAll("button").forEach((b) => b.setAttribute("aria-pressed", b.dataset.name === name ? "true" : "false"));
      insBox.innerHTML = c.ins.map((n, i) => `<button type="button" class="bit-btn" data-i="${i}" aria-pressed="${vals[i] ? "true" : "false"}"><small>${esc(n)}</small>${vals[i]}</button>`).join("");
      const cur = vals.slice(0, c.ins.length), outs = c.f(...cur);
      outsBox.innerHTML = c.outs.map((n, i) => `<span class="led ${outs[i] ? "on" : ""}"><small>${esc(n)}</small>${outs[i]}</span>`).join("");
      eq.textContent = EQ[name] || "";
      const rows = L.truthTable(name);
      table.innerHTML = `<thead><tr>${c.ins.map((n) => `<th>${esc(n)}</th>`).join("")}${c.outs.map((n) => `<th class="out">${esc(n)}</th>`).join("")}</tr></thead><tbody>` +
        rows.map((r) => `<tr class="${r.ins.join("") === cur.join("") ? "is-current" : ""}">${r.ins.map((v) => `<td>${v}</td>`).join("")}${r.outs.map((v) => `<td class="out">${v}</td>`).join("")}</tr>`).join("") + "</tbody>";
    };
    pick.addEventListener("click", (e) => { const b = e.target.closest("button"); if (b) { name = b.dataset.name; draw(); } });
    insBox.addEventListener("click", (e) => { const b = e.target.closest("button"); if (b) { vals[+b.dataset.i] ^= 1; draw(); } });
    draw();
  }

  /* ---------- number converter ---------- */
  const bl = $("#lab-bits");
  if (bl) {
    const inp = $("[data-b-in]", bl), width = $("[data-b-width]", bl), out = $("[data-b-out]", bl);
    const fin = $("[data-f-in]", bl), fout = $("[data-f-out]", bl);
    const group = (s) => s.replace(/(.{4})(?=.)/g, "$1 ");
    const runInt = () => {
      const w = +width.value, r = L.convert(inp.value, w);
      if (!r) { out.innerHTML = `<p class="muted">Type a number like 42, -5, 0x2A or 0b101010.</p>`; return; }
      if (r.error) { out.innerHTML = `<p class="lab-error">${esc(r.error)}</p>`; return; }
      const rows = [["Unsigned decimal", r.unsigned], ["Signed (two's complement)", r.signed], ["Binary", group(r.bin)], ["Hex", "0x" + r.hex],
        ["One's complement (bits flipped)", group(r.ones)], ["Gray code of this value", group(r.gray)], ["If these bits were Gray code, binary value =", r.grayDecoded]];
      out.innerHTML = `<table class="lab-kv">${rows.map(([k, v]) => `<tr><th>${esc(k)}</th><td><code>${esc(v)}</code></td></tr>`).join("")}</table>`;
    };
    const runFloat = () => {
      const x = Number(fin.value.trim());
      if (fin.value.trim() === "" || (Number.isNaN(x) && fin.value.trim().toLowerCase() !== "nan")) { fout.innerHTML = `<p class="muted">Type a decimal number such as 0.1, -2.5 or 1e-40.</p>`; return; }
      const f = L.float32(x);
      const b = f.bin;
      let meaning;
      if (f.kind === "normal") meaning = `(−1)<sup>${f.sign}</sup> × ${f.mantissa.toPrecision(9)} × 2<sup>${f.unbiased}</sup>`;
      else if (f.kind === "subnormal") meaning = `(−1)<sup>${f.sign}</sup> × ${f.mantissa.toPrecision(9)} × 2<sup>−126</sup> (subnormal: no hidden 1)`;
      else meaning = f.kind === "zero" ? (f.sign ? "−0" : "+0") : f.kind === "NaN" ? "NaN (not a number)" : (f.sign ? "−∞" : "+∞");
      fout.innerHTML = `<p class="float-bits"><span class="fs" title="sign">${b[0]}</span><span class="fe" title="exponent">${b.slice(1, 9)}</span><span class="ff" title="fraction">${b.slice(9)}</span></p>
        <table class="lab-kv"><tr><th>Hex</th><td><code>0x${f.hex}</code></td></tr>
        <tr><th>Sign</th><td>${f.sign} (${f.sign ? "negative" : "positive"})</td></tr>
        <tr><th>Exponent field</th><td>${f.exp} ${f.kind === "normal" ? `→ ${f.exp} − 127 = ${f.unbiased}` : `(${f.kind})`}</td></tr>
        <tr><th>Fraction field</th><td>${f.frac} of 8,388,608</td></tr>
        <tr><th>Meaning</th><td>${meaning}</td></tr>
        <tr><th>Value actually stored</th><td><code>${esc(String(f.stored))}</code>${f.error ? ` (rounding error ${esc(f.error.toExponential(2))})` : ""}</td></tr></table>`;
    };
    [inp, width].forEach((el) => el.addEventListener("input", runInt));
    fin.addEventListener("input", runFloat);
    runInt(); runFloat();
  }

  /* ---------- cache simulator ---------- */
  const cl = $("#lab-cache");
  if (cl) {
    const f = (k) => $(`[data-c-${k}]`, cl);
    const PRESETS = {
      walk: { size: 256, block: 16, ways: "1", policy: "LRU", addrs: "0 4 8 12 16 20 24 28 32 36 40 44 48 52 56 60" },
      conflict: { size: 128, block: 16, ways: "1", policy: "LRU", addrs: "0x0000 0x0080 0x0000 0x0080 0x0000 0x0080" },
      conflict2: { size: 128, block: 16, ways: "2", policy: "LRU", addrs: "0x0000 0x0080 0x0000 0x0080 0x0000 0x0080" },
      lrufifo: { size: 32, block: 16, ways: "2", policy: "LRU", addrs: "0 16 0 32 16 0" },
      thrash: { size: 64, block: 16, ways: "full", policy: "LRU", addrs: "0 16 32 48 64 0 16 32 48 64" },
    };
    const run = () => {
      const cfg = { size: +f("size").value, block: +f("block").value, ways: f("ways").value === "full" ? "full" : +f("ways").value, policy: f("policy").value, addrBits: 16 };
      const out = f("out"), parsed = L.parseAddresses(f("addrs").value);
      if (parsed.error) { out.innerHTML = `<p class="lab-error">${esc(parsed.error)}</p>`; return; }
      if (!parsed.list.length) { out.innerHTML = `<p class="muted">Enter some addresses first.</p>`; return; }
      if (parsed.list.length > 64) { out.innerHTML = `<p class="lab-error">Please use 64 addresses or fewer.</p>`; return; }
      const r = L.simulateCache(cfg, parsed.list);
      if (r.error) { out.innerHTML = `<p class="lab-error">${esc(r.error)}</p>`; return; }
      const g = r.geometry;
      const split = (a) => {
        const b = a.toString(2).padStart(g.addrBits, "0");
        return `<span class="a-tag">${b.slice(0, g.tagBits)}</span><span class="a-idx">${b.slice(g.tagBits, g.tagBits + g.indexBits)}</span><span class="a-off">${b.slice(g.tagBits + g.indexBits)}</span>`;
      };
      const steps = r.steps.map((s, i) => `<tr class="${s.hit ? "hit" : "miss"}"><td>${i + 1}</td><td><code>${hex(s.addr)}</code></td><td><code class="addr-split">${split(s.addr)}</code></td><td>${s.index}</td><td>${hex(s.tag, 1)}</td><td>${s.hit ? "Hit" : "Miss"}</td><td>${s.evicted === null ? "" : "tag " + hex(s.evicted, 1)}</td></tr>`).join("");
      const contents = r.contents.map((set, i) => `<tr><th>Set ${i}</th>${Array.from({ length: g.ways }, (_, w) => `<td>${set[w] === undefined ? "<span class=\"muted\">empty</span>" : "tag " + hex(set[w], 1)}</td>`).join("")}</tr>`).join("");
      out.innerHTML = `<p class="lab-stats"><span><b>${g.sets}</b> set${g.sets > 1 ? "s" : ""} × <b>${g.ways}</b> way${g.ways > 1 ? "s" : ""}</span><span>16-bit address = <b class="a-tag">${g.tagBits} tag</b> + <b class="a-idx">${g.indexBits} index</b> + <b class="a-off">${g.offsetBits} offset</b></span><span>Hits <b>${r.hits}</b> / ${r.steps.length}</span><span>Hit rate <b>${pct(r.hitRate)}</b></span></p>
        <div class="table-wrap"><table class="lab-table"><thead><tr><th>#</th><th>Address</th><th>Tag | Index | Offset</th><th>Set</th><th>Tag</th><th>Result</th><th>Evicted</th></tr></thead><tbody>${steps}</tbody></table></div>
        <h4>Final cache contents</h4><p class="muted small">Ways are listed oldest first.</p>
        <div class="table-wrap"><table class="lab-table"><tbody>${g.sets > 32 ? `<tr><td>${g.sets} sets is too many to list; try a smaller cache.</td></tr>` : contents}</tbody></table></div>`;
    };
    f("preset").addEventListener("change", () => {
      const p = PRESETS[f("preset").value];
      if (!p) return;
      f("size").value = p.size; f("block").value = p.block; f("ways").value = p.ways; f("policy").value = p.policy; f("addrs").value = p.addrs;
      run();
    });
    f("run").addEventListener("click", run);
    ["size", "block", "ways", "policy"].forEach((k) => f(k).addEventListener("change", run));
    run();
  }

  /* ---------- pipeline ---------- */
  const pl = $("#lab-pipe");
  if (pl) {
    const prog = $("[data-p-prog]", pl), fwd = $("[data-p-fwd]", pl), out = $("[data-p-out]", pl), preset = $("[data-p-preset]", pl);
    const PRESETS = {
      loaduse: "lw x1, 0(x2)\nadd x3, x1, x4\nsub x5, x3, x6\nsw x5, 8(x2)",
      chain: "add x1, x2, x3\nsub x4, x1, x5\nand x6, x4, x7\nor x8, x6, x1",
      independent: "add x1, x2, x3\nsub x4, x5, x6\nand x7, x8, x9\nor x10, x11, x12",
      reorder: "lw x1, 0(x10)\nlw x2, 4(x10)\nadd x3, x1, x2\nsw x3, 8(x10)",
      reordered: "lw x1, 0(x10)\nlw x2, 4(x10)\nlw x4, 12(x10)\nadd x3, x1, x2\nsw x3, 8(x10)\nadd x5, x4, x4",
    };
    const run = () => {
      const p = L.parseProgram(prog.value);
      if (p.error) { out.innerHTML = `<p class="lab-error">${esc(p.error)}</p>`; return; }
      const r = L.simulatePipeline(p.prog, fwd.checked);
      const cols = Array.from({ length: r.cycles }, (_, i) => i + 1);
      const body = r.grid.map((cells, i) => `<tr><th><code>${esc(p.prog[i].text)}</code></th>${cols.map((c) => { const s = cells[c]; return s ? `<td class="st st-${s === "IF*" ? "hold" : s.toLowerCase()}">${s === "IF*" ? "IF" : s === "stall" ? "–" : s}</td>` : "<td></td>"; }).join("")}</tr>`).join("");
      const notes = r.rows.map((row, i) => row.cause ? `<li><code>${esc(p.prog[i].text)}</code> waits ${row.stalls} cycle${row.stalls > 1 ? "s" : ""} for <code>x${row.cause.reg}</code> from <code>${esc(p.prog[row.cause.from].text)}</code>${row.cause.load && fwd.checked ? " (load-use: the data only exists after MEM)" : fwd.checked ? "" : " (no forwarding: it must read the register file after WB)"}.</li>` : "").join("");
      out.innerHTML = `<p class="lab-stats"><span>Total cycles <b>${r.cycles}</b></span><span>Stall cycles <b>${r.totalStalls}</b></span><span>CPI incl. fill <b>${r.cpi.toFixed(2)}</b></span><span>CPI after fill <b>${r.steadyCpi.toFixed(2)}</b></span></p>
        <div class="table-wrap"><table class="pipe-grid"><thead><tr><th>Instruction</th>${cols.map((c) => `<th>${c}</th>`).join("")}</tr></thead><tbody>${body}</tbody></table></div>
        ${notes ? `<ul class="lab-notes">${notes}</ul>` : `<p class="muted">No stalls. Every instruction finishes one cycle after the previous one.</p>`}`;
    };
    preset.addEventListener("change", () => { if (PRESETS[preset.value]) { prog.value = PRESETS[preset.value]; run(); } });
    $("[data-p-run]", pl).addEventListener("click", run);
    fwd.addEventListener("change", run);
    run();
  }

  /* ---------- branch predictor ---------- */
  const brl = $("#lab-branch");
  if (brl) {
    const inp = $("[data-br-in]", brl), init2 = $("[data-br-init]", brl), out = $("[data-br-out]", brl);
    const NAMES2 = ["strong N", "weak N", "weak T", "strong T"];
    const run = () => {
      const p = L.parseOutcomes(inp.value);
      if (p.error) { out.innerHTML = `<p class="lab-error">${esc(p.error)}</p>`; return; }
      if (p.list.length > 64) { out.innerHTML = `<p class="lab-error">Please use 64 outcomes or fewer.</p>`; return; }
      const one = L.predict(p.list, 1, +init2.value >= 2 ? 1 : 0), two = L.predict(p.list, 2, +init2.value);
      const row = (r) => r.steps.map((s) => `<td class="${s.ok ? "ok" : "bad"}">${s.guess}</td>`).join("");
      out.innerHTML = `<div class="table-wrap"><table class="bp-grid"><tbody>
        <tr><th>Actual</th>${p.list.map((o) => `<td>${o}</td>`).join("")}</tr>
        <tr><th>1-bit guess</th>${row(one)}</tr>
        <tr><th>2-bit guess</th>${row(two)}</tr>
        <tr><th>2-bit state</th>${two.steps.map((s) => `<td class="small">${s.before}</td>`).join("")}</tr></tbody></table></div>
        <p class="lab-stats"><span>1-bit accuracy <b>${pct(one.accuracy)}</b> (${one.correct}/${one.total})</span><span>2-bit accuracy <b>${pct(two.accuracy)}</b> (${two.correct}/${two.total})</span><span>Final 2-bit state: <b>${NAMES2[two.steps.length ? two.steps[two.steps.length - 1].after : +init2.value]}</b></span></p>
        <p class="muted small">2-bit states: 0 = strong N, 1 = weak N, 2 = weak T, 3 = strong T. The 1-bit predictor starts at N unless the 2-bit start is a T state.</p>`;
    };
    inp.addEventListener("input", run); init2.addEventListener("change", run);
    brl.querySelectorAll("[data-br-preset]").forEach((b) => b.addEventListener("click", () => { inp.value = b.dataset.brPreset; run(); }));
    run();
  }

  /* ---------- CMOS / MOSFET plot ---------- */
  const ml = $("#lab-cmos");
  if (ml) {
    const cv = $("canvas", ml), ctx = cv.getContext("2d"), mode = $("[data-m-mode]", ml), ratio = $("[data-m-ratio]", ml), vt = $("[data-m-vt]", ml), info = $("[data-m-info]", ml);
    const rv = $("[data-m-ratio-v]", ml), vv = $("[data-m-vt-v]", ml);
    const VDD = 1.2;
    const draw = () => {
      const W = cv.width = Math.max(300, Math.min(720, cv.clientWidth || 600)) * 2, H = cv.height = Math.round(W * 0.6);
      const pad = { l: 110, r: 30, t: 30, b: 90 };
      const X = (v, max) => pad.l + (v / max) * (W - pad.l - pad.r), Y = (v, max) => H - pad.b - (v / max) * (H - pad.t - pad.b);
      ctx.clearRect(0, 0, W, H);
      ctx.font = "22px IBM Plex Sans, sans-serif"; ctx.lineWidth = 2;
      const axes = (xl, yl, xmax, ymax, xticks, yticks) => {
        ctx.strokeStyle = "#344155"; ctx.fillStyle = "#8b9bb0";
        xticks.forEach((t) => { ctx.beginPath(); ctx.moveTo(X(t, xmax), Y(0, ymax)); ctx.lineTo(X(t, xmax), Y(ymax, ymax)); ctx.stroke(); ctx.fillText(t.toFixed(1), X(t, xmax) - 14, H - pad.b + 30); });
        yticks.forEach((t) => { ctx.beginPath(); ctx.moveTo(X(0, xmax), Y(t, ymax)); ctx.lineTo(X(xmax, xmax), Y(t, ymax)); ctx.stroke(); ctx.fillText(t.toFixed(ymax < 2 ? 1 : 0), pad.l - 60, Y(t, ymax) + 8); });
        ctx.fillStyle = "#c5d0df"; ctx.fillText(xl, W / 2 - 60, H - 24);
        ctx.save(); ctx.translate(30, H / 2 + 60); ctx.rotate(-Math.PI / 2); ctx.fillText(yl, 0, 0); ctx.restore();
      };
      const k = +ratio.value, t = +vt.value;
      rv.textContent = k.toFixed(1); vv.textContent = t.toFixed(2) + " V";
      if (mode.value === "vtc") {
        const p = { vdd: VDD, vtn: t, vtp: t, kn: 1, kp: k, lambda: 0.05 };
        axes("Vin (V)", "Vout (V)", VDD, VDD, [0, 0.3, 0.6, 0.9, 1.2], [0, 0.3, 0.6, 0.9, 1.2]);
        ctx.strokeStyle = "#5b6b82"; ctx.setLineDash([8, 8]); ctx.beginPath(); ctx.moveTo(X(0, VDD), Y(0, VDD)); ctx.lineTo(X(VDD, VDD), Y(VDD, VDD)); ctx.stroke(); ctx.setLineDash([]);
        ctx.strokeStyle = "#9dc5ff"; ctx.lineWidth = 4; ctx.beginPath();
        for (let i = 0; i <= 240; i++) { const vin = (VDD * i) / 240, vo = L.inverterVout(vin, p); i ? ctx.lineTo(X(vin, VDD), Y(vo, VDD)) : ctx.moveTo(X(vin, VDD), Y(vo, VDD)); }
        ctx.stroke();
        const vm = L.switchingThreshold(p);
        ctx.fillStyle = "#8ef0b3"; ctx.beginPath(); ctx.arc(X(vm, VDD), Y(vm, VDD), 8, 0, 7); ctx.fill();
        info.textContent = `Switching threshold VM ≈ ${vm.toFixed(3)} V (where Vout = Vin). With kp/kn = 1 and equal |Vt|, VM sits at VDD/2 = 0.6 V. A weaker pMOS pulls VM lower.`;
      } else {
        const n = { vt: t, k: 1, lambda: 0.08 }, vgsList = [0.6, 0.8, 1.0, 1.2];
        const imax = 0.5 * Math.pow(1.2 - t, 2) * (1 + 0.08 * 1.2) * 1.1;
        axes("Vds (V)", "Id (relative)", VDD, imax, [0, 0.3, 0.6, 0.9, 1.2], [0, imax / 2, imax].map((x) => +x.toFixed(2)));
        const colors = ["#5b6b82", "#8b9bb0", "#9dc5ff", "#8ef0b3"];
        vgsList.forEach((vgs, j) => {
          ctx.strokeStyle = colors[j]; ctx.lineWidth = 4; ctx.beginPath();
          for (let i = 0; i <= 200; i++) { const vds = (VDD * i) / 200, id = L.nmosId(vgs, vds, n); i ? ctx.lineTo(X(vds, VDD), Y(id, imax)) : ctx.moveTo(X(vds, VDD), Y(id, imax)); }
          ctx.stroke(); ctx.fillStyle = colors[j]; ctx.fillText(`Vgs ${vgs.toFixed(1)}`, X(VDD, VDD) - 120, Y(L.nmosId(vgs, VDD, n), imax) - 10);
        });
        const sat = vgsList.filter((v) => v > t).map((v) => (v - t).toFixed(2));
        info.textContent = `Each curve rises (linear region) and then flattens (saturation) once Vds ≥ Vgs − Vt. Saturation starts at Vds = ${sat.join(", ")} V for the curves shown. Curves with Vgs ≤ Vt stay at zero.`;
      }
      ratio.closest("label").classList.toggle("hidden", mode.value !== "vtc");
    };
    [mode, ratio, vt].forEach((el) => el.addEventListener("input", draw));
    window.addEventListener("resize", draw);
    draw();
  }
})();
