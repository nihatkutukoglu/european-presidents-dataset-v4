# European Presidents Dataset — Analysis

## Ana veri seti

Canonical kaynak `data/processed/european_presidential_terms_1926_2026.csv` dosyasıdır.

## Analiz birimi

Temel analiz birimimiz **1 satır = 1 cumhurbaşkanlığı görev dönemi (term)** kuralına dayanmaktadır.

## Analiz tablosu

`analysis/data/analysis_master.csv` tüm analizlerin tek girdisidir. Lider, doğrudan seçim, seçim ve ideoloji alt kümeleri `09_complete_analysis.ipynb` içinde çalışma zamanında oluşturulur; ayrı türetilmiş CSV dosyaları tutulmaz.

## Notebook sırası

1. `notebooks/08_analysis_setup.ipynb` — canonical veri setini yükler, doğrulanmış kolonları önceliklendirir, türleri düzenler, doğrular ve `analysis_master.csv` üretir.
2. `notebooks/09_complete_analysis.ipynb` — EDA ve bütün tematik/istatistiksel analizleri tek yerde yürütür.
3. `notebooks/10_machine_learning_decision_trees.ipynb` — bağımsız çalışan isteğe bağlı K-Means/PCA keşfini yürütür. Dosya adı geçmişten kalmadır; mevcut yöntem karar ağacı değil, denetimsiz kümelemedir.

## Doğrulanmış Kolonların Neden Tercih Edildiği
Veri kalitesini en üst düzeyde tutmak için, V3/V4 iterasyonlarında doğrulanmış (`_verified_v3` vb.) kolonlar, eski ham kolonlara önceliklendirilmiştir.

## Acting/interim kayıtları
Vekaleten görev yapan veya geçici liderler analiz ana tablosunda tutulmaktadır. `term_sequence_all`, aynı liderin aynı devlet içindeki tüm kayıtlarını başlangıç tarihine göre sıralar. `term_number` ise yalnız normal (acting=False ve interim=False) görev kayıtlarını 1'den başlayarak sıralar; vekâlet/geçici kayıtlarında boş bırakılır ve normal dönem sırasını bozmaz.

## Biyografi ve vatandaşlık kuralı
`birth_date`, yalnız Wikidata gün hassasiyetinde tarih sağladığında doldurulur; yalnız yıl biliniyorsa sahte bir 1 Ocak tarihi üretilmez. `nationality`, Wikidata `country of citizenship` değerlerinin İngilizce etiketlerini noktalı virgülle birleştirir. Çoklu ve tarihsel vatandaşlıklar korunur; görev yapılan `country` alanından türetilmez. `place_of_birth`, Wikidata doğum yeri etiketini tarihsel ülkeyi güncel ülkeye çevirmeden saklar.

`verification_status=VERIFIED`, Wikidata doğum yılının veri setindeki mevcut doğum yılıyla uyuştuğunu; `SINGLE_SOURCE`, eşleşmenin mevcut yılla çapraz doğrulanamadığını; `CONFLICTING`, yılların çeliştiğini ve tarihin aktarılmadığını belirtir.

## Civil Service Kuralı
`civil_service_background`, açık meslek ifadelerinden yeniden üretilebilir. Yalnız `civil servant`, `diplomat`, `public administrator`, `government official`, `prosecutor`, `state administrator` veya `ministry official` ifadeleri olumlu sayılır. Siyasetçi, cumhurbaşkanı, başbakan veya milletvekili olmak tek başına olumlu sayılmaz.

## Bazı Analizlerde Filtre Uygulanacağı
...seçim veya tam dönem analizleri gibi spesifik konularda bu liderler filtrelenerek devre dışı bırakılacaktır.

## Ideology_comparable Değişkeninin Önemi
İdeolojik skorların kıyaslanabilir olup olmadığını gösteren bu değişken, yanlıştan ve elmalarla armutları toplamaktan kaçınmak için kritiktir. Yalnızca `ideology_comparable == True` olan kayıtlarla ideolojik analiz yapılacaktır.

## Korelasyonun Nedensellik Olmadığı
Tüm istatistiksel ve korelasyon analizlerinde, nedensellik iddia edilmeyecek, yalnızca bağıntılar raporlanacaktır.

## Veri Kaynakları ve Verification Alanlarının Korunması
Şeffaflık amacıyla kaynak URL'ler ve doğrulama durumları veri setinde son ana kadar tutulacaktır.
