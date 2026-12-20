````text
# Task: independent eligibility check, extraction and risk-of-bias appraisal of 3 studies

You are the second, independent coder for a systematic review of fake news / misinformation detection methods. Work only from the files in this folder. Do not use the web. Do not guess: if the text does not say, write "not reported" (or "Unclear" for appraisal domains).

Files:
- CRITERIA.md: eligibility criteria E1-E5 and their clarifications.
- SPEC.md: extraction specification. Use its definitions for split_category and best_result.
- CODEBOOK.md: appraisal codebook (domains D1-D6, judgments Low / Some concerns / High / Unclear / Not applicable, and the overall rule).
- texts/: the study texts. Each of the three studies has its full text in two pdftotext versions: texts/<id>_reading_order.txt (easier to read) and texts/<id>_layout.txt (keeps table columns aligned). The M404 PDF is an excerpt of the APWeb 2013 proceedings: the study is the paper titled 'Detecting Event Rumors on Sina Weibo Automatically'; ignore the front matter.

## Studies and their route

Route a (main search, citation rule already checked): criteria E1-E4 apply. Route b (focused search, venue rule already checked): criteria E1-E5 apply (E5: the study uses an LLM agent, a multi-agent system or a small language model; small encoders count for E5 when the study calls them small language models).

| id | route | venue (as recorded) | year |
|---|---|---|---|
| M501 | a | LNCS (ISDDC) | 2017 |
| M049 | a | Security and Privacy | 2018 |
| M404 | a | APWeb (LNCS) | 2013 |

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
(one row per study, 1 row, standard CSV quoting). Do not modify any other file. When done, reply with a short summary table of id, eligible, paradigm, split_category, overall.
````
