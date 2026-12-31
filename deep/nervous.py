"""A* deep dives: nerve impulses, synapses and muscle contraction (AQA 7402 topic 6)."""
from _svg import *


def V(v):                      # membrane potential (mV) -> y on the graph
    return 60 + (40 - v) * 2


def T(t):                      # time (ms) -> x on the graph
    return 470 + t * 64


# ---------------------------------------------------------------- action potential
def _chan(x, color, label, open_steps, closed_steps):
    c = C[color]
    walls = (f'<rect x="{x - 22}" y="190" width="14" height="60" rx="3" fill="{c}" fill-opacity=".5"/>'
             f'<rect x="{x + 8}" y="190" width="14" height="60" rx="3" fill="{c}" fill-opacity=".5"/>')
    gate = g(f'<rect x="{x - 8}" y="215" width="16" height="10" fill="{c}"/>', only=closed_steps)
    return g(walls, gate, text(x, 270, label, 11, weight="700"), g(text(x, 160, "open", 11, weight="700", fill=c), only=open_steps))


AP = svg(840, 360,
    text(200, 22, "Axon membrane", 15, weight="700"),
    text(40, 60, "Outside (tissue fluid)", 12, "start", cls="mu"), text(40, 330, "Inside (axoplasm)", 12, "start", cls="mu"),
    '<rect x="30" y="190" width="360" height="60" fill="#e8a33d" fill-opacity=".18"/>',
    _chan(110, "orange", "VG Na⁺", "2 3", "1 4 5 6"),
    _chan(220, "purple", "VG K⁺", "4 5", "1 2 3 6"),
    g(box(330, 220, 56, 60, "", "teal"), text(330, 270, "Na⁺/K⁺ pump", 11, weight="700"), text(330, 288, "(uses ATP)", 10, cls="mu")),
    # charges
    g(text(200, 120, "+  +  +  +  +  +  +  +", 18, weight="700", fill=C["red"]), text(200, 300, "−  −  −  −  −  −  −  −", 18, weight="700", fill=C["blue"]), only="1 2 5 6"),
    g(text(200, 120, "−  −  −  −  −  −  −  −", 18, weight="700", fill=C["blue"]), text(200, 300, "+  +  +  +  +  +  +  +", 18, weight="700", fill=C["red"]), only="3 4"),
    # ions moving
    g(mover("M110,150 L110,300", "orange", 9, 1.2, "Na"), mover("M110,140 L110,300", "orange", 9, 1.7, "Na"), only="2 3"),
    g(mover("M220,300 L220,140", "purple", 9, 1.4, "K"), mover("M220,310 L220,140", "purple", 9, 1.9, "K"), only="4 5"),
    g(mover("M318,300 L318,150", "orange", 7, 2.4), text(300, 150, "3Na⁺ out", 10, "end", weight="700"),
      mover("M342,150 L342,300", "purple", 7, 2.4), text(360, 315, "2K⁺ in", 10, "start", weight="700"), only="1 6"),
    # graph
    line(450, 320, 450, 50, "ink", 1.5), line(450, V(-70), 810, V(-70), "ink", 1, arrow=False, dash="2 4"),
    text(450, 40, "membrane potential / mV", 11, cls="mu"), text(800, 336, "time / ms", 11, "end", cls="mu"),
    *[text(442, V(v), str(v), 11, "end", cls="mu") for v in (40, 0, -55, -70)],
    line(450, V(0), 810, V(0), "ink", 0.5, arrow=False, dash="2 4"),
    g(line(450, V(-55), 810, V(-55), "red", 1, arrow=False, dash="5 4"), text(808, V(-55) - 10, "threshold", 11, "end", fill=C["red"]), s=2),
    path(f"M{T(0)},{V(-70)} L{T(1)},{V(-70)}", "blue", 3, s=1),
    path(f"M{T(1)},{V(-70)} Q{T(1.25)},{V(-62)} {T(1.4)},{V(-55)}", "blue", 3, s=2),
    path(f"M{T(1.4)},{V(-55)} C{T(1.6)},{V(-30)} {T(1.7)},{V(30)} {T(1.85)},{V(40)}", "blue", 3, s=3),
    path(f"M{T(1.85)},{V(40)} C{T(2.1)},{V(30)} {T(2.4)},{V(-40)} {T(2.75)},{V(-70)}", "blue", 3, s=4),
    path(f"M{T(2.75)},{V(-70)} Q{T(3.0)},{V(-82)} {T(3.3)},{V(-80)}", "blue", 3, s=5),
    path(f"M{T(3.3)},{V(-80)} Q{T(3.9)},{V(-78)} {T(4.5)},{V(-70)} L{T(5.3)},{V(-70)}", "blue", 3, s=6),
    pulse(T(1.85), V(40), 8, only="3"), pulse(T(3.3), V(-80), 8, only="5"),
    g(text(T(4.2), V(-80) + 22, "refractory period", 11, fill=C["purple"], weight="700"), s=5),
)
AP_CAPS = [
    "<b>Resting potential (−70 mV).</b> The <b>Na⁺/K⁺ pump</b> actively moves 3Na⁺ out for every 2K⁺ in. K⁺ diffuses back out through open (leak) channels; "
    "the membrane is much less permeable to Na⁺. So the inside is negative relative to the outside: the membrane is <b>polarised</b>.",
    "A stimulus opens some <b>sodium channels</b>. Na⁺ diffuses in down its electrochemical gradient and the membrane <b>depolarises</b>. "
    "If it reaches the <b>threshold (about −55 mV)</b>, voltage-gated Na⁺ channels open (all-or-nothing).",
    "<b>More voltage-gated Na⁺ channels open</b>: more Na⁺ floods in, which depolarises the membrane further (positive feedback) until the inside reaches <b>about +40 mV</b>.",
    "<b>Repolarisation:</b> Na⁺ channels close and <b>voltage-gated K⁺ channels open</b>. K⁺ diffuses out, so the potential falls.",
    "<b>Hyperpolarisation:</b> K⁺ channels are slow to close, so too much K⁺ leaves and the potential overshoots to about −80 mV. "
    "During the <b>refractory period</b> Na⁺ channels cannot open, so no new action potential can be generated.",
    "Channels return to their resting state and the <b>pump</b> restores the resting potential. Because of the refractory period, impulses are <b>discrete</b>, "
    "travel in <b>one direction</b> and have a <b>maximum frequency</b>.",
]

# ---------------------------------------------------------------- cholinergic synapse
SYN = svg(840, 430,
    path("M120,30 L120,170 Q120,215 170,215 L670,215 Q720,215 720,170 L720,30", "teal", 3, fill="#0ea5a4", fill_opacity=".08"),
    text(420, 45, "Presynaptic knob", 14, weight="700"),
    path("M100,300 L740,300", "purple", 4), text(420, 400, "Postsynaptic membrane", 14, weight="700"),
    text(780, 255, "synaptic|cleft", 11, cls="mu"),
    # AP arrives
    g(line(420, 0, 420, 70, "red", 4), text(470, 82, "action potential", 12, "start", fill=C["red"], weight="700"), only="1"),
    # Ca channels
    *[g(f'<rect x="{x - 14}" y="195" width="10" height="34" fill="{C["gold"]}"/><rect x="{x + 4}" y="195" width="10" height="34" fill="{C["gold"]}"/>') for x in (180, 660)],
    g(mover("M180,250 L180,140", "gold", 8, 1.4, "Ca"), mover("M660,250 L660,140", "gold", 8, 1.6, "Ca"), only="2"),
    # vesicles: at rest high, then fused
    *[g(circle(x, 110, 22, "blue"), *[f'<circle cx="{x + dx}" cy="{110 + dy}" r="3.5" fill="{C["green"]}"/>' for dx, dy in ((-8, -6), (6, -8), (0, 6), (9, 5), (-7, 8))], s="1-2", only=None) for x in (300, 420, 540)],
    *[g(path(f"M{x - 26},215 Q{x},180 {x + 26},215", "blue", 2.5), s=3) for x in (300, 420, 540)],
    # ACh diffusing
    *[g(mover(f"M{x},210 L{x + dx},285", "green", 4.5, 1.4 + i * 0.25), s=3, only="3 4") for i, (x, dx) in enumerate([(300, -20), (305, 25), (420, -15), (425, 20), (540, -25), (545, 15)])],
    # receptors
    *[g(f'<path d="M{x - 18},300 L{x - 18},280 L{x - 6},280 L{x - 6},300 M{x + 6},300 L{x + 6},280 L{x + 18},280 L{x + 18},300" stroke="{C["orange"]}" stroke-width="3" fill="none"/>', hl="4")
      for x in (280, 420, 560)],
    *[g(circle(x - 12, 285, 4, "green", fo=1), circle(x + 12, 285, 4, "green", fo=1), only="4") for x in (280, 420, 560)],
    g(*[mover(f"M{x},250 L{x},370", "orange", 8, 1.3, "Na") for x in (280, 420, 560)], only="4"),
    g(text(420, 350, "depolarisation → action potential if threshold reached", 13, fill=C["red"], weight="700"), only="4"),
    # AChE
    g(box(420, 262, 170, 30, "acetylcholinesterase", "red", 11), only="5"),
    g(text(420, 160, "choline + ethanoic acid diffuse back → ATP used to resynthesise ACh", 12, weight="700", fill=C["green"]),
      line(470, 245, 470, 180, "green"), only="5"),
)
SYN_CAPS = [
    "An <b>action potential</b> arrives at the presynaptic knob.",
    "It <b>depolarises</b> the knob membrane, opening <b>voltage-gated Ca²⁺ channels</b>. Ca²⁺ diffuses <b>into</b> the knob.",
    "Ca²⁺ causes <b>vesicles</b> of acetylcholine (ACh) to move to and <b>fuse with the presynaptic membrane</b>: ACh is released by <b>exocytosis</b> and diffuses across the cleft.",
    "ACh binds to <b>receptors</b> on the postsynaptic membrane, opening <b>Na⁺ channels</b>. Na⁺ diffuses in and depolarises the membrane; "
    "if enough Na⁺ enters to reach threshold (spatial or temporal summation), an action potential is generated.",
    "<b>Acetylcholinesterase</b> hydrolyses ACh into choline and ethanoic acid, which diffuse back and are taken up; <b>ATP</b> is used to resynthesise ACh. "
    "Removing ACh stops continuous stimulation. Transmission is <b>unidirectional</b> because ACh is released only from the presynaptic knob and its receptors are only on the postsynaptic membrane.",
]

# ---------------------------------------------------------------- cross-bridge cycle
def _actin(dx):
    beads = "".join(f'<circle cx="{60 + i * 34 + dx}" cy="90" r="16" fill="{C["red"]}" fill-opacity=".35" stroke="{C["red"]}"/>' for i in range(20))
    return beads


def _head(angle, bound, steps):
    # myosin head pivoting from a hinge at (380,190)
    x, y = polar(380, 190, 80, angle)
    col = C["purple"]
    hd = (f'<line x1="380" y1="190" x2="{x:.0f}" y2="{y:.0f}" stroke="{col}" stroke-width="10" stroke-linecap="round"/>'
          f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="22" ry="14" fill="{col}" fill-opacity=".8" transform="rotate({angle + 90} {x:.0f} {y:.0f})"/>')
    return g(hd, only=steps)


XB = svg(820, 330,
    text(410, 22, "Cross-bridge cycle (one myosin head)", 15, weight="700"),
    g(_actin(0), only="1 2 3"), g(_actin(-60), only="4 5 6"),
    text(40, 90, "actin", 13, "end", weight="700"),
    g(path("M50,70 C200,60 300,120 760,70", "blue", 5), text(770, 55, "tropomyosin", 12, "end", fill=C["blue"], weight="700"), only="1"),
    g(path("M50,48 C200,40 300,50 760,45", "blue", 5), only="2 3 4 5 6"),
    g(circle(300, 30, 13, "gold", "Ca", 10, fo=.8), circle(520, 28, 13, "gold", "Ca", 10, fo=.8), only="2"),
    '<rect x="160" y="190" width="520" height="34" rx="12" fill="#7c3aed" fill-opacity=".25" stroke="#7c3aed"/>', text(420, 245, "myosin filament", 13, weight="700"),
    _head(-60, False, "1 2"), _head(-80, True, "3"), _head(-125, True, "4"), _head(-125, False, "5"), _head(-60, False, "6"),
    g(text(560, 140, "ADP + Pᵢ on head", 12, "start", weight="700", fill=C["gold"]), only="1 2 3"),
    g(text(560, 140, "ADP + Pᵢ released", 12, "start", weight="700", fill=C["gold"]), line(600, 50, 600, 0, "gold"), only="4"),
    g(text(560, 140, "ATP binds → head detaches", 12, "start", weight="700", fill=C["green"]), only="5"),
    g(text(560, 140, "ATP → ADP + Pᵢ (ATPase)", 12, "start", weight="700", fill=C["green"]), text(560, 162, "head re-cocked", 12, "start", cls="mu"), only="6"),
    g(line(420, 300, 300, 300, "red", 3), text(360, 318, "actin pulled towards M line", 12, fill=C["red"], weight="700"), only="4"),
)
XB_CAPS = [
    "At rest, <b>tropomyosin</b> blocks the myosin-binding sites on actin. The myosin head already carries <b>ADP + Pᵢ</b>.",
    "An action potential spreads along the T-tubules; <b>Ca²⁺ is released from the sarcoplasmic reticulum</b>, binds (to troponin) and <b>moves tropomyosin</b>, exposing binding sites on actin.",
    "The myosin head <b>binds to actin</b>, forming an <b>actinomyosin cross-bridge</b>.",
    "The head <b>changes angle (power stroke)</b>, pulling the actin filament <b>towards the M line</b> (centre of the sarcomere); ADP and Pᵢ are released.",
    "A new <b>ATP binds</b> to the myosin head, which causes it to <b>detach</b> from actin.",
    "Ca²⁺ activates <b>ATPase</b>: ATP is hydrolysed, releasing energy that <b>returns the head</b> to its original position, ready to bind further along. The cycle repeats while Ca²⁺ and ATP are present.",
]

SARC = svg(820, 250,
    text(150, 20, "Relaxed", 14, weight="700"), text(560, 20, "Contracted", 14, weight="700"),
    *[g(line(x0, 40, x0, 200, "ink", 3, arrow=False), line(x0 + w, 40, x0 + w, 200, "ink", 3, arrow=False),
        *[f'<rect x="{x0}" y="{y}" width="{a}" height="8" fill="{C["red"]}" fill-opacity=".7"/><rect x="{x0 + w - a}" y="{y}" width="{a}" height="8" fill="{C["red"]}" fill-opacity=".7"/>' for y in (70, 150)],
        f'<rect x="{x0 + w / 2 - 80}" y="105" width="160" height="14" rx="4" fill="{C["purple"]}" fill-opacity=".7"/>',
        line(x0 + w / 2, 60, x0 + w / 2, 175, "ink", 1, arrow=False, dash="3 3"))
      for x0, w, a in ((20, 300, 110), (440, 240, 110))],
    text(500, 232, "I band shorter · H zone shorter · A band SAME", 13, "middle", "700", fill=C["green"]),
    text(170, 232, "Z line │ actin (red) │ myosin (purple) │ M line (dashed)", 12, cls="mu"),
)

DEEP = [
    dict(topic="nerve-impulses", title="The action potential, channel by channel",
         intro="Examiners want the <b>sequence of channels</b> and the <b>direction of ion movement</b> with the correct terms. Step through the animation: the graph on the right is drawn as each channel opens or closes.",
         blocks=[
             ("anim", "Generating an action potential", AP, AP_CAPS),
             ("h", "Why the resting potential is negative: the full argument"),
             ("steps", [
                 ("The pump sets up gradients", "3Na⁺ out, 2K⁺ in per ATP: more positive ions leave than enter, and it creates a high [Na⁺] outside and high [K⁺] inside."),
                 ("Permeability does the rest", "The membrane has many open K⁺ channels but most Na⁺ channels are closed, so K⁺ diffuses out faster than Na⁺ leaks in."),
                 ("Result", "The inside becomes negative relative to the outside: about −70 mV, maintained by the pump."),
             ]),
             ("h", "Speed of conduction"),
             ("table", ["Factor", "Effect", "Why"], [
                 ["Myelination", "Much faster", "Depolarisation occurs only at the <b>nodes of Ranvier</b>; the impulse jumps node to node (<b>saltatory conduction</b>), so fewer sections of membrane must depolarise."],
                 ["Axon diameter", "Wider is faster", "Less resistance to the flow of ions in the cytoplasm (and less ion leakage)."],
                 ["Temperature", "Faster up to about 40 °C", "Ions diffuse faster; respiration provides ATP for the pump faster. Too hot: channel and pump proteins denature."],
             ]),
             ("tip", "“All-or-nothing” does not mean every stimulus gives the same response: a <b>stronger stimulus gives a higher frequency</b> of action potentials, never a bigger one."),
             ("model", "Explain how a resting potential is maintained across an axon membrane.", 3, [
                 "Sodium–potassium pump actively transports 3Na⁺ out and 2K⁺ in (using ATP).",
                 "The membrane is more permeable to K⁺ (more K⁺ channels open) than to Na⁺.",
                 "So K⁺ diffuses out faster than Na⁺ diffuses in, making the inside negative relative to the outside.",
             ]),
             ("model", "Explain why the speed of conduction is faster in a myelinated axon.", 3, [
                 "Myelin is an electrical insulator, so depolarisation cannot occur where it is present.",
                 "Depolarisation / action potentials occur only at the nodes of Ranvier.",
                 "The impulse jumps from node to node (saltatory conduction), so fewer depolarisations are needed along the axon.",
             ]),
             ("pitfalls", [
                 "Saying the pump “pumps sodium in”. It moves Na⁺ <b>out</b>.",
                 "Writing that Na⁺ “moves in by active transport” during an action potential. It <b>diffuses</b> in through channels.",
                 "Saying impulses “jump” in unmyelinated axons, or calling the nodes “Schwann cells”.",
                 "Using “message” or “signal” instead of <b>action potential</b> or <b>impulse</b>.",
             ]),
             ("check", [
                 ("Why can't a second action potential be generated during the absolute refractory period?", "Voltage-gated Na⁺ channels are closed and cannot be opened (inactivated), so no Na⁺ can enter to depolarise."),
                 ("A drug blocks voltage-gated K⁺ channels. Predict its effect on the action potential.", "Repolarisation is slowed/prevented: the membrane stays depolarised longer, so the action potential is prolonged and fewer impulses can be sent."),
             ]),
         ]),
    dict(topic="synapses", title="Inside a cholinergic synapse",
         intro="Most synapse questions are about <b>ions and their channels in the right order</b>, and about <b>what a drug changes</b>. Use the animation to fix the sequence, then apply it.",
         blocks=[
             ("anim", "Transmission across a cholinergic synapse", SYN, SYN_CAPS),
             ("table", ["Drug or toxin acts by…", "Effect on the postsynaptic membrane"], [
                 ["Same shape as the transmitter (agonist), binds and opens channels", "More Na⁺ channels open, more depolarisation, more action potentials (e.g. nicotine)."],
                 ["Binding to receptors without opening them (antagonist)", "Fewer receptors for ACh, less Na⁺ entry, fewer or no action potentials (e.g. curare, α-bungarotoxin)."],
                 ["Inhibiting acetylcholinesterase", "ACh stays bound; Na⁺ channels stay open; continuous depolarisation (e.g. organophosphates)."],
                 ["Blocking Ca²⁺ channels in the knob", "No vesicle fusion, no ACh release, no transmission."],
             ]),
             ("h", "Inhibitory synapses"),
             ("p", "An inhibitory transmitter (e.g. GABA) opens <b>Cl⁻ channels</b> (Cl⁻ diffuses in) and/or <b>K⁺ channels</b> (K⁺ diffuses out). "
                   "The postsynaptic membrane is <b>hyperpolarised</b>, so more Na⁺ must enter to reach threshold and an action potential is less likely."),
             ("model", "Describe how the release of acetylcholine leads to an action potential in the postsynaptic neurone.", 4, [
                 "ACh diffuses across the synaptic cleft.",
                 "ACh binds to (complementary) receptors on the postsynaptic membrane.",
                 "Sodium ion channels open and Na⁺ diffuses into the postsynaptic neurone.",
                 "Depolarisation reaches threshold (by summation), so an action potential is generated.",
             ]),
             ("model", "Explain why transmission across a cholinergic synapse is unidirectional.", 2, [
                 "Vesicles containing ACh (and Ca²⁺ channels) are only in the presynaptic knob.",
                 "Receptors for ACh are only on the postsynaptic membrane.",
             ]),
             ("pitfalls", [
                 "Writing that Ca²⁺ moves “out of” the knob. It diffuses <b>in</b>.",
                 "Saying acetylcholine “enters the postsynaptic neurone”. It binds to receptors on the surface.",
                 "Forgetting the <b>ATP</b> used to resynthesise ACh, the reason fatigue can occur.",
             ]),
             ("check", [
                 ("Distinguish spatial and temporal summation.", "Spatial: several presynaptic neurones release transmitter together. Temporal: one presynaptic neurone releases transmitter repeatedly in quick succession. Either way the total Na⁺ entry reaches threshold."),
                 ("Why does the neuromuscular junction always produce a response, unlike many neurone–neurone synapses?", "It is always excitatory and releases enough ACh to depolarise the muscle membrane to threshold, so no summation is needed."),
             ]),
         ]),
    dict(topic="muscle", title="Sliding filaments and the cross-bridge cycle",
         intro="Full-marks answers name <b>both</b> roles of calcium (moving tropomyosin, activating ATPase) and <b>both</b> roles of ATP (detaching the head, re-cocking it).",
         blocks=[
             ("anim", "One turn of the cross-bridge cycle", XB, XB_CAPS),
             ("fig", SARC, "When a sarcomere contracts, actin slides between myosin: the <b>I band</b> and <b>H zone</b> shorten, Z lines move closer, and the <b>A band</b> (length of myosin) stays the same."),
             ("table", ["Feature", "Slow-twitch fibres", "Fast-twitch fibres"], [
                 ["Contraction", "Slower, longer (endurance, posture)", "Faster, powerful, short bursts"],
                 ["ATP source", "Aerobic respiration: many mitochondria, much myoglobin, rich capillary supply", "Anaerobic respiration / phosphocreatine: few mitochondria, more glycogen"],
                 ["Fatigue", "Fatigue-resistant", "Fatigue quickly (lactate)"],
             ]),
             ("tip", "Phosphocreatine regenerates ATP <b>anaerobically</b> by giving its phosphate to ADP, so it supports short bursts before glycolysis catches up."),
             ("model", "Describe the roles of calcium ions and ATP in the contraction of a myofibril.", 5, [
                 "Calcium ions diffuse into the myofibrils from the sarcoplasmic reticulum.",
                 "Calcium ions cause tropomyosin to move, exposing binding sites on actin.",
                 "Myosin heads attach to actin, forming cross-bridges.",
                 "Calcium ions activate ATPase, which hydrolyses ATP; energy is used to move the myosin head back (re-cock it).",
                 "ATP binding allows the myosin head to detach from actin, so it can attach further along and pull actin again.",
             ], "Every role of Ca²⁺ and ATP is stated as a cause and an effect; vague “ATP provides energy for contraction” gets nothing."),
             ("pitfalls", [
                 "Saying myosin moves or filaments shorten. <b>Filaments slide</b>; the sarcomere shortens.",
                 "Saying the A band shortens.",
                 "Writing that ATP is needed for the power stroke itself. The power stroke happens as ADP + Pᵢ are released; ATP is for detachment and resetting.",
             ]),
             ("check", [
                 ("Explain rigor mortis.", "After death no ATP is made, so myosin heads cannot detach from actin; cross-bridges stay fixed and muscles are stiff."),
                 ("In a contracted sarcomere the H zone has disappeared. What does that tell you?", "The actin filaments from both ends have slid in far enough to meet / overlap at the centre."),
             ]),
         ]),
]
