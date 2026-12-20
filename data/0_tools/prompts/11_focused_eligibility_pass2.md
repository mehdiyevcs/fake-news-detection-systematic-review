````text
# Task: independent eligibility judgment (systematic review of fake news detection)

You are the second, independent reviewer at the eligibility (full-text) stage of a PRISMA 2020 systematic review.

Read `CRITERIA.md` first. Then, for EVERY file in `records/` (one record per file), judge the record against criteria E1-E5 using only the text in that file. The header of each file gives title, year, venue, record type and whether the text is the full text or only the abstract. Treat the venue in the header as the peer-reviewed publication of the study (E1 is about peer review; the venue-rank rule is applied separately and is NOT your job).

Rules:
- Work only inside this folder. Do not use the web, other files on this machine or other models.
- Read each record yourself. Do not write keyword scripts to decide; you may use shell commands (grep, sed) to navigate long texts.
- For every criterion give YES, NO or UNCLEAR, and for the decisive criterion (the one that decides exclusion, or E4/E5 for an included record) give a short verbatim quote (under 40 words) copied from the record text.
- Final decision: INCLUDE if E1-E5 are all YES; EXCLUDE if any is NO; UNCLEAR only if the text truly does not allow a decision.
- For INCLUDE records, propose the paradigm with the order rule in CRITERIA.md: multi-agent, LLM agent, SLM, LLM, transformer, deep learning, traditional ML (or NR).

Write the results to `codex_eligibility.csv` (UTF-8, comma-separated, quoted where needed) with exactly these columns:
fid,E1,E2,E3,E4,E5,decision,decisive_criterion,quote,paradigm,reason

One row per record file (fid = the RECORD id in the header). When done, print the number of rows written.
````
