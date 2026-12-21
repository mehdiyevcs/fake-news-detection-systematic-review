# Fake News Detection: A Systematic Review from Classical Models to Multi-Agent Systems

Data and scripts for the systematic review of the same title (Mehdiyev and Aliguliyev, under review at *Information*, MDPI). The review follows the PRISMA 2020 statement and includes 119 studies published from 2011 to 2026.

The repository contains the search records, the screening decisions, the extracted data with supporting quotes, the validity appraisal, the tools and prompts of each pass, the two passes of extraction and appraisal before reconciliation, and scripts that recompute the main counts and the agreement values of the paper.

## Contents

```
data/
  0_tools/         tool, model, command, settings, prompt and run date of each pass
  1_search/        records returned by each search
  2_screening/     screening decisions and PRISMA flow counts
  3_sensitivity/   coding of the records removed by the raised citation thresholds
  4_extraction/    extraction table, supporting quotes and the two extraction passes
  5_appraisal/     validity appraisal codebook and the two appraisal passes
supplementary/     Supplementary Tables S1 to S5 of the paper
scripts/           scripts that recompute the main counts and the agreement values
```

### 0. Tools and prompts

| File | Description |
|---|---|
| `tools_by_pass.csv` | One row per pass: stage, tool, exact model ID, interface, run date, command, settings, prompt file, rule files and the file that holds the results |
| `prompts/` | The prompts given to the tools, and in `prompts/rules/` the protocol, criteria, coding rules, extraction specification and appraisal codebook that the prompts name |

`data/0_tools/README.md` describes the columns and the conventions.

### 1. Search

| File | Description |
|---|---|
| `search_runs.csv` | Every search run with its source, rule, date and number of records |
| `main_search_records.csv` | All 509 records of the main search (OpenAlex, 15 November 2026) with citation counts at the run date and membership in versions v1, v2 and v3 |
| `focused_search_records.csv` | The 359 records of the focused search (OpenAlex, 10 November 2026) and the 4 records found by targeted searching |
| `coverage_check_records_screened.csv` | The 144 records screened in the coverage check (ACL Anthology, DBLP, and backward and forward citation searching, 12 and 13 December 2026) |

### 2. Screening

| File | Description |
|---|---|
| `main_search_screening.csv` | 106 records of the final main search: both screening passes, agreement and final decision |
| `focused_search_screening.csv` | 363 records of the focused search: first and second pass, adjudication, venue rule, eligibility and final decision |
| `coverage_check_screening.csv` | 144 records of the coverage check: both passes, resolution, eligibility and final decision |
| `prisma_counts.json` | Counts of the PRISMA 2020 flow diagram (Figure 1 of the paper) |

### 3. Sensitivity analysis

| File | Description |
|---|---|
| `removed_records_coded.csv` | 246 coded records with the first coding of paradigm and task and the final values. The 244 records removed only by the raised citation thresholds have `in_removed_set` = yes; M217 and M358 have no screening decision and are not part of the analysis |
| `second_coding.csv` | The independent second coding of the same 246 records. Join it on `record_id` and keep `in_removed_set` = yes to recompute the reported agreement |
| `threshold_percentiles.csv` | Share of records kept by each citation threshold on 13 December 2026 |

### 4. Extraction

| File | Description |
|---|---|
| `extraction_table.csv` | One row per record that reached data extraction (132 rows; `eligible = YES` for the 119 included studies) |
| `supporting_quotes.csv` | Verbatim quotes from the studies that support the coded values (`id`, `field`, `quote`, `location`) |

Main columns of `extraction_table.csv`:

- `id`, `first_author`, `year`, `venue`, `doi`: identification of the study
- `search`: route by which the study was included (main, focused, coverage)
- `paradigm`, `task`, `modality`, `language`, `datasets`: characteristics of the study
- `split_category`, `split_quote`, `time_aware`: evaluation split and its supporting quote
- `best_result`, `hardest_condition`, `shared_benchmark_results`: results as reported by the study
- `q1_public_data` to `q5_code`: the five reporting items (1 = met)
- `D1` to `D6`, `appraisal_overall`: validity appraisal
- `source`, `source_detail`: the source text used for the study (full text, abstract or bibliographic record). `notes` means that the full text was read on screen and only notes or transcribed passages of the pages used were kept

The folder `passes/` holds the two independent extraction passes before reconciliation, with the columns needed to recompute agreement:

| File | Description |
|---|---|
| `original_pass1.csv`, `original_pass2.csv` | First and second extraction of the 85 studies of the original set |
| `added_pass1.csv`, `added_pass2.csv` | First and second extraction of the 34 studies added in the extension (11 by the second screening, 23 by the coverage check) |
| `fulltext_update_pass1.csv`, `fulltext_update_pass2.csv` | New first and second extraction of M501, M049, M404, F215 and C02951, made after their full texts were obtained. In the agreement values they replace the split and headline comparisons of M501, M049 and M404, and the paradigm, split and headline comparisons of F215 and C02951. The other extraction fields keep the earlier passes |
| `headline_match.csv` | Whether the two passes give the same headline value and dataset |

Columns:

- `original_pass1.csv`: `id`, `split_category`, `time_aware`, `best_result`, `hardest_condition`, `expl_type`, `expl_evaluated`
- `original_pass2.csv`: `id`, `split_category`, `time_aware`, `best_value`, `best_metric`, `best_dataset`, `hardest_condition`, `expl_type`, `expl_evaluated`
- `added_pass1.csv`, `added_pass2.csv`: `id`, `added_by` (second screening or coverage check), `paradigm`, `split_category`, `best_result`. The second pass named the paradigm classes in words (for example "several LLM agents" for multi-agent); the agreement script maps them to the classes of the review
- `fulltext_update_pass1.csv`, `fulltext_update_pass2.csv`: `id`, `paradigm`, `split_category`, `best_result`
- `headline_match.csv`: `id`, `passes` (original, added or fulltext_update), `headline_match` (yes or no), `note`

For the 11 studies added by the second screening and for D01224, the first pass is rebuilt from the final values and the first-pass value of every disagreement recorded at reconciliation. In `original_pass1.csv`, the values are those compared with the second pass on 12 December 2026. For M508, the batch file of the first pass recorded the split as random, while the value compared with the second pass on 12 December 2026 is predefined benchmark split. The reason for this difference was not recorded.

### 5. Appraisal

`appraisal_codebook.md` gives the six domains, the judgments, the overall rule and the decision rules of the validity appraisal. The study-level judgments with their supporting quotes are in Supplementary Table S3. The codebook as given to the tools is in `data/0_tools/prompts/rules/`.

The folder `passes/` holds the two independent ratings before reconciliation:

| File | Description |
|---|---|
| `original_rater1.csv`, `original_rater2.csv` | First and second rating of the 85 studies of the original set |
| `added_rater1.csv`, `added_rater2.csv` | First and second rating of the 34 studies added in the extension |
| `fulltext_update_rater1.csv`, `fulltext_update_rater2.csv` | New ratings of M501, M049, M404, F215 and C02951, made after their full texts were obtained. They replace the earlier ratings of these studies in the agreement values |

For the 11 studies added by the second screening and for D01224, the first rating is rebuilt in the same way as the first extraction pass.

Columns: `id`, `added_by` (only in the `added_` files), `D1` to `D6` and `overall` (Low, Some concerns, High, Unclear or Not applicable).

## Reproducing the counts and agreement values

The scripts need only Python 3 and its standard library:

```
python scripts/reproduce_counts.py
```

It prints the number of included studies by search route, paradigm, evaluation split and validity appraisal, which correspond to Tables 2, 3 and 4 of the paper. The count for the focused search includes the four studies found by targeted searching, which Table 2 shows separately.

```
python scripts/reproduce_agreement.py
```

It recomputes the agreement between the two passes of screening, coding of the removed records, extraction and appraisal (Sections 2.4, 2.6, 2.7 and 2.8 of the paper) from the files in `data/`, and prints each value next to the value reported in the paper. For the headline result, it totals the match judgments in `data/4_extraction/passes/headline_match.csv`, which were recorded when the two passes were compared. For `expl_evaluated`, which can hold several evaluation types, a pair agrees when the two passes share a type, and the shared type is then used as the category of both passes.

## Notes

- Full texts and abstracts are not included, because they are publisher material. Records are identified by DOI and OpenAlex ID.
- As described in Section 2.4 of the paper, the independent passes of screening, extraction and appraisal were produced with LLM-based tools under the criteria defined by the authors. The first author verified all outputs, and the second author validated the final summaries. The tool, model, settings and run date of each pass, and the preserved prompts, are in `data/0_tools/`.
- Citation counts change over time. The counts in the files are those at the run dates given in `search_runs.csv`.

## License

The data are released under the Creative Commons Attribution 4.0 International License (CC BY 4.0). See `LICENSE`.

## Citation

If you use these data, please cite the paper:

Mehdiyev, J.; Aliguliyev, R. Fake News Detection: A Systematic Review from Classical Models to Multi-Agent Systems. *Information* (under review).
