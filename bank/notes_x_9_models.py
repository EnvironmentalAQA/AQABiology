"""Model answers to typical exam questions for the topics with the shortest notes (merged by build.py).

Each answer is written as a list of the separate points a mark scheme would look for, one bullet per mark.
"""
from gen.model import Note

M = "Model answer"

NOTES = [
    Note("dna-replication", [
        (M + ": Describe the semi-conservative replication of DNA (4 marks)", [
            "DNA helicase breaks the hydrogen bonds between complementary bases, so the two strands separate.",
            "Both strands act as templates.",
            "Free DNA nucleotides line up by complementary base pairing (A–T, C–G).",
            "DNA polymerase joins adjacent nucleotides by condensation reactions, forming phosphodiester bonds.",
            "Each new DNA molecule contains one original strand and one new strand.",
        ]),
        (M + ": Explain how the results show replication is not conservative (2 marks)", [
            "After one generation in ^14N all DNA is at an intermediate density (one band).",
            "Conservative replication would give two bands: one heavy (original) and one light (new).",
        ]),
    ]),
    Note("atp", [
        (M + ": Give two ways ATP is suited to its role as the immediate energy source (2 marks)", [
            "Hydrolysis of ATP releases a small, manageable amount of energy, so little is wasted as heat.",
            "Hydrolysis is a single reaction, so energy is released quickly / ATP is rapidly resynthesised from ADP and Pi.",
        ]),
        (M + ": Explain how ATP hydrolysis allows active transport (3 marks)", [
            "ATP is hydrolysed by ATP hydrolase into ADP and Pi, releasing energy.",
            "The energy (or Pi) changes the shape of the carrier protein.",
            "The substance is moved across the membrane against its concentration gradient.",
        ]),
        ("Where ATP is made and used", [
            "Made in respiration (glycolysis, Krebs cycle, oxidative phosphorylation) and in the light-dependent reaction of photosynthesis.",
            "Used in active transport, muscle contraction (detaching myosin heads), protein synthesis (tRNA loading, peptide bonds), DNA replication, the Calvin cycle (GP → TP, regenerating RuBP), and phosphorylating glucose in glycolysis.",
        ]),
    ]),
    Note("water", [
        (M + ": Explain two properties of water that are important for organisms (4 marks)", [
            "Water is a metabolite, used in hydrolysis reactions (e.g. digestion) and photosynthesis.",
            "It is polar, so it is a solvent: substances dissolve and can be transported (e.g. in blood plasma) or react.",
            "It has a high specific heat capacity, so it buffers changes in temperature, keeping a stable environment for enzymes.",
            "It has a large latent heat of vaporisation, so evaporation (sweating) cools an organism with little water lost.",
            "Cohesion between molecules (hydrogen bonds) supports columns of water in xylem and gives surface tension.",
        ]),
    ]),
    Note("ions", [
        ("Ions you will meet across the specification", [
            "<b>H^+</b>: lower pH in the Bohr effect; protons pumped across thylakoid and inner mitochondrial membranes drive ATP synthase (chemiosmosis); co-transport with sucrose in phloem loading.",
            "<b>Fe^2+</b>: in haem; iron deficiency means less haemoglobin, so less oxygen carried; in plants, iron is needed to make chlorophyll.",
            "<b>Na^+</b>: co-transport in the ileum and proximal convoluted tubule; depolarisation in nerve impulses; sodium–potassium pump.",
            "<b>PO_4^3-</b>: in DNA, RNA, ATP, NADP and phospholipids; phosphorus cycle; mycorrhizae increase phosphate uptake.",
            "<b>Ca^2+</b> (in other topics): released from the sarcoplasmic reticulum in muscle; triggers vesicle fusion at synapses.",
            "<b>Nitrate and ammonium</b>: nitrogen source for amino acids and nucleotides in plants.",
        ]),
        (M + ": Explain why a lack of iron reduces the growth of a plant (3 marks)", [
            "Iron is needed to make chlorophyll / thylakoids.",
            "Less light is absorbed, so less ATP and reduced NADP from the light-dependent reaction.",
            "Less GP is reduced to TP, so less glucose and fewer organic substances for growth.",
        ]),
    ]),
    Note("taxonomy", [
        (M + ": Explain how courtship behaviour helps reproduction (3 marks)", [
            "It allows recognition of members of the same species, so offspring are fertile.",
            "It allows recognition of a mate of the opposite sex who is sexually mature / receptive.",
            "It synchronises mating so gametes are released at the same time, and helps form a pair bond.",
        ]),
        (M + ": Explain how comparing amino acid sequences shows relationships (2 marks)", [
            "Count the differences in the amino acid sequence of the same protein (e.g. cytochrome c) in different species.",
            "Fewer differences mean a more recent common ancestor, so the species are more closely related.",
        ]),
        ("Three domains", [
            "Bacteria, Archaea and Eukarya: based on differences in rRNA base sequences, membrane lipids and cell structure.",
            "Within Eukarya: kingdoms (Protoctista, Fungi, Plantae, Animalia), then phylum, class, order, family, genus, species.",
        ]),
    ]),
    Note("biodiversity", [
        (M + ": Calculate an index of diversity (worked)", [
            "Species A 10, B 5, C 5: N = 20; Σn(n – 1) = 10×9 + 5×4 + 5×4 = 130.",
            "d = N(N – 1) ÷ Σn(n – 1) = 20 × 19 ÷ 130 = 2.92.",
            "Compare two sites: the higher value shows the more diverse community.",
        ]),
        (M + ": Explain why the index of diversity is a better measure than species richness (2 marks)", [
            "Species richness counts only the number of different species.",
            "The index also takes into account the number of individuals of each species, so a community dominated by one species scores lower.",
        ]),
    ]),
    Note("investigating-diversity", [
        (M + ": Explain why comparing DNA base sequences is better than comparing observable characteristics (2 marks)", [
            "Observable characteristics can be coded for by more than one gene / are affected by the environment.",
            "Base sequences are a direct measure of genetic differences, so comparisons are more precise.",
        ]),
        (M + ": Describe how you would compare the genetic diversity of two populations using a measurable characteristic (3 marks)", [
            "Take a large, random sample from each population.",
            "Measure the characteristic (e.g. shell length) and calculate the mean and standard deviation.",
            "A larger standard deviation suggests greater variation; use a t-test to see whether the means differ significantly.",
        ]),
    ]),
    Note("heart-rate", [
        (M + ": Explain how exercise increases heart rate (5 marks)", [
            "Respiration increases, so the CO_2 concentration in blood rises / blood pH falls.",
            "Chemoreceptors in the aorta and carotid arteries detect the change.",
            "They send more impulses to the cardiac centre in the medulla oblongata.",
            "More impulses are sent along the sympathetic nerve to the SAN.",
            "The SAN sends waves of electrical activity more frequently, so heart rate increases.",
        ]),
        ("Blood pressure", [
            "High blood pressure is detected by baroreceptors; more impulses to the medulla; more impulses along the parasympathetic (vagus) nerve to the SAN; heart rate falls.",
        ]),
    ]),
    Note("homeostasis", [
        ("Examples to quote", [
            "<b>Blood glucose</b>: detected by cells of the islets of Langerhans; insulin from β cells and glucagon from α cells.",
            "<b>Blood water potential</b>: detected by osmoreceptors in the hypothalamus; ADH from the posterior pituitary.",
            "<b>Body temperature</b>: detected by the hypothalamus; vasodilation/vasoconstriction, sweating, shivering.",
            "In every example name the <b>receptor</b>, the <b>coordinator</b>, the <b>effector</b> and the <b>response</b>.",
        ]),
        (M + ": Explain why it is important to control blood glucose concentration (3 marks)", [
            "Glucose is needed for respiration, so too little means cells cannot release enough energy (ATP).",
            "Too much glucose lowers the water potential of the blood.",
            "Water leaves cells by osmosis, so cells shrink / become dehydrated.",
        ]),
    ]),
    Note("hardy-weinberg", [
        (M + ": Worked example (3 marks)", [
            "1 in 2500 people show a recessive condition: q^2 = 1 ÷ 2500 = 0.0004.",
            "q = √0.0004 = 0.02, so p = 1 – 0.02 = 0.98.",
            "Carriers = 2pq = 2 × 0.98 × 0.02 = 0.0392 (3.92%, about 1 in 26).",
        ]),
        ("Using the principle in evaluation", [
            "If observed genotype frequencies differ significantly from Hardy–Weinberg predictions (tested by chi-squared), one of the conditions is not met – often selection or non-random mating.",
        ]),
    ]),
    Note("speciation", [
        (M + ": Explain how two populations of one species could become two species (5 marks)", [
            "The populations are geographically isolated, so there is no gene flow between them.",
            "Mutations produce different new alleles in each population.",
            "Each environment has different selection pressures, so different alleles are advantageous.",
            "Individuals with advantageous alleles survive and reproduce, so allele frequencies change in each population.",
            "Eventually the populations are reproductively isolated and cannot interbreed to produce fertile offspring.",
        ]),
    ]),
    Note("gene-mutation", [
        (M + ": Explain why a deletion usually has a greater effect than a substitution (3 marks)", [
            "A deletion causes a frameshift: every triplet after the mutation is changed.",
            "So many amino acids in the polypeptide change, whereas a substitution changes at most one.",
            "A substitution may not change the amino acid at all because the genetic code is degenerate.",
        ]),
    ]),
    Note("stem-cells", [
        (M + ": Suggest how iPS cells could be used to treat a disease (3 marks)", [
            "Take adult (unipotent) cells from the patient and add genes for transcription factors to make them pluripotent.",
            "Grow the cells and cause them to differentiate into the required specialised cell type.",
            "Transplant the cells; because they come from the patient they are not rejected by the immune system.",
        ]),
        ("Ethics and evaluation", [
            "Embryonic stem cells involve destroying embryos; iPS cells avoid this and avoid rejection but may become cancerous because reprogramming involves genes that promote cell division.",
            "Plant tissue culture uses totipotent cells (meristems) to grow clones.",
        ]),
    ]),
    Note("gene-regulation", [
        (M + ": Explain how increased methylation can stop a gene being expressed (3 marks)", [
            "Methyl groups are added to cytosine bases in the DNA (promoter region).",
            "This prevents transcription factors binding / makes the chromatin more condensed.",
            "So the gene is not transcribed and no mRNA is produced.",
        ]),
    ]),
    Note("cancer", [
        (M + ": Explain how a mutation in a tumour suppressor gene can lead to a tumour (3 marks)", [
            "The mutation changes the base sequence, so the protein is not produced or does not function.",
            "The protein normally slows cell division / causes apoptosis of damaged cells.",
            "So cell division is uncontrolled / rapid and a mass of cells (tumour) forms.",
        ]),
        ("Prevention and treatment ideas", [
            "Drugs that reduce methylation of tumour suppressor genes allow them to be transcribed again.",
            "Drugs that block oestrogen receptors (e.g. tamoxifen) prevent oestrogen activating genes in breast cancer cells.",
            "Screening using DNA probes identifies people with mutated alleles (e.g. BRCA1) who can be monitored.",
        ]),
    ]),
    Note("genome-projects", [
        (M + ": Explain why sequencing the genome of a bacterium helps produce a vaccine (2 marks)", [
            "The genome can be used to work out the proteome / the proteins the bacterium makes.",
            "Proteins that act as antigens can be identified and used in the vaccine.",
        ]),
        (M + ": Explain why it is harder to determine the proteome of a human from its genome (2 marks)", [
            "Much of the genome is non-coding DNA (introns, repeats).",
            "Regulatory genes and splicing mean one gene can give several proteins / not all genes are expressed.",
        ]),
        ("Uses of genome sequencing", [
            "Comparing genomes shows evolutionary relationships, finds alleles linked to disease, and helps develop drugs.",
        ]),
    ]),
    Note("dna-probes", [
        (M + ": Describe how a DNA probe is used to find whether someone has a mutated allele (4 marks)", [
            "Make a short single-stranded DNA probe with a base sequence complementary to the mutated allele, labelled with a fluorescent or radioactive marker.",
            "Amplify the person's DNA using PCR; make it single-stranded by heating.",
            "Add the probe; if the mutated allele is present the probe hybridises (binds) to it.",
            "Wash away unbound probe and look for fluorescence under UV light or radioactivity on X-ray film.",
        ]),
        ("Genetic counselling", [
            "Counsellors explain the results, the chance of passing on an allele, and the treatment options, so people can make informed decisions.",
        ]),
    ]),
    Note("fingerprinting", [
        (M + ": Explain how gel electrophoresis separates DNA fragments (3 marks)", [
            "DNA fragments are placed in wells in a gel and an electric current is passed through.",
            "DNA is negatively charged (phosphate groups), so it moves towards the positive electrode.",
            "Shorter fragments move further / faster through the gel, so fragments are separated by length.",
        ]),
        (M + ": Explain why genetic fingerprinting can identify a person (2 marks)", [
            "The number of repeats in VNTRs varies between people, so fragment lengths differ.",
            "The probability of two individuals having the same pattern is very low (except identical twins).",
        ]),
    ]),
]
