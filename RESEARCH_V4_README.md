# European Presidents Dataset V4

1926–2026 Avrupa cumhurbaşkanları projesinin seçim + lider özgeçmişi + eğitim + meslek + parti/ideoloji zenginleştirilmiş sürümüdür.

V4, V3 dosyalarını korur ve yeni `*_v4` çıktıları ekler. Ham/V3 veriler overwrite edilmemiştir.

## Kaynak yaklaşımı
- Lider altyapısı: PLAD/Cursus Honorum ve V4 kaynak taraması/curated historical crosswalk. PLAD veri sayfası lider eğitimi ve kariyerine ilişkin manuel derlemeleri ve kaynak yaklaşımını açıklar.
- Parti/ideoloji: ParlGov ve CHES. Sayısal ideoloji yalnızca kaynakta mevcut olduğunda tutulur.
- Seçim sonuçları: V3'te doğrulanmış seçim katmanı korunmuştur.

## Güven seviyeleri
`ACADEMIC_MATCH`, `WEB_RESEARCHED`, `V2_RETAINED_HIGH_CONFIDENCE`, `CURATED_REVIEWED`, `CONFLICTING`, `REVIEW_RECOMMENDED`.

`CURATED_REVIEWED` = veri analizi için standartlaştırılmış tarihsel coding; yayın öncesi ikinci satır-bazlı kaynak kontrolü tavsiye edilir.

## V4.1 tamamlama katmanı

V4 korunmuş, tamamlanan çıktı `data/processed/european_presidential_terms_1926_2026_v4_1.csv` olarak yazılmıştır. Lider biyografileri önce Wikidata'dan toplu sorgulanmış; ad varyantları yalnız gözden geçirilmiş QID eşlemeleriyle tamamlanmıştır. Gün hassasiyeti olmayan doğum tarihleri boş bırakılır. Vatandaşlık `country of citizenship` değerlerinden gelir, çoklu/tarihsel değerler korunur ve görev ülkesi alanından türetilmez.

`term_sequence_all` aynı lider/devlet içindeki acting/interim dahil bütün kayıtların kronolojik sırasıdır. `term_number` yalnız esas görev kayıtlarını sıralar; acting/interim kayıtları boş bırakılır ve esas dönem sırasını bozmaz.

Civil-service bayrağı `data/research_v4/civil_service_occupation_mapping.csv` dosyasındaki açık meslek ifadelerinden yeniden üretilebilir. Makam adları tarihsel devlet ve kurum farklarını koruyan açık kurallarla üretilmiştir; Sovyetler Birliği, Doğu Almanya, Yugoslavya ve diğer halk cumhuriyetleri tek tip `President` olarak kodlanmamıştır.
