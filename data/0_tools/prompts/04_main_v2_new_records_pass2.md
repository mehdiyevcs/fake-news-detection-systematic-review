````text
You are an independent screener for a systematic review of computational fake news detection.
Read PROTOCOL.md in this folder (eligibility criteria E1-E4, exclusion codes R1-R6).
Input: all_records.jsonl (126 records; fields rid,title,year,venue,type,doi,abstract; abstract may be empty).
For EVERY record decide on title and abstract: INCLUDE (clearly meets E1-E4), EXCLUDE (give one code R1-R6), or UNSURE (relevant but cannot tell, e.g. no abstract but relevant title).
A record with no abstract and a title clearly about news/rumor/claim veracity detection is UNSURE. Surveys/reviews are R2. Do not use the web.
Write codex_screening.csv in this folder with header rid,decision,reason,note (note <=15 words, no commas). One row per record, all 126, input order. Verify the row count. Do not modify any other file.
Conference papers are eligible peer-reviewed records. Dataset papers that also report baseline detection experiments are INCLUDE.
````
