"""Extra revision notes for Topics 7 and 8, aimed at exam answers (merged into notes_5_8.py by build.py)."""
from gen.model import Note

W = "How to word it for the marks"

NOTES = [
    Note("inheritance", [
        ("Recognising the cross", [
            "<b>Monohybrid</b>: one gene; 3:1 from two heterozygotes; 1:1 from a test cross with a homozygous recessive.",
            "<b>Codominance</b>: both alleles expressed in the heterozygote (1:2:1). <b>Multiple alleles</b>: more than two alleles of a gene (ABO blood groups).",
            "<b>Dihybrid</b>: two genes on different chromosomes give 9:3:3:1 from two double heterozygotes. Fewer recombinant phenotypes than expected suggests <b>autosomal linkage</b> (genes on the same chromosome, inherited together unless crossing over separates them).",
            "<b>Sex linkage</b>: gene on the <b>X chromosome</b>; males (XY) have only one copy, so a single recessive allele is expressed; females need two. Males inherit their X from their mother.",
            "<b>Epistasis</b>: one gene affects the expression of another (ratios such as 9:3:4 or 12:3:1, or 9:7).",
        ]),
        ("Chi-squared in genetics", [
            "χ^2 = Σ (O – E)^2 ÷ E. Degrees of freedom = number of categories – 1.",
            "If χ^2 is <b>less than</b> the critical value at p = 0.05, accept the null hypothesis: the difference between observed and expected is <b>due to chance</b>, so the results fit the predicted ratio.",
            "Reasons for deviation from expected: random fertilisation, small sample, linkage, epistasis, lethal allele combinations.",
        ]),
        (W, [
            "Genetic diagrams: show <b>parental genotypes</b>, <b>gametes</b> (circled), a Punnett square, <b>offspring genotypes and phenotypes</b> with the ratio. Define your symbols (e.g. X^R, X^r).",
            "Sex-linked explanations need the <b>X chromosome</b>: 'the allele is on the X chromosome; males have <b>only one X</b>, so one recessive allele is expressed; females need <b>two recessive alleles</b>'.",
            "Linkage: 'genes are on the <b>same chromosome</b>, so alleles are <b>inherited together</b>; the few recombinants come from <b>crossing over</b>'.",
            "Use the information in the question – if the passage says an allele is dominant, it is dominant.",
        ]),
    ], keys=[("Genotype", "The genetic constitution of an organism."), ("Phenotype", "Expression of the genotype and its interaction with the environment."),
             ("Autosomal linkage", "Two genes on the same autosome, so their alleles tend to be inherited together."), ("Epistasis", "Interaction where one gene masks or modifies the expression of another.")],
       mistakes=["Saying 9:3:3:1 is expected when genes are linked.", "Mentioning sex linkage without mentioning the X chromosome.",
                 "Comparing χ^2 with the critical value the wrong way round."]),

    Note("hardy-weinberg", [
        (W, [
            "Equations: '<b>p + q = 1</b>' (allele frequencies) and '<b>p^2 + 2pq + q^2 = 1</b>' (genotype frequencies). Write 2pq, not 2pq^2.",
            "Start from the <b>homozygous recessive</b> phenotype: q^2 = proportion showing the recessive phenotype → q = √(q^2) → p = 1 – q → carriers = 2pq.",
            "Annotate working: say which value is q^2, q, p, 2pq – unannotated equations score nothing.",
            "Assumptions: '<b>large population</b>, <b>random mating</b>, <b>no mutation</b>, <b>no selection</b>, <b>no migration</b> (immigration/emigration)'. Don't confuse these with mark-release-recapture assumptions.",
            "The principle predicts that allele frequencies <b>will not change</b> from generation to generation if these conditions hold; a change suggests selection or another factor is acting.",
        ]),
    ], keys=[("Hardy–Weinberg principle", "In a large, randomly mating population with no selection, mutation or migration, allele frequencies stay constant.")],
       mistakes=["Taking a dominant phenotype percentage as p^2.", "Using the frequency of individuals instead of alleles."]),

    Note("speciation", [
        ("Genetic drift", [
            "In small populations, <b>chance</b> events decide which alleles are passed on, so allele frequencies can change randomly, independent of selection. Drift has a much bigger effect in small populations.",
        ]),
        (W, [
            "Allopatric: '<b>geographical isolation</b> → populations separated → different <b>selection pressures</b> (or genetic drift) → different <b>mutations</b> → <b>allele frequencies change</b> differently → over many generations <b>reproductive isolation</b> → can no longer <b>interbreed to produce fertile offspring</b>'.",
            "Sympatric: 'in the <b>same area</b>; reproductive isolation arises from mutation (e.g. polyploidy) or from changes in behaviour, breeding season, or body shape (disruptive selection)'. Read the question – examiners see many allopatric answers to sympatric questions.",
            "Mechanisms of reproductive isolation: seasonal (different breeding times), behavioural (courtship), mechanical (genitalia), gametic, hybrid sterility.",
            "Finish with the definition of a new species – it often carries its own mark.",
        ]),
    ], keys=[("Reproductive isolation", "Two populations can no longer interbreed to produce fertile offspring."), ("Genetic drift", "Random change in allele frequencies, important in small populations.")],
       mistakes=["Describing allopatric speciation when asked about sympatric.", "Describing succession or natural selection when asked about speciation."]),

    Note("populations-ecosystems", [
        ("Sampling methods", [
            "<b>Random quadrats</b> for even distributions: lay out a grid, use a <b>random number generator</b> for coordinates, use <b>a large number</b> of quadrats, calculate a mean per quadrat, scale up to the whole area.",
            "<b>Transects</b> for changes along a gradient (e.g. shore, edge of a wood): belt or interrupted belt; record abiotic factors too.",
            "<b>Mark–release–recapture</b> for mobile animals: population = (number in first sample × number in second sample) ÷ number marked in second sample. Assumptions: marks not lost and do not affect survival (not more visible to predators); marked animals mix randomly; no births, deaths or migration between samples.",
        ]),
        ("Succession and conservation", [
            "<b>Pioneer species</b> colonise bare rock or sand → they change the abiotic conditions (add humus, soil depth, water retention) → <b>less hostile</b> for other species, which outcompete the pioneers → <b>biodiversity increases</b> → <b>climax community</b>.",
            "Conservation may <b>manage succession</b> (grazing, burning, mowing) to stop it reaching the climax and keep a valued habitat such as heathland.",
        ]),
        (W, [
            "Succession: 'each stage <b>changes the environment</b>, making it <b>more suitable</b> for other species'; 'an <b>increase in biodiversity</b> / number of species' – not 'more plants'.",
            "Population size limits: '<b>carrying capacity</b> is set by abiotic factors (light, temperature) and biotic factors (competition – intraspecific and interspecific, predation)'.",
            "Percentage cover: explain how you get a <b>mean</b> from many random quadrats, not only how to score one quadrat.",
            "Niche: 'the role of a species in its habitat; <b>no two species occupy exactly the same niche</b>'.",
        ]),
    ], keys=[("Carrying capacity", "The maximum population size an environment can support."), ("Climax community", "Final stable community in succession."),
             ("Niche", "The role of a species within its habitat, including its interactions with other organisms and the environment.")],
       mistakes=["Writing about succession when the question asks about sampling.", "Not saying 'large number' or 'random' quadrats.",
                 "Mixing up the assumptions of mark–release–recapture with those of Hardy–Weinberg."]),

    Note("gene-mutation", [
        ("Effects on the polypeptide", [
            "<b>Substitution</b>: one base replaced; may code for the same amino acid (degenerate code – silent), a different amino acid (missense), or a stop codon (nonsense).",
            "<b>Deletion / addition</b>: causes a <b>frameshift</b> – every triplet after the mutation changes, so many amino acids change; usually a non-functional protein.",
            "Also: duplication (frameshift), inversion (sequence reversed), translocation (bases moved to another part of the genome).",
            "Mutation rate is increased by <b>mutagenic agents</b> (ionising radiation, UV, some chemicals). Mutations occur <b>randomly</b> during DNA replication.",
        ]),
        (W, [
            "Chain of effect: 'mutation changes the <b>base sequence</b> → changes the <b>sequence of amino acids</b> (primary structure) → changes the position of <b>hydrogen/ionic/disulfide bonds</b> → <b>tertiary structure</b> changes → e.g. active site no longer complementary'.",
            "Silent mutation: 'the <b>genetic code is degenerate</b>, so the new triplet codes for the same amino acid'.",
            "Say the mutation produced 'a new <b>allele</b> of the gene'.",
            "Antibiotics do not cause mutations; they <b>select</b> bacteria already carrying resistance alleles.",
        ]),
    ], keys=[("Frameshift", "Shift in the reading frame caused by addition or deletion, changing every later triplet."), ("Mutagenic agent", "Factor that increases the rate of mutation.")],
       mistakes=["Assuming every mutation changes the primary structure.", "Using the complementary sequence instead of the coding sequence when reading a codon table."]),

    Note("stem-cells", [
        (W, [
            "Definitions: '<b>totipotent</b> – can divide and differentiate into <b>any</b> type of cell (including placenta)'; '<b>pluripotent</b> – almost any cell'; '<b>multipotent</b> – a limited number of types'; '<b>unipotent</b> – one type (e.g. cardiomyocytes)'.",
            "Specialisation: 'during development, totipotent cells <b>translate only part of their DNA</b>, so only some genes are expressed, giving specialised cells'.",
            "iPS cells: 'unipotent adult cells are made to express <b>transcription factors</b> associated with pluripotency, so genes that were switched off are switched on again'.",
            "Therapy: 'stem cells <b>divide</b> and <b>differentiate</b> into the required specialised cell (e.g. cone cells, β cells)'. Issues: embryo destruction, rejection, risk of tumours.",
        ]),
    ], keys=[("Totipotent", "Able to differentiate into any type of cell."), ("Induced pluripotent stem cell", "Adult cell reprogrammed to become pluripotent by transcription factors.")],
       mistakes=["Saying stem cells form a protein or pigment instead of a cell type.", "Confusing stem-cell therapy with gene therapy."]),

    Note("gene-regulation", [
        (W, [
            "Oestrogen: 'lipid-soluble, so <b>diffuses through the phospholipid bilayer</b>; binds to a <b>receptor</b> on a transcription factor, changing its shape; the transcription factor moves into the nucleus and binds to the <b>promoter</b> of a gene, <b>stimulating transcription</b>'.",
            "Transcription factors: 'bind to <b>specific base sequences</b> of DNA and <b>stimulate or inhibit transcription</b> by helping or preventing RNA polymerase binding'.",
            "Epigenetics: '<b>increased methylation of DNA</b> (CH_3 added to cytosine) or <b>decreased acetylation of histones</b> makes chromatin more condensed, so transcription factors cannot bind and the gene is <b>not transcribed</b>'. These changes are heritable but do not alter the base sequence.",
            "RNA interference: 'siRNA/miRNA binds to <b>complementary mRNA</b>; the mRNA is hydrolysed or blocked, so it is <b>not translated</b>'.",
            "Interpreting data: separate the step affected – transcription (mRNA levels change) or translation (mRNA present but no protein).",
        ]),
    ], keys=[("Transcription factor", "Protein that binds to DNA and controls transcription of a gene."), ("Epigenetics", "Heritable changes in gene function without changes to the base sequence."),
             ("Promoter", "DNA base sequence where RNA polymerase and transcription factors bind.")],
       mistakes=["Calling a change in gene expression 'a mutation'.", "Saying methylation changes the base sequence."]),

    Note("cancer", [
        (W, [
            "Tumour suppressor genes: '<b>slow cell division</b> / cause apoptosis; if <b>mutated</b> or <b>hypermethylated</b> they are not transcribed, so cell division is uncontrolled'.",
            "Oncogenes: 'a <b>mutation</b> or <b>hypomethylation</b> of a proto-oncogene <b>permanently activates</b> it, stimulating cell division'.",
            "Oestrogen and breast cancer: 'increased oestrogen (e.g. from fat tissue after menopause) can <b>activate</b> genes that promote cell division'.",
            "Benign tumours are slow growing, encapsulated, do not spread; malignant tumours grow quickly, invade tissues and <b>metastasise</b> through blood or lymph.",
            "Evidence: say whether the data show a <b>correlation</b> or a cause, and comment on sample size and other variables.",
        ]),
    ], keys=[("Metastasis", "Spread of cancer cells to other parts of the body to form secondary tumours."), ("Tumour suppressor gene", "Gene that slows cell division or triggers apoptosis.")],
       mistakes=["Writing about oncogenes when the data are about tumour suppressor genes.", "Treating correlation as proof of cause."]),

    Note("genome-projects", [
        (W, [
            "Genome: 'the complete set of genes/DNA <b>in a cell</b>'. Proteome: 'the <b>full range of proteins</b> that a cell is able to produce' (or coded by the genome).",
            "Simple organisms (prokaryotes): sequencing the genome lets us <b>determine the proteome</b>, useful for identifying <b>antigens for vaccines</b>.",
            "Complex organisms: <b>non-coding DNA</b> and <b>regulatory genes</b> mean the genome cannot easily be translated into the proteome.",
            "Sequencing methods are continually updated and automated, so it is faster and cheaper.",
        ]),
    ], keys=[("Proteome", "Full range of proteins that a cell is able to produce.")],
       mistakes=["Defining the proteome as 'all proteins produced by a species' or 'the expression of proteins'."]),

    Note("recombinant-dna", [
        ("PCR in detail", [
            "Mix the DNA fragment, <b>DNA nucleotides</b>, <b>primers</b> and <b>Taq (heat-stable) DNA polymerase</b>.",
            "<b>95 °C</b>: <b>hydrogen bonds break</b>, DNA strands separate. <b>~55 °C</b>: primers anneal to complementary bases at the ends of the fragment. <b>~72 °C</b>: DNA polymerase joins nucleotides to form new strands.",
            "Each cycle doubles the DNA: after n cycles, 2^n copies.",
        ]),
        (W, [
            "Restriction endonucleases: 'cut DNA at specific <b>recognition sequences</b> (palindromic), producing <b>sticky ends</b>; the active site is complementary to that base sequence'.",
            "Reverse transcriptase: 'makes <b>cDNA</b> from <b>mRNA</b>' (no introns – useful for putting human genes into bacteria).",
            "Vector: 'cut the plasmid with the <b>same restriction enzyme</b> so it has <b>complementary sticky ends</b>; <b>DNA ligase</b> joins the sugar-phosphate backbones (phosphodiester bonds)'. Add a <b>promoter</b> and <b>terminator</b> regions.",
            "Primers: 'short single strands of DNA, <b>complementary</b> to the bases at the start of the fragment; allow DNA polymerase to bind; two different primers because the strands have different base sequences'.",
            "Marker genes: 'identify cells that have taken up the plasmid' (antibiotic resistance, fluorescence).",
        ]),
    ], keys=[("Sticky ends", "Short single-stranded overhangs left by some restriction enzymes."), ("cDNA", "DNA made from mRNA by reverse transcriptase."),
             ("DNA ligase", "Enzyme that joins DNA fragments by forming phosphodiester bonds.")],
       mistakes=["Saying PCR heating 'hydrolyses' the DNA – it breaks hydrogen bonds.", "Confusing primers, probes and marker genes."]),

    Note("dna-probes", [
        (W, [
            "DNA probe: 'a <b>short, single-stranded</b> piece of DNA, <b>labelled</b> (radioactive or fluorescent), with a base sequence <b>complementary</b> to the target allele'.",
            "Method: 'DNA is cut and separated; strands made <b>single-stranded</b> (heat); probe added and <b>hybridises/binds</b> to the complementary sequence; wash off unbound probe; detect by autoradiography or UV light'.",
            "Uses: screening for inherited conditions, drug responses, health risks; supports <b>genetic counselling</b> and <b>personalised medicine</b>.",
            "Probes do not sequence a genome – they find one known sequence.",
        ]),
    ], keys=[("Hybridisation", "Binding of a single-stranded probe to a complementary DNA sequence."), ("Personalised medicine", "Treatment tailored to an individual's genotype.")],
       mistakes=["Leaving out 'single-stranded' and 'complementary' when defining a probe.", "Saying bases are exposed without saying the probe then binds."]),

    Note("fingerprinting", [
        (W, [
            "'Most of the genome is similar, but <b>VNTRs</b> (variable number tandem repeats) differ between individuals; the probability of two people having the same VNTRs is very low (except identical twins)'.",
            "Method: 'extract DNA → <b>PCR</b> to amplify → <b>restriction enzymes</b> cut either side of VNTRs → <b>gel electrophoresis</b> separates fragments by <b>length</b> (shorter ones move further towards the positive electrode) → probes/stain show the bands'.",
            "Interpreting: 'more matching bands → more closely related'; a child's bands each match one parent.",
            "Uses: forensics, paternity, determining genetic relationships, genetic variability within populations, medical diagnosis, plant and animal breeding.",
        ]),
    ], keys=[("VNTR", "Repeated base sequences in non-coding DNA whose number varies between individuals."), ("Gel electrophoresis", "Separates DNA fragments by length using an electric field.")],
       mistakes=["Naming electrophoresis without saying it separates fragments by length.", "Describing the technique when the question asks you to interpret the gel."]),
]
