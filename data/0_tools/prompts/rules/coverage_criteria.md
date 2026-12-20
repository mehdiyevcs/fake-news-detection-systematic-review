# Title/abstract screening criteria (from the review's Section 2.2, verbatim, plus screening instructions)

A study was included if it met all the following criteria:

- E1: it was published in a peer-reviewed journal or a refereed conference between 2010 and 2026.
- E2: it was written in English.
- E3: it reported an original empirical study with a quantitative evaluation of an automated detector; this includes new methods, benchmark datasets with baseline experiments, systematic experimental comparisons and attacks that measure detector performance under attack.
- E4: its task was the detection of fake news, misinformation, disinformation or rumors in news or social media content, or automated fact-checking (claim verification) on fact-checking benchmarks.

Surveys, position papers and system descriptions without a quantitative evaluation were excluded. Studies of fake reviews, fake accounts and bots, face forgery without a news-veracity task, stance detection without veracity labels, Wikipedia hoax articles, and claims taken from question-answering or LLM-response factuality datasets or verified only against tables were also excluded. Studies from the focused search also had to use an LLM agent, a multi-agent system or a small language model (SLM, E5). For E5, small encoders counted as SLMs when the study called them so.

Definitions used by the review: an LLM agent plans, calls tools such as web search, reads the results and decides the next step. A multi-agent system lets several LLM agents work on the same claim, for example by debating it. Agent-based social simulation (agents as simulated users), reinforcement-learning "agents" without an LLM, and the everyday word "agent" (e.g. "agents of change") are not LLM agents.

## Screening instructions

- Judge each record on its title, abstract, venue, type and year only. Do not look anything up.
- `e5_required` = yes means the record comes only from the focused route; it must also meet E5. If `e5_required` = no, E5 does not apply.
- Decision: `include` (meets all applicable criteria as far as title and abstract show), `unsure` (cannot be decided from title and abstract, e.g. no abstract, or a criterion is unclear), or `exclude` (clearly fails at least one criterion).
- E1 at this stage: exclude preprints (arXiv/SSRN/Research Square), theses, book front matter, and records whose venue is clearly not peer-reviewed. Workshop and shared-task papers in refereed proceedings pass E1 at this stage (venue rank is checked later, not now). A missing venue alone is `unsure`, not `exclude`.
- E3: dataset or benchmark papers pass only if the abstract reports baseline experiments of detectors. Surveys, reviews, position papers, user studies of people, and simulations of spreading without a detector fail E3.
- E4: detection of AI-generated text (machine-generated text) is not fake news detection unless the task labels veracity. Hate speech, propaganda technique, clickbait, satire and check-worthiness without veracity labels fail E4. Fact-checking over scientific claims, health claims and news claims on fact-checking benchmarks passes. Claims from QA or LLM-response factuality datasets, or verification only against tables, fail E4.
- Give the first criterion that fails (E1..E5), or blank for include/unsure, and one short reason.
