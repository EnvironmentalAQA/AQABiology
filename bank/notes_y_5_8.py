"""In-depth notes, topics 5–8."""
from bank.notes_y_1_4 import D

NOTES = [
    D("photosynthesis", [
        "Light-dependent reaction (thylakoid membranes): photoionisation of chlorophyll releases electrons; electrons pass along the electron transfer chain, releasing energy used to pump protons into the thylakoid space; protons diffuse back through ATP synthase (chemiosmosis), producing ATP; photolysis of water replaces electrons and produces oxygen and protons; NADP is reduced.",
        "Light-independent reaction (stroma, Calvin cycle): CO₂ combines with RuBP, catalysed by rubisco, forming two GP; GP reduced to TP using ATP and reduced NADP; some TP makes glucose and other organic molecules; most regenerates RuBP using ATP.",
        "Limiting factors: light intensity, CO₂ concentration, temperature. Growers increase these to maximise yield but balance cost.",
        "Required practical: chromatography of photosynthetic pigments; dehydrogenase activity with DCPIP in isolated chloroplasts.",
    ], ("Describe the light-independent reaction (5)", [
        "CO₂ combines with ribulose bisphosphate (RuBP), catalysed by rubisco.",
        "Produces two molecules of glycerate 3-phosphate (GP).",
        "GP reduced to triose phosphate (TP) using reduced NADP.",
        "Using energy from ATP.",
        "Some TP converted to glucose; most used to regenerate RuBP.",
    ])),
    D("respiration", [
        "Glycolysis (cytoplasm): glucose phosphorylated by 2 ATP, split into two triose phosphate, oxidised to pyruvate; net 2 ATP and 2 reduced NAD.",
        "Link reaction (mitochondrial matrix): pyruvate oxidised to acetate, CO₂ released, NAD reduced; acetate combines with coenzyme A to form acetyl coenzyme A.",
        "Krebs cycle: acetyl CoA combines with a 4C molecule to form 6C; series of oxidation–reduction reactions regenerates the 4C, producing ATP, reduced NAD and FAD, and CO₂.",
        "Oxidative phosphorylation (inner membrane): electrons from reduced NAD/FAD pass along the electron transfer chain; energy pumps protons into the intermembrane space; protons diffuse through ATP synthase; oxygen is the final electron acceptor, forming water.",
        "Anaerobic: pyruvate reduced to lactate (animals) or ethanol and CO₂ (plants, yeast), regenerating NAD so glycolysis continues.",
        "Respiratory substrates: lipids and proteins can be respired (glycerol, fatty acids and amino acids enter at different points).",
    ], ("Explain why oxygen is needed for the production of ATP in oxidative phosphorylation (3)", [
        "Oxygen is the final electron acceptor.",
        "Combines with electrons and protons to form water.",
        "Without it the electron transfer chain stops, so no proton gradient and no ATP from ATP synthase.",
    ])),
    D("energy-ecosystems", [
        "Biomass measured as dry mass or energy content (calorimetry). Gross primary production (GPP) minus respiratory losses (R) = net primary production (NPP).",
        "Net production of consumers: N = I − (F + R).",
        "Farming practices increase efficiency: reducing respiratory losses (restricting movement, warm environments), reducing feeding by other organisms (pesticides).",
    ]),
    D("nutrient-cycles", [
        "Nitrogen cycle: nitrogen fixation (Rhizobium in root nodules), ammonification (saprobionts), nitrification (nitrifying bacteria, aerobic), denitrification (anaerobic).",
        "Phosphorus cycle: weathering of rocks, uptake by plants, decomposition.",
        "Mycorrhizae increase surface area for water and mineral uptake.",
        "Fertilisers increase yield but leaching causes eutrophication.",
    ], ("Describe how nitrogen in dead organisms becomes available to plants (4)", [
        "Saprobionts decompose proteins, releasing ammonia (ammonification).",
        "Ammonium ions oxidised to nitrites by nitrifying bacteria.",
        "Nitrites oxidised to nitrates.",
        "Nitrates absorbed by plant roots by active transport.",
    ])),
    D("tropisms-taxes", [
        "Tropisms in plants: IAA moves to the shaded side of shoots, causing cell elongation and bending towards light. In roots, IAA inhibits elongation.",
        "Taxes (directional) and kineses (non-directional) in animals.",
    ]),
    D("receptors", [
        "Pacinian corpuscle: pressure deforms lamellae, opening stretch-mediated sodium channels, causing a generator potential.",
        "Rods (high sensitivity, low visual acuity, rhodopsin, many share one bipolar neurone – summation) and cones (high acuity, colour, each has its own bipolar neurone).",
    ]),
    D("heart-rate", [
        "SAN initiates wave of excitation; AVN delays it; Bundle of His and Purkyne tissue conduct it to the ventricle apex.",
        "Chemoreceptors and pressure receptors send impulses to the medulla, which increases or decreases heart rate via sympathetic or parasympathetic nerves.",
    ]),
    D("nerve-impulses", [
        "Resting potential: about −70 mV, maintained by the sodium–potassium pump and membrane permeability to potassium.",
        "Action potential: depolarisation (sodium channels open), repolarisation (potassium channels open), hyperpolarisation, refractory period.",
        "Speed: myelination (saltatory conduction), axon diameter, temperature.",
    ], ("Explain how an action potential is generated (4)", [
        "Stimulus causes sodium ion channels to open.",
        "Sodium ions diffuse into the axon, depolarising the membrane.",
        "If threshold is reached, more voltage-gated sodium channels open (positive feedback).",
        "Potential difference reaches about +40 mV.",
    ])),
    D("synapses", [
        "Action potential arrives at presynaptic knob; calcium ion channels open; calcium enters; vesicles fuse with membrane, releasing acetylcholine by exocytosis; it diffuses across the cleft and binds to receptors on the postsynaptic membrane; sodium channels open, depolarising; acetylcholinesterase breaks down ACh.",
        "Summation (spatial and temporal); inhibitory synapses.",
    ]),
    D("muscle", [
        "Sliding filament theory: calcium ions bind to troponin, moving tropomyosin to expose binding sites on actin; myosin heads attach (cross-bridges), power stroke, ATP detaches and recocks the head.",
        "Phosphocreatine regenerates ATP; slow and fast twitch fibres.",
    ]),
    D("homeostasis", [
        "Maintains a stable internal environment within restricted limits; negative feedback restores optimum; positive feedback amplifies change.",
    ]),
    D("blood-glucose", [
        "Insulin: binds receptors on liver and muscle cells, increasing glucose uptake (more channel proteins), activating glycogenesis. Glucagon: glycogenolysis and gluconeogenesis. Adrenaline also raises blood glucose via the second messenger model (cAMP).",
        "Type 1 diabetes: no insulin produced; Type 2: receptors less responsive.",
    ], ("Explain how glucagon raises blood glucose (4)", [
        "Glucagon binds to specific receptors on liver cells.",
        "Activates adenylate cyclase, producing cyclic AMP.",
        "cAMP activates protein kinase.",
        "Activates enzymes for glycogenolysis and gluconeogenesis.",
    ])),
    D("osmoregulation", [
        "Nephron: ultrafiltration (glomerulus), selective reabsorption (proximal convoluted tubule), loop of Henle (creates water potential gradient in medulla), collecting duct.",
        "ADH increases permeability of the collecting duct to water (aquaporins).",
    ]),
    D("inheritance", [
        "Monohybrid and dihybrid crosses, codominance, multiple alleles, sex linkage, autosomal linkage, epistasis; chi-squared test to compare observed and expected ratios.",
    ]),
    D("hardy-weinberg", [
        "p + q = 1 and p² + 2pq + q² = 1; assumptions: large population, random mating, no mutation, no migration, no selection.",
    ]),
    D("speciation", [
        "Allopatric (geographical isolation) and sympatric (reproductive isolation) speciation; genetic drift in small populations.",
    ]),
    D("populations-ecosystems", [
        "Carrying capacity, interspecific and intraspecific competition, predator–prey relationships; succession; conservation.",
    ]),
    D("gene-mutation", [
        "Substitution, addition, deletion, duplication, inversion, translocation; mutagenic agents increase mutation rate.",
    ]),
    D("stem-cells", [
        "Totipotent, pluripotent, multipotent, unipotent; induced pluripotent stem cells.",
    ]),
    D("gene-regulation", [
        "Transcription factors; oestrogen; epigenetics (methylation, acetylation); RNA interference (siRNA).",
    ]),
    D("cancer", [
        "Benign and malignant tumours; tumour suppressor genes and oncogenes; abnormal methylation; oestrogen and breast cancer.",
    ]),
    D("genome-projects", [
        "Sequencing genomes; proteome; uses in medicine and evolutionary relationships.",
    ]),
    D("recombinant-dna", [
        "Producing DNA fragments (reverse transcriptase, restriction endonucleases, gene machine); in vivo (vectors, plasmids) and in vitro (PCR) cloning.",
    ]),
    D("dna-probes", [
        "Labelled DNA probes and hybridisation to screen for alleles; genetic counselling; personalised medicine.",
    ]),
    D("fingerprinting", [
        "VNTRs; PCR, restriction enzymes, gel electrophoresis; uses in forensics, paternity, and determining genetic relationships.",
    ]),
]
