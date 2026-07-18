#!/usr/bin/env python3
"""
generate_readme.py — regenerate README.md, by-year.md and by-venue.md from
data/corpus.json. Self-contained: depends on nothing outside awesome-sd/.

Usage:  python3 tools/generate_readme.py
"""
import json, os, re
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
DATA = os.path.join(REPO, "data", "corpus.json")

SURVEY_TITLE = "Learning From Oneself: Self-Distillation for Large Language and Vision-Language Models"
SURVEY_AUTHOR = "Ahmed Heakl (MBZUAI)"

# ordered (key, display) categories for the core section and TOC
CATS = [
    ("reasoning", "Reasoning, Math & Code"),
    ("agents", "Agents, Tools & Interaction"),
    ("vlm", "Vision-Language & Multimodal"),
    ("safety", "Safety, Alignment & Unlearning"),
    ("multilingual", "Multilingual"),
    ("diffusion", "Diffusion & Generative Models"),
    ("efficiency", "Efficiency & Compression"),
    ("adaptation", "Adaptation & Continual Learning"),
    ("general", "General Language Modeling"),
    ("other", "Other"),
]
CAT_DISPLAY = dict(CATS)
CAT_ANCHOR = {k: v.lower().replace(" & ", "--").replace(", ", "-").replace(" ", "-") for k, v in CATS}


def primary_category(domain):
    d = (domain or "").split("|")[0].strip().lower()
    if d.startswith("reasoning") or d.startswith("code or formal") or d.startswith("reasoning or general"):
        return "reasoning"
    if d.startswith("agent"):
        return "agents"
    if d.startswith("vision") or d.startswith("multimodal"):
        return "vlm"
    if d.startswith("safety") or d.startswith("alignment"):
        return "safety"
    if d.startswith("multilingual"):
        return "multilingual"
    if d.startswith("diffusion"):
        return "diffusion"
    if d.startswith("efficiency"):
        return "efficiency"
    if d.startswith("adaptation"):
        return "adaptation"
    if d.startswith("general language"):
        return "general"
    return "other"


def signal_chip(obj):
    o = (obj or "").lower()
    if "reinforcement" in o and ("distill" in o or "dense" in o):
        return "RL+distill"
    if "reinforcement" in o or "reward-shaped" in o:
        return "RL"
    if "preference" in o or "ranking" in o:
        return "preference"
    if "representation" in o or "feature" in o:
        return "representation"
    if "logit" in o or "distribution matching" in o or "token" in o:
        return "logit-KL"
    if "trajectory" in o or "consistency" in o:
        return "trajectory"
    if "self-training" in o or "sft" in o or "sequence imitation" in o or "behavior matching" in o:
        return "self-training"
    if "memory" in o:
        return "memory"
    return "self-distill"


def teacher_chip(teacher):
    t = (teacher or "").lower()
    if "privileged" in t or "hindsight" in t or "feedback" in t:
        return "privileged-context"
    if "ema" in t or "momentum" in t:
        return "EMA-teacher"
    if "checkpoint" in t or "historical" in t or "frozen" in t or "earlier" in t:
        return "frozen/earlier"
    if "self-play" in t or "iterative" in t:
        return "self-play"
    if "revision" in t:
        return "self-revision"
    if any(x in t for x in ("modality", "resolution", "subnetwork", "latent", "altered view", "cross-depth", "alternate-view", "internal")):
        return "internal-view"
    if any(x in t for x in ("generation", "judgment", "reward", "generated")):
        return "self-generated"
    return "self-copy"


def strip_tag_tail(s):
    s = (s or "").strip()
    m = re.search(r"(?<=\.)\s+([a-z][^.]*)$", s)
    if m:
        frag = m.group(1)
        if "," in frag or len(frag.split()) <= 8:
            s = s[: m.start()].rstrip()
    return s


def structured_phrase(rec):
    t = re.sub(r"\s+described by the paper", "", rec.get("teacher_identity", "")).strip()
    t = t.split("|")[0].strip() or "a same-lineage teacher"
    o = (rec.get("objective", "") or "").split("|")[0].strip().lower() or "a self-distillation objective"
    return f"Self-teaching with {t}, via {o}"


BOILERPLATE = (
    "satisfying the project self-teaching rule",
    "Verified same-model",
    "teaching loop on an LLM or VLM",
    "The paper directly updates an LLM or VLM",
)


def _is_boiler(s):
    return any(b in s for b in BOILERPLATE)


def clean_desc(rec):
    r = (rec.get("rationale") or "").strip()
    if r and not _is_boiler(r):
        base = r
    else:
        notes = rec.get("notes") or []
        note = notes[0].strip() if notes else ""
        base = note if (note and not _is_boiler(note)) else structured_phrase(rec)
    base = strip_tag_tail(base).strip()
    if base and base[-1] not in ".!?":
        base += "."
    return (base[0].upper() + base[1:]) if base else ""


def authors_short(a):
    a = (a or "").strip()
    if not a:
        return ""
    first = a.split(",")[0].strip()
    return f"{first} et al." if "," in a else first


def venue_label(rec):
    v = rec.get("venue") or ""
    vy = rec.get("venue_year") or ""
    if v and vy:
        return f"{v} {vy}"
    if v:
        return v
    return f"arXiv {rec.get('year','')}".strip()


def fmt_links(rec):
    L = rec.get("links", {})
    parts = []
    if L.get("arxiv"):
        parts.append(f"[abs]({L['arxiv']})")
    if L.get("pdf"):
        parts.append(f"[pdf]({L['pdf']})")
    if L.get("openreview"):
        parts.append(f"[OpenReview]({L['openreview']})")
    if L.get("venue"):
        parts.append(f"[{rec.get('venue') or 'venue'}]({L['venue']})")
    elif L.get("page"):
        parts.append(f"[page]({L['page']})")
    if L.get("doi"):
        parts.append(f"[doi]({L['doi']})")
    for c in L.get("code", []) or []:
        parts.append(f"[code]({c})")
    return " · ".join(parts)


def entry(rec, show_chips=True):
    star = "⭐ " if rec.get("featured") else ""
    title = rec["title"].replace("|", "\\|").strip()
    desc = clean_desc(rec)
    chips = ""
    if show_chips:
        chips = f" `{teacher_chip(rec['teacher_identity'])}` `{signal_chip(rec['objective'])}`"
    meta = " · ".join(x for x in [authors_short(rec.get("authors")), venue_label(rec), fmt_links(rec)] if x)
    return f"- **{star}{title}** — {desc}{chips}<br>\n  <sub>{meta}</sub>"


def header(n_core, n_total):
    badge = "https://img.shields.io/badge"
    return f"""# Awesome Self-Distillation for LLMs &amp; VLMs [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

[![License: CC0-1.0](https://img.shields.io/badge/License-CC0%201.0-lightgrey.svg)](LICENSE)
![Papers]({badge}/papers-{n_total}-blue.svg)
![Core methods]({badge}/core%20self--distillation-{n_core}-brightgreen.svg)
![Last update]({badge}/updated-2026--07-informational.svg)

> A curated, continuously updated list of **self-distillation** methods for **large language models (LLMs)** and **vision-language models (VLMs)**, where the teacher signal is produced by the **same model lineage** as the learner. Covers 2023 through 2026: the live policy, a stopped-gradient copy, an EMA copy, an earlier checkpoint, a separately-prompted role of the same base model, or the same model under privileged context.

This list is the companion resource to the survey **[{SURVEY_TITLE}](../main.pdf)** by {SURVEY_AUTHOR}. Every entry is drawn from the survey's verified corpus: each paper has an arXiv id, DOI, or proceedings page that was opened and confirmed to exist. Papers marked ⭐ are the survey's *seed / foundational methods*; most other core entries are also discussed or grouped in the survey.

**What counts as self-distillation here.** A model teaches itself: the teacher may be the same live model, a frozen or EMA copy, an earlier checkpoint, a separately-prompted role of the same base model, or the same model conditioned on *privileged information* (the answer, a verifier signal, a target box, a retrieved memory). We include RL-based, SFT-based, preference-based, representation-level, and inference-time variants. We exclude ordinary two-model distillation unless it is needed as context.
"""


def legend():
    return """## How to read this list

Each entry shows a one-line contribution followed by two tags and its links:

- **Teacher tag** — where the teaching signal comes from: `privileged-context` · `EMA-teacher` · `frozen/earlier` · `self-play` · `self-revision` · `internal-view` · `self-generated` · `self-copy`.
- **Signal tag** — what is matched/optimized: `RL+distill` · `RL` · `logit-KL` · `representation` · `preference` · `trajectory` · `self-training` · `memory` · `self-distill`.
- ⭐ marks a **seed / foundational method** highlighted in the companion survey.

Papers are grouped by **primary application domain** and sorted newest first. Alternate views: **[by year](by-year.md)** · **[by venue](by-venue.md)**.

### ⭐ Start here — the foundational on-policy self-distillation line

If you are new to the area, read these four first (all in the survey's Section 6):

| Method | Idea in one line | Links |
|---|---|---|
| **OPSD** | Conditions the same model on a *verified solution* and matches its full next-token distribution on the student's own rollouts. | [abs](https://arxiv.org/abs/2601.18734) · [code](https://github.com/siyan-zhao/OPSD) |
| **SDPO** | Turns textual environment feedback (or a successful peer attempt) into dense token credit through a feedback-conditioned self-teacher. | [abs](https://arxiv.org/abs/2601.20802) |
| **RLSD** | Uses verifier reward for the *update direction* and privileged teacher disagreement only for *token magnitude*. | [abs](https://arxiv.org/abs/2604.03128) |
| **SD-Zero** | Trains a revision role from binary outcomes, then distills that role back into the first response. | [abs](https://arxiv.org/abs/2604.12002) |
"""


def build():
    data = json.load(open(DATA))
    core = [r for r in data if r["status"] == "core"]
    related = [r for r in data if r["status"] == "related"]
    context = [r for r in data if r["status"] in ("context", "boundary")]

    by_cat = defaultdict(list)
    for r in core:
        by_cat[primary_category(r["domain"])].append(r)

    out = [header(len(core), len(data)), legend()]

    # ---- Table of contents ----
    toc = ["## Contents\n"]
    toc.append("- [Surveys & Analyses](#surveys--analyses)")
    toc.append("- **Core methods by domain**")
    for k, disp in CATS:
        if by_cat.get(k):
            toc.append(f"  - [{disp}](#{CAT_ANCHOR[k]}) ({len(by_cat[k])})")
    toc.append("- [Background & Adjacent Work](#background--adjacent-work)")
    toc.append("- [Statistics](#statistics)")
    toc.append("- [Contributing](#contributing)")
    toc.append("- [Citation](#citation)")
    toc.append("- [License](#license)")
    out.append("\n".join(toc) + "\n")

    # ---- Surveys & analyses ----
    out.append("## Surveys & Analyses\n")
    out.append(
        "Related surveys and analysis papers to read alongside this list. The companion "
        f"survey (**[{SURVEY_TITLE}](../main.pdf)**) positions itself against these.\n"
    )
    for r in sorted(related, key=lambda x: x.get("date", ""), reverse=True):
        out.append(entry(r, show_chips=False))
    out.append("")

    # ---- Core by domain ----
    out.append("## Core methods by domain\n")
    for k, disp in CATS:
        recs = by_cat.get(k)
        if not recs:
            continue
        # featured (seed) papers first, then newest-first
        recs = sorted(recs, key=lambda x: x.get("date", ""), reverse=True)
        recs = sorted(recs, key=lambda x: not x.get("featured"))
        out.append(f"### {disp}\n")
        out.append(f"<sub>{len(recs)} papers</sub>\n")
        for r in recs:
            out.append(entry(r))
        out.append("")

    # ---- Background & adjacent ----
    out.append("## Background & Adjacent Work\n")
    out.append(
        "Foundational and adjacent papers included for context: classic pre-2023 "
        "self-distillation, external-teacher on-policy distillation, self-correction "
        "benchmarks, and self-play. These are **not** counted in the core self-distillation "
        "set but are cited as background in the survey.\n"
    )
    for r in sorted(context, key=lambda x: x.get("date", ""), reverse=True):
        tag = r["status"]
        out.append(entry(r).replace("<br>\n", f" `{tag}`<br>\n", 1))
    out.append("")

    # ---- Statistics ----
    out.append("## Statistics\n")
    yc = Counter(r["year"] for r in core)
    out.append("**Core papers by year**\n")
    out.append("| Year | Papers |\n|---|---|")
    for y in sorted(yc):
        out.append(f"| {y} | {yc[y]} |")
    out.append("")
    out.append("**Core papers by domain**\n")
    out.append("| Domain | Papers |\n|---|---|")
    for k, disp in CATS:
        if by_cat.get(k):
            out.append(f"| {disp} | {len(by_cat[k])} |")
    out.append("")
    vc = Counter(r["venue"] for r in core if r.get("venue"))
    out.append("**Core papers by peer-reviewed venue** (arXiv-only preprints not shown)\n")
    out.append("| Venue | Papers |\n|---|---|")
    for v, c in vc.most_common():
        out.append(f"| {v} | {c} |")
    out.append("")

    # ---- Footer ----
    footer = (
        "## Contributing\n\n"
        "Contributions are welcome. Please read [CONTRIBUTING.md](CONTRIBUTING.md). In short: a "
        "paper qualifies only if the teacher shares the learner's model lineage (same live model, "
        "frozen/EMA copy, earlier checkpoint, same-base prompted role, or the same model under "
        "privileged context), it targets an LLM or VLM, and it has a verifiable arXiv id / DOI / "
        "proceedings page. Add the record to `data/corpus.json` and run "
        "`python3 tools/generate_readme.py` to regenerate this file.\n\n"
        "## Citation\n\n"
        "If this list is useful, please cite the companion survey:\n\n"
        "```bibtex\n"
        "@article{heakl2026selfdistillation,\n"
        "  title   = {" + SURVEY_TITLE + "},\n"
        "  author  = {Heakl, Ahmed},\n"
        "  journal = {Survey Manuscript in Preparation},\n"
        "  year    = {2026}\n"
        "}\n"
        "```\n\n"
        "## License\n\n"
        "[![CC0](https://licensebuttons.net/p/zero/1.0/88x31.png)](LICENSE)\n\n"
        "To the extent possible under law, the curators have waived all copyright and related or "
        "neighboring rights to this curated list (the metadata and its organization). Released "
        "under [CC0 1.0](LICENSE). The underlying papers remain under their respective authors' "
        "and publishers' rights.\n"
    )
    out.append(footer)

    readme = "\n".join(out)
    open(os.path.join(REPO, "README.md"), "w").write(readme)

    # ---- by-year.md ----
    yv = ["# Self-Distillation Papers by Year\n", "[← back to README](README.md)\n"]
    for y in sorted({r["year"] for r in core}, reverse=True):
        recs = [r for r in core if r["year"] == y]
        yv.append(f"## {y} ({len(recs)})\n")
        for r in recs:
            yv.append(entry(r))
        yv.append("")
    open(os.path.join(REPO, "by-year.md"), "w").write("\n".join(yv))

    # ---- by-venue.md ----
    bv = ["# Self-Distillation Papers by Venue\n", "[← back to README](README.md)\n"]
    venues = Counter(r["venue"] for r in core if r.get("venue"))
    for v, _ in venues.most_common():
        recs = sorted([r for r in core if r.get("venue") == v], key=lambda x: x.get("date", ""), reverse=True)
        bv.append(f"## {v} ({len(recs)})\n")
        for r in recs:
            bv.append(entry(r))
        bv.append("")
    preprints = [r for r in core if not r.get("venue")]
    bv.append(f"## arXiv preprints ({len(preprints)})\n")
    for r in preprints:
        bv.append(entry(r))
    open(os.path.join(REPO, "by-venue.md"), "w").write("\n".join(bv))

    print(f"README.md: {len(core)} core + {len(related)} surveys + {len(context)} background = {len(data)} entries")
    print("by category:", {CAT_DISPLAY[k]: len(by_cat[k]) for k, _ in CATS if by_cat.get(k)})


if __name__ == "__main__":
    build()
