````text
You are the second reviewer checking a data-extraction table for a systematic review of fake news detection. Do not use the web.
Files: extraction_all.csv (one row per study, produced by the first reviewer), extract_items.json (title, abstract and fulltext path per id), fulltext/<id>.txt (full texts where available), PROTOCOL.md and EXTRACTION.md (rules).
For EVERY row, check against the study's full text (if present) or abstract:
 - eligible / exclusion_reason (E1-E4 in PROTOCOL.md; robustness/attack studies that measure detector performance count as eligible; claims from QA benchmarks or Wikipedia hoaxes do not)
 - paradigm (paradigm rule in PROTOCOL.md), modality, task, datasets, metric, best_result (must match the paper's own number and dataset), split, q1-q5.
Write check.csv with header id,field,first_value,correct_value,evidence (one row per disagreement; evidence = short quote or table reference, no commas or quote properly). If a row is fully correct write nothing for it.
Finally write summary.txt with: number of rows checked, number of rows with at least one disagreement, and counts of disagreements per field.
Do not modify any other file.
````
