"""Topic 7: Genetics, populations, evolution and ecosystems (3.7)."""
from gen.model import Q, P, M, T, C

QUESTIONS = [
    # ------------------------------------------------------------------ 3.7.1 inheritance
    Q("7-INH-01", "inheritance", title="Dihybrid cross and chi-squared", also=["skills"],
      intro="In pea plants, the allele for round seeds (<b>R</b>) is dominant to wrinkled (<b>r</b>) and the allele for yellow seeds (<b>Y</b>) is dominant to green (<b>y</b>). "
            "A plant heterozygous for both genes was crossed with a plant with wrinkled, green seeds.",
      figs=[T(["Phenotype", "Observed number"], [["Round, yellow", "61"], ["Round, green", "54"], ["Wrinkled, yellow", "49"], ["Wrinkled, green", "36"]], caption="Table 1")],
      parts=[
          P("Draw a genetic diagram to show the expected phenotypes and their ratio.", 3,
            ["Parental genotypes RrYy × rryy;", "Gametes RY, Ry, rY, ry <b>and</b> ry;", "Offspring RrYy round yellow, Rryy round green, rrYy wrinkled yellow, rryy wrinkled green in 1:1:1:1;"], d=2, draw=8),
          P("Calculate the chi-squared value for these results. Use χ^2 = Σ(O – E)^2 / E.", 2,
            ["6.68;", "Expected = 50 for each class (1 mark)"], d=3, answer="6.68", unit=""),
          P("The critical value at p = 0.05 with 3 degrees of freedom is 7.82. What can you conclude?", 2,
            ["6.68 is less than 7.82 so accept the null hypothesis;", "Difference between observed and expected is due to chance (not significant) / results fit 1:1:1:1 ratio;"], d=2),
      ]),
    Q("7-INH-02", "inheritance", title="Sex linkage", parts=[
        P("Haemophilia is caused by a recessive allele on the X chromosome. A woman who is a carrier and a man without haemophilia have children. "
          "Use a genetic diagram to find the probability that their first son has haemophilia.", 3,
          ["Parents X^HX^h × X^HY;", "Gametes X^H, X^h <b>and</b> X^H, Y;", "Sons: X^HY and X^hY so probability 0.5 / 50% / 1 in 2;"], d=2, draw=6),
        P("Explain why haemophilia is much more common in males than in females.", 2,
          ["Males have only one X chromosome / Y has no allele for this gene;", "So one recessive allele causes haemophilia (females need two);"], d=2),
        P("In cats, a gene for coat colour on the X chromosome has codominant alleles, X^O (orange) and X^B (black). Heterozygous females are tortoiseshell. Explain why male cats are almost never tortoiseshell.", 2,
          ["Males have only one X chromosome;", "So cannot carry both alleles / cannot be heterozygous;"], d=2),
    ]),
    Q("7-INH-03", "inheritance", title="Epistasis and linkage", parts=[
        P("In a species of flowering plant, gene <b>A</b> controls the production of a white precursor to a red pigment. A dominant allele <b>B</b> of a second gene "
          "converts red pigment to purple. Plants without allele <b>A</b> are white. Two plants with genotype AaBb were crossed. Give the expected ratio of purple : red : white offspring.", 2,
          ["Genotypes identified: purple = at least one A and one B; red = at least one A, bb; white = aa;", "Ratio 9 purple : 3 red : 4 white;"], d=4),
        P("Explain what is meant by epistasis.", 1, ["(Allele of) one gene affects / masks the expression of another gene;"], d=2),
        P("In a dihybrid cross, the offspring ratio was very different from that expected, with most offspring showing the parental combinations of characteristics. Explain why.", 3,
          ["Genes linked / on the same chromosome;", "(So alleles) inherited together / no independent segregation;", "Only crossing over produces new combinations (so few recombinants);"], d=3),
    ]),
    # ------------------------------------------------------------------ 3.7.2 Hardy-Weinberg
    Q("7-HW-01", "hardy-weinberg", title="Hardy–Weinberg calculations", parts=[
        P("Cystic fibrosis is caused by a recessive allele. In one population, 1 in 2500 people has cystic fibrosis. Use the Hardy–Weinberg equation to calculate the percentage of people who are carriers.", 3,
          ["3.92(%);", "q^2 = 0.0004 so q = 0.02 (1 mark)", "p = 0.98 and 2pq = 0.0392 (1 mark)"], d=3, answer="3.92%", unit="%"),
        P("Give <b>two</b> conditions needed for the Hardy–Weinberg principle to apply.", 2,
          ["Large population;", "Random mating;", "No mutation;", "No migration / gene flow;", "No selection / all genotypes equally fit;"], d=1),
        P("Define the term <i>gene pool</i>.", 1, ["All the alleles of all the genes in a population;"], d=1),
    ]),
    # ------------------------------------------------------------------ 3.7.3 speciation
    Q("7-SPE-01", "speciation", title="Allopatric and sympatric speciation", parts=[
        P("Explain how a new species can arise by allopatric speciation.", 5,
          ["Geographical isolation / populations separated by a barrier;", "No gene flow / interbreeding between populations;", "Different selection pressures / environments;",
           "Different mutations / alleles;", "Different alleles selected / passed on so allele frequencies change;", "Eventually cannot interbreed to produce fertile offspring / reproductive isolation;"], d=2, ext=True),
        P("Explain how sympatric speciation differs from allopatric speciation.", 2,
          ["Sympatric: populations in the same area / no geographical isolation;", "Reproductive isolation by other means eg mutation / different breeding times / behaviour;"], d=2),
        P("Explain why genetic drift is more important in small populations.", 2, ["Chance events / random sampling have a bigger effect on allele frequency;", "(In small populations) an allele can be lost / fixed;"], d=3),
    ]),
    Q("7-SPE-02", "speciation", title="Types of selection",
      figs=[C("Beak depth / mm", "Number of birds", {"Before drought": [(7, 2), (8, 10), (9, 26), (10, 30), (11, 18), (12, 6), (13, 1)],
                                                      "After drought": [(7, 0), (8, 2), (9, 10), (10, 22), (11, 28), (12, 15), (13, 5)]},
              style="line", caption="Figure 1", xlim=(7, 13), ylim=(0, 35))],
      intro="After a drought on an island, most of the remaining seeds were large and hard.",
      parts=[
          P("Name the type of selection shown in <b>Figure 1</b> and explain the change.", 4,
            ["Directional (selection);", "Birds with deeper beaks could crack large / hard seeds;", "More likely to survive and reproduce;", "Pass on alleles for deep beak;",
             "Mean beak depth increases / allele frequency changes;"], d=2),
          P("Describe disruptive selection.", 2, ["Both extremes favoured / intermediate selected against;", "Can lead to two forms / speciation;"], d=2),
      ]),
    # ------------------------------------------------------------------ 3.7.4 populations in ecosystems
    Q("7-POP-01", "populations-ecosystems", title="Mark-release-recapture", also=["skills"], parts=[
        P("Ecologists caught 42 voles in a wood, marked them and released them. A week later they caught 50 voles, of which 14 were marked. Estimate the population size.", 1,
          ["150;"], d=1, answer="150", unit="voles", lines=2),
        P("Give <b>three</b> assumptions made when using the mark-release-recapture method.", 3,
          ["Marked voles mix randomly / evenly with population;", "Marking does not affect survival / predation;", "No (significant) births / deaths / immigration / emigration;",
           "Marks not lost;", "Enough time for marked individuals to disperse;"], d=2),
        P("Describe how you would use quadrats to estimate the percentage cover of a plant species in a field.", 3,
          ["Lay out tape measures as axes / grid;", "Random numbers (generator) for coordinates;", "Large number of quadrats;", "Estimate percentage cover in each <b>and</b> calculate mean;"], d=2),
    ]),
    Q("7-POP-02", "populations-ecosystems", title="Succession and conservation", parts=[
        P("Describe and explain how primary succession leads to a climax community on bare rock.", 5,
          ["Pioneer species colonise (eg lichens);", "Pioneers change abiotic conditions / break down rock / form soil when they die;",
           "Environment becomes less hostile / more suitable for other species;", "New species out-compete earlier ones;", "Biodiversity increases;", "Climax community is stable / final;"], d=2, ext=True),
        P("Heathland is maintained by grazing or burning. Explain why these methods conserve heathland.", 2, ["Prevent / stop succession;", "So trees / larger plants cannot become established / out-compete heather;"], d=2),
        P("Explain the difference between interspecific and intraspecific competition.", 2, ["Interspecific: between different species;", "Intraspecific: within the same species;"], d=1),
    ]),
    Q("7-POP-03", "populations-ecosystems", title="Predator-prey cycles and niches",
      figs=[C("Time / years", "Population size", {"Prey": [(0, 400), (2, 700), (4, 900), (6, 500), (8, 300), (10, 600), (12, 880)],
                                                   "Predator": [(0, 60), (2, 70), (4, 120), (6, 150), (8, 90), (10, 70), (12, 110)]},
              style="curve", caption="Figure 2", xlim=(0, 12), ylim=(0, 1000))],
      parts=[
          P("Explain the changes in the predator population between years 4 and 8.", 3,
            ["Increases at first because more prey / food;", "Then prey population falls (due to predation);", "Less food so predators die / reproduce less;"], d=2),
          P("Suggest <b>one</b> reason, other than predators, why the prey population falls.", 1, ["Food shortage / intraspecific competition / disease / carrying capacity reached;"], d=2),
          P("Two species of bird live in the same wood. Explain why they cannot occupy exactly the same niche.", 2,
            ["Would compete for the same resources;", "One species would out-compete the other / exclude it;"], d=3),
      ]),
]

MCQS = [
    M("7-M-01", "inheritance", "A cross between two heterozygotes for one gene with complete dominance gives a phenotypic ratio of", ["1 : 1", "3 : 1", "1 : 2 : 1", "9 : 3 : 3 : 1"],
      "B", 1, "Aa × Aa gives AA, 2Aa, aa: three dominant phenotype to one recessive."),
    M("7-M-02", "inheritance", "Two alleles that are both expressed in the heterozygote are", ["recessive", "dominant", "codominant", "linked"], "C", 1, "Codominant alleles are both expressed."),
    M("7-M-03", "hardy-weinberg", "In the Hardy–Weinberg equation, 2pq represents the frequency of", ["homozygous dominant individuals", "heterozygous individuals",
      "homozygous recessive individuals", "the recessive allele"], "B", 1, "p^2 = homozygous dominant, 2pq = heterozygous, q^2 = homozygous recessive."),
    M("7-M-04", "speciation", "Allopatric speciation requires", ["geographical isolation", "polyploidy", "the same habitat", "no mutations"], "A", 1, "Allopatric means 'other homeland': populations are separated geographically."),
    M("7-M-05", "populations-ecosystems", "The first organisms to colonise bare rock are called", ["climax species", "pioneer species", "keystone species", "saprobionts"], "B", 1,
      "Pioneer species such as lichens begin succession."),
    M("7-M-06", "populations-ecosystems", "The maximum population size an environment can support is its", ["carrying capacity", "niche", "biomass", "productivity"], "A", 1, "Carrying capacity."),
    M("7-M-07", "inheritance", "The chi-squared test is used to find whether", ["two variables are correlated", "the difference between observed and expected results is due to chance",
      "two means differ significantly", "data are normally distributed"], "B", 2, "χ^2 compares observed and expected frequencies (goodness of fit)."),
    M("7-M-08", "speciation", "Evolution is best defined as", ["a change in the phenotype of an individual", "a change in allele frequency in a population",
      "the formation of a new species only", "an increase in mutation rate"], "B", 2, "Evolution is a change in allele frequencies in a population over time."),
]
