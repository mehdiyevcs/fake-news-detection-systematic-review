````text
# Task: independent extraction and risk-of-bias appraisal of 11 studies

You are the second, independent coder for a systematic review of fake news / misinformation detection methods. Work only from the files in this folder. Do not use the web. Do not guess: if the text does not say, write "not reported" (or "Unclear" for appraisal domains).

Files:
- SPEC.md: extraction specification. Use its definitions for paradigm and split_category.
- CODEBOOK.md: appraisal codebook (domains D1-D6, judgments Low / Some concerns / High / Unclear / Not applicable, and the overall rule).
- texts/: the study texts. For F018, F170, F175, F254, F268, F289, F326 there are two pdftotext versions of the same full text (`*_reading_order.txt` is easier to read; `*_layout.txt` keeps table columns aligned). F090_fulltext.txt is the full text. F069, F112, F215 are abstract only (no full text available).

Paradigm classes and the order rule (from the review's methods): several LLM agents > one LLM agent > SLM as detector > LLM prediction > fine-tuned transformer encoder > other neural > traditional ML. A study is classed by the method it proposes (its headline method). An LLM that only supplies rationales or features does not change the class. Several agents define the class even when a trained model makes the final prediction. Attack or audit studies are classed by the model the study proposes. SLM = open-weight generative model with at most 14B parameters used as the detector (fine-tuned or prompted); BERT/RoBERTa-type encoders are "transformer". "LLM agent" = one LLM that plans and calls tools (for example search) in a loop. Benchmark studies that propose no method: class by the best-performing detector reported as the headline, and say so.

Split categories (pick the first that applies, in this order): temporal, post-cutoff, live, event-disjoint, predefined benchmark split, training-free benchmark evaluation, random, generated or audit data, not identified.

For each study (F018, F069, F090, F112, F170, F175, F215, F254, F268, F289, F326) give:
- paradigm
- split_category
- best_result: the headline number(s) with metric, dataset and condition, as reported
- D1, D2, D3, D4, D5, D6 with a one-sentence reason each and a short verbatim quote where one exists
- overall (apply the codebook rule mechanically to your D1-D6)

Write your answer to the file CODEX_RESULT.csv in this folder with the columns:
id,paradigm,paradigm_reason,split_category,split_reason,best_result,D1,D1_reason,D2,D2_reason,D3,D3_reason,D4,D4_reason,D5,D5_reason,D6,D6_reason,overall
(one row per study, standard CSV quoting). Do not modify any other file. When done, reply with a short summary table of id, paradigm, split_category, overall.
````
