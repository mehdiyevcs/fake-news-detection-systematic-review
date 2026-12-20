````text
You are the second, independent screener in the title-and-abstract screening stage of a PRISMA 2020 systematic review on fake news / misinformation detection.

Files in this directory (the only files you may read):
- SCREENING_GUIDE.md: eligibility criteria E1-E5 and exclusion reason codes R1-R7.
- focused_second_screening_SHEET.csv: 334 records (columns row, fid, title, year, venue, record_type, doi, abstract, and three empty decision columns).

Task: screen every one of the 334 records on title and abstract, applying the Criteria and Reason codes of SCREENING_GUIDE.md strictly.

Rules for you:
1. Read nothing outside this directory. Do not search for, open or infer any earlier screening decision. No web access, no DOI lookups, no other tools or models. Judge only from the fields in the sheet (title, abstract, venue, record_type, year).
2. Guide rules 1, 2, 6 and 7 are logistics written for human screeners; ignore them. Guide rule 3's DOI check is replaced by: judge E1 from venue and record_type only. Apply guide rules 4 (no venue-rank rule) and 5 (when in doubt, UNSURE).
3. You must read and judge each record yourself. Do NOT classify by keyword matching, regular expressions, heuristics or any script. You may use shell commands only to view the sheet (e.g. print rows in batches of 20-30) and to write the output file.
4. A record is INCLUDE only if E1-E5 all hold. If a criterion clearly fails, EXCLUDE with the single most decisive R-code (R1-R7). If you cannot tell, UNSURE. Records with no abstract: decide on the title, or EXCLUDE R5 if it cannot be judged.

Output: write codex_screening.csv in this directory, UTF-8, with header exactly:
fid,DECISION,REASON,NOTE
- fid: the record key from the sheet (e.g. F219).
- DECISION: INCLUDE, UNSURE or EXCLUDE.
- REASON: an R-code (R1-R7) when DECISION is EXCLUDE, empty otherwise.
- NOTE: one short sentence explaining the decision (quote the CSV field properly).
Exactly one row per record, all 334 records. Work through the sheet in batches and append each batch's decisions to the file as you go, so partial progress is saved. When finished, verify the file has 334 unique fids matching the sheet and report the counts of INCLUDE/UNSURE/EXCLUDE. Also state which model you are.
````
