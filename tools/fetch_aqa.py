"""Download every public AQA A-level Biology (7402) question paper, mark scheme,
examiners' report, the specimen papers, the Paper 3 essay guidance and the specification
from aqa.org.uk into official-papers/.

AQA's assessment-resources page embeds a JSON list of its files (originalFilename + CDN url);
we read that list, keep the standard-format 7402 documents (not the modified/enlarged papers)
and save them under clean names:

    AQA-7402-{1|2|3}-{QP|MS|ER}-{JUN17..|NOV20|SPEC}.pdf
    AQA-7402-SPEC.pdf, AQA-7402-ESSAY-GUIDE.pdf, AQA-7402-ESSAY-GUIDE-APPX3.pdf

Usage: python tools/fetch_aqa.py    (re-runnable: skips files already present)
"""
import os, re, json, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAGE = "https://www.aqa.org.uk/subjects/biology/a-level/biology-7402/assessment-resources"
SPEC = "https://filestore.aqa.org.uk/resources/biology/specifications/AQA-7401-7402-SP-2015.PDF"
OUT = os.path.join(ROOT, "official-papers")
UA = {"User-Agent": "Mozilla/5.0"}


def get(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=180).read()


def clean_name(orig):
    o = orig.upper()
    if "MQP" in o:                      # modified (large-print) papers
        return None
    if o.startswith("AQA-7402-NG-P3 ESSAY"):
        return "AQA-7402-ESSAY-GUIDE-APPX3.pdf" if "APPENDIX" in o else "AQA-7402-ESSAY-GUIDE.pdf"
    m = re.match(r"AQA-7402([123])-(SQP|SMS)(?:-CR)?\.PDF$", o)
    if m:
        return f"AQA-7402-{m.group(1)}-{'QP' if m.group(2) == 'SQP' else 'MS'}-SPEC.pdf"
    m = re.match(r"AQA-7402([123])-(QP|MS|W-MS|WRE)-((?:JUN|NOV)\d\d)(?:-CR)?(?:-\d)?\.PDF$", o)
    if m:
        kind = {"QP": "QP", "MS": "MS", "W-MS": "MS", "WRE": "ER"}[m.group(2)]
        return f"AQA-7402-{m.group(1)}-{kind}-{m.group(3)}.pdf"
    return None


def main():
    os.makedirs(OUT, exist_ok=True)
    html = get(PAGE).decode("utf-8", "replace").replace('\\"', '"')
    rows = {}
    for m in re.finditer(r'"originalFilename":"([^"]+)".{0,600}?"url":"(https://cdn\.sanity\.io/files/[^"]+)"', html):
        name = clean_name(m.group(1))
        if name and name not in rows:
            rows[name] = {"name": name, "orig": m.group(1), "url": m.group(2)}
    rows["AQA-7402-SPEC.pdf"] = {"name": "AQA-7402-SPEC.pdf", "orig": "AQA-7401-7402-SP-2015.PDF", "url": SPEC}
    for r in sorted(rows.values(), key=lambda r: r["name"]):
        path = os.path.join(OUT, r["name"])
        if os.path.exists(path) and os.path.getsize(path) > 10000:
            continue
        data = get(r["url"])
        if not data.startswith(b"%PDF"):
            print("  ! not a PDF:", r["orig"], r["url"])
            continue
        with open(path, "wb") as f:
            f.write(data)
        print(f"  {r['name']:36s} {len(data) // 1024:6d} KB  <- {r['orig']}")
    with open(os.path.join(OUT, "manifest.json"), "w") as f:
        json.dump(sorted(rows.values(), key=lambda r: r["name"]), f, indent=1)
    print(len(rows), "documents")


if __name__ == "__main__":
    main()
