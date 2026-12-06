"""Old-specification papers that still test the current 7402 content.

The legacy AQA Biology specification (2410, examined 2010-2016) had written units BIOL1, BIOL2, BIOL4 and BIOL5
(BIOL3 and BIOL6 were coursework).  Every question in them is split out, sorted into the current 7402 topics with the
same keyword rules as the real 7402 questions, and kept only if
  * at least KEEP_SHARE of its marks sit in parts that match a current topic strongly (score >= PART_MIN), and
  * no part mentions content that is no longer on the specification (OFFSPEC).
"""
BOARD = "AQA"
SPEC = "7402"
OLD_SPEC = "AQA Biology 2410 (2010-2016)"
LAYOUT = "aqa"            # marks printed "(2 marks)" / "[2 marks]" at the right
SOURCES = [
    ("pmt", "a-level-biology/aqa-unit-1", "BIOL1"),
    ("pmt", "a-level-biology/aqa-unit-2", "BIOL2"),
    ("pmt", "a-level-biology/aqa-unit-4", "BIOL4"),
    ("pmt", "a-level-biology/aqa-unit-5", "BIOL5"),
]
UNITS = {
    "BIOL1": "Unit 1 · Biology and disease",
    "BIOL2": "Unit 2 · The variety of living organisms",
    "BIOL4": "Unit 4 · Populations and environment",
    "BIOL5": "Unit 5 · Control in cells and in organisms",
}
OFFSPEC = [
    r"cholera|diarrh|oral rehydration",
    r"lactose intoleran",
    r"coronary heart disease|\bchd\b|atheroma|atherosclero|myocardial infarction|heart attack|aneurysm|thrombosis",
    r"cholesterol|lipoprotein|\bhdl\b|\bldl\b|risk factor",
    r"tuberculosis|fibrosis|asthma|emphysema",
    r"dna hybridi[sz]ation",
    r"sites? of action of (the |two )?antibiotic|antibiotics? (acts?|works?) (on|by)|how (an )?antibiotics? (kill|prevent)|ways? in which antibiotics",
    r"global warming|greenhouse (effect|gas)|climate change|carbon footprint",
    r"pesticide|biological control|pest control|integrated pest",
    r"demographic|population pyramid|age pyramid|birth rate|death rate|life expectancy|survival curve",
    r"oestrous|menstrual|oestrogen|progesterone|luteini[sz]ing|\bfsh\b|\blh\b",
    r"thermoregulat|ectotherm|endotherm|control of (core |body )?temperature|core (body )?temperature|hyperthermia|hypothermia|shiver|brown adipose",
]
