"""Extra revision notes for Topics 5 and 6, aimed at exam answers (merged into notes_5_8.py by build.py)."""
from gen.model import Note

W = "How to word it for the marks"

NOTES = [
    Note("photosynthesis", [
        ("The light-dependent reaction step by step", [
            "Light is absorbed by chlorophyll in the photosystems; electrons are <b>excited</b> to a higher energy level and leave the chlorophyll (<b>photoionisation</b>).",
            "The electrons pass along a chain of electron carriers in the thylakoid membrane in a series of <b>redox reactions</b>; energy released is used to pump <b>protons (H^+) into the thylakoid space</b>.",
            "Protons diffuse back into the stroma through <b>ATP synthase</b>, providing energy to make ATP from ADP + Pi (<b>chemiosmosis</b>, photophosphorylation).",
            "<b>Photolysis</b> of water: 2H_2O → 4H^+ + 4e^- + O_2. The electrons replace those lost from chlorophyll; the protons and electrons reduce <b>NADP</b> to reduced NADP.",
        ]),
        ("The Calvin cycle step by step", [
            "<b>CO_2 combines with ribulose bisphosphate (RuBP)</b>, catalysed by <b>rubisco</b>, producing two molecules of <b>glycerate 3-phosphate (GP)</b>.",
            "GP is <b>reduced</b> to <b>triose phosphate (TP)</b> using <b>reduced NADP</b> and energy from <b>ATP</b>.",
            "Some TP is converted to useful organic substances (glucose, amino acids, lipids); most is used to <b>regenerate RuBP</b>, which needs ATP.",
            "Predicting changes: in the dark, GP rises and RuBP falls (no ATP/reduced NADP to convert GP to TP, but RuBP still used). With low CO_2, RuBP rises and GP falls.",
        ]),
        (W, [
            "If the light-dependent reaction stops, say why the Calvin cycle stops: '<b>no ATP and no reduced NADP</b> are produced, so <b>GP cannot be reduced to TP</b>'. Name the products.",
            "Limiting factor answers: 'at low light intensity, <b>light intensity is the limiting factor</b> because the rate increases when light increases; on the plateau another factor such as CO_2 concentration or temperature is limiting'.",
            "Temperature: 'enzymes such as <b>rubisco</b> and ATP synthase have more kinetic energy; above the optimum they <b>denature</b>'.",
            "Chromatography: 'R_f = distance moved by pigment ÷ distance moved by solvent front'; different pigments absorb different wavelengths, so more light energy is absorbed.",
            "Dehydrogenase/DCPIP practical: 'DCPIP is an electron acceptor; it turns from blue to colourless as it is <b>reduced</b> by electrons from the light-dependent reaction'.",
        ]),
    ], keys=[("Photoionisation", "Light energy excites electrons in chlorophyll so they leave the molecule."), ("Photolysis", "Splitting of water using light energy."),
             ("Rubisco", "Enzyme that catalyses the reaction between CO_2 and RuBP."), ("Chemiosmosis", "Movement of protons down their gradient through ATP synthase, driving ATP synthesis.")],
       mistakes=["Confusing the Calvin cycle with the Krebs cycle.", "Saying light 'splits' chlorophyll or that oxygen comes from CO_2.",
                 "Explaining a stopped Calvin cycle by denaturation of rubisco instead of a lack of ATP and reduced NADP.",
                 "Linking fewer thylakoids to slower growth without saying 'less chlorophyll / less light absorbed'."]),

    Note("respiration", [
        ("Key numbers and places", [
            "Glycolysis (cytoplasm): glucose is phosphorylated using 2 ATP; split into two <b>triose phosphate</b>; oxidised to two <b>pyruvate</b>; net gain of <b>2 ATP</b> and <b>2 reduced NAD</b>.",
            "Link reaction (matrix): pyruvate is <b>oxidised</b> to acetate (CO_2 removed, NAD reduced); acetate + coenzyme A → <b>acetylcoenzyme A</b>.",
            "Krebs cycle (matrix): acetyl CoA (2C) + 4C molecule → 6C; series of redox reactions regenerates 4C, producing reduced NAD, reduced FAD, ATP by <b>substrate-level phosphorylation</b>, and CO_2.",
            "Oxidative phosphorylation (inner membrane): reduced NAD and FAD release electrons to the electron transfer chain; energy pumps protons into the <b>intermembrane space</b>; protons flow back through ATP synthase; <b>oxygen is the final electron acceptor</b>, combining with protons and electrons to form water.",
            "Anaerobic: pyruvate is reduced to <b>lactate</b> (animals) or <b>ethanol and CO_2</b> (plants, yeast), which <b>regenerates NAD</b> so glycolysis can continue producing 2 ATP.",
        ]),
        (W, [
            "Without oxygen: '<b>no final electron acceptor</b>, so the electron transfer chain stops; reduced NAD/FAD are not oxidised, so <b>NAD is not regenerated</b> for the Krebs cycle and link reaction; <b>only glycolysis</b> continues'.",
            "Why anaerobic respiration makes less ATP: 'only glycolysis happens, giving 2 ATP per glucose; no oxidative phosphorylation'.",
            "Respirometer: 'KOH/soda lime <b>absorbs CO_2</b>, so movement of the coloured liquid is due to <b>oxygen uptake</b>'. Control: same set-up with glass beads of the same volume; keep at constant temperature.",
            "Lipids and proteins: 'fatty acids → acetyl CoA (more hydrogen atoms, so more reduced NAD/FAD and more ATP per gram); amino acids are deaminated and enter the Krebs cycle'.",
            "Use the correct name: <b>glycogenesis</b> (glucose → glycogen), <b>glycogenolysis</b> (glycogen → glucose), <b>gluconeogenesis</b> (glucose from non-carbohydrates).",
        ]),
    ], keys=[("Substrate-level phosphorylation", "ATP made directly by transferring a phosphate from a substrate."), ("Oxidative phosphorylation", "ATP made using energy from electrons moving along the electron transfer chain."),
             ("Coenzyme", "A molecule (e.g. NAD, FAD, coenzyme A) that helps an enzyme by carrying atoms or groups.")],
       mistakes=["Saying ATP is made directly when pyruvate is converted to lactate.", "Saying anaerobic respiration 'produces energy without oxygen' without explaining NAD regeneration.",
                 "Writing the Krebs cycle or the link reaction in the cytoplasm.", "Repeating stem information (e.g. 'more succinic acid') instead of explaining it."]),

    Note("energy-ecosystems", [
        ("Calculations", [
            "<b>NPP = GPP – R</b>, where R is respiratory losses. N (net production of consumers) = I – (F + R), where I is chemical energy in ingested food and F is energy lost in faeces and urine.",
            "Efficiency of energy transfer = energy available after transfer ÷ energy available before transfer × 100.",
            "Units are often kJ m^-2 year^-1: always carry them through.",
        ]),
        (W, [
            "Biomass: 'the mass of <b>carbon</b> or the <b>dry mass</b> of tissue per given area per given time'. Dry it in an oven at about 80 °C to <b>constant mass</b> to remove all water.",
            "Why only ~10% passes on: 'energy is lost as <b>heat in respiration</b>; some parts are not eaten (roots, bones) or <b>not digested</b> (lost in faeces)'.",
            "Plants: 'not all light hits chlorophyll – some is reflected, transmitted or is the wrong wavelength; other factors limit photosynthesis'.",
            "Farming: '<b>simplifying food webs</b> (removing pests, weeds) so less energy goes to competitors; <b>reducing respiratory losses</b> in livestock (restricting movement, warm housing), so more energy goes into biomass'.",
            "NPP is low when light is low; if GPP equals respiration, NPP is zero.",
        ]),
    ], keys=[("GPP", "Chemical energy store in plant biomass in a given area or volume, per unit time."), ("NPP", "GPP minus respiratory losses: energy available for plant growth and to consumers.")],
       mistakes=["Treating biomass as the number or size of organisms.", "Forgetting 'dry' or 'carbon' when defining biomass.", "Leaving out units or time in productivity answers."]),

    Note("nutrient-cycles", [
        ("The microorganisms", [
            "<b>Saprobionts</b> secrete enzymes and absorb soluble products (extracellular digestion), releasing ammonium ions (<b>ammonification</b>) and phosphate ions.",
            "<b>Nitrifying bacteria</b> oxidise ammonium to nitrite, then nitrite to nitrate (aerobic, so ploughing and drainage help).",
            "<b>Nitrogen-fixing bacteria</b> (free-living or in root nodules of legumes) convert N_2 to ammonia/ammonium using nitrogenase.",
            "<b>Denitrifying bacteria</b> convert nitrate to N_2 in anaerobic (waterlogged) soils.",
            "<b>Mycorrhizae</b>: fungal hyphae associated with roots act as an extension of the root system, increasing surface area for uptake of water and ions (especially phosphate); the fungus receives carbohydrates.",
        ]),
        ("Eutrophication", [
            "Fertiliser <b>leaches</b> into water → nitrate concentration rises → algal growth (bloom) → algae block light → plants below die → <b>saprobionts</b> decompose dead matter and respire aerobically → <b>oxygen</b> concentration falls → fish and other aerobic organisms die.",
        ]),
        (W, [
            "Why nitrogen is needed: 'to make <b>proteins/amino acids</b>, <b>DNA/RNA</b> (bases), <b>ATP</b>, NAD, chlorophyll'. Phosphorus: 'DNA, RNA, ATP, phospholipids'.",
            "Natural vs artificial fertilisers: 'natural (manure) are released slowly by decomposition; artificial are soluble and immediately available but more likely to <b>leach</b>'.",
            "Name the group of bacteria and the process; marks are often lost by saying 'bacteria convert it'.",
        ]),
    ], keys=[("Saprobiont", "Organism that feeds on dead matter by extracellular digestion."), ("Leaching", "Washing of soluble ions out of soil into rivers and lakes."),
             ("Ammonification", "Production of ammonia/ammonium from organic nitrogen compounds by saprobionts.")],
       mistakes=["Saying fish die because algae use up oxygen – it is mainly the respiration of saprobionts decomposing dead plants.", "Mixing up nitrification and nitrogen fixation."]),

    Note("tropisms-taxes", [
        ("IAA in shoots and roots", [
            "In shoots, IAA is made in the tip and diffuses down; in unilateral light it moves to the <b>shaded side</b>, where it causes <b>cell elongation</b>, so the shoot bends <b>towards</b> light.",
            "In roots, IAA <b>inhibits</b> cell elongation; it accumulates on the <b>lower side</b> (gravity), so the upper side grows faster and the root bends <b>down</b>.",
            "In experiments, tips are removed to remove the <b>source of IAA</b>, so the effect of added IAA can be measured.",
        ]),
        (W, [
            "Tropism: 'a <b>growth</b> response of a plant to a <b>directional</b> stimulus'.",
            "Taxis: 'a <b>directional</b> movement response <b>towards or away from</b> a stimulus'. Kinesis: '<b>non-directional</b>; the <b>rate</b> of movement or turning changes with the intensity of the stimulus'.",
            "Explaining survival value: 'moving to a damp, dark area <b>reduces water loss</b> / <b>avoids predators</b>' (woodlice).",
            "Choice chamber: control temperature and light, allow time to settle, use several animals and repeats; handle animals carefully and return them to their habitat.",
        ]),
    ], keys=[("IAA", "Indoleacetic acid – a plant growth factor (auxin) that controls cell elongation."), ("Kinesis", "Non-directional change in speed of movement or turning in response to a stimulus.")],
       mistakes=["Saying 'the tip contains IAA' without explaining why removing it matters.", "Saying light destroys IAA.", "Describing a trend in the data when the question asks for explanation (or vice versa)."]),

    Note("receptors", [
        ("Comparing rods and cones", [
            "<b>Rods</b>: one pigment (rhodopsin); many rods connect to <b>one bipolar neurone</b> (retinal convergence), so <b>spatial summation</b> of generator potentials can reach threshold in dim light – high sensitivity but <b>low visual acuity</b>; black and white only.",
            "<b>Cones</b>: three types (red, green, blue-sensitive iodopsin); each cone has its own bipolar neurone, so each sends separate impulses – <b>high visual acuity</b> but low sensitivity; colour vision.",
            "Cones are concentrated in the fovea; rods across the rest of the retina.",
        ]),
        (W, [
            "Pacinian corpuscle: '<b>pressure deforms the lamellae</b> and <b>stretch-mediated sodium ion channels</b> in the neurone membrane; channels <b>open</b>; <b>Na^+ diffuses in</b>; a <b>generator potential</b> is produced; if it reaches <b>threshold</b> an action potential is sent'.",
            "Receptors are <b>specific</b> to one type of stimulus; they act as <b>transducers</b>, converting stimulus energy into a generator potential.",
            "Rods: 'several rods <b>share one bipolar neurone</b>, so their generator potentials <b>combine</b> to exceed threshold'. Cones: 'each cone has its <b>own</b> neurone, so light from two close points gives <b>separate</b> impulses to the brain'.",
        ]),
    ], keys=[("Generator potential", "Depolarisation of a receptor cell membrane in response to a stimulus."), ("Visual acuity", "Ability to distinguish between points close together.")],
       mistakes=["Writing 'messages' or 'signals' instead of 'action potentials' or 'impulses'.", "Saying sodium channels open without saying sodium ions then enter and depolarise."]),

    Note("heart-rate", [
        (W, [
            "Myogenic: 'heart muscle <b>contracts without nervous stimulation</b>'.",
            "Sequence: '<b>SAN</b> sends a wave of electrical activity across the atria → atria contract → <b>non-conducting tissue</b> stops it reaching the ventricles directly → <b>AVN</b> delays it so the atria empty → <b>bundle of His</b> → <b>Purkyne tissue</b> in ventricle walls → ventricles contract <b>from the apex upwards</b>'.",
            "Control: '<b>chemoreceptors</b> (aorta, carotid arteries, medulla) detect a rise in CO_2 / fall in pH; <b>baroreceptors</b> detect blood pressure; impulses go to the <b>cardiac centre in the medulla oblongata</b>; more impulses along the <b>sympathetic</b> nerve to the SAN increase rate; <b>parasympathetic</b> (vagus) impulses decrease it'.",
            "Be careful with direction: impulses go <b>to</b> the SAN from the medulla.",
            "Why the AVN delay matters: 'allows the atria to empty completely before the ventricles contract'.",
        ]),
    ], keys=[("SAN", "Sinoatrial node – the pacemaker in the wall of the right atrium."), ("Medulla oblongata", "Region of the brain containing the centre that controls heart rate.")],
       mistakes=["Mixing up the roles of chemoreceptors and baroreceptors.", "Describing impulses from the SAN instead of to the SAN.", "Making an arithmetic slip when converting beat time to beats per minute."]),

    Note("nerve-impulses", [
        ("The ions and channels in order", [
            "Resting potential: the <b>sodium–potassium pump</b> actively moves 3 Na^+ out and 2 K^+ in; the membrane is more permeable to K^+, which diffuses out; the inside is negative (about –70 mV).",
            "Depolarisation: stimulus opens <b>voltage-gated Na^+ channels</b>; Na^+ diffuses in; if <b>threshold</b> is reached more channels open (positive feedback) and the potential rises to about +40 mV.",
            "Repolarisation: Na^+ channels close; <b>voltage-gated K^+ channels</b> open; K^+ diffuses out. Hyperpolarisation: K^+ channels are slow to close, so the potential overshoots.",
            "<b>Refractory period</b>: Na^+ channels cannot reopen, so action potentials are <b>discrete</b>, travel in <b>one direction</b>, and there is a <b>maximum frequency</b>.",
        ]),
        (W, [
            "'<b>All-or-nothing</b>': if threshold is reached an action potential of the same size is always produced; a bigger stimulus increases the <b>frequency</b> of action potentials, not their size.",
            "Myelination: 'myelin is an <b>electrical insulator</b>; depolarisation only occurs at the <b>nodes of Ranvier</b>; the impulse <b>jumps</b> from node to node (<b>saltatory conduction</b>), so conduction is faster'. Damaged myelin → slower impulses.",
            "Axon diameter: 'wider → less resistance to the flow of ions → faster'. Temperature: 'faster diffusion of ions; more energy for active transport' (until proteins denature).",
            "Explain each step: 'Na^+ channels open → <b>Na^+ ions diffuse in</b> → depolarisation'.",
        ]),
    ], keys=[("Threshold", "The potential difference that must be reached for an action potential to be produced."), ("Saltatory conduction", "Action potential jumps between nodes of Ranvier in a myelinated axon.")],
       mistakes=["Saying channels open but not that ions move through them.", "Saying stronger stimuli give 'bigger' action potentials.", "Calling the sodium–potassium pump a channel."]),

    Note("synapses", [
        (W, [
            "Cholinergic synapse sequence: '<b>action potential</b> arrives at the presynaptic knob → <b>Ca^2+ channels open</b> and calcium ions diffuse in → <b>vesicles</b> move to and fuse with the presynaptic membrane → <b>acetylcholine</b> released by <b>exocytosis</b> → diffuses across the cleft → binds to <b>receptors on the postsynaptic membrane</b> → Na^+ channels open, Na^+ diffuses in → depolarisation → if threshold reached, action potential'.",
            "'<b>Acetylcholinesterase</b> hydrolyses acetylcholine into choline and ethanoic acid, which are reabsorbed into the presynaptic neurone and recycled' – stops continuous stimulation.",
            "Unidirectional: 'neurotransmitter is only released from the <b>presynaptic</b> neurone and <b>receptors are only on the postsynaptic</b> membrane'.",
            "Summation: '<b>spatial</b> – several presynaptic neurones release neurotransmitter onto one postsynaptic neurone; <b>temporal</b> – one presynaptic neurone releases neurotransmitter many times in quick succession; together enough neurotransmitter to reach threshold'.",
            "Inhibitory synapses: neurotransmitter opens <b>Cl^- channels</b> (and K^+ channels), so Cl^- diffuses in and K^+ out, <b>hyperpolarising</b> the membrane; more depolarisation needed to reach threshold.",
            "Drugs: say whether the drug mimics the neurotransmitter (binds to receptors), blocks receptors, or inhibits the enzyme (more neurotransmitter remains in the cleft).",
        ]),
    ], keys=[("Neuromuscular junction", "Synapse between a motor neurone and a muscle fibre; always excitatory."), ("Acetylcholinesterase", "Enzyme that hydrolyses acetylcholine in the synaptic cleft.")],
       mistakes=["Saying receptors bind 'to the synapse' without naming the postsynaptic membrane.", "Thinking only postsynaptic neurones have sodium channels.",
                 "Confusing temporal summation with spatial summation, saltatory conduction or all-or-nothing."]),

    Note("muscle", [
        (W, [
            "Sequence: 'action potential reaches the muscle → spreads along the <b>sarcolemma</b> and down <b>T-tubules</b> → <b>sarcoplasmic reticulum releases Ca^2+</b> → Ca^2+ binds to <b>troponin</b>, which moves <b>tropomyosin</b> → <b>myosin binding sites on actin are exposed</b> → myosin heads bind, forming <b>actinomyosin cross-bridges</b> → heads flex (power stroke), pulling actin towards the centre of the sarcomere (ADP released) → <b>ATP</b> binds and myosin detaches → <b>ATP hydrolysis</b> (ATPase activated by Ca^2+) returns the head to its original position → repeat'.",
            "Bands: during contraction the <b>I band and H zone get shorter</b>, the <b>A band stays the same</b>, the sarcomere shortens – because filaments slide, not shorten.",
            "Phosphocreatine: 'provides <b>phosphate to regenerate ATP</b> from ADP anaerobically, for short bursts of activity'.",
            "Slow-twitch: many mitochondria, myoglobin, rich blood supply – aerobic, for endurance. Fast-twitch: more glycogen and phosphocreatine, thicker myosin filaments – anaerobic, powerful but fatigue quickly.",
        ]),
    ], keys=[("Sarcomere", "Unit of a myofibril between two Z lines."), ("Tropomyosin", "Protein that blocks the myosin binding sites on actin when the muscle is relaxed.")],
       mistakes=["Saying actin or myosin filaments contract/shorten.", "Saying ATP is needed to form the cross-bridge (it is needed to break it and re-cock the head).",
                 "Not reading values correctly from a logarithmic scale in data questions."]),

    Note("homeostasis", [
        ("Why it matters", [
            "<b>Temperature and pH</b>: keep enzymes near their optimum so they are not denatured and reactions occur at a suitable rate.",
            "<b>Blood glucose</b>: enough glucose for respiration; too high lowers the water potential of blood so water leaves cells by osmosis (dehydration); too low means cells cannot respire.",
            "<b>Water potential of blood</b>: prevents cells shrinking or bursting by osmosis.",
        ]),
        (W, [
            "Negative feedback: 'a change from the <b>optimum/normal level</b> is detected by <b>receptors</b> and the effectors bring about a response that <b>returns it to the optimum</b>'.",
            "'Separate mechanisms that cause opposite changes give <b>greater control</b> over the level' (e.g. insulin and glucagon).",
            "Positive feedback: 'a change causes a further change in the same direction' (e.g. Na^+ channels opening during depolarisation).",
        ]),
    ], keys=[("Negative feedback", "Response that reverses a change and returns a factor to its normal level."), ("Positive feedback", "Response that increases the original change.")],
       mistakes=["Calling any response 'homeostasis' without saying the level returns to normal."]),

    Note("blood-glucose", [
        ("The second messenger model", [
            "Adrenaline or glucagon (first messenger) binds to a <b>specific receptor</b> on the liver cell membrane → activates <b>adenylate cyclase</b> → converts ATP to <b>cyclic AMP</b> (second messenger) → activates <b>protein kinase A</b> → activates enzymes that hydrolyse glycogen to glucose (glycogenolysis).",
        ]),
        (W, [
            "Insulin: 'binds to <b>receptors</b> on cell-surface membranes → <b>more GLUT4 channel proteins</b> inserted into membranes (vesicles fuse) → more glucose taken up by facilitated diffusion; <b>activates enzymes</b> that convert glucose to glycogen (<b>glycogenesis</b>); increases respiration of glucose'.",
            "Glucagon: 'binds to receptors on liver cells → activates enzymes for <b>glycogenolysis</b> (glycogen → glucose) and <b>gluconeogenesis</b> (glucose from amino acids/glycerol)'. Glucagon <b>activates</b> enzymes; it does not 'produce' them.",
            "Type I diabetes: 'body does not produce insulin (immune system attacks β cells)' – treated with insulin injections. Type II: 'receptors on cells lose responsiveness to insulin / less insulin made' – treated by <b>diet and exercise</b>, then drugs.",
            "Calibration curve practical: make known glucose concentrations, measure with a colorimeter after Benedict's or glucose oxidase test, read the unknown from the curve.",
        ]),
    ], keys=[("Glycogenolysis", "Hydrolysis of glycogen to glucose."), ("Gluconeogenesis", "Making glucose from non-carbohydrate sources."), ("Glycogenesis", "Converting glucose to glycogen."),
             ("Cyclic AMP", "Second messenger that activates protein kinase inside cells.")],
       mistakes=["Writing 'glycolysis' or 'glucogenesis' instead of glycogenesis or glycogenolysis.", "Defining gluconeogenesis as glycogen to glucose.",
                 "Saying insulin binds to an 'active site' – it binds to a receptor."]),

    Note("osmoregulation", [
        ("The loop of Henle and why it matters", [
            "The <b>ascending limb</b> actively transports Na^+ (and Cl^-) out into the medulla; it is <b>impermeable to water</b>. This lowers the water potential of the <b>medulla</b>.",
            "Water moves out of the <b>descending limb</b> (permeable) by osmosis; the filtrate becomes more concentrated at the bottom of the loop.",
            "Water moves out of the <b>collecting duct</b> by osmosis into the medulla and then into blood capillaries; the longer the loop, the lower the medulla's water potential and the more water reabsorbed (desert animals).",
        ]),
        (W, [
            "Ultrafiltration: 'high <b>hydrostatic pressure</b> in the glomerulus (afferent arteriole wider than efferent) forces small molecules (water, glucose, urea, ions) through the <b>basement membrane</b> into the Bowman's capsule; proteins and cells are too large'.",
            "Selective reabsorption in the PCT: 'glucose is reabsorbed by <b>co-transport with Na^+</b>; microvilli give a large surface area; many mitochondria supply ATP for active transport'.",
            "ADH: 'low water potential of blood detected by <b>osmoreceptors in the hypothalamus</b> → <b>posterior pituitary</b> releases more ADH → ADH binds to receptors on collecting duct cells → <b>aquaporins</b> inserted into the <b>cell-surface membrane</b> → more water reabsorbed by osmosis → small volume of concentrated urine'.",
            "Say 'water' moves by osmosis, not 'fluid' or 'filtrate'.",
        ]),
    ], keys=[("Aquaporin", "Channel protein that allows water to cross a membrane."), ("Osmoreceptor", "Receptor in the hypothalamus that detects changes in the water potential of blood.")],
       mistakes=["Saying the ascending limb is permeable to water.", "Giving effects of more ADH when asked about less ADH (read carefully).",
                 "Mentioning aquaporins without saying they are added to the membrane."]),
]
