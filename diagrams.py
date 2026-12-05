"""Hand-drawn SVG diagrams for NishantVerse lessons (original work)."""

def _svg(label, w, h, inner):
    return (f'<svg class="diagram" viewBox="0 0 {w} {h}" role="img" aria-label="{label}" xmlns="http://www.w3.org/2000/svg">'
            f'<title>{label}</title><style>.b{{fill:#151d2e;stroke:#6ea8ff;stroke-width:1.5}}.a{{fill:#13283f;stroke:#8ef0b3;stroke-width:1.5}}'
            f'.w{{fill:#2b2414;stroke:#f0d48e;stroke-width:1.5}}.t{{fill:#dce7f5;font:13px "IBM Plex Sans",sans-serif}}'
            f'.s{{fill:#8b9bb0;font:11px "IBM Plex Sans",sans-serif}}.h{{fill:#9dc5ff;font:600 13px "IBM Plex Sans",sans-serif}}'
            f'.l{{stroke:#9dc5ff;stroke-width:1.5;fill:none}}</style>'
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
