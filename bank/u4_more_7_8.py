"""Top-up questions: Topic 7 (genetics, populations, evolution, ecosystems) and Topic 8 (control of gene expression)."""
from gen.model import Q, P, M, T, C

QUESTIONS = [
    # ------------------------------------------------------------------ 3.7.1 inheritance
    Q("7-INH-04", "inheritance", title="Codominance and multiple alleles",
      intro="Human ABO blood groups are controlled by one gene with three alleles: I^A and I^B are codominant and both are dominant to I^O.",
      parts=[
          P("Explain what is meant by codominance.", 1, ["Both alleles are expressed in the phenotype (of a heterozygote);"], d=1),
          P("A man with blood group A and a woman with blood group B have a child with blood group O. Give the genotypes of the parents and use a "
            "genetic diagram to find the probability that their next child has blood group AB.", 3,
            ["Parents I^AI^O <b>and</b> I^BI^O;", "Gametes I^A, I^O and I^B, I^O / correct Punnett square;", "0.25 / 25% / 1 in 4;"], d=3),
          P("Explain why two parents with blood group AB cannot have a child with blood group O.", 1,
            ["Neither parent has / can pass on an I^O allele;"], d=2),
      ]),
    # ------------------------------------------------------------------ 3.7.2 Hardy-Weinberg
    Q("7-HW-02", "hardy-weinberg", title="Cystic fibrosis carriers",
      intro="Cystic fibrosis is caused by a recessive allele. In one population 1 in 2500 babies is born with cystic fibrosis.",
      parts=[
          P("Use the Hardy–Weinberg equation to calculate the frequency of carriers in this population.", 3,
            ["q^2 = 0.0004 so q = 0.02;", "p = 0.98;", "2pq = 0.0392 / 3.92% / about 1 in 26;", "Correct answer = 3 marks"], d=3, unit="", answer="0.0392"),
          P("Give <b>two</b> conditions that must be met for the Hardy–Weinberg principle to apply.", 2,
            ["Large population;", "Random mating;", "No mutation;", "No selection;", "No migration / immigration / emigration;"], d=1),
      ]),
    Q("7-HW-03", "hardy-weinberg", title="Allele frequencies in snails",
      intro="In a population of 800 snails, shell banding is controlled by one gene. The allele for unbanded shells (<b>B</b>) is dominant. "
            "128 snails had banded shells.",
      parts=[
          P("Calculate the frequency of the <b>B</b> allele.", 2, ["q^2 = 128 ÷ 800 = 0.16, q = 0.4;", "p = 0.6;", "Correct answer = 2 marks"], d=2, unit="", answer="0.6"),
          P("Calculate the number of heterozygous snails expected.", 1, ["2pq = 0.48 so 384;"], d=2, unit="", answer="384"),
          P("Thrushes find banded snails more easily on some backgrounds. Explain how this could change the allele frequencies over several generations.", 3,
            ["Banded snails more likely to be eaten / selected against;", "Unbanded snails survive and reproduce;",
             "Frequency of B increases and b decreases;"], d=3),
      ]),
    # ------------------------------------------------------------------ 3.7.3 speciation
    Q("7-SPE-03", "speciation", title="Genetic drift and reproductive isolation",
      parts=[
          P("Explain what is meant by genetic drift.", 2,
            ["Change in allele frequency by chance;", "(Not due to selection,) greater effect in small populations;"], d=2),
          P("Explain why genetic drift has a greater effect in small populations.", 1,
            ["Chance events affect a larger proportion of alleles / individuals;"], d=3),
          P("Two populations of crickets live in the same area but sing different courtship songs. Explain how this could lead to sympatric speciation.", 4,
            ["Females respond only to one song so the populations are reproductively isolated;", "No gene flow / no interbreeding between populations;",
             "Different mutations / selection / drift in each population;", "Allele frequencies change until the two cannot interbreed to give fertile offspring;"], d=4),
      ]),
    # ------------------------------------------------------------------ 3.7.4 populations in ecosystems
    Q("7-POP-04", "populations-ecosystems", title="Quadrats and percentage cover", also=["skills"],
      parts=[
          P("Describe how you would use quadrats to estimate the population density of daisies on a school field.", 4,
            ["Lay out tape measures as axes / grid;", "Use random number generator for coordinates;", "Count daisies in each quadrat;",
             "Large number of quadrats;", "Mean per quadrat × (field area ÷ quadrat area);"], d=2),
          P("Explain when it is better to estimate percentage cover than to count individuals.", 1,
            ["When individuals are hard to count / plants grow in clumps / grasses / mosses;"], d=2),
          P("Describe how a belt transect could be used to show how plant species change with distance from a footpath.", 2,
            ["Lay tape perpendicular / at right angles to path;", "Place quadrats at regular intervals / continuously along the tape and record species;"], d=2),
      ]),
    # ------------------------------------------------------------------ 3.8.1 gene mutation
    Q("8-MUT-02", "gene-mutation", title="Types of mutation",
      parts=[
          P("Explain why a substitution mutation may have no effect on the polypeptide produced.", 2,
            ["Genetic code is degenerate;", "New triplet codes for the same amino acid;", "Or mutation in an intron;"], d=2),
          P("Explain why a deletion of one base usually has a bigger effect than a substitution.", 3,
            ["Frameshift;", "Every triplet / codon after the mutation is changed;", "Many amino acids changed / premature stop codon;"], d=2),
          P("Give <b>two</b> other types of gene mutation.", 2, ["Addition;", "Duplication;", "Inversion;", "Translocation (of bases);"], d=1),
          P("Name <b>two</b> mutagenic agents.", 2, ["Ionising radiation / X-rays / UV;", "Chemicals e.g. benzene / tar / mustard gas;", "Some viruses;"], d=1),
      ]),
    Q("8-MUT-03", "gene-mutation", title="Mutation in a gene sequence",
      intro="Part of the template strand of a gene has the sequence TAC GGA TTC CAT. After a mutation the sequence was TAC GGT TTC CAT.",
      figs=[T(["mRNA codon", "AUG", "CCU", "CCA", "AAG", "GUA"], [["Amino acid", "Met", "Pro", "Pro", "Lys", "Val"]], caption="Table 1")],
      parts=[
          P("Give the mRNA sequence produced from the original template strand.", 1, ["AUG CCU AAG GUA;"], d=2),
          P("Use <b>Table 1</b> to explain the effect of this mutation on the polypeptide.", 2,
            ["Codon changes from CCU to CCA;", "Both code for proline so no change (silent mutation);"], d=3),
      ]),
    # ------------------------------------------------------------------ 3.8.2.1 stem cells
    Q("8-STEM-02", "stem-cells", title="Totipotent and pluripotent cells",
      parts=[
          P("Distinguish between totipotent, pluripotent and multipotent stem cells.", 3,
            ["Totipotent: can become any cell type including placenta / extra-embryonic cells;", "Pluripotent: can become any body cell type (not placenta);",
             "Multipotent: can become a limited number of cell types;"], d=2),
          P("Explain how a stem cell becomes specialised.", 3,
            ["Some genes are switched on / expressed and others off;", "Only some mRNA transcribed / translated;",
             "Proteins made change cell structure / function;"], d=2),
      ]),
    Q("8-STEM-03", "stem-cells", title="Induced pluripotent stem cells",
      parts=[
          P("Describe how induced pluripotent stem cells (iPS cells) are produced.", 2,
            ["Adult / unipotent / body cells;", "Genes that were switched off are reactivated by transcription factors;"], d=3),
          P("Give <b>two</b> advantages of iPS cells over embryonic stem cells for treating a patient.", 2,
            ["No destruction of embryos / fewer ethical issues;", "Made from patient's own cells so not rejected;"], d=2),
          P("Give <b>one</b> risk of using stem cells in therapy.", 1, ["Cells may divide uncontrollably / form tumours;", "Infection;", "Rejection (if not own cells);"], d=2),
      ]),
    # ------------------------------------------------------------------ 3.8.2.2 regulation of transcription and translation
    Q("8-REG-02", "gene-regulation", title="RNA interference",
      parts=[
          P("Describe how siRNA prevents the translation of a target mRNA.", 3,
            ["siRNA binds to a protein / enzyme complex;", "Single strand of siRNA complementary to (target) mRNA;", "Enzyme cuts / breaks down mRNA;",
             "So mRNA cannot be translated by ribosomes;"], d=3),
          P("Explain how increased methylation of a gene inhibits transcription.", 2,
            ["Methyl groups added to DNA / cytosine;", "Prevents binding of transcription factors (and RNA polymerase);"], d=2),
          P("Explain how decreased acetylation of histones inhibits transcription.", 2,
            ["Histones more positively charged so DNA wound more tightly / chromatin condensed;", "Transcription factors cannot access DNA;"], d=3),
      ]),
    # ------------------------------------------------------------------ 3.8.2.3 cancer
    Q("8-CAN-02", "cancer", title="Oestrogen and breast cancer",
      parts=[
          P("Explain how high oestrogen concentrations may increase the risk of breast cancer.", 3,
            ["Oestrogen binds to receptor on transcription factor;", "Stimulates transcription of genes for cell division;",
             "If oncogene / proto-oncogene activated, uncontrolled division / tumour;"], d=3),
          P("Compare benign and malignant tumours.", 3,
            ["Both are uncontrolled cell division;", "Benign grow slowly, malignant grow rapidly;", "Malignant can metastasise / spread, benign do not;",
             "Benign cells are differentiated / encapsulated, malignant are not;"], d=2),
          P("Explain how hypermethylation of a tumour suppressor gene can lead to cancer.", 2,
            ["Tumour suppressor gene not transcribed / inactivated;", "So cell division not slowed / controlled;"], d=3),
      ]),
    # ------------------------------------------------------------------ 3.8.3 genome projects
    Q("8-GEN-02", "genome-projects", title="Genome and proteome",
      parts=[
          P("Distinguish between the genome and the proteome of an organism.", 2,
            ["Genome: all the DNA / genes in a cell;", "Proteome: all the proteins a cell / genome can produce;"], d=1),
          P("Explain why it is easier to work out the proteome of a bacterium from its genome than the proteome of a human.", 2,
            ["Bacterial DNA has no introns / little non-coding DNA;", "Human DNA has non-coding DNA / regulatory genes / alternative splicing;"], d=3),
          P("Suggest how knowing the proteome of a pathogen could help to develop a vaccine.", 2,
            ["Identify antigens / surface proteins;", "Which can be used in a vaccine / to make antibodies against;"], d=3),
      ]),
    Q("8-GEN-03", "genome-projects", title="Sequencing methods",
      parts=[
          P("Sequencing methods are now automated. Give <b>one</b> advantage of this.", 1, ["Faster / cheaper / larger genomes / more genomes sequenced;"], d=1),
          P("Suggest <b>two</b> ways in which sequencing the genomes of many people could benefit medicine.", 2,
            ["Identify genes / alleles linked to disease;", "Personalised medicine / predict response to drugs;", "Screening / genetic counselling;",
             "Develop new drugs / gene therapy;"], d=2),
          P("Suggest <b>one</b> ethical concern about collecting the genome sequences of individuals.", 1,
            ["Insurers / employers may discriminate;", "Privacy / consent;", "Anxiety about future disease;"], d=2),
      ]),
    # ------------------------------------------------------------------ 3.8.4.1 recombinant DNA
    Q("8-REC-03", "recombinant-dna", title="Producing DNA fragments",
      parts=[
          P("Describe how reverse transcriptase can be used to produce a DNA fragment of a gene.", 3,
            ["mRNA isolated from a cell that makes the protein;", "Reverse transcriptase makes cDNA (complementary DNA) from mRNA;",
             "DNA polymerase makes double-stranded DNA;", "No introns in this DNA;"], d=2),
          P("Explain why restriction endonucleases cut DNA only at specific sites.", 2,
            ["Active site complementary to / binds a specific base sequence / recognition site;", "Palindromic sequence;"], d=2),
          P("Explain the importance of sticky ends.", 2,
            ["Single-stranded / unpaired bases;", "(These) can join by complementary base pairing with the plasmid / vector cut with the same enzyme;"], d=2),
          P("Describe how marker genes are used to identify transformed bacteria.", 2,
            ["Marker gene inserted into plasmid (e.g. antibiotic resistance / fluorescence);", "Grow on agar with antibiotic / under UV, only transformed cells survive / glow;"], d=2),
      ]),
    # ------------------------------------------------------------------ 3.8.4.2 DNA probes
    Q("8-PRB-02", "dna-probes", title="Making and using a DNA probe",
      parts=[
          P("What is a DNA probe?", 2, ["Short single-stranded DNA;", "Complementary to the allele / base sequence being tested for;", "Labelled (radioactive / fluorescent);"], d=1),
          P("Describe how a DNA probe can be used to find out whether a person has a mutated allele.", 4,
            ["Extract DNA (from sample) and amplify by PCR;", "Separate strands / make single-stranded;", "Add probe which binds by complementary base pairing (hybridisation);",
             "Wash off unbound probe;", "Detect label / fluorescence (shows allele present);"], d=2),
          P("Suggest why the probe must be single-stranded.", 1, ["So bases are exposed to pair with complementary (target) DNA;"], d=2),
      ]),
    Q("8-PRB-03", "dna-probes", title="Genetic counselling and personalised medicine",
      parts=[
          P("Describe the role of a genetic counsellor after a couple find that they are both carriers of a recessive disorder.", 2,
            ["Explain the probability / risk of having an affected child;", "Discuss options / treatments / implications / support decision making;"], d=2),
          P("Explain how screening for particular alleles allows personalised medicine.", 2,
            ["Alleles affect how a person responds to a drug;", "So the right drug / dose can be chosen for that person;"], d=2),
          P("Two people with the same disease are given the same drug. In one the drug is effective; in the other it is not. Suggest a genetic explanation.", 2,
            ["Different alleles for a receptor / enzyme;", "Drug does not bind / is metabolised differently;"], d=3),
      ]),
    # ------------------------------------------------------------------ 3.8.4.3 genetic fingerprinting
    Q("8-FIN-02", "fingerprinting", title="Variable number tandem repeats",
      parts=[
          P("Explain why genetic fingerprints differ between individuals.", 2,
            ["Non-coding DNA contains VNTRs;", "Number of repeats varies between individuals (except identical twins);"], d=2),
          P("Describe how gel electrophoresis separates DNA fragments.", 3,
            ["DNA placed in wells in gel;", "Electric current applied;", "DNA is negatively charged so moves towards the anode / positive electrode;",
             "Smaller fragments move further;"], d=2),
          P("Give <b>two</b> uses of genetic fingerprinting.", 2,
            ["Forensic science / crime;", "Paternity testing;", "Medical diagnosis;", "Plant and animal breeding (avoid inbreeding);", "Determining relationships between species;"], d=1),
      ]),
    Q("8-FIN-03", "fingerprinting", title="Paternity test",
      intro="A genetic fingerprint was made for a child, the mother and two possible fathers, <b>X</b> and <b>Y</b>. The child had 12 bands: 6 matched "
            "bands of the mother, 6 matched bands of <b>X</b> and 2 matched bands of <b>Y</b>.",
      parts=[
          P("Which man is likely to be the father? Explain your answer.", 2,
            ["X;", "All bands not from the mother match X / half of the child's bands match X;"], d=2),
          P("Suggest why some of the child's bands also matched man <b>Y</b>.", 1, ["VNTRs (of that length) common in the population / chance / Y related to X;"], d=3),
          P("Explain why PCR is often used before making a genetic fingerprint.", 1, ["To produce more DNA / amplify a small sample;"], d=1),
      ]),
]
