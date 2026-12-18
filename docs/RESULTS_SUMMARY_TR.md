# European Presidents Dataset — Final Sonuç ve Kalite Özeti

Canonical veri seti, doğrulanmış seçim katmanını lider biyografisi, eğitim, meslek, parti/ideoloji ve tarihsel makam bilgileriyle birleştirir. Eksik veya çelişkili değerler tahmin edilmemiştir.

## Boyut

- Görev dönemi satırı: **328**
- Kolon: **110**
- Benzersiz lider: **314**
- Ülke/tarihsel devlet etiketi: **61**
- Duplicate `term_id`: **0**

## Final coverage

- `birth_year`: **%99,7**
- `birth_date`: **%96,0**
- `gender`: **%100,0**
- `education_level`: **%100,0**
- `main_university`: **%61,6**
- `main_field_of_study`: **%95,1**
- `degree`: **%67,7**
- `primary_occupation`: **%100,0**
- `civil_service_background`: **%100,0**
- `place_of_birth`: **%99,4**
- `nationality`: **%99,1**
- `office_title`: **%100,0**
- `ideology_label_v4`: **%100,0**
- Source-backed `left_right_score_0_10`: **%30,2**

## Lider doğrulama durumları

- `ACADEMIC_MATCH`: **8**
- `CONFLICTING`: **2**
- `CURATED_REVIEWED`: **150**
- `REVIEW_RECOMMENDED`: **3**
- `V2_RETAINED_HIGH_CONFIDENCE`: **90**
- `WEB_RESEARCHED`: **61**

## Metodolojik notlar

- `ideology_label_v4` alanının tam olması, sayısal ideoloji kapsamının tam olduğu anlamına gelmez.
- Otoriter veya tek-partili tarihsel bağlamlara zorla klasik çok-partili sol–sağ skoru verilmez.
- Üniversite ve derece alanları, bitirme durumu doğrulanamadığında bilinçli olarak boş tutulur.
- `CURATED_REVIEWED` kayıtları analiz için kodlanmıştır; akademik yayın öncesinde ikinci satır-bazlı kontrol önerilir.
- Seçim sonuçları sadece uygulanabilir ve güvenilir kaynak bulunduğu ölçüde tutulur.

## Ana çıktılar

- Canonical dataset: `data/processed/european_presidential_terms_1926_2026.csv`
- Analysis master: `analysis/data/analysis_master.csv`
- Notebooklar: `notebooks/08_analysis_setup.ipynb`, `notebooks/09_complete_analysis.ipynb`
