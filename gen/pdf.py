"""Exam-style PDFs (reportlab) laid out like an AQA A-level Biology paper: cover page, boxed question
numbers "0 1 . 1", "[2 marks]" at the right, ruled answer lines, "Answer = ..." lines for
calculations, a numbered comprehension passage, the Paper 3 essay choice, and mark schemes in
AQA's table (Question | Marking guidance | Mark | Comments)."""
import os, re
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_RIGHT
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table, TableStyle, Image,
                                Flowable, KeepTogether, PageBreak, CondPageBreak)
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfbase.pdfmetrics import registerFontFamily

from . import markup, figures
from .model import T, C, P, Q, M, Essay

FONT_DIR = r"C:\Windows\Fonts"
pdfmetrics.registerFont(TTFont("Arial", os.path.join(FONT_DIR, "arial.ttf")))
pdfmetrics.registerFont(TTFont("Arial-Bold", os.path.join(FONT_DIR, "arialbd.ttf")))
pdfmetrics.registerFont(TTFont("Arial-Italic", os.path.join(FONT_DIR, "ariali.ttf")))
pdfmetrics.registerFont(TTFont("Arial-BoldItalic", os.path.join(FONT_DIR, "arialbi.ttf")))
pdfmetrics.registerFont(TTFont("Sym", os.path.join(FONT_DIR, "seguisym.ttf")))
registerFontFamily("Arial", normal="Arial", bold="Arial-Bold", italic="Arial-Italic", boldItalic="Arial-BoldItalic")

PAGE_W, PAGE_H = A4
LM, RM, TM, BM = 1.5 * cm, 1.9 * cm, 1.8 * cm, 1.8 * cm
LAB_W = 2.3 * cm          # gutter for "0 1 . 1"
LINE_H = 0.85 * cm

ST = {
    "body": ParagraphStyle("body", fontName="Arial", fontSize=11, leading=15),
    "small": ParagraphStyle("small", fontName="Arial", fontSize=8.5, leading=11),
    "cap": ParagraphStyle("cap", fontName="Arial-Bold", fontSize=11, leading=14, alignment=TA_CENTER),
    "marks": ParagraphStyle("marks", fontName="Arial-Bold", fontSize=11, leading=14, alignment=TA_RIGHT),
    "cell": ParagraphStyle("cell", fontName="Arial", fontSize=10, leading=13),
    "cellb": ParagraphStyle("cellb", fontName="Arial-Bold", fontSize=10, leading=13),
    "msc": ParagraphStyle("msc", fontName="Arial", fontSize=9.5, leading=12.4),
    "msb": ParagraphStyle("msb", fontName="Arial-Bold", fontSize=9.5, leading=12.4),
    "h1": ParagraphStyle("h1", fontName="Arial-Bold", fontSize=24, leading=29),
    "h2": ParagraphStyle("h2", fontName="Arial-Bold", fontSize=14, leading=18),
    "center": ParagraphStyle("center", fontName="Arial-Bold", fontSize=11, leading=15, alignment=TA_CENTER),
    "passage": ParagraphStyle("passage", fontName="Arial", fontSize=11, leading=16),
}


def para(s, style="body"):
    return Paragraph(markup.pdf(s), ST[style] if isinstance(style, str) else style)


# ----------------------------------------------------------------------------- furniture
RECORD = None   # when a list, labels record their page position instead of drawing (print images for the paper builder)


def _record(flow, w, h, kind, part):
    x, y = flow.canv.absolutePosition(0, 0)
    RECORD.append((flow.canv.getPageNumber(), x, y, w, h, kind, part))


class Label(Flowable):
    """AQA boxed question number: '0 1' or '0 1 . 1'."""
    def __init__(self, q, part=None):
        super().__init__()
        self.q, self.part = q, part

    def wrap(self, aw, ah):
        return LAB_W, 0.62 * cm

    def draw(self):
        c = self.canv
        if RECORD is not None:
            _record(self, (2 * 0.5 + (0.34 + 0.5 if self.part is not None else 0)) * cm, 0.55 * cm, "box", self.part)
            return
        c.setLineWidth(0.8)
        c.setFont("Arial-Bold", 11)
        digits = list(f"{self.q:02d}")
        x = 0
        bw, bh = 0.5 * cm, 0.55 * cm
        for d in digits:
            c.rect(x, 0, bw, bh)
            c.drawCentredString(x + bw / 2, 0.15 * cm, d)
            x += bw
        if self.part is not None:
            c.drawCentredString(x + 0.17 * cm, 0.15 * cm, ".")
            x += 0.34 * cm
            c.rect(x, 0, bw, bh)
            c.drawCentredString(x + bw / 2, 0.15 * cm, str(self.part))


class Lines(Flowable):
    """Ruled answer lines."""
    def __init__(self, n):
        super().__init__()
        self.n = n

    def wrap(self, aw, ah):
        self.width = aw
        return aw, self.n * LINE_H

    def split(self, aw, ah):
        k = int(ah // LINE_H)
        if k <= 0 or k >= self.n:
            return []
        return [Lines(k), Lines(self.n - k)]

    def draw(self):
        c = self.canv
        c.setStrokeColor(colors.HexColor("#8a8a8a"))
        c.setLineWidth(0.5)
        for i in range(self.n):
            y = i * LINE_H + 0.1 * cm
            c.line(0, y, self.width, y)


class AnswerLine(Flowable):
    """'Answer = ______________ unit' at the right."""
    def __init__(self, unit=""):
        super().__init__()
        self.unit = markup.plain(unit or "")

    def wrap(self, aw, ah):
        self.width = aw
        return aw, 0.9 * cm

    def draw(self):
        c = self.canv
        c.setFont("Arial", 11)
        uw = pdfmetrics.stringWidth(self.unit, "Arial", 11) + 6 if self.unit else 0
        x1 = self.width - uw
        x0 = x1 - 5.2 * cm
        c.drawRightString(x0 - 4, 0.25 * cm, "Answer =")
        c.setStrokeColor(colors.HexColor("#444444"))
        c.setLineWidth(0.6)
        c.line(x0, 0.2 * cm, x1, 0.2 * cm)
        if self.unit:
            c.drawString(x1 + 4, 0.25 * cm, self.unit)


class Space(Flowable):
    def __init__(self, h):
        super().__init__()
        self.h = h

    def wrap(self, aw, ah):
        return aw, self.h

    def draw(self):
        pass


def hang(label_flow, body, width=LAB_W):
    t = Table([[label_flow, body]], colWidths=[width, None])
    t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 0),
                           ("RIGHTPADDING", (0, 0), (-1, -1), 0), ("TOPPADDING", (0, 0), (-1, -1), 0), ("BOTTOMPADDING", (0, 0), (-1, -1), 0)]))
    return t


def marks_line(n):
    return para(f"[{n} mark{'s' if n != 1 else ''}]", "marks")


# ----------------------------------------------------------------------------- figures
FIG_NO = {"n": 0, "t": 0}


def table_flow(t: T, avail):
    data = [[para(h, "cellb") for h in t.header]] + [[para(c or "", "cell") if (c or not t.blank) else Spacer(1, 0.8 * cm) for c in r] for r in t.rows]
    ncol = len(t.header)
    widths = [w * cm for w in t.widths] if t.widths else [min(avail / ncol, 5.4 * cm)] * ncol
    tb = Table(data, colWidths=widths, hAlign="CENTER")
    tb.setStyle(TableStyle([("GRID", (0, 0), (-1, -1), 0.6, colors.black), ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                            ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 4)]))
    out = []
    if t.caption:
        out += [para(f"<b>{t.caption}</b>", "cap"), Spacer(1, 4)]
    return out + [tb]


def chart_flow(f: C, avail):
    r = figures.render(f)
    w = min(avail * 0.85, 14.5 * cm)
    h = w * r["h"] / r["w"]
    im = Image(r["png"], width=w, height=h)
    im.hAlign = "CENTER"
    out = []
    if f.caption:
        out += [para(f"<b>{f.caption}</b>", "cap"), Spacer(1, 4)]
    return out + [im]


def figs_flow(figs, avail):
    out = []
    for f in figs:
        out.append(Spacer(1, 6))
        out += table_flow(f, avail) if isinstance(f, T) else chart_flow(f, avail)
        out.append(Spacer(1, 8))
    return out


# ----------------------------------------------------------------------------- questions
def auto_lines(p: P):
    if p.lines is not None:
        return p.lines
    if p.ext:
        return 3 * p.marks + 2
    return max(2, 3 * p.marks - (1 if p.marks >= 3 else 0))


def part_body(p: P, avail):
    out = [para(p.text)]
    out += figs_flow(p.figs, avail)
    if p.after:
        out += [Spacer(1, 3), para(p.after)]
    out += [Spacer(1, 2), marks_line(p.marks), Spacer(1, 4)]
    if p.draw:
        out.append(Space(p.draw * LINE_H))
    if p.unit is not None:
        work = p.lines if p.lines is not None else 3 + 2 * p.marks
        if work:
            out.append(Space(work * 0.5 * cm))
        out.append(AnswerLine(p.unit))
    elif not p.draw:
        out.append(Lines(auto_lines(p)))
    out.append(Spacer(1, 12))
    return out


def question_flow(n, q: Q, avail):
    body = avail - LAB_W
    story = [CondPageBreak(7 * cm)]
    head = []
    if q.kind == "comp":
        head.append(para("Read the following passage."))
        head.append(Spacer(1, 6))
        rows = [[para(f"<b>{i}</b>", "small"), para(t, "passage")] for i, t in enumerate(q.passage, 1)]
        pt = Table(rows, colWidths=[0.6 * cm, body - 0.6 * cm])
        pt.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 0), ("BOTTOMPADDING", (0, 0), (-1, -1), 6)]))
        head += [pt, Spacer(1, 4), para("Use information in the passage and your own knowledge to answer the following questions. "
                                        "The numbers in the margin are paragraph numbers.", "small"), Spacer(1, 6)]
    if q.intro:
        head.append(para(q.intro))
    head += figs_flow(q.figs, body)
    if head:
        story.append(hang(Label(n), head))
        story.append(Spacer(1, 10))
    for j, p in enumerate(q.parts, 1):
        story.append(CondPageBreak(4 * cm))
        story.append(hang(Label(n, j), part_body(p, body)))
    return story


def essay_flow(n, pair, avail):
    body = avail - LAB_W
    story = [PageBreak(), hang(Label(n), [para("Write an essay on <b>one</b> of the topics below.")]), Spacer(1, 12)]
    for j, e in enumerate(pair, 1):
        story.append(hang(Label(n, j), [para("<b>Either</b>" if j == 1 else "<b>or</b>"), Spacer(1, 3), para(e.title), Spacer(1, 2), marks_line(25)]))
        story.append(Spacer(1, 12))
    story += [para("Shade the box to indicate which title you have answered.  ☐ 0{0} . 1   ☐ 0{0} . 2".format(n) if n < 10 else
                   "Indicate which title you have answered.", "small"), Spacer(1, 6), Lines(60)]
    return story


# ----------------------------------------------------------------------------- documents
class MsLabel(Flowable):
    """Mark-scheme question label ('01.3'), recordable like Label."""
    def __init__(self, text):
        super().__init__()
        self.text = text
        self.part = int(text.split(".")[1]) if "." in text else None

    def wrap(self, aw, ah):
        self.w = pdfmetrics.stringWidth(self.text, "Arial-Bold", 9.5)
        return self.w, 12

    def draw(self):
        if RECORD is not None:
            _record(self, self.w, 10, "txt", self.part)
            return
        self.canv.setFont("Arial-Bold", 9.5)
        self.canv.drawString(0, 2.5, self.text)


class Doc(BaseDocTemplate):
    def __init__(self, path, footer, deco=True, **kw):
        super().__init__(path, pagesize=A4, leftMargin=LM, rightMargin=RM, topMargin=TM, bottomMargin=BM, **kw)
        self.footer = footer
        self.deco = deco
        fr = Frame(LM, BM, PAGE_W - LM - RM, PAGE_H - TM - BM, id="f", leftPadding=0, rightPadding=0, topPadding=0, bottomPadding=0)
        self.addPageTemplates([PageTemplate(id="p", frames=[fr], onPage=self._deco)])

    def _deco(self, c, doc):
        if not self.deco:
            return
        c.saveState()
        if doc.page > 1:
            c.setFont("Arial", 11)
            c.drawCentredString(PAGE_W / 2, PAGE_H - 1.0 * cm, str(doc.page))
            c.setFont("Arial-Italic", 7)
            c.drawRightString(PAGE_W - 0.5 * cm, PAGE_H - 1.0 * cm, "Do not write")
            c.drawRightString(PAGE_W - 0.5 * cm, PAGE_H - 1.3 * cm, "outside the box")
            c.setStrokeColor(colors.HexColor("#bbbbbb"))
            c.line(PAGE_W - RM + 0.35 * cm, BM, PAGE_W - RM + 0.35 * cm, PAGE_H - TM)
        c.setFont("Arial", 7.5)
        c.setFillColor(colors.HexColor("#555555"))
        c.drawString(LM, 0.9 * cm, self.footer)
        c.drawRightString(PAGE_W - RM, 0.9 * cm, "Practice material written to the AQA 7402 specification – not an AQA paper")
        c.restoreState()


def cover(title, sub, minutes, total, paper=None):
    hrs = f"{minutes // 60} hour{'s' if minutes >= 120 else ''}" + (f" {minutes % 60} minutes" if minutes % 60 else "")
    out = [Spacer(1, 0.4 * cm), para("A-level", "h2"), para("BIOLOGY", "h1"), Spacer(1, 6), para(title, "h2"), Spacer(1, 4), para(sub),
           Spacer(1, 0.8 * cm)]
    boxes = Table([[para("<b>Materials</b><br/>For this paper you must have:<br/>• a ruler with millimetre measurements<br/>"
                         "• a scientific calculator."),
                    para(f"<b>Time allowed</b><br/>• {hrs}")]], colWidths=[10 * cm, 7 * cm])
    boxes.setStyle(TableStyle([("BOX", (0, 0), (-1, -1), 0.8, colors.black), ("INNERGRID", (0, 0), (-1, -1), 0.8, colors.black),
                               ("VALIGN", (0, 0), (-1, -1), "TOP"), ("TOPPADDING", (0, 0), (-1, -1), 6), ("BOTTOMPADDING", (0, 0), (-1, -1), 8)]))
    out += [boxes, Spacer(1, 0.6 * cm)]
    extra = ""
    if paper == 3:
        extra = "• Answer <b>one</b> question from the essay question, which is the final question.<br/>"
    instr = ("<b>Instructions</b><br/>• Use black ink or black ball-point pen.<br/>• Fill in the boxes at the top of this page.<br/>"
             "• Answer <b>all</b> questions.<br/>" + extra +
             "• You must answer the questions in the spaces provided. Do not write outside the box around each page or on blank pages.<br/>"
             "• Do all rough work in this book. Cross through any work you do not want to be marked.<br/>"
             "• Show all your working.<br/><br/><b>Information</b><br/>• The marks for questions are shown in brackets.<br/>"
             f"• The maximum mark for this paper is {total}.")
    out += [para(instr), Spacer(1, 1.2 * cm),
            para("<font size=8 color='#555555'>Written for revision to the AQA A-level Biology (7402) specification. This is not an AQA paper; "
                 "real past papers are available free from aqa.org.uk.</font>"), PageBreak()]
    return out


def build_paper(path, title, sub, minutes, total, questions, essays=None, footer="", paper=None):
    doc = Doc(path, footer or title)
    avail = PAGE_W - LM - RM
    story = cover(title, sub, minutes, total, paper)
    story.append(para("Answer <b>all</b> questions in the spaces provided.", "center"))
    story.append(Spacer(1, 12))
    n = 1
    for q in questions:
        story += question_flow(n, q, avail)
        story.append(Spacer(1, 6))
        n += 1
    if essays:
        story += essay_flow(n, essays, avail)
    story += [Spacer(1, 14), para("<b>END OF QUESTIONS</b>", "center")]
    doc.build(story)


# ----------------------------------------------------------------------------- mark schemes
GUIDE = re.compile(r"^(Accept|Reject|Ignore|Note|Allow|Do not accept|Credit|Neutral|Must|ECF|Correct answer|One mark)\b|^\d+ marks? for|\(1 mark( for [^)]*)?\)\s*$", re.I)


def split_ms(ms):
    pts, guide = [], []
    for s in ms:
        (guide if GUIDE.search(s) and not s.lower().startswith("correct answer") else pts).append(s)
    return pts, guide


def graded(p: P):
    """True when the comments say how partial credit works ('2 marks for all three; 1 mark for two')."""
    return any(re.search(r"marks? for (all|\d)", g, re.I) for g in split_ms(p.ms)[1])


def mark_label(p: P):
    pts, _ = split_ms(p.ms)
    return f"{p.marks} max" if len(pts) > p.marks and not p.answer and not graded(p) else str(p.marks)


def part_ms_cells(label, p: P):
    pts, guide = split_ms(p.ms)
    ans = []
    if p.answer:
        ans.append(para(f"Correct answer {markup.pdf(p.answer)} = <b>{p.marks} mark{'s' if p.marks > 1 else ''}</b>" + (";;" if p.marks == 2 else ";"), "msc"))
        pts = pts[1:] if p.marks > 1 else []     # the first point restates the answer
        if pts:
            ans.append(para("Accept for <b>1 mark</b>:" if p.marks == 2 else "For partial credit:", "msc"))
    for i, s in enumerate(pts, 1):
        ans.append(para(f"{i}. {s}" if len(pts) > 1 else s, "msc"))
    g = [para(x, "msc") for x in guide] or [para("", "msc")]
    return [MsLabel(label), ans, para(f"<b>{mark_label(p)}</b>", "msb"), g]


ESSAY_BANDS = [
    ("21–25", "Extended abstract", "A holistic, fully integrated answer that links several different topics clearly to the theme. Detailed, accurate A-level "
     "biology with precise terminology, always clearly explained; no significant errors or irrelevant material. Top of the band shows reading beyond the specification."),
    ("16–20", "Relational", "Several topics linked to the theme as a series of interrelated, clearly explained points. Biology fundamentally correct with some "
     "detailed points; perhaps one significant error or one irrelevant topic."),
    ("11–15", "Multistructural", "Mostly suitable topics, but they are not linked to each other or to the theme. Usually correct A-level biology lacking detail; "
     "some significant errors or more than one irrelevant topic."),
    ("6–10", "Unistructural", "Deals mainly with one or two relevant topics. Superficial, poorly explained biology with limited terminology; several errors or irrelevant topics."),
    ("1–5", "Unfocused", "Addresses the theme only indirectly; a list of descriptive facts, often below A-level and with many errors."),
    ("0", "", "Nothing of relevance or no response."),
]


def ms_table(rows):
    widths = [1.9 * cm, 9.0 * cm, 1.5 * cm, None]
    W = PAGE_W - LM - RM
    widths[3] = W - sum(w for w in widths[:3])
    head = [[para("<b>Question</b>", "msb"), para("<b>Marking guidance</b>", "msb"), para("<b>Mark</b>", "msb"), para("<b>Comments</b>", "msb")]]
    tb = Table(head + rows, colWidths=widths, repeatRows=1)
    tb.setStyle(TableStyle([("GRID", (0, 0), (-1, -1), 0.5, colors.black), ("VALIGN", (0, 0), (-1, -1), "TOP"),
                            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#e6e6e6")),
                            ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 5)]))
    return tb


def essay_ms(n, pair):
    out = [para(f"<b>Question {n:02d}: essay (25 marks)</b>", "h2"), Spacer(1, 4),
           para("Mark the essay as a whole by level, then place it within the level. Credit any relevant A-level biology; the topic lists "
                "below are suggestions, not a checklist. To reach the top bands an essay should use at least five topics from different parts "
                "of the specification and keep tying them to the title."), Spacer(1, 6)]
    rows = [[para(f"<b>{b}</b>", "msb"), para(f"<b>{n_}</b>", "msb"), para(d, "msc")] for b, n_, d in ESSAY_BANDS]
    tb = Table([[para("<b>Mark</b>", "msb"), para("<b>Level</b>", "msb"), para("<b>Descriptor</b>", "msb")]] + rows,
               colWidths=[1.6 * cm, 3.2 * cm, PAGE_W - LM - RM - 4.8 * cm])
    tb.setStyle(TableStyle([("GRID", (0, 0), (-1, -1), 0.5, colors.black), ("VALIGN", (0, 0), (-1, -1), "TOP"),
                            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#e6e6e6"))]))
    out += [tb, Spacer(1, 10)]
    from bank.topics import BY_SLUG
    for j, e in enumerate(pair, 1):
        out += [para(f"<b>{n:02d}.{j}  {e.title}</b>"), Spacer(1, 3)]
        lines = e.points or [f"{BY_SLUG[t]['code']} {BY_SLUG[t]['name']}" for t in e.topics]
        out += [para("• " + x, "msc") for x in lines] + [Spacer(1, 8)]
    return out


def build_ms(path, title, sub, questions, essays=None, footer=""):
    doc = Doc(path, footer or title)
    story = [para("MARK SCHEME", "h2"), para(title, "h1"), Spacer(1, 4), para(sub), Spacer(1, 10),
             para("Marking points are separated by numbers; each is worth one mark unless stated. <b>max</b> means more creditable points are "
                  "listed than there are marks. ;; marks a two-mark answer. Comments give answers to accept, reject or ignore.", "small"), Spacer(1, 10)]
    n = 1
    for q in questions:
        rows = [part_ms_cells(f"{n:02d}.{j}", p) for j, p in enumerate(q.parts, 1)]
        rows.append([para("", "msc"), para("<b>Question total</b>", "msb"), para(f"<b>{q.marks}</b>", "msb"), para("", "msc")])
        story += [ms_table(rows), Spacer(1, 12)]
        n += 1
    if essays:
        story += [PageBreak()] + essay_ms(n, essays)
    doc.build(story)
