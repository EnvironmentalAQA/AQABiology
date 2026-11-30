"""Assemble mock papers to the 7402 structure.

Paper 1 (91 marks, topics 1-4): structured questions totalling exactly 91, 8-11 questions, every
topic section 1-4 represented, no main topic twice, 10-20 marks of extended response (AQA: 15).
Paper 2 (91 marks, topics 5-8): 76 marks of structured questions + one 15-mark comprehension (last).
Paper 3 (78 marks, any topic): 38 marks of structured questions, one 15-mark critical analysis of
experimental data, and a choice of two essay titles (25 marks).
Reuse across sets is spread evenly (least-used first) and every set is reproducible."""
import random
from collections import Counter
from bank.topics import BY_SLUG, PAPERS

SPEC = {1: dict(target=91, k=(8, 12), ext=(10, 25), sections=(1, 2, 3, 4)),
        2: dict(target=76, k=(7, 10), ext=(0, 18), sections=(5, 6, 7, 8)),
        3: dict(target=38, k=(3, 5), ext=(0, 12), sections=())}


def q_sections(q):
    return {BY_SLUG[t]["module"] for t in [q.topic] + list(q.also)}


def eligible(q, paper):
    if q.kind:
        return (paper == 2 and q.kind == "comp") or (paper == 3 and q.kind == "data")
    allowed = set(PAPERS[paper]["sections"])
    return q_sections(q) <= allowed


def pick_structured(paper, rng, questions, used, tries=4000):
    sp = SPEC[paper]
    pool = [q for q in questions if not q.kind and eligible(q, paper)]
    target, (kmin, kmax), (emin, emax) = sp["target"], sp["k"], sp["ext"]
    best = None
    for attempt in range(tries):
        k = rng.randint(kmin, kmax)
        cands = pool[:]
        rng.shuffle(cands)
        cands.sort(key=lambda q: used[q.id] + rng.random() * 1.2)
        chosen, topics, marks, ext = [], set(), 0, 0
        for q in cands:
            if len(chosen) == k - 1:
                break
            if q.topic in topics or marks + q.marks > target - 4 or ext + q.ext_marks > emax:
                continue
            chosen.append(q)
            topics.add(q.topic)
            marks += q.marks
            ext += q.ext_marks
        if len(chosen) != k - 1:
            continue
        need = target - marks
        for last in (q for q in cands if q not in chosen and q.marks == need and q.topic not in topics):
            sel = chosen + [last]
            e = ext + last.ext_marks
            if not emin <= e <= emax:
                continue
            secs = set().union(*(q_sections(q) for q in sel))
            if not all(s in secs for s in sp["sections"]):
                continue
            if paper == 3 and len(secs - {0}) < 3:
                continue
            score = sum(used[q.id] for q in sel)
            if best is None or score < best[0]:
                best = (score, sel)
            break
        if best and best[0] == 0:
            break
    if not best:
        return []
    sel = best[1]
    sel.sort(key=lambda q: (BY_SLUG[q.topic]["order"], q.id))
    if paper == 1:      # AQA tends to finish Paper 1 with the longest written answers
        last = max(sel, key=lambda q: (q.ext_marks, q.marks))
        if last.ext_marks:
            sel.remove(last)
            sel.append(last)
    return sel


def assemble(paper, n, questions, essays, used, seed=0):
    rng = random.Random(1000 * paper + n + seed)
    qs = pick_structured(paper, rng, questions, used)
    extra, pair = [], []
    if paper == 2:
        comps = [q for q in questions if q.kind == "comp"]
        rng.shuffle(comps)
        comps.sort(key=lambda q: used[q.id])
        extra = comps[:1]
    if paper == 3:
        datas = [q for q in questions if q.kind == "data"]
        rng.shuffle(datas)
        datas.sort(key=lambda q: used[q.id])
        extra = datas[:1]
        es = [e for e in essays if e.source == "practice"]
        rng.shuffle(es)
        es.sort(key=lambda e: used[e.id])
        pair = es[:2]
    allq = qs + extra
    for x in allq + pair:
        used[x.id] += 1
    marks = sum(q.marks for q in allq) + (25 if pair else 0)
    tot = sum(q.marks for q in allq) or 1
    d = round(sum(q.d * q.marks for q in allq) / tot)
    topics = sorted({t for q in allq for t in [q.topic] + q.also}, key=lambda t: BY_SLUG[t]["order"])
    return {"id": f"P{paper}-{n:02d}", "paper": paper, "n": n, "questions": allq, "essays": pair, "marks": marks,
            "d": max(1, min(5, d)), "topics": topics, "ok": bool(qs) and (paper == 1 or bool(extra)) and (paper != 3 or len(pair) == 2)}
