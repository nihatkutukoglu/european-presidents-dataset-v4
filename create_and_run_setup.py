import json
import os
import subprocess

cells_data = []

def add_code_cell(source):
    cells_data.append({
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": [line + "\n" for line in source.split("\n")]
    })

# Cell 1: Imports and Helper Functions
add_code_cell("""import pandas as pd
import numpy as np

def text_first(df_raw, *cols):
    result = pd.Series(
        pd.NA,
        index=df_raw.index,
        dtype="string"
    )

    for col in cols:
        if col in df_raw.columns:
            current = (
                df_raw[col]
                .astype("string")
                .replace(
                    ["", "nan", "None"],
                    pd.NA
                )
            )

            result = result.combine_first(current)

    return result


def numeric_first(df_raw, *cols):
    result = pd.Series(
        np.nan,
        index=df_raw.index,
        dtype="float64"
    )

    for col in cols:
        if col in df_raw.columns:
            current = pd.to_numeric(
                df_raw[col],
                errors="coerce"
            )

            result = result.combine_first(current)

    return result


def raw_first(df_raw, *cols):
    result = pd.Series(
        pd.NA,
        index=df_raw.index
    )

    for col in cols:
        if col in df_raw.columns:
            result = result.combine_first(
                df_raw[col]
            )

    return result""")


# Cell 2: Read data and Date Columns
add_code_cell("""df_raw = pd.read_csv(
    "../data/processed/european_presidential_terms_1926_2026_v4.csv",
    low_memory=False
)

print("V4 raw dataframe shape:", df_raw.shape)

date_columns = [
    "term_start",
    "term_end",
    "birth_date",
    "election_date",
    "election_date_first_round_v3",
    "election_date_decisive_v3"
]

for col in date_columns:
    if col in df_raw.columns:
        df_raw[col] = pd.to_datetime(
            df_raw[col],
            errors="coerce"
        )""")


# Cell 3: Analysis Master Dataframe
add_code_cell("""df = pd.DataFrame({

    # ============================
    # Kimlik
    # ============================

    "term_id": text_first(df_raw, "term_id"),
    "leader_id": text_first(df_raw, "leader_id"),
    "leader_name": text_first(df_raw, "leader_name"),
    "country_id": text_first(df_raw, "country_id"),
    "country": text_first(df_raw, "country"),
    "office_title": text_first(df_raw, "office_title"),

    # ============================
    # Görev dönemi
    # ============================

    "term_start": df_raw["term_start"],
    "term_end": df_raw["term_end"],
    "days_in_office": numeric_first(df_raw, "days_in_office"),
    "term_length_years": numeric_first(df_raw, "term_length_years"),
    "term_number": numeric_first(df_raw, "term_number"),
    "acting": raw_first(df_raw, "acting"),
    "interim": raw_first(df_raw, "interim"),

    # ============================
    # Biyografi
    # ============================

    "birth_date": (df_raw["birth_date"] if "birth_date" in df_raw.columns else pd.Series(pd.NaT, index=df_raw.index)),
    "birth_year": numeric_first(df_raw, "birth_year"),
    "age_at_term_start": numeric_first(df_raw, "age_at_term_start", "age_at_term_start_approx"),
    "gender": text_first(df_raw, "gender"),
    "place_of_birth": text_first(df_raw, "place_of_birth"),
    "nationality": text_first(df_raw, "nationality"),

    # ============================
    # Eğitim
    # ============================

    "education_level": text_first(df_raw, "education_level"),
    "main_university": text_first(df_raw, "main_university"),
    "main_field_of_study": text_first(df_raw, "main_field_of_study"),
    "degree": text_first(df_raw, "degree"),

    # ============================
    # Meslek
    # ============================

    "primary_occupation": text_first(df_raw, "primary_occupation"),
    "occupation_category": text_first(df_raw, "occupation_category"),
    "military_background": raw_first(df_raw, "military_background"),
    "academic_background": raw_first(df_raw, "academic_background"),
    "legal_background": raw_first(df_raw, "legal_background"),
    "business_background": raw_first(df_raw, "business_background"),
    "civil_service_background": raw_first(df_raw, "civil_service_background"),

    # ============================
    # Parti
    # ============================

    "party_id": text_first(df_raw, "canonical_party_id", "party_id"),
    "party_name": text_first(df_raw, "party_name"),
    "party_family": text_first(df_raw, "parlgov_family", "party_family_broad", "party_family_detailed"),

    # ============================
    # İdeoloji
    # ============================

    "left_right_score": numeric_first(df_raw, "left_right_score_0_10"),
    "ideology_label": text_first(df_raw, "ideology_label_v4"),
    "ideology_year": numeric_first(df_raw, "ideology_year"),
    "ideology_source": text_first(df_raw, "ideology_source"),
    "ideology_comparable": raw_first(df_raw, "ideology_comparable"),

    # ============================
    # Seçilme yöntemi
    # ============================

    "selection_method": text_first(df_raw, "actual_selection_method_v3", "selection_method"),

    # ============================
    # Seçim
    # ============================

    "election_id": text_first(df_raw, "election_id"),
    "election_date": raw_first(df_raw, "election_date_decisive_v3", "election_date"),
    "election_round": numeric_first(df_raw, "election_rounds_v3", "election_round"),
    "votes_received": numeric_first(df_raw, "votes_received_verified_v3", "votes_received"),
    "vote_share": numeric_first(df_raw, "vote_share_verified_v3", "vote_share"),
    "runner_up_name": text_first(df_raw, "runner_up_name_v3"),
    "runner_up_votes": numeric_first(df_raw, "runner_up_votes_v3"),
    "runner_up_vote_share": numeric_first(df_raw, "runner_up_vote_share_verified_v3", "runner_up_vote_share"),
    "turnout": numeric_first(df_raw, "turnout_verified_v3", "turnout"),
    "reelection": raw_first(df_raw, "reelection"),

    # ============================
    # Zaman
    # ============================

    "decade": numeric_first(df_raw, "decade"),
    "era": text_first(df_raw, "era"),

    # ============================
    # Verification
    # ============================

    "leader_verification_status": text_first(df_raw, "leader_verification_status_v4", "v2_verification_status", "verification_status"),
    "election_verification_status": text_first(df_raw, "election_verification_status_v3"),

    # ============================
    # Kaynaklar
    # ============================

    "term_source_url": text_first(df_raw, "term_source_url"),
    "leader_source_url": text_first(df_raw, "leader_enrichment_source_url_v4", "leader_enrichment_source_url"),
    "election_source_url": text_first(df_raw, "election_source_url_v3", "election_source_url")
})""")

# Cell 4: Derived Columns
add_code_cell("""df["winning_margin"] = df["vote_share"] - df["runner_up_vote_share"]
df["directly_elected"] = df["selection_method"].eq("DIRECT_POPULAR_VOTE")
df["year"] = df["term_start"].dt.year
calculated_decade = (df["year"] // 10) * 10
df["decade"] = df["decade"].combine_first(calculated_decade)

def assign_era(year):
    if pd.isna(year):
        return pd.NA
    if 1926 <= year <= 1945:
        return "1926-1945"
    elif 1946 <= year <= 1969:
        return "1946-1969"
    elif 1970 <= year <= 1989:
        return "1970-1989"
    elif 1990 <= year <= 2009:
        return "1990-2009"
    elif 2010 <= year <= 2026:
        return "2010-2026"
    return pd.NA

calculated_era = df["year"].apply(assign_era)
df["era"] = df["era"].combine_first(calculated_era)

numeric_cols = [
    "birth_year", "age_at_term_start", "days_in_office", "term_length_years",
    "term_number", "left_right_score", "election_round", "votes_received",
    "vote_share", "runner_up_votes", "runner_up_vote_share", "winning_margin",
    "turnout", "year", "decade"
]

for col in numeric_cols:
    if col in df.columns:
        df[col] = pd.to_numeric(df[col], errors="coerce")""")


# Cell 5: Duplicate Term Check
add_code_cell("""duplicate_terms = df["term_id"].duplicated().sum()
print("Duplicate term_id:", duplicate_terms)""")

# Cell 6: Missingness Report
add_code_cell("""missing = df.isna().mean().mul(100).sort_values(ascending=False)
print("age_at_term_start missing %:", missing.get("age_at_term_start", 100))
print("ideology_label missing %:", missing.get("ideology_label", 100))
print("leader_verification_status missing %:", missing.get("leader_verification_status", 100))
print("runner_up_name missing %:", missing.get("runner_up_name", 100))
print("party_family missing %:", missing.get("party_family", 100))
print("left_right_score missing %:", missing.get("left_right_score", 100))""")

# Cell 7: Direct Election Coverage
add_code_cell("""df_direct = df[df["directly_elected"] == True].copy()
direct_election_columns = [
    "votes_received", "vote_share", "runner_up_name", "runner_up_votes",
    "runner_up_vote_share", "turnout", "election_source_url", "election_verification_status"
]
direct_missing = df_direct[direct_election_columns].isna().mean().mul(100)
print("Doğrudan seçim sayısı:", len(df_direct))
print("Direct election vote_share coverage %:", 100 - direct_missing.get("vote_share", 100))
print("Direct election runner_up_name coverage %:", 100 - direct_missing.get("runner_up_name", 100))
print("Direct election turnout coverage %:", 100 - direct_missing.get("turnout", 100))
print("Direct election election_verification_status coverage %:", 100 - direct_missing.get("election_verification_status", 100))""")

# Cell 8: Overwrite analysis_master
add_code_cell("""import os
os.makedirs("../analysis/data", exist_ok=True)
output_path = "../analysis/data/analysis_master.csv"
df.to_csv(output_path, index=False)
print("Yeni analysis_master shape:", df.shape)""")

# Cell 9: Leaders Analysis
add_code_cell("""leader_cols = [
    "leader_id", "leader_name", "birth_date", "birth_year", "gender",
    "education_level", "main_university", "main_field_of_study", "degree",
    "primary_occupation", "occupation_category", "military_background",
    "academic_background", "legal_background", "business_background",
    "leader_verification_status", "leader_source_url"
]
leaders_df = df.sort_values(by=["leader_id", "term_start"])
# Group by leader_id and take the first valid value for each column
leaders_analysis = leaders_df.groupby("leader_id", as_index=False)[leader_cols].first()
leaders_analysis.to_csv("../analysis/data/leaders_analysis.csv", index=False)""")


# Cell 10: Elections Analysis
add_code_cell("""election_cols = [
    "election_id", "leader_id", "leader_name", "country", "election_date",
    "selection_method", "votes_received", "vote_share", "runner_up_name",
    "runner_up_votes", "runner_up_vote_share", "winning_margin", "turnout",
    "reelection", "election_verification_status", "election_source_url"
]
elections_df = df.dropna(subset=["election_id"]).sort_values(by=["election_id", "term_start"])
elections_analysis = elections_df.drop_duplicates(subset=["election_id"])[election_cols]
elections_analysis.to_csv("../analysis/data/elections_analysis.csv", index=False)""")


# Cell 11: Ideology Analysis
add_code_cell("""ideology_cols = [
    "leader_id", "leader_name", "country", "term_start", "party_name",
    "party_family", "left_right_score", "ideology_label", "ideology_year",
    "ideology_source"
]
ideology_analysis = df[df["ideology_comparable"] == True][ideology_cols]
ideology_analysis.to_csv("../analysis/data/ideology_analysis.csv", index=False)""")


# Cell 12: Coverage Report
add_code_cell("""os.makedirs("../analysis/outputs/tables", exist_ok=True)
coverage_df = pd.DataFrame({
    "column": df.columns,
    "non_null": df.notna().sum(),
    "missing": df.isna().sum(),
    "coverage_percent": df.notna().mean() * 100
}).reset_index(drop=True)
coverage_df.to_csv("../analysis/outputs/tables/data_coverage_before_eda.csv", index=False)""")

# Cell 13: Setup Validation
add_code_cell("""os.makedirs("../analysis/outputs/reports", exist_ok=True)
validation_issues = []

def add_issue(issue_type, count):
    if count > 0:
        validation_issues.append({"issue": issue_type, "count": count})

add_issue("term_start > term_end", (df["term_start"] > df["term_end"]).sum())
add_issue("age_at_term_start < 18", (df["age_at_term_start"] < 18).sum())
add_issue("age_at_term_start > 100", (df["age_at_term_start"] > 100).sum())
add_issue("vote_share < 0", (df["vote_share"] < 0).sum())
add_issue("vote_share > 100", (df["vote_share"] > 100).sum())
add_issue("runner_up_vote_share < 0", (df["runner_up_vote_share"] < 0).sum())
add_issue("runner_up_vote_share > 100", (df["runner_up_vote_share"] > 100).sum())
add_issue("turnout < 0", (df["turnout"] < 0).sum())
add_issue("turnout > 100", (df["turnout"] > 100).sum())
add_issue("winning_margin < 0", (df["winning_margin"] < 0).sum())
add_issue("left_right_score < 0", (df["left_right_score"] < 0).sum())
add_issue("left_right_score > 10", (df["left_right_score"] > 10).sum())
add_issue("duplicate term_id", df["term_id"].duplicated().sum())

val_df = pd.DataFrame(validation_issues)
if val_df.empty:
    val_df = pd.DataFrame(columns=["issue", "count"])
    
val_df.to_csv("../analysis/outputs/reports/setup_validation.csv", index=False)
print("Setup validation issue count:", val_df['count'].sum() if not val_df.empty else 0)""")

nb_json = {
    "cells": cells_data,
    "metadata": {
        "kernelspec": {
            "display_name": "Python 3",
            "language": "python",
            "name": "python3"
        },
        "language_info": {
            "codemirror_mode": {
                "name": "ipython",
                "version": 3
            },
            "file_extension": ".py",
            "mimetype": "text/x-python",
            "name": "python",
            "nbconvert_exporter": "python",
            "pygments_lexer": "ipython3",
            "version": "3.8.5"
        }
    },
    "nbformat": 4,
    "nbformat_minor": 4
}

with open("notebooks/08_analysis_setup.ipynb", "w") as f:
    json.dump(nb_json, f, indent=2)

print("Notebook 'notebooks/08_analysis_setup.ipynb' generated successfully.")

with open("notebooks/run_setup.py", "w") as f:
    for cell in cells_data:
        f.write("".join(cell["source"]) + "\n\n")

print("Created 'notebooks/run_setup.py'. Running it now...")
result = subprocess.run(["python3", "run_setup.py"], cwd="notebooks", capture_output=True, text=True)
if result.returncode != 0:
    print("Execution failed!")
    print(result.stderr)
else:
    print("Execution successful!")
    print(result.stdout)

