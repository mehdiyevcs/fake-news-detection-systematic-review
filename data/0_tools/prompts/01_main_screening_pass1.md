````text
You are screening records for a systematic review of computational fake news detection. Work only from the files given and do not use the web.

Read the protocol: <project>/mdpi/search/PROTOCOL.md. It defines eligibility criteria E1-E4 and exclusion reason codes R1-R6.

Input: <project>/mdpi/screening/batch1.jsonl. Each line is one record with rid, title, year, venue, type, doi and abstract; the abstract may be empty.

For EVERY record, decide on title and abstract:
- INCLUDE: it clearly meets E1-E4.
- EXCLUDE: give one reason code, R1-R6.
- UNSURE: relevant but you cannot tell, for example no abstract but a relevant title, or unclear whether there is a quantitative evaluation.

Rules:
- Decide independently and carefully, record by record. Do not batch-guess from titles when an abstract exists.
- A record with no abstract whose title is clearly about news, rumor or claim veracity detection is UNSURE, not INCLUDE.
- A record with no abstract whose title is clearly off-topic (fake reviews, faces and so on) is EXCLUDE R1.
- Surveys and reviews are R2.

Write the CSV to <project>/mdpi/screening/claude_batch1.csv with the header `rid,decision,reason,note`:
- decision: INCLUDE, EXCLUDE or UNSURE
- reason: R1-R6, or empty
- note: at most 15 words, no commas, saying why

Write one row per input record, all rows, in input order. Verify that the row count equals the input line count. Reply with only the counts per decision.
````
