import pandas as pd
import numpy as np

def prepare_analysis_dataframe(df_raw):
    df = df_raw.copy()
    
    # 6. KOLON SEÇİM PRENSİBİ (Prioritize verified columns)
    def prioritize_column(new_col, old_col):
        if new_col in df.columns and old_col in df.columns:
            return df[new_col].combine_first(df[old_col])
        elif new_col in df.columns:
            return df[new_col]
        elif old_col in df.columns:
            return df[old_col]
        else:
            return pd.Series(index=df.index, dtype='object')
            
    # Example priorizations based on standard V3/V4 patterns
    vote_share = prioritize_column('vote_share_verified_v3', 'vote_share')
    votes_received = prioritize_column('votes_received_verified_v3', 'votes_received')
    runner_up_name = prioritize_column('runner_up_name_verified_v3', 'runner_up_name')
    runner_up_votes = prioritize_column('runner_up_votes_verified_v3', 'runner_up_votes')
    runner_up_vote_share = prioritize_column('runner_up_vote_share_verified_v3', 'runner_up_vote_share')
    winning_margin = prioritize_column('winning_margin_verified_v3', 'winning_margin')
    turnout = prioritize_column('turnout_verified_v3', 'turnout')
    selection_method = prioritize_column('selection_method_verified_v3', 'selection_method')
    
    # Target columns
    target_columns = [
        "term_id", "leader_id", "leader_name", "country_id", "country", "office_title",
        "term_start", "term_end", "days_in_office", "term_length_years", "term_number",
        "acting", "interim",
        "birth_date", "birth_year", "age_at_term_start", "gender", "place_of_birth", "nationality",
        "education_level", "main_university", "main_field_of_study", "degree",
        "primary_occupation", "occupation_category", "military_background", "academic_background",
        "legal_background", "business_background", "civil_service_background",
        "party_id", "party_name", "party_family",
        "left_right_score", "ideology_label", "ideology_year", "ideology_source", "ideology_comparable",
        "selection_method", "directly_elected",
        "election_id", "election_date", "election_round", "votes_received", "vote_share",
        "runner_up_name", "runner_up_votes", "runner_up_vote_share", "winning_margin", "turnout", "reelection",
        "year", "decade", "era",
        "leader_verification_status", "election_verification_status",
        "term_source_url", "leader_source_url", "election_source_url"
    ]
    
    # Assign prioritized columns back
    df['vote_share'] = vote_share
    df['votes_received'] = votes_received
    df['runner_up_name'] = runner_up_name
    df['runner_up_votes'] = runner_up_votes
    df['runner_up_vote_share'] = runner_up_vote_share
    df['winning_margin'] = winning_margin
    df['turnout'] = turnout
    df['selection_method'] = selection_method

    # Add missing columns with pd.NA
    for col in target_columns:
        if col not in df.columns:
            df[col] = pd.NA
            
    # 8. VERİ TİPLERİ
    datetime_cols = ['term_start', 'term_end', 'election_date', 'birth_date']
    for col in datetime_cols:
        df[col] = pd.to_datetime(df[col], errors='coerce')
        
    numeric_cols = [
        'birth_year', 'age_at_term_start', 'days_in_office', 'term_length_years',
        'term_number', 'left_right_score', 'votes_received', 'vote_share',
        'runner_up_votes', 'runner_up_vote_share', 'winning_margin', 'turnout',
        'year', 'decade'
    ]
    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors='coerce')
        
    bool_cols = [
        'acting', 'interim', 'military_background', 'academic_background',
        'legal_background', 'business_background', 'civil_service_background',
        'ideology_comparable', 'directly_elected', 'reelection'
    ]
    
    for col in bool_cols:
        if df[col].notna().any():
            # Replace string representations if necessary, then convert to boolean where possible
            df[col] = df[col].replace({'True': True, 'False': False, '1': True, '0': False, 1: True, 0: False})
            # we keep NaN as NaN, but boolean where true/false
            
    # 9. WINNING MARGIN
    # Eğer hazır doğrulanmış winning_margin yoksa: winning_margin = vote_share - runner_up_vote_share
    margin_calc = df['vote_share'] - df['runner_up_vote_share']
    df['winning_margin'] = df['winning_margin'].combine_first(margin_calc)
    
    # 10. DIRECTLY ELECTED
    # selection_method alanından: DIRECT_POPULAR_VOTE ise directly_elected = True, aksi halde False
    mask_direct = df['selection_method'] == 'DIRECT_POPULAR_VOTE'
    df['directly_elected'] = df['directly_elected'].combine_first(mask_direct.where(df['selection_method'].notna(), pd.NA))

    # 11. ZAMAN DEĞİŞKENLERİ
    df['year'] = df['term_start'].dt.year
    df['decade'] = (df['year'] // 10) * 10
    
    # era üret: 1926-1945, 1946-1969, 1970-1989, 1990-2009, 2010-2026
    def assign_era(year):
        if pd.isna(year):
            return pd.NA
        if 1926 <= year <= 1945:
            return '1926-1945'
        elif 1946 <= year <= 1969:
            return '1946-1969'
        elif 1970 <= year <= 1989:
            return '1970-1989'
        elif 1990 <= year <= 2009:
            return '1990-2009'
        elif 2010 <= year <= 2026:
            return '2010-2026'
        else:
            return pd.NA
            
    df['era'] = df['year'].apply(assign_era)
    
    # Subset to target columns
    df = df[target_columns]
    
    return df
