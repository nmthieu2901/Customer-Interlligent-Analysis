# Customer Intelligence Analytics & Segmentation

A personal Data Science project using retail transactions to understand customer behavior, build RFM features, and evaluate K-Means customer segments.

## Current status
Data understanding and cleaning completed on the supplied `Online Retail.xlsx`: 541,909 raw invoice lines and 8 columns; 524,544 positive valid purchase lines retained, including 392,401 lines with known CustomerID. Notebooks 01–02 contain executed outputs and checks. Notebook 03 completes technical EDA steps 1–9 plus final checks and exports: 17 evidence tables and 8 figure files. Eight blank insight sections with evidence references are reserved for the user; Module 1 remains pending insight writing/review. Raw and cleaning outputs are unchanged; two derived EDA customer tables were added. RFM and clustering have not started; notebooks 04–06 remain outlines.

## V1 workflow
Data understanding -> quality audit and cleaning -> EDA -> RFM -> transformation/scaling -> K-Means evaluation -> cluster profiling -> business recommendations.

## Setup (PowerShell, Windows)
```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m jupyter lab
```
Activation is optional: using the environment's executable avoids PowerShell execution-policy changes. After dependencies are installed, `requirements-lock.txt` records the installed versions; use it instead of `requirements.txt` to reproduce this environment.

## Dataset
UCI Online Retail, dataset ID 352 (not Online Retail II).
Source: https://archive.ics.uci.edu/dataset/352/online+retail
According to the project overview: 541,909 invoice lines, 8 fields, 2010-12-01 through 2011-12-09. These metadata must be verified after loading. Currency: GBP. License: CC BY 4.0; retain attribution.
Place `Online Retail.xlsx` in `data/raw/`. Never edit the raw file. See `data/raw/README.md`.

## Structure
- `docs/eda_scope.md`: agreed EDA questions and metric conventions (Vietnamese).
- `docs/project_plan.md`: phases, deliverables and immediate next steps.
- `notebooks/01_data_understanding.ipynb`: executed data understanding notebook with explanations in Vietnamese.
- `reports/data_understanding/`: generated diagnostics, source checksum, missingness chart and findings.
- `notebooks/02_data_cleaning.ipynb`: executed cleaning notebook, rules, sensitivity and export checks.
- `docs/cleaning_rules.md`: agreed cleaning policy and population definitions.
- `reports/data_cleaning/`: sequential audit, overlapping raw flags, sensitivity comparisons and findings.
- `data/processed/processed_schema.json`: ID/date loading conventions for generated CSVs.
- `notebooks/03_exploratory_analysis.ipynb`: complete executed technical EDA, with Vietnamese explanations and eight blank insight sections for the user.
- `reports/eda/`: complete evidence tables, figure inventory and input hashes; use this as the current output folder.
- `reports/eda_step01_05/`: historical partial snapshot of steps 1–5.
- `reports/figures/eda_01...08*.png`: eight EDA figures; no chart for the cleaning impact step.
- `data/processed/eda_customer_activity.csv`, `eda_customer_value_ranked.csv`: derived customer-level EDA tables, excluded from Git.
- `notebooks/04...06`: stage outlines; implementation pending.
- `src/preprocessing.py`: reusable deterministic cleaning pipeline.
- `data/processed/`: derived tables; `reports/figures/`: charts; `models/`: fitted pipelines.

## Interpretation boundaries
Positive valid purchase value is not net revenue after returns. Repeat purchase is defined within the observed window and does not establish loyalty. Clusters alone do not establish churn, causality, or lifetime value. Recommendations remain hypotheses until tested.

Cleaning keeps shipping and gift voucher lines with explicit `line_type`, but excludes inspected financial/manual adjustments and samples. Product rankings should use `line_type == 'merchandise'`. Exact raw duplicates keep the first occurrence as a documented analytical assumption, with impact comparisons saved. Invoice dates use the earliest retained line timestamp, preserving original line timestamps. Customer and anonymous line tables are subsets of store sales; do not add overlapping exports together. See the cleaning policy for details.

## Reproducibility
Run notebooks in numbered order once implemented. Use an explicit snapshot date for RFM, record seeds and preprocessing choices, and preserve a cleaning audit. Never report illustrative numbers as measured results.
