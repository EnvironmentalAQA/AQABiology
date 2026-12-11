"""Top-up questions: Topic 5 (energy transfers) and Topic 6 (responses)."""
from gen.model import Q, P, M, T, C

QUESTIONS = [
    # ------------------------------------------------------------------ 3.5.1 photosynthesis
    Q("5-PHO-05", "photosynthesis", title="Chloroplast structure and the light-independent reaction",
      parts=[
          P("Explain how the structure of a chloroplast is adapted for photosynthesis.", 3,
            ["Thylakoid membranes / grana provide large surface area for light absorption / ETC;", "Photosystems / chlorophyll in thylakoid membranes;",
             "Stroma contains enzymes (rubisco) for the Calvin cycle / light-independent reaction;", "ATP synthase in thylakoid membrane;",
             "Contains DNA / ribosomes to make (some) proteins;"], d=2),
          P("Describe the role of reduced NADP in the light-independent reaction.", 2,
            ["Provides hydrogen / electrons / reduces;", "Glycerate 3-phosphate (GP) to triose phosphate (TP);"], d=2),
          P("A plant was transferred from light to darkness. Explain what happens to the concentration of ribulose bisphosphate (RuBP) in its chloroplasts.", 3,
            ["RuBP falls;", "No ATP / reduced NADP from the light-dependent reaction;", "So GP not converted to TP / RuBP not regenerated;",
             "RuBP still used (combining with {CO2});"], d=4),
      ]),
    # ------------------------------------------------------------------ 3.5.2 respiration
    Q("5-RES-04", "respiration", title="Anaerobic respiration and the respiratory substrate",
      parts=[
          P("Explain why anaerobic respiration in muscle produces lactate.", 3,
            ["No oxygen as final electron acceptor so ETC / oxidative phosphorylation stops;", "Pyruvate reduced to lactate (using reduced NAD);",
             "Regenerates NAD so glycolysis can continue (producing ATP);"], d=3),
          P("Give <b>one</b> difference between anaerobic respiration in yeast and in mammals.", 1,
            ["Yeast produces ethanol and {CO2}, mammals produce lactate;", "Yeast reaction is not reversible / lactate can be converted back;"], d=1),
          P("Explain why lipids release more energy per gram than carbohydrates when respired.", 2,
            ["Lipids contain more hydrogen (atoms per gram);", "More reduced NAD / FAD / more protons for oxidative phosphorylation, so more ATP;"], d=4),
      ]),
    # ------------------------------------------------------------------ 3.5.3 energy in ecosystems
    Q("5-ECO-03", "energy-ecosystems", title="Energy transfer between trophic levels",
      figs=[T(["Trophic level", "Energy / kJ m^-2 year^-1"],
              [["Producers (net primary production)", "21 000"], ["Primary consumers", "1 680"], ["Secondary consumers", "84"]], caption="Table 1")],
      parts=[
          P("Calculate the efficiency of energy transfer from primary to secondary consumers.", 1, ["5 (%);"], d=1, unit="%", answer="5"),
          P("Give <b>two</b> reasons why energy transfer between trophic levels is inefficient.", 2,
            ["Not all parts eaten;", "Not all digested / lost in faeces;", "Lost in excretion / urine;", "Lost as heat from respiration;"], d=1),
          P("Suggest why the efficiency of energy transfer from producers to herbivores is often lower than from herbivores to carnivores.", 2,
            ["Plant material has much cellulose / lignin which is hard to digest;", "Meat / animal tissue more digestible (higher protein) so more absorbed;"], d=3),
      ]),
    # ------------------------------------------------------------------ 3.5.4 nutrient cycles
    Q("5-NUT-03", "nutrient-cycles", title="Phosphorus and mycorrhizae",
      parts=[
          P("Describe the role of saprobionts in the phosphorus cycle.", 2,
            ["Secrete enzymes / extracellular digestion of dead matter / waste;", "Release phosphate ions (into soil);"], d=2),
          P("Explain how mycorrhizae help plants take up phosphate ions.", 2,
            ["(Fungal) hyphae increase surface area (for absorption);", "Act as an extension of root system / hold water and ions;"], d=2),
          P("Give <b>two</b> biological molecules in a plant that contain phosphorus.", 2,
            ["DNA / RNA / nucleotides;", "ATP / ADP;", "Phospholipids;", "NADP / RuBP / GP / TP;"], d=1),
      ]),
    # ------------------------------------------------------------------ 3.6.1.1 tropisms and taxes
    Q("6-TRO-03", "tropisms-taxes", title="Taxes, kineses and gravitropism",
      parts=[
          P("Woodlice move away from light. Is this a taxis or a kinesis? Explain your answer.", 2,
            ["Taxis;", "Directional response (towards / away from stimulus);"], d=1),
          P("In humid conditions woodlice move slowly and turn often; in dry conditions they move fast and turn less. Explain the advantage.", 2,
            ["Kinesis;", "Spend more time in humid conditions / reach humid areas so less water loss / desiccation;"], d=2),
          P("A seedling was placed on its side in the dark. Explain how IAA causes the root to bend downwards.", 3,
            ["IAA moves to the lower side;", "IAA inhibits cell elongation in roots;", "So upper side elongates more and root bends down;"], d=3),
      ]),
    # ------------------------------------------------------------------ 3.6.1.2 receptors
    Q("6-REC-03", "receptors", title="Visual acuity and sensitivity",
      parts=[
          P("Explain why rod cells give greater sensitivity to light than cone cells.", 3,
            ["Several rods connect to one bipolar neurone / retinal convergence;", "Spatial summation;",
             "So enough neurotransmitter / threshold reached in dim light;"], d=3),
          P("Explain why cone cells give higher visual acuity.", 2,
            ["Each cone connected to its own bipolar neurone;", "So separate impulses / brain can distinguish two close points;"], d=3),
          P("Explain why we cannot see colours in dim light.", 2,
            ["Cones need high light intensity / only rods respond;", "Rods have only one type of pigment / cannot distinguish wavelengths;"], d=2),
      ]),
    # ------------------------------------------------------------------ 3.6.1.3 heart rate
    Q("6-HR-02", "heart-rate", title="Myogenic stimulation",
      parts=[
          P("Explain what is meant by saying cardiac muscle is myogenic.", 1, ["Contraction is initiated within the muscle / without nervous stimulation;"], d=1),
          P("Describe how the heartbeat is coordinated from the sinoatrial node (SAN) to the ventricles.", 4,
            ["SAN sends wave of electrical activity across atria causing them to contract;", "Non-conducting tissue prevents wave reaching ventricles directly;",
             "AVN delays the impulse (so atria empty first);", "Bundle of His / Purkyne tissue conducts wave to apex / base of ventricles;",
             "Ventricles contract from the base upwards;"], d=2),
          P("Explain the importance of the delay at the atrioventricular node.", 1,
            ["Allows atria to empty / ventricles to fill before ventricles contract;"], d=2),
      ]),
    Q("6-HR-03", "heart-rate", title="Chemoreceptors and exercise",
      parts=[
          P("Explain how heart rate increases during exercise.", 5,
            ["More {CO2} produced, lowering blood pH;", "Detected by chemoreceptors in aorta / carotid arteries;",
             "Impulses sent to the cardiac / medulla centre;", "More impulses along sympathetic nerve;", "To SAN, which increases frequency of impulses;"], d=3, ext=True),
          P("A drug blocks the receptors for noradrenaline in the heart. Suggest the effect on heart rate during exercise.", 2,
            ["Heart rate would not increase (as much);", "Sympathetic stimulation / noradrenaline cannot act on SAN;"], d=3),
      ]),
    # ------------------------------------------------------------------ 3.6.2.1 nerve impulses
    Q("6-NER-03", "nerve-impulses", title="Refractory period and all-or-nothing",
      parts=[
          P("Explain what is meant by the all-or-nothing principle.", 2,
            ["If stimulus exceeds threshold an action potential is produced;", "Action potentials are always the same size / a bigger stimulus gives more frequent impulses;"], d=2),
          P("Explain how the refractory period limits the number of impulses per second.", 2,
            ["Sodium channels closed / cannot open so no new action potential;", "So there is a minimum time between impulses;"], d=3),
          P("The refractory period lasts 2.5 ms. Calculate the maximum frequency of impulses.", 1, ["400 (Hz / impulses per second);"], d=2, unit="Hz", answer="400"),
          P("Give <b>two</b> other functions of the refractory period.", 2,
            ["Impulses travel in one direction only;", "Discrete / separate impulses;"], d=2),
      ]),
    # ------------------------------------------------------------------ 3.6.2.2 synapses
    Q("6-SYN-03", "synapses", title="Neuromuscular junctions and drugs",
      parts=[
          P("Give <b>two</b> differences between a neuromuscular junction and a cholinergic synapse between two neurones.", 2,
            ["Neuromuscular junction is between neurone and muscle;", "Always excitatory;", "Postsynaptic membrane has clefts / folds with more receptors;",
             "Acetylcholinesterase stored in clefts;"], d=2),
          P("Organophosphate insecticides inhibit acetylcholinesterase. Explain why this causes muscle spasms.", 3,
            ["Acetylcholine not broken down;", "Remains bound to receptors / sodium channels remain open;", "Continuous depolarisation / action potentials so muscles keep contracting;"], d=3),
          P("Explain why synapses ensure that impulses travel in one direction only.", 2,
            ["Neurotransmitter only released from presynaptic neurone / vesicles only in presynaptic neurone;", "Receptors only on postsynaptic membrane;"], d=1),
      ]),
    # ------------------------------------------------------------------ 3.6.3 muscle
    Q("6-MUS-03", "muscle", title="Calcium ions and phosphocreatine",
      parts=[
          P("Describe the roles of calcium ions in muscle contraction.", 3,
            ["Released from sarcoplasmic reticulum;", "Bind to troponin;", "Tropomyosin moves / exposes binding sites on actin;",
             "Activate ATP hydrolase / myosin head ATPase;"], d=2),
          P("Describe the role of ATP in muscle contraction.", 2,
            ["Hydrolysis releases energy for power stroke / movement of myosin head;", "ATP binding causes myosin head to detach from actin;",
             "Active transport of calcium ions back into sarcoplasmic reticulum;"], d=2),
          P("Explain the role of phosphocreatine in muscle during intense exercise.", 2,
            ["Provides phosphate to regenerate ATP from ADP;", "Anaerobically / quickly / without oxygen;"], d=2),
      ]),
    # ------------------------------------------------------------------ 3.6.4.1 homeostasis
    Q("6-HOM-02", "homeostasis", title="Why homeostasis matters",
      parts=[
          P("Explain why it is important to keep blood glucose concentration within narrow limits.", 2,
            ["Glucose needed for respiration (too low, cells lack energy);", "Too high lowers water potential of blood so water leaves cells (by osmosis);"], d=2),
          P("Explain why it is important to maintain a stable core body temperature.", 2,
            ["Too high: enzymes denature / tertiary structure changes;", "Too low: less kinetic energy, fewer E–S complexes, slower reactions;"], d=2),
          P("Explain why having separate mechanisms to correct a rise and a fall in a factor gives more control.", 1,
            ["Each mechanism can act / response faster / greater degree of control (than one mechanism);"], d=3),
      ]),
    Q("6-HOM-03", "homeostasis", title="Negative and positive feedback",
      parts=[
          P("Distinguish between negative feedback and positive feedback.", 2,
            ["Negative feedback returns a factor to its normal / set level;", "Positive feedback causes further departure from the normal level;"], d=1),
          P("During an action potential, the opening of some sodium ion channels causes more to open. Explain why this is an example of positive feedback.", 2,
            ["Na^+ entry depolarises membrane;", "Which causes more (voltage-gated) Na^+ channels to open / greater depolarisation;"], d=3),
          P("Hypothermia can lead to a further fall in body temperature. Suggest why this is an example of positive feedback.", 2,
            ["Low temperature slows enzyme / metabolic reactions;", "So less heat produced (by respiration) and temperature falls further;"], d=4),
      ]),
    # ------------------------------------------------------------------ 3.6.4.2 blood glucose
    Q("6-GLU-03", "blood-glucose", title="Adrenaline and the second messenger model",
      parts=[
          P("Describe how adrenaline raises blood glucose concentration via the second messenger model.", 4,
            ["Adrenaline binds to receptor on liver cell membrane;", "Activates adenylate cyclase;", "ATP converted to cyclic AMP;",
             "cAMP activates protein kinase;", "Glycogenolysis / glycogen hydrolysed to glucose;"], d=3),
          P("Explain why adrenaline does not need to enter the cell to have its effect.", 1,
            ["Binds to receptor on surface / acts via second messenger;"], d=2),
          P("Name the process by which the liver makes glucose from glycerol and amino acids.", 1, ["Gluconeogenesis;"], d=1),
      ]),
    # ------------------------------------------------------------------ 3.6.4.3 osmoregulation
    Q("6-KID-03", "osmoregulation", title="Ultrafiltration and the loop of Henle",
      parts=[
          P("Describe how ultrafiltration takes place in the glomerulus.", 3,
            ["High hydrostatic pressure (in glomerulus);", "Afferent arteriole wider than efferent;",
             "Small molecules / water / glucose / urea forced out through basement membrane / podocytes;", "Proteins / cells too large to pass;"], d=2),
          P("Explain how the loop of Henle allows the kidney to reabsorb water.", 4,
            ["Ascending limb actively transports Na^+ / Cl^- out;", "Ascending limb impermeable to water;",
             "Lowers water potential of medulla / creates gradient;", "Water leaves descending limb / collecting duct by osmosis;",
             "Gradient increases down the medulla;"], d=3),
          P("Desert mammals have a long loop of Henle. Explain why.", 2,
            ["Longer loop gives greater Na^+ gradient / lower water potential in medulla;", "More water reabsorbed / more concentrated urine;"], d=2),
      ]),
]
