"""Hand-drawn SVG diagrams for NishantVerse lessons (original work)."""

def _svg(label, w, h, inner):
    return (f'<svg class="diagram" viewBox="0 0 {w} {h}" role="img" aria-label="{label}" xmlns="http://www.w3.org/2000/svg">'
            f'<title>{label}</title>'
            f'<defs><marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="#9dc5ff"/></marker></defs>'
            f'{inner}</svg>')


def boxes_flow(label, steps, cols=4, bw=170, bh=58, gx=34, gy=40, notes=None):
    rows = (len(steps) + cols - 1) // cols
    w = cols * bw + (cols - 1) * gx + 40
    h = rows * bh + (rows - 1) * gy + 40
    inner = []
    pos = []
    for i, (title, sub) in enumerate(steps):
        r, c = divmod(i, cols)
        if r % 2 == 1:
            c = cols - 1 - c  # snake layout
        x = 20 + c * (bw + gx); y = 20 + r * (bh + gy)
        pos.append((x, y))
        cls = "a" if i in (0, len(steps) - 1) else "b"
        inner.append(f'<rect class="{cls}" x="{x}" y="{y}" width="{bw}" height="{bh}" rx="10"/>')
        inner.append(f'<text class="h" x="{x+bw/2}" y="{y+24}" text-anchor="middle">{title}</text>')
        inner.append(f'<text class="s" x="{x+bw/2}" y="{y+43}" text-anchor="middle">{sub}</text>')
    for i in range(len(pos) - 1):
        (x1, y1), (x2, y2) = pos[i], pos[i + 1]
        if y1 == y2:
            if x2 > x1:
                inner.append(f'<path class="l" d="M{x1+bw} {y1+bh/2} L{x2-3} {y2+bh/2}" marker-end="url(#ar)"/>')
            else:
                inner.append(f'<path class="l" d="M{x1} {y1+bh/2} L{x2+bw+3} {y2+bh/2}" marker-end="url(#ar)"/>')
        else:
            inner.append(f'<path class="l" d="M{x1+bw/2} {y1+bh} L{x2+bw/2} {y2-3}" marker-end="url(#ar)"/>')
    return _svg(label, w, h, "".join(inner))


DIAGRAMS = {}

DIAGRAMS["asic-flow"] = boxes_flow("ASIC design flow from specification to tapeout", [
    ("Specification", "what the chip must do"), ("Architecture", "blocks, buses, budgets"),
    ("RTL design", "Verilog / SystemVerilog"), ("Verification", "simulation, UVM, formal"),
    ("Logic synthesis", "RTL → gate netlist"), ("DFT insertion", "scan chains, BIST"),
    ("STA", "timing at all corners"), ("Floorplan", "die size, macros, power"),
    ("Place & CTS", "cells + clock tree"), ("Routing", "metal wires"),
    ("Signoff", "DRC, LVS, IR, EM, STA"), ("Tapeout", "GDSII to the fab")])

DIAGRAMS["fab-loop"] = boxes_flow("The repeating front-end fab loop", [
    ("Clean", "remove particles"), ("Deposit / grow", "oxide, nitride, metal"),
    ("Coat resist", "light-sensitive film"), ("Expose", "DUV or EUV scanner"),
    ("Develop", "pattern appears"), ("Etch", "copy pattern down"),
    ("Strip & implant", "remove resist, dope"), ("Inspect & measure", "metrology, then repeat")], cols=4)

DIAGRAMS["validation-flow"] = boxes_flow("Post-silicon bring-up and validation flow", [
    ("First silicon", "parts return from fab"), ("Power-on", "smoke test, currents"),
    ("Basic bring-up", "clocks, reset, JTAG"), ("Functional tests", "boot, run patterns"),
    ("Electrical validation", "margins, shmoo, corners"), ("Debug", "find root cause"),
    ("Fix / ECO / respin", "metal fix or new mask"), ("Qualification", "ready for production")])

DIAGRAMS["ml-pipeline"] = boxes_flow("A typical machine learning workflow", [
    ("Problem", "what to predict"), ("Data", "collect, clean, label"), ("Features", "turn data into numbers"),
    ("Train", "fit model parameters"), ("Evaluate", "test set, metrics"), ("Deploy", "API, app, device"),
    ("Monitor", "drift, errors"), ("Retrain", "loop back with new data")])

DIAGRAMS["verif-tb"] = _svg("UVM style testbench structure", 760, 300, "".join([
    '<rect class="b" x="20" y="20" width="720" height="260" rx="14"/>',
    '<text class="h" x="40" y="45">Test (which scenario to run)</text>',
    '<rect class="b" x="40" y="60" width="680" height="200" rx="12"/>',
    '<text class="h" x="60" y="85">Environment</text>',
    '<rect class="a" x="60" y="100" width="300" height="140" rx="10"/><text class="h" x="80" y="122">Agent</text>',
    '<rect class="b" x="75" y="135" width="90" height="40" rx="8"/><text class="t" x="120" y="160" text-anchor="middle">Sequencer</text>',
    '<rect class="b" x="175" y="135" width="80" height="40" rx="8"/><text class="t" x="215" y="160" text-anchor="middle">Driver</text>',
    '<rect class="b" x="265" y="135" width="85" height="40" rx="8"/><text class="t" x="307" y="160" text-anchor="middle">Monitor</text>',
    '<text class="s" x="80" y="200">stimulus goes in, observed traffic comes out</text>',
    '<rect class="w" x="400" y="110" width="140" height="56" rx="10"/><text class="h" x="470" y="143" text-anchor="middle">DUT</text>',
    '<rect class="b" x="570" y="100" width="130" height="56" rx="10"/><text class="t" x="635" y="133" text-anchor="middle">Scoreboard</text>',
    '<rect class="b" x="570" y="176" width="130" height="56" rx="10"/><text class="t" x="635" y="209" text-anchor="middle">Coverage</text>',
    '<path class="l" d="M255 155 L398 140" marker-end="url(#ar)"/>',
    '<path class="l" d="M400 155 L352 160" marker-end="url(#ar)"/>',
    '<path class="l" d="M350 170 Q 470 230 568 205" marker-end="url(#ar)"/>',
    '<path class="l" d="M350 165 Q 460 100 568 128" marker-end="url(#ar)"/>']))

DIAGRAMS["mosfet"] = _svg("Simple cross-section of an n-channel MOSFET", 640, 320, "".join([
    '<rect x="40" y="150" width="560" height="140" fill="#1d2a40" stroke="#344155"/>',
    '<text class="s" x="320" y="280" text-anchor="middle">p-type silicon substrate (body)</text>',
    '<path d="M80 150 h140 v50 q-70 25 -140 0z" fill="#3a2f12" stroke="#f0d48e"/>',
    '<path d="M420 150 h140 v50 q-70 25 -140 0z" fill="#3a2f12" stroke="#f0d48e"/>',
    '<text class="t" x="150" y="180" text-anchor="middle">n+ source</text><text class="t" x="490" y="180" text-anchor="middle">n+ drain</text>',
    '<rect x="230" y="138" width="180" height="12" fill="#2b4a6b" stroke="#9dc5ff"/>',
    '<text class="s" x="320" y="132" text-anchor="middle">thin gate oxide (insulator)</text>',
    '<rect x="230" y="70" width="180" height="50" rx="4" fill="#13283f" stroke="#8ef0b3"/>',
    '<text class="h" x="320" y="100" text-anchor="middle">Gate</text>',
    '<path d="M222 160 L418 160" stroke="#8ef0b3" stroke-width="3" stroke-dasharray="6 4"/>',
    '<text class="s" x="320" y="176" text-anchor="middle">channel forms here when gate voltage is high</text>',
    '<path class="l" d="M150 150 V60"/><text class="t" x="150" y="52" text-anchor="middle">Source (S)</text>',
    '<path class="l" d="M490 150 V60"/><text class="t" x="490" y="52" text-anchor="middle">Drain (D)</text>',
    '<path class="l" d="M320 70 V30"/><text class="t" x="320" y="24" text-anchor="middle">Gate (G)</text>']))

DIAGRAMS["transistor-evolution"] = _svg("Planar, FinFET, nanosheet and CFET transistor shapes", 760, 250, "".join([
    # planar
    '<rect x="20" y="150" width="160" height="60" fill="#1d2a40" stroke="#344155"/>',
    '<rect x="70" y="130" width="60" height="20" fill="#13283f" stroke="#8ef0b3"/>',
    '<rect x="40" y="145" width="120" height="6" fill="#f0d48e"/>',
    '<text class="h" x="100" y="235" text-anchor="middle">Planar</text><text class="s" x="100" y="110" text-anchor="middle">gate on 1 side</text>',
    # finfet
    '<rect x="210" y="170" width="160" height="40" fill="#1d2a40" stroke="#344155"/>',
    '<rect x="282" y="110" width="16" height="60" fill="#f0d48e"/>',
    '<path d="M265 175 V100 H315 V175" fill="none" stroke="#8ef0b3" stroke-width="8"/>',
    '<text class="h" x="290" y="235" text-anchor="middle">FinFET</text><text class="s" x="290" y="85" text-anchor="middle">gate on 3 sides</text>',
    # nanosheet
    '<rect x="400" y="190" width="160" height="20" fill="#1d2a40" stroke="#344155"/>',
    '<rect x="420" y="95" width="120" height="90" rx="6" fill="#13283f" stroke="#8ef0b3" stroke-width="2"/>',
    '<rect x="435" y="110" width="90" height="10" fill="#f0d48e"/><rect x="435" y="135" width="90" height="10" fill="#f0d48e"/><rect x="435" y="160" width="90" height="10" fill="#f0d48e"/>',
    '<text class="h" x="480" y="235" text-anchor="middle">GAA nanosheet</text><text class="s" x="480" y="80" text-anchor="middle">gate all around</text>',
    # cfet
    '<rect x="590" y="190" width="150" height="20" fill="#1d2a40" stroke="#344155"/>',
    '<rect x="605" y="60" width="120" height="125" rx="6" fill="#13283f" stroke="#8ef0b3" stroke-width="2"/>',
    '<rect x="620" y="75" width="90" height="9" fill="#c9a6ff"/><rect x="620" y="95" width="90" height="9" fill="#c9a6ff"/>',
    '<rect x="620" y="140" width="90" height="9" fill="#f0d48e"/><rect x="620" y="160" width="90" height="9" fill="#f0d48e"/>',
    '<text class="s" x="665" y="127" text-anchor="middle">pFET over nFET</text>',
    '<text class="h" x="665" y="235" text-anchor="middle">CFET (future)</text><text class="s" x="665" y="48" text-anchor="middle">stacked devices</text>',
    '<text class="s" x="20" y="20">yellow = channel · green = gate</text>']))

DIAGRAMS["litho-steps"] = _svg("Photolithography: coat, expose, develop, etch", 760, 230, "".join(
    [f'<g transform="translate({20+i*185},30)">'
     f'<rect x="0" y="110" width="160" height="40" fill="#1d2a40" stroke="#344155"/>'
     f'<rect x="0" y="100" width="160" height="10" fill="#2b4a6b" stroke="#9dc5ff"/>'
     + (('<rect x="0" y="86" width="160" height="14" fill="#5a3f74" stroke="#c9a6ff"/>') if i in (0, 1) else '')
     + ('<rect x="0" y="86" width="50" height="14" fill="#5a3f74"/><rect x="110" y="86" width="50" height="14" fill="#5a3f74"/>' if i == 2 else '')
     + ('<rect x="0" y="100" width="50" height="10" fill="#2b4a6b" stroke="#9dc5ff"/><rect x="110" y="100" width="50" height="10" fill="#2b4a6b" stroke="#9dc5ff"/><rect x="50" y="100" width="60" height="10" fill="#1d2a40"/>' if i == 3 else '')
     + ('<rect x="10" y="20" width="40" height="8" fill="#dce7f5"/><rect x="110" y="20" width="40" height="8" fill="#dce7f5"/><path d="M60 28 L60 84 M80 28 L80 84 M100 28 L100 84" stroke="#9dc5ff" stroke-dasharray="4 3"/><text class="s" x="80" y="12" text-anchor="middle">mask + light</text>' if i == 1 else '')
     + f'<text class="h" x="80" y="180" text-anchor="middle">{n}</text><text class="s" x="80" y="196" text-anchor="middle">{s}</text></g>'
     for i, (n, s) in enumerate([("1. Coat", "spin on resist"), ("2. Expose", "light hits open areas"), ("3. Develop", "exposed resist washes off"), ("4. Etch & strip", "pattern moves into film")])]))

DIAGRAMS["packaging"] = _svg("Traditional package versus 2.5D interposer versus 3D stacking", 760, 260, "".join([
    '<rect x="20" y="190" width="200" height="22" fill="#2b4a6b" stroke="#9dc5ff"/><text class="s" x="120" y="205" text-anchor="middle">package substrate</text>',
    '<rect x="70" y="150" width="100" height="40" fill="#13283f" stroke="#8ef0b3"/><text class="t" x="120" y="175" text-anchor="middle">one die</text>',
    '<text class="h" x="120" y="240" text-anchor="middle">Classic package</text>',
    '<rect x="260" y="200" width="230" height="16" fill="#2b4a6b" stroke="#9dc5ff"/>',
    '<rect x="270" y="178" width="210" height="20" fill="#3a2f12" stroke="#f0d48e"/><text class="s" x="375" y="192" text-anchor="middle">silicon interposer</text>',
    '<rect x="280" y="130" width="90" height="46" fill="#13283f" stroke="#8ef0b3"/><text class="t" x="325" y="158" text-anchor="middle">GPU / SoC</text>',
    '<rect x="390" y="110" width="35" height="66" fill="#1d2a40" stroke="#c9a6ff"/><rect x="435" y="110" width="35" height="66" fill="#1d2a40" stroke="#c9a6ff"/>',
    '<text class="s" x="430" y="104" text-anchor="middle">HBM stacks</text>',
    '<text class="h" x="375" y="240" text-anchor="middle">2.5D (e.g. CoWoS style)</text>',
    '<rect x="540" y="200" width="200" height="16" fill="#2b4a6b" stroke="#9dc5ff"/>',
    '<rect x="580" y="160" width="120" height="38" fill="#13283f" stroke="#8ef0b3"/><text class="t" x="640" y="184" text-anchor="middle">logic die</text>',
    '<rect x="580" y="120" width="120" height="38" fill="#1d2a40" stroke="#c9a6ff"/><text class="t" x="640" y="144" text-anchor="middle">memory / cache die</text>',
    '<path d="M600 158 v4 M620 158 v4 M640 158 v4 M660 158 v4 M680 158 v4" stroke="#f0d48e" stroke-width="3"/>',
    '<text class="s" x="640" y="110" text-anchor="middle">bonded face to face</text>',
    '<text class="h" x="640" y="240" text-anchor="middle">3D stacking / hybrid bonding</text>']))

DIAGRAMS["ssd-arch"] = _svg("Inside an SSD: host interface, controller, DRAM and NAND channels", 760, 280, "".join([
    '<rect class="w" x="20" y="110" width="110" height="60" rx="10"/><text class="h" x="75" y="137" text-anchor="middle">Host</text><text class="s" x="75" y="155" text-anchor="middle">PC / server</text>',
    '<path class="l" d="M130 140 H198" marker-end="url(#ar)"/><text class="s" x="165" y="130" text-anchor="middle">NVMe/PCIe</text>',
    '<rect class="a" x="200" y="60" width="230" height="160" rx="12"/><text class="h" x="315" y="85" text-anchor="middle">Controller</text>',
    '<text class="t" x="215" y="112">• Host interface</text><text class="t" x="215" y="134">• CPU cores + firmware (FTL)</text><text class="t" x="215" y="156">• ECC engine (LDPC)</text><text class="t" x="215" y="178">• NAND interface</text><text class="t" x="215" y="200">• Encryption, power mgmt</text>',
    '<rect class="b" x="250" y="235" width="130" height="34" rx="8"/><text class="t" x="315" y="257" text-anchor="middle">DRAM (map cache)</text>',
    '<path class="l" d="M315 220 V233"/>',
    ''.join(f'<path class="l" d="M430 {80+i*45} H498" marker-end="url(#ar)"/><text class="s" x="465" y="{74+i*45}" text-anchor="middle">CH{i}</text>'
            + ''.join(f'<rect class="b" x="{500+j*62}" y="{62+i*45}" width="54" height="34" rx="6"/><text class="s" x="{527+j*62}" y="{83+i*45}" text-anchor="middle">NAND</text>' for j in range(4))
            for i in range(4))]))

DIAGRAMS["ftl"] = _svg("Flash translation layer: logical blocks mapped to physical pages", 760, 240, "".join([
    '<text class="h" x="20" y="30">Host sees (LBA)</text>',
    ''.join(f'<rect class="b" x="{20+i*70}" y="45" width="60" height="34" rx="6"/><text class="t" x="{50+i*70}" y="67" text-anchor="middle">LBA {i}</text>' for i in range(5)),
    '<rect class="a" x="390" y="40" width="160" height="44" rx="10"/><text class="h" x="470" y="60" text-anchor="middle">FTL mapping table</text><text class="s" x="470" y="76" text-anchor="middle">LBA → (block, page)</text>',
    '<text class="h" x="20" y="130">Flash really stores (physical pages)</text>',
    ''.join(f'<rect class="{"w" if i in (1,4) else "b"}" x="{20+i*70}" y="145" width="60" height="34" rx="6"/><text class="s" x="{50+i*70}" y="166" text-anchor="middle">{"stale" if i in (1,4) else "valid"}</text>' for i in range(10)),
    '<path class="l" d="M50 79 C 60 110, 250 110, 260 143" marker-end="url(#ar)"/>',
    '<path class="l" d="M120 79 C 130 120, 470 110, 470 143" marker-end="url(#ar)"/>',
    '<text class="s" x="20" y="210">An overwrite goes to a fresh page; the old page becomes stale and garbage collection cleans it up later.</text>']))

DIAGRAMS["memory-hierarchy"] = _svg("Memory hierarchy: faster and smaller at the top, bigger and slower at the bottom", 640, 300, "".join(
    [f'<path d="M{320-40-i*45} {30+i*48} H{320+40+i*45} L{320+40+(i+1)*45} {76+i*48} H{320-40-(i+1)*45}Z" class="{"a" if i==0 else "b"}"/>'
     f'<text class="h" x="320" y="{57+i*48}" text-anchor="middle">{n}</text>'
     f'<text class="s" x="{320+70+(i+1)*45}" y="{57+i*48}">{s}</text>'
     for i, (n, s) in enumerate([("Registers", "~1 cycle"), ("SRAM caches L1–L3", "few–tens of cycles"), ("DRAM / HBM", "~100 ns"), ("SSD (NAND)", "~10–100 µs"), ("HDD / tape / cloud", "ms and slower")])]))

DIAGRAMS["bit-qubit"] = _svg("A classical bit versus a qubit", 640, 230, "".join([
    '<rect class="b" x="40" y="60" width="80" height="80" rx="10"/><text class="h" x="80" y="108" text-anchor="middle">0</text>',
    '<text class="t" x="140" y="105">or</text>',
    '<rect class="b" x="170" y="60" width="80" height="80" rx="10"/><text class="h" x="210" y="108" text-anchor="middle">1</text>',
    '<text class="h" x="145" y="180" text-anchor="middle">Classical bit: one value at a time</text>',
    '<circle cx="470" cy="100" r="70" fill="none" stroke="#6ea8ff" stroke-width="1.5"/>',
    '<ellipse cx="470" cy="100" rx="70" ry="20" fill="none" stroke="#344155"/>',
    '<text class="t" x="470" y="24" text-anchor="middle">|0⟩</text><text class="t" x="470" y="188" text-anchor="middle">|1⟩</text>',
    '<path class="l" d="M470 100 L520 55" marker-end="url(#ar)"/>',
    '<text class="s" x="528" y="52">state = α|0⟩ + β|1⟩</text>',
    '<text class="h" x="470" y="215" text-anchor="middle">Qubit: a direction on a sphere until measured</text>']))

DIAGRAMS["industry-chain"] = boxes_flow("How the semiconductor value chain fits together", [
    ("EDA & IP", "tools and ready blocks"), ("Fabless design", "designs the chip"), ("Foundry", "manufactures wafers"),
    ("Equipment & materials", "scanners, gases, wafers"), ("OSAT", "assembly, packaging, test"), ("Systems", "phones, servers, cars")], cols=3)

DIAGRAMS["yield-wafer"] = _svg("Why bigger dies lose more yield to the same defects", 640, 260, "".join([
    '<circle cx="150" cy="120" r="100" fill="#1d2a40" stroke="#6ea8ff"/>',
    ''.join(f'<rect x="{70+c*40}" y="{40+r*40}" width="36" height="36" fill="{"#3a1f24" if (r,c) in [(1,1),(2,3),(3,0)] else "#13283f"}" stroke="#8ef0b3" stroke-width="0.8"/>'
            for r in range(4) for c in range(4)),
    '<circle cx="128" cy="98" r="4" fill="#ff8a8a"/><circle cx="208" cy="138" r="4" fill="#ff8a8a"/><circle cx="88" cy="178" r="4" fill="#ff8a8a"/>',
    '<text class="h" x="150" y="245" text-anchor="middle">Small dies: 3 of 16 lost</text>',
    '<circle cx="470" cy="120" r="100" fill="#1d2a40" stroke="#6ea8ff"/>',
    ''.join(f'<rect x="{390+c*80}" y="{40+r*80}" width="76" height="76" fill="{"#3a1f24" if (r,c) in [(0,0),(1,1)] else "#13283f"}" stroke="#8ef0b3" stroke-width="0.8"/>'
            for r in range(2) for c in range(2)),
    '<circle cx="448" cy="98" r="4" fill="#ff8a8a"/><circle cx="528" cy="138" r="4" fill="#ff8a8a"/><circle cx="408" cy="58" r="4" fill="#ff8a8a"/>',
    '<text class="h" x="470" y="245" text-anchor="middle">Big dies: 2 of 4 lost</text>']))

DIAGRAMS["attention"] = _svg("Self-attention: each word looks at every other word", 640, 220, "".join([
    ''.join(f'<rect class="b" x="{30+i*120}" y="30" width="100" height="36" rx="8"/><text class="t" x="{80+i*120}" y="53" text-anchor="middle">{w}</text>' for i, w in enumerate(["The", "chip", "was", "hot", "today"])),
    ''.join(f'<rect class="a" x="{30+i*120}" y="160" width="100" height="36" rx="8"/><text class="t" x="{80+i*120}" y="183" text-anchor="middle">{w}′</text>' for i, w in enumerate(["The", "chip", "was", "hot", "today"])),
    ''.join(f'<path d="M{80+j*120} 66 L{80+3*120} 158" stroke="#9dc5ff" stroke-opacity="{o}" stroke-width="{1+3*o}"/>' for j, o in enumerate([0.15, 0.9, 0.3, 0.6, 0.25])),
    '<text class="s" x="320" y="115" text-anchor="middle">"hot" pays most attention to "chip" when building its new meaning</text>']))


# ---- layout fixes after visual review -------------------------------------
def _fix(name, pairs):
    s = DIAGRAMS[name]
    for a, b in pairs:
        assert a in s, (name, a)
        s = s.replace(a, b)
    DIAGRAMS[name] = s


_fix("verif-tb", [
    ('<path class="l" d="M255 155 L398 140" marker-end="url(#ar)"/>', '<path class="l" d="M215 135 V114 H398" marker-end="url(#ar)"/>'),
    ('<path class="l" d="M400 155 L352 160" marker-end="url(#ar)"/>', '<path class="l" d="M400 152 H352" marker-end="url(#ar)"/>'),
    ('<path class="l" d="M350 170 Q 470 230 568 205" marker-end="url(#ar)"/>', '<path class="l" d="M555 190 V204 H568" marker-end="url(#ar)"/>'),
    ('<path class="l" d="M350 165 Q 460 100 568 128" marker-end="url(#ar)"/>', '<path class="l" d="M320 175 V190 H555 V128 H568" marker-end="url(#ar)"/>'),
    ('<text class="s" x="80" y="200">stimulus goes in, observed traffic comes out</text>', '<text class="s" x="80" y="205">driver sends stimulus in;</text><text class="s" x="80" y="220">monitor watches what comes out</text>'),
])
_fix("mosfet", [
    ('<text class="s" x="320" y="176" text-anchor="middle">channel forms here when gate voltage is high</text>',
     '<text class="s" x="320" y="178" text-anchor="middle">channel forms here</text><text class="s" x="320" y="192" text-anchor="middle">(when gate voltage is high)</text>'),
])
_fix("memory-hierarchy", [('viewBox="0 0 640 300"', 'viewBox="0 0 720 300"')])
_fix("attention", [
    ('viewBox="0 0 640 220"', 'viewBox="0 0 640 236"'),
    ('<text class="s" x="320" y="115" text-anchor="middle">', '<text class="s" x="320" y="226" text-anchor="middle">'),
])


# ---- Computer Architecture course diagrams (original work) ------------------
def _box(x, y, w, h, title, sub="", cls="b", rx=10):
    out = f'<rect class="{cls}" x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}"/>'
    if sub:
        out += f'<text class="h" x="{x+w/2}" y="{y+h/2-3}" text-anchor="middle">{title}</text>'
        out += f'<text class="s" x="{x+w/2}" y="{y+h/2+13}" text-anchor="middle">{sub}</text>'
    else:
        out += f'<text class="h" x="{x+w/2}" y="{y+h/2+5}" text-anchor="middle">{title}</text>'
    return out


def _arrow(d):
    return f'<path class="l" d="{d}" marker-end="url(#ar)"/>'


DIAGRAMS["ca-cpu-core"] = _svg("A modern out-of-order CPU core: front end, out-of-order engine, and memory system", 760, 330, "".join([
    _box(20, 20, 150, 54, "Branch predictor", "BTB, history, RAS", "w"),
    _box(210, 20, 150, 54, "Fetch", "L1 I-cache + I-TLB"),
    _box(400, 20, 150, 54, "Decode", "instructions → µops"),
    _box(590, 20, 150, 54, "Rename / allocate", "RAT, ROB entry"),
    _arrow("M170 47 H208"), _arrow("M360 47 H398"), _arrow("M550 47 H588"),
    _box(590, 120, 150, 54, "Schedulers", "wait for operands"),
    _arrow("M665 74 V118"),
    '<rect class="a" x="210" y="106" width="340" height="80" rx="12"/>',
    '<text class="h" x="380" y="126" text-anchor="middle">Execution units (out of order)</text>',
    "".join(f'<rect class="b" x="{218+i*55}" y="138" width="49" height="34" rx="6"/><text class="s" x="{242.5+i*55}" y="159" text-anchor="middle">{n}</text>'
            for i, n in enumerate(["ALU", "ALU", "MUL", "BR", "LD/ST", "VEC"])),
    _arrow("M590 147 H552"),
    _box(20, 120, 150, 54, "Reorder buffer", "commit in order", "w"),
    _arrow("M210 147 H172"),
    _arrow("M462 172 V238"),
    _box(387, 240, 150, 50, "L1 D-cache", "+ D-TLB"),
    _arrow("M537 265 H568"),
    _box(570, 240, 170, 50, "L2 → L3 → DRAM", "bigger and slower"),
    '<text class="s" x="20" y="222">In-order front end → out-of-order execution → in-order commit</text>',
    '<text class="s" x="20" y="240">The ROB tracks every in-flight µop</text>',
    '<text class="s" x="20" y="258">from rename until it retires.</text>',
]))

DIAGRAMS["ca-datapath"] = _svg("Simplified single-cycle CPU datapath", 760, 260, "".join([
    _box(420, 10, 150, 40, "Control unit", "", "w"),
    '<path class="l" d="M165 90 V30 H418" stroke-dasharray="4 3" marker-end="url(#ar)"/>',
    '<text class="s" x="180" y="24">opcode</text>',
    _box(20, 90, 70, 60, "PC"),
    _box(120, 90, 110, 60, "Instr. memory", "read at PC"),
    _box(265, 90, 120, 60, "Register file", "rs1, rs2 → rd"),
    _box(420, 90, 90, 60, "ALU", "", "a"),
    _box(550, 90, 110, 60, "Data memory", "lw / sw"),
    '<path class="b" d="M690 92 L722 104 V136 L690 148 Z"/><text class="s" x="705" y="124" text-anchor="middle">mux</text>',
    _arrow("M90 120 H118"), _arrow("M230 120 H263"), _arrow("M385 120 H418"), _arrow("M510 120 H548"),
    _arrow("M660 128 H688"),
    _arrow("M510 100 H530 V72 H706 V96"),
    '<text class="s" x="600" y="66" text-anchor="middle">ALU result (add, addi)</text>',
    _arrow("M722 120 H745 V242 H250 V140 H263"),
    '<text class="s" x="560" y="236" text-anchor="middle">write back to rd</text>',
    _box(265, 176, 120, 34, "Imm gen", "", "b", 8),
    _arrow("M175 150 V193 H263"),
    _arrow("M385 193 H402 V140 H418"),
    _box(20, 176, 120, 34, "PC + 4 / branch", "", "w", 8),
    _arrow("M55 176 V152"),
    '<text class="s" x="20" y="232">next PC: PC + 4, or the branch target</text>',
]))

_stages = [("IF", "b"), ("ID", "b"), ("EX", "a"), ("MEM", "w"), ("WB", "b")]
_instrs = ["lw x5, 0(x6)", "add x7, x8, x9", "sub x10, x11, x12", "and x13, x14, x15", "or x16, x17, x18"]
DIAGRAMS["ca-pipeline"] = _svg("Five instructions flowing through a five-stage pipeline over nine cycles", 760, 260, "".join(
    [f'<text class="s" x="{154+c*68}" y="30" text-anchor="middle">cycle {c+1}</text>' for c in range(9)]
    + [f'<text class="t" x="16" y="{64+i*38}">{n}</text>' for i, n in enumerate(_instrs)]
    + [f'<rect class="{cls}" x="{122+(i+s)*68}" y="{44+i*38}" width="64" height="30" rx="6"/>'
       f'<text class="h" x="{154+(i+s)*68}" y="{64+i*38}" text-anchor="middle">{st}</text>'
       for i in range(5) for s, (st, cls) in enumerate(_stages)]
    + ['<text class="s" x="122" y="250">Each instruction still takes 5 cycles, but from cycle 5 on, one instruction finishes every cycle.</text>']))

DIAGRAMS["ca-forwarding"] = _svg("Forwarding paths from later pipeline stages back to the ALU input", 760, 230, "".join(
    [_box(20 + i * 140, 80, 110, 60, n, s, c) for i, (n, s, c) in enumerate([
        ("IF", "fetch", "b"), ("ID", "read registers", "b"), ("EX", "ALU", "a"), ("MEM", "data memory", "w"), ("WB", "write register", "b")])]
    + [_arrow(f"M{130+i*140} 110 H{158+i*140}") for i in range(4)]
    + ['<text class="t" x="355" y="66" text-anchor="middle">sub x8, x5, x9</text>',
       '<text class="t" x="495" y="66" text-anchor="middle">add x5, x6, x7</text>',
       '<text class="s" x="355" y="50" text-anchor="middle">needs x5 now</text>',
       '<text class="s" x="495" y="50" text-anchor="middle">x5 just computed</text>',
       _arrow("M480 140 V168 H345 V142"),
       '<path class="l" d="M630 140 V190 H330 V142" stroke-dasharray="5 3" marker-end="url(#ar)"/>',
       '<text class="s" x="410" y="162" text-anchor="middle">EX/MEM → ALU (forward)</text>',
       '<text class="s" x="480" y="206" text-anchor="middle">MEM/WB → ALU (forward from two instructions back)</text>']))

DIAGRAMS["ca-tomasulo"] = _svg("Sketch of Tomasulo's algorithm: reservation stations, functional units and the common data bus", 760, 320, "".join([
    _box(20, 20, 170, 54, "Instruction queue", "issue in program order"),
    _box(560, 20, 180, 54, "Registers + status", "e.g. f2 ← Load1, f8 ← Add1", "w"),
    '<path class="l" d="M105 74 V96 H535"/>',
    _arrow("M95 96 V118"), _arrow("M320 96 V118"), _arrow("M535 96 V118"),
    '<rect class="b" x="20" y="120" width="150" height="74" rx="10"/><text class="h" x="95" y="140" text-anchor="middle">Load buffers</text>',
    '<text class="s" x="34" y="162">Load1  addr</text><text class="s" x="34" y="180">Load2  addr</text>',
    '<rect class="b" x="220" y="120" width="200" height="74" rx="10"/><text class="h" x="320" y="140" text-anchor="middle">Add reservation stations</text>',
    '<text class="s" x="234" y="160">Add1  fadd  Vj  Vk</text><text class="s" x="234" y="176">Add2  fsub  Qj=Add1</text><text class="s" x="234" y="190">Add3  (free)</text>',
    '<rect class="b" x="450" y="120" width="170" height="74" rx="10"/><text class="h" x="535" y="140" text-anchor="middle">Mult stations</text>',
    '<text class="s" x="464" y="162">Mult1  fmul  Qj=Load1</text><text class="s" x="464" y="180">Mult2  (free)</text>',
    _arrow("M95 194 V213"), _arrow("M320 194 V213"), _arrow("M535 194 V213"),
    _box(20, 215, 150, 34, "Memory unit", "", "a", 8),
    _box(245, 215, 150, 34, "FP adder", "", "a", 8),
    _box(460, 215, 150, 34, "FP multiplier", "", "a", 8),
    _arrow("M95 249 V280"), _arrow("M320 249 V280"), _arrow("M535 249 V280"),
    '<path d="M20 286 H740" stroke="#8ef0b3" stroke-width="4"/>',
    '<text class="h" x="380" y="308" text-anchor="middle">Common data bus: broadcasts (tag, value) to everyone waiting</text>',
    _arrow("M205 284 V160 H218"), _arrow("M436 284 V160 H448"), _arrow("M700 284 V76"),
]))

DIAGRAMS["ca-cache-address"] = _svg("Address split into tag, index and offset for a 4-way set-associative cache", 760, 290, "".join([
    '<text class="s" x="40" y="16">31</text><text class="s" x="404" y="16" text-anchor="end">13</text><text class="s" x="424" y="16">12</text>',
    '<text class="s" x="586" y="16" text-anchor="end">6</text><text class="s" x="594" y="16">5</text><text class="s" x="720" y="16" text-anchor="end">0</text>',
    _box(40, 20, 370, 40, "Tag (19 bits)", "", "w", 6), _box(410, 20, 180, 40, "Index (7 bits)", "", "a", 6), _box(590, 20, 130, 40, "Offset (6)", "", "b", 6),
    '<path class="l" d="M225 60 V84 H700 V250 H110"/>',
    "".join(f'<path class="l" d="M{110+k*160} 250 V240" marker-end="url(#ar)"/>' for k in range(4)),
    _arrow("M500 60 V92 H25 V173 H38"),
    "".join(
        f'<text class="h" x="{110+k*160}" y="108" text-anchor="middle">Way {k}</text>'
        f'<rect class="b" x="{40+k*160}" y="116" width="140" height="22" rx="4"/><text class="s" x="{110+k*160}" y="131" text-anchor="middle">set 0: tag | 64 B</text>'
        f'<text class="s" x="{110+k*160}" y="152" text-anchor="middle">…</text>'
        f'<rect class="a" x="{40+k*160}" y="162" width="140" height="22" rx="4"/><text class="s" x="{110+k*160}" y="177" text-anchor="middle">set i: tag | 64 B</text>'
        f'<path class="l" d="M{110+k*160} 184 V206" marker-end="url(#ar)"/>'
        f'<rect class="w" x="{85+k*160}" y="208" width="50" height="28" rx="6"/><text class="h" x="{110+k*160}" y="227" text-anchor="middle">=?</text>'
        for k in range(4)),
    '<text class="s" x="40" y="270">Index picks set i. All 4 stored tags are compared with the address tag at once (=?).</text>',
    '<text class="s" x="40" y="285">A match is a hit; the offset then picks the byte inside the 64-byte line.</text>',
]))

DIAGRAMS["ca-addr-translation"] = _svg("Virtual to physical address translation through the TLB and page table", 760, 230, "".join([
    _box(40, 20, 360, 40, "Virtual page number (VPN)", "", "w", 6), _box(400, 20, 160, 40, "Page offset (12 bits)", "", "b", 6),
    '<text class="s" x="580" y="45">Virtual address</text>',
    _arrow("M220 60 V98"),
    _box(110, 100, 220, 54, "TLB", "hit: VPN → PFN in ~1 cycle", "a"),
    _arrow("M330 127 H588"),
    '<text class="s" x="372" y="120">miss</text>',
    _box(590, 100, 160, 54, "Page table walk", "in memory; refills TLB", "w"),
    _arrow("M220 154 V178"),
    '<path class="l" d="M480 60 V178" stroke-dasharray="4 3" marker-end="url(#ar)"/>',
    '<text class="s" x="488" y="170">copied unchanged</text>',
    _box(40, 180, 360, 36, "Physical frame number (PFN)", "", "a", 6), _box(400, 180, 160, 36, "Page offset", "", "b", 6),
    '<text class="s" x="580" y="203">Physical address</text>',
]))

DIAGRAMS["ca-mesi"] = _svg("MESI states for one cache line and the main transitions", 640, 320, "".join([
    _box(270, 20, 110, 46, "E", "exclusive, clean", "a"),
    _box(30, 125, 110, 46, "I", "invalid", "b"),
    _box(510 - 10, 125, 120, 46, "M", "modified, dirty", "w"),
    _box(270, 225, 110, 46, "S", "shared, clean", "b"),
    _arrow("M140 135 L268 55"), '<text class="s" x="190" y="78" text-anchor="end">read, no other copy</text>',
    _arrow("M140 160 L268 240"), '<text class="s" x="196" y="232" text-anchor="end">read, others have it</text>',
    _arrow("M380 50 L498 135"), '<text class="s" x="450" y="80">local write (silent)</text>',
    _arrow("M380 245 L498 165"), '<text class="s" x="448" y="222">local write:</text><text class="s" x="448" y="236">invalidate others</text>',
    '<text class="s" x="20" y="296">Another core writes the line → this copy goes to I (snooped invalidate).</text>',
    '<text class="s" x="20" y="312">Another core reads it → M or E drop to S (M also supplies the dirty data).</text>',
]))

_noc = []
for _r in range(4):
    for _c in range(4):
        _x, _y = 40 + _c * 145, 20 + _r * 68
        _cls = "a" if (_r, _c) in ((0, 0), (2, 3)) else "b"
        _noc.append(f'<rect class="{_cls}" x="{_x}" y="{_y}" width="100" height="44" rx="8"/>'
                    f'<text class="s" x="{_x+50}" y="{_y+19}" text-anchor="middle">core + L2</text>'
                    f'<text class="s" x="{_x+50}" y="{_y+34}" text-anchor="middle">L3 slice</text>'
                    f'<circle cx="{_x+100}" cy="{_y+44}" r="6" fill="#6ea8ff"/>')
        if _c < 3:
            _noc.append(f'<path class="l" d="M{_x+106} {_y+44} H{_x+239}"/>')
        if _r < 3:
            _noc.append(f'<path class="l" d="M{_x+100} {_y+50} V{_y+106}"/>')
_noc.append('<path d="M146 64 H575 V196" stroke="#8ef0b3" stroke-width="3" fill="none" stroke-dasharray="6 4"/>')
_noc.append('<text class="s" x="40" y="292">Each tile has a router (dot) linked to its neighbours. Green path: X-then-Y routing, 3 hops across then 2 down.</text>')
DIAGRAMS["ca-noc"] = _svg("A 4 by 4 mesh network-on-chip", 640, 300, "".join(_noc))


# ---------------------------------------------------------------- Research Explained
DIAGRAMS["rx-tddb-flow"] = boxes_flow("How the TDDB simulation flow works, from calibration to lifetime", [
    ("Calibrate", "match measured SiO2 / HfO2"), ("TCAD device", "field + temperature map"),
    ("Trap chance", "per small cell, Poisson"), ("kMC time steps", "traps appear randomly"),
    ("Percolation check", "is there a path?"), ("Weibull fit", "t63% and slope β")], cols=3)


def _sheet(x, y, r, label):
    return (f'<rect x="{x-8}" y="{y-8}" width="156" height="56" rx="{r+8}" fill="#2b2414" stroke="#f0d48e" stroke-width="1.5"/>'
            f'<rect x="{x}" y="{y}" width="140" height="40" rx="{r}" fill="#13283f" stroke="#8ef0b3" stroke-width="1.5"/>'
            f'<text class="t" x="{x+70}" y="{y+25}" text-anchor="middle">{label}</text>')


DIAGRAMS["rx-corner"] = _svg("Nanosheet channel cross-sections with no, medium and full corner rounding", 640, 230, "".join([
    _sheet(40, 40, 0, "0% (rectangle)"), _sheet(250, 40, 10, "50%"), _sheet(460, 40, 20, "100%"),
    '<circle cx="32" cy="32" r="5" fill="#ff8a8a"/><circle cx="188" cy="32" r="5" fill="#ff8a8a"/>',
    '<circle cx="246" cy="36" r="7" fill="#ff8a8a"/><circle cx="394" cy="36" r="7" fill="#ff8a8a"/>',
    '<circle cx="462" cy="42" r="5" fill="#ff8a8a"/><circle cx="598" cy="42" r="5" fill="#ff8a8a"/>',
    '<text class="s" x="320" y="128" text-anchor="middle">green = silicon channel · yellow = gate insulator (SiO2 interfacial layer + HfO2) · red = corner field crowding</text>',
    '<text class="h" x="320" y="162" text-anchor="middle">Rounder corners: less total width, but a wider curved edge region</text>',
    '<text class="s" x="320" y="186" text-anchor="middle">Peak field in the paper: 0.76 (0%), 3.37 (50%), 5.86 (75%) and 3.51 MV/cm (100%)</text>',
    '<text class="s" x="320" y="210" text-anchor="middle">Lifetime is best at 0%, worst near 75%, and recovers a little at 100%</text>']))

DIAGRAMS["rx-dc-vs-circuit"] = _svg("Temperature rise from self-heating: DC stress on one transistor versus real logic switching", 640, 190, "".join([
    '<text class="t" x="20" y="48">Single device, DC 0.7 V</text>',
    '<rect class="w" x="200" y="30" width="403" height="26" rx="4"/><text class="h" x="590" y="48" text-anchor="end">+89.6 K hot spot</text>',
    '<text class="t" x="20" y="108">Logic circuit switching</text>',
    '<rect class="a" x="200" y="90" width="22" height="26" rx="4"/><text class="h" x="232" y="108">within +5 K</text>',
    '<path class="l" d="M200 130 H610"/>',
    '<text class="s" x="20" y="160">Using the DC number for a whole chip gives a very pessimistic TDDB lifetime.</text>',
    '<text class="s" x="20" y="178">Lifetime loss: more than 90% with DC self-heating, 42.7% to 51.4% in circuits.</text>']))

DIAGRAMS["rx-wdm-pipeline"] = boxes_flow("Wafer defect map monitoring pipeline from defect coordinates to a known class or Novel", [
    ("Wafer Defect Map", "list of (x, y) defects"), ("Augment", "250 versions per map"),
    ("SSCN", "13 sparse conv blocks"), ("Latent vector", "128 numbers per map"),
    ("GMM score", "far from all classes?"), ("Decision", "known class or Novel")], cols=3)

_dots = [(52, 60), (61, 64), (70, 69), (79, 75), (88, 82), (97, 90), (106, 99), (113, 109), (120, 120), (40, 140), (150, 52), (160, 150), (66, 160), (130, 70)]
DIAGRAMS["rx-binning"] = _svg("Full-resolution defect coordinates versus a coarse binned image", 640, 250, "".join([
    '<circle cx="110" cy="110" r="90" fill="#1d2a40" stroke="#6ea8ff"/>',
    "".join(f'<circle cx="{x}" cy="{y}" r="2.4" fill="#ff8a8a"/>' for x, y in _dots),
    '<text class="h" x="110" y="222" text-anchor="middle">Raw WDM: exact (x, y) points</text>',
    '<text class="s" x="110" y="240" text-anchor="middle">20,000 × 20,000 grid, 10 µm steps</text>',
    '<path class="l" d="M230 110 H300" marker-end="url(#ar)"/><text class="s" x="265" y="98" text-anchor="middle">binning</text>',
    '<circle cx="420" cy="110" r="90" fill="#1d2a40" stroke="#6ea8ff"/>',
    '<clipPath id="binclip"><circle cx="420" cy="110" r="89"/></clipPath><g clip-path="url(#binclip)">',
    "".join(f'<rect x="{x+310}" y="{y}" width="30" height="30" fill="#5a2a30" stroke="#344155"/>'
            for x, y in sorted({(20 + ((x - 20) // 30) * 30, 20 + ((y - 20) // 30) * 30) for x, y in _dots})),
    '</g>',
    '<text class="h" x="420" y="222" text-anchor="middle">Bin map: small image</text>',
    '<text class="s" x="420" y="240" text-anchor="middle">thin scratch becomes a few blocks</text>',
    '<text class="s" x="600" y="100" text-anchor="end">SSCN skips</text><text class="s" x="600" y="116" text-anchor="end">this step</text>']))

DIAGRAMS["rx-latent"] = _svg("Known classes form clusters in the latent space; a novel map lands far from all of them", 640, 250, "".join([
    '<rect x="10" y="10" width="620" height="230" rx="12" fill="#101827" stroke="#344155"/>',
    "".join(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="none" stroke="#6ea8ff" stroke-width="1.2" opacity="{op}"/>'
            for cx, cy, rx0, ry0, name in [(130, 80, 60, 32, ""), (300, 160, 70, 36, ""), (470, 75, 55, 30, "")]
            for rx, ry, op in [(rx0, ry0, 0.5), (rx0 * 0.6, ry0 * 0.6, 0.8), (rx0 * 0.25, ry0 * 0.25, 1)]),
    '<text class="t" x="130" y="128" text-anchor="middle">Ring</text><text class="t" x="300" y="214" text-anchor="middle">Normal</text><text class="t" x="470" y="120" text-anchor="middle">GeoScratch</text>',
    '<circle cx="545" cy="190" r="7" fill="#ff8a8a"/><text class="h" x="532" y="194" text-anchor="end">new pattern → Novel</text>',
    '<text class="s" x="24" y="30">level curves of the GMM fitted on 128-number latent vectors (drawn in 2D)</text>']))


# ---------------------------------------------------------------- Reliability knowledge base
DIAGRAMS["rel-qual-flow"] = boxes_flow("Generic product qualification flow, illustrative only", [
    ("Requirements", "mission profile, targets"), ("Risk & test plan", "FMEA, tests, samples"),
    ("Samples & baseline", "lots, pre-stress test"), ("Stress & monitor", "read-points, logs"),
    ("Post-stress test", "drift vs baseline"), ("FA & statistics", "mechanism, FIT, CI"),
    ("Decision & report", "pass, actions, fail")], cols=4, bw=150, gx=22)

DIAGRAMS["rel-bathtub"] = _svg("Bathtub curve of failure rate versus time", 640, 230, "".join([
    '<path class="l" d="M60 20 V190 H620"/>',
    '<path d="M62 40 C110 150 150 165 220 168 L450 168 C520 166 560 140 610 50" stroke="#f0d48e" stroke-width="3" fill="none"/>',
    '<path class="l" d="M220 30 V190 M450 30 V190" stroke-dasharray="4 4" opacity="0.5"/>',
    '<text class="h" x="140" y="40" text-anchor="middle">Infant mortality</text><text class="s" x="140" y="56" text-anchor="middle">falling rate, β &lt; 1</text>',
    '<text class="h" x="335" y="140" text-anchor="middle">Useful life</text><text class="s" x="335" y="156" text-anchor="middle">low constant rate, β ≈ 1</text>',
    '<text class="h" x="535" y="40" text-anchor="middle">Wear-out</text><text class="s" x="535" y="56" text-anchor="middle">rising rate, β &gt; 1</text>',
    '<text class="s" x="340" y="214" text-anchor="middle">time →</text><text class="s" x="18" y="110" transform="rotate(-90 18 110)" text-anchor="middle">failure rate</text>']))

DIAGRAMS["rel-weibull-beta"] = _svg("Weibull hazard rate for beta below, equal to and above one", 640, 220, "".join([
    '<path class="l" d="M60 20 V180 H620"/>',
    '<path d="M64 30 C120 120 250 150 610 160" stroke="#8ef0b3" stroke-width="2.5" fill="none"/>',
    '<path d="M64 120 H610" stroke="#9dc5ff" stroke-width="2.5" fill="none"/>',
    '<path d="M64 178 C300 170 480 120 610 30" stroke="#f0d48e" stroke-width="2.5" fill="none"/>',
    '<text class="h" x="200" y="150">β &lt; 1: early failures</text><text class="h" x="400" y="110">β = 1: random</text><text class="h" x="470" y="60">β &gt; 1: wear-out</text>',
    '<text class="s" x="340" y="205" text-anchor="middle">time →</text><text class="s" x="18" y="100" transform="rotate(-90 18 100)" text-anchor="middle">hazard rate</text>']))


def _bumps(y0, n, h, color):
    w = 560 / n
    return "".join(f'<path d="M{60+i*w+4} {y0} Q{60+i*w+w/2} {y0-h} {60+(i+1)*w-4} {y0}" stroke="{color}" stroke-width="1.8" fill="none"/>' for i in range(n))


DIAGRAMS["rel-vt-states"] = _svg("Threshold voltage states for SLC, TLC and QLC in the same voltage window", 640, 230, "".join([
    '<text class="t" x="10" y="52">SLC</text>', _bumps(60, 2, 40, "#8ef0b3"),
    '<text class="t" x="10" y="122">TLC</text>', _bumps(130, 8, 40, "#9dc5ff"),
    '<text class="t" x="10" y="192">QLC</text>', _bumps(200, 16, 40, "#f0d48e"),
    '<text class="s" x="340" y="224" text-anchor="middle">threshold voltage window →  (narrower gaps = less margin for drift)</text>']))

DIAGRAMS["rel-fa-flow"] = boxes_flow("Generic failure analysis flow from non-destructive to destructive", [
    ("History", "symptom, lot, logs"), ("Verify failure", "retest, repeatable?"),
    ("Non-destructive", "optical, X-ray, CSAM"), ("Electrical", "curve trace, bit maps"),
    ("Fault isolation", "thermal, emission, OBIRCH"), ("Decap & deprocess", "open, delayer"),
    ("Physical analysis", "SEM, FIB, TEM, EDX"), ("Root cause", "evidence chain, report")], cols=4, bw=150, gx=22)

DIAGRAMS["rel-8d"] = boxes_flow("The 8D problem-solving steps", [
    ("D0 Plan", "emergency response"), ("D1 Team", "cross-functional"), ("D2 Describe", "5W2H, is / is-not"),
    ("D3 Contain", "protect customer"), ("D4 Root cause", "occur + escape"), ("D5 Choose fix", "verify it works"),
    ("D6 Implement", "validate in production"), ("D7 Prevent", "FMEA, control plan"), ("D8 Recognise", "close the 8D")], cols=3)

_cc = [118, 110, 124, 105, 116, 120, 108, 112, 100, 96, 92, 94, 90, 88, 86]
DIAGRAMS["rel-control-chart"] = _svg("Control chart where eight points in a row sit on one side of the centre line", 640, 220, "".join([
    '<path d="M40 40 H620" stroke="#ff8a8a" stroke-dasharray="6 4"/><text class="s" x="622" y="36" text-anchor="end">UCL</text>',
    '<path d="M40 110 H620" stroke="#9dc5ff"/><text class="s" x="622" y="106" text-anchor="end">centre</text>',
    '<path d="M40 180 H620" stroke="#ff8a8a" stroke-dasharray="6 4"/><text class="s" x="622" y="196" text-anchor="end">LCL</text>',
    '<path class="l" d="M' + " L".join(f"{60+i*38} {y}" for i, y in enumerate(_cc)) + '"/>',
    "".join(f'<circle cx="{60+i*38}" cy="{y}" r="4" fill="{"#f0d48e" if i >= 7 else "#8ef0b3"}"/>' for i, y in enumerate(_cc)),
    '<text class="h" x="420" y="70">8 points below centre: process shifted</text>']))


def _gauss(cx, sigma, peak, y0=190, color="#9dc5ff", dashed=False):
    import math
    pts = [f"{cx + k * sigma / 4:.1f} {y0 - peak * math.exp(-((k / 4) ** 2) / 2):.1f}" for k in range(-12, 13)]
    dash = ' stroke-dasharray="5 4"' if dashed else ""
    return f'<path d="M{" L".join(pts)}" stroke="{color}" stroke-width="2" fill="none"{dash}/>'


DIAGRAMS["rel-vt-shift"] = _svg("Vt distributions before and after stress: retention shifts programmed states down, read disturb shifts the erased state up", 640, 260, "".join([
    '<path class="l" d="M40 190 H620"/>',
    "".join(f'<path d="M{x} 40 V190" stroke="#ff8a8a" stroke-width="1.2" stroke-dasharray="3 4"/><text class="s" x="{x}" y="34" text-anchor="middle">{n}</text>'
            for x, n in ((195, "R1"), (335, "R2"), (475, "R3"))),
    "".join(_gauss(cx, 14, 120) for cx in (120, 265, 405, 545)),
    _gauss(145, 18, 95, color="#f0d48e", dashed=True),
    "".join(_gauss(cx, s, p, color="#f0d48e", dashed=True) for cx, s, p in ((250, 20, 88), (382, 22, 80), (512, 24, 72))),
    '<path class="l" d="M110 60 H142" marker-end="url(#ar)"/><text class="s" x="126" y="52" text-anchor="middle">read disturb</text>',
    '<path class="l" d="M555 60 H515" marker-end="url(#ar)"/><text class="s" x="535" y="52" text-anchor="middle">retention</text>',
    '<text class="t" x="120" y="208" text-anchor="middle">Erased</text><text class="t" x="265" y="208" text-anchor="middle">P1</text>',
    '<text class="t" x="405" y="208" text-anchor="middle">P2</text><text class="t" x="545" y="208" text-anchor="middle">P3</text>',
    '<path d="M60 236 H84" stroke="#9dc5ff" stroke-width="2"/><text class="s" x="90" y="240">fresh, just programmed</text>',
    '<path d="M250 236 H274" stroke="#f0d48e" stroke-width="2" stroke-dasharray="5 4"/><text class="s" x="280" y="240">after stress: shifted and wider; tails past R1–R3 are bit errors</text>',
    '<text class="s" x="610" y="182" text-anchor="end">Vt →</text>']))
