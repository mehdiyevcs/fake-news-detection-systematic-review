# Second screening of the focused search


## Rules

*The guide was first written for a human screener. Its opening goal line, rules 1, 2, 6 and 7 (work alone, use no tool, use an own copy of the sheet, record the dates and the screener's name) and its closing section on computing agreement were addressed to that screener and are omitted. The prompt of this pass (10_focused_screening_pass2.md) told the tool to set rules 1, 2, 6 and 7 aside and to judge E1 from the venue and record type.*

3. **Judge from what is in the sheet:** title, abstract, venue, record type and year. Open the DOI only to check whether a record is peer-reviewed (E1).
4. **Apply eligibility only.** Do not apply the venue-rank rule (Q1 / CORE A*-A). That rule comes later, at eligibility assessment.
5. When in doubt, mark **UNSURE**. UNSURE records go on to full-text assessment, just like INCLUDE.

## Criteria (a record is INCLUDED only if all hold)

- **E1** A peer-reviewed journal article or refereed conference paper. Not a preprint without a peer-reviewed version, a thesis, a book, an editorial, a dataset or software.
- **E2** Written in English.
- **E3** An original empirical study with a quantitative evaluation of an automated method.
- **E4** The task is detection of fake news, misinformation, disinformation or rumors in news or social media, or automated fact-checking (claim verification) of such content.
- **E5** The method uses an LLM agent, a multi-agent system or a small language model (SLM, an open generative model of up to about 14B parameters; small encoders count if the study calls them SLMs).

These also fall outside E4: fake reviews, fake accounts and bots, face forgery without a news-veracity task, stance detection without veracity labels, Wikipedia hoaxes, claims taken from question-answering or LLM-factuality datasets, and claims checked only against tables.

## Reason codes for EXCLUDE

| Code | Meaning |
|---|---|
| R1 | Off-topic (not news or claim veracity) |
| R2 | No empirical evaluation (survey, review, position paper, tool demo) |
| R3 | Human susceptibility or spread analysis, with no automated detector evaluated |
| R4 | Not peer-reviewed (preprint, thesis, dataset, software and similar) |
| R5 | No abstract, and the record cannot be judged from its title |
| R6 | Other task (stance only, check-worthiness only, no veracity label) |
| R7 | No LLM agent, multi-agent or SLM component (fails E5) |
