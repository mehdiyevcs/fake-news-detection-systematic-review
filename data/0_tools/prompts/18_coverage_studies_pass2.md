````text
# Task: independent eligibility check, extraction and risk-of-bias appraisal of 22 studies

You are the second, independent coder for a systematic review of fake news / misinformation detection methods. Work only from the files in this folder. Do not use the web. Do not guess: if the text does not say, write "not reported" (or "Unclear" for appraisal domains).

Files:
- CRITERIA.md: eligibility criteria E1-E5 and their clarifications.
- SPEC.md: extraction specification. Use its definitions for split_category and best_result.
- CODEBOOK.md: appraisal codebook (domains D1-D6, judgments Low / Some concerns / High / Unclear / Not applicable, and the overall rule).
- texts/: the study texts. For every study except C00294 and C02951 there are two pdftotext versions of the same full text (`*_reading_order.txt` is easier to read; `*_layout.txt` keeps table columns aligned). C00294 and C02951 are abstract only (no full text available).

## Studies and their route

Route a (main search, citation rule already checked): criteria E1-E4 apply. Route b (focused search, venue rule already checked): criteria E1-E5 apply (E5: the study uses an LLM agent, a multi-agent system or a small language model; small encoders count for E5 when the study calls them small language models).

| id | route | venue (as recorded) | year |
|---|---|---|---|
| C00001 | b | Findings of EMNLP | 2026 |
| C00002 | b | ACL (long) | 2026 |
| C00003 | b | Findings of ACL | 2026 |
| C00004 | b | Findings of ACL | 2026 |
| C00005 | b | EMNLP (main) | 2026 |
| C00014 | a | NAACL-HLT (long) | 2024 |
| C00023 | a | Findings of EMNLP | 2023 |
| C00060 | b | EMNLP (main) | 2026 |
| C00282 | b | AAAI | 2026 |
| C00289 | a | AAAI | 2025 |
| C00294 | a | WWW (The Web Conference) | 2025 |
| C00297 | a | ICLR | 2025 |
| C00316 | a | WWW (The Web Conference) | 2024 |
| C00881 | a | NeurIPS (Datasets and Benchmarks) | 2023 |
| C00942 | a | CEUR Workshop Proceedings | 2017 |
| C01211 | b | AAAI | 2026 |
| C01510 | b | IEEE Access | 2026 |
| C01612 | b | Mathematics (MDPI) | 2026 |
| C01622 | b | WWW (The Web Conference) | 2026 |
| C02073 | b | ICLR | 2026 |
| C02951 | b | IEEE Access | 2025 |
| C03028 | a | AAAI | 2025 |

## Paradigm classes and the order rule (from the review's methods)

several LLM agents > one LLM agent > SLM as detector > LLM prediction > fine-tuned transformer encoder > other neural > traditional ML. A study is classed by the method it proposes (its headline method). An LLM that only supplies rationales or features to another detector does not change the class. Several agents define the class even when a trained model makes the final prediction. Attack or audit studies are classed by the model the study proposes. SLM = open-weight generative model with at most 14B parameters used as the detector (fine-tuned or prompted); BERT/RoBERTa-type encoders are "transformer" even if the study calls them small language models. "LLM agent" = one LLM that plans, calls tools (for example search) and decides the next step in a loop. "Several LLM agents" = several LLM agents work on the same claim (for example debate, or role-specific agents). Benchmark or dataset studies that propose no method: class by the best-performing detector reported as the headline, and say so. If a study proposes several methods, class the headline one.

## Split categories (pick the first that applies, in this order)

temporal, post-cutoff, live, event-disjoint, predefined benchmark split, training-free benchmark evaluation, random, generated or audit data, not identified. Take the split of the headline result (see SPEC.md for definitions).

## For each study give

- eligible: yes or no; if no, the first criterion that fails (E1..E5) and why; if yes but borderline, say which criterion is borderline and why
- paradigm, with a reason
- split_category, with a reason
- best_result: the headline number(s) with metric, dataset and condition, as reported (SPEC.md rule)
- D1, D2, D3, D4, D5, D6 with a one-sentence reason each and a short verbatim quote where one exists
- overall (apply the codebook rule mechanically to your D1-D6)

Write your answer to the file CODEX_RESULT.csv in this folder with the columns:
id,eligible,eligibility_reason,paradigm,paradigm_reason,split_category,split_reason,best_result,D1,D1_reason,D2,D2_reason,D3,D3_reason,D4,D4_reason,D5,D5_reason,D6,D6_reason,overall
(one row per study, 22 rows, standard CSV quoting). Do not modify any other file. When done, reply with a short summary table of id, eligible, paradigm, split_category, overall.
````
