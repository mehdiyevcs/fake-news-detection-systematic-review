# Full-text eligibility and data extraction

For each study, read the full text if `fulltext/<id>.txt` exists. Otherwise use the abstract plus the publisher metadata, and set `source` = abstract. Never guess a number: if a value is not stated in what you read, write NR (not reported).

## 1. Eligibility (E1-E4 in PROTOCOL.md)

- `eligible`: YES or NO. If NO, give `exclusion_reason`, one of:
  - no quantitative evaluation of a detector
  - not a news or claim veracity task
  - not peer-reviewed
  - survey or review
  - duplicate
  - not English
- A dataset paper qualifies if it reports baseline detection results.

## 2. Data items (one row per study)

| field | content |
|---|---|
| id | given id |
| first_author | surname of first author |
| year | publication year |
| venue | short venue name |
| paradigm | traditional ML, deep learning, transformer, LLM, LLM agent, multi-agent, SLM, other (see the paradigm rule in PROTOCOL.md) |
| modality | text, text+image, text+video, text+propagation, multimodal other |
| task | fake news, rumor, claim verification, multimodal misinformation, LLM-generated misinformation |
| language | e.g. en, zh, ar, multi |
| datasets | main datasets, max 3, `;`-separated, e.g. LIAR; PolitiFact; GossipCop |
| split | random, temporal, cross-dataset, predefined benchmark split, NR |
| metric | main metric used for the headline result: accuracy, macro-F1, F1, AUC ... |
| best_result | best result of the PROPOSED method on its main dataset, as reported, with the dataset name, e.g. "Acc 0.892 (PolitiFact)" |
| baseline_gap | gain over the strongest reported baseline, if stated, e.g. "+2.1 F1 over BERT"; else NR |
| cost_or_latency | any reported inference time, number of LLM calls, or cost; else NR |
| q1_public_data | 1 if evaluated on at least one public dataset, else 0 |
| q2_beyond_accuracy | 1 if it reports F1, AUC, precision/recall or macro scores, not only accuracy, else 0 |
| q3_split_described | 1 if the train/test split or protocol is described, else 0 |
| q4_baselines | 1 if it compares against at least one published baseline, else 0 |
| q5_code | 1 if code or a model is released (link stated), else 0 |
| source | fulltext or abstract |
| key_finding | one sentence, at most 25 words, of what the study shows, in plain words |

Write the CSV with exactly these columns, in this order. Quote fields that contain commas.
