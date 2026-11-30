"""Data model for the AQA A-level Biology (7402) question bank.

Text markup (gen/markup.py):
  {CO2}  {H2O}  {Na^+}  {NADP}            formulae: digits after a letter become subscripts, ^ superscripts
  dm^-3  kJ m^-2 year^-1  10^6            superscripts outside braces
  p_1  V_{max}                            subscripts
  ->                                      arrow
  <b>..</b> <i>..</i> <br>                AQA prints key words in bold ("Give <b>two</b> ...")

Difficulty d: 1 Foundation (E-D) · 2 Core (C) · 3 Standard (B) · 4 Hard (A) · 5 Stretch (A*).

Mark schemes (P.ms) follow AQA's layout: one numbered marking point per mark;
more points than marks means "max n".  Lines beginning "Accept", "Reject", "Ignore",
"Note", "Allow" or "Do not accept" go in the Comments column and earn nothing themselves.
"""
from dataclasses import dataclass, field
from typing import List, Optional, Tuple, Union


@dataclass
class T:
    """Table.  blank=True: a table the candidate completes ('' cells are left blank)."""
    header: List[str]
    rows: List[List[str]]
    caption: str = ""
    blank: bool = False
    widths: Optional[List[float]] = None


@dataclass
class C:
    """Graph on graph paper.  series: {label: [(x, y) or (x, y, error), ...]}.
    style 'line' joins points, 'curve' draws a smooth curve, 'points' plots crosses only, 'bars' a bar chart
    (x values are category labels), 'blank' empty axes to plot on."""
    x_label: str
    y_label: str
    series: dict
    style: str = "line"
    caption: str = ""
    xlim: Optional[Tuple[float, float]] = None
    ylim: Optional[Tuple[float, float]] = None
    size: Tuple[float, float] = (6.0, 3.8)
    logy: bool = False


Figure = Union[T, C]


@dataclass
class P:
    """One numbered part, printed as "0 3 . 2".

    ms      marking points (one mark each); extra points = "max n"
    answer  the correct answer for a calculation (AQA: "Correct answer = 2 marks")
    unit    answer line: None = ordinary answer lines; "" = "Answer = ......"; "µm" = "Answer = ...... µm"
    ext     extended response (a 5- or 6-mark prose answer)
    """
    text: str
    marks: int
    ms: List[str] = field(default_factory=list)
    d: int = 3
    answer: str = ""
    unit: Optional[str] = None
    lines: Optional[int] = None
    figs: List[Figure] = field(default_factory=list)
    after: str = ""
    ext: bool = False
    draw: int = 0                 # space (in lines) to draw or complete a diagram / graph


@dataclass
class Q:
    id: str
    topic: str                    # main topic slug (bank/topics.py)
    parts: List[P]
    intro: str = ""
    figs: List[Figure] = field(default_factory=list)
    also: List[str] = field(default_factory=list)     # other topics it draws on
    title: str = ""
    kind: str = ""                # "" structured · "comp" Paper 2 comprehension (15 marks) · "data" Paper 3 critical analysis (15 marks)
    passage: List[str] = field(default_factory=list)  # comprehension passage, one string per numbered paragraph

    @property
    def marks(self):
        return sum(p.marks for p in self.parts)

    @property
    def ext_marks(self):
        return sum(p.marks for p in self.parts if p.ext)

    @property
    def d(self):
        tot = self.marks or 1
        return max(1, min(5, round(sum(p.d * p.marks for p in self.parts) / tot + 0.01)))

    def leaves(self):
        return self.parts


@dataclass
class M:
    """A one-mark 'tick one box' question (quick checks on topic pages and in quick-fire)."""
    id: str
    topic: str
    stem: str
    options: List[str]
    answer: str = "A"
    d: int = 2
    why: str = ""
    figs: List[Figure] = field(default_factory=list)
    marks = 1


@dataclass
class Essay:
    """A Paper 3 essay title (25 marks).  topics: spec topics a strong answer would draw on."""
    id: str
    title: str
    topics: List[str]
    points: List[str] = field(default_factory=list)   # one line per suggested paragraph: "topic: the link to the title"
    source: str = "practice"                           # "practice" or an AQA series ("JUN23")


@dataclass
class Note:
    """Revision notes for one topic: sections of (heading, [bullet, ...]); `keys` = key terms with definitions."""
    topic: str
    sections: List[Tuple[str, List[str]]]
    keys: List[Tuple[str, str]] = field(default_factory=list)
    mistakes: List[str] = field(default_factory=list)
