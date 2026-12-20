````text
You are doing full-text eligibility checks and data extraction for a systematic review of computational fake news detection. Work from local files only and do not use the web.

Read these first:
- <project>/mdpi/search/PROTOCOL.md
- <project>/mdpi/search/EXTRACTION.md (the exact output columns and rules)

Input: <project>/mdpi/screening/extract_batch1.jsonl. Each line has id, title, year, venue, doi, abstract, and fulltext. The fulltext field is a path relative to <project>/mdpi/, or empty.

For each study:
- If fulltext is set, read the relevant parts of that .txt: abstract, method, experiments and results tables. Take numbers from the paper's own results. Set source=fulltext.
- Otherwise use the abstract and title, and set source=abstract.
- Never invent a number. If a value is not stated, write NR.
- best_result must quote the paper's own number and name the dataset.
- Add a final column `eligible` (YES/NO) and `exclusion_reason` per EXTRACTION.md section 1.

Write <project>/mdpi/screening/extract_out1.csv:
- columns: the EXTRACTION.md table columns in order, then eligible, exclusion_reason
- use a proper CSV writer (Python csv module) so commas are quoted
- one row per input study, in input order

Verify the row count. Reply with only: rows written, number eligible, and the ids judged not eligible with reasons.
````
