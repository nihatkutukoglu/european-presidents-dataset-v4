# European Presidents Dataset - Analysis

## Ana Dataset
Projenin ana veri kaynağı `data/processed/european_presidential_terms_1926_2026_v4_1.csv` dosyasıdır.

## Analiz Birimi
Temel analiz birimimiz **1 satır = 1 cumhurbaşkanlığı görev dönemi (term)** kuralına dayanmaktadır.

## Oluşturulan Analysis Tabloları
- `analysis_master.csv`: Tüm analizler için ana tablo.
- `leaders_analysis.csv`: Her lider için tek bir satır içeren tablo (demografik vs).
- `elections_analysis.csv`: Sadece seçim verisi içeren görev dönemleri.
- `ideology_analysis.csv`: Sadece ideoloji karşılaştırması yapılabilen kayıtlar.

## Notebook Sırası
1. `08_analysis_setup.ipynb` - Veri hazırlık ve ortam kurulumu
2. `09_complete_analysis.ipynb` - Tüm EDA, demografi, eğitim, meslek, görev süresi, seçim, parti, ideoloji, zaman, ülke karşılaştırmaları, istatistik ve final bulguları için tek notebook

Eski `09_demographics_eda.ipynb`–`16_final_analysis.ipynb` dosyaları artık aktif analiz akışında kullanılmamaktadır. `08_analysis_setup.ipynb` ayrı tutulur ve analiz hazırlığının tek kaynağı olan `analysis_master.csv` dosyasını üretir.

## Doğrulanmış Kolonların Neden Tercih Edildiği
Veri kalitesini en üst düzeyde tutmak için, V3/V4 iterasyonlarında doğrulanmış (`_verified_v3` vb.) kolonlar, eski ham kolonlara önceliklendirilmiştir.

## Acting/Interim Kayıtlarının Dataset İçinde Tutulduğu
Vekaleten görev yapan veya geçici liderler analiz ana tablosunda tutulmaktadır. `term_sequence_all`, aynı liderin aynı devlet içindeki tüm kayıtlarını başlangıç tarihine göre sıralar. `term_number` ise yalnız normal (acting=False ve interim=False) görev kayıtlarını 1'den başlayarak sıralar; vekâlet/geçici kayıtlarında boş bırakılır ve normal dönem sırasını bozmaz.

## V4.1 Biyografi ve Vatandaşlık Kuralı
`birth_date`, yalnız Wikidata gün hassasiyetinde tarih sağladığında doldurulur; yalnız yıl biliniyorsa sahte bir 1 Ocak tarihi üretilmez. `nationality`, Wikidata `country of citizenship` değerlerinin İngilizce etiketlerini noktalı virgülle birleştirir. Çoklu ve tarihsel vatandaşlıklar korunur; görev yapılan `country` alanından türetilmez. `place_of_birth`, Wikidata doğum yeri etiketini tarihsel ülkeyi güncel ülkeye çevirmeden saklar.

`verification_status=VERIFIED`, Wikidata doğum yılının dataset'teki mevcut doğum yılıyla uyuştuğunu; `SINGLE_SOURCE`, eşleşmenin mevcut yılla çapraz doğrulanamadığını; `CONFLICTING`, yılların çeliştiğini ve tarihin aktarılmadığını belirtir.

## Civil Service Kuralı
`civil_service_background`, `data/research_v4/civil_service_occupation_mapping.csv` içindeki yeniden üretilebilir eşlemeden gelir. Yalnız `civil servant`, `diplomat`, `public administrator`, `government official`, `prosecutor`, `state administrator` veya `ministry official` ifadeleri olumlu sayılır. Siyasetçi, cumhurbaşkanı, başbakan veya milletvekili olmak tek başına olumlu sayılmaz.

## Bazı Analizlerde Filtre Uygulanacağı
...seçim veya tam dönem analizleri gibi spesifik konularda bu liderler filtrelenerek devre dışı bırakılacaktır.

## Ideology_comparable Değişkeninin Önemi
İdeolojik skorların kıyaslanabilir olup olmadığını gösteren bu değişken, yanlıştan ve elmalarla armutları toplamaktan kaçınmak için kritiktir. Yalnızca `ideology_comparable == True` olan kayıtlarla ideolojik analiz yapılacaktır.

## Korelasyonun Nedensellik Olmadığı
Tüm istatistiksel ve korelasyon analizlerinde, nedensellik iddia edilmeyecek, yalnızca bağıntılar raporlanacaktır.

## Veri Kaynakları ve Verification Alanlarının Korunması
Şeffaflık amacıyla kaynak URL'ler ve doğrulama durumları veri setinde son ana kadar tutulacaktır.
