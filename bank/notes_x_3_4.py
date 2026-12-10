"""Extra revision notes for Topics 3 and 4, aimed at exam answers (merged into notes_3_4.py by build.py)."""
from gen.model import Note

W = "How to word it for the marks"

NOTES = [
    Note("sa-volume", [
        ("Applying the idea", [
            "As an organism gets bigger its volume increases faster than its surface area, so its <b>surface area to volume ratio falls</b>.",
            "Small organisms with a large SA:V can rely on <b>diffusion across their body surface</b>; larger organisms need specialised exchange surfaces and a mass transport system because diffusion distances are too long.",
            "Small mammals lose heat faster (larger SA:V), so they have a <b>higher metabolic rate per gram</b> and need to eat more for their size; adaptations include compact shape, thick fur, hibernation.",
            "Flat and thin organisms (flatworms) and long thin ones increase SA:V; leaves are thin and flat for the same reason.",
        ]),
        (W, [
            "State the relationship first: '<b>the larger the organism, the smaller its surface area to volume ratio</b>'.",
            "Then link: 'so a <b>longer diffusion distance</b> / <b>less surface for exchange per unit volume</b>, so diffusion alone is too slow to supply all cells'.",
            "SA:V = surface area ÷ volume (not the other way round). Give it as a ratio, e.g. 3:1 or 3.0, to the significant figures asked for.",
            "Heat: 'larger SA:V → <b>more heat lost per unit volume</b> → <b>more respiration</b> needed to maintain body temperature → higher metabolic rate'.",
        ]),
    ], keys=[("Metabolic rate", "Rate at which an organism uses energy, often measured as oxygen consumption per gram per hour.")],
       mistakes=["Dividing volume by surface area.", "Talking only about diffusion distance when the question asks for the relationship between size and SA:V.",
                 "Ignoring the requested number of significant figures."]),

    Note("gas-exchange", [
        ("Common adaptations to learn as a set", [
            "<b>Large surface area</b> (many alveoli; many gill filaments and lamellae; many tracheoles; spongy mesophyll), <b>short diffusion pathway</b> (one-cell-thick walls, squamous epithelium, tracheoles end close to cells, thin leaves), <b>steep concentration gradient</b> (ventilation, blood flow, counter-current flow).",
            "Insects: spiracles can close to reduce water loss; abdominal pumping ventilates; at high activity, lactate in muscles lowers water potential, so water moves out of tracheoles by osmosis and gases diffuse faster through air.",
            "Leaves balance gas exchange against water loss: xerophytes have sunken stomata, hairs, rolled leaves and a thick waxy cuticle, which trap moist air and reduce the water potential gradient.",
        ]),
        ("Ventilation in humans", [
            "<b>Inspiration</b>: external intercostal muscles contract, internal relax, <b>ribcage moves up and out</b>; diaphragm contracts and flattens; <b>volume of thoracic cavity increases</b>, <b>pressure decreases</b> below atmospheric, air moves in.",
            "<b>Expiration</b> (at rest): external intercostals and diaphragm relax; elastic recoil of lungs; volume decreases, pressure increases, air moves out. Forced expiration uses internal intercostals.",
            "Pulmonary ventilation = tidal volume × ventilation rate. FEV1 and FVC values show restrictive (fibrosis) or obstructive (asthma, emphysema) disease.",
        ]),
        (W, [
            "Counter-current: 'blood and water flow in <b>opposite directions</b>, so a <b>diffusion/concentration gradient is maintained along the whole length</b> of the gill lamella' – this is the marking point, not just 'more oxygen diffuses'.",
            "Oxygen into alveolar capillaries: 'air in trachea → bronchi → bronchioles → alveoli; oxygen <b>diffuses</b> down its gradient across the <b>alveolar epithelium</b> and <b>capillary endothelium</b>'.",
            "Stomata open to allow <b>gas exchange</b> (CO_2 in for photosynthesis); water loss is a consequence.",
            "Use '<b>thoracic cavity</b>' – examiners do not credit 'chest' or 'chest cavity'.",
            "Fibrosis/emphysema: 'thicker alveolar walls → longer diffusion pathway', or 'alveoli break down → reduced surface area', so slower diffusion and less oxygen into blood.",
        ]),
    ], keys=[("Tidal volume", "Volume of air breathed in or out in one normal breath."), ("Counter-current flow", "Two fluids flowing in opposite directions so a concentration gradient is maintained along the whole exchange surface."),
             ("Tracheole", "Fine tube at the end of an insect's tracheal system, supplying gases directly to cells.")],
       mistakes=["Describing only the route air takes when asked how the ventilation mechanism works.", "Saying intercostal muscles 'pull the diaphragm down'.",
                 "Writing vague comparisons ('gills are thicker') instead of naming the feature and its effect on diffusion.",
                 "Confusing the counter-current system in gills with the single circulation of fish."]),

    Note("digestion", [
        ("The detail examiners want", [
            "<b>Carbohydrates</b>: amylase (saliva, pancreas) hydrolyses starch to maltose; <b>membrane-bound disaccharidases</b> (maltase, sucrase, lactase) on the epithelial cells of the ileum hydrolyse disaccharides to monosaccharides.",
            "<b>Proteins</b>: <b>endopeptidases</b> hydrolyse peptide bonds <b>within</b> the polypeptide, making more ends; <b>exopeptidases</b> hydrolyse bonds at the <b>ends</b>, removing single amino acids; <b>membrane-bound dipeptidases</b> hydrolyse dipeptides.",
            "<b>Lipids</b>: bile salts <b>emulsify</b> lipids into smaller droplets (larger surface area for lipase); lipase hydrolyses ester bonds to <b>monoglycerides and fatty acids</b>; these associate with bile salts to form <b>micelles</b>.",
            "Micelles carry monoglycerides and fatty acids to the epithelial cell; they are released and <b>diffuse</b> across the membrane (lipid-soluble). Inside, they recombine to triglycerides in the smooth ER, are packaged with proteins into <b>chylomicrons</b> in the Golgi, and leave by exocytosis into lacteals.",
            "Amino acids and monosaccharides enter epithelial cells by <b>co-transport with Na^+</b>.",
        ]),
        (W, [
            "Endopeptidase advantage: '<b>more ends</b> for exopeptidases to act on, so faster digestion'.",
            "Microvilli: '<b>folds of the cell-surface membrane</b> of epithelial cells, increasing surface area'. Villi are multicellular projections of the ileum wall.",
            "Emulsification is <b>physical</b> (no bonds hydrolysed); micelles are made by association of products with bile salts – keep these separate.",
            "Water absorption: say where water moves 'from the lumen of the ileum <b>into epithelial cells/blood</b> by <b>osmosis</b>' because absorption of solutes lowers water potential in the cells.",
        ]),
    ], keys=[("Micelle", "Small water-soluble droplet of bile salts, fatty acids and monoglycerides."), ("Chylomicron", "Lipoprotein made in epithelial cells that carries triglycerides into the lymph."),
             ("Membrane-bound enzyme", "Digestive enzyme attached to the cell-surface membrane of ileum epithelial cells.")],
       mistakes=["Saying emulsification forms micelles or hydrolyses lipids.", "Mixing up endo- and exopeptidases.",
                 "Saying micelles diffuse across the membrane as whole units.", "Confusing microvilli with villi."]),

    Note("haemoglobin", [
        ("Reading curves in context", [
            "A curve <b>to the left</b> means a higher affinity: the haemoglobin loads oxygen more readily at low partial pressures (fetus, lugworm, llama at altitude).",
            "A curve <b>to the right</b> means a lower affinity: oxygen <b>unloads more readily</b> to respiring tissues (high CO_2 – Bohr effect; small mammals with a high metabolic rate).",
            "The S shape comes from <b>cooperative binding</b>: the first oxygen is hard to bind; binding changes the quaternary structure so the 2nd and 3rd bind more easily; the 4th is harder again because few sites remain.",
        ]),
        (W, [
            "Loading: 'at the lungs (high pO_2) haemoglobin has a high affinity for oxygen, so oxygen <b>associates/loads</b>'. Unloading: 'at respiring tissues (low pO_2) affinity is lower so oxygen <b>dissociates/unloads</b>'.",
            "Bohr effect: 'high CO_2 concentration (from respiration) <b>lowers pH</b>, changing the shape of haemoglobin, so <b>affinity decreases</b> and more oxygen is unloaded'.",
            "Answer the question asked: if it is about a specific haemoglobin or a poison like carbon monoxide, explain what happens in that case rather than reciting the general curve.",
            "Quote the change on the graph: 'at a pO_2 of 4 kPa, saturation falls from 75% to 50%'.",
        ]),
    ], keys=[("Affinity", "How readily haemoglobin binds oxygen."), ("Partial pressure (pO2)", "Measure of oxygen concentration in a mixture of gases or in blood."),
             ("Bohr effect", "Increase in CO_2 shifts the dissociation curve to the right.")],
       mistakes=["Bringing in the Bohr shift when the question is not about CO_2 or pH.", "Saying a left-shifted curve 'loads oxygen more readily' when the context means the haemoglobin will not load (e.g. carbon monoxide blocks binding)."]),

    Note("circulation", [
        ("Structure and function of vessels", [
            "<b>Arteries</b>: thick <b>elastic tissue</b> stretches during systole and <b>recoils</b> during diastole, smoothing blood flow and maintaining pressure; thick <b>smooth muscle</b>; folded, smooth endothelium reduces friction; thick wall withstands high pressure.",
            "<b>Arterioles</b>: more muscle; muscle <b>contracts to constrict</b> the lumen and reduce blood flow to capillaries (or relaxes to increase flow).",
            "<b>Capillaries</b>: wall one cell thick (endothelium) → short diffusion pathway; narrow lumen slows blood and brings red cells close to tissues; many, branched → large surface area; gaps allow tissue fluid to form.",
            "<b>Veins</b>: wide lumen, thin walls, little elastic tissue, <b>valves</b> prevent backflow; skeletal muscles squeeze veins.",
        ]),
        ("Cardiac cycle and pressure graphs", [
            "Valves open and close because of <b>pressure differences</b>: an AV valve closes when ventricular pressure exceeds atrial pressure; a semilunar valve opens when ventricular pressure exceeds aortic pressure.",
            "Cardiac output = stroke volume × heart rate. Find heart rate from a trace: 60 ÷ time of one cycle (s).",
        ]),
        (W, [
            "Tissue fluid formation: 'at the arteriole end, <b>hydrostatic pressure</b> is higher than the osmotic effect, so water and small molecules are <b>forced out</b> of the capillary'.",
            "Return: 'plasma proteins remain in the capillary, so <b>water potential of the blood is lower</b>; at the venule end, <b>water moves back by osmosis</b>; excess is returned by the <b>lymph</b>'. Say water returns by osmosis, not 'tissue fluid'.",
            "Artery recoil: 'elastic tissue <b>stretches</b> when the ventricle contracts and <b>recoils</b> to <b>maintain/smooth pressure</b>' – muscle does not pump blood.",
            "Valve answers: name the valve, the chambers and the pressure comparison.",
        ]),
    ], keys=[("Hydrostatic pressure", "Pressure exerted by a fluid, e.g. blood pressure in capillaries."), ("Stroke volume", "Volume of blood pumped by one ventricle in one beat.")],
       mistakes=["Saying muscle in artery walls pumps blood.", "Saying proteins move out to change the water potential of tissue fluid.",
                 "Saying tissue fluid (rather than water) returns by osmosis."]),

    Note("plant-transport", [
        ("Explaining the processes in sequence", [
            "<b>Cohesion–tension</b>: water evaporates from mesophyll cells into air spaces and diffuses out through stomata (transpiration) → lowers water potential of mesophyll cells → water drawn from xylem → <b>tension</b> in the xylem → water molecules held together by <b>cohesion</b> (hydrogen bonds) → a <b>continuous column</b> of water pulled up; adhesion to xylem walls helps.",
            "Evidence: xylem diameter decreases during the day (tension); a broken vessel draws in air rather than leaking water.",
            "<b>Mass flow in phloem</b>: at the source, sucrose is actively loaded into companion cells (H^+ pumped out, then <b>co-transport of H^+ and sucrose</b> back in) and moves into sieve tubes → lowers water potential → water enters <b>by osmosis</b> from xylem → <b>high hydrostatic pressure</b>; at the sink, sucrose is used or stored and removed (active transport/facilitated diffusion) → water leaves → lower pressure; solution moves from high to low pressure.",
            "Evidence for mass flow: ringing experiments (swelling above the ring), radioactive tracers, aphid stylets showing pressure. Against: sucrose moves to different sinks at different rates; sieve plates would hinder flow.",
        ]),
        (W, [
            "Name it: '<b>mass flow</b>' in phloem; '<b>cohesion–tension</b>' in xylem. Diffusion along phloem earns nothing.",
            "Factors on transpiration: give the reason – 'higher temperature gives water molecules <b>more kinetic energy</b> so faster evaporation'; 'wind removes water vapour, <b>maintaining the water potential gradient</b>'; 'light opens stomata'.",
            "Potometer: it measures <b>water uptake</b>, which is only an estimate of transpiration because some water is used in photosynthesis or to keep cells turgid. Cut shoots underwater, seal joints, keep conditions constant, let it equilibrate.",
        ]),
    ], keys=[("Transpiration", "Evaporation of water from leaves through stomata."), ("Source", "Where assimilates are produced or released (leaves, storage organs)."),
             ("Sink", "Where assimilates are used or stored (roots, growing points, fruits).")],
       mistakes=["Describing sucrose diffusing along the phloem.", "Getting H^+ movements wrong in phloem loading (pumped out, then co-transported back in with sucrose).",
                 "Mentioning a 'water column' but not explaining how tension is created."]),

    Note("dna-chromosomes", [
        ("Comparing DNA in cells", [
            "Eukaryotic nuclear DNA: <b>long, linear</b>, associated with <b>histones</b> (forming chromosomes). Prokaryotic DNA: <b>short, circular</b>, not associated with histones. Mitochondria and chloroplasts contain short, circular DNA like prokaryotes.",
            "A gene is a <b>base sequence</b> of DNA that codes for the amino acid sequence of a polypeptide or for a functional RNA (rRNA, tRNA). Its fixed position on a chromosome is its <b>locus</b>.",
            "Much nuclear DNA does not code for polypeptides: <b>introns</b> within genes and <b>multiple repeats</b> between genes.",
        ]),
        (W, [
            "The genetic code is '<b>triplet</b>' (three bases code for one amino acid), '<b>universal</b>' (same triplets code for the same amino acids in all organisms), '<b>non-overlapping</b>' (each base read once) and '<b>degenerate</b>' (more than one triplet for most amino acids).",
            "Say 'the <b>genetic code</b> is degenerate', never 'amino acids are degenerate'. The base sequence determines the amino acid sequence – not the other way round.",
            "Why a mutation may have no effect: 'the code is <b>degenerate</b>, so the new triplet may code for the <b>same amino acid</b>', or 'the mutation is in an <b>intron</b>'.",
        ]),
    ], keys=[("Locus", "The position of a gene on a chromosome."), ("Intron", "Non-coding base sequence within a gene."), ("Exon", "Coding base sequence within a gene.")],
       mistakes=["Leaving out 'base' when describing DNA or RNA sequences – always write 'base sequence'.", "Describing the genome as 'all the DNA in a population or species' – it is all the DNA in a cell."]),

    Note("protein-synthesis", [
        ("Comparisons", [
            "mRNA vs tRNA: mRNA is a <b>linear/straight</b> single strand with <b>codons</b>; tRNA is folded into a <b>clover-leaf</b> held by hydrogen bonds, has an <b>anticodon</b> and an <b>amino acid binding site</b>.",
            "DNA vs mRNA: double vs single strand; deoxyribose vs ribose; thymine vs uracil; DNA is much longer; DNA has histones (in eukaryotes).",
            "Pre-mRNA in eukaryotes contains introns; <b>splicing</b> removes them. Prokaryotic mRNA is not spliced.",
        ]),
        (W, [
            "Transcription: '<b>DNA helicase</b> breaks hydrogen bonds; one strand acts as the <b>template</b>; free <b>RNA nucleotides</b> align by <b>complementary base pairing</b> (U with A); <b>RNA polymerase</b> joins them, forming phosphodiester bonds; pre-mRNA is <b>spliced</b> to remove introns'.",
            "Translation: 'mRNA attaches to a <b>ribosome</b>; tRNA <b>anticodons</b> bind to complementary <b>codons</b>; each tRNA carries a specific amino acid; ribosome holds two tRNAs; <b>peptide bonds</b> form between amino acids (condensation, using <b>ATP</b>); ribosome moves along the mRNA to the next codon; stops at a <b>stop codon</b>'.",
            "Remember ATP is used to attach amino acids to tRNA and in forming peptide bonds – a frequent missing mark.",
            "Data questions: work through DNA triplet → mRNA codon (complementary, U for T) → tRNA anticodon (same as DNA triplet but U for T).",
        ]),
    ], keys=[("Codon", "Three bases on mRNA that code for an amino acid."), ("Anticodon", "Three bases on tRNA complementary to a codon."), ("Splicing", "Removal of introns from pre-mRNA.")],
       mistakes=["Saying 'mRNA has codons but tRNA does not' as a structural comparison.", "Calling mRNA 'single-stranded' to contrast it with tRNA – tRNA is also single-stranded.",
                 "Saying DNA polymerase is involved in transcription."]),

    Note("meiosis", [
        ("How meiosis gives variation", [
            "<b>Crossing over</b> (prophase I): homologous chromosomes pair up and chromatids <b>exchange sections</b> at chiasmata, producing new combinations of alleles.",
            "<b>Independent segregation</b> (metaphase/anaphase I): homologous pairs line up randomly, so each gamete gets a random mix of maternal and paternal chromosomes. Number of combinations = 2^n (n = number of homologous pairs).",
            "<b>Random fertilisation</b> adds further variation: any gamete can fuse with any other.",
            "<b>Non-disjunction</b>: homologous chromosomes (meiosis I) or chromatids (meiosis II) fail to separate, so gametes have one too many or one too few chromosomes (e.g. trisomy 21).",
        ]),
        (W, [
            "Independent segregation: '<b>homologous chromosomes</b> pair up and are <b>randomly arranged</b>, so <b>different combinations of maternal and paternal chromosomes/alleles</b> go into gametes'. Always mention homologous pairs.",
            "Crossing over: '<b>chromatids of homologous chromosomes</b> twist round each other and <b>exchange sections/alleles</b>, giving <b>new combinations of alleles</b>'. Naming 'chiasma' alone does not earn the mark.",
            "Finish the argument: 'so <b>genetically different gametes</b> are produced, increasing genetic variation in the offspring'.",
            "Meiosis vs mitosis: two divisions vs one; four genetically different haploid cells vs two identical diploid; homologous chromosomes pair and separate in meiosis only.",
        ]),
    ], keys=[("Homologous chromosomes", "Pair of chromosomes with the same genes at the same loci, one from each parent."), ("Haploid", "One set of chromosomes (n)."),
             ("Non-disjunction", "Failure of chromosomes or chromatids to separate in meiosis.")],
       mistakes=["Describing independent segregation without mentioning homologous pairs.", "Stopping before saying the result is genetically different gametes.",
                 "Writing about new alleles from migration when the question is about meiosis."]),

    Note("natural-selection", [
        (W, [
            "Use the sequence: '<b>random mutation</b> creates a new allele → some individuals have an advantageous allele → they are more likely to <b>survive and reproduce</b> → pass on the allele to offspring → <b>allele frequency increases</b> over many generations'.",
            "Selection acts on <b>phenotypes</b>, changing <b>allele frequencies</b>. Organisms do not mutate 'in order to' adapt and individuals do not evolve.",
            "Directional: 'one extreme is favoured, the mean shifts' (e.g. antibiotic resistance). Stabilising: 'the mean is favoured, extremes selected against, the range/standard deviation narrows' (e.g. human birth mass).",
            "Adaptations: classify as anatomical, physiological or behavioural and link each to survival in the stated environment.",
            "Antibiotic resistance: 'antibiotics kill non-resistant bacteria; resistant ones survive and reproduce (binary fission); allele passed on (also via plasmids)'.",
        ]),
    ], keys=[("Allele frequency", "Proportion of all alleles of a gene in a population that are one particular allele."),
             ("Selection pressure", "An environmental factor that affects the chance of survival of individuals with certain phenotypes.")],
       mistakes=["Saying organisms 'mutate to adapt' or 'become immune'.", "Saying bacteria develop resistance because they are exposed to antibiotics.",
                 "Describing speciation when the question asks only about natural selection."]),

    Note("taxonomy", [
        ("Behaviour and classification", [
            "Courtship behaviour is <b>species-specific</b>: only members of the same species respond, so it allows recognition of the same species and of a mate that is sexually mature/receptive, reducing wasted energy and preventing interbreeding.",
            "Phylogenetic classification groups organisms by <b>evolutionary relationships</b> into a hierarchy (domain, kingdom, phylum, class, order, family, genus, species) with no overlap between groups.",
            "Modern methods compare <b>DNA base sequences</b>, mRNA sequences and <b>amino acid sequences</b> of proteins; more similarity means a more recent common ancestor.",
        ]),
        (W, [
            "Species: 'organisms that can <b>interbreed</b> to produce <b>fertile offspring</b>'.",
            "Binomial name: '<b>genus</b> and <b>species</b>', e.g. <i>Homo sapiens</i> – genus capitalised.",
            "Hierarchy: 'groups within groups; <b>no overlap</b>'.",
            "Interpreting data: 'the fewer differences in the base/amino acid sequence, the <b>more closely related</b> – they share a <b>more recent common ancestor</b>'.",
        ]),
    ], keys=[("Phylogeny", "Evolutionary history of a group of organisms."), ("Hierarchy", "Smaller groups arranged within larger groups with no overlap.")],
       mistakes=["Saying organisms that look similar must be closely related.", "Saying an organism is renamed because it has mutated."]),

    Note("biodiversity", [
        ("Index of diversity", [
            "d = N(N – 1) ÷ Σn(n – 1), where N is the total number of organisms of all species and n the number of each species.",
            "The index takes account of <b>both the number of species</b> (species richness) <b>and the number of individuals of each species</b> (evenness), so it is a better measure than richness alone.",
            "A higher index means greater diversity; more species usually means more niches and more stable food webs.",
        ]),
        (W, [
            "Farming: 'removing hedgerows / <b>monoculture</b> / pesticides / filling ponds → <b>fewer habitats and food sources</b> → fewer species → lower biodiversity'. Conservation: hedges, field margins, reduced pesticide, set-aside, mixed cropping.",
            "Talk about '<b>more species</b>' or 'higher biodiversity', not 'more plants' or 'more animals'.",
            "Species richness: '<b>number of different species</b> in a community'. Index of diversity also uses '<b>number of individuals of each species</b>' – make the difference clear.",
        ]),
    ], keys=[("Species richness", "Number of different species in a community."), ("Index of diversity", "Measure of biodiversity that accounts for the number of species and the number of individuals of each.")],
       mistakes=["Writing 'count the number of species and individuals' without making clear which is needed for which measure."]),

    Note("investigating-diversity", [
        (W, [
            "Genetic diversity can be compared using <b>frequency of measurable characteristics</b>, <b>base sequences of DNA</b>, <b>base sequences of mRNA</b>, or <b>amino acid sequences</b> of proteins encoded by DNA.",
            "Gene technology has <b>replaced</b> observable characteristics because sequences are more precise and are not affected by environment.",
            "Sampling: 'take a large number of <b>random</b> samples' (random coordinates from a grid), so the sample is representative and not biased; calculate a mean and a standard deviation.",
            "Isolation: 'small population → <b>small gene pool</b> → <b>low genetic diversity</b>' (founder effect, bottlenecks).",
        ]),
    ], keys=[("Gene pool", "All the alleles of all the genes in a population."), ("Genetic bottleneck", "Large reduction in population size, reducing genetic diversity.")],
       mistakes=["Confusing measuring the abundance of one species with measuring diversity.", "Omitting 'random' when describing how to sample."]),
]
