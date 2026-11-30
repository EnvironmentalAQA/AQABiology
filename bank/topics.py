"""AQA A-level Biology (7402) topic tree, from the specification (version 1.5, Nov 2021).
Each spec sub-section is one topic page (3.3.4.1 is split in two because it is so large).

Papers: 7402/1 assesses topics 1-4, 7402/2 topics 5-8, 7402/3 any content (1-8), all including
relevant practical skills.  Topic 0 collects the practical and mathematical skills that every paper tests.

`kw` are (regex, weight) pairs used only to sort the real AQA questions into topics
(gen/pastidx.py); our own questions carry their topic explicitly.
"""

SECTIONS = [
    {"n": 0, "name": "Practical and mathematical skills", "short": "Skills", "papers": (1, 2, 3)},
    {"n": 1, "name": "Biological molecules", "short": "Molecules", "papers": (1, 3)},
    {"n": 2, "name": "Cells", "short": "Cells", "papers": (1, 3)},
    {"n": 3, "name": "Organisms exchange substances with their environment", "short": "Exchange", "papers": (1, 3)},
    {"n": 4, "name": "Genetic information, variation and relationships between organisms", "short": "Genetic info", "papers": (1, 3)},
    {"n": 5, "name": "Energy transfers in and between organisms", "short": "Energy", "papers": (2, 3)},
    {"n": 6, "name": "Organisms respond to changes in their internal and external environments", "short": "Responses", "papers": (2, 3)},
    {"n": 7, "name": "Genetics, populations, evolution and ecosystems", "short": "Populations", "papers": (2, 3)},
    {"n": 8, "name": "The control of gene expression", "short": "Gene expression", "papers": (2, 3)},
]
MODULES = SECTIONS   # name used by the shared site code

PAPERS = {
    1: {"code": "7402/1", "name": "Paper 1", "long": "Topics 1–4 including relevant practical skills", "marks": 91, "time": "2 hours", "minutes": 120,
        "sections": (0, 1, 2, 3, 4), "layout": "76 marks of short and long answer questions; 15 marks of extended response"},
    2: {"code": "7402/2", "name": "Paper 2", "long": "Topics 5–8 including relevant practical skills", "marks": 91, "time": "2 hours", "minutes": 120,
        "sections": (0, 5, 6, 7, 8), "layout": "76 marks of short and long answer questions; one 15-mark comprehension question"},
    3: {"code": "7402/3", "name": "Paper 3", "long": "Any content from topics 1–8 including relevant practical skills", "marks": 78, "time": "2 hours",
        "minutes": 120, "sections": (0, 1, 2, 3, 4, 5, 6, 7, 8),
        "layout": "38 marks of structured questions including practical techniques; 15 marks of critical analysis of given experimental data; one 25-mark essay from a choice of two titles"},
}
for _p in PAPERS.values():
    _p["modules"] = _p["sections"]

REQUIRED_PRACTICALS = [
    (1, "enzymes", "Investigation into the effect of a named variable on the rate of an enzyme-controlled reaction"),
    (2, "cell-cycle", "Preparation of stained squashes of cells from plant root tips; use of an optical microscope to identify the stages of mitosis and calculate a mitotic index"),
    (3, "membranes", "Production of a dilution series of a solute to produce a calibration curve with which to identify the water potential of plant tissue"),
    (4, "membranes", "Investigation into the effect of a named variable on the permeability of cell-surface membranes"),
    (5, "circulation", "Dissection of animal or plant gas exchange or mass transport system or of an organ within such a system"),
    (6, "natural-selection", "Use of aseptic techniques to investigate the effect of antimicrobial substances on microbial growth"),
    (7, "photosynthesis", "Use of chromatography to investigate the pigments isolated from leaves of different plants"),
    (8, "photosynthesis", "Investigation into the effect of a named factor on the rate of dehydrogenase activity in extracts of chloroplasts"),
    (9, "respiration", "Investigation into the effect of a named variable on the rate of respiration of cultures of single-celled organisms"),
    (10, "tropisms-taxes", "Investigation into the effect of an environmental variable on the movement of an animal using either a choice chamber or a maze"),
    (11, "blood-glucose", "Production of a dilution series of a glucose solution and use of colorimetric techniques to produce a calibration curve to identify the concentration of glucose in an unknown 'urine' sample"),
    (12, "populations-ecosystems", "Investigation into the effect of a named environmental factor on the distribution of a given species"),
]

# (code, slug, name, section, summary, keywords)
_T = [
    # ------------------------------------------------------------------ 0 skills
    ("0", "skills", "Practical skills, statistics and data handling", 0,
     "Variables, controls and repeats; reliability, validity, precision and accuracy; uncertainty; drawing and reading graphs, tangents and rates; "
     "means, standard deviation, error bars; the chi-squared test, correlation and statistical significance (p = 0.05, null hypothesis); "
     "percentage change, ratios, standard form, logarithmic scales; evaluating methods and conclusions. Spec section 7 and appendices.",
     [(r"standard deviation", 2), (r"null hypothesis", 4), (r"statistical test", 4), (r"probability of .*chance|due to chance", 3), (r"significan(t|ce)", 1.5),
      (r"correlation coefficient|spearman|student'?s t[- ]test|\bt-test", 4), (r"control (group|experiment)", 1.5), (r"error bars?", 3), (r"\banomal", 1.5),
      (r"reliab|repeatab|reproducib|valid", 1), (r"percentage (increase|decrease|change|difference)", 1), (r"\bmean\b", 0.4), (r"uncertainty", 3),
      (r"correlation", 1.5), (r"evaluate .*(method|conclusion)|suggest (one|two) (improvement|way)", 1)]),
    # ------------------------------------------------------------------ 1 biological molecules
    ("3.1.1", "monomers", "Monomers and polymers", 1,
     "Monomers (monosaccharides, amino acids, nucleotides) and polymers; condensation reactions join molecules and eliminate water; "
     "hydrolysis reactions break bonds using water.",
     [(r"\bmonomers?\b", 3), (r"\bpolymers?\b", 2), (r"condensation reaction", 2), (r"hydrolysis reaction", 2)]),
    ("3.1.2", "carbohydrates", "Carbohydrates", 1,
     "Glucose, galactose, fructose; glycosidic bonds; maltose, sucrose, lactose; α- and β-glucose; starch, glycogen and cellulose "
     "(structure related to function); Benedict's test for reducing and non-reducing sugars, iodine test for starch.",
     [(r"glycosidic", 4), (r"starch", 2.5), (r"glycogen", 1.2), (r"cellulose", 3), (r"maltose|sucrose|lactose", 3), (r"benedict", 4), (r"reducing sugar", 4),
      (r"monosaccharide|disaccharide|polysaccharide", 3), (r"(alpha|α|beta|β)[- ]glucose", 3), (r"iodine", 1.5), (r"amylose|amylopectin", 4), (r"microfibril", 3)]),
    ("3.1.3", "lipids", "Lipids", 1,
     "Triglycerides (glycerol + three fatty acids, ester bonds); saturated and unsaturated fatty acids; phospholipids; "
     "properties of triglycerides and phospholipids related to structure; the emulsion test.",
     [(r"triglyceride", 4), (r"fatty acid", 3), (r"ester bond", 4), (r"glycerol", 2), (r"emulsion test", 5), (r"unsaturated|saturated", 2),
      (r"phospholipid", 1.2), (r"\blipids?\b", 1.5)]),
    ("3.1.4.1", "proteins", "Proteins", 1,
     "Amino acid structure; peptide bonds, dipeptides and polypeptides; hydrogen bonds, ionic bonds and disulfide bridges; primary, secondary, "
     "tertiary and quaternary structure related to function; the biuret test.",
     [(r"peptide bond", 4), (r"amino acids?", 0.8), (r"disulfide|disulphide", 4), (r"(primary|secondary|tertiary|quaternary) structure", 2.5), (r"biuret", 5),
      (r"r ?group", 2), (r"dipeptide|polypeptide", 1), (r"ionic bond", 2), (r"hydrogen bond", 0.6), (r"amine group|carboxyl", 3)]),
    ("3.1.4.2", "enzymes", "Enzymes", 1,
     "Activation energy; the induced-fit model; active site and enzyme-substrate complexes; specificity; effects of enzyme and substrate "
     "concentration, competitive and non-competitive inhibitors, pH and temperature on rate. Required practical 1.",
     [(r"active site", 3), (r"enzyme[- ]substrate complex", 4), (r"induced[- ]fit", 5), (r"activation energy", 4), (r"(non-)?competitive inhibit", 5),
      (r"inhibitor", 2.5), (r"\benzymes?\b", 0.8), (r"denatur", 1.5), (r"initial rate", 3), (r"substrate concentration", 3), (r"optimum", 1),
      (r"rate of (the )?reaction", 1.5), (r"lock and key", 4), (r"tangent", 1)]),
    ("3.1.5.1", "nucleic-acids", "Structure of DNA and RNA", 1,
     "DNA and RNA as information-carrying molecules; nucleotide structure (pentose, base, phosphate); phosphodiester bonds; the double helix "
     "and complementary base pairing; RNA as a short single strand; historical doubts that DNA carried the code.",
     [(r"nucleotide", 1.5), (r"phosphodiester", 5), (r"deoxyribose", 3), (r"ribose", 1.5), (r"complementary base pair", 3), (r"double helix", 3),
      (r"adenine|thymine|guanine|cytosine|uracil", 1.5), (r"pentose", 3), (r"purine|pyrimidine", 3)]),
    ("3.1.5.2", "dna-replication", "DNA replication", 1,
     "Semi-conservative replication: unwinding, breaking hydrogen bonds by DNA helicase, free nucleotides pairing with exposed template bases, "
     "DNA polymerase joining nucleotides by condensation; evaluating Meselson and Stahl's evidence.",
     [(r"semi[- ]conservative", 5), (r"dna helicase|helicase", 4), (r"dna polymerase", 3), (r"meselson|stahl|15n|14n|heavy nitrogen", 5),
      (r"(dna )?replication", 1.5), (r"template strand", 1.5)]),
    ("3.1.6", "atp", "ATP", 1,
     "ATP structure (ribose, adenine, three phosphates); hydrolysis by ATP hydrolase coupled to energy-requiring reactions; phosphorylation of "
     "other compounds; resynthesis by condensation catalysed by ATP synthase.",
     [(r"\batp hydrolase", 5), (r"adenosine triphosphate", 4), (r"hydrolysis of atp", 3), (r"\batp\b", 0.5), (r"inorganic phosphate|\bpi\b", 1),
      (r"phosphorylat", 1)]),
    ("3.1.7", "water", "Water", 1,
     "Water as a metabolite and solvent; high specific heat capacity; large latent heat of vaporisation; cohesion and surface tension.",
     [(r"heat capacity", 5), (r"latent heat", 5), (r"solvent", 2), (r"surface tension", 4), (r"\bpolar\b", 1.5), (r"metabolite", 2)]),
    ("3.1.8", "ions", "Inorganic ions", 1,
     "Roles of hydrogen ions (pH), iron ions in haemoglobin, sodium ions in co-transport of glucose and amino acids and phosphate ions in DNA and ATP.",
     [(r"inorganic ions?", 5), (r"iron ions?|fe2\+", 3), (r"phosphate ions?", 3), (r"hydrogen ion concentration", 3)]),
    # ------------------------------------------------------------------ 2 cells
    ("3.2.1.1", "eukaryotic-cells", "Structure of eukaryotic cells", 2,
     "Cell-surface membrane, nucleus, mitochondria, chloroplasts, Golgi apparatus and vesicles, lysosomes, ribosomes, rough and smooth ER, "
     "cell wall and vacuole; specialised cells, tissues, organs and organ systems.",
     [(r"organelle", 3), (r"golgi", 4), (r"lysosome", 3), (r"endoplasmic reticulum|\brer\b|\bser\b", 4), (r"nucleolus|nucleoli", 4),
      (r"mitochondri", 0.8), (r"chloroplast", 0.6), (r"eukaryotic", 2.5), (r"vesicle", 1), (r"cell wall", 1), (r"vacuole", 2), (r"nuclear (envelope|pore)", 3)]),
    ("3.2.1.2", "prokaryotes-viruses", "Prokaryotic cells and viruses", 2,
     "Prokaryotes: no membrane-bound organelles, smaller ribosomes, circular DNA not associated with proteins, murein cell wall; "
     "plasmids, capsule, flagella. Viruses: acellular and non-living; genetic material, capsid and attachment protein.",
     [(r"prokaryot", 3), (r"murein", 5), (r"plasmid", 1.5), (r"capsule", 3), (r"flagell", 2.5), (r"capsid", 4), (r"attachment protein", 3),
      (r"\bvirus(es)?\b|\bviral\b", 1.5), (r"acellular", 4), (r"bacteri", 0.5), (r"70s|80s", 3)]),
    ("3.2.1.3", "studying-cells", "Methods of studying cells", 2,
     "Optical, transmission and scanning electron microscopes (principles and limitations); measuring size with an eyepiece graticule; "
     "magnification and resolution; magnification = image size / real size; cell fractionation and ultracentrifugation; artefacts.",
     [(r"magnification", 3), (r"resolution", 3), (r"electron microscope|\btem\b|\bsem\b", 4), (r"optical microscope", 2), (r"graticule|micrometer", 4),
      (r"fractionation", 5), (r"(ultra)?centrifug", 4), (r"homogeni[sz]", 4), (r"isotonic", 1.5), (r"artefact", 4), (r"scale bar", 3), (r"\b(µm|μm|nm)\b", 0.5)]),
    ("3.2.2", "cell-cycle", "Mitosis and the cell cycle", 2,
     "The cell cycle; DNA replication in interphase; prophase, metaphase, anaphase, telophase and cytokinesis; spindle fibres and centromeres; "
     "uncontrolled division, tumours and cancer treatment; binary fission in prokaryotes; viral replication. Required practical 2 (root-tip squash, mitotic index).",
     [(r"mitosis|mitotic", 3), (r"mitotic index", 5), (r"interphase", 4), (r"prophase|metaphase|anaphase|telophase", 4), (r"cytokinesis", 4),
      (r"cell cycle", 4), (r"spindle", 3), (r"centromere", 3), (r"chromatids?", 1.5), (r"binary fission", 5), (r"root tip|squash", 3)]),
    ("3.2.3", "membranes", "Transport across cell membranes", 2,
     "The fluid-mosaic model (phospholipids, proteins, glycoproteins, glycolipids, cholesterol); simple and facilitated diffusion; osmosis and water "
     "potential; active transport; co-transport; adaptations for rapid transport. Required practicals 3 (water potential) and 4 (membrane permeability).",
     [(r"fluid[- ]mosaic", 5), (r"facilitated diffusion", 4), (r"active transport", 2), (r"osmosis", 3), (r"water potential", 2), (r"channel protein", 2.5),
      (r"carrier protein", 2), (r"cholesterol", 3), (r"phospholipid bilayer|bilayer", 2), (r"permeab", 2), (r"glycoprotein|glycolipid", 1.5),
      (r"beetroot", 5), (r"plasmolys|turgid", 4), (r"co-?transport", 1.2), (r"calibration curve", 1), (r"sucrose solution", 2)]),
    ("3.2.4", "immunity", "Cell recognition and the immune system", 2,
     "Antigens and antigen variability; phagocytosis and lysozymes; T cells, antigen-presenting cells, helper and cytotoxic T cells; B cells, clonal "
     "selection, plasma and memory cells; antibodies and agglutination; primary and secondary responses; vaccines and herd immunity; active and passive "
     "immunity; HIV and AIDS; monoclonal antibodies; ELISA; ethics.",
     [(r"antigen", 2.5), (r"antibod", 2.5), (r"phagocyt", 3), (r"lymphocyte|t cells?|b cells?|helper t", 3), (r"plasma cells?", 4), (r"memory cells?", 4),
      (r"vaccin", 3.5), (r"herd immunity", 5), (r"\bhiv\b|\baids\b", 4), (r"monoclonal", 5), (r"elisa", 5), (r"immun", 2), (r"agglutinat", 4),
      (r"clonal (selection|expansion)", 5), (r"pathogen", 1), (r"lysozyme", 4), (r"passive|active immunity", 3), (r"reverse transcriptase", 1)]),
    # ------------------------------------------------------------------ 3 exchange
    ("3.3.1", "sa-volume", "Surface area to volume ratio", 3,
     "Size and surface area to volume ratio; changes in body shape and the development of exchange and transport systems in larger organisms; "
     "SA:V and metabolic rate.",
     [(r"surface area to volume|surface area:volume|sa:v|sa ?: ?vol", 5), (r"surface area", 1), (r"metabolic rate", 1.5), (r"agar (cube|block)", 4)]),
    ("3.3.2", "gas-exchange", "Gas exchange", 3,
     "Single-celled organisms, insect tracheal system, fish gills and counter-current flow, dicotyledonous leaves; compromises with water loss in "
     "insects and xerophytes; human lungs, alveolar epithelium, ventilation and breathing mechanics; lung disease, risk factors and data.",
     [(r"trache(a|ae|ole)|spiracle", 4), (r"\bgills?\b|lamell|counter[- ]?current", 4), (r"alveol", 4), (r"bronch", 3), (r"ventilation", 3),
      (r"intercostal|diaphragm", 4), (r"stomata|stomatal|mesophyll", 2.5), (r"xerophyt", 5), (r"tidal volume|breathing rate|pvr|pulmonary ventilation", 4),
      (r"lung", 1.5), (r"gas exchange", 2.5), (r"emphysema|fibrosis|asthma|tuberculosis|copd", 4), (r"thorax|thoracic", 3), (r"smok", 1)]),
    ("3.3.3", "digestion", "Digestion and absorption", 3,
     "Hydrolysis of carbohydrates (amylases, membrane-bound disaccharidases), lipids (lipase, bile salts) and proteins (endopeptidases, "
     "exopeptidases, dipeptidases); co-transport of monosaccharides and amino acids in the ileum; micelles.",
     [(r"digest", 3), (r"ileum", 3), (r"micelle", 5), (r"bile", 4), (r"lipase", 4), (r"amylase", 3), (r"endopeptidase|exopeptidase|dipeptidase", 5),
      (r"disaccharidase|maltase|sucrase|lactase", 4), (r"microvill", 2), (r"epithelial cells? (of|lining) the", 2), (r"co-?transport", 1.2), (r"villi|villus", 3)]),
    ("3.3.4.1", "haemoglobin", "Haemoglobin and oxygen transport", 3,
     "Haemoglobin as a quaternary protein; loading, transport and unloading of oxygen; the oxyhaemoglobin dissociation curve and cooperative binding; "
     "the Bohr effect; adaptations of different haemoglobins (part of 3.3.4.1).",
     [(r"haemoglobin", 4), (r"dissociation curve", 5), (r"bohr", 5), (r"affinity for oxygen", 4), (r"partial pressure|\bpo2\b|po₂", 3), (r"saturat", 1.5),
      (r"oxyhaemoglobin", 4), (r"myoglobin", 4), (r"unload", 3), (r"red blood cell", 1)]),
    ("3.3.4.1", "circulation", "The heart, blood vessels and tissue fluid", 3,
     "General pattern of circulation and named vessels (coronary arteries; vessels of the heart, lungs and kidneys); gross structure of the heart; "
     "the cardiac cycle (pressure and volume changes, valves); arteries, arterioles, veins and capillaries; tissue fluid formation and return; "
     "cardiovascular disease risk factors. Required practical 5 (dissection).",
     [(r"cardiac cycle", 5), (r"atri(um|a|al)|ventric", 3), (r"valve", 2.5), (r"aorta|vena cava|pulmonary (artery|vein)|coronary", 3),
      (r"arter(y|ies|iole)", 2), (r"\bveins?\b", 2), (r"capillar", 1.5), (r"tissue fluid", 5), (r"hydrostatic pressure", 3), (r"lymph", 3),
      (r"cardiac output|stroke volume", 3), (r"cardiovascular", 3), (r"atheroma|thrombosis|myocardial|blood pressure", 3), (r"dissect", 2), (r"elastic (tissue|fibres)", 3)]),
    ("3.3.4.2", "plant-transport", "Mass transport in plants", 3,
     "Xylem and the cohesion-tension theory; phloem and the mass flow hypothesis for translocation; tracers and ringing experiments; potometers.",
     [(r"xylem", 3), (r"phloem", 3), (r"cohesion[- ]tension", 5), (r"transpiration", 3.5), (r"translocation", 4), (r"mass flow", 4), (r"potometer", 5),
      (r"ringing|bark", 3), (r"sieve (tube|element)|companion cell", 4), (r"root pressure", 4), (r"aphid", 4), (r"sucrose", 0.8), (r"radioactive", 1)]),
    # ------------------------------------------------------------------ 4 genetic information
    ("3.4.1", "dna-chromosomes", "DNA, genes and chromosomes", 4,
     "Prokaryotic and mitochondrial/chloroplast DNA (short, circular, no proteins) versus eukaryotic chromosomes with histones; genes and loci; "
     "triplets; the genetic code is universal, non-overlapping and degenerate; non-coding repeats, introns and exons.",
     [(r"histone", 3), (r"\blocus|loci\b", 2), (r"degenerate", 4), (r"non-overlapping", 5), (r"universal", 2.5), (r"introns?|exons?", 3),
      (r"triplet", 1.5), (r"non-coding", 2), (r"genetic code", 1.5)]),
    ("3.4.2", "protein-synthesis", "DNA and protein synthesis", 4,
     "Genome and proteome; mRNA and tRNA structure; transcription by RNA polymerase; splicing of pre-mRNA in eukaryotes; translation by ribosomes, "
     "tRNA and ATP; using the genetic code to relate base sequence to amino acid sequence.",
     [(r"transcription", 3), (r"translation", 3), (r"\bmrna\b", 2.5), (r"\btrna\b", 3.5), (r"pre-?mrna", 4), (r"splic", 4), (r"rna polymerase", 3),
      (r"codon|anticodon", 3), (r"ribosome", 1.5), (r"proteome", 2), (r"genome", 0.6), (r"amino acid sequence", 1)]),
    ("3.4.3", "meiosis", "Mutation and meiosis", 4,
     "Gene mutations (substitution, deletion), mutagenic agents; chromosome non-disjunction; meiosis producing four genetically different haploid "
     "cells; independent segregation and crossing over; random fertilisation; 2^n combinations.",
     [(r"meiosis|meiotic", 4), (r"crossing over", 5), (r"independent (segregation|assortment)", 5), (r"non-disjunction", 5), (r"haploid|diploid", 2.5),
      (r"homologous", 2.5), (r"gametes?", 1), (r"random fertilisation", 4), (r"mutagen", 2), (r"substitution|deletion", 1), (r"chiasma", 5)]),
    ("3.4.4", "natural-selection", "Genetic diversity and adaptation", 4,
     "Genetic diversity as the number of alleles; natural selection; directional selection (antibiotic resistance) and stabilising selection "
     "(birth weight); anatomical, physiological and behavioural adaptations. Required practical 6 (aseptic technique, antimicrobials).",
     [(r"natural selection", 3), (r"antibiotic resistan", 5), (r"directional selection|stabilising selection", 5), (r"aseptic", 5),
      (r"antimicrobial|antibiotic", 2), (r"genetic diversity", 3), (r"adaptation|adapted", 1), (r"selection pressure|selective advantage", 2.5),
      (r"agar plate|inhibition zone|clear zone", 3), (r"birth (weight|mass)", 4)]),
    ("3.4.5", "taxonomy", "Species and taxonomy", 4,
     "Species defined by fertile offspring; courtship behaviour and species recognition; phylogenetic classification; the hierarchy domain to species; "
     "binomial names; immunology and genome sequencing clarify relationships.",
     [(r"courtship", 5), (r"phylogen", 4), (r"taxon|taxonomy|taxa", 4), (r"domain|kingdom|phylum|class|order|family|genus", 1.5), (r"binomial", 5),
      (r"same species", 2), (r"fertile offspring", 3), (r"classif", 2.5), (r"evolutionary relationship", 3)]),
    ("3.4.6", "biodiversity", "Biodiversity within a community", 4,
     "Biodiversity from local habitats to the Earth; species richness; the index of diversity d = N(N−1)/Σn(n−1); farming reduces biodiversity; "
     "balancing conservation and farming.",
     [(r"index of diversity|diversity index", 5), (r"species richness", 5), (r"biodiversity", 3), (r"hedgerow|monoculture", 4), (r"farming", 1.5),
      (r"conservation", 1)]),
    ("3.4.7", "investigating-diversity", "Investigating diversity", 4,
     "Comparing genetic diversity by observable characteristics, DNA base sequences, mRNA sequences and amino acid sequences; random sampling; "
     "mean and standard deviation.",
     [(r"base sequence", 1.5), (r"amino acid sequence", 1.5), (r"genetic diversity", 2), (r"random sampl", 2), (r"(differences|similarities) in .*(sequence|dna)", 3),
      (r"more closely related", 4), (r"standard deviation", 1)]),
    # ------------------------------------------------------------------ 5 energy
    ("3.5.1", "photosynthesis", "Photosynthesis", 5,
     "Light-dependent reaction: photoionisation of chlorophyll, ATP and reduced NADP, electron transfer chain and chemiosmosis, photolysis. "
     "Light-independent reaction: RuBP + CO₂ → GP (rubisco), GP reduced to triose phosphate, regeneration of RuBP (Calvin cycle). Limiting factors and "
     "agricultural practice. Required practicals 7 (chromatography of pigments) and 8 (dehydrogenase activity in chloroplasts).",
     [(r"photosynth", 3), (r"chlorophyll", 3), (r"photoionisation|photolysis", 5), (r"\bnadp", 4), (r"rubisco|\brubp\b|ribulose", 5), (r"\bgp\b|glycerate", 4),
      (r"triose phosphate", 1.5), (r"calvin", 5), (r"thylakoid|grana|granum|stroma", 4), (r"light[- ](in)?dependent", 4), (r"limiting factor", 3),
      (r"chromatograph|rf value", 3), (r"\bdcpip\b", 4), (r"pigment", 2), (r"chloroplast", 1.5)]),
    ("3.5.2", "respiration", "Respiration", 5,
     "Glycolysis (phosphorylation, triose phosphate, pyruvate, net ATP and reduced NAD); anaerobic respiration to lactate or ethanol; link reaction and "
     "acetylcoenzyme A; Krebs cycle; oxidative phosphorylation and the electron transfer chain; other respiratory substrates. Required practical 9.",
     [(r"respir", 1.5), (r"glycolysis", 5), (r"krebs", 5), (r"link reaction", 5), (r"pyruvate", 3), (r"acetyl ?co(enzyme)?a|coenzyme a", 4),
      (r"oxidative phosphorylation", 5), (r"\bnad\b|reduced nad|\bfad\b", 4), (r"lactate|ethanol", 2.5), (r"electron transfer chain|electron transport chain", 2),
      (r"cristae|matrix", 2), (r"respiratory (quotient|substrate)|respirometer", 4), (r"anaerobic|aerobic", 1.5), (r"yeast", 1.5), (r"oxygen consumption", 2), (r"redox indicator|methylene blue", 3)]),
    ("3.5.3", "energy-ecosystems", "Energy and ecosystems", 5,
     "Biomass measured as dry mass or mass of carbon; calorimetry; GPP, NPP = GPP − R; net production of consumers N = I − (F + R); productivity "
     "(kJ ha⁻¹ year⁻¹); efficiency of energy transfer; farming practices that increase efficiency.",
     [(r"biomass", 3), (r"\bgpp\b|gross primary", 5), (r"\bnpp\b|net primary", 5), (r"productivity|production", 1.5), (r"trophic", 3), (r"calorimet", 4),
      (r"food (chain|web)", 3), (r"efficiency of energy transfer|energy transfer", 3), (r"dry mass", 2), (r"kj", 1.5), (r"respiratory loss", 3),
      (r"herbivore|carnivore|consumer", 1.5)]),
    ("3.5.4", "nutrient-cycles", "Nutrient cycles", 5,
     "Nitrogen and phosphorus cycles; saprobionts; mycorrhizae; ammonification, nitrification, nitrogen fixation and denitrification; natural and "
     "artificial fertilisers; leaching and eutrophication.",
     [(r"nitrogen cycle|phosphorus cycle", 5), (r"nitrif|denitrif|ammonif", 5), (r"nitrogen[- ]fix", 5), (r"saprobio|saprotroph", 5), (r"mycorrhiza", 5),
      (r"fertiliser", 3), (r"leach", 4), (r"eutrophication", 5), (r"nitrate|ammonium|phosphate", 1.5), (r"decompos", 2), (r"root nodule", 4)]),
    # ------------------------------------------------------------------ 6 responses
    ("3.6.1.1", "tropisms-taxes", "Survival and response", 6,
     "Growth factors in flowering plants; IAA and cell elongation in roots and shoots (phototropism, gravitropism); taxes and kineses; the three-neurone "
     "simple reflex. Required practical 10 (choice chamber or maze).",
     [(r"\biaa\b|indoleacetic|auxin", 5), (r"phototropism|gravitropism|tropism", 5), (r"taxis|taxes|kinesis|kineses", 5), (r"reflex", 3), (r"choice chamber|maze", 5),
      (r"woodlice|woodlouse|maggot", 3), (r"coleoptile|shoot tip|root tip", 2), (r"relay neurone", 3), (r"cell elongation", 4)]),
    ("3.6.1.2", "receptors", "Receptors", 6,
     "The Pacinian corpuscle: specific stimuli, stretch-mediated sodium channels and generator potentials; the retina: rods and cones, optical "
     "pigments, sensitivity, colour vision and visual acuity.",
     [(r"pacinian", 5), (r"generator potential", 5), (r"\brods?\b|\bcones?\b", 3), (r"retina", 4), (r"visual acuity", 5), (r"rhodopsin|iodopsin", 5),
      (r"receptor", 0.8), (r"bipolar", 3), (r"optic nerve", 3), (r"stretch-mediated", 4)]),
    ("3.6.1.3", "heart-rate", "Control of heart rate", 6,
     "Myogenic stimulation; SAN, AVN, bundle of His and Purkyne tissue; chemoreceptors and pressure receptors; the medulla, sympathetic and "
     "parasympathetic nerves; CO = heart rate × stroke volume.",
     [(r"\bsan\b|sino-?atrial", 5), (r"\bavn\b|atrioventricular node", 5), (r"purkyn|bundle of his", 5), (r"myogenic", 5), (r"chemoreceptor", 3),
      (r"baroreceptor|pressure receptor", 4), (r"(para)?sympathetic", 3), (r"heart rate", 2.5), (r"\becg\b|electrocardiogram", 4), (r"medulla oblongata|cardiac centre", 4),
      (r"autonomic", 3)]),
    ("3.6.2.1", "nerve-impulses", "Nerve impulses", 6,
     "Myelinated motor neurone structure; resting potential; depolarisation, action potentials and the all-or-nothing principle; propagation along "
     "non-myelinated and myelinated axons; refractory period; myelination, axon diameter and temperature.",
     [(r"action potential", 3), (r"resting potential", 5), (r"depolari[sz]", 3), (r"repolari[sz]|hyperpolari[sz]", 4), (r"refractory", 5), (r"myelin", 4),
      (r"saltatory", 5), (r"nodes? of ranvier", 5), (r"axon", 2), (r"sodium[- ]potassium pump", 4), (r"all[- ]or[- ]nothing", 5), (r"voltage-gated", 3),
      (r"neurone|neuron", 1)]),
    ("3.6.2.2", "synapses", "Synaptic transmission", 6,
     "Synapse and neuromuscular junction structure; transmission at a cholinergic synapse; unidirectionality; temporal and spatial summation; "
     "inhibitory synapses; comparing synapses with neuromuscular junctions; predicting effects of drugs.",
     [(r"synap", 3), (r"acetylcholine|acetylcholinesterase", 5), (r"cholinergic", 5), (r"neurotransmitter", 4), (r"summation", 5), (r"neuromuscular junction", 4),
      (r"presynaptic|postsynaptic", 4), (r"inhibitory", 3), (r"calcium ion", 1), (r"\bdrug\b", 1)]),
    ("3.6.3", "muscle", "Skeletal muscle", 6,
     "Antagonistic pairs; gross and microscopic structure of skeletal muscle; myofibril ultrastructure (sarcomere); actin, myosin, calcium ions, "
     "tropomyosin and ATP in the sliding filament mechanism; phosphocreatine; slow and fast fibres.",
     [(r"sarcomere", 5), (r"actin|myosin", 4), (r"tropomyosin", 5), (r"myofibril", 5), (r"sarcoplasm", 5), (r"phosphocreatine", 5), (r"slow|fast[- ]twitch|slow (skeletal )?muscle fibres", 3),
      (r"antagonistic", 4), (r"skeletal muscle", 3), (r"\bh[- ]zone|i[- ]band|a[- ]band|z[- ]line", 5), (r"cross[- ]bridge|actinomyosin", 5), (r"muscle contraction", 3)]),
    ("3.6.4.1", "homeostasis", "Principles of homeostasis", 6,
     "Physiological control systems; stable core temperature and blood pH for enzymes; stable blood glucose; negative feedback with separate "
     "mechanisms in each direction; positive feedback.",
     [(r"homeosta", 4), (r"negative feedback", 5), (r"positive feedback", 5), (r"core (body )?temperature", 3), (r"internal environment", 3)]),
    ("3.6.4.2", "blood-glucose", "Control of blood glucose concentration", 6,
     "Factors affecting blood glucose; glycogenesis, glycogenolysis, gluconeogenesis; insulin, glucagon and adrenaline; second messenger model "
     "(adenylate cyclase, cAMP, protein kinase); type I and type II diabetes. Required practical 11 (glucose calibration curve).",
     [(r"insulin", 4), (r"glucagon", 5), (r"adrenaline", 3), (r"diabet", 4.5), (r"glycogenesis|glycogenolysis|gluconeogenesis", 5), (r"blood glucose", 4),
      (r"camp|cyclic amp|adenylate cyclase|second messenger", 5), (r"protein kinase", 3), (r"islets? of langerhans|β cells|beta cells|pancrea", 4), (r"glut ?4", 4),
      (r"colorimet", 1.5)]),
    ("3.6.4.3", "osmoregulation", "Control of blood water potential", 6,
     "Osmoregulation; hypothalamus, osmoreceptors, posterior pituitary and ADH; the nephron: ultrafiltration, selective reabsorption in the PCT, "
     "the loop of Henle maintaining a sodium ion gradient, water reabsorption in the DCT and collecting duct.",
     [(r"nephron", 5), (r"loop of henle", 5), (r"\badh\b|antidiuretic", 5), (r"collecting duct", 5), (r"glomerul", 5), (r"ultrafiltration", 5),
      (r"proximal convoluted|distal convoluted|\bpct\b|\bdct\b", 5), (r"osmoregulation|osmoreceptor", 5), (r"hypothalamus", 3), (r"pituitary", 3),
      (r"kidney", 2.5), (r"urine", 2), (r"medulla", 1.5), (r"aquaporin", 4)]),
    # ------------------------------------------------------------------ 7 populations
    ("3.7.1", "inheritance", "Inheritance", 7,
     "Genotype and phenotype; multiple alleles; dominant, recessive and codominant alleles; homozygous and heterozygous; genetic diagrams for "
     "monohybrid and dihybrid crosses, sex-linkage, autosomal linkage, multiple alleles and epistasis; the chi-squared test.",
     [(r"genotype", 2.5), (r"phenotyp", 1.5), (r"dihybrid|monohybrid", 5), (r"codominan", 5), (r"sex[- ]link", 5), (r"autosomal linkage|linked genes|\blinkage\b", 5),
      (r"epista", 5), (r"chi[- ]squared|χ2|χ²|x2 test", 4), (r"heterozygous|homozygous", 3), (r"genetic diagram", 5), (r"offspring", 1.5), (r"recessive|dominant", 1.5),
      (r"\bf1\b|\bf2\b", 3), (r"ratio", 1), (r"cross(ed|es)?\b", 1), (r"x chromosome|y chromosome", 3), (r"pedigree|family tree", 4)]),
    ("3.7.2", "hardy-weinberg", "Populations and Hardy–Weinberg", 7,
     "Populations, gene pool and allele frequency; the Hardy–Weinberg principle, its conditions, and p² + 2pq + q² = 1.",
     [(r"hardy", 5), (r"allele frequenc", 4), (r"gene pool", 4), (r"p ?\+ ?q|p2|q2|2pq", 4), (r"frequency of (the )?(recessive|dominant|heterozygous)", 4)]),
    ("3.7.3", "speciation", "Evolution and speciation", 7,
     "Variation from genes and environment; mutation, meiosis and random fertilisation; differential reproductive success; stabilising, directional "
     "and disruptive selection; evolution as change in allele frequency; allopatric and sympatric speciation; genetic drift in small populations.",
     [(r"speciation", 5), (r"allopatric|sympatric", 5), (r"genetic drift", 5), (r"disruptive selection", 5), (r"reproductive(ly)? isolat", 5), (r"gene flow", 4),
      (r"geographic(al)? isolation", 4), (r"evolution|evolve", 2), (r"natural selection", 2), (r"founder effect|bottleneck", 4), (r"new species", 4)]),
    ("3.7.4", "populations-ecosystems", "Populations in ecosystems", 7,
     "Communities, ecosystems, habitats and niches; carrying capacity; abiotic factors, inter- and intraspecific competition and predation; quadrats and "
     "belt transects; mark-release-recapture and its assumptions; primary succession to climax community; conservation and managing succession. "
     "Required practical 12.",
     [(r"succession", 5), (r"pioneer", 5), (r"climax community", 5), (r"quadrat", 5), (r"transect", 5), (r"mark[- ]release[- ]recapture", 5), (r"carrying capacity", 5),
      (r"niche", 4), (r"intraspecific|interspecific", 5), (r"predat", 2), (r"population size", 2.5), (r"abiotic|biotic", 2.5), (r"percentage cover", 4),
      (r"community", 1.5), (r"ecosystem", 1.5), (r"conservation", 1.5), (r"competition", 2)]),
    # ------------------------------------------------------------------ 8 gene expression
    ("3.8.1", "gene-mutation", "Gene mutations", 8,
     "Addition, deletion, substitution, inversion, duplication and translocation of bases; mutagenic agents; effects on the encoded polypeptide; "
     "degenerate code; frame shifts.",
     [(r"frame ?shift", 5), (r"inversion|duplication|translocation of bases", 4), (r"\bmutation", 2), (r"substitution|deletion|addition", 1.5),
      (r"mutagen", 3), (r"stop codon|premature", 3)]),
    ("3.8.2.1", "stem-cells", "Stem cells and totipotency", 8,
     "Totipotent, pluripotent, multipotent and unipotent cells; cell specialisation by translating only part of the DNA; cardiomyocytes; induced "
     "pluripotent stem cells; evaluating stem cell therapies.",
     [(r"totipoten|pluripoten|multipoten|unipoten", 5), (r"stem cells?", 4), (r"\bips\b|induced pluripotent", 5), (r"cardiomyocyte", 5), (r"specialis", 1.5),
      (r"embryo", 1.5), (r"bone marrow", 2), (r"tissue culture|explant", 3)]),
    ("3.8.2.2", "gene-regulation", "Regulation of transcription and translation", 8,
     "Transcription factors; oestrogen initiating transcription; epigenetics: DNA methylation and histone acetylation; epigenetics and disease; "
     "RNA interference (RNAi).",
     [(r"transcription(al)? factor", 5), (r"oestrogen", 3), (r"epigenet", 5), (r"methylat", 4), (r"acetylat", 5), (r"\brnai\b|rna interference|sirna|mirna", 5),
      (r"promoter", 2), (r"gene expression", 2.5), (r"switch(ed)? (on|off)", 2)]),
    ("3.8.2.3", "cancer", "Gene expression and cancer", 8,
     "Benign and malignant tumours; tumour suppressor genes and oncogenes; abnormal methylation; oestrogen and breast cancer; evaluating evidence of "
     "genetic and environmental causes; prevention and treatment.",
     [(r"tumou?r", 4), (r"oncogene", 5), (r"tumou?r suppressor", 5), (r"cancer", 3), (r"malignant|benign", 5), (r"metasta", 5), (r"\bbrca|p53|breast cancer", 4)]),
    ("3.8.3", "genome-projects", "Using genome projects", 8,
     "Sequencing genomes; determining the proteome of simpler organisms (e.g. for vaccine antigens); non-coding DNA and regulatory genes in complex "
     "organisms; automated sequencing.",
     [(r"genome project|sequenc(ing|ed) (the )?genome", 5), (r"proteome", 4), (r"human genome", 4), (r"sequencing", 2), (r"genome", 1)]),
    ("3.8.4.1", "recombinant-dna", "Recombinant DNA technology", 8,
     "Producing DNA fragments (reverse transcriptase and cDNA, restriction enzymes, gene machines); PCR; in vivo cloning with vectors, promoters "
     "and terminators, ligase, transformation; marker genes; ethical, financial and social issues; gene therapy.",
     [(r"recombinant", 5), (r"restriction (enzyme|endonuclease)", 4.5), (r"ligase", 4.5), (r"plasmid", 2), (r"vector", 3), (r"sticky ends?", 5),
      (r"\bpcr\b|polymerase chain", 4), (r"reverse transcriptase|\bcdna\b", 4), (r"marker gene", 5), (r"genetically modified|\bgm\b|transgenic", 4),
      (r"gene therapy", 5), (r"primer", 3), (r"taq", 5), (r"transform", 2), (r"gene machine", 5)]),
    ("3.8.4.2", "dna-probes", "DNA probes and screening", 8,
     "Labelled DNA probes and DNA hybridisation to locate specific alleles; screening for heritable conditions, drug responses or health risks; "
     "genetic counselling and personalised medicine.",
     [(r"probe", 5), (r"hybridis", 5), (r"genetic (screening|counselling|testing)", 5), (r"screen(ing|ed)?", 2), (r"personalised medicine", 5),
      (r"fluorescent|radioactive", 1.5)]),
    ("3.8.4.3", "fingerprinting", "Genetic fingerprinting", 8,
     "VNTRs; genetic fingerprinting with PCR-amplified fragments and gel electrophoresis; determining relationships and genetic variability; "
     "forensic, medical, animal and plant breeding uses.",
     [(r"\bvntr", 5), (r"genetic fingerprint|dna fingerprint|dna profil", 5), (r"electrophoresis", 4), (r"forensic", 5), (r"tandem repeat", 5), (r"paternity", 4),
      (r"\bgel\b", 1.5), (r"bands?\b", 0.8)]),
]

TOPICS = []
for i, (code, slug, name, sec, summary, kw) in enumerate(_T):
    papers = tuple(p for p in (1, 2, 3) if sec in PAPERS[p]["sections"])
    TOPICS.append({"code": code, "slug": slug, "name": name, "module": sec, "section": next(s["name"] for s in SECTIONS if s["n"] == sec),
                   "summary": summary, "kw": kw, "papers": papers, "order": i,
                   "rps": [(n, t) for n, s, t in REQUIRED_PRACTICALS if s == slug]})
BY_SLUG = {t["slug"]: t for t in TOPICS}
assert len(BY_SLUG) == len(TOPICS)
