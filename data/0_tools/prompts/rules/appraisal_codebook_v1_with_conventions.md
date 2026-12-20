# Validity appraisal codebook

*This copy omits internal project references that were not rules for the pass.*

Version 1, fixed on 12 Dec 2026 before any study is rated. Changes after rating starts are logged at the end with a date and reason.

**Purpose.** The five reporting items of Section 2.7 say whether a study *reports* its data, split, baselines and code. This appraisal asks whether the evaluation is likely to *give a valid estimate* of how well the method detects fake news or verifies claims. It rates the headline result that Table A1 reports for each study.

**No standard tool exists for this field.** The domains are adapted from the structure of PROBAST (signalling questions, a judgment per domain, an overall judgment) and from the ML-specific literature on data leakage and benchmark contamination.

## Judgments

Each domain gets one of four judgments, with a short supporting quote or page/section pointer from the study:

| Judgment | Meaning |
|---|---|
| Low | The study gives enough information, and the design avoids the problem |
| Some concerns | The problem is possible but limited, or partly addressed |
| High | The design makes the problem likely, or the study shows it |
| Unclear | The study does not report enough to judge |

"Not applicable" is allowed only where a domain says so (domain 4 for non-LLM methods).

**Source rule.** Rate from the full text. If only the abstract or short reading notes are available, rate what can be supported, mark the rest "Unclear", and set `needs_fulltext = yes`.

## Domains and signalling questions

### D1. Leakage between training and test data
- Is the split described (random, temporal, cross-dataset, event-level, benchmark-defined)?
- Could the same or near-duplicate items (retweets, reposts, the same article from two sources, the same claim with paraphrases) fall into both training and test?
- Were features, vocabularies, normalization or hyperparameters fit on data that includes the test set? Was the test set used for model selection or early stopping?
- **Low:** a held-out or benchmark-defined test set, no tuning on it, and deduplication or a design that rules out duplicates. **High:** a random split of items known to repeat (for example tweets of the same event, reposted articles) with no deduplication, or tuning on the test set. **Unclear:** split or tuning not reported.

### D2. Event or source overlap
- Do the same news events, topics, claims or publishers appear in both training and test?
- Could the model score well by learning the source, event or time period instead of veracity (for example datasets where all fake items come from a few sites)?
- Is there an event-level, source-level, temporal or cross-dataset evaluation?
- **Low:** event-, source- or time-disjoint test, or cross-dataset evaluation of the headline result. **Some concerns:** random split but the study reports a disjoint evaluation as a secondary result, or the dataset is known to be event-mixed but effects are discussed. **High:** random split on a dataset where labels are tied to sources or events (for example labels assigned by site reputation) with no disjoint test.

### D3. Label validity
- Where do the labels come from: professional fact-checkers, the dataset authors' annotation, crowd workers, the outlet's reputation (site-level labels), weak or distant supervision, or LLM-generated labels?
- Are the labels about veracity, or about something else (satire, clickbait, source type)?
- Is label quality checked (agreement, audit)?
- **Low:** item-level labels from fact-checkers or audited annotation, matching the task. **Some concerns:** established benchmark with known label limitations used as is. **High:** site-level or heuristic labels presented as item veracity, or LLM-generated labels without a check. **Unclear:** source of labels not stated.

### D4. Benchmark contamination (LLM-based methods only; otherwise "Not applicable")
- Applies when the method uses a pre-trained generative LLM (prompted, fine-tuned, retrieval-augmented, agent or multi-agent).
- Could the test items or their fact-check articles have been in the model's pretraining data (benchmark published before the model's cutoff, public fact-check sites)?
- For retrieval and agents: could retrieval return the fact-check article that contains the answer? Is such leakage filtered (for example by date or by blocking fact-check domains)?
- Did the study test or control for contamination (post-cutoff data, contamination-free subset, perturbation test)?
- **Low:** test data after the model's cutoff, or an explicit control, and retrieval leakage blocked where relevant. **Some concerns:** old public benchmark but the study discusses the risk or reports a partial control. **High:** old public benchmark, no control, and (for retrieval) no blocking of fact-check sources. **Unclear:** model or data dates not given.

### D5. Fairness of the baseline comparison
- Were baselines run by the authors under the same split, data and preprocessing, or were their numbers copied from other papers with different settings?
- Were baselines tuned with comparable effort? Are strong and recent baselines included (for example a fine-tuned encoder such as BERT or RoBERTa for text tasks)?
- For LLM methods: do baselines use the same backbone model and similar cost?
- **Low:** baselines re-run under the same conditions, including a strong recent one. **Some concerns:** some numbers copied, or only weak or old baselines. **High:** copied numbers under different settings presented as a direct comparison, or no baseline at all for a claimed improvement. **Not a judgment on the method itself.**

### D6. Selective reporting of the headline result
- Is the headline result the best of several runs, seeds, prompts, configurations or datasets, without variance or a pre-stated main setting?
- Are results reported on all datasets and metrics the study introduced, or only on the favorable ones?
- Are variance, confidence intervals or significance tests reported?
- **Low:** results on all stated datasets and metrics, with variance or repeated runs. **Some concerns:** single run without variance, otherwise complete. **High:** evidence of picking the best configuration on the test set, or results missing for stated datasets or metrics. **Unclear:** not enough detail.

## Overall judgment

- **Low:** Low in all applicable domains.
- **High:** High in at least one of D1, D2 or D4 (the domains that bias the estimate directly), or High in two or more domains.
- **Some concerns:** every other pattern.
- An overall judgment where three or more domains are Unclear is reported as **Unclear**.

## Process

1. A first rater fills `appraisal_draft.csv` (one row per study) with a judgment and a supporting quote for every domain. Draft ratings prepared with LLM assistance are marked `drafted_by = tool` and are not final.
2. The first author checks every draft judgment against the full text and sets `author_judgment` (confirm or change).
3. A second assessor independently rates a random sample of at least 20 studies (stratified by paradigm) without seeing the first ratings; agreement is reported per domain (weighted kappa or percent agreement).
4. Disagreements are resolved by discussion; the resolution is logged.
5. Results: a summary figure (share of studies per judgment per domain, by paradigm), a study-level supplementary table, and use in the synthesis (Tables 3 and 5, Section 3.12).

## Change log

- 2026-12-12: version 1.
- 2026-12-12 conventions: (a) Methods with no training split (zero-shot or prompting) get D2 = Low. (b) Random splits of Twitter15/16 get D2 = Some concerns unless the paper shows overlap. (c) Retrieval limited to the dataset's own corpus counts as a partial D4 control (Some concerns). (d) Attack studies (headline = attack success rate or detector degradation) are appraised on the domains that fit and marked Unclear elsewhere.
