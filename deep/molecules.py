"""A* deep dives: protein synthesis, haemoglobin and the cardiac cycle (AQA 7402 topics 3 and 4)."""
from _svg import *

# ---------------------------------------------------------------- translation
CODONS = ["AUG", "GCU", "UUC", "AAG", "UAA"]
TRNA = [("UAC", "Met", "purple"), ("CGA", "Ala", "teal"), ("AAG", "Phe", "orange"), ("UUC", "Lys", "pink")]
CXS = [150 + 120 * i for i in range(5)]


def _trna(i, only):
    x = CXS[i]
    ac, aa, col = TRNA[i]
    return g(f'<path d="M{x - 34},238 L{x - 34},180 Q{x},150 {x + 34},180 L{x + 34},238 Z" fill="{C[col]}" fill-opacity=".22" stroke="{C[col]}" stroke-width="2"/>',
             text(x, 226, ac, 14, weight="700"), text(x, 196, "tRNA", 10, cls="mu"), only=only)


def _aa(i, x, y, only):
    _, aa, col = TRNA[i]
    return circle(x, y, 22, col, aa, 12, fo=.5, only=only)


TL = svg(820, 400,
    text(410, 20, "Translation at a ribosome (cytoplasm / rough ER)", 15, weight="700"),
    *[g(box(x, 280, 112, 34, c, "blue", 15, r=4, fo=.12), text(x, 310, f"codon {i + 1}", 10, cls="mu")) for i, (x, c) in enumerate(zip(CXS, CODONS))],
    text(40, 280, "5′", 14, weight="700"), text(790, 280, "3′", 14, weight="700"), text(40, 340, "mRNA", 13, "start", weight="700"),
    # ribosome positions
    *[g(f'<rect x="{CXS[i] - 72}" y="140" width="{CXS[1] - CXS[0] + 144}" height="200" rx="40" fill="{C["grey"]}" fill-opacity=".14" stroke="{C["grey"]}" stroke-width="2" stroke-dasharray="6 4"/>',
        text(CXS[i] + 60, 330, "ribosome", 11, cls="mu"), only=st) for i, st in ((0, "1 2 3"), (1, "4"), (2, "5"), (3, "6"))],
    _trna(0, "1 2 3"), _trna(1, "2 3 4"), _trna(2, "4 5"), _trna(3, "5 6"),
    _aa(0, CXS[0], 128, "1 2"), _aa(1, CXS[1], 128, "2"),
    # chain growing on the tRNA in the P site
    g(_aa(0, CXS[1] - 46, 100, None), _aa(1, CXS[1], 128, None), line(CXS[1] - 26, 108, CXS[1] - 20, 120, "ink", 3, arrow=False), only="3 4"),
    g(_aa(2, CXS[2], 128, None), only="4"),
    g(_aa(0, CXS[2] - 92, 72, None), _aa(1, CXS[2] - 46, 100, None), _aa(2, CXS[2], 128, None), _aa(3, CXS[3], 128, None), only="5"),
    g(*[_aa(i, 380 + 52 * i, 80, None) for i in range(4)], text(600, 80, "polypeptide released", 13, "start", weight="700", fill=C["green"]), only="6"),
    g(text(CXS[4], 220, "stop codon:|no tRNA", 12, weight="700", fill=C["red"]), only="6"),
    g(text(CXS[1] + 70, 72, "peptide bond (condensation)", 12, "start", weight="700", fill=C["gold"]), only="3"),
    g(text(CXS[0] - 10, 160, "tRNA leaves|to collect|another Met", 11, cls="mu"), mover(f"M{CXS[0]},200 L{CXS[0] - 80},120", "purple", 6, 2), only="4"),
)
TL_CAPS = [
    "mRNA leaves the nucleus through a nuclear pore and a <b>ribosome</b> attaches at the <b>start codon (AUG)</b>. A tRNA with the <b>complementary anticodon UAC</b> brings methionine.",
    "A second tRNA, anticodon <b>CGA</b>, binds to the next codon <b>GCU</b> by complementary base pairing. It carries alanine. The ribosome holds <b>two tRNAs</b> at a time.",
    "The amino acids are joined by a <b>peptide bond</b> in a <b>condensation reaction</b> (catalysed by the ribosome; ATP is needed in translation, e.g. to attach amino acids to tRNA).",
    "The ribosome <b>moves along one codon</b>. The first tRNA is released to pick up another methionine, and the next tRNA (anticodon AAG, phenylalanine) binds.",
    "The cycle repeats: each new amino acid is added to the growing chain as the ribosome moves along the mRNA.",
    "At a <b>stop codon</b> (UAA, UAG, UGA) no tRNA binds, so the <b>polypeptide is released</b>. It then folds (and may be modified in the Golgi) into its specific tertiary structure.",
]

# ---------------------------------------------------------------- oxygen dissociation curves
X0, Y0, X1, Y1 = 90, 330, 760, 40


def _curve(p50, n=2.7):
    pts = []
    for i in range(0, 141):
        p = i / 10
        s = p ** n / (p ** n + p50 ** n)
        pts.append((X0 + p / 14 * (X1 - X0), Y0 - s * (Y0 - Y1)))
    return "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)


ODC = svg(820, 400,
    line(X0 + 75, 24, X0 + 125, 80, "green", 1.5),
    axes(X0, Y0, X1, Y1, "partial pressure of oxygen / kPa", "% saturation of haemoglobin",
         [(X0 + k / 14 * (X1 - X0), str(k)) for k in range(0, 15, 2)], [(Y0 - k / 100 * (Y0 - Y1), str(k)) for k in range(0, 101, 20)]),
    path(_curve(2.4), "green", 3), path(_curve(3.5), "blue", 3.5), path(_curve(4.8), "red", 3),
    text(X0 + 40, 16, "left shift: higher affinity (fetal Hb, llama, lugworm)", 12, "start", fill=C["green"], weight="700"),
    text(X0 + 6.5 / 14 * (X1 - X0) + 12, 200, "right shift: Bohr effect|(more CO₂ / lower pH, exercise)", 12, "start", fill=C["red"], weight="700"),
    text(X0 + 12.4 / 14 * (X1 - X0), 130, "normal adult Hb", 12, fill=C["blue"], weight="700"),
    line(X0 + 4 / 14 * (X1 - X0), Y0, X0 + 4 / 14 * (X1 - X0), Y1 + 30, "ink", 1, arrow=False, dash="3 4"),
    text(X0 + 4 / 14 * (X1 - X0), Y1 + 18, "respiring tissue", 11, cls="mu"),
    line(X0 + 12 / 14 * (X1 - X0), Y0, X0 + 12 / 14 * (X1 - X0), Y1 + 40, "ink", 1, arrow=False, dash="3 4"),
    text(X0 + 12 / 14 * (X1 - X0), Y0 - 20, "lungs", 11, cls="mu"),
)

# ---------------------------------------------------------------- cardiac cycle
def tx(t):
    return 90 + t * 850


def py(p):
    return 340 - p * 17


AORTA = [(0, 10.6), (0.08, 10.2), (0.17, 10.0), (0.22, 13.5), (0.3, 15.8), (0.38, 14.5), (0.42, 13.0), (0.44, 12.4), (0.46, 13.2), (0.55, 12.4), (0.8, 10.6)]
VENT = [(0, 0.4), (0.1, 1.3), (0.12, 1.4), (0.14, 5), (0.17, 10.0), (0.22, 14.3), (0.28, 16.3), (0.36, 15.2), (0.42, 13.0), (0.47, 5.5), (0.5, 0.6), (0.6, 0.3), (0.8, 0.4)]
ATR = [(0, 0.5), (0.05, 1.3), (0.09, 1.6), (0.13, 0.5), (0.2, 0.6), (0.48, 1.1), (0.52, 0.6), (0.65, 0.6), (0.8, 0.5)]


def _pts(L):
    return [(tx(t), py(p)) for t, p in L]


def _cursor(t, label, only, color="gold"):
    return g(line(tx(t), 340, tx(t), 50, color, 2, arrow=False, dash="6 4"), text(tx(t) + 6, 44, label, 12, "start", weight="700", fill=C[color]), only=only)


CC = svg(820, 400,
    axes(90, 340, 770, 50, "time / s", "pressure / kPa", [(tx(t), f"{t:.1f}") for t in (0, 0.2, 0.4, 0.6, 0.8)], [(py(p), str(p)) for p in (0, 4, 8, 12, 16)]),
    '<rect x="%.0f" y="50" width="%.0f" height="290" fill="#f08c00" fill-opacity=".08" data-only="1"/>' % (tx(0), tx(0.1) - tx(0)),
    '<rect x="%.0f" y="50" width="%.0f" height="290" fill="#e03131" fill-opacity=".08" data-only="3"/>' % (tx(0.17), tx(0.42) - tx(0.17)),
    '<rect x="%.0f" y="50" width="%.0f" height="290" fill="#3b82f6" fill-opacity=".08" data-only="5"/>' % (tx(0.5), tx(0.8) - tx(0.5)),
    path(smooth(_pts(AORTA)), "red", 3), path(smooth(_pts(VENT)), "blue", 3), path(smooth(_pts(ATR)), "green", 3),
    text(tx(0.66), py(12.6), "aorta", 13, weight="700", fill=C["red"]), text(tx(0.31), py(17.4), "left ventricle", 13, weight="700", fill=C["blue"]),
    text(tx(0.68), py(1.6), "left atrium", 13, weight="700", fill=C["green"]),
    _cursor(0.05, "atria contract", "1", "orange"),
    _cursor(0.12, "AV valve closes", "2"), _cursor(0.17, "SL valve opens", "3"),
    _cursor(0.42, "SL valve closes", "4"), _cursor(0.5, "AV valve opens", "5"),
    pulse(tx(0.12), py(1.4), 9, only="2"), pulse(tx(0.17), py(10), 9, only="3"), pulse(tx(0.42), py(13), 9, only="4"), pulse(tx(0.5), py(0.6), 9, only="5"),
)
CC_CAPS = [
    "<b>Atrial systole:</b> the atria contract, atrial pressure rises slightly and blood is pushed through the open atrioventricular (AV) valves, topping up the ventricles.",
    "<b>Ventricular systole starts:</b> the ventricle contracts. As soon as <b>ventricular pressure exceeds atrial pressure</b>, the <b>AV valve closes</b> (preventing backflow into the atrium). "
    "Both valves are now shut, so pressure rises steeply with no change in volume.",
    "When <b>ventricular pressure exceeds aortic pressure</b>, the <b>semilunar (SL) valve opens</b> and blood is ejected into the aorta. Aortic pressure rises with the ventricle.",
    "The ventricle relaxes. When <b>ventricular pressure falls below aortic pressure</b>, the <b>SL valve closes</b>. The small bump in aortic pressure (dicrotic notch) is the elastic recoil of the aorta and the valve shutting.",
    "When <b>ventricular pressure falls below atrial pressure</b>, the <b>AV valve opens</b>; blood that has collected in the atrium flows passively into the ventricle (<b>diastole</b>). The aorta's elastic recoil keeps its pressure high.",
]

DEEP = [
    dict(topic="protein-synthesis", title="From gene to polypeptide, codon by codon",
         intro="Examiners award marks for <b>named molecules, named enzymes and where things happen</b>, plus the base-pairing rules. Step through translation, then test yourself on the data-style questions.",
         blocks=[
             ("h", "Transcription and splicing (in the nucleus)"),
             ("flow", ["DNA helicase breaks H bonds: the strands separate", "One strand is the template", "Free RNA nucleotides pair by complementary base pairing (A–U, T–A, C–G)",
                       "RNA polymerase joins them (phosphodiester bonds)", "Pre-mRNA made; RNA polymerase detaches at a stop sequence", "Splicing removes introns: mRNA"]),
             ("tip", "In prokaryotes there are <b>no introns</b>, so transcription makes mRNA directly and translation can begin while it is still being transcribed."),
             ("h", "Translation"),
             ("anim", "Building a polypeptide", TL, TL_CAPS),
             ("table", ["", "DNA", "mRNA", "tRNA"], [
                 ["Strands", "Double, helix", "Single, linear", "Single, folded (clover-leaf) with H bonds"],
                 ["Sugar / bases", "Deoxyribose; T", "Ribose; U", "Ribose; U"],
                 ["Key feature", "Genes, introns", "Codons", "Anticodon + amino acid binding site"],
                 ["Length", "Very long", "Short-ish (one gene)", "Short (a small number of nucleotides)"],
             ]),
             ("model", "Describe how a polypeptide is formed by translation of mRNA.", 6, [
                 "mRNA attaches to a ribosome (at the start codon).",
                 "tRNA anticodons bind to complementary codons on mRNA.",
                 "Each tRNA carries a specific amino acid (determined by its anticodon).",
                 "Two tRNAs bind at once, and their amino acids are joined by a peptide bond in a condensation reaction.",
                 "The ribosome moves along the mRNA to the next codon; the first tRNA is released.",
                 "This continues until a stop codon is reached and the polypeptide is released (ATP is used).",
             ]),
             ("model", "A DNA template strand has the base sequence TAC CGA AAG. Give the amino acid sequence, using Met = AUG, Ala = GCU, Phe = UUC.", 2, [
                 "mRNA = AUG GCU UUC (complementary to the template, U replaces T).",
                 "Met–Ala–Phe.",
             ], "The tRNA anticodons would be UAC, CGA, AAG: the same as the DNA template but with U for T. Spotting this pattern saves time in data questions."),
             ("pitfalls", [
                 "Saying tRNA “codes for” an amino acid. It <b>carries</b> a specific amino acid; mRNA codons code for it.",
                 "Saying ribosomes “read the DNA”. They translate <b>mRNA</b>.",
                 "Forgetting splicing in eukaryotes, or saying exons are removed.",
                 "Confusing a <b>codon</b> (mRNA) with an <b>anticodon</b> (tRNA) and a <b>triplet</b> (DNA).",
             ]),
             ("check", [
                 ("Why is a mutation in an intron usually harmless?", "Introns are removed by splicing, so the change is not in the mRNA and does not alter the amino acid sequence."),
                 ("Explain why the genetic code being degenerate reduces the effect of substitutions.", "Several codons code for the same amino acid, so a substitution may give a codon for the same amino acid (silent mutation)."),
                 ("pre-mRNA is 3600 nucleotides and the mRNA is 2400. How many amino acids in the polypeptide (ignoring the stop codon)?", "2400 ÷ 3 = 800 codons; 799 amino acids if the last codon is a stop codon, 800 if not counted. Show your working either way."),
             ]),
         ]),
    dict(topic="haemoglobin", title="Reading oxygen dissociation curves like an examiner",
         intro="Almost every haemoglobin question is a curve question. Learn to explain <b>shape</b>, <b>shift</b> and <b>advantage</b> in one connected chain.",
         blocks=[
             ("fig", ODC, "Oxygen dissociation curves. At the low partial pressures in respiring tissue, a right-shifted curve gives up much more oxygen."),
             ("steps", [
                 ("Why the curve is S-shaped", "At low pO₂ the first O₂ binds with difficulty because of Hb's shape. Binding changes the quaternary structure (<b>cooperative binding</b>), "
                                                "making it easier for the 2nd and 3rd O₂ to bind, so the curve becomes steep. The last site is harder to fill, so it levels off."),
                 ("What a right shift means", "Lower affinity: at the same pO₂ Hb is less saturated, so it <b>unloads more O₂</b> to respiring tissue."),
                 ("Why exercise shifts it right (Bohr effect)", "More respiration releases more CO₂; this lowers blood pH, which changes Hb's tertiary/quaternary shape, lowering its affinity for O₂."),
                 ("What a left shift means", "Higher affinity: Hb <b>loads O₂ at lower pO₂</b>. Useful where O₂ is scarce (fetus taking O₂ from maternal blood, high altitude, burrows, mud)."),
                 ("Small, active animals", "High metabolic rate and large SA:V lose heat fast; their Hb is right-shifted so O₂ is released easily for rapid respiration."),
             ]),
             ("tip", "Always quote numbers from the graph: “at 4 kPa, normal Hb is about 59% saturated but the right-shifted curve is about 38%, so about 20% more O₂ is released”. Data use is what separates A from A*."),
             ("model", "Explain the advantage of fetal haemoglobin having a dissociation curve to the left of adult haemoglobin.", 3, [
                 "Fetal Hb has a higher affinity for oxygen than adult Hb.",
                 "So it can load oxygen at the low partial pressure found in the placenta.",
                 "Oxygen therefore moves from the mother's (adult) Hb to fetal Hb.",
             ]),
             ("pitfalls", [
                 "Writing that CO₂ “binds to the oxygen site”. The lower pH changes Hb's shape.",
                 "Mixing up affinity and saturation: <b>affinity</b> is a property of Hb; <b>saturation</b> is how much O₂ it carries at a given pO₂.",
                 "Saying “haemoglobin releases oxygen easily” without linking it to respiring tissues and low pO₂.",
             ]),
             ("check", [
                 ("Why does a llama living at high altitude have a left-shifted curve?", "The air has a low pO₂, so higher-affinity Hb can still become highly saturated in the lungs."),
                 ("Carbon monoxide binds to haem more strongly than O₂. Explain why it is dangerous.", "It binds (almost irreversibly) to haem, so fewer sites carry O₂ and less O₂ is delivered for aerobic respiration."),
             ]),
         ]),
    dict(topic="circulation", title="The cardiac cycle: pressure drives valves",
         intro="Every valve opens or closes because of a <b>pressure difference</b>. If you can say which pressure is higher, you can explain any part of the graph.",
         blocks=[
             ("anim", "The cardiac cycle (left side of the heart)", CC, CC_CAPS),
             ("table", ["Event", "Pressure comparison", "Valve"], [
                 ["Ventricle starts contracting", "ventricle > atrium", "AV valve closes"],
                 ["Ejection", "ventricle > aorta", "SL valve opens"],
                 ["Ventricle relaxes", "ventricle < aorta", "SL valve closes"],
                 ["Filling", "ventricle < atrium", "AV valve opens"],
             ]),
             ("steps", [
                 ("Cardiac output", "Cardiac output = stroke volume × heart rate. E.g. 70 cm³ × 72 beats min⁻¹ = 5040 cm³ min⁻¹."),
                 ("Heart rate from a graph", "Find the time for one cycle (e.g. 0.8 s), then rate = 60 ÷ 0.8 = 75 beats per minute."),
                 ("Why the left ventricle wall is thicker", "It must generate higher pressure to pump blood all round the body (systemic circulation), against greater resistance."),
             ]),
             ("model", "Using the graph, explain why the semilunar valve opens at about 0.17 s.", 2, [
                 "Pressure in the ventricle rises above the pressure in the aorta.",
                 "The pressure difference pushes the valve open, so blood flows into the aorta.",
             ]),
             ("pitfalls", [
                 "Saying valves open or close “because the heart contracts”. Always state the <b>pressure comparison</b>.",
                 "Mixing up the AV and SL valves in a timing question.",
                 "Forgetting that ventricular volume does not change while both valves are closed.",
             ]),
             ("check", [
                 ("Between which times is the volume of blood in the left ventricle falling?", "From when the SL valve opens (about 0.17 s) to when it closes (about 0.42 s)."),
                 ("Why does aortic pressure never fall to zero?", "The aorta's elastic tissue recoils, maintaining pressure (and smoothing flow) while the ventricle relaxes."),
             ]),
         ]),
]
