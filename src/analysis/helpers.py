import pandas as pd

def coverage_table(df):
    coverage = []
    for col in df.columns:
        non_null = df[col].notna().sum()
        missing = df[col].isna().sum()
        coverage_percent = (non_null / len(df)) * 100 if len(df) > 0 else 0
        coverage.append({
            'column': col,
            'non_null': non_null,
            'missing': missing,
            'coverage_percent': round(coverage_percent, 2)
        })
    return pd.DataFrame(coverage)

def dataset_summary(df):
    return {
        'rows': len(df),
        'columns': len(df.columns),
        'unique_leaders': df['leader_id'].nunique() if 'leader_id' in df.columns else 0,
        'unique_countries': df['country'].nunique() if 'country' in df.columns else (df['country_id'].nunique() if 'country_id' in df.columns else 0),
        'unique_terms': df['term_id'].nunique() if 'term_id' in df.columns else 0,
    }
