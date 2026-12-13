"""A* deep dives: respiration and photosynthesis (AQA 7402 topic 5)."""
from _svg import *

# ---------------------------------------------------------------- Krebs cycle animation
CX, CY, R = 540, 265, 140
P = {"oaa": polar(CX, CY, R, 180), "cit": polar(CX, CY, R, 270), "c5": polar(CX, CY, R, 0), "c4": polar(CX, CY, R, 90)}


def _out(ang, lines, s, color="red"):
    """Products leaving the cycle at angle `ang` (outside the circle)."""
    x0, y0 = polar(CX, CY, R + 6, ang)
    x1, y1 = polar(CX, CY, R + 58, ang)
    lab = "".join(text(x1 + (34 if math.cos(math.radians(ang)) > 0 else -34), y1 + (i - (len(lines) - 1) / 2) * 20, t, 14, weight="700",
                       fill=c) for i, (t, c) in enumerate(lines))
    return g(line(x0, y0, x1, y1, color), lab, s=s)


KREBS = svg(820, 470,
    # link reaction column
    text(120, 22, "Link reaction (matrix)", 15, weight="700"),
    box(120, 70, 150, 46, "Pyruvate (3C)", "blue", hl=1),
    g(text(120, 120, "from glycolysis, actively|transported into the matrix", 11, cls="mu"), s=1),
    g(line(120, 140, 120, 200), text(186, 160, "CO₂", 14, weight="700", fill=C["red"]),
      text(196, 182, "NAD → reduced NAD", 13, weight="700", fill=C["green"]), s=2),
    box(120, 225, 150, 46, "Acetate (2C)", "blue", s=2, hl=2),
    g(line(120, 250, 120, 300), text(52, 275, "+ CoA", 14, weight="700", fill=C["purple"]), s=3),
    box(120, 330, 160, 46, "Acetyl CoA (2C)", "purple", s=3, hl=3),
    g(path(f"M200,330 C300,330 330,180 {polar(CX, CY, R, 225)[0] - 8:.0f},{polar(CX, CY, R, 225)[1] + 4:.0f}", "purple", 2.5, arrow=True),
      text(260, 400, "CoA released|and reused", 12, cls="mu"), s=4),
    # the cycle
    text(CX, 22, "Krebs cycle (matrix)", 15, weight="700"),
    arc(CX, CY, R, 190, 260, "ink", s=4), arc(CX, CY, R, 280, 350, "ink", s=5),
    arc(CX, CY, R, 10, 80, "ink", s=6), arc(CX, CY, R, 100, 170, "ink", s=7),
    box(*P["oaa"], 128, 50, "4C|molecule", "teal", 13, hl="4 7"),
    box(*P["cit"], 118, 46, "6C molecule", "orange", 14, s=4, hl=4),
    box(*P["c5"], 92, 46, "5C", "orange", 15, s=5, hl=5),
    box(*P["c4"], 92, 46, "4C", "orange", 15, s=6, hl=6),
    _out(315, [("CO₂", C["red"]), ("red. NAD", C["green"])], 5),
    _out(45, [("CO₂", C["red"]), ("red. NAD", C["green"]), ("ATP", C["gold"])], 6),
    _out(135, [("red. FAD", C["green"]), ("red. NAD", C["green"])], 7),
    mover(f"M{CX - R},{CY} A{R},{R} 0 1 1 {CX + R},{CY} A{R},{R} 0 1 1 {CX - R},{CY}", "gold", 6, 6, s="4-7"),
    g(box(CX, CY, 150, 112, "", "gold", fo=0.1),
      text(CX, CY - 38, "Per glucose", 12, weight="700"),
      text(CX, CY - 16, "Link: 2 CO₂, 2 red. NAD", 11),
      text(CX, CY + 4, "Krebs: 4 CO₂,", 11),
      text(CX, CY + 22, "6 red. NAD, 2 red. FAD,", 11),
      text(CX, CY + 40, "2 ATP", 11), s=8),
)

KREBS_CAPS = [
    "<b>Pyruvate (3C)</b>, made in glycolysis in the cytoplasm, is actively transported into the <b>mitochondrial matrix</b>.",
    "<b>Link reaction:</b> pyruvate is <b>oxidised</b> to acetate. One carbon leaves as <b>CO₂</b> (decarboxylation) and hydrogen is removed, "
    "reducing <b>NAD to reduced NAD</b> (dehydrogenation).",
    "Acetate combines with <b>coenzyme A</b> to form <b>acetyl coenzyme A (2C)</b>, which carries the acetyl group into the cycle.",
    "Acetyl CoA (2C) combines with a <b>four-carbon (4C) molecule</b> to make a <b>six-carbon (6C) molecule</b>. Coenzyme A is released to collect another acetate.",
    "The 6C molecule is decarboxylated and dehydrogenated to a <b>5C</b> molecule: <b>CO₂</b> is lost and <b>NAD is reduced</b>.",
    "The 5C molecule is decarboxylated and dehydrogenated to a <b>4C</b> molecule: more CO₂ and reduced NAD, and one <b>ATP by substrate-level phosphorylation</b>.",
    "The 4C molecule is converted back into the 4C molecule that accepts acetyl CoA: <b>FAD and NAD are reduced</b>. The 4C acceptor is regenerated, so the cycle continues.",
    "Glucose makes <b>two pyruvate</b>, so double everything. The real prize is the <b>reduced coenzymes</b> (8 reduced NAD + 2 reduced FAD from link + Krebs) that feed oxidative phosphorylation.",
]

# ---------------------------------------------------------------- oxidative phosphorylation animation
MEM_Y = 230
OXPHOS = svg(820, 420,
    text(60, 40, "Intermembrane space", 15, "start", "700"), text(60, 380, "Matrix", 15, "start", "700"),
    '<rect x="40" y="200" width="740" height="60" rx="8" fill="#e8a33d" fill-opacity=".22" stroke="#e8a33d"/>',
    text(770, 230, "inner|membrane", 11, "end", cls="mu"),
    box(170, MEM_Y, 80, 90, "carrier", "blue", 14), box(330, MEM_Y, 80, 90, "carrier", "blue", 14), box(480, MEM_Y, 80, 90, "carrier", "blue", 14),
    g(box(660, MEM_Y, 70, 100, "", "purple"), text(660, MEM_Y, "ATP|synthase", 12, weight="700"), hl=6),
    # step 1: reduced NAD gives up H
    g(text(130, 330, "reduced NAD → NAD + H⁺ + e⁻", 14, weight="700", fill=C["green"]), line(150, 310, 165, 280, "green"), s=1, hl=1),
    # step 2: electrons along the chain
    g(path(f"M170,{MEM_Y} L330,{MEM_Y} L480,{MEM_Y}", "gold", 3, arrow=True, dash="6 5"),
      mover(f"M170,{MEM_Y} L330,{MEM_Y} L480,{MEM_Y}", "gold", 7, 3, "e⁻"), s=2),
    g(text(272, 298, "electrons lose|energy at each|carrier", 11, cls="mu"), s=2),
    # step 3: proton pumping
    g(*[g(line(x, 290, x, 150, "red", 2.5), mover(f"M{x},290 L{x},150", "red", 7, 2.2, "H⁺")) for x in (195, 355, 505)], s=3),
    g(*[circle(x, y, 10, "red", "H⁺", 10) for x, y in ((120, 90), (260, 70), (300, 120), (420, 80), (560, 100), (600, 60), (460, 130), (220, 130))], s=4),
    g(text(470, 30, "high H⁺ concentration (low pH): an electrochemical gradient", 13, weight="700", fill=C["red"]), s=4),
    # step 5: oxygen final acceptor
    g(text(520, 345, "½O₂ + 2H⁺ + 2e⁻ → H₂O", 14, weight="700", fill=C["teal"]), line(500, 280, 512, 328, "teal"), s=5, hl=5),
    # step 6: chemiosmosis through ATP synthase
    g(line(660, 120, 660, 330, "red", 3), mover("M660,110 L660,340", "red", 7, 1.8, "H⁺"),
      text(660, 370, "ADP + Pᵢ → ATP", 15, weight="700", fill=C["gold"]), s=6),
)

OXPHOS_CAPS = [
    "Reduced NAD (and FAD) from glycolysis, the link reaction and the Krebs cycle are <b>oxidised</b>: they release <b>hydrogen atoms</b>, which split into protons (H⁺) and electrons.",
    "Electrons pass along the <b>electron transfer chain</b>, a series of carriers in the inner membrane, in a series of <b>redox reactions</b>. They lose energy at each step.",
    "That energy is used to <b>actively pump protons</b> from the matrix into the <b>intermembrane space</b>.",
    "Protons build up in the intermembrane space: a <b>proton (electrochemical) gradient</b> across the inner membrane, which is impermeable to H⁺.",
    "<b>Oxygen is the final electron acceptor</b>: it combines with electrons and protons to form <b>water</b>. Without it the chain backs up, NAD is not regenerated and oxidative phosphorylation stops.",
    "Protons diffuse back into the matrix through <b>ATP synthase</b> (chemiosmosis). The flow drives the enzyme to make <b>ATP from ADP + Pᵢ</b>.",
]

# ---------------------------------------------------------------- Calvin cycle animation
CC = (420, 220)
CALVIN = svg(840, 440,
    text(420, 24, "Light-independent reaction (Calvin cycle): stroma", 15, weight="700"),
    arc(*CC, 150, 200, 330, "ink", s=2), arc(*CC, 150, 345, 75, "ink", s=3), arc(*CC, 150, 105, 175, "ink", s=5),
    box(*polar(*CC, 150, 190), 120, 50, "RuBP (5C)", "green", 14, hl="1 5"),
    box(*polar(*CC, 150, 338), 110, 46, "2 × GP (3C)", "orange", 14, s=2, hl=2),
    box(*polar(*CC, 150, 90), 110, 46, "2 × TP (3C)", "orange", 14, s=3, hl=3),
    g(text(70, 110, "CO₂", 18, weight="700", fill=C["red"]), line(95, 110, 255, 170, "red"),
      text(185, 122, "rubisco", 13, weight="700", fill=C["purple"]), s=1),
    g(text(705, 200, "ATP → ADP + Pᵢ", 14, weight="700", fill=C["gold"]),
      text(712, 225, "reduced NADP → NADP", 14, weight="700", fill=C["green"]),
      text(705, 250, "(reduction)", 12, cls="mu"), s=3),
    g(line(420, 395, 420, 430, "blue"), text(560, 425, "1 in 6 TP → glucose, amino acids, lipids", 13, weight="700", fill=C["blue"]), s=4),
    g(text(170, 360, "ATP → ADP + Pᵢ", 14, weight="700", fill=C["gold"]), text(170, 382, "(5 of every 6 TP regenerate RuBP)", 12, cls="mu"), s=5),
    mover(f"M{CC[0] - 150},{CC[1]} A150,150 0 1 1 {CC[0] + 150},{CC[1]} A150,150 0 1 1 {CC[0] - 150},{CC[1]}", "gold", 6, 7, s="2-5"),
)
CALVIN_CAPS = [
    "<b>CO₂</b> diffuses into the stroma and reacts with <b>ribulose bisphosphate (RuBP, 5C)</b>, catalysed by <b>rubisco</b>.",
    "The unstable 6C product splits at once into <b>two molecules of glycerate 3-phosphate (GP, 3C)</b>.",
    "GP is <b>reduced to triose phosphate (TP)</b> using <b>reduced NADP</b> and energy from <b>ATP</b>, both from the light-dependent reaction.",
    "Some TP leaves the cycle to make <b>glucose</b> (then sucrose, starch, cellulose), <b>amino acids</b> and <b>lipids</b> (glycerol and fatty acids).",
    "Most TP is used to <b>regenerate RuBP</b>, which uses more <b>ATP</b>. To make one hexose the cycle turns 6 times: 6 CO₂ fixed, 18 ATP and 12 reduced NADP used.",
]

DEEP = [
    dict(topic="respiration", title="Respiration, molecule by molecule",
         intro="Top answers track <b>where</b> each stage happens, <b>what is oxidised or reduced</b>, and <b>where every carbon and hydrogen goes</b>. "
               "Step through the two animations, then try the A*-style questions at the end.",
         blocks=[
             ("h", "1. The link reaction and Krebs cycle"),
             ("anim", "Link reaction and Krebs cycle (play, or use Back and Next)", KREBS, KREBS_CAPS),
             ("table", ["Stage", "Where", "CO₂ per glucose", "Reduced coenzymes per glucose", "ATP per glucose"], [
                 ["Glycolysis", "Cytoplasm", "0", "2 reduced NAD", "2 net (4 made, 2 used)"],
                 ["Link reaction", "Matrix", "2", "2 reduced NAD", "0"],
                 ["Krebs cycle", "Matrix", "4", "6 reduced NAD, 2 reduced FAD", "2 (substrate-level)"],
                 ["Oxidative phosphorylation", "Inner membrane (cristae)", "0", "all re-oxidised", "most of the ATP made"],
             ]),
             ("tip", "Use the verbs <b>decarboxylation</b> (CO₂ removed) and <b>dehydrogenation</b> (H removed, coenzyme reduced). "
                     "Saying “pyruvate is converted into acetyl CoA” scores little; saying “pyruvate is oxidised to acetate, with NAD reduced and CO₂ removed, "
                     "and acetate combines with coenzyme A” scores every marking point."),
             ("h", "2. Oxidative phosphorylation and chemiosmosis"),
             ("anim", "Electron transfer chain and ATP synthase", OXPHOS, OXPHOS_CAPS),
             ("steps", [
                 ("Why oxygen matters", "Oxygen accepts electrons at the end of the chain. With no oxygen, carriers stay reduced, so reduced NAD cannot be re-oxidised, "
                                        "the Krebs cycle and link reaction stop (no NAD), and only glycolysis can continue."),
                 ("Why anaerobic respiration exists", "Glycolysis needs NAD. Reducing pyruvate to <b>lactate</b> (animals) or to <b>ethanol + CO₂</b> (yeast, plants) "
                                                       "re-oxidises reduced NAD, so glycolysis keeps making 2 ATP per glucose."),
                 ("Why so little ATP without oxygen", "Most of the energy stays in lactate or ethanol, and no ATP is made by oxidative phosphorylation."),
                 ("Poisons and uncouplers", "Cyanide inhibits the final carrier, so the whole chain stops. An uncoupler makes the membrane leaky to H⁺: "
                                            "electrons still flow and oxygen is still used, but the gradient collapses, so less ATP is made and more energy is released as heat."),
             ]),
             ("model", "Explain why the rate of oxygen uptake by mitochondria falls when a respiratory inhibitor that blocks ATP synthase is added.", 4, [
                 "Protons cannot diffuse back through ATP synthase into the matrix.",
                 "So the proton concentration in the intermembrane space stays high / the gradient becomes steeper.",
                 "Proton pumping by the electron transfer chain is opposed / stops, so electron flow along the chain slows.",
                 "Fewer electrons reach oxygen (the final acceptor), so less oxygen is reduced to water and uptake falls.",
             ], "It links ATP synthase to proton flow, proton flow to the gradient, and the gradient back to electron flow and oxygen: a full causal chain, one mark per link."),
             ("model", "Suggest why a fat yields more ATP per gram than glucose when respired.", 2, [
                 "Fatty acids have more hydrogen atoms (C–H bonds) per gram.",
                 "So more reduced NAD / FAD is produced, giving more ATP by oxidative phosphorylation.",
             ]),
             ("pitfalls", [
                 "Writing that respiration “produces energy”. Energy is <b>released</b> and used to make ATP.",
                 "Putting the Krebs cycle on the cristae. Krebs and link are in the <b>matrix</b>; the electron transfer chain is on the <b>inner membrane</b>.",
                 "Saying oxygen “pulls” electrons. Say it is the <b>final electron acceptor</b> and forms water.",
                 "Saying protons are pumped “into the matrix”. They are pumped <b>out</b> into the intermembrane space and flow <b>back</b> through ATP synthase.",
                 "Forgetting that glucose gives <b>two</b> pyruvates, so the cycle turns twice.",
             ]),
             ("check", [
                 ("How many molecules of CO₂ are released from one glucose in aerobic respiration, and where?",
                  "Six: two in the link reaction and four in the Krebs cycle, all in the matrix."),
                 ("Why does respiring lactate back to pyruvate in the liver need oxygen?",
                  "Lactate is oxidised to pyruvate, reducing NAD; the reduced NAD must be re-oxidised by the electron transfer chain, with oxygen as the final acceptor."),
                 ("Name the four-carbon and six-carbon molecules of the Krebs cycle: do you need to?",
                  "No. The AQA specification only refers to a four-carbon molecule and a six-carbon molecule; names such as oxaloacetate and citrate are not required, and “4C” and “6C” score."),
             ]),
         ]),
    dict(topic="photosynthesis", title="Photosynthesis: following the energy and the carbon",
         intro="Full-marks answers keep the two stages linked: the light-dependent reaction makes <b>ATP and reduced NADP</b>, the Calvin cycle spends them. "
               "Watch the Calvin cycle turn, then practise the data-handling reasoning examiners reward.",
         blocks=[
             ("h", "1. The light-dependent reaction (thylakoid membranes)"),
             ("flow", ["Light absorbed by chlorophyll in photosystems", "Electrons excited to a higher energy level and lost (chlorophyll is oxidised)",
                       "Electrons pass along electron transfer chain", "Energy released pumps H⁺ into the thylakoid space",
                       "H⁺ diffuse back through ATP synthase: ATP made (photophosphorylation)", "Electrons + H⁺ reduce NADP"]),
             ("p", "<b>Photolysis:</b> light splits water, 2H₂O → 4H⁺ + 4e⁻ + O₂. The electrons <b>replace those lost from chlorophyll</b>, "
                   "the protons are used to reduce NADP, and oxygen is a by-product."),
             ("h", "2. The Calvin cycle (stroma)"),
             ("anim", "The Calvin cycle", CALVIN, CALVIN_CAPS),
             ("h", "3. Reasoning with changes: the A* skill"),
             ("table", ["Change", "GP", "RuBP", "Reason"], [
                 ["Light intensity falls", "rises", "falls", "Less ATP and reduced NADP, so GP is not reduced to TP (GP builds up) and less TP regenerates RuBP; RuBP is still used to fix CO₂."],
                 ["CO₂ concentration falls", "falls", "rises", "Less RuBP combines with CO₂ so less GP is made; RuBP is still regenerated from TP."],
                 ["Temperature well above optimum", "both fall over time", "", "Rubisco and other enzymes denature; stomata may close, reducing CO₂ uptake."],
             ]),
             ("tip", "In “explain the change in GP and RuBP” questions, always give <b>both halves</b>: what stops being made and what is still being used. "
                     "That second half is the mark most candidates miss."),
             ("model", "Describe how ATP is produced in the light-dependent reaction.", 5, [
                 "Light is absorbed by chlorophyll (in a photosystem) and excites electrons.",
                 "Electrons leave chlorophyll and pass along a chain of electron carriers in the thylakoid membrane.",
                 "Energy released as electrons pass along is used to pump protons into the thylakoid space.",
                 "This creates a proton gradient across the thylakoid membrane.",
                 "Protons diffuse back through ATP synthase, which makes ATP from ADP and Pᵢ (chemiosmosis / photophosphorylation).",
             ]),
             ("model", "Explain why the rate of photosynthesis does not keep increasing as light intensity increases.", 3, [
                 "At low intensity light is the limiting factor, so the rate rises with intensity.",
                 "At higher intensity another factor becomes limiting, such as CO₂ concentration or temperature.",
                 "For example, rubisco activity or RuBP availability limits CO₂ fixation, so extra ATP / reduced NADP cannot be used.",
             ]),
             ("pitfalls", [
                 "Writing that light “splits chlorophyll” or that photolysis makes ATP. Light splits <b>water</b>; ATP comes from chemiosmosis.",
                 "Saying NADP is “used” in the Calvin cycle. <b>Reduced</b> NADP is used and NADP returns to the thylakoids.",
                 "Calling TP glucose. Two TP molecules are needed for one hexose.",
                 "Forgetting rubisco is the enzyme that fixes CO₂ with RuBP.",
             ]),
             ("check", [
                 ("Why does a plant in the dark stop making GP even though it has RuBP and CO₂?",
                  "It doesn't straight away: GP is still made until RuBP runs out, because no ATP/reduced NADP means TP cannot be made to regenerate RuBP."),
                 ("Where do the electrons that reduce NADP ultimately come from?", "From water, by photolysis (via chlorophyll)."),
                 ("Six turns of the Calvin cycle make one hexose. How many ATP and reduced NADP does that use?",
                  "18 ATP (12 to reduce GP, 6 to regenerate RuBP) and 12 reduced NADP."),
             ]),
         ]),
]
