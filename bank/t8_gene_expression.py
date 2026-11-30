"""Topic 8: The control of gene expression (3.8)."""
from gen.model import Q, P, M, T, C

QUESTIONS = [
    # ------------------------------------------------------------------ 3.8.1 gene mutations
    Q("8-MUT-01", "gene-mutation", title="Frameshift and substitution", parts=[
        P("Explain why a deletion of one base usually has a greater effect on a polypeptide than a substitution of one base.", 3,
          ["Deletion causes a frameshift;", "Changes all triplets / codons after the mutation <b>and</b> so many amino acids changed;",
           "Substitution changes only one triplet / codon (so at most one amino acid);", "Substitution may code for same amino acid due to degenerate code;"], d=2),
        P("Explain how a substitution mutation can lead to a non-functional enzyme.", 3,
          ["Change in amino acid sequence / primary structure;", "Changes position of hydrogen / ionic / disulfide bonds;", "Changes tertiary structure / shape of active site;",
           "Substrate not complementary / no enzyme–substrate complexes;", "<b>Or</b> creates a stop codon (truncated polypeptide);"], d=2),
        P("Name <b>two</b> other types of gene mutation besides substitution and deletion.", 2, ["Addition;", "Duplication;", "Inversion;", "Translocation;"], d=1),
    ]),
    # ------------------------------------------------------------------ 3.8.2.1 stem cells
    Q("8-STEM-01", "stem-cells", title="Stem cells and therapy", parts=[
        P("Describe the differences between totipotent, pluripotent and multipotent stem cells.", 3,
          ["Totipotent can become / divide to produce any type of cell (including placenta);", "Pluripotent can become most / almost all cell types (not placenta);",
           "Multipotent can become a limited number / few types of cell;"], d=1),
        P("Explain how stem cells become specialised.", 3, ["Only some genes expressed / switched on;", "Only some mRNA produced / translated;", "Produce specific proteins that determine cell structure / function;"], d=2),
        P("Induced pluripotent stem cells (iPS cells) can be made from adult body cells. Describe how and give <b>one</b> advantage of using iPS cells rather than embryonic stem cells.", 3,
          ["Adult (somatic) cells treated with transcription factors;", "Genes that make cells pluripotent switched on / expressed;",
           "Advantage: no destruction of embryos / fewer ethical issues <b>or</b> made from patient's own cells so not rejected;"], d=3),
    ]),
    # ------------------------------------------------------------------ 3.8.2.2 regulation
    Q("8-REG-01", "gene-regulation", title="Oestrogen and epigenetics", parts=[
        P("Describe how oestrogen initiates transcription of a target gene.", 4,
          ["Oestrogen is lipid-soluble / diffuses through the cell-surface membrane;", "Binds to receptor (on transcription factor) in cytoplasm;",
           "Changes shape of transcription factor so it is activated;", "Transcription factor enters nucleus <b>and</b> binds to promoter (region of DNA);", "Stimulates RNA polymerase / transcription;"], d=2),
        P("Explain how increased methylation of DNA can inhibit transcription of a gene.", 3,
          ["Methyl groups added to DNA / cytosine (bases);", "Prevents transcription factors / RNA polymerase binding;", "Gene not transcribed / switched off;",
           "<b>Or</b> attracts proteins that condense chromatin;"], d=2),
        P("Explain how decreased acetylation of histones affects transcription.", 2, ["Histones more positive so DNA wound more tightly / chromatin condensed;", "Transcription factors cannot access DNA so transcription inhibited;"], d=3),
        P("Describe how RNA interference (RNAi) inhibits translation.", 2, ["Small (interfering) RNA binds to complementary mRNA;", "mRNA cut / broken down / not translated;"], d=2),
    ]),
    # ------------------------------------------------------------------ 3.8.2.3 cancer
    Q("8-CAN-01", "cancer", title="Tumour suppressor genes and oncogenes", parts=[
        P("Give <b>two</b> differences between benign and malignant tumours.", 2,
          ["Benign: not cancerous / do not spread, malignant: spread / metastasise;", "Benign grow slowly, malignant grow quickly;", "Benign have a capsule / are encapsulated, malignant do not;",
           "Benign cells more like normal / differentiated cells;"], d=1),
        P("Explain how a mutation in a tumour suppressor gene can lead to a tumour.", 3,
          ["(Mutation) prevents production of functional (tumour suppressor) protein;", "Protein normally slows cell division / causes apoptosis;", "Uncontrolled / rapid cell division;"], d=2),
        P("Explain how hypermethylation of a tumour suppressor gene can lead to cancer.", 2, ["Gene not transcribed / switched off;", "So no protein to slow cell division;"], d=2),
        P("Some breast cancers are linked to high oestrogen concentrations. Suggest how a drug that binds to oestrogen receptors could treat these cancers.", 2,
          ["Blocks / prevents oestrogen binding to receptors;", "Transcription of genes for cell division not activated (so division slows);"], d=3),
    ]),
    # ------------------------------------------------------------------ 3.8.3 genome projects
    Q("8-GEN-01", "genome-projects", title="Genomes and proteomes", parts=[
        P("Define the terms <i>genome</i> and <i>proteome</i>.", 2,
          ["Genome: complete set of genes / all the DNA in a cell (of an organism);", "Proteome: full range of proteins a cell / organism is able to produce;"], d=1),
        P("Explain why sequencing the genome of a bacterium allows scientists to identify possible antigens for a vaccine.", 2,
          ["Can determine (sequences of) all proteins / proteome;", "Identify proteins on surface / antigens to use in vaccine;"], d=2),
        P("Explain why knowing the human genome does not allow us to predict the human proteome.", 2,
          ["Much non-coding DNA / introns;", "Regulatory genes / alternative splicing / genes expressed differently;"], d=3),
    ]),
    # ------------------------------------------------------------------ 3.8.4.1 recombinant DNA
    Q("8-REC-01", "recombinant-dna", title="Making insulin-producing bacteria", parts=[
        P("Describe how reverse transcriptase is used to obtain a DNA fragment containing the human insulin gene.", 3,
          ["Obtain mRNA (for insulin) from β-cells / pancreas cells;", "Reverse transcriptase makes cDNA / complementary DNA (from mRNA);",
           "(DNA polymerase) makes double-stranded DNA;", "No introns (so can be expressed in bacteria);"], d=2),
        P("Describe how the gene is inserted into a plasmid and how bacteria that take up the plasmid are identified.", 5,
          ["Plasmid cut with same restriction enzyme / endonuclease;", "Complementary sticky ends;", "DNA ligase joins gene to plasmid;",
           "Mix plasmids with bacteria (and calcium ions / heat shock) to transform;", "Marker gene (eg antibiotic resistance / fluorescence) on plasmid;",
           "Grow on medium with antibiotic / look for fluorescence: only transformed bacteria survive / glow;"], d=3, ext=True),
        P("Explain why promoter and terminator regions are added to the gene.", 2,
          ["Promoter: allows RNA polymerase / transcription factors to bind (starts transcription);", "Terminator: stops transcription / RNA polymerase detaches;"], d=2),
    ]),
    Q("8-REC-02", "recombinant-dna", title="PCR", parts=[
        P("Describe the polymerase chain reaction (PCR).", 5,
          ["Heat to 95 °C to separate strands / break hydrogen bonds;", "Cool to about 55 °C so primers bind / anneal;", "Primers complementary to ends of target sequence;",
           "Heat to 72 °C <b>and</b> DNA polymerase / Taq polymerase joins (free) nucleotides;", "Cycle repeated;", "Amount of DNA doubles each cycle;"], d=2, ext=True),
        P("Calculate the number of DNA molecules produced from one molecule after 20 cycles of PCR.", 1, ["1 048 576;", "2^20"], d=2, answer="1 048 576", unit=""),
        P("Explain why the DNA polymerase used in PCR comes from bacteria that live in hot springs.", 1, ["Not denatured at high temperature / 95 °C / thermostable;"], d=1),
        P("Gene therapy can be used to treat cystic fibrosis. Suggest <b>two</b> reasons why the treatment has to be repeated.", 2,
          ["Epithelial cells (of airways) replaced / die;", "Gene not inserted into stem cells / not passed to new cells;", "Immune response to vector / virus;"], d=3),
    ]),
    # ------------------------------------------------------------------ 3.8.4.2 DNA probes
    Q("8-PRB-01", "dna-probes", title="Screening with DNA probes", parts=[
        P("Describe how a DNA probe can be used to find whether a person has a mutated allele.", 4,
          ["DNA probe is a short single-stranded DNA with a base sequence complementary to the mutated allele;", "Probe is labelled (radioactively / fluorescently);",
           "Person's DNA made single-stranded / denatured (and probe added);", "Probe binds / hybridises to the allele if present;", "Detected by fluorescence / autoradiography / X-ray film;"], d=2),
        P("Explain how genetic screening can be used in personalised medicine.", 2,
          ["Identifies alleles affecting response to drugs;", "So most effective drug / correct dose given / fewer side effects;"], d=2),
        P("Give <b>one</b> ethical issue raised by screening people for heritable conditions.", 1,
          ["Decision to terminate pregnancy;", "Discrimination by insurers / employers;", "Anxiety from knowing risk of untreatable condition;", "Privacy of genetic data;"], d=1),
    ]),
    # ------------------------------------------------------------------ 3.8.4.3 fingerprinting
    Q("8-FIN-01", "fingerprinting", title="Genetic fingerprinting", parts=[
        P("Describe how genetic fingerprinting is carried out.", 5,
          ["DNA extracted <b>and</b> amplified by PCR;", "Cut with restriction enzymes (either side of VNTRs);", "Gel electrophoresis separates fragments by length;",
           "Shorter fragments move further;", "DNA made single-stranded and probes / fluorescent tags added;", "Bands / pattern compared;"], d=2, ext=True),
        P("Explain why the probability of two people (other than identical twins) having the same genetic fingerprint is very low.", 2,
          ["Many VNTRs / variable number tandem repeats;", "Number of repeats at each VNTR / locus varies between individuals;"], d=2),
        P("Explain how genetic fingerprints can be used to show that a child is the son of a particular man.", 2,
          ["Every band in the child's fingerprint must match a band in the mother's or the father's;", "Bands not from the mother all present in the man;"], d=2),
        P("Give <b>one</b> use of genetic fingerprinting in plant or animal breeding.", 1, ["Prevent inbreeding / check genetic diversity / prove pedigree / identify desirable alleles;"], d=2),
    ]),
]

MCQS = [
    M("8-M-01", "gene-mutation", "A mutation that changes every codon after it is a", ["substitution", "frameshift", "inversion of one triplet", "silent mutation"], "B", 1,
      "An addition or deletion shifts the reading frame."),
    M("8-M-02", "stem-cells", "Cells that can give rise to any cell type, including placenta, are", ["unipotent", "multipotent", "pluripotent", "totipotent"], "D", 1,
      "Totipotent cells occur only in the very early embryo."),
    M("8-M-03", "gene-regulation", "Increased methylation of DNA usually", ["increases transcription", "inhibits transcription", "causes a frameshift", "breaks down mRNA"], "B", 1,
      "Methylation prevents transcription factors binding."),
    M("8-M-04", "cancer", "An oncogene is", ["a mutated gene that causes cell division to be permanently switched on", "a gene that slows cell division",
      "a gene that codes for an antibody", "a non-coding sequence"], "A", 2, "Oncogenes come from mutated proto-oncogenes and stimulate excessive division."),
    M("8-M-05", "recombinant-dna", "Which enzyme joins a DNA fragment into a plasmid?", ["Restriction endonuclease", "Reverse transcriptase", "DNA ligase", "RNA polymerase"], "C", 1,
      "Ligase forms phosphodiester bonds between the sugar-phosphate backbones."),
    M("8-M-06", "recombinant-dna", "In PCR, primers are needed to", ["separate the DNA strands", "join nucleotides", "allow DNA polymerase to start copying", "cut the DNA"], "C", 2,
      "Primers bind to the template so DNA polymerase can attach and extend them."),
    M("8-M-07", "fingerprinting", "In gel electrophoresis, DNA fragments move towards the positive electrode because", ["they are positively charged", "phosphate groups are negatively charged",
      "they are pulled by the dye", "larger fragments move faster"], "B", 2, "DNA is negatively charged; smaller fragments travel further."),
    M("8-M-08", "dna-probes", "A DNA probe binds to its target by", ["covalent bonding to protein", "complementary base pairing", "antigen–antibody binding", "restriction digestion"], "B", 1,
      "Hybridisation is complementary base pairing between single strands."),
]
