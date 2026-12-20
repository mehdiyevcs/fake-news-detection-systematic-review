````text
You are the second, independent data extractor for a systematic review of fake news detection studies. Work only from the files in this directory.

Read EXTRACTION_SPEC.md first. It defines the categories. Use its rules exactly, in particular the ordered list of split categories (apply in order; take the split of the headline result) and the definitions of best_result (headline result: the one the authors highlight in the abstract, otherwise the best result of the proposed method on the first main dataset), hardest_condition, expl_type and expl_evaluated. Ignore the parts of the spec about writing batch files, the `changes` column, searching the web, and comparing with old rows: you do not have old rows and must not look for any.

Text of each study: texts/<id>.txt. Some are full papers, some are reading notes or excerpts, some are only an abstract or a title. text_sources.csv says which. Do not use the internet. Do not use any knowledge of the paper beyond the text given.

Studies for this run (id | first author | year | title):
M001 | Qazvinian | 2011 | Rumor has it: Identifying Misinformation in Microblogs
M409 | Rubin | 2016 | Fake News or Truth? Using Satirical Cues to Detect Potentially Misleading News
M417 | Wu | 2015 | False rumors detection on Sina Weibo by propagation structures
M049 | Ahmed | 2018 | Detecting opinion spams and fake news using text classification
M450 | Shu | 2019 | dEFEND: Explainable Fake News Detection
M457 | Bian | 2020 | Rumor Detection on Social Media with Bi-Directional Graph Convolutional Networks
M105 | Ahmad | 2020 | Fake News Detection Using Machine Learning Ensemble Methods
M487 | Zhou | 2020 | $$\mathsf {SAFE}$$: Similarity-Aware Multi-modal Fake News Detection
M504 | Lu | 2020 | GCAN: Graph-aware Co-Attention Networks for Explainable Fake News Detection on Social Media
M307 | Roumeliotis | 2025 | Fake News Detection and Classification: A Comparative Study of Convolutional Neural Networks, Large Language Models, and Natural Language Processing Models
M356 | Raza | 2025 | Fake news detection: comparative evaluation of BERT-like models and large language models with generative AI-annotated data
F021 | Lin | 2025 | FACT-AUDIT: An Adaptive Multi-Agent Framework for Dynamic Fact-Checking Evaluation of Large Language Models
F076 | Han | 2025 | Debate-to-Detect: Reformulating Misinformation Detection as a Real-World Debate with Large Language Models
F105 | Chen | 2026 | MAR: Metacognitive Agentic Reasoning for Multimodal Fake News Detection
F157 | Kuo | 2026 | Misinformation Detection via LLM-Based Expert Discussion Network
F216 | Elmitwalli | 2025 | Development and validation of a multi-agent AI pipeline for automated credibility assessment of tobacco misinformation: a proof-of-concept study
F270 | Xu | 2026 | GAVEL: Evidence-Contract Debate with Mechanized Scrutiny for Provenance-Grounded Fact-Checking

For every study above, append exactly one JSON object per line to out/run1.jsonl with these keys:
- "id"
- "split_category": one of temporal | post-cutoff | live | event-disjoint | predefined benchmark split | training-free benchmark evaluation | random | generated or audit data | not identified
- "split_quote": verbatim quote from the text (under 40 words) supporting split_category, or "not reported"
- "time_aware": "yes" if split_category is temporal, post-cutoff or live, else "no"
- "best_value": the headline number as written in the text (e.g. "0.912" or "91.2%"), or "not reported"
- "best_metric": e.g. accuracy, macro-F1, F1, AUC
- "best_dataset": dataset of the headline result, using the canonical dataset names in the spec where they apply
- "best_quote": verbatim quote (under 40 words) supporting best_value, or "not reported"
- "hardest_condition": one of cross-domain | cross-dataset | temporal | post-cutoff | adversarial | fine-grained | cross-lingual | low-resource | none reported
- "expl_type": one of none | features | attention | evidence-highlight | generated-rationale | evidence-trail | not identified
- "expl_evaluated": one of not evaluated | human study | automatic metric | case study only | not identified. Use "not evaluated" when expl_type is none. If both a human study and an automatic metric are reported, write "human study; automatic metric".
- "note": short note on any uncertainty (optional, may be "")

Rules: one line per study, valid JSON, no trailing commas, no extra text in the file. Quotes must be copied from the text file, not paraphrased. Do not create or edit any other file. When done, check that out/run1.jsonl has one line for each listed id.
````
