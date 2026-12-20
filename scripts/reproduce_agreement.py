"""Recompute the agreement values of the paper from the files in this repository.

Usage (Python 3, standard library only), from the repository folder:

    python scripts/reproduce_agreement.py

Each value is printed next to the value reported in the paper (Sections 2.4,
2.6, 2.7 and 2.8), with MATCH or MISMATCH.
"""
import csv
from collections import Counter
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"
DOMAINS = ["D1", "D2", "D3", "D4", "D5", "D6"]
results = []


def read(path):
    with open(DATA / path, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def by_id(path):
    return {r["id"]: r for r in read(path)}


def kappa(a, b):
    """Unweighted Cohen's kappa."""
    n = len(a)
    po = sum(x == y for x, y in zip(a, b)) / n
    ca, cb = Counter(a), Counter(b)
    pe = sum(ca[k] * cb[k] for k in set(a) | set(b)) / n / n
    return (po - pe) / (1 - pe)


# Weighted kappa of the appraisal: Low, Some concerns and High are ordinal
# (weights 0, 0.5, 1); any pair with Unclear or Not applicable that differs
# counts as full disagreement.
JUDGMENTS = ["Low", "Some concerns", "High", "Unclear", "Not applicable"]
ORD = {"Low": 0, "Some concerns": 1, "High": 2}


def weight(a, b):
    if a == b:
        return 0.0
    if a in ORD and b in ORD:
        return abs(ORD[a] - ORD[b]) / 2
    return 1.0


def weighted_kappa(p1, p2):
    n = len(p1)
    cats = [c for c in JUDGMENTS if c in p1 or c in p2]
    obs = sum(weight(a, b) for a, b in zip(p1, p2)) / n
    m1 = {c: p1.count(c) / n for c in cats}
    m2 = {c: p2.count(c) / n for c in cats}
    exp = sum(m1[a] * m2[b] * weight(a, b) for a in cats for b in cats)
    return 1 - obs / exp


def check(label, computed, reported):
    results.append(computed == reported)
    print(f"  {label:<48} {computed:<9} reported {reported:<9} {'MATCH' if computed == reported else 'MISMATCH'}")


def agree_and_kappa(label, a, b, rep_agree, rep_kappa, percent=False):
    n, k = len(a), sum(x == y for x, y in zip(a, b))
    if rep_agree:
        check(label + " agreement", f"{k}/{n}", rep_agree)
    if percent:
        check(label + " agreement (%)", f"{100 * k / n:.0f}%", percent)
    check(label + " kappa", f"{kappa(a, b):.2f}", rep_kappa)


# ---------- 1. Screening ----------
print("Screening (title and abstract)")
word = lambda d: d.split()[0] if d.strip() else ""

rows = [r for r in read("2_screening/main_search_screening.csv") if r["screening_1"].strip() and r["screening_2"].strip()]
agree_and_kappa("Main search, version v3", [word(r["screening_1"]) for r in rows],
                [word(r["screening_2"]) for r in rows], "99/105", "0.90")

rows = [r for r in read("1_search/main_search_records.csv") if r["screening_1"].strip() and r["screening_2"].strip()]
agree_and_kappa("Main search, all versions", [word(r["screening_1"]) for r in rows],
                [word(r["screening_2"]) for r in rows], "488/507", "0.94")

# Focused search: a record counts as forwarded by the first pass if that pass included it
# or excluded it only by the venue rule; the second pass forwards INCLUDE and UNSURE.
rows = [r for r in read("2_screening/focused_search_screening.csv") if r["second_pass_decision"].strip()]
agree_and_kappa("Focused search",
                [r["first_pass_decision"] == "included" or r["first_pass_reason"] == "venue below rank rule" for r in rows],
                [r["second_pass_decision"] in ("INCLUDE", "UNSURE") for r in rows], "287/334", "0.64")

# Coverage check: forward (include or unsure) or exclude.
rows = read("2_screening/coverage_check_screening.csv")
agree_and_kappa("Coverage check, forward or exclude", [r["pass1_decision"] != "exclude" for r in rows],
                [r["pass2_decision"] != "exclude" for r in rows], "132/144", "0.82")

# ---------- 2. Coding of the removed records (Section 2.8) ----------
print("\nCoding of the 244 records removed by the raised thresholds")
c1 = [r for r in read("3_sensitivity/removed_records_coded.csv") if r["in_removed_set"] == "yes"]
c2 = {r["record_id"]: r for r in read("3_sensitivity/second_coding.csv")}
agree_and_kappa("Paradigm", [r["paradigm_coder1"] for r in c1],
                [c2[r["record_id"]]["paradigm_coder2"] for r in c1], None, "0.85", percent="89%")
agree_and_kappa("Task", [r["task_coder1"] for r in c1],
                [c2[r["record_id"]]["task_coder2"] for r in c1], None, "0.97", percent="98%")

# ---------- 3. Extraction ----------
print("\nExtraction, 85 studies of the original set")
CATS = {
    "split_category": ["temporal", "post-cutoff", "live", "event-disjoint", "predefined benchmark split",
                       "training-free benchmark evaluation", "random", "generated or audit data", "not identified"],
    "time_aware": ["yes", "no"],
    "hardest_condition": ["cross-domain", "cross-dataset", "temporal", "post-cutoff", "adversarial", "fine-grained",
                          "cross-lingual", "low-resource", "none reported", "not identified"],
    "expl_type": ["none", "features", "attention", "evidence-highlight", "generated-rationale", "evidence-trail",
                  "not identified"],
}


def categories(field, value):
    """Map a coded value to its category or categories (by prefix)."""
    v = (value or "").strip().lower()
    if field == "expl_evaluated":
        if v.startswith("not identified"):
            return ["not identified"]
        if v.startswith("not evaluated"):
            return ["not evaluated"]
        found = [c for c in ["human study", "automatic metric", "case study only"] if c in v]
        found.sort(key=v.index)
        return found or ["?" + v]
    for c in sorted(CATS[field], key=len, reverse=True):
        if v.startswith(c):
            return [c]
    return ["?" + v]


def pair(field, x, y):
    """A pair agrees if the two values share a category; it then takes the shared one."""
    fa, fb = categories(field, x), categories(field, y)
    shared = [c for c in fa if c in fb]
    return (shared[0], shared[0]) if shared else (fa[0], fb[0])


p1 = by_id("4_extraction/passes/original_pass1.csv")
p2 = by_id("4_extraction/passes/original_pass2.csv")
ftu1 = by_id("4_extraction/passes/fulltext_update_pass1.csv")
ftu2 = by_id("4_extraction/passes/fulltext_update_pass2.csv")
ids = list(p1)
# The full-text update replaced both passes of M501, M049 and M404 for the split
# and the headline result. The other fields keep the original passes, because the
# new second pass did not code them.
reported = {"split_category": ("87%", "0.82"), "time_aware": ("100%", "1.00"),
            "hardest_condition": ("80%", "0.69"), "expl_type": ("62%", "0.50"), "expl_evaluated": ("76%", "0.62")}
for field, (rep_pct, rep_k) in reported.items():
    a, b = [], []
    for i in ids:
        if field == "split_category" and i in ftu1:
            x, y = ftu1[i][field], ftu2[i][field]
        else:
            x, y = p1[i][field], p2[i][field]
        u, v = pair(field, x, y)
        a.append(u); b.append(v)
    k = sum(x == y for x, y in zip(a, b))
    check(f"{field} agreement (%)", f"{100 * k / len(a):.0f}%", rep_pct)
    check(f"{field} kappa", f"{kappa(a, b):.2f}", rep_k)

match = {}
for r in read("4_extraction/passes/headline_match.csv"):
    match[(r["passes"], r["id"])] = r["headline_match"] == "yes"
n = sum(match[("fulltext_update", i)] if ("fulltext_update", i) in match else match[("original", i)] for i in ids)
check("Headline value and dataset matched", f"{n}/{len(ids)}", "71/85")

print("\nExtraction, studies added in the extension")
PMAP = {"several LLM agents": "multi-agent", "one LLM agent": "LLM agent", "SLM as detector": "SLM",
        "LLM prediction": "LLM", "fine-tuned transformer encoder": "transformer",
        "other neural": "deep learning", "traditional ML": "traditional ML", "not reported": "NR"}
a1 = by_id("4_extraction/passes/added_pass1.csv")
a2 = by_id("4_extraction/passes/added_pass2.csv")
# The full-text update replaced both passes of F215 and C02951.
for i in ftu1:
    if i in a1:
        a1[i] = dict(a1[i], **{k: ftu1[i][k] for k in ("paradigm", "split_category", "best_result")})
        a2[i] = dict(a2[i], **{k: ftu2[i][k] for k in ("paradigm", "split_category", "best_result")})
for group, n_rep, rep in [("second screening", 11, ("9", "10", "10")), ("coverage check", 23, ("22", "20", "21"))]:
    g = [i for i in a1 if a1[i]["added_by"] == group]
    par = sum(PMAP.get(a1[i]["paradigm"], a1[i]["paradigm"]) == PMAP.get(a2[i]["paradigm"], a2[i]["paradigm"]) for i in g)
    spl = sum(a1[i]["split_category"].strip() == a2[i]["split_category"].strip() for i in g)
    hl = sum(match[("fulltext_update", i)] if ("fulltext_update", i) in match else match[("added", i)] for i in g)
    check(f"{group}: paradigm agreed", f"{par}/{len(g)}", f"{rep[0]}/{n_rep}")
    check(f"{group}: split agreed", f"{spl}/{len(g)}", f"{rep[1]}/{n_rep}")
    check(f"{group}: headline result agreed", f"{hl}/{len(g)}", f"{rep[2]}/{n_rep}")

# ---------- 4. Validity appraisal ----------
print("\nValidity appraisal, 85 studies of the original set (weighted kappa)")
r1 = by_id("5_appraisal/passes/original_rater1.csv")
r2 = by_id("5_appraisal/passes/original_rater2.csv")
f1 = by_id("5_appraisal/passes/fulltext_update_rater1.csv")
f2 = by_id("5_appraisal/passes/fulltext_update_rater2.csv")
# The full-text update replaced both ratings of M501, M049 and M404.
for i in ("M501", "M049", "M404"):
    r1[i], r2[i] = f1[i], f2[i]
reported = {"D1": "0.54", "D2": "0.47", "D3": "0.57", "D4": "0.84", "D5": "0.62", "D6": "0.52", "overall": "0.54"}
for d, rep in reported.items():
    a = [r1[i][d] for i in sorted(r1)]
    b = [r2[i][d] for i in sorted(r1)]
    check(f"{d} weighted kappa", f"{weighted_kappa(a, b):.2f}", rep)

print("\nValidity appraisal, 34 studies added in the extension")
b1 = by_id("5_appraisal/passes/added_rater1.csv")
b2 = by_id("5_appraisal/passes/added_rater2.csv")
for i in ("F215", "C02951"):
    b1[i], b2[i] = f1[i], f2[i]
n = sum(b1[i][d] == b2[i][d] for i in b1 for d in DOMAINS)
check("Domain judgments agreed before reconciliation", f"{n}/{6 * len(b1)}", "132/204")

print(f"\n{sum(results)} of {len(results)} values match the paper.")
