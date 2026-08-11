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
