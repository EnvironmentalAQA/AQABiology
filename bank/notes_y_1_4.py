"""In-depth notes, topics 1–4: processes explained step by step and a model answer written to the mark scheme."""
from gen.model import Note


def D(topic, depth, model=None, mistakes=()):
    secs = [("In depth: step by step", depth)]
    if model:
        secs.append(("Model answer: " + model[0], model[1]))
    return Note(topic, secs, mistakes=list(mistakes))


NOTES = [
    D("skills", [
        "Standard deviation shows the spread of data around the mean; overlapping standard deviations (or error bars) suggest the difference may not be significant.",
        "Choosing a test: chi-squared for categorical data compared with expected values; Student's t-test to compare two means; Spearman's rank or Pearson's correlation for relationships.",
        "Null hypothesis: there is no difference/association. If the calculated value exceeds the critical value at p = 0.05, reject the null hypothesis – the result is significant, less than 5% probability it is due to chance.",
        "Rate from a graph: draw a tangent and find its gradient; give units (e.g. cm³ min⁻¹).",
        "Magnification = image size ÷ actual size; convert units carefully (1 mm = 1000 µm).",
    ], ("Explain why a student used a t-test and what a significant result would show (3)", [
        "The data are continuous measurements from two groups, and the test compares the two means.",
        "If the calculated t-value is greater than the critical value at p = 0.05, reject the null hypothesis.",
        "There is a significant difference between the means; the probability that it is due to chance is less than 5%.",
    ])),
    D("monomers", [
        "Condensation: two monomers join, forming a chemical bond and releasing a water molecule. Hydrolysis: a bond is broken using a water molecule.",
        "Glycosidic bonds join monosaccharides, ester bonds join fatty acids to glycerol, peptide bonds join amino acids, phosphodiester bonds join nucleotides.",
    ]),
    D("carbohydrates", [
        "α-glucose and β-glucose differ in the position of the OH on carbon 1. Maltose = glucose + glucose; sucrose = glucose + fructose; lactose = glucose + galactose.",
        "Starch (plants): amylose (unbranched, helical, compact) and amylopectin (branched, many ends for rapid hydrolysis); insoluble so no effect on water potential.",
        "Glycogen (animals): more highly branched than amylopectin, so hydrolysed more rapidly – suits animals' higher metabolic rate.",
        "Cellulose: β-glucose, every other molecule inverted; straight unbranched chains linked by hydrogen bonds into microfibrils – provides strength to cell walls.",
        "Tests: Benedict's for reducing sugars (brick-red precipitate); non-reducing sugars – boil with acid, neutralise, then Benedict's; iodine for starch (blue-black).",
    ], ("Explain how the structure of cellulose is related to its function (4)", [
        "Made of β-glucose; alternate molecules are inverted.",
        "Forms long, straight, unbranched chains.",
        "Chains are linked by many hydrogen bonds to form microfibrils.",
        "Microfibrils provide strength and support to plant cell walls.",
    ])),
    D("lipids", [
        "Triglycerides: one glycerol + three fatty acids joined by ester bonds in condensation reactions. Saturated fatty acids have no C=C double bonds; unsaturated have one or more.",
        "Properties: high ratio of C–H bonds (energy store), insoluble (no effect on water potential), low density (buoyancy).",
        "Phospholipids: one fatty acid replaced by a phosphate group – hydrophilic head and hydrophobic tails; form bilayers in membranes.",
        "Emulsion test: shake with ethanol, add water – a milky white emulsion indicates lipid.",
    ]),
    D("proteins", [
        "Amino acids have an amine group, a carboxyl group and a variable R group. Peptide bonds form by condensation.",
        "Primary structure: sequence of amino acids. Secondary: α-helix or β-pleated sheet held by hydrogen bonds. Tertiary: 3D folding held by hydrogen, ionic and disulfide bonds. Quaternary: more than one polypeptide (haemoglobin).",
        "Biuret test: lilac/purple indicates protein.",
    ], ("Explain how a change in primary structure can stop an enzyme working (3)", [
        "Change in sequence of amino acids changes the position of hydrogen, ionic and disulfide bonds.",
        "Changes the tertiary structure, so the shape of the active site changes.",
        "Substrate no longer complementary, so no enzyme–substrate complexes form.",
    ])),
    D("enzymes", [
        "Induced fit model: the active site changes shape slightly as the substrate binds, putting strain on bonds and lowering activation energy.",
        "Temperature: rate increases with kinetic energy and collisions until the optimum; above it, hydrogen and ionic bonds break, the active site changes shape and the enzyme denatures.",
        "pH: changes in H⁺ concentration disrupt ionic and hydrogen bonds in the tertiary structure.",
        "Competitive inhibitors bind to the active site (effect reduced by more substrate); non-competitive inhibitors bind elsewhere and change the active site shape (more substrate does not help).",
    ], ("Explain why increasing substrate concentration reduces the effect of a competitive inhibitor (3)", [
        "The inhibitor is similar in shape to the substrate and binds to the active site.",
        "With more substrate, the substrate is more likely to collide with the active site than the inhibitor.",
        "More enzyme–substrate complexes form.",
    ])),
    D("nucleic-acids", [
        "DNA nucleotide: deoxyribose, phosphate group, base (A, T, C, G). RNA: ribose, uracil instead of thymine, single-stranded, shorter.",
        "DNA double helix: two antiparallel strands, complementary base pairing (A–T two hydrogen bonds, C–G three), phosphodiester backbone.",
    ]),
    D("dna-replication", [
        "Semi-conservative replication: DNA helicase breaks hydrogen bonds between bases; both strands act as templates; free nucleotides pair by complementary base pairing; DNA polymerase joins adjacent nucleotides by condensation (forming phosphodiester bonds); each new molecule has one original and one new strand.",
        "Meselson and Stahl: bacteria grown in ¹⁵N then ¹⁴N; after one generation DNA was intermediate density – supports semi-conservative replication.",
        "DNA polymerase is specific to the 3' end – adds nucleotides in the 5' to 3' direction.",
    ], ("Describe semi-conservative replication (5)", [
        "DNA helicase breaks hydrogen bonds between complementary bases.",
        "Both strands act as templates.",
        "Free DNA nucleotides attracted to exposed bases by complementary base pairing.",
        "DNA polymerase joins adjacent nucleotides by condensation reactions to form phosphodiester bonds.",
        "Each new DNA molecule contains one original strand and one new strand.",
    ])),
    D("atp", [
        "ATP: adenine, ribose and three phosphate groups. Hydrolysed by ATP hydrolase to ADP + Pi, releasing energy in small, manageable amounts.",
        "Uses: active transport, muscle contraction, phosphorylation of other molecules to make them more reactive.",
        "Resynthesis by ATP synthase in respiration and photosynthesis (condensation).",
    ]),
    D("water", [
        "Polar molecule; hydrogen bonds give high specific heat capacity (stable temperature), high latent heat of vaporisation (cooling by sweating), cohesion (transpiration stream), and solvent properties.",
    ]),
    D("ions", [
        "Hydrogen ions determine pH; iron ions in haemoglobin; sodium ions in co-transport of glucose and amino acids; phosphate ions in DNA, ATP and phospholipids.",
    ]),
    D("eukaryotic-cells", [
        "Organelles: nucleus, mitochondria, chloroplasts, Golgi apparatus, lysosomes, ribosomes, rough and smooth ER, cell wall, vacuole.",
        "Protein secretion pathway: ribosomes on rough ER → transported in vesicles to Golgi → modified and packaged → vesicles fuse with cell membrane (exocytosis).",
    ], ("Describe how a protein is produced and secreted (5)", [
        "Transcribed in the nucleus; mRNA leaves through a nuclear pore.",
        "Translated on ribosomes on the rough ER.",
        "Transported through the ER, then in vesicles to the Golgi apparatus.",
        "Modified (e.g. glycoprotein) and packaged into vesicles.",
        "Vesicles move to and fuse with the cell-surface membrane; exocytosis.",
    ])),
    D("prokaryotes-viruses", [
        "Prokaryotes: no nucleus, circular DNA, plasmids, smaller 70S ribosomes, murein cell wall, sometimes capsule and flagella. Binary fission: replication of circular DNA and plasmids, division of cytoplasm.",
        "Viruses: acellular, nucleic acid in a capsid, attachment proteins; replicate only inside host cells.",
    ]),
    D("studying-cells", [
        "Light microscope: low resolution (about 0.2 µm), live specimens, colour. TEM: highest resolution, thin dead specimens, 2D images. SEM: 3D images of surfaces, lower resolution than TEM.",
        "Cell fractionation: homogenise in cold (reduce enzyme activity), isotonic (prevent osmosis), buffered (prevent pH change) solution; filter; ultracentrifugation – nuclei pellet first, then mitochondria, then ribosomes.",
    ], ("Explain why the solution used in cell fractionation is ice-cold, isotonic and buffered (3)", [
        "Ice-cold: reduce enzyme activity that would break down organelles.",
        "Isotonic: prevent osmotic movement of water, so organelles do not burst or shrink.",
        "Buffered: maintain pH so proteins and enzymes are not denatured.",
    ])),
    D("cell-cycle", [
        "Interphase: DNA replication, organelle duplication, growth. Mitosis: prophase (chromosomes condense, nuclear envelope breaks down), metaphase (chromosomes line up at the equator attached to spindle fibres by centromeres), anaphase (sister chromatids pulled to opposite poles), telophase (nuclear envelopes reform). Cytokinesis divides the cytoplasm.",
        "Mitotic index = cells in mitosis ÷ total cells.",
        "Cancer: uncontrolled cell division; treatments target the cell cycle (e.g. preventing DNA replication or spindle formation).",
    ]),
    D("membranes", [
        "Fluid mosaic model: phospholipid bilayer with proteins, cholesterol (restricts movement, reduces fluidity), glycoproteins and glycolipids.",
        "Diffusion, facilitated diffusion (channel and carrier proteins), osmosis (water potential), active transport (carrier proteins, ATP), co-transport (sodium–glucose in the ileum).",
    ], ("Explain how glucose is absorbed by co-transport in the ileum (5)", [
        "Sodium ions actively transported out of epithelial cells into the blood by the sodium–potassium pump, using ATP.",
        "This creates a sodium ion concentration gradient between the lumen and the epithelial cell.",
        "Sodium ions diffuse into the cell with glucose through a co-transporter protein.",
        "Glucose moves against its concentration gradient into the cell.",
        "Glucose moves by facilitated diffusion into the blood.",
    ])),
    D("immunity", [
        "Antigens: molecules (often proteins) that generate an immune response. Phagocytosis: phagocyte engulfs pathogen, phagosome fuses with lysosome, lysozymes hydrolyse the pathogen; antigens presented.",
        "Cellular response: T helper cells bind to antigen-presenting cells, stimulate cytotoxic T cells, B cells and phagocytes. Humoral response: clonal selection of B cells, plasma cells secrete antibodies, memory cells formed.",
        "Antibody structure: four polypeptide chains; variable region with antigen-binding site; forms antigen–antibody complexes leading to agglutination.",
        "Vaccines, herd immunity, active and passive immunity. HIV: attaches to helper T cells, reverse transcriptase makes DNA from RNA; destroys helper T cells, causing AIDS.",
        "ELISA test detects antigens or antibodies using enzyme-linked antibodies and a colour change.",
    ], ("Describe the role of B cells in the secondary immune response (4)", [
        "Memory B cells recognise and bind to the antigen.",
        "They divide rapidly by mitosis (clonal expansion).",
        "Differentiate into plasma cells.",
        "Plasma cells secrete large amounts of specific antibodies quickly.",
    ])),
    D("sa-volume", [
        "Larger organisms have a smaller surface area to volume ratio, so need specialised exchange surfaces and mass transport systems.",
    ]),
    D("gas-exchange", [
        "Fish: gill filaments and lamellae, counter-current flow maintains a concentration gradient along the whole length of the lamellae.",
        "Insects: tracheal system, spiracles, tracheoles; abdominal pumping.",
        "Humans: alveoli – thin walls, large surface area, good blood supply, ventilation maintains gradient.",
        "Ventilation: inspiration – external intercostal muscles contract, ribs move up and out, diaphragm contracts and flattens, thoracic volume increases, pressure falls below atmospheric.",
    ], ("Explain how the counter-current system maximises oxygen uptake in fish gills (4)", [
        "Blood and water flow in opposite directions.",
        "Blood always meets water with a higher oxygen concentration.",
        "A diffusion gradient is maintained along the whole length of the lamellae.",
        "So more oxygen diffuses into the blood.",
    ])),
    D("digestion", [
        "Carbohydrates: amylase hydrolyses starch to maltose; membrane-bound disaccharidases (maltase, sucrase, lactase) hydrolyse disaccharides to monosaccharides.",
        "Lipids: bile salts emulsify lipids into small droplets; lipase hydrolyses triglycerides to monoglycerides and fatty acids, which are carried to the epithelial cells in micelles; reassembled into triglycerides and packaged into chylomicrons.",
        "Proteins: endopeptidases (internal peptide bonds), exopeptidases (terminal), dipeptidases.",
    ]),
    D("haemoglobin", [
        "Quaternary structure: four polypeptides each with a haem group containing Fe²⁺. Cooperative binding: once one O₂ binds, the shape changes, making it easier for more to bind (sigmoid curve).",
        "Bohr effect: higher CO₂ concentration lowers affinity, shifting the curve right – more O₂ unloaded in respiring tissues.",
        "Adaptations: organisms in low-oxygen environments have haemoglobin with higher affinity (curve shifts left).",
    ], ("Explain the advantage of the Bohr effect during exercise (3)", [
        "More CO₂ produced by respiring muscles.",
        "Haemoglobin's affinity for oxygen decreases; the curve shifts right.",
        "More oxygen unloaded to muscles for aerobic respiration.",
    ])),
    D("circulation", [
        "Cardiac cycle: atrial systole, ventricular systole (AV valves close, semilunar valves open), diastole. Valves open and close due to pressure differences.",
        "Cardiac output = stroke volume × heart rate.",
        "Tissue fluid formation: high hydrostatic pressure at the arteriole end forces fluid out; at the venule end water returns by osmosis due to lower water potential (plasma proteins); excess returns via lymph.",
    ]),
    D("plant-transport", [
        "Cohesion–tension theory: water evaporates from leaves (transpiration), creating tension; cohesion between water molecules (hydrogen bonds) pulls a continuous column up the xylem; adhesion to xylem walls.",
        "Mass flow hypothesis in phloem: sucrose actively loaded into sieve tubes at the source, lowering water potential; water enters by osmosis, increasing hydrostatic pressure; mass flow to the sink, where sucrose is used.",
        "Evidence: ringing experiments, radioactive tracers, aphid stylets.",
    ], ("Describe the mass flow hypothesis (5)", [
        "Sucrose actively transported into phloem sieve tubes at the source.",
        "This lowers the water potential in the sieve tubes.",
        "Water enters by osmosis from the xylem.",
        "Increased hydrostatic pressure moves solutes towards the sink.",
        "At the sink sucrose is used in respiration or stored, maintaining the gradient.",
    ])),
    D("dna-chromosomes", [
        "Eukaryotic DNA is linear, associated with histones; prokaryotic DNA is circular, not associated with histones.",
        "Genes: base sequences coding for polypeptides or functional RNA; introns (non-coding) and exons. Genetic code: degenerate, non-overlapping, universal.",
    ]),
    D("protein-synthesis", [
        "Transcription: RNA polymerase joins RNA nucleotides complementary to the template strand; pre-mRNA spliced to remove introns.",
        "Translation: mRNA attaches to ribosome; tRNA with complementary anticodon brings specific amino acid; peptide bonds formed using ATP; ribosome moves along mRNA until a stop codon.",
    ], ("Describe the process of translation (5)", [
        "mRNA attaches to a ribosome.",
        "tRNA anticodons bind to complementary codons on mRNA.",
        "Each tRNA carries a specific amino acid.",
        "Adjacent amino acids joined by peptide bonds (condensation), using ATP.",
        "Ribosome moves along to the next codon until a stop codon is reached.",
    ])),
    D("meiosis", [
        "Two divisions; produces four genetically different haploid cells. Variation from independent segregation of homologous chromosomes and crossing over.",
        "Mutations: substitution (may be silent due to degenerate code), deletion (frame shift). Non-disjunction causes chromosome mutations.",
    ]),
    D("natural-selection", [
        "Random mutation produces new alleles; selection pressure; individuals with advantageous alleles survive and reproduce, passing on alleles; allele frequency increases over generations.",
        "Directional and stabilising selection; antibiotic resistance as an example.",
    ]),
    D("taxonomy", [
        "Hierarchy: domain, kingdom, phylum, class, order, family, genus, species. Binomial naming.",
        "Courtship behaviour allows species recognition.",
        "Comparing DNA base sequences, mRNA sequences and amino acid sequences shows relationships.",
    ]),
    D("biodiversity", [
        "Species richness and index of diversity: d = N(N−1)/Σn(n−1).",
        "Farming reduces biodiversity (hedgerow removal, monocultures); conservation schemes balance this.",
    ]),
    D("investigating-diversity", [
        "Genetic diversity measured by frequency of characteristics, base sequences, mRNA and amino acid sequences.",
        "Quantitative investigations: random sampling, adequate sample size, mean and standard deviation.",
    ]),
]
