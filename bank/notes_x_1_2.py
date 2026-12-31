"""Extra revision notes for Topics 1 and 2 and practical skills, aimed at exam answers.

build.py merges these into the notes in notes_1_2.py: the sections are added after the existing ones,
and the key terms and 'where marks are lost' lists are extended.  The wording in the 'How to word it
for the marks' sections follows the phrases AQA 7402 mark schemes credit and the points examiners'
reports keep making.
"""
from gen.model import Note

W = "How to word it for the marks"

NOTES = [
    Note("skills", [
        ("Planning and controlling variables", [
            "Name the <b>independent variable</b> (what you change), the <b>dependent variable</b> (what you measure, with units) and at least two <b>control variables</b>, and say how each control would be kept constant (water bath for temperature, buffer for pH, same volume and concentration of solutions).",
            "A <b>control experiment</b> is identical except for the one factor being tested: boiled (denatured) enzyme, no inhibitor, a non-specific antibody. It shows that the change in the dependent variable is caused by the independent variable and nothing else.",
            "Repeats let you identify anomalies and calculate a mean; they make results more <b>reliable/repeatable</b>. They do not make a single reading more accurate.",
            "A larger sample size, or random sampling, makes the sample more <b>representative</b> and reduces the effect of chance.",
        ]),
        ("Accuracy, precision and uncertainty", [
            "<b>Accurate</b>: close to the true value. <b>Precise</b>: repeat readings close to each other (small range or small standard deviation).",
            "Uncertainty of a reading (one judgement, e.g. thermometer) = ± half the smallest division; of a measurement (two judgements, e.g. both ends of a ruler) = ± one division; percentage uncertainty = uncertainty ÷ reading × 100. Using a larger volume or a longer time reduces percentage uncertainty.",
            "Overlapping standard deviation (or 95% confidence interval) bars suggest the difference between means is probably due to chance and is not significant. Non-overlapping bars suggest a real difference – but only a statistical test confirms it.",
        ]),
        ("Choosing a statistical test", [
            "<b>Chi-squared</b>: observed numbers in categories compared with expected numbers (e.g. genetic crosses, choice chambers).",
            "<b>Student's t-test</b>: comparing the means of two sets of continuous data (e.g. mean leaf length in two habitats).",
            "<b>Spearman's rank / correlation coefficient</b>: looking for a relationship (correlation) between two variables measured on the same individuals or sites.",
            "Always start with a <b>null hypothesis</b> ('there is no significant difference / no correlation'). Compare the calculated value with the critical value at p = 0.05 for the right degrees of freedom.",
            "If the calculated value is <b>greater than</b> the critical value, <b>reject</b> the null hypothesis: the probability that the difference is due to chance is less than 5%.",
        ]),
        ("Maths you will be asked for", [
            "Percentage change = (new – original) ÷ original × 100. Check whether the question wants an increase or a decrease and keep the sign.",
            "Rate = change ÷ time; from a curve, draw a tangent and work out its gradient. Initial rate = gradient of the tangent at t = 0.",
            "Give answers to the same number of significant figures as the least precise data, unless told otherwise; standard form for very large or small numbers.",
            "Unit conversions: 1 mm = 1000 µm, 1 µm = 1000 nm; 1 dm^3 = 1000 cm^3; area of a circle = πr^2; volume of a cylinder = πr^2h.",
            "Logarithmic scales are used when values span several orders of magnitude (e.g. bacterial populations): each gridline is ×10.",
        ]),
        (W, [
            "Conclusions: 'There is a <b>positive correlation</b> between X and Y' – never 'X causes Y' unless the data come from a controlled experiment. Add 'but correlation does not mean causation; other factors may be involved'.",
            "Evaluating data: comment on <b>sample size</b>, whether the sample was <b>random/representative</b>, whether there were <b>repeats</b>, whether <b>standard deviations overlap</b>, and whether a <b>statistical test</b> was done.",
            "Stating a test result: 'The calculated value is greater than the critical value at p = 0.05, so we reject the null hypothesis; there is a significant difference / the difference is not due to chance.'",
            "When asked why a control is needed: 'to show that it is the [independent variable] that causes the change' – not 'to make it a fair test'.",
            "Describing a graph: quote the trend, the point where it changes, and data values with units (e.g. 'rate rises to a maximum of 12 au at 40 °C, then falls').",
        ]),
    ], keys=[("Null hypothesis", "Statement that there is no significant difference, association or correlation; the test checks whether results could be due to chance."),
             ("Standard deviation", "A measure of the spread of data about the mean."),
             ("Valid", "Results that measure what the investigation set out to measure, with other variables controlled."),
             ("Critical value", "The value of the test statistic at the chosen probability level (usually 0.05); compare the calculated value with it.")],
       mistakes=["Saying repeats make results 'more accurate' – they make them more reliable (repeatable) and help spot anomalies.",
                 "Claiming causation from a correlation, or claiming significance without a statistical test.",
                 "Choosing a temperature or pH control that would denature the enzyme in the control experiment, missing the point that only one variable should differ.",
                 "Calculating the mitotic index or a ratio as a percentage when the question asks for a proportion or ratio.",
                 "Rounding too early in multi-step calculations; keep full values until the end."]),

    Note("monomers", [
        ("Linking ideas across the course", [
            "The same two reactions appear everywhere: digestion is <b>hydrolysis</b> of polymers to monomers; synthesis of starch, glycogen, proteins, DNA and RNA is <b>condensation</b>.",
            "Enzymes catalyse both directions (e.g. amylase and maltase hydrolyse; DNA polymerase catalyses condensation).",
            "Because all organisms use the same monomers and the same bond types, an enzyme or gene from one organism can work in another – the basis of recombinant DNA technology.",
        ]),
        (W, [
            "'A condensation reaction <b>joins</b> two molecules, forming a [named] bond and <b>releasing/removing a water molecule</b>.'",
            "'Hydrolysis <b>breaks</b> a [named] bond <b>using/adding a water molecule</b>.'",
            "Name the bond every time: glycosidic, peptide, ester, phosphodiester. Marks are often given only for the named bond.",
            "Counting: a polypeptide of 150 amino acids has 149 peptide bonds; its synthesis releases 149 water molecules.",
        ]),
    ], keys=[("Condensation reaction", "Joins two molecules with a chemical bond and removes a water molecule."),
             ("Hydrolysis reaction", "Breaks a chemical bond between two molecules using a water molecule.")],
       mistakes=["Writing 'water is produced by hydrolysis' or 'condensation uses water'.", "Leaving the bond unnamed when the question says 'name the bond'."]),

    Note("carbohydrates", [
        ("Structure related to function", [
            "<b>Starch</b>: helical amylose is <b>compact</b>, so a lot of glucose fits in a small space; branched amylopectin has many ends for enzymes to hydrolyse; <b>insoluble</b>, so it does not lower water potential or move out of cells; large, so it cannot cross membranes.",
            "<b>Glycogen</b>: more branched than amylopectin, so <b>more ends for faster hydrolysis</b> – animals have a higher metabolic rate and need glucose for respiration quickly.",
            "<b>Cellulose</b>: β-glucose with alternate molecules rotated 180°, so <b>straight, unbranched chains</b>; chains lie parallel and are linked by many <b>hydrogen bonds</b> to form <b>microfibrils</b>, giving strength to cell walls so cells do not burst when turgid.",
            "Starch and cellulose are both polymers of glucose, but the different isomer (α vs β) and the bonding pattern give very different properties.",
        ]),
        ("Quantitative Benedict's", [
            "Make a dilution series of known glucose concentrations, test each with excess Benedict's, then filter or use a colorimeter on the remaining solution.",
            "Plot a <b>calibration curve</b> of absorbance (or transmission) against concentration and read the unknown off it. More reducing sugar → more precipitate → less blue left in the solution.",
            "Control variables: same volume of sample and of Benedict's, same heating time and temperature.",
        ]),
        (W, [
            "Starch digestion: 'amylase hydrolyses glycosidic bonds in starch to produce <b>maltose</b>' – examiners do not credit 'sugar' or 'disaccharide' when maltose is meant.",
            "Glycogen: '<b>highly branched</b>, so many ends for <b>rapid hydrolysis</b> to release glucose for respiration'.",
            "Cellulose: '<b>β-glucose</b>… <b>straight chains</b>… <b>hydrogen bonds</b> between chains… <b>microfibrils</b>… provide strength/rigidity'. Each idea is usually a separate mark.",
            "Insolubility: 'insoluble, so <b>does not affect water potential</b> / no osmotic effect'.",
            "Benedict's result: 'brick-red / orange <b>precipitate</b>' – not 'turns red'.",
        ]),
    ], keys=[("Isomer", "Molecules with the same formula but a different arrangement of atoms (α- and β-glucose)."),
             ("Microfibril", "Bundle of parallel cellulose chains held together by hydrogen bonds."),
             ("Calibration curve", "Graph of a measured value for known concentrations, used to find an unknown concentration.")],
       mistakes=["Calling the bond in a triglyceride 'glycosidic'.", "Mixing up cellulose microfibrils with muscle myofibrils.",
                 "Describing starch digestion at GCSE level ('breaks down into sugar') instead of naming hydrolysis, glycosidic bonds and maltose.",
                 "Mentioning 1–6 bonds when describing amylose or cellulose: both have only 1–4 bonds."]),

    Note("lipids", [
        ("Structure related to function", [
            "Triglycerides are good energy stores because of their <b>high ratio of energy-storing C–H bonds</b> to carbon atoms; they are insoluble, so they do not affect water potential; they release metabolic water when oxidised.",
            "Unsaturated fatty acids have C=C double bonds that cause <b>kinks</b>; the chains cannot pack closely, so melting point is lower and membranes are more <b>fluid</b>.",
            "In a phospholipid bilayer, the hydrophilic phosphate heads face the water on both sides and the hydrophobic fatty acid tails point inwards, so the membrane is a barrier to water-soluble (polar, charged) substances.",
        ]),
        ("Drawing and identifying the reaction", [
            "In ester bond formation, the <b>OH of glycerol</b> and the <b>OH of the carboxyl group (COOH) of the fatty acid</b> react: an H from one and OH from the other leave as water.",
            "Three ester bonds per triglyceride; three water molecules released.",
        ]),
        (W, [
            "'Triglyceride: <b>one glycerol and three fatty acids</b> joined by <b>ester bonds</b> formed in <b>condensation</b> reactions.'",
            "Saturated vs unsaturated: 'saturated – <b>no carbon–carbon double bonds</b>; unsaturated – <b>one or more C=C double bonds</b>'. Talk about hydrogen <b>atoms</b>, not hydrogen molecules.",
            "Phospholipid vs triglyceride: 'one fatty acid is replaced by a <b>phosphate-containing group</b>'.",
            "Emulsion test: 'add <b>ethanol</b>, shake, then add <b>water</b>; a <b>white emulsion</b> forms'. Order matters.",
            "Membranes: say '<b>phospholipid bilayer</b>' and '<b>cell-surface membrane</b>', not 'lipid layer'.",
        ]),
    ], keys=[("Hydrophobic", "Repels water; the fatty acid tails of phospholipids."), ("Hydrophilic", "Attracts water; the phosphate head of a phospholipid.")],
       mistakes=["Joining glycerol and a fatty acid by removing H from a C–H group instead of from an OH group.",
                 "Describing 'more fluid membranes' without saying they contain more unsaturated fatty acids.",
                 "Referring to boiling point when the data are about melting point."]),

    Note("proteins", [
        ("Shape and function", [
            "The <b>sequence of amino acids</b> (primary structure) decides where hydrogen bonds, ionic bonds and disulfide bridges form, so it determines the <b>tertiary structure</b> and therefore the specific shape of an active site, a receptor, a channel or an antibody's binding site.",
            "A change in primary structure (e.g. from a mutation) can change the position of these bonds, so the 3D shape changes and the protein may not function.",
            "Globular proteins (enzymes, haemoglobin, antibodies) are compact and soluble; fibrous proteins (collagen, keratin) are long and insoluble, giving strength.",
        ]),
        (W, [
            "Peptide bond: 'formed by <b>condensation</b> between the <b>amine group of one amino acid and the carboxyl group of another</b>'.",
            "Explaining shape: '<b>primary structure</b> (sequence of amino acids) → position of <b>hydrogen/ionic/disulfide bonds</b> → <b>tertiary structure</b> → shape of active site/binding site'.",
            "Quaternary: '<b>more than one polypeptide chain</b>' – write 'polypeptides', not 'tertiary structures'.",
            "Biuret: '<b>purple/lilac</b> colour' with biuret reagent (or sodium hydroxide then dilute copper sulfate).",
        ]),
    ], keys=[("Primary structure", "The sequence of amino acids in a polypeptide."), ("Quaternary structure", "Two or more polypeptide chains, sometimes with prosthetic groups."),
             ("R group", "The variable side chain that makes each of the 20 amino acids different.")],
       mistakes=["Leaving out 'condensation' or 'between amino acids' when describing primary structure.",
                 "Saying a mutation always changes the primary structure – the code is degenerate, so it may not."]),

    Note("enzymes", [
        ("Explaining graphs", [
            "<b>Rate falls over time</b> in a single experiment because substrate is used up, so there are fewer enzyme–substrate complexes formed.",
            "<b>Higher temperature (below optimum)</b>: more kinetic energy → more successful collisions → more E–S complexes per second.",
            "<b>Above optimum</b>: hydrogen and ionic bonds in the tertiary structure break, the <b>active site changes shape</b>, the substrate no longer fits (not complementary), fewer E–S complexes. The curve levels off lower because some enzyme has been denatured.",
            "At high substrate concentration the curve plateaus because all active sites are occupied (enzyme concentration is limiting).",
            "A competitive inhibitor's effect gets smaller as substrate concentration rises – the curve reaches the same V_{max} eventually; a non-competitive inhibitor lowers V_{max}.",
        ]),
        (W, [
            "'The active site has a <b>specific shape</b> that is <b>complementary</b> to the substrate, so <b>enzyme–substrate complexes</b> form.'",
            "Non-competitive inhibition: 'binds at a site <b>other than the active site</b> (allosteric site), <b>changing the tertiary structure</b>, so the <b>active site changes shape</b>; substrate cannot bind'.",
            "Competitive inhibition: '<b>similar shape</b> to the substrate, binds to the <b>active site</b>, so fewer E–S complexes form'.",
            "Denaturing: 'bonds in the <b>tertiary structure</b> break, so the <b>active site changes shape</b>' – both halves are needed.",
            "Lowering activation energy: under induced fit, 'the active site changes shape when the substrate binds, putting strain on bonds in the substrate'.",
        ]),
    ], keys=[("Enzyme–substrate complex", "Formed when a substrate binds to an active site."), ("Competitive inhibitor", "Molecule with a shape similar to the substrate that binds to the active site."),
             ("Non-competitive inhibitor", "Binds to a site other than the active site and changes the active site's shape."), ("Vmax", "The maximum rate, when all active sites are occupied.")],
       mistakes=["Writing that the active site is on the substrate.", "Writing about the 'shape of the active site changing' without linking it to tertiary structure, or vice versa.",
                 "Forgetting to mention enzyme–substrate complexes when explaining a difference in rate – this is usually a marking point."]),

    Note("nucleic-acids", [
        (W, [
            "Nucleotide: '<b>a phosphate group, a pentose sugar (deoxyribose in DNA) and a nitrogen-containing base</b>' – name all three.",
            "Polynucleotide: 'nucleotides joined by <b>phosphodiester bonds</b> formed in <b>condensation</b> reactions'.",
            "Double helix: 'two strands held together by <b>hydrogen bonds</b> between <b>complementary base pairs</b> (A–T, C–G)'.",
            "Comparing DNA and RNA: deoxyribose vs ribose; thymine vs uracil; double vs single strand; DNA is long, RNA (mRNA) is relatively short.",
            "For stability: 'sugar-phosphate backbone protects bases' and 'many hydrogen bonds'.",
        ]),
    ], keys=[("Nucleotide", "Monomer of nucleic acids: phosphate, pentose sugar and base."), ("Antiparallel", "The two strands of DNA run in opposite directions.")],
       mistakes=["Saying bases (rather than nucleotides) are joined by phosphodiester bonds.", "Writing 'pentose' when the question asks you to name the sugar – say deoxyribose or ribose."]),

    Note("dna-replication", [
        ("Why it matters", [
            "Semi-conservative replication keeps the base sequence the same in both new molecules, so genetic information is passed on accurately to daughter cells; errors are rare but random mutations can occur.",
            "DNA polymerase can only add nucleotides to one end of a strand (the 3' end), so the two strands are built in opposite directions (linked to the antiparallel structure).",
        ]),
        (W, [
            "'<b>DNA helicase</b> breaks <b>hydrogen bonds</b> between complementary bases; the strands separate and <b>both act as templates</b>.'",
            "'<b>Free DNA nucleotides</b> pair with their complementary bases (attracted to exposed bases) by <b>specific/complementary base pairing</b>.'",
            "'<b>DNA polymerase</b> joins adjacent <b>nucleotides</b> by <b>condensation</b>, forming <b>phosphodiester bonds</b>.' Say nucleotides, never bases.",
            "Meselson–Stahl: describe the band positions after each generation, and say why each rules out conservative or dispersive replication.",
        ]),
    ], keys=[("Semi-conservative", "Each new DNA molecule contains one original strand and one new strand.")],
       mistakes=["Saying DNA polymerase forms hydrogen bonds or forms complementary base pairs.", "Confusing DNA polymerase with RNA polymerase, helicase or reverse transcriptase.",
                 "Writing 'no more bases available' rather than 'no more nucleotides available'."]),

    Note("atp", [
        (W, [
            "Structure: '<b>adenine, ribose and three phosphate groups</b>' – examiners do not accept 'pentose' for ribose here.",
            "'ATP is <b>hydrolysed</b> to ADP and Pi by <b>ATP hydrolase</b>, releasing energy.' Use the word hydrolysed.",
            "'ATP is synthesised from ADP and Pi by <b>ATP synthase</b> in a <b>condensation</b> reaction, during respiration (or photosynthesis).'",
            "Coupling: 'energy released from ATP hydrolysis is <b>used for</b> active transport / muscle contraction'; 'Pi <b>phosphorylates</b> other compounds, making them more reactive'.",
            "Good energy source: '<b>releases a small, manageable amount of energy</b>', '<b>one-step / single bond hydrolysis</b>, so released quickly', '<b>rapidly resynthesised</b>'.",
        ]),
    ], keys=[("Phosphorylation", "Adding a phosphate group to a molecule, making it more reactive.")],
       mistakes=["Saying 'ATP is made of ADP and Pi' as a structure answer.", "Naming glycosidic or hydrogen bonds in ATP.",
                 "Saying ATP 'produces' energy; energy is released or transferred."]),

    Note("water", [
        ("Linking water to other topics", [
            "Cohesion and adhesion give the continuous water column in xylem (cohesion–tension).",
            "Water as a solvent: glucose, ions and amino acids are transported in blood plasma and phloem sap; hydrolysis needs water.",
            "Water potential and osmosis rely on water molecules being free to move; solutes lower water potential.",
        ]),
        (W, [
            "'Water is <b>polar</b>, so it is a good <b>solvent</b>: ions and polar molecules dissolve, so it is a transport medium / metabolic reactions occur in it.'",
            "'<b>High specific heat capacity</b>: a lot of energy is needed to raise its temperature, so it <b>buffers temperature changes</b>.'",
            "'<b>Large latent heat of vaporisation</b>: evaporation of a little water (sweat) <b>removes a lot of heat</b>, giving a cooling effect.'",
            "'<b>Cohesion</b> between water molecules due to <b>hydrogen bonding</b> gives surface tension and allows water to be pulled up xylem as a continuous column.'",
        ]),
    ], keys=[("Polar molecule", "Molecule with an uneven distribution of charge (slightly negative O, slightly positive H)."),
             ("Specific heat capacity", "Energy needed to raise the temperature of 1 g of a substance by 1 °C.")],
       mistakes=["Writing 'water molecules stick together' without naming hydrogen bonds.", "Confusing specific heat capacity with latent heat of vaporisation."]),

    Note("ions", [
        (W, [
            "Always link the ion to a function in context: 'Fe^2+ is part of <b>haem</b>, which <b>binds/associates with oxygen</b>'.",
            "'Na^+ is used in <b>co-transport</b> of glucose/amino acids into epithelial cells of the ileum; the Na^+ gradient is maintained by active transport of Na^+ out of the cell.'",
            "'Phosphate ions form the <b>sugar-phosphate backbone</b> of DNA/RNA and are part of ATP.'",
            "'H^+ concentration determines pH, which affects the <b>tertiary structure</b> of enzymes and so their activity.'",
        ]),
    ], keys=[("Inorganic ion", "Charged particle without carbon–hydrogen bonds, such as Na^+, Fe^2+, H^+ or PO_4^3-.")],
       mistakes=["Calling iron a molecule.", "Naming an ion's role without linking it to the context in the question."]),

    Note("eukaryotic-cells", [
        ("Adaptations in context", [
            "Cells that secrete proteins (pancreas, salivary glands, plasma cells) have lots of <b>rough ER, Golgi apparatus and mitochondria</b>.",
            "Cells that use active transport (root hair cells, ileum epithelium, kidney tubules) have many <b>mitochondria</b> to supply ATP.",
            "Phagocytes have many <b>lysosomes</b>; muscle and sperm cells have many mitochondria; palisade cells have many chloroplasts.",
        ]),
        (W, [
            "Golgi: '<b>modifies</b> proteins (e.g. adds carbohydrate to make glycoproteins), <b>packages</b> them into <b>vesicles</b>, and <b>forms lysosomes</b>'. Give separate functions for separate marks.",
            "Rough ER: '<b>ribosomes</b> on its surface synthesise proteins; RER <b>folds/processes</b> and <b>transports</b> them to the Golgi in vesicles'.",
            "Mitochondria: 'site of <b>aerobic respiration</b>, producing <b>ATP</b>'; nucleus: 'contains DNA/chromosomes that <b>code for proteins</b>'.",
            "Secretion route: ribosomes on RER → RER → vesicle → Golgi → vesicle → fuses with cell-surface membrane → exocytosis.",
        ]),
    ], keys=[("Exocytosis", "Vesicle fuses with the cell-surface membrane and releases its contents outside the cell."),
             ("Lysosome", "Vesicle containing hydrolytic enzymes.")],
       mistakes=["Giving two Golgi actions that are the same function ('processes lipids' and 'makes glycolipids').", "Naming bacterial structures when asked about eukaryotic organelles."]),

    Note("prokaryotes-viruses", [
        ("Viral replication", [
            "Virus <b>attachment proteins</b> bind to complementary <b>receptors</b> on the host cell; the genetic material (DNA or RNA) is injected or the virus enters.",
            "The host cell's ribosomes, enzymes, nucleotides and ATP are used to replicate the viral nucleic acid and make viral proteins (capsid, attachment proteins).",
            "New virus particles are <b>assembled</b> and released, often bursting (lysing) the cell. Viruses do not undergo cell division.",
        ]),
        (W, [
            "Features of <b>all</b> viruses: '<b>genetic material (DNA or RNA)</b>, <b>capsid</b> (protein coat) and <b>attachment proteins</b>'. Envelope and reverse transcriptase are only in some.",
            "Features of all prokaryotes vs eukaryotes: 'no nucleus / DNA free in cytoplasm', '<b>circular DNA not associated with histones</b>', '<b>smaller (70S) ribosomes</b>', '<b>no membrane-bound organelles</b>', '<b>murein</b> cell wall'.",
            "Plasmids, capsules and flagella are found in <b>some</b> prokaryotes – don't give them when asked for features of all.",
            "Binary fission: 'replication of circular DNA and of plasmids; division of cytoplasm to give two daughter cells, each with one copy of circular DNA and a variable number of plasmids'.",
        ]),
    ], keys=[("Capsid", "Protein coat surrounding the genetic material of a virus."), ("Murein", "Glycoprotein (peptidoglycan) that makes up bacterial cell walls.")],
       mistakes=["Saying viruses divide by binary fission or mitosis.", "Saying viruses replicate inside the nucleus or that mRNA is injected.",
                 "Leaving out viral assembly before release.", "Reading 'prokaryote vs virus' questions as 'prokaryote vs eukaryote'."]),

    Note("studying-cells", [
        ("Calculations", [
            "<b>Magnification = image size ÷ actual size</b>. Convert to the same units first (usually µm).",
            "Eyepiece graticule calibration: line up with a stage micrometer; one eyepiece unit = (number of stage divisions × size of each) ÷ number of eyepiece units. Recalibrate at each objective.",
        ]),
        ("Cell fractionation details", [
            "Homogenise in a solution that is <b>cold</b> (reduces enzyme activity, so organelles are not digested), <b>isotonic</b> (same water potential, so no osmotic water movement – organelles do not burst or shrink) and <b>buffered</b> (keeps pH constant, so proteins are not denatured).",
            "Filter to remove large debris; then <b>ultracentrifuge</b> at increasing speeds: nuclei pellet first, then chloroplasts/mitochondria, then lysosomes/ER, then ribosomes. The pellet forms at the bottom; the supernatant is spun again at a higher speed.",
        ]),
        (W, [
            "Resolution: 'the <b>minimum distance between two points</b> at which they can be seen as separate'. Electron microscopes have higher resolution because <b>electrons have a shorter wavelength</b> than light.",
            "Optical vs electron: optical can view <b>living</b> cells and colour; TEM gives higher resolution and internal detail but needs a vacuum, thin sections and gives <b>artefacts</b>; SEM gives 3D surface images.",
            "Thin sections are needed so <b>light can pass through</b> and so there is a single layer of cells – not to 'improve resolution'.",
        ]),
    ], keys=[("Magnification", "How many times larger the image is than the object."), ("Artefact", "Structure seen on an image that is not part of the specimen, produced by preparation.")],
       mistakes=["Confusing resolution with magnification.", "Saying the pellet forms at the top of the tube.", "Saying thin sections improve resolving power.",
                 "Forgetting to explain each condition (cold, isotonic, buffered) – the reason earns the mark, not the word."]),

    Note("cell-cycle", [
        ("Interpreting data", [
            "<b>Mitotic index</b> = number of cells in mitosis ÷ total number of cells. A higher index means a greater proportion of cells dividing (e.g. root tips, tumours).",
            "Time in a stage = (proportion of cells in that stage) × length of the whole cell cycle.",
            "Interphase (G1, S, G2) is the longest part of the cycle: DNA replicates in S, organelles and protein synthesis in G1/G2.",
        ]),
        (W, [
            "Prophase: '<b>chromosomes condense</b>, nuclear envelope breaks down, spindle forms'.",
            "Metaphase: 'chromosomes line up at the <b>equator</b>, attached to spindle fibres by their <b>centromeres</b>'.",
            "Anaphase: '<b>centromeres divide</b>, <b>sister chromatids</b> are pulled to <b>opposite poles</b> by shortening spindle fibres'.",
            "Telophase: 'chromatids reach the poles, <b>nuclear envelopes reform</b>, chromosomes uncoil'; cytokinesis divides the cytoplasm.",
            "Root tip practical: '<b>HCl</b> to break down the middle lamella so cells separate; <b>stain</b> (e.g. toluidine blue) to make chromosomes visible; <b>squash</b> to give a single layer of cells so light passes through'.",
        ]),
    ], keys=[("Mitotic index", "Proportion of cells in a tissue undergoing mitosis."), ("Sister chromatids", "Two identical copies of a chromosome joined at the centromere.")],
       mistakes=["Multiplying the mitotic index by 100 when not asked for a percentage.", "Describing homologous chromosomes separating or crossing over in mitosis.",
                 "Describing trends only, when the question asks you to explain them."]),

    Note("membranes", [
        ("Explaining rate", [
            "Diffusion is faster with a <b>larger surface area</b>, a <b>steeper concentration gradient</b>, a <b>shorter diffusion pathway</b>, and higher temperature.",
            "Facilitated diffusion and active transport are limited by the <b>number of channel or carrier proteins</b>; once they are all in use, increasing concentration has no further effect.",
            "Co-transport in the ileum: Na^+ is <b>actively transported</b> out of epithelial cells into the blood, lowering Na^+ concentration inside; Na^+ then diffuses in through a co-transporter protein, bringing glucose with it against glucose's concentration gradient; glucose leaves into the blood by facilitated diffusion.",
        ]),
        (W, [
            "Facilitated diffusion: '<b>passive</b>, down a concentration gradient, through <b>channel or carrier proteins</b>' – for charged or polar/large molecules. Not 'transport proteins'.",
            "Active transport: 'uses <b>ATP</b> (from respiration) and <b>carrier proteins</b>, moves substances <b>against a concentration gradient</b>'. Not channel proteins.",
            "Osmosis: 'movement of water from a <b>higher (less negative) water potential</b> to a <b>lower (more negative) water potential</b> through a <b>partially permeable membrane</b>'.",
            "Say diffusion is '<b>faster</b>' or '<b>slower</b>' – examiners do not credit 'more' or 'less' diffusion.",
            "Water moves by osmosis – say 'water', not 'seawater' or 'solution'.",
        ]),
    ], keys=[("Water potential", "Tendency of water to move; pure water is 0 kPa and solutes make it more negative."),
             ("Co-transport", "Movement of two substances together through one carrier protein, one down its gradient driving the other.")],
       mistakes=["Calling facilitated diffusion active, or saying it uses ATP.", "Saying molecules move 'along' or 'with' a gradient, or 'from a low concentration gradient to a high concentration gradient'.",
                 "Leaving out that the substance is charged/polar, so cannot cross the phospholipid bilayer."]),

    Note("immunity", [
        ("Linking the stages", [
            "Phagocyte engulfs pathogen → phagosome fuses with lysosome → <b>lysozymes hydrolyse</b> the pathogen → antigens are <b>presented</b> on the phagocyte's surface.",
            "Helper T cell with a complementary receptor binds the presented antigen → T cell divides by mitosis → stimulates cytotoxic T cells, phagocytes and <b>B cells</b>.",
            "Clonal selection: the B cell with a complementary antibody receptor divides by mitosis to form <b>plasma cells</b> (secrete monoclonal antibody) and <b>memory cells</b>.",
            "Secondary response: memory cells divide rapidly into plasma cells, so antibodies are made faster and in larger amounts – the pathogen is destroyed before symptoms appear.",
        ]),
        (W, [
            "Antibody: 'a <b>quaternary</b> protein; its <b>variable region</b> has a specific shape <b>complementary</b> to one antigen and forms an <b>antigen–antibody complex</b>'. Antibodies have binding sites, not active sites.",
            "How antibodies work: '<b>agglutination</b> – each antibody binds two pathogens, clumping them so phagocytes can engulf many at once'.",
            "Vaccines: 'contain antigen → primary response → <b>memory cells</b> made → on re-infection, <b>secondary response</b> is faster and greater'. Herd immunity reduces the chance of an unvaccinated person meeting an infected one.",
            "ELISA: 'antibody binds to antigen; enzyme-linked second antibody binds; substrate added, colour change shows antigen present; <b>wash</b> to remove unbound antibody so a colour change can only be due to bound antibody'.",
            "HIV: 'attachment protein binds to receptor on <b>helper T cells</b>; reverse transcriptase makes DNA from viral RNA; helper T cells are destroyed so fewer B cells are stimulated → AIDS'.",
        ]),
    ], keys=[("Antigen", "Molecule (usually a protein) that triggers an immune response."), ("Clonal selection", "The B or T cell with the complementary receptor is selected and divides by mitosis."),
             ("Passive immunity", "Antibodies are introduced from outside; no memory cells; short-lived."), ("Monoclonal antibodies", "Identical antibodies from one clone of plasma cells.")],
       mistakes=["Saying antibodies 'kill' or 'destroy' pathogens directly, or have an active site.", "Saying antibiotics trigger an immune response in bacteria.",
                 "Mixing up T cells and B cells, or saying plasma cells 'remember' the antigen (memory cells do).",
                 "In toxin questions, saying antibodies destroy the pathogen instead of binding to the toxin."]),
]
