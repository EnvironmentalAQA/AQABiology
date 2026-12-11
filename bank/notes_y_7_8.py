"""More depth for topics 6–8: mechanisms in full and mark-scheme model answers."""
from bank.notes_y_1_4 import D

NOTES = [
    D("muscle", [
        "Structure: myofibrils made of sarcomeres; I band (actin only), A band (myosin, overlapping actin), H zone (myosin only), Z lines. During contraction, I band and H zone shorten; A band stays the same.",
        "Neuromuscular junction: acetylcholine causes depolarisation of the sarcolemma, which spreads down T-tubules; sarcoplasmic reticulum releases calcium ions.",
        "Slow-twitch fibres: many mitochondria, myoglobin, capillaries – aerobic, endurance. Fast-twitch: more glycogen and phosphocreatine – anaerobic, powerful, fatigue quickly.",
    ], ("Describe the role of calcium ions and ATP in muscle contraction (5)", [
        "Calcium ions bind to troponin, changing its shape.",
        "Tropomyosin moves, exposing myosin-binding sites on actin.",
        "Myosin heads bind to actin, forming cross-bridges.",
        "Myosin heads change angle (power stroke), pulling actin; ADP released.",
        "ATP binds, detaching the head; ATP hydrolysis recocks the head.",
    ])),
    D("homeostasis", [
        "Why control matters: enzyme activity depends on temperature and pH; water potential affects cells by osmosis; blood glucose must stay high enough for respiration but not so high that it lowers water potential.",
        "Negative feedback involves receptors detecting change, a coordinator, and effectors that reverse it; separate mechanisms for increases and decreases give more control.",
    ]),
    D("osmoregulation", [
        "Hypothalamus osmoreceptors detect low water potential; posterior pituitary releases more ADH; ADH binds receptors on collecting duct cells, aquaporins inserted into the membrane; more water reabsorbed by osmosis; urine more concentrated.",
        "Loop of Henle: ascending limb actively transports sodium and chloride ions out into the medulla (impermeable to water); descending limb is permeable to water, which leaves by osmosis; creates a low water potential in the medulla so water is reabsorbed from the collecting duct.",
        "Longer loops of Henle (desert animals) create a steeper gradient and more concentrated urine.",
    ], ("Explain how the loop of Henle helps to produce concentrated urine (5)", [
        "Sodium ions actively transported out of the ascending limb.",
        "Ascending limb impermeable to water.",
        "Lowers water potential of the medulla tissue fluid.",
        "Water leaves the descending limb and collecting duct by osmosis.",
        "Water reabsorbed into the blood via capillaries.",
    ])),
    D("synapses", [
        "Unidirectional: neurotransmitter is released only from the presynaptic neurone and receptors are only on the postsynaptic membrane.",
        "Inhibitory synapses: neurotransmitter opens chloride channels; hyperpolarisation makes an action potential less likely.",
        "Drugs: some mimic neurotransmitters (agonists), some block receptors (antagonists), some inhibit the enzyme that breaks down the transmitter.",
    ]),
    D("inheritance", [
        "Genotype and phenotype; dominant, recessive and codominant alleles; homozygous and heterozygous.",
        "Sex linkage: genes on the X chromosome; males show recessive X-linked traits more often (haemophilia, colour blindness).",
        "Autosomal linkage: genes on the same chromosome inherited together unless separated by crossing over – fewer recombinant offspring than expected.",
        "Epistasis: one gene affects the expression of another; gives modified ratios such as 9:3:4 or 12:3:1.",
        "Chi-squared: compare observed and expected; degrees of freedom = classes − 1.",
    ], ("Explain why the observed ratio in a dihybrid cross differed from the expected 9:3:3:1 (3)", [
        "The genes are linked on the same chromosome (autosomal linkage).",
        "Alleles are inherited together, so fewer recombinant phenotypes.",
        "Crossing over produces only a small number of recombinants.",
    ])),
    D("hardy-weinberg", [
        "p = frequency of the dominant allele; q = frequency of the recessive allele.",
        "To use it: find q² from the proportion of homozygous recessive individuals, square-root for q, then p = 1 − q, then 2pq for heterozygotes (carriers).",
    ], ("1 in 2,500 people have cystic fibrosis. Find the proportion of carriers (3)", [
        "q² = 1/2500 = 0.0004, so q = 0.02.",
        "p = 0.98.",
        "2pq = 2 × 0.98 × 0.02 = 0.0392 (about 3.9%).",
    ])),
    D("speciation", [
        "Variation from mutation, meiosis and random fertilisation; differential reproductive success changes allele frequencies.",
        "Allopatric: populations geographically separated; different selection pressures; allele frequencies change; eventually cannot interbreed to produce fertile offspring.",
        "Sympatric: reproductive isolation in the same area (e.g. different breeding seasons, courtship behaviour, polyploidy in plants).",
        "Genetic drift: random changes in allele frequencies, greater in small populations (founder effect, bottleneck).",
    ]),
    D("populations-ecosystems", [
        "Population size varies due to abiotic factors, competition and predation.",
        "Estimating population size: quadrats (random sampling for plants and slow-moving organisms), transects (changes across an area), mark–release–recapture (N = n₁ × n₂ / m; assumes no migration, births or deaths, and marks not harmful).",
        "Succession: pioneer species colonise; change the environment (e.g. add humus); new species outcompete; increased biodiversity; climax community.",
        "Conservation: managing succession (grazing, burning), balancing human needs with conservation.",
    ]),
    D("gene-mutation", [
        "Frame-shift mutations (addition, deletion) change every subsequent codon – usually more damaging than substitutions.",
        "Mutagenic agents: ionising radiation, chemicals (e.g. benzene), some viruses.",
    ]),
    D("stem-cells", [
        "Totipotent cells (early embryo) can become any cell including placental; pluripotent (embryonic stem cells) any body cell; multipotent (bone marrow) a few types; unipotent one type (cardiomyocytes).",
        "Uses: treating disorders (bone marrow transplants), drug testing, regenerative medicine. Ethical issues with embryonic stem cells; iPS cells made by reprogramming adult cells using transcription factors.",
    ]),
    D("gene-regulation", [
        "Transcription factors move from cytoplasm to nucleus, bind promoter regions, and activate or inhibit transcription.",
        "Oestrogen: diffuses into cells, binds to an oestrogen receptor (a transcription factor), changing its shape so it can bind DNA and stimulate transcription.",
        "Epigenetics: increased methylation of DNA or decreased acetylation of histones inhibits transcription.",
        "RNA interference: small interfering RNA binds to mRNA and causes it to be broken down, preventing translation.",
    ]),
    D("cancer", [
        "Tumour suppressor genes: slow cell division; mutation or hypermethylation inactivates them. Oncogenes: mutated proto-oncogenes permanently activate cell division; hypomethylation can activate them.",
        "Oestrogen concentration increases after menopause in fat tissue; can activate genes that promote cell division, linked to breast cancer.",
    ]),
    D("genome-projects", [
        "Sequencing simple organisms reveals their proteome, useful for identifying antigens for vaccines. In complex organisms non-coding DNA and regulatory genes make translating genome to proteome harder.",
        "Sequencing methods are now automated and faster.",
    ]),
    D("recombinant-dna", [
        "Obtaining fragments: reverse transcriptase from mRNA (no introns), restriction endonucleases (sticky ends), gene machine.",
        "In vivo cloning: add promoter and terminator regions, insert into plasmid vector using ligase, transform host cells, identify transformed cells using marker genes.",
        "In vitro cloning: PCR – denature at 95 °C, anneal primers at about 55 °C, extend with Taq polymerase at 72 °C; repeat cycles.",
        "Uses and ethics: GM crops (pest resistance), gene therapy.",
    ]),
    D("dna-probes", [
        "DNA probe: short, single-stranded DNA with a label (radioactive or fluorescent) complementary to a target allele.",
        "Screening: DNA amplified by PCR, denatured, probe added; if the allele is present the probe hybridises and is detected.",
        "Genetic counselling and personalised medicine use the results.",
    ]),
    D("fingerprinting", [
        "VNTRs: non-coding repeated base sequences; number of repeats differs between individuals.",
        "Process: extract DNA, amplify by PCR, cut with restriction enzymes, separate fragments by gel electrophoresis, transfer to membrane, add probes, visualise.",
        "Uses: forensic science, paternity tests, breeding programmes, measuring genetic diversity.",
    ]),
]
