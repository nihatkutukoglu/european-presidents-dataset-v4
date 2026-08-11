# European Presidents Dataset V4 — Son Zenginleştirme Özeti

V4, V3 seçim zenginleştirmesinin üzerine lider biyografisi, eğitim, meslek ve ideoloji yorum katmanını ekler. V3'te dolu olan alanlar korunmuş; V4 yalnızca boş alanları doldurmuş ve yeni provenance/quality kolonları eklemiştir.

## Boyut
- Görev dönemi satırı: **328**
- Benzersiz lider: **314**
- Yeni V4 lider zenginleştirmesi: **224 lider**
- Duplicate term_id: **0**

## V3 → V4 coverage
- birth_year: **27.4% → 99.7%**
- gender: **29.6% → 100.0%**
- education_level: **29.6% → 100.0%**
- main_university: **0.0% → 61.6%**
- main_field_of_study: **29.6% → 95.1%**
- degree: **8.2% → 67.7%**
- primary_occupation: **29.6% → 100.0%**
- party_family_broad: **75.6% → 75.6%**
- source-backed numeric left/right: **24.4% → 30.2%**
- ideology_label_v4: **100.0%** (not the same as numeric ideology coverage)

## Quality scores
- Structural quality: **100.0/100**
- Core content coverage: **100.0/100**
- Strict content completeness: **81.1/100**
- Source quality: **56.4/100**
- Overall: **80.6/100**

## Verification status counts (leader-level)
- ACADEMIC_MATCH: **8**
- CONFLICTING: **2**
- CURATED_REVIEWED: **150**
- REVIEW_RECOMMENDED: **3**
- V2_RETAINED_HIGH_CONFIDENCE: **90**
- WEB_RESEARCHED: **61**

## Metodolojik notlar
- `ideology_label_v4` %100 doludur fakat bu **%100 sayısal ideoloji** anlamına gelmez. Sayısal skor yalnızca CHES/ParlGov gibi kaynak-backed değer olduğunda kullanılır; diğer satırlar parti ailesi, bağımsızlık veya `non-comparable` etiketiyle açıklanır.
- Otoriter/tek-parti tarihsel bağlamlarda klasik çok-partili sol-sağ skoru zorla üretilmez.
- Üniversite/degree alanları, liderin üniversite bitirmediği veya diploması doğrulanamadığı durumlarda bilinçli olarak boş kalabilir. `education_level` bu nedenle daha doğru coverage metriğidir.
- Recep Tayyip Erdoğan eğitim kaydı `CONFLICTING`; derece alanı kasıtlı boş. Hashim Thaçi'nin lisans alanı kaynak farklılığı nedeniyle `CONFLICTING`.
- `CURATED_REVIEWED` satırlar analiz için kodlandı, ancak akademik yayın öncesinde satır bazlı ikinci kaynak doğrulaması önerilir.
- `remaining_manual_review.csv` yayın öncesi son insan kontrol listesidir.

## Ana V4 dosyaları
- `data/processed/european_presidential_terms_1926_2026_v4.csv`
- `data/processed/leaders_enriched_v4.csv`
- `data/research_v4/leader_enrichment_v4.csv`
- `data/research_v4/party_manual_parlgov_matches_v4.csv`
- `data/audit_v4/coverage_v3_to_v4.csv`
- `data/audit_v4/remaining_manual_review.csv`
- `data/audit_v4/quality_summary_v4.csv`
