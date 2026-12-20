````text
# First-pass extraction brief (coverage-check studies)

You are the first coder for a PRISMA 2020 systematic review of fake news detection (MDPI Information, major revision). Your job: for each study assigned to you, read the text, confirm eligibility, extract every field, appraise D1-D6, and support values with verbatim quotes that a script verifies. Never invent a value: if the text does not give it, use "not reported" / "not identified" / "NR" / "Unclear" as below.

Read-only inputs (do not edit any of them):
- Texts: `<project>/mdpi/fulltext/<sid>.txt` (pdftotext of `<sid>.pdf`) or `<sid>_abstract.txt` (abstract only). For tables, `pdftotext -layout <pdf> -` helps.
- Metadata per study (title, year, venue, doi, openalex_id, route, n_authors, author list): `<scratch>/covstudies_fp/meta.json`.
- Extraction spec: `<project>/reextraction/EXTRACTION_SPEC.md` (split categories, field rules, canonical dataset names).
- Appraisal codebook: `<project>/appraisal/CODEBOOK.md`. Apply conventions (a)-(d) of its change log: (a) no training split (zero-shot / prompting / agents) -> D2 = Low; (b) random splits of Twitter15/16 -> D2 = Some concerns unless overlap shown; (c) retrieval limited to the dataset's own corpus = partial D4 control (Some concerns); (d) attack studies: appraise the domains that fit, Unclear elsewhere.
- Eligibility criteria: `<project>/coverage_check/screening/criteria.md`. Route a (main search, citation rule) = E1-E4. Route b (focused search, venue rule) = E1-E5.
- Worked examples (11 earlier studies, same task): rows in `<project>/new_studies/build_extraction.py` and quotes in `.../new_studies/quotes_src.py`. Read two or three rows (F018, F254, F326) first and copy their style and level of detail.

## Output

For each sid write `<scratch>/covstudies_fp/<sid>.py` containing three Python objects:

```python
ELIG = dict(eligible='yes', criterion='', reason='...')   # eligible: yes | flag | no; criterion: E1..E5 if flag/no
ROW = dict(id='C00001', first_author='Yang', year='2026', venue='Findings of EMNLP', ...)   # all fields below, all values strings
QUOTES = [('C00001', 'paradigm', 'verbatim quote', 'Sec 3.1'), ...]
```

Then run `python3 -I <scratch>/covstudies_fp/check_one.py <sid>` and fix until it prints `0 not found; 0 problems`. Do not write anywhere else.

## Fields of ROW (every one required; strings)

id (= sid); first_author (surname only); year; venue (short: EMNLP, Findings of EMNLP, ACL, Findings of ACL, NAACL, AAAI, WWW, ICLR, NeurIPS, IEEE Access, Mathematics, CEUR-WS (<workshop name if stated>)); paradigm; modality (text | text+image | text+video | text+propagation | text+user features | multimodal other | propagation (no text)); task (fake news | multimodal misinformation | claim verification | rumor | LLM-generated misinformation); language; datasets; split (one of the 9 split categories, exact spelling, see spec); metric; best_result; baseline_gap; cost_or_latency; q1_public_data, q2_beyond_accuracy, q3_split_described, q4_baselines, q5_code ("1"/"0": at least one public dataset; metrics beyond accuracy; split or evaluation protocol described; compared against published baselines; code or model released); source (fulltext | abstract); key_finding (one sentence, concrete, with the main number, as in the examples); doi (`https://doi.org/<doi from meta.json>`; for no DOI use the proceedings or OpenReview URL); openalex_id (from meta.json); n_authors; split_quote (verbatim, under 40 words, with location in parentheses, or "not reported"); time_aware (yes only for temporal/post-cutoff/live); multilingual_model (yes | no | n/a); dataset_version; shared_benchmark_results (spec format `benchmark|metric|value|split|n_classes` joined by " ;; ", only the listed shared benchmarks, empty string if none); hardest_condition; hardest_result; expl_type; expl_evaluated; expl_traceable; source_detail (fulltext | abstract); D1..D6 (Low | Some concerns | High | Unclear | Not applicable, the last only for D4 of non-LLM methods); appraisal_overall (codebook rule; the check script recomputes it).

Do not set eligible, exclusion_reason, search, revision_log, split_category (added later).

## Paradigm (review Section 2.6; labels exactly as given)

Order: multi-agent (several LLM agents on the same claim) > LLM agent (one LLM that plans, calls tools such as search, reads results and decides the next step, in a loop) > SLM (open-weight generative model <= ~14B used as the detector, prompted or fine-tuned) > LLM (an LLM makes the prediction: prompting, fine-tuning >14B or closed, RAG without agentic control) > transformer (fine-tuned BERT/RoBERTa-type encoder, also when the paper calls it a small language model) > deep learning (other neural) > traditional ML. Class by the proposed (headline) method. An LLM that only supplies rationales or features to another detector does not change the class. Several agents define the class even when a trained model makes the final prediction. Attack/audit studies: class by the model the study proposes. Benchmark/dataset studies that propose no method: class by the headline detector and say so in the paradigm quote/notes; if they also propose a method, class by it. Use "other" only if none fits.

## Headline and gap

best_result: the result the authors highlight in the abstract, else the best result of the proposed method on the first main dataset; value, metric, dataset, condition, table reference, e.g. `Acc 0.912, macro-F1 0.905 (Weibo21, Table 2)`. Add second datasets briefly. baseline_gap: gain over the strongest baseline the paper compares, with names and values, e.g. `+2.1 macro-F1 over DELL (0.884), Weibo21`; "NR" if there is no baseline comparison. Computed values must be labelled "(computed)".

## Abstract-only studies

Follow the existing convention: rate only what the abstract supports, other domains Unclear (overall usually Unclear), source = abstract, source_detail = abstract, expl_type = "not identified (abstract only)", expl_evaluated / expl_traceable = "not identified", split = "not identified" unless the abstract states the protocol, numbers "not identified (abstract gives no number)".

## Eligibility

State in ELIG whether the full text confirms E1-E4 (route a) or E1-E5 (route b). Use eligible = 'flag' when a criterion is borderline (give the criterion and the reason) and 'no' only when it clearly fails; add a supporting quote with field 'eligibility'. You recommend; nothing is dropped.

## Quotes

At least one verbatim quote for each of: paradigm, split_category, best_result, D1-D6 (except Unclear or Not applicable domains), eligibility; plus quotes for any other non-obvious values (datasets, hardest_result, expl_type, cost_or_latency, q5_code). Quotes must be copied exactly from the text (the checker ignores case, spacing, punctuation and line breaks, but not words, digits or order). Use " ... " to join two parts. Table rows can be quoted as pdftotext gives them. Keep quotes short (under ~40 words).

## Return

When all your studies pass the check, reply with: for each sid, one line `sid | eligible (criterion, reason) | paradigm | split | best_result (short) | D1-D6 | overall`, and anything you were unsure about (alternatives you considered). Under 350 words.
````
