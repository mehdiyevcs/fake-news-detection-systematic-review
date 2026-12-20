````text
You are the second, independent screener in a PRISMA 2020 systematic review of fake news detection.

Read criteria.md (eligibility criteria E1-E5 and screening instructions) and records.csv (112 records).
Screen every record on title and abstract only, following criteria.md exactly. Do not use the internet or any
other file. Do not write code that decides by keywords: read each record and judge it.

Write screening_codex.csv in this directory with header: sid,decision,criterion,reason
- one row per record, same sids, same order as records.csv;
- decision is exactly one of: include, unsure, exclude;
- criterion is the first failed criterion (E1, E2, E3, E4 or E5) for exclude, else empty;
- reason is one short sentence (quote the CSV field properly).
When done, check that the file has 112 data rows and every sid appears once, then commit it with git.
````
