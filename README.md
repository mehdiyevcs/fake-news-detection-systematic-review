# Fake News Detection: A Systematic Review from Classical Models to Multi-Agent Systems

Data and scripts for the systematic review of the same title (Mehdiyev and Aliguliyev, under review at *Information*, MDPI). The review follows the PRISMA 2020 statement and includes 119 studies published from 2011 to 2026.

The repository contains the search records, the screening decisions, the extracted data with supporting quotes, the validity appraisal and a script that recomputes the main counts of the paper.

## Contents

```
data/
  1_search/        records returned by each search
  2_screening/     screening decisions and PRISMA flow counts
  3_sensitivity/   coding of the records removed by the raised citation thresholds
  4_extraction/    extraction table and supporting quotes
  5_appraisal/     validity appraisal codebook
supplementary/     Supplementary Tables S1 to S5 of the paper
scripts/           script that recomputes the main counts
```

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
| `removed_records_coded.csv` | The 244 records removed only by the raised citation thresholds, with the first coding of paradigm and task and the final values |
| `second_coding.csv` | The independent second coding of the same records |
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
- `source`, `source_detail`: the source text used for the study (full text, abstract or publisher record)

### 5. Appraisal

`appraisal_codebook.md` gives the six domains, the judgments, the overall rule and the decision rules of the validity appraisal. The study-level judgments with their supporting quotes are in Supplementary Table S3.

## Reproducing the counts

The script needs only Python 3 and its standard library:

```
python scripts/reproduce_counts.py
```

It prints the number of included studies by search route, paradigm, evaluation split and validity appraisal, which correspond to Tables 2, 3 and 4 of the paper. The count for the focused search includes the four studies found by targeted searching, which Table 2 shows separately.

## Notes

- Full texts and abstracts are not included, because they are publisher material. Records are identified by DOI and OpenAlex ID.
- As described in Section 2.4 of the paper, the independent passes of screening, extraction and appraisal were produced with LLM-based tools under the criteria defined by the authors, and the authors checked all decisions.
- Citation counts change over time. The counts in the files are those at the run dates given in `search_runs.csv`.

## License

The data are released under the Creative Commons Attribution 4.0 International License (CC BY 4.0). See `LICENSE`.

## Citation

If you use these data, please cite the paper:

Mehdiyev, J.; Aliguliyev, R. Fake News Detection: A Systematic Review from Classical Models to Multi-Agent Systems. *Information* (under review).
