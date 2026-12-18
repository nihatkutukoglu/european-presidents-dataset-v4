# Methodology

## Scope and unit of observation

The dataset covers European presidential and equivalent heads-of-state terms between 1926 and 2026. One row represents one term. Acting and interim periods are retained and explicitly flagged. Country labels preserve historical states where needed instead of projecting present-day boundaries backward.

## Collection and enrichment

The project combines a curated term-level base with several enrichment layers:

- leader biography, education, and career information from academic/curated research and source-reviewed web records;
- election classification and results from source-backed election research;
- party matching and party-family information using ParlGov-oriented identifiers and reviewed crosswalks;
- numeric ideology from comparable source-backed measures such as CHES/ParlGov, with descriptive labels used when numeric comparison is not justified;
- V4.1 biography completion using Wikidata entity matches and reviewed QID aliases.

The canonical dataset is a frozen final artifact. Development snapshots and audit files are retained under `data/archive/` for provenance and are not used by the analysis notebooks.

## Verification system

Verification labels communicate source and matching confidence. Common leader-level values include `ACADEMIC_MATCH`, `WEB_RESEARCHED`, `V2_RETAINED_HIGH_CONFIDENCE`, `CURATED_REVIEWED`, `CONFLICTING`, and `REVIEW_RECOMMENDED`.

`CURATED_REVIEWED` means a historically reviewed coding suitable for analysis but still recommended for a second row-level check before publication. Conflicting or insufficiently supported values remain blank rather than being inferred.

## Election enrichment

The V3 election layer verifies how each officeholder entered office and distinguishes direct popular elections from indirect, parliamentary, appointment, succession, acting, or other routes. First-round and decisive dates, number of rounds, winner and runner-up results, turnout, result basis, source tier, verification status, and notes are preserved in dedicated `_v3` fields. Missing results are not imputed.

## Ideology methodology

Numeric left–right scores are stored only when the underlying source and scale allow comparison. Scores are normalized to a 0–10 scale in `left_right_score_0_10`; original values and scales remain available. `ideology_comparable` must be checked before numeric comparisons. `ideology_label_v4` may be populated from source-backed numeric scores, reviewed party family, independent status, or an explicit non-comparable classification; therefore label coverage does not imply numeric coverage.

## Biography and citizenship rules

Wikidata biography completion uses reviewed entity matching. `birth_date` is populated only when day-level precision is available; year-only dates are not converted into fabricated January 1 dates. `nationality` reflects country-of-citizenship values, including multiple or historical citizenships, and is not derived from the officeholder's country. `place_of_birth` preserves the returned historical label.

## Terms and historical offices

`term_sequence_all` orders all records for the same leader and country, including acting/interim service. `term_number` orders only substantive terms; acting and interim rows remain blank and do not alter the substantive sequence. Office titles follow historical institutional rules for states such as the Soviet Union, East Germany, Yugoslavia, and former people's republics rather than assigning a generic modern title.

## Civil-service classification

`civil_service_background` is derived from explicit occupation phrases such as civil servant, diplomat, public administrator, government official, prosecutor, state administrator, or ministry official. Holding elected political office alone is not sufficient for a positive classification.

## Reproducibility

`notebooks/08_analysis_setup.ipynb` selects and prioritizes verified fields, normalizes analysis types, performs structural validation, and writes `analysis/data/analysis_master.csv`. `notebooks/09_complete_analysis.ipynb` loads only this master table and creates analysis subsets at runtime.

The optional `scripts/build_final_dataset.py` rebuilds the final completion layer from the archived V4 snapshot and live Wikidata services. Because upstream responses and retrieval timestamps can change, rerunning it may not be byte-for-byte identical to the frozen canonical dataset.

## Known limitations

- Source availability is uneven across countries and historical periods.
- Some university and degree fields are intentionally blank when completion cannot be verified.
- Direct-election measures do not apply to indirectly selected terms.
- Numeric ideology coverage is substantially lower than descriptive ideology-label coverage.
- Historical state succession, citizenship, and collective or rotating offices require contextual interpretation.
- Rows marked `CONFLICTING` or `REVIEW_RECOMMENDED` need human review before publication.
