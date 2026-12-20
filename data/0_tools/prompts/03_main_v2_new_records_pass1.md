````text
You are screening records for a systematic review of computational fake news detection. Work only from the files given and do not use the web.

Read the protocol: <project>/mdpi/search/PROTOCOL.md. It defines eligibility criteria E1-E4 and exclusion reason codes R1-R6.

Input: <project>/mdpi/screening/batch_new1.jsonl. Each line is one record with rid, title, year, venue, type, doi and abstract; the abstract may be empty. Conference papers are eligible peer-reviewed records.

For EVERY record, decide on title and abstract:
- INCLUDE: it clearly meets E1-E4.
- EXCLUDE: give one reason code, R1-R6.
- UNSURE: relevant but you cannot tell, for example no abstract but a relevant title.

Rules:
- Decide record by record, carefully.
- A record with no abstract whose title is clearly about news, rumor or claim veracity detection is UNSURE.
- A record with no abstract whose title is clearly off-topic is EXCLUDE R1.
- Surveys and reviews are R2.
- Dataset papers that also report baseline detection experiments are INCLUDE.

Write the CSV to <project>/mdpi/screening/claude_new1.csv with the header `rid,decision,reason,note`:
- note: at most 15 words, no commas

Write one row per input record, in input order, and verify the row count. Reply with only the counts per decision.
````
