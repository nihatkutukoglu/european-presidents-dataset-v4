# Data Dictionary

This dictionary describes the 110 columns in the canonical dataset, `data/processed/european_presidential_terms_1926_2026.csv`. Empty values mean unavailable, not applicable, insufficiently verified, or intentionally non-comparable; they must not be interpreted as zero.

## Identity and term fields

| Field | Description |
|---|---|
| `term_id` | Unique term-record identifier. |
| `leader_id` | Stable leader identifier. |
| `leader_name` | Standardized leader name. |
| `country_id` | Stable country or historical-state identifier. |
| `country` | Country or historical-state label used for the term. |
| `term_start`, `term_end` | Inclusive term boundary dates where known. |
| `days_in_office` | Duration in days. |
| `term_number` | Sequence among substantive terms for the same leader/state; acting or interim records are blank. |
| `acting`, `interim` | Flags for acting or interim service. |
| `term_length_years` | Duration expressed in years. |
| `office_title` | Historically appropriate title of the office. |
| `term_sequence_all` | Chronological sequence including acting and interim records. |

## Biography, education, and occupation

| Field | Description |
|---|---|
| `age_at_term_start` | Original age at the start of the term. |
| `age_at_term_start_approx` | Approximate/enriched age at term start when available. |
| `birth_year` | Birth year. |
| `birth_date` | Exact birth date only when day-level precision is supported. |
| `gender` | Standardized gender category in the source data. |
| `place_of_birth` | Source-reported place of birth. |
| `nationality` | Source-reported citizenship value(s), including historical or multiple values. |
| `education_level` | Standardized highest education level. |
| `main_university` | Main verified higher-education institution. |
| `main_field_of_study` | Main field of study. |
| `degree` | Verified completed degree; blank where completion is uncertain. |
| `education_category` | Broader education grouping. |
| `primary_occupation` | Dominant occupation before the presidency. |
| `occupation_category` | Broader occupation grouping. |
| `military_background` | Military-career indicator. |
| `academic_background` | Academic-career indicator. |
| `legal_background` | Legal-career indicator. |
| `business_background` | Business-career indicator. |
| `civil_service_background` | Explicit civil-service-career indicator. |

## Party and ideology

| Field | Description |
|---|---|
| `party_id` | Original party identifier. |
| `canonical_party_id` | Cross-source canonical party identifier. |
| `party_name` | Party name associated with the term. |
| `party_family_broad` | Broad party-family classification. |
| `party_family_detailed` | Detailed party-family classification. |
| `parlgov_family` | ParlGov-aligned party family. |
| `parlgov_party_id` | ParlGov party identifier. |
| `parlgov_match_method_v4` | Method used for the reviewed ParlGov match. |
| `left_right_score_raw` | Original numeric ideology score. |
| `left_right_scale_raw` | Scale used by the original score. |
| `left_right_score_0_10` | Source-backed score normalized to 0–10. |
| `ideology_source` | Source name for the numeric ideology measure. |
| `ideology_source_url` | URL for the numeric ideology source. |
| `ideology_year` | Reference year of the ideology observation. |
| `ideology_comparable` | Whether numeric comparison is methodologically appropriate. |
| `ideology_temporal_resolution` | Temporal precision of the ideology match. |
| `ideology_match_distance_years` | Distance between the term and matched ideology year. |
| `ideology_label_v4` | Reviewed descriptive ideology label. |
| `ideology_numeric_available_v4` | Whether that label is backed by a numeric score. |
| `ideology_method_v4` | Rule or source used to assign the label. |
| `leader_ideology_global` | Leader-level global ideology label. |
| `leader_ideology_global_position` | Leader-level global ideological position. |
| `leader_ideology_global_source_url` | Source URL for the global leader classification. |

## Selection and election fields

| Field | Description |
|---|---|
| `selection_method` | Original selection-method classification. |
| `directly_elected` | Original direct-election indicator. |
| `election_id` | Election identifier linked to the term. |
| `election_date` | Original election date. |
| `election_round` | Original election-round value. |
| `votes_received` | Original winner vote count. |
| `vote_share` | Original winner vote share. |
| `runner_up_vote_share` | Original runner-up vote share. |
| `winning_margin` | Original winner-minus-runner-up share. |
| `turnout` | Original turnout percentage. |
| `reelection` | Reelection indicator. |
| `actual_selection_method_v3` | Research-verified method by which the officeholder was selected. |
| `entry_method_v3` | How the leader entered the office represented by the row. |
| `direct_classification_verified_v3` | Whether direct-election status was explicitly reviewed. |
| `election_mapping_status_v3` | Election mapping or reclassification status. |
| `election_date_first_round_v3` | Verified first-round date. |
| `election_date_decisive_v3` | Verified date of the decisive round or event. |
| `election_rounds_v3` | Verified number of represented rounds. |
| `votes_received_verified_v3` | Verified winner votes under the stated result basis. |
| `vote_share_verified_v3` | Verified winner share under the stated basis. |
| `runner_up_name_v3` | Verified second-place candidate or option. |
| `runner_up_type_v3` | Runner-up type, such as candidate or against. |
| `runner_up_votes_v3` | Verified runner-up votes. |
| `runner_up_vote_share_verified_v3` | Verified runner-up share. |
| `turnout_verified_v3` | Verified turnout for the decisive event. |
| `result_basis_v3` | Interpretation basis for winner/runner-up figures. |
| `vote_share_basis_v3` | Denominator convention for vote shares. |
| `election_source_name_v3` | Human-readable election source. |
| `election_source_url_v3` | Election source URL. |
| `source_tier_v3` | Election-source quality tier. |
| `election_verification_status_v3` | Election verification status and caveat level. |
| `retrieved_at_v3` | Election-source retrieval timestamp. |
| `election_verification_notes_v3` | Election mapping and source caveats. |
| `v2_fields_changed_v3` | Legacy fields materially changed by V3 verification. |

## Time and analysis groupings

| Field | Description |
|---|---|
| `decade` | Decade of the term start. |
| `era` | Project-defined historical period. |
| `age_group_at_term_start` | Grouped age at term start. |

## Sources, matching, and quality

| Field | Description |
|---|---|
| `source_count` | Original count of supporting sources. |
| `source_count_v2` | V2 source count. |
| `verification_status` | Original verification status. |
| `v2_verification_status` | V2 verification status. |
| `term_source_url` | Source URL for term dates or officeholding. |
| `election_source_url` | Original election source URL. |
| `leader_enrichment_source` | Original leader-enrichment source name. |
| `leader_enrichment_source_url` | Original leader-enrichment source URL. |
| `leader_match_method` | Method used to match the leader to enrichment data. |
| `leader_match_score` | Match-confidence score. |
| `leader_enrichment_source_v4` | V4 leader-enrichment source name. |
| `leader_enrichment_source_url_v4` | V4 leader-enrichment source URL. |
| `leader_enrichment_source_type_v4` | V4 source-type classification. |
| `leader_verification_status_v4` | Final leader-level verification status. |
| `leader_enrichment_notes_v4` | Notes and caveats for leader enrichment. |
| `education_source_url_v4` | Source URL for education data. |
| `occupation_source_url_v4` | Source URL for occupation data. |
