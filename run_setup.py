import json
from pathlib import Path
import pandas as pd
import numpy as np
from src.analysis.config import *
from src.analysis.loader import load_v4_dataset
from src.analysis.preprocessing import prepare_analysis_dataframe
from src.analysis.helpers import coverage_table, dataset_summary

def create_notebook(filename, title):
    nb_dict = {
        "cells": [
            {
                "cell_type": "markdown",
                "metadata": {},
                "source": [f"# {title}\n\nTODO: EDA phase has not started yet."]
            }
        ],
        "metadata": {},
        "nbformat": 4,
        "nbformat_minor": 5
    }
    with open(filename, 'w') as f:
        json.dump(nb_dict, f, indent=2)

def main():
    print("Loading raw dataset...")
    df_raw = load_v4_dataset()
    raw_rows, raw_cols = df_raw.shape
    
    print("Preparing analysis master...")
    df = prepare_analysis_dataframe(df_raw)
    
    print("Validations...")
    dup_terms = df["term_id"].duplicated().sum()
    if dup_terms > 0:
        print(f"WARNING: {dup_terms} duplicate term_ids found!")
        
    val_df = pd.DataFrame()
    val_df['term_start_gt_end'] = df['term_start'] > df['term_end']
    val_df['age_lt_18'] = df['age_at_term_start'] < 18
    val_df['age_gt_100'] = df['age_at_term_start'] > 100
    val_df['vote_share_lt_0'] = df['vote_share'] < 0
    val_df['vote_share_gt_100'] = df['vote_share'] > 100
    val_df['runner_up_vote_share_lt_0'] = df['runner_up_vote_share'] < 0
    val_df['runner_up_vote_share_gt_100'] = df['runner_up_vote_share'] > 100
    val_df['turnout_lt_0'] = df['turnout'] < 0
    val_df['turnout_gt_100'] = df['turnout'] > 100
    val_df['winning_margin_lt_0'] = df['winning_margin'] < 0
    val_df['left_right_score_lt_0'] = df['left_right_score'] < 0
    val_df['left_right_score_gt_10'] = df['left_right_score'] > 10
    
    issues = val_df.sum()
    issues_count = issues.sum()
    val_df.to_csv(REPORTS_DIR / "setup_validation.csv", index=False)
    
    df.to_csv(ANALYSIS_DATA_DIR / "analysis_master.csv", index=False)
    
    leaders = df.drop_duplicates(subset=['leader_id'], keep='first')
    leaders = leaders[[
        'leader_id', 'leader_name', 'birth_date', 'birth_year', 'gender', 
        'education_level', 'main_university', 'main_field_of_study', 'degree',
        'primary_occupation', 'occupation_category', 'military_background', 
        'academic_background', 'legal_background', 'business_background'
    ]]
    leaders.to_csv(ANALYSIS_DATA_DIR / "leaders_analysis.csv", index=False)
    
    elections = df.dropna(subset=['election_id']).drop_duplicates(subset=['election_id'])
    elections = elections[[
        'election_id', 'leader_id', 'leader_name', 'country', 'election_date',
        'selection_method', 'votes_received', 'vote_share', 'runner_up_name',
        'runner_up_votes', 'runner_up_vote_share', 'winning_margin', 'turnout',
        'reelection', 'election_verification_status', 'election_source_url'
    ]]
    elections.to_csv(ANALYSIS_DATA_DIR / "elections_analysis.csv", index=False)
    
    ideology = df[df['ideology_comparable'] == True]
    ideology = ideology[[
        'leader_id', 'leader_name', 'country', 'term_start', 'party_name',
        'party_family', 'left_right_score', 'ideology_label', 'ideology_year',
        'ideology_source'
    ]]
    ideology.to_csv(ANALYSIS_DATA_DIR / "ideology_analysis.csv", index=False)
    
    cov_df = coverage_table(df)
    cov_df.to_csv(TABLES_DIR / "data_coverage_before_eda.csv", index=False)
    lowest_coverage = cov_df.sort_values('coverage_percent').head(3)['column'].tolist()
    
    notebooks_dir = PROJECT_ROOT / "notebooks"
    notebooks_dir.mkdir(exist_ok=True)
    
    nb_titles = {
        "09_demographics_eda.ipynb": "Demographics Analysis",
        "10_education_eda.ipynb": "Education Analysis",
        "11_occupation_eda.ipynb": "Occupation Analysis",
        "12_elections_eda.ipynb": "Elections Analysis",
        "13_ideology_eda.ipynb": "Ideology Analysis",
        "14_time_trends.ipynb": "Time Trends Analysis",
        "15_statistical_analysis.ipynb": "Statistical Analysis",
        "16_final_analysis.ipynb": "Final Analysis"
    }
    
    for filename, title in nb_titles.items():
        create_notebook(notebooks_dir / filename, title)
        
    setup_nb_dict = {
        "cells": [
            {
                "cell_type": "markdown",
                "metadata": {},
                "source": ["# European Presidents Dataset\n## Analysis Environment & Data Preparation\n### 1926–2026"]
            },
            {
                "cell_type": "markdown",
                "metadata": {},
                "source": ["## 1. Project Configuration"]
            },
            {
                "cell_type": "code",
                "execution_count": None,
                "metadata": {},
                "outputs": [],
                "source": ["import sys\nfrom pathlib import Path\nsys.path.append(str(Path.cwd().parent))\nfrom src.analysis.config import *"]
            },
            {
                "cell_type": "markdown",
                "metadata": {},
                "source": ["## 2. Imports"]
            },
            {
                "cell_type": "code",
                "execution_count": None,
                "metadata": {},
                "outputs": [],
                "source": ["import numpy as np\nimport pandas as pd\n\npd.set_option('display.max_columns', 150)\npd.set_option('display.max_rows', 100)\npd.set_option('display.width', 200)"]
            },
            {
                "cell_type": "markdown",
                "metadata": {},
                "source": ["## 3. Loading V4.1 Dataset"]
            },
            {
                "cell_type": "code",
                "execution_count": None,
                "metadata": {},
                "outputs": [],
                "source": ["from src.analysis.loader import load_v4_dataset\ndf_raw = load_v4_dataset()"]
            },
            {
                "cell_type": "markdown",
                "metadata": {},
                "source": ["## 4. Raw Dataset Inspection"]
            },
            {
                "cell_type": "code",
                "execution_count": None,
                "metadata": {},
                "outputs": [],
                "source": ["print(df_raw.shape)\nprint(df_raw.columns.tolist())\ndf_raw.head()"]
            },
            {
                "cell_type": "markdown",
                "metadata": {},
                "source": ["## 5-11. Setup Processing (handled via preprocessing)"]
            },
            {
                "cell_type": "code",
                "execution_count": None,
                "metadata": {},
                "outputs": [],
                "source": ["from src.analysis.preprocessing import prepare_analysis_dataframe\ndf = prepare_analysis_dataframe(df_raw)"]
            },
            {
                "cell_type": "markdown",
                "metadata": {},
                "source": ["## 13. Setup Summary"]
            },
            {
                "cell_type": "code",
                "execution_count": None,
                "metadata": {},
                "outputs": [],
                "source": ["from src.analysis.helpers import dataset_summary, coverage_table\nprint(dataset_summary(df))\n\ncov = coverage_table(df)\nprint(cov[cov['column'].isin([\n    'age_at_term_start', 'gender', 'education_level', 'main_university',\n    'main_field_of_study', 'degree', 'primary_occupation', 'party_name',\n    'party_family', 'left_right_score', 'vote_share', 'votes_received',\n    'runner_up_name', 'runner_up_vote_share', 'turnout'\n])])"]
            }
        ],
        "metadata": {},
        "nbformat": 4,
        "nbformat_minor": 5
    }
    
    with open(notebooks_dir / "08_analysis_setup.ipynb", 'w') as f:
        json.dump(setup_nb_dict, f, indent=2)
        
    print(f"REPORT:")
    print(f"V4.1 raw dataset: {raw_rows} rows / {raw_cols} columns")
    print(f"analysis_master: {len(df)} rows / {len(df.columns)} columns")
    print(f"Unique leaders: {df['leader_id'].nunique()}")
    print(f"Unique countries/states: {df['country'].nunique() if 'country' in df.columns else df['country_id'].nunique()}")
    print(f"Duplicate term_id: {'Yes' if dup_terms > 0 else 'No'} ({dup_terms})")
    print(f"Validation issues: {'Yes' if issues_count > 0 else 'No'} ({issues_count} total issue flags across rows)")
    print(f"leaders_analysis: {len(leaders)} rows")
    print(f"elections_analysis: {len(elections)} rows")
    print(f"ideology_analysis: {len(ideology)} rows")
    print(f"Lowest coverage fields: {', '.join(lowest_coverage)}")
    print("Files created: master, leaders, elections, ideology CSVs, validation, coverage reports, setup notebook, EDA placeholder notebooks, python modules, README_ANALYSIS.md")

if __name__ == "__main__":
    main()
