# V4 Data Dictionary — Yeni/Kritik Alanlar

- `education_level`: eğitimin standardize seviyesi; üniversite bitirmeyenleri de açıkça sınıflandırır.
- `main_university`: doğrulanmış/kurallı ana yükseköğretim kurumu; uygulanmıyorsa boş olabilir.
- `main_field_of_study`: ana eğitim alanı.
- `degree`: tamamlanmış derece yeterince güvenliyse; belirsizse boş.
- `primary_occupation`: cumhurbaşkanlığı öncesi baskın mesleki arka plan.
- `education_category`, `occupation_category`: V4 standardizasyonları.
- `leader_enrichment_source_v4`, `leader_enrichment_source_url_v4`, `leader_verification_status_v4`: V4 provenance.
- `ideology_label_v4`: sayısal skor yoksa bile metodolojik olarak güvenli yorum etiketi.
- `ideology_numeric_available_v4`: V4 ideoloji etiketinin source-backed sayısal skora dayanıp dayanmadığı.
- `ideology_method_v4`: etiket üretim yöntemi; kaynak-backed skor / parti ailesi / bağımsız / non-comparable.
- `parlgov_match_method_v4`: ParlGov eşleştirme yöntemi.

V3 seçim alanları (`votes_received_verified_v3`, `vote_share_verified_v3`, `runner_up_*_v3`, `turnout_verified_v3`, vb.) aynen korunur.
