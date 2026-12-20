# Tools, prompts and settings of each pass

This folder lists the tool, model, command, settings, prompt and run date of every screening, extraction, coding and appraisal pass of the review.

All passes were run in Claude Code sessions operated and monitored by the first author. Claude passes were subagent tasks inside Claude Code. Codex passes ran in the Codex command-line interface (CLI), launched from those sessions with a local wrapper command (`llm-bridge`).

| Tool | Model ID | Source of the model ID |
|---|---|---|
| Claude Opus 5.5 | `claude-opus-5-5` | Claude Code session logs (November 2026) and run logs (December 2026) |
| Codex (GPT-6.1-sol) | `gpt-6.1-sol` | Codex session logs of every Codex pass |

## Files

| File | Description |
|---|---|
| `tools_by_pass.csv` | One row per pass |
| `prompts/` | The prompts, one file per prompt. Each file holds the prompt text in a code block |
| `prompts/rules/` | The rule files that the prompts name as inputs (protocol, criteria, coding rules, extraction specification, appraisal codebook) |

Columns of `tools_by_pass.csv`:

- `pass_id`: number of the pass
- `stage`: review stage and record set
- `pass`: pass 1, pass 2, coder, rater, check, adjudication proposals or second judgment
- `tool`, `model_id`: tool and exact model ID
- `interface`: how the tool was run
- `run_date`: start date and time of the run, or its span, local time (UTC+4). A date without a time means that only the date is recorded
- `command`: the logged command, for Codex passes, with local paths and session identifiers replaced by `<project>`, `<scratch>` and `<session>`
- `settings`: settings recorded in the session logs. Temperature is not exposed by these interfaces
- `prompt_file`: the prompt file in `prompts/`
- `rules_file`: the rule files the pass followed, with the file name given to the tool in brackets
- `output_file`: the file and columns in this repository that hold the results of the pass, or empty if they are not deposited

## Conventions

- Prompts are published as given to the tools. Only local paths were replaced by `<project>` (project folder) and `<scratch>` (temporary working folder). `<session>`, `<workspace>` and `<k>` in commands are written as in the run logs.
- The rule files are published as given to the tools, except that `rules/appraisal_codebook_v1.md`, `rules/appraisal_codebook_v1_with_conventions.md`, `rules/extraction_spec.md` and `rules/focused_screening_guide.md` omit internal project references and, in the screening guide, the rules on handling the screening sheet. A note at the top of each of these files says so. Their coding rules are unchanged.
- The Process section of the appraisal codebook gives the procedure planned before rating. In the review, the second rating was produced with the other tool for all included studies and not for a sample, and the first author verified the final judgments without blinding. No separate log of the author's corrections was kept.
- Prompt 22 labels C02951 as route a. Its route is b (focused rule, E5 applies), as recorded in `data/2_screening/coverage_check_screening.csv`.
- For some first passes neither the prompt nor the rule file was preserved. The table marks them as "not preserved".
- Prompt files are numbered in their own order; `prompt_file` links each pass to its prompt.
- Where batches or runs differ only in the batch number or the study list, one file is published and the table says so.
- "not preserved" means that no copy of the prompt, rule file or date was kept. "not logged" means that the full command was not recorded; the task tag that was recorded is given.
- Prompts 20 to 22 and the file `rules/appraisal_codebook_v1_with_conventions.md` are taken from the Codex session logs of those runs, where the prompt and the output of `cat CRITERIA.md SPEC.md CODEBOOK.md` are recorded.
- In the Codex passes of November 2026 the prompt on the command line pointed to `TASK.md`, so `TASK.md` is the published prompt.
