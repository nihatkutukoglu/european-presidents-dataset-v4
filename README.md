# European Presidents Dataset — 1926–2026

## Project Overview

A research-ready dataset and analysis workflow covering European presidential and equivalent heads-of-state terms from 1926 to 2026. The repository combines term records with biographical, educational, occupational, party, ideology, selection-method, and election-result variables.

## Dataset Scope

- Unit of observation: one presidential term
- Coverage: 328 terms, 314 leaders, and 61 country or historical-state labels
- Time span: 1926–2026
- Historical states and historically accurate office titles are retained
- Acting and interim officeholders remain identifiable

## Repository Structure

```text
data/processed/    Canonical dataset
data/archive/      Development snapshots and audit material
analysis/data/     Analysis-ready master table
analysis/outputs/  Generated figures, tables, and reports
notebooks/         Setup, complete analysis, and optional ML workflow
scripts/           Optional final-dataset rebuild script
docs/              Dictionary, methodology, and results summary
```

## Main Dataset

**Canonical dataset:** `data/processed/european_presidential_terms_1926_2026.csv`

Archived files are development snapshots. They are not inputs to the notebook analysis workflow, except that the optional rebuild script starts from the archived V4 snapshot.

## Analysis

Run the notebooks in this order:

1. `notebooks/08_analysis_setup.ipynb` prepares and validates `analysis/data/analysis_master.csv`.
2. `notebooks/09_complete_analysis.ipynb` performs EDA, demographic, education, occupation, term, election, party, ideology, time, country-comparison, and statistical analyses.
3. `notebooks/10_machine_learning_decision_trees.ipynb` independently runs an optional K-Means/PCA exploration of completed-term profiles. The legacy filename is retained, although the current methodology is unsupervised clustering rather than decision trees.

The analysis notebooks create their working subsets in memory; no redundant derived CSV files are required.

## Key Variables

Core groups include term identity and dates, acting/interim status, leader biography, education, occupation, party family, ideology, selection method, verified election results, verification status, and source URLs. See `docs/DATA_DICTIONARY.md` for the complete schema.

## Data Sources

The compiled dataset uses curated historical research together with PLAD/Cursus Honorum-style leader records, Wikidata biography fields, ParlGov and CHES party/ideology information, and source-backed election research. Provenance and verification fields are retained where available.

## Data Quality

The canonical file contains 328 rows and 110 columns with no duplicate `term_id`. Gender, education level, primary occupation, office title, and civil-service classification are complete; numeric ideology and election variables remain intentionally sparse when comparable or reliable source data are unavailable.

## How to Run

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
jupyter notebook
```

Open the repository root in Jupyter and run notebooks 08 and 09 in sequence. `scripts/build_final_dataset.py` is optional and uses live Wikidata endpoints; ordinary analysis does not require it.

## Known Limitations

- Coverage differs across historical periods and variables.
- Numeric left–right scores are available only where source-backed and comparable.
- Direct-election result fields are not applicable to indirectly selected officeholders.
- Historical boundaries, state succession, office titles, and citizenship require contextual interpretation.
- `CURATED_REVIEWED` observations should receive a second row-level source review before academic publication.

## License / Data Usage

No explicit license file is currently included. Review the terms of the cited upstream sources before redistribution or publication, preserve provenance, and cite the repository and original sources as appropriate.
