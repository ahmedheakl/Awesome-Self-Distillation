#!/usr/bin/env python3
"""
build_data.py — one-time data preparation.

Reads the survey's verified corpus (../../manifests/canonical_corpus.json) and the
survey bibliography, and writes a SELF-CONTAINED data/corpus.json holding only the
fields the awesome list needs, plus a normalized `links` block and an `in_survey`
flag (True when the paper is cited in the companion survey manuscript).

After this runs once, tools/generate_readme.py depends only on data/corpus.json and
can regenerate the list without any access to the survey internals.

This script is the ONLY component that reads outside awesome-sd/. It writes nothing
outside awesome-sd/.
"""
import json, re, os, glob

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)              # awesome-sd/
SURVEY = os.path.dirname(REPO)            # sd-survey/
CORPUS = os.path.join(SURVEY, "manifests", "canonical_corpus.json")

INCLUDE_STATUS = {"core", "related", "context", "boundary"}


def norm_title(t):
    return re.sub(r"[^a-z0-9]+", " ", (t or "").lower()).strip()


def load_cited():
    """Return (set of cited arxiv ids, set of normalized cited titles).

    A paper counts as cited only when its bib key actually appears in a \\cite{}
    somewhere in sections/*.tex. Bib files may hold staged-but-uncited entries, so
    entry presence alone is not enough.
    """
    # 1. keys actually cited in the prose
    cited_keys = set()
    for f in glob.glob(os.path.join(SURVEY, "sections", "*.tex")):
        text = open(f, encoding="utf-8", errors="ignore").read()
        for m in re.finditer(r"\\cite[pt]?\{([^}]*)\}", text):
            for k in m.group(1).split(","):
                k = k.strip()
                if k:
                    cited_keys.add(k)
    # 2. map every bib entry key -> (arxiv, title)
    arxiv, titles = set(), set()
    bibs = [os.path.join(SURVEY, "references.bib")] + glob.glob(
        os.path.join(SURVEY, "sections", "*.bib")
    )
    for bf in bibs:
        if not os.path.exists(bf):
            continue
        text = open(bf, encoding="utf-8", errors="ignore").read()
        for m in re.finditer(r"@\w+\{\s*([^,\s]+)\s*,(.*?)(?=@\w+\{|\Z)", text, re.S):
            key, body = m.group(1).strip(), m.group(2)
            if key not in cited_keys:
                continue
            for a in re.findall(r"arXiv:(\d{4}\.\d{4,5})", body):
                arxiv.add(a)
            tm = re.search(r"title\s*=\s*\{(.+?)\}\s*,?\s*\n", body, re.S)
            if tm:
                titles.add(norm_title(re.sub(r"[{}\\]", "", tm.group(1))))
    return arxiv, titles


def pick(urls, *needles):
    for u in urls:
        if any(n in u for n in needles):
            return u
    return None


def build_links(p):
    urls = list(p.get("verified_urls") or [])
    if p.get("official_venue_url"):
        urls.append(p["official_venue_url"])
    if p.get("primary_url"):
        urls.append(p["primary_url"])
    ax = p.get("arxiv_id") or ""
    links = {}
    if ax:
        links["arxiv"] = f"https://arxiv.org/abs/{ax}"
        links["pdf"] = f"https://arxiv.org/pdf/{ax}"
    else:
        ar = pick(urls, "arxiv.org")
        if ar:
            links["arxiv"] = ar
    op = pick(urls, "openreview.net")
    if op:
        links["openreview"] = op
    venue = pick(
        urls,
        "aclanthology.org",
        "iclr.cc",
        "neurips.cc",
        "mlr.press",
        "icml.cc",
        "thecvf.com",
        "eccv.ecva.net",
    )
    if venue:
        links["venue"] = venue
    if p.get("doi"):
        links["doi"] = f"https://doi.org/{p['doi']}"
    # a primary landing page fallback for non-arxiv records
    if "arxiv" not in links and not links.get("venue") and p.get("primary_url"):
        links["page"] = p["primary_url"]
    code = []
    for c in p.get("code_or_project_links") or []:
        for u in re.split(r"\s+", (c or "").strip()):
            if u.startswith("http") and u not in code:
                code.append(u)
    if code:
        links["code"] = code
    return links


def load_seed_ids():
    """The 35 seed / foundational-method arXiv ids from the survey master table (CODEX.md)."""
    codex = os.path.join(SURVEY, "CODEX.md")
    if not os.path.exists(codex):
        return set()
    txt = open(codex, encoding="utf-8", errors="ignore").read()
    try:
        sec = txt.split("## Master paper table")[1].split("## Writing and evidence ledger")[0]
    except IndexError:
        return set()
    return set(re.findall(r"\[(\d{4}\.\d{4,5})\]", sec))


def main():
    corpus = json.load(open(CORPUS))
    cited_ax, cited_titles = load_cited()
    seed_ids = load_seed_ids()
    out = []
    for p in corpus:
        if p.get("status") not in INCLUDE_STATUS:
            continue
        ax = p.get("arxiv_id") or ""
        in_survey = bool(ax and ax in cited_ax) or (
            norm_title(p.get("title")) in cited_titles
        )
        out.append(
            {
                "id": p.get("id"),
                "arxiv_id": ax,
                "doi": p.get("doi") or "",
                "title": (p.get("title") or "").strip(),
                "authors": (p.get("authors") or "").strip(),
                "year": p.get("year"),
                "date": p.get("date") or "",
                "venue": p.get("venue") or "",
                "venue_year": p.get("venue_year") or "",
                "status": p.get("status"),
                "teacher_identity": p.get("teacher_identity") or "",
                "objective": p.get("objective") or "",
                "domain": p.get("domain") or "",
                "rationale": (p.get("rationale") or "").strip(),
                "notes": p.get("notes") or [],
                "links": build_links(p),
                "in_survey": in_survey,
                "featured": bool(ax and ax in seed_ids),
            }
        )
    # stable sort: newest first, then title
    out.sort(key=lambda r: (r.get("date") or f"{r.get('year','0')}-00-00", r["title"]), reverse=True)
    os.makedirs(os.path.join(REPO, "data"), exist_ok=True)
    dst = os.path.join(REPO, "data", "corpus.json")
    json.dump(out, open(dst, "w"), indent=1, ensure_ascii=False)
    n_survey = sum(1 for r in out if r["in_survey"])
    from collections import Counter
    print(f"wrote {dst}: {len(out)} records")
    print("  status:", dict(Counter(r["status"] for r in out)))
    print("  in_survey (cited by companion survey):", n_survey)


if __name__ == "__main__":
    main()
