# Screening protocol (main search, run 2026-11-15)

Search: OpenAlex API `/works`, title field, query and filters in `main_search_raw.json`.
Types: journal and conference papers (OpenAlex type `article`). Language: English. Years 2010-2026.
Influential-study rule (citation count at run date): >=30 for 2010-2016, >=100 for 2017-2022, >=50 for 2023-2024, >=15 for 2025-2026.

## Eligibility criteria (a record is INCLUDED only if all hold)

- E1 Peer-reviewed journal article or refereed conference paper (not a preprint, thesis, book, editorial, or report).
- E2 Written in English.
- E3 Original empirical study with a quantitative evaluation of an automated detection method. New methods, new benchmark datasets with baseline experiments, and systematic experimental comparisons all qualify. Surveys, reviews, bibliometric studies, position papers and tool demos without quantitative evaluation do not.
- E4 The task is the detection of fake news, misinformation, disinformation or rumors in news or social media content, or automated fact-checking (claim verification) of such content. Text-only and multimodal (text + image/video/propagation) approaches qualify.

## Out of scope (exclude, reason code in brackets)

- [R1 off-topic] fake reviews or opinion spam, fake accounts, bots or Sybils, deepfake faces or forged images without a news-veracity task, fake products or currency, malingering or psychology, spam or phishing, hate speech, clickbait-only, and anything not about news or claim veracity.
- [R2 no-empirical] survey, review, taxonomy, bibliometric analysis, position paper, or a system or tool description with no quantitative evaluation.
- [R3 human-or-spread] studies of human susceptibility, diffusion or spread analysis, or the effects of fact-checking on people, with no automated detector evaluated.
- [R4 not-peer-reviewed] preprint, thesis or similar.
- [R5 not-retrievable] no abstract and no full text could be obtained.
- [R6 other task] stance detection without veracity, check-worthiness only, or a sub-task with no veracity label.

## Decisions

- Title/abstract stage: INCLUDE (go to full text), EXCLUDE with a reason code, or UNSURE (go to full text).
- Full-text stage: confirm E1-E4 and extract the data items.

## Data items (extraction)

study_id, authors, year, venue, paradigm (traditional ML / deep learning / transformer / LLM / LLM agent or multi-agent / SLM / other), modality (text / multimodal / propagation), task (fake news / rumor / claim verification / multimodal), language(s), dataset(s), split (random / temporal / cross-dataset / not reported), main metric, best reported result of the proposed method on its main dataset, and notes.

## Paradigm rule

Classify by the main model of the proposed method:
- traditional ML: hand-crafted features + SVM/LR/RF/NB/boosting
- deep learning: CNN/RNN/LSTM/GNN/attention without a pre-trained transformer
- transformer: a fine-tuned pre-trained encoder or encoder-decoder (BERT, RoBERTa, XLNet, T5 ...)
- LLM: a generative LLM used by prompting, fine-tuning or RAG
- LLM agent / multi-agent: an LLM that plans and calls tools, or several LLM agents
- SLM: a small open generative model (<=14B) as the main detector

Multimodal models are classified by their text backbone, and the modality is recorded separately.
