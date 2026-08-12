from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATA_DIR = PROJECT_ROOT / "data"
PROCESSED_DIR = DATA_DIR / "processed"

ANALYSIS_DIR = PROJECT_ROOT / "analysis"
ANALYSIS_DATA_DIR = ANALYSIS_DIR / "data"
OUTPUT_DIR = ANALYSIS_DIR / "outputs"

FIGURES_DIR = OUTPUT_DIR / "figures"
TABLES_DIR = OUTPUT_DIR / "tables"
REPORTS_DIR = OUTPUT_DIR / "reports"

MASTER_V4_PATH = (
    PROCESSED_DIR
    / "european_presidential_terms_1926_2026_v4_1.csv"
)

# Auto-create missing directories
for d in [ANALYSIS_DATA_DIR, FIGURES_DIR, TABLES_DIR, REPORTS_DIR]:
    d.mkdir(parents=True, exist_ok=True)
