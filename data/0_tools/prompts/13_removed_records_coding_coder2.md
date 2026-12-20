````text
You are the second, independent coder in a systematic review. Read coding_rules.md in this directory and records.jsonl (one JSON object per line: id, title, year, abstract).

For EVERY record in records.jsonl, assign paradigm, task and a one-line basis by the rules in coding_rules.md, using only the title and abstract given. Do not use the internet or any other files. Use the exact allowed strings.

Write the result to codex_coding.csv in this directory with header:
id,paradigm,task,basis
(one row per record, same ids, CSV-quoted where needed). Write it by hand-coded judgment for each record, not by a keyword script: read each abstract. Process all records; do not stop early. When finished, report the number of rows written and the counts per paradigm.
````
