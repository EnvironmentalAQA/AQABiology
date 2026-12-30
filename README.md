# AQA A-level Biology (7402) revision site

Built by `python build.py` into `site/`.

## Old-specification papers

Questions from the AQA Biology 2410 (BIOL1, BIOL2, BIOL4, BIOL5) papers that still test the current specification sit beside the current ones:
on the topic pages, in an "Older specification papers" section of past.html with one page per paper in `site/old/`,
and in the paper builder (its old-specification select: current papers first, old ones fill gaps, by default).
The old PDFs are linked at their source, not copied.

```
python tools/fetch_legacy.py              # download the old papers + mark schemes listed in bank/legacy_spec.py (official-papers/legacy/)
python tools/legacy.py                    # split them into questions -> data/legacy_raw.json
python tools/legacy.py --crops --pdfdata  # question / mark-scheme crops + print data
python build.py                           # gen/legacy.py matches each question to the current topics
python tools/context.py                   # after build.py: re-cut the questions in data/context.json so each shows its own scenario / insert page
```

`bank/legacy_spec.py` holds the sources, OFFSPEC patterns (content no longer on the specification, always left out)
and keyword tweaks; a question is kept only when most of its marks match a current topic. Papers whose marks do not
add up, or whose mark scheme cannot be matched, are skipped.

## A* deep dives

`deep/*.py` holds the A* deep dives: step-by-step breakdowns, SVG diagrams, step-through animations, full-marks model answers
and self-tests (the block types are listed at the top of `tools/deepdive.py`; `deep/_svg.py` has the drawing helpers).
`python tools/deepdive.py` injects them into the built notes and topic pages and adds `site/deep.css` and `site/deep.js`;
`build.py` runs it at the end, and running it again replaces what it added.
