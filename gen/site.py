"""Static HTML site generator.  All interactivity (progress, quick checks, filters, exam timer,
quick-fire, search) is in site/app.js; state lives in localStorage, so the site works from plain
files with no server."""
import html as H, json, re
from bank.topics import TOPICS, BY_SLUG, SECTIONS, PAPERS, REQUIRED_PRACTICALS
from . import markup, figures
from .model import T, C, P, Q, M, Essay, Note
from .pdf import split_ms, mark_label, graded, ESSAY_BANDS

DL = {1: "Foundation", 2: "Core", 3: "Standard", 4: "Hard", 5: "Stretch"}
DG = {1: "grade E–D", 2: "grade C", 3: "grade B", 4: "grade A", 5: "grade A*"}
FAVICON = '<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 32 32%22%3E%3Crect width=%2232%22 height=%2232%22 rx=%227%22 fill=%22%232f7fa8%22/%3E%3Cg transform=%22translate(4 4)%22 fill=%22none%22 stroke=%22%23fff%22 stroke-width=%222.1%22 stroke-linecap=%22round%22 stroke-linejoin=%22round%22%3E%3Cpath d=%22M7 2.5c0 5.5 10 4.5 10 9.5s-10 4-10 9.5%22/%3E%3Cpath d=%22M17 2.5c0 5.5-10 4.5-10 9.5s10 4 10 9.5%22/%3E%3Cpath d=%22M8.6 5.2h6.8M8.6 18.8h6.8M10.2 9.4h3.6M10.2 14.6h3.6%22/%3E%3C/g%3E%3C/svg%3E">'
LOGO = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 2.5c0 5.5 10 4.5 10 9.5s-10 4-10 9.5"/><path d="M17 2.5c0 5.5-10 4.5-10 9.5s10 4 10 9.5"/><path d="M8.6 5.2h6.8M8.6 18.8h6.8M10.2 9.4h3.6M10.2 14.6h3.6"/></svg>'  # subject icon, shared with the Stanley Studying Section hub
SERIES_ORDER = ["JUN25", "JUN24", "JUN23", "JUN22", "NOV21", "NOV20", "JUN19", "JUN18", "JUN17", "SPEC"]


def esc(s):
    return H.escape(s or "", quote=True)


def fmt(s):
    return markup.html(s)


def series_name(s):
    return "Specimen" if s == "SPEC" else {"JUN": "June ", "NOV": "November "}[s[:3]] + "20" + s[3:]


def diff(d, label=True):
    dots = "".join(f'<i class="{"on" if i <= d else ""}"></i>' for i in range(1, 6))
    return f'<span class="diff d{d}" title="Difficulty {d}/5 – {DL[d]} ({DG[d]})">{dots}' + (f" {DL[d]}" if label else "") + "</span>"


def ppills(papers):
    return "".join(f'<span class="ppill p{p}">P{p}</span>' for p in papers)


def page(title, body, depth=0, active="", hero="", extra_head=""):
    r = "../" * depth
    nav = [("index.html", "Topics", "topics"), ("notes.html", "Notes", "notes"), ("past.html", "Past papers", "past"), ("mocks.html", "Mock papers", "mocks"),
           ("builder.html", "Build a paper", "builder"), ("essays.html", "Essays", "essays"), ("practicals.html", "Practicals", "practicals"), ("practice.html", "Quick-fire", "practice"),
           ("search.html", "Search", "search"), ("spec.html", "Specification", "spec")]
    links = "".join(f'<a href="{r}{u}" class="{"on" if k == active else ""}">{t}</a>' for u, t, k in nav)
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8">{FAVICON}<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)} · AQA A-level Biology</title><link rel="stylesheet" href="{r}style.css">{extra_head}<script src="{r}app.js"></script><script src="{r}automark.js" data-subject="AQA A-level Biology" defer></script><script src="/StanleyStudyingSection/account.js" defer></script></head>
<body><header class="top"><div class="wrap"><a class="brand" href="{r}index.html">{LOGO}<span>AQA Biology · 7402</span></a>
<nav class="main">{links}<button class="tbtn" id="themebtn" title="Light / dark">◐</button></nav></div></header>
{hero}<main><div class="wrap">{body}</div></main>
<footer><div class="wrap">Revision site for AQA A-level Biology (7402). Practice questions, notes, mock papers and mark schemes on this site are original,
written to the AQA specification; they are not AQA material. Real past papers, mark schemes and examiners' reports are © AQA and are linked for
private revision; the originals are free at <a href="https://www.aqa.org.uk/subjects/biology/a-level/biology-7402/assessment-resources">aqa.org.uk</a>.
Difficulty ratings are estimates.</div></footer></body></html>"""


def hero(title, sub, crumbs=None, pills=""):
    cr = ('<div class="crumbs">' + " / ".join(f'<a href="{u}">{esc(t)}</a>' for u, t in crumbs) + "</div>") if crumbs else ""
    return f'<section class="hero small"><div class="wrap">{cr}<h1>{title}</h1><p>{sub}</p>{pills}</div></section>'


# ----------------------------------------------------------------------------- figures
def fig_html(f, r):
    if isinstance(f, T):
        head = "".join(f"<th>{fmt(h)}</th>" for h in f.header)
        rows = "".join("<tr>" + "".join(f'<td class="{"blank" if f.blank and not c else ""}">{fmt(c)}</td>' for c in row) + "</tr>" for row in f.rows)
        cap = f"<figcaption>{fmt(f.caption)}</figcaption>" if f.caption else ""
        return f'<figure>{cap}<table class="dt"><tr>{head}</tr>{rows}</table></figure>'
    rr = figures.render(f)
    cap = f"<figcaption>{fmt(f.caption)}</figcaption>" if f.caption else ""
    return f'<figure>{cap}<span class="paperbg"><img src="{r}fig/{rr["svg"]}" width="{min(rr["w"], 620)}" alt="graph" loading="lazy"></span></figure>'


def figs_html(figs, r):
    return "".join(fig_html(f, r) for f in figs)


# ----------------------------------------------------------------------------- bank questions
def part_html(p: P, r):
    ext = '<span class="ext" title="Extended response">extended response</span>' if p.ext else ""
    mk = f'<span class="mk">[{p.marks} mark{"s" if p.marks != 1 else ""}]</span>'
    out = f'<div>{mk}{fmt(p.text)}{ext}<span class="pd">{diff(p.d, False)}</span></div>' + figs_html(p.figs, r)
    if p.after:
        out += f"<div>{fmt(p.after)}</div>"
    if p.unit is not None:
        out += f'<div class="ansline calc"><span>Answer =</span><span>{fmt(p.unit)}</span></div>'
    return out


def lab(n, j=None):
    return f"{n:02d}" + (f".{j}" if j is not None else "")


def parts_html(q: Q, r, n=1):
    return "".join(f'<div class="part"><div class="lab">{lab(n, j)}</div><div>{part_html(p, r)}</div></div>' for j, p in enumerate(q.parts, 1))


def ms_part(label, p: P):
    pts, guide = split_ms(p.ms)
    cells = []
    if p.answer:
        cells.append(f'<div class="anyn">Correct answer: {fmt(p.answer)} → {p.marks} mark{"s" if p.marks > 1 else ""}</div>')
        pts = pts[1:] if p.marks > 1 else []
        if pts:
            cells.append('<div class="anyn">Otherwise, credit working:</div>')
    elif len(pts) > p.marks and not graded(p):
        cells.append(f'<div class="anyn">Any {p.marks} from:</div>')
    cells += [f'<div class="pt"><span class="tk">{i}.</span><span>{fmt(s)}</span></div>' for i, s in enumerate(pts, 1)]
    g = "".join(f"<div>{fmt(x)}</div>" for x in guide)
    return f'<tr><td class="ql">{label}</td><td>{"".join(cells)}</td><td class="mk">{mark_label(p)}</td><td class="guide">{g}</td></tr>'


def ms_html(q: Q, n=1):
    rows = "".join(ms_part(lab(n, j), p) for j, p in enumerate(q.parts, 1))
    return (f'<details class="ms"><summary>Mark scheme</summary><table class="mst"><tr><th>Question</th><th>Marking guidance (click a point to tick it)</th>'
            f'<th>Mark</th><th>Comments</th></tr>{rows}<tr><td></td><td><b>Total</b></td><td class="mk">{q.marks}</td><td></td></tr></table></details>')


def qtypes(q: Q):
    ty = {"structured"}
    if any(p.unit is not None or p.answer for p in q.parts):
        ty.add("calc")
    if q.ext_marks:
        ty.add("ext")
    if q.kind:
        ty.add(q.kind)
    return " ".join(sorted(ty))


def passage_html(q: Q):
    if not q.passage:
        return ""
    ps = "".join(f"<p><b>{i}</b><span>{fmt(t)}</span></p>" for i, t in enumerate(q.passage, 1))
    return f'<div class="small muted">Read the following passage. The numbers are paragraph numbers.</div><div class="passage">{ps}</div>'


KIND = {"comp": "Comprehension (Paper 2 style)", "data": "Critical analysis of data (Paper 3 style)"}


def question_html(q: Q, label, r, n=None, exam=False, link=True):
    topics = [q.topic] + q.also
    tags = "".join(f'<a class="tagt" href="{r}topic/{t}.html">{BY_SLUG[t]["code"]} {esc(BY_SLUG[t]["name"])}</a>' for t in topics) if link else ""
    st = ('<span class="stbtns"><button data-v="1" title="Needs more work">Needs work</button><button data-v="2" title="I can do this">Secure</button></span>'
          if not exam else "")
    title = f" – {esc(q.title)}" if q.title else ""
    kind = f' <span class="ext">{KIND[q.kind]}</span>' if q.kind else ""
    intro = f"<div>{fmt(q.intro)}</div>" if q.intro else ""
    num = n or 1
    markin = f'<div class="markin">Marks awarded <input type="number" min="0" max="{q.marks}" data-q="{esc(q.id)}"> / {q.marks}</div>' if exam else ""
    return (f'<article class="q" id="{esc(q.id)}" data-id="{esc(q.id)}" data-d="{q.d}" data-ty="{qtypes(q)}">'
            f'<div class="qh"><div><span class="num">{label}{title}</span>{kind} <span class="meta">{q.marks} marks · {esc(q.id)}</span></div>'
            f'<div class="right">{diff(q.d)}{st}</div></div>{tags and f"<div>{tags}</div>"}{passage_html(q)}{intro}{figs_html(q.figs, r)}'
            f'{parts_html(q, r, num)}{ms_html(q, num)}{markin}</article>')


def mcq_html(m: M, label, r):
    opts = "".join(f'<button class="opt" data-l="{L}"><b>{L}</b><span>{fmt(o)}</span></button>' for L, o in zip("ABCD", m.options))
    return (f'<article class="q mcq" id="{esc(m.id)}" data-id="{esc(m.id)}" data-d="{m.d}" data-ans="{m.answer}" data-ty="mcq">'
            f'<div class="qh"><div><span class="num">{label}</span> <span class="meta">1 mark · tick one box · {esc(m.id)}</span></div>'
            f'<div class="right">{diff(m.d)}<span class="stbtns"><button data-v="1">Needs work</button><button data-v="2">Secure</button></span></div></div>'
            f'<div>{fmt(m.stem)}</div>{figs_html(m.figs, r)}<div class="opts">{opts}</div><div class="fb"><b>Answer: {m.answer}.</b> {fmt(m.why)}</div></article>')


# ----------------------------------------------------------------------------- real AQA questions
def _doc(r, n):
    """Link to an official PDF: copied ones live in official/, old-specification ones link to their source."""
    return n if str(n).startswith("http") else f"{r}official/{n}"


def past_label(it):
    if it.get("legacy"):
        return it["legacy"]
    return f"{series_name(it['series'])} · Paper {it['paper']} · Question {it['q']:02d}"


def past_html(it, r, show_topics=True):
    tags = "".join(f'<a class="tagt" href="{r}topic/{t}.html">{BY_SLUG[t]["code"]} {esc(BY_SLUG[t]["name"])}</a>' for t in it["topics"]) if show_topics else ""
    if it.get("essay"):
        tags = f'<a class="tagt" href="{r}essays.html">Paper 3 essay</a>'
    parts = ""
    pt = [(s["part"], s.get("topic")) for s in it["subs"] if s.get("part") is not None]
    if pt and show_topics and not it.get("essay"):
        parts = '<div class="partlist">' + " · ".join(f"{it['q']:02d}.{p} {BY_SLUG[t]['code'] if t else '–'}" for p, t in pt) + "</div>"
    ms_link = f'<a class="btn ghost sm" href="{_doc(r, it["ms"])}#page={it.get("ms_page") or 1}" target="_blank">MS PDF p.{it.get("ms_page") or 1}</a>' if it.get("ms") else ""
    er_link = f'<a class="btn ghost sm" href="{r}official/{it["er"]}" target="_blank">Examiners\' report</a>' if it.get("er") else ""
    msb = '<button class="btn sm showms-btn">Mark scheme</button>' if it.get("ms_img") else ""
    msimg = f'<div class="msimg crop"><img data-src="{r}past/{it["ms_img"]}" alt="mark scheme"></div>' if it.get("ms_img") else ""
    img = f'<div class="crop"><img src="{r}past/{it["img"]}" alt="{esc(past_label(it))}" loading="lazy"></div>' if it.get("img") else ""
    return (f'<article class="q past" id="{esc(it["id"])}" data-id="{esc(it["id"])}" data-d="{it["diff"]}" data-ty="past">'
            f'<div class="qh"><div><span class="num">{esc(past_label(it))}</span> <span class="meta">{it["marks"]} marks</span></div>'
            f'<div class="right">{diff(it["diff"])}<span class="stbtns"><button data-v="1">Needs work</button><button data-v="2">Secure</button></span></div></div>'
            f'{tags and f"<div>{tags}</div>"}{parts}{img}<div class="acts">{msb}'
            f'<a class="btn ghost sm" href="{_doc(r, it["qp"])}#page={it["page"]}" target="_blank">Question paper p.{it["page"]}</a>{ms_link}{er_link}</div>{msimg}</article>')


# ----------------------------------------------------------------------------- shared bits
def filters(scope, types=True):
    ds = "".join(f'<label><input type="checkbox" name="d" value="{d}" checked>{diff(d, False)} {DL[d]}</label>' for d in range(1, 6))
    ty = ('<select name="ty"><option value="">All types</option><option value="calc">Calculations</option><option value="ext">Extended response</option>'
          '<option value="comp">Comprehension</option><option value="data">Data analysis</option></select>') if types else ""
    return (f'<div class="filters" data-scope="{scope}"><div class="grp"><b>Difficulty</b>{ds}</div><div class="grp">{ty}'
            '<select name="st"><option value="">Any status</option><option value="0">Not tried</option><option value="1">Needs work</option><option value="2">Secure</option></select>'
            '<input type="search" placeholder="Filter by keyword"> <span class="count muted small"></span></div></div>')


def notes_html(n: Note):
    if not n:
        return '<p class="muted">Notes for this topic are being written.</p>'
    out = '<div class="notes">'
    for head, bullets in n.sections:
        out += f"<h3>{fmt(head)}</h3><ul>" + "".join(f"<li>{fmt(b)}</li>" for b in bullets) + "</ul>"
    if n.keys:
        out += '<h3>Key terms</h3><div class="keys">' + "".join(f"<div><b>{fmt(k)}</b>{fmt(v)}</div>" for k, v in n.keys) + "</div>"
    if n.mistakes:
        out += '<div class="mist"><b>Where marks are lost</b><ul>' + "".join(f"<li>{fmt(x)}</li>" for x in n.mistakes) + "</ul></div>"
    return out + "</div>"


# ----------------------------------------------------------------------------- pages
def topic_page(t, qs, ms, past, note, pdfs, essays):
    r = "../"
    pills = f'<span class="pill">Topic {t["module"]}</span>' + "".join(f'<span class="pill">Paper {p}</span>' for p in t["papers"])
    hero_ = hero(f'{t["code"]} {esc(t["name"])}', esc(t["section"]), [(r + "index.html", "Topics")], pills)
    ids = [q.id for q in qs] + [m.id for m in ms] + [it["id"] for it in past]
    spec = f'<div class="card mod mod-{t["module"]}"><b>What the specification requires</b><p style="margin:6px 0 0">{fmt(t["summary"])}</p></div>'
    for n, txt in t["rps"]:
        spec += f'<div class="card rp" style="margin-top:10px"><b>Required practical {n}</b><p style="margin:4px 0 0">{esc(txt)}</p></div>'
    dl = ('<p class="small" style="margin-top:12px">Printable: ' + " · ".join(f'<a href="{r}{u}">{esc(nm)}</a>' for nm, u in pdfs) + " · " if pdfs else '<p class="small" style="margin-top:12px">')
    dl += f'<a href="{r}practice.html?topic={t["slug"]}">Quick-fire this topic</a>'
    if essays:
        dl += f' · <a href="{r}essays.html#t-{t["slug"]}">{len(essays)} essay title{"s" if len(essays) > 1 else ""} that use this topic</a>'
    dl += "</p>"
    prog = f'<div data-ids="{" ".join(ids)}" style="margin-top:8px"><span class="prog small muted"></span><div class="bar"><i></i></div></div>'
    tabs = (f'<div class="tabs"><button data-p="tn" class="on">Notes</button><button data-p="tq">Practice questions<span class="n">{len(qs)}</span></button>'
            f'<button data-p="tm">Quick checks<span class="n">{len(ms)}</span></button>'
            f'<button data-p="tp">Real AQA questions<span class="n">{len(past)}</span></button></div>')
    p1 = filters("tq") + "".join(question_html(q, f"Question {i}", r) for i, q in enumerate(qs, 1)) if qs else '<p class="muted">No practice questions yet.</p>'
    p2 = filters("tm", types=False) + "".join(mcq_html(m, f"Check {i}", r) for i, m in enumerate(ms, 1)) if ms else '<p class="muted">No quick checks yet.</p>'
    p3 = (filters("tp", types=False) + '<p class="small muted">Every AQA 7402 question with a part on this topic (specimen to June 2025), newest first. '
          'The line under the tags shows which topic each numbered part tests. Difficulty comes from what the examiners\' report says about how students did, '
          'together with the demand of the question.</p>' + "".join(past_html(it, r) for it in past)) if past else '<p class="muted">No AQA question in the papers indexed has its main focus here.</p>'
    body = (spec + dl + prog + tabs + f'<div class="panel on" id="tn">{notes_html(note)}</div><div class="panel" id="tq">{p1}</div>'
            f'<div class="panel" id="tm">{p2}</div><div class="panel" id="tp">{p3}</div>')
    return page(f'{t["code"]} {t["name"]}', body, 1, "topics", hero_)


def index_page(counts, per_topic):
    hero_ = ('<section class="hero"><div class="wrap"><h1>AQA A-level Biology</h1>'
             '<p>Every section of the 7402 specification with revision notes, original practice questions and mark schemes, every real AQA question '
             'sorted by topic with its mark scheme, Paper 3 essays, the twelve required practicals and full mock papers built to the exact structure of '
             'Papers 1, 2 and 3. Every question carries a 1–5 difficulty rating.</p>'
             f'<span class="pill">{counts["q"]} practice questions</span><span class="pill">{counts["m"]} quick checks</span>'
             f'<span class="pill">{counts["past"]} real AQA questions</span>' + (f'<span class="pill">{counts["old"]} old-spec questions</span>' if counts.get("old") else '') + f'<span class="pill">{counts["mocks"]} mock papers</span>'
             f'<span class="pill">{counts["essays"]} essay titles</span></div></section>')
    cards = []
    for p, info in PAPERS.items():
        cards.append(f'<div class="card"><span class="ppill p{p}">Paper {p}</span><h3 style="margin-top:6px">{info["code"]} · {esc(info["long"])}</h3>'
                     f'<p>{info["marks"]} marks · {info["time"]}<br><span class="small">{esc(info["layout"])}</span></p><a class="btn sm" href="mocks.html#p{p}">Mock papers</a> '
                     f'<a class="btn ghost sm" href="past.html#p{p}">Past papers</a></div>')
    body = f'<div class="grid g3">{"".join(cards)}</div>'
    body += ('<div class="note" style="margin-top:16px"><b>Difficulty ratings</b>: ' + " · ".join(f"{diff(d)} ≈ {DG[d]}" for d in range(1, 6)) +
             '. Practice questions are rated part by part when written; real AQA questions are rated from the examiners\' reports.</div>')
    for sec in SECTIONS:
        ts = [t for t in TOPICS if t["module"] == sec["n"]]
        rows = []
        for t in ts:
            c = per_topic[t["slug"]]
            rows.append(f'<a class="trow mod-{sec["n"]}" href="topic/{t["slug"]}.html" data-ids="{" ".join(c["ids"])}"><span class="code">{t["code"]}</span>'
                        f'<div style="flex:1"><div class="nm">{esc(t["name"])}</div><div class="meta">{c["q"]} questions · {c["m"]} checks · {c["past"]} AQA'
                        f'{" · notes" if c["notes"] else ""} <span class="prog"></span></div><div class="bar"><i></i></div></div></a>')
        tag = "Skills" if sec["n"] == 0 else f'Topic {sec["n"]}'
        body += (f'<div class="modhead mod-{sec["n"]}"><span class="tag">{tag}</span><h2>{esc(sec["name"])}</h2>'
                 f'<span class="pp">{ppills(sec["papers"])}</span></div><div class="tlist">{"".join(rows)}</div>')
    return page("Topics", body, 0, "topics", hero_)


def past_page(counts_series, files, guides):
    hero_ = hero("Real AQA past papers", "Every public 7402 A-level paper from the specimen to June 2025, with mark schemes and examiners' reports. "
                 "Open a paper question by question to see each question's topics, difficulty and mark scheme.")
    body = ""
    for p in (1, 2, 3):
        rows = []
        for s in SERIES_ORDER:
            fs = files.get((str(p), s), {})
            if not fs:
                continue
            links = " · ".join(f'<a href="official/{fs[k]}" target="_blank">{n}</a>' for k, n in (("QP", "Question paper"), ("MS", "Mark scheme"), ("ER", "Examiners' report")) if k in fs)
            n = counts_series.get((str(p), s), 0)
            rows.append(f'<tr><td><b>{series_name(s)}</b></td><td>{links}</td><td><a href="paper/{p}-{s}.html">By question ({n} questions)</a></td></tr>')
        body += (f'<h2 class="sec" id="p{p}"><span class="ppill p{p}">Paper {p}</span> {PAPERS[p]["code"]} · {esc(PAPERS[p]["long"])}</h2>'
                 f'<table class="list"><tr><th>Series</th><th>Documents</th><th>Browse</th></tr>{"".join(rows)}</table>')
    body += ('<p class="note" style="margin-top:18px">AQA has not published the June 2017–2019 Paper 1 papers or the June 2018 Paper 3 on its website, '
             'so they are not here. June 2020 papers were sat in November 2020. Papers marked CR on AQA\'s site have third-party images removed.</p>')
    if guides:
        body += '<p>AQA\'s guidance on the Paper 3 essay: ' + " · ".join(f'<a href="official/{g}" target="_blank">{n}</a>' for n, g in guides) + "</p>"
    return page("Past papers", body, 0, "past", hero_)


def paper_page(items, p, s):
    r = "../"
    hero_ = hero(f"{series_name(s)} · Paper {p}", f'{PAPERS[int(p)]["code"]} · {esc(PAPERS[int(p)]["long"])} – question by question, with topics and difficulty.',
                 [(r + "past.html", "Past papers")])
    tot = sum(it["marks"] for it in items)
    body = f'<p class="muted">{len(items)} questions · {tot} marks</p>' + filters("pp", False) + '<div id="pp">' + "".join(past_html(it, r) for it in items) + "</div>"
    return page(f"{series_name(s)} Paper {p}", body, 1, "past", hero_)


def mocks_page(mocks):
    hero_ = hero("Mock papers", "Full practice papers built to the 7402 structure. Paper 1 (topics 1–4) and Paper 2 (topics 5–8): 91 marks in 2 hours, "
                 "Paper 2 ending with a 15-mark comprehension. Paper 3 (all topics): 78 marks in 2 hours – structured questions, a 15-mark data analysis "
                 "question and a 25-mark essay from a choice of two.")
    body = ""
    for p in (1, 2, 3):
        rows = []
        for mk in [m for m in mocks if m["paper"] == p]:
            secs = sorted({BY_SLUG[t]["module"] for t in mk["topics"]} - {0})
            rows.append(f'<tr><td><b>Set {mk["n"]:02d}</b></td><td><a href="mock/{mk["id"]}.html">Sit online</a></td>'
                        f'<td><a href="pdf/mock/{mk["id"]}-QP.pdf">Question paper</a> · <a href="pdf/mock/{mk["id"]}-MS.pdf">Mark scheme</a></td>'
                        f'<td>{diff(mk["d"])}</td><td class="small muted">{len(mk["questions"]) + (1 if mk["essays"] else 0)} questions · {mk["marks"]} marks · topics {", ".join(map(str, secs))}</td>'
                        f'<td class="small" data-score="{mk["id"]}"></td></tr>')
        if not rows:
            rows = ['<tr><td colspan="6" class="muted">The question bank cannot fill this paper yet.</td></tr>']
        body += (f'<h2 class="sec" id="p{p}"><span class="ppill p{p}">Paper {p}</span> {PAPERS[p]["code"]} · {esc(PAPERS[p]["long"])}</h2>'
                 f'<table class="list"><tr><th>Set</th><th>Online</th><th>PDF</th><th>Difficulty</th><th>Contents</th><th>Your score</th></tr>{"".join(rows)}</table>')
    body += """<script>document.addEventListener('DOMContentLoaded',()=>document.querySelectorAll('[data-score]').forEach(td=>{const s=LS.get('score:'+td.dataset.score,null);if(s!==null)td.textContent=s+' marks'}))</script>"""
    return page("Mock papers", body, 0, "mocks", hero_)


def essay_card(e: Essay, r, n=None):
    tops = "".join(f'<a class="tagt" href="{r}topic/{t}.html">{BY_SLUG[t]["code"]} {esc(BY_SLUG[t]["name"])}</a>' for t in e.topics)
    src = "Practice title" if e.source == "practice" else f"AQA {series_name(e.source)} Paper 3"
    pts = "".join(f"<li>{fmt(x)}</li>" for x in e.points)
    plan = f'<details><summary>Suggested plan</summary><ul>{pts}</ul></details>' if pts else ""
    return f'<div class="essay" id="{e.id}"><div class="src">{src}</div><h3>{fmt(e.title)}</h3><div>{tops}</div>{plan}</div>'


def essays_page(essays, guides):
    r = ""
    hero_ = hero("Paper 3 essays", "The 25-mark essay is the last question on Paper 3: one title from a choice of two. Every title AQA has set, practice titles, "
                 "plans, and the mark bands examiners use.")
    bands = "".join(f"<tr><td>{b}</td><td><b>{n}</b></td><td>{esc(d)}</td></tr>" for b, n, d in ESSAY_BANDS)
    body = ('<div class="card"><h3>How the essay is marked</h3><p>The essay is marked as a whole against five levels. What moves an essay up is <b>synopsis</b>: '
            'drawing on at least five topics from different parts of the specification, each explained at A-level detail and tied back to the title. '
            'Lists of facts, topics that do not fit the title, and errors pull it down.</p>'
            f'<table class="list bands"><tr><th>Marks</th><th>Level</th><th>What it looks like</th></tr>{bands}</table>'
            '<p class="small" style="margin-top:8px">Spend about 35–40 minutes: 5 minutes choosing and planning (five to seven paragraphs, each a different topic), '
            '30 minutes writing. Open with a sentence that defines the theme, not a long introduction. Each paragraph: name the process, explain it in detail, then '
            'say in one sentence why it shows the importance of the theme.</p>')
    if guides:
        body += '<p class="small">AQA\'s own guidance: ' + " · ".join(f'<a href="official/{g}" target="_blank">{n}</a>' for n, g in guides) + "</p>"
    body += "</div>"
    real = [e for e in essays if e.source != "practice"]
    prac = [e for e in essays if e.source == "practice"]
    real.sort(key=lambda e: SERIES_ORDER.index(e.source))
    body += f'<h2 class="sec">Titles AQA has set ({len(real)})</h2>' + "".join(essay_card(e, r) for e in real)
    body += f'<h2 class="sec">Practice titles ({len(prac)})</h2><p class="muted">Written in AQA\'s style ("The importance of …"). These also appear in the Paper 3 mock papers.</p>'
    body += "".join(essay_card(e, r) for e in prac)
    # by topic index
    body += '<h2 class="sec">Which titles use each topic</h2><table class="list">'
    for t in TOPICS:
        es = [e for e in essays if t["slug"] in e.topics]
        if es:
            body += (f'<tr id="t-{t["slug"]}"><td><a href="topic/{t["slug"]}.html">{t["code"]}</a></td><td><b>{esc(t["name"])}</b><div class="small muted">'
                     + " · ".join(f'<a href="#{e.id}">{fmt(e.title)}</a>' for e in es) + "</div></td></tr>")
    body += "</table>"
    return page("Essays", body, 0, "essays", hero_)


def practicals_page(past_by_rp, per_topic):
    hero_ = hero("Required practicals", "The twelve required practical activities. Written papers test them: at least 15% of the marks across the three papers "
                 "assess practical skills, and Paper 3 has a practical-techniques focus.")
    body = ""
    for n, slug, txt in REQUIRED_PRACTICALS:
        t = BY_SLUG[slug]
        its = past_by_rp.get(n, [])
        links = " · ".join(f'<a href="paper/{it["paper"]}-{it["series"]}.html#{it["id"]}">{series_name(it["series"])} P{it["paper"]} Q{it["q"]:02d}</a>' for it in its[:12])
        body += (f'<div class="card rp" style="margin:12px 0"><h3>Required practical {n}</h3><p>{esc(txt)}</p>'
                 f'<p class="small">Topic: <a href="topic/{slug}.html">{t["code"]} {esc(t["name"])}</a>'
                 + (f"<br>AQA questions on this practical: {links}" if links else "") + "</p></div>")
    return page("Required practicals", body, 0, "practicals", hero_)


def mock_page(mk):
    r = "../"
    p = mk["paper"]
    info = PAPERS[p]
    hero_ = hero(f'Paper {p} · Set {mk["n"]:02d}', f'{info["code"]} · {esc(info["long"])} · {info["marks"]} marks · {info["time"]}', [(r + "mocks.html", "Mock papers")])
    bar = (f'<div class="timer"><span class="clock" id="clock"></span><span><button class="btn sm" id="go">Start</button> '
           f'<button class="btn ghost sm" id="reset">Reset</button></span><span class="score" id="score"></span>'
           f'<span><a class="btn ghost sm" href="{r}pdf/mock/{mk["id"]}-QP.pdf">PDF</a> <a class="btn ghost sm" href="{r}pdf/mock/{mk["id"]}-MS.pdf">MS PDF</a></span></div>'
           '<p style="display:none"><button id="revealmcq"></button></p>')
    body = bar + '<p class="muted" style="text-align:center;margin-top:14px">Answer all questions. Open each mark scheme when you finish and enter your marks.</p>'
    n = 1
    for q in mk["questions"]:
        body += question_html(q, f"Question {n:02d}", r, n=n, exam=True)
        n += 1
    if mk["essays"]:
        opts = "".join(f'<div class="part"><div class="lab">{n:02d}.{j}</div><div><b>{"Either" if j == 1 else "or"}</b> {fmt(e.title)} <span class="mk">[25 marks]</span></div></div>'
                       for j, e in enumerate(mk["essays"], 1))
        bands = "".join(f"<tr><td>{b}</td><td><b>{nm}</b></td><td>{esc(d)}</td></tr>" for b, nm, d in ESSAY_BANDS)
        plans = "".join(f'<p><b>{n:02d}.{j}</b> ' + "; ".join(fmt(x) for x in e.points) + "</p>" for j, e in enumerate(mk["essays"], 1))
        body += (f'<article class="q" id="essay-{mk["id"]}" data-id="essay-{mk["id"]}" data-d="5"><div class="qh"><div><span class="num">Question {n:02d}</span> '
                 f'<span class="meta">25 marks · essay</span></div></div><div>Write an essay on <b>one</b> of the topics below.</div>{opts}'
                 f'<details class="ms"><summary>Mark scheme</summary><div style="padding:6px 14px"><table class="list bands">{bands}</table>'
                 f'<p class="small">Topics a strong answer could use:</p>{plans}</div></details>'
                 f'<div class="markin">Marks awarded <input type="number" min="0" max="25" data-q="essay"> / 25</div></article>')
    body += '<p class="sechead">END OF QUESTIONS</p>'
    return page(f'Paper {p} Set {mk["n"]:02d}', f'<div class="exam" data-id="{mk["id"]}" data-secs="{info["minutes"] * 60}" data-total="{info["marks"]}">{body}</div>',
                1, "mocks", hero_)


def spec_page(per_topic):
    hero_ = hero("Specification", 'AQA A-level Biology (7402), version 1.5. <a style="color:#fff" href="official/AQA-7402-SPEC.pdf" target="_blank">Open the full specification (PDF)</a>.')
    body = ('<div class="grid g3">' + "".join(
        f'<div class="card"><span class="ppill p{p}">Paper {p}</span><h3 style="margin-top:6px">{info["code"]}</h3><p>{esc(info["long"])}<br>{info["marks"]} marks · '
        f'{info["time"]} · {"35" if p < 3 else "30"}% of A-level<br><span class="small">{esc(info["layout"])}</span></p></div>' for p, info in PAPERS.items()) + "</div>")
    body += ('<p class="note" style="margin-top:14px">Assessment objectives across the A-level: AO1 knowledge and understanding 30–35%, AO2 applying knowledge 40–45%, '
             'AO3 analysing, interpreting and evaluating 25–30%. At least 10% of marks assess mathematical skills (Level 2 or above) and at least 15% assess practical skills.</p>')
    for sec in SECTIONS:
        rows = "".join(f'<tr><td><a href="topic/{t["slug"]}.html">{t["code"]}</a></td><td><b>{esc(t["name"])}</b><div class="small muted">{fmt(t["summary"])}</div></td>'
                       f'<td class="small">{per_topic[t["slug"]]["q"]} Q · {per_topic[t["slug"]]["m"]} checks · {per_topic[t["slug"]]["past"]} AQA</td></tr>'
                       for t in TOPICS if t["module"] == sec["n"])
        tag = "Skills" if sec["n"] == 0 else f'Topic {sec["n"]}'
        body += (f'<div class="modhead mod-{sec["n"]}"><span class="tag">{tag}</span><h2>{esc(sec["name"])}</h2><span class="pp">{ppills(sec["papers"])}</span></div>'
                 f'<table class="list">{rows}</table>')
    return page("Specification", body, 0, "spec", hero_)


def practice_page():
    hero_ = hero("Quick-fire practice", "One random question at a time from the whole bank – practice questions, quick checks and real AQA questions. "
                 "Questions you mark <i>Needs work</i> come up three times as often; secure ones rarely. Keys: N or space for the next question.")
    topts = "".join(f'<option value="{t["slug"]}">{t["code"]} {esc(t["name"])}</option>' for t in TOPICS)
    body = (f'<div class="filters"><select id="fpaper"><option value="">All papers</option><option value="1">Paper 1</option><option value="2">Paper 2</option><option value="3">Paper 3</option></select>'
            f'<select id="ftopic"><option value="">All topics</option>{topts}</select><select id="fsrc"><option value="">All sources</option><option value="q">Practice questions</option>'
            f'<option value="m">Quick checks</option><option value="past">Real AQA questions</option></select><select id="fdiff"><option value="">Any difficulty</option>'
            + "".join(f'<option value="{d}">{d} – {DL[d]}</option>' for d in range(1, 6)) +
            '</select><button class="btn sm" id="qfnext">Next question</button><span class="muted small" id="qfn"></span></div><div id="qf"></div>')
    return page("Quick-fire", body, 0, "practice", hero_, '<script src="data.js"></script>')


def search_page():
    hero_ = hero("Search", "Search every practice question, quick check and real AQA question by words in the question.")
    body = '<input type="search" id="srch" placeholder="e.g. Bohr effect, oxidative phosphorylation, Hardy-Weinberg, VNTR" style="width:100%;font-size:1.1rem"><div id="res" style="display:grid;gap:8px;margin-top:12px"></div>'
    return page("Search", body, 0, "search", hero_, '<script src="data.js"></script>')


def builder_page(per_topic):
    hero_ = hero("Build your own paper", "Pick any topics – a whole section such as 3.2 Cells, or single sub-topics from anywhere – choose how many marks, "
                 "and get a paper that adds up exactly. Section A uses real AQA questions; Section B uses questions written for this site. "
                 "Every paper has a link, so you can come back to the same one or share it.")
    secs = ""
    for sec in SECTIONS:
        ts = [t for t in TOPICS if t["module"] == sec["n"]]
        code = "Skills" if sec["n"] == 0 else f"3.{sec['n']}"
        rows = "".join(f'<label class="bt"><input type="checkbox" name="t" value="{t["slug"]}"><span class="code">{t["code"]}</span> {esc(t["name"])}'
                       f'<span class="muted small"> · {per_topic[t["slug"]]["past"]} AQA · {per_topic[t["slug"]]["q"]} ours</span></label>' for t in ts)
        secs += (f'<details class="bsec mod-{sec["n"]}"><summary><label onclick="event.stopPropagation()"><input type="checkbox" class="secall" data-sec="{sec["n"]}">'
                 f' <b>{code} {esc(sec["name"])}</b></label> <span class="muted small">({len(ts)} topics · {ppills(sec["papers"])})</span></summary>'
                 f'<div class="btopics" data-sec="{sec["n"]}">{rows}</div></details>')
    form = f"""<div class="card builder" id="bform">
<h3>1. Topics</h3><p class="small muted">Tick a section to take all of it, or open it to choose single topics. You can mix topics from different sections and papers.</p>
<div class="bsecs">{secs}</div>
<div class="small" id="bsel" style="margin-top:6px"></div>
<h3 style="margin-top:16px">2. Size and mix</h3>
<div class="brow"><label>Total marks <input type="number" id="btotal" min="5" max="250" value="70"></label>
<label>Split <select id="bsplit"><option value="0.5">Half real AQA, half generated</option><option value="0.67">Two thirds real AQA</option>
<option value="0.33">One third real AQA</option><option value="1">Real AQA questions only</option><option value="0">Generated questions only</option></select></label>
<span class="small muted" id="bsplitout"></span></div>
<div class="brow"><label>Difficulty from <select id="bdmin">{"".join(f'<option value="{d}">{d} – {DL[d]}</option>' for d in range(1, 6))}</select></label>
<label>to <select id="bdmax">{"".join(f'<option value="{d}"{" selected" if d == 5 else ""}>{d} – {DL[d]}</option>' for d in range(1, 6))}</select></label></div>
<div class="brow"><label><input type="checkbox" id="bstrict" checked> Real questions must be mostly on my topics (at least half their marks)</label></div>
<div class="brow"><label>Old-specification questions <select id="bold"><option value="1">Current papers first, old ones fill the gaps</option><option value="2">Mix old and current papers freely</option><option value="0">Leave old-specification questions out</option><option value="3">Old-specification questions only</option></select></label></div>
<div class="brow"><label><input type="checkbox" id="bsecure"> Leave out questions I have marked <i>Secure</i></label>
<label><input type="checkbox" id="bfresh"> Prefer questions I have not tried yet</label></div>
<div class="brow"><button class="btn" id="bgo">Build my paper</button><span class="small muted" id="bpool"></span></div>
</div>
<div id="bpaper"></div>"""
    return page("Build a paper", form, 0, "builder", hero_, '<script src="data.js"></script>')


def data_js(items):
    return "window.QDATA=" + json.dumps({"items": items}, ensure_ascii=False, separators=(",", ":")) + ";"


# ----------------------------------------------------------------------------- notes section
def notes_index_page(notes):
    """Top-level Notes section: every topic that has notes, grouped under the specification's own headings."""
    hero_ = hero("Revision notes", "Exam-focused notes for every topic in the specification: the content you need, how to word it for the marks, "
                 "key terms, worked examples and where marks are lost.", None, f'<span class="pill">{len(notes)} topics</span>')
    body, cur = "", None
    for t in TOPICS:
        n = notes.get(t["slug"])
        if not n:
            continue
        if t["section"] != cur:
            if cur is not None:
                body += "</div>"
            cur = t["section"]
            body += f'<h2 class="nsec">{esc(cur)}</h2><div class="notes-grid">'
        heads = [h for h, _ in n.sections]
        extra = len(n.examples) if hasattr(n, "examples") else 0
        meta = f'{len(heads)} sections' + (f' · {extra} worked example{"s" if extra != 1 else ""}' if extra else "") + (f' · {len(n.keys)} key terms' if n.keys else "")
        body += f'<a class="ncard" href="notes/{t["slug"]}.html"><b>{esc(t["code"])} {esc(t["name"])}</b><span>{meta}</span></a>'
    if cur is not None:
        body += "</div>"
    return page("Revision notes", body, 0, "notes", hero_)


def notes_topic_page(t, note):
    r = "../"
    hero_ = hero(f'{esc(t["code"])} {esc(t["name"])}', "Revision notes · " + esc(t["section"]), [(r + "index.html", "Topics"), (r + "notes.html", "Notes")])
    toc = '<div class="ntoc"><b>Contents:</b> ' + " ".join(f'<a href="#n{i}">{fmt(h)}</a>' for i, (h, _) in enumerate(note.sections, 1)) + "</div>"
    html_ = notes_html(note)
    i = [0]
    def anchor(m):
        i[0] += 1
        return f'<h3 id="n{i[0]}">' if i[0] <= len(note.sections) else m.group(0)
    html_ = re.sub(r"<h3>", anchor, html_)
    links = (f'<p class="small nlinks"><a href="{r}topic/{t["slug"]}.html">Practice questions on this topic</a> · '
             f'<a href="{r}practice.html?topic={t["slug"]}">Quick-fire this topic</a></p>')
    return page(f'Notes: {t["name"]}', links + toc + html_, 1, "notes", hero_)
