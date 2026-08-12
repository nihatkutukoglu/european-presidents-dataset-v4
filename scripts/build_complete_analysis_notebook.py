"""Build the consolidated, analysis-ready notebook skeleton requested for V4.1."""

from __future__ import annotations

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "notebooks/09_complete_analysis.ipynb"


def markdown(source: str, cell_id: str) -> dict:
    return {
        "cell_type": "markdown",
        "id": cell_id,
        "metadata": {},
        "source": source.splitlines(keepends=True),
    }


def code(source: str, cell_id: str) -> dict:
    return {
        "cell_type": "code",
        "execution_count": None,
        "id": cell_id,
        "metadata": {},
        "outputs": [],
        "source": source.splitlines(keepends=True),
    }


TITLE = """# European Presidents Dataset
## Complete Exploratory & Statistical Analysis

### Avrupa Cumhurbaşkanları: 1926–2026

Bu notebook, 1926–2026 döneminde Avrupa'da görev yapmış cumhurbaşkanlarının demografik, eğitimsel, mesleki, siyasi ve seçim özelliklerini kapsamlı biçimde incelemektedir.

Analizde kullanılan ana veri seti:

`analysis/data/analysis_master.csv`

### Analiz Birimi

Ana veri setinde:

**1 satır = 1 cumhurbaşkanlığı görev dönemi**

Aynı lider birden fazla görev döneminde bulunduysa birden fazla satırda yer alabilir.

Bu nedenle:

- görev dönemi bazlı analizlerde `term_id`
- kişi bazlı analizlerde `leader_id`
- doğrudan seçim analizlerinde `directly_elected`
- ideoloji analizlerinde `ideology_comparable`

alanları dikkate alınacaktır.

### Metodolojik Not

Bu çalışma gözlemsel bir veri analizi çalışmasıdır.

Korelasyonlar nedensellik olarak yorumlanmayacaktır.

Siyasi ideoloji analizlerinde yalnızca kaynaklandırılmış ve metodolojik olarak karşılaştırılabilir kayıtlar kullanılacaktır.
"""

PLAN = """# Analiz Planı

1. Veri Setinin Yüklenmesi
2. Analiz Öncesi Son Veri Kontrolü
3. Veri Setine Genel Bakış
4. Demografik Analizler
5. Eğitim Analizleri
6. Meslek ve Kariyer Analizleri
7. Görev Süresi Analizleri
8. Seçim ve Oy Analizleri
9. Siyasi Parti Analizleri
10. İdeoloji Analizleri
11. Zaman İçindeki Değişimler
12. Ülke Bazlı Karşılaştırmalar
13. Değişkenler Arası İlişkiler
14. İstatistiksel Analizler
15. Öne Çıkan Bulgular
16. Veri Setinin Sınırlılıkları
17. Genel Sonuç
"""

IMPORTS = """from pathlib import Path
import warnings

import numpy as np
import pandas as pd

import matplotlib.pyplot as plt

from scipy import stats

import statsmodels.api as sm
import statsmodels.formula.api as smf

from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score

warnings.filterwarnings("ignore")

pd.set_option("display.max_columns", 150)
pd.set_option("display.max_rows", 150)
pd.set_option("display.width", 200)
pd.set_option(
    "display.float_format",
    lambda x: f"{x:,.2f}"
)

plt.rcParams["figure.figsize"] = (12, 6)
"""

LOAD_MD = """# 1. Veri Setinin Yüklenmesi

Bu notebookta analiz için `08_analysis_setup.ipynb` tarafından hazırlanmış temiz analiz veri seti kullanılmaktadır.

Kaynak:

`analysis/data/analysis_master.csv`

Bu nedenle ham V4/V4.1 dataset bu notebookta tekrar temizlenmeyecektir.

Tüm veri hazırlama işlemleri 08 numaralı notebookta gerçekleştirilmiştir.
"""

LOAD_CODE = """DATA_PATH = Path(
    "../analysis/data/analysis_master.csv"
)

if not DATA_PATH.exists():
    raise FileNotFoundError(
        f"analysis_master.csv bulunamadı: {DATA_PATH}\\n"
        "Önce 08_analysis_setup.ipynb çalıştırılmalıdır."
    )

df = pd.read_csv(
    DATA_PATH,
    low_memory=False
)

print("Dataset başarıyla yüklendi.")
print(f"Satır sayısı : {df.shape[0]:,}")
print(f"Kolon sayısı : {df.shape[1]:,}")
"""

DATE_CODE = """date_columns = [
    "term_start",
    "term_end",
    "birth_date",
    "election_date"
]

for col in date_columns:
    if col in df.columns:
        df[col] = pd.to_datetime(
            df[col],
            errors="coerce"
        )

print("Tarih kolonları hazır.")
"""

CHECK_MD = """# 2. Analiz Öncesi Son Veri Kontrolü

EDA başlamadan önce veri setinin doğru dosyadan yüklendiği ve temel veri yapısının bozulmadığı kontrol edilmektedir.

Bu bölüm analiz sonucu üretmek için değil, veri bütünlüğünü doğrulamak için kullanılmaktadır.
"""

STRUCTURE_CODE = """print("Shape:", df.shape)

print(
    "Benzersiz term_id:",
    df["term_id"].nunique()
)

print(
    "Benzersiz leader_id:",
    df["leader_id"].nunique()
)

print(
    "Benzersiz country/state:",
    df["country"].nunique()
)

duplicate_term_count = df["term_id"].duplicated().sum()

print(
    "Duplicate term_id:",
    duplicate_term_count
)

if duplicate_term_count != 0:
    raise ValueError(
        f"Analiz durduruldu: {duplicate_term_count} duplicate term_id bulundu."
    )
"""

COMPLETION_CODE = """completion_columns = [
    "birth_date",
    "birth_year",
    "age_at_term_start",
    "place_of_birth",
    "nationality",
    "office_title",
    "term_number",
    "civil_service_background"
]

print(
    "######## SON TAMAMLAMA KONTROLÜ ########\\n"
)

for col in completion_columns:

    if col in df.columns:

        missing_pct = (
            df[col]
            .isna()
            .mean()
            * 100
        )

        filled = (
            df[col]
            .notna()
            .sum()
        )

        print(
            f"{col:30} "
            f"Eksik: %{missing_pct:6.2f} | "
            f"Dolu: {filled}/{len(df)}"
        )

    else:

        print(
            f"{col:30} -> KOLON BULUNAMADI"
        )
"""

EMPTY_CODE = """all_empty_columns = (
    df.columns[
        df.isna().all()
    ]
    .tolist()
)

print("Tamamen boş kolonlar:")

if all_empty_columns:
    print(all_empty_columns)
else:
    print("Tamamen boş kolon bulunmuyor.")
"""

MISSING_CODE = """missing_percentage = (
    df.isna()
    .mean()
    .mul(100)
    .sort_values(
        ascending=False
    )
)

print(
    "##################### "
    "Eksik Değerlerin Yüzdesi "
    "#####################"
)

print(missing_percentage)
"""

DIRECT_CODE = """df_direct = df[
    df["directly_elected"] == True
].copy()

print(
    "Doğrudan halk seçimi kayıtları:",
    len(df_direct)
)

direct_election_columns = [
    "votes_received",
    "vote_share",
    "runner_up_name",
    "runner_up_votes",
    "runner_up_vote_share",
    "winning_margin",
    "turnout",
    "election_source_url",
    "election_verification_status"
]

direct_coverage = (
    df_direct[
        direct_election_columns
    ]
    .notna()
    .mean()
    .mul(100)
    .sort_values(
        ascending=False
    )
)

print(
    "######## DOĞRUDAN SEÇİMLERDE COVERAGE ########"
)

print(direct_coverage)
"""

SUBSETS_CODE = """# Asli görev dönemleri
df_regular = df[
    ~df["acting"].fillna(False)
    & ~df["interim"].fillna(False)
].copy()


# Benzersiz lider analizi gerektiğinde kullanılacak
df_leaders = (
    df
    .sort_values("term_start")
    .drop_duplicates(
        subset="leader_id",
        keep="first"
    )
    .copy()
)


# Doğrudan halk seçimleri
df_direct = df[
    df["directly_elected"] == True
].copy()


# Oy sonucu bulunan doğrudan seçimler
df_elections = df_direct[
    df_direct["vote_share"].notna()
].copy()


# İdeolojik karşılaştırmaya uygun kayıtlar
df_ideology = df[
    df["ideology_comparable"]
    .fillna(False)
].copy()


# Sayısal ideoloji skoru bulunan kayıtlar
df_ideology_numeric = df_ideology[
    df_ideology["left_right_score"]
    .notna()
].copy()


# Yaş analizi yapılabilecek normal dönemler
df_age = df_regular[
    df_regular["age_at_term_start"]
    .notna()
].copy()

print("Tüm görev dönemleri:", len(df))
print("Normal görev dönemleri:", len(df_regular))
print("Benzersiz lider:", df_leaders["leader_id"].nunique())
print("Doğrudan seçimler:", len(df_direct))
print("Oy sonucu bulunan seçimler:", len(df_elections))
print("İdeoloji karşılaştırılabilir:", len(df_ideology))
print("Sayısal ideoloji skoru bulunan:", len(df_ideology_numeric))
print("Yaş analizi yapılabilir kayıt:", len(df_age))
"""

FINAL_TECHNICAL_CODE = """# Son teknik erişim kontrolü
print("df.shape:", df.shape)
print("df.head():")
print(df.head())
print("df.columns.tolist():")
print(df.columns.tolist())

required_dataframes = [
    "df", "df_regular", "df_leaders", "df_direct", "df_elections",
    "df_ideology", "df_ideology_numeric", "df_age"
]

missing_dataframes = [
    name for name in required_dataframes
    if name not in globals()
]

if missing_dataframes:
    raise NameError(
        f"Hazırlanamayan dataframe değişkenleri: {missing_dataframes}"
    )

print("Gerekli tüm dataframe değişkenleri hazır.")
"""

COLUMNS_MD = """# 3. Veri Seti Sütunlarının Açıklamaları

Bu bölümde `analysis_master.csv` içerisinde kullanılan değişkenlerin anlamları açıklanmaktadır.

## Kimlik

| Sütun | Açıklama |
|---|---|
| `term_id` | Her cumhurbaşkanlığı görev döneminin benzersiz kimliği |
| `leader_id` | Liderin benzersiz kimliği |
| `leader_name` | Liderin adı |
| `country_id` | Ülke veya tarihsel devlet kimliği |
| `country` | Görev yapılan ülke veya tarihsel devlet |
| `office_title` | İlgili dönemde kullanılan makam adı |

## Görev Dönemi

| Sütun | Açıklama |
|---|---|
| `term_start` | Görev başlangıç tarihi |
| `term_end` | Görev bitiş tarihi |
| `days_in_office` | Görevde geçirilen gün |
| `term_length_years` | Görev süresi, yıl |
| `term_number` | Liderin ilgili ülkedeki kaçıncı esas görev dönemi |
| `acting` | Vekâleten görev |
| `interim` | Geçici görev |

## Biyografi

| Sütun | Açıklama |
|---|---|
| `birth_date` | Doğum tarihi |
| `birth_year` | Doğum yılı |
| `age_at_term_start` | Göreve başlama yaşı |
| `gender` | Cinsiyet |
| `place_of_birth` | Doğum yeri |
| `nationality` | Kaynaklandırılmış vatandaşlık/milliyet bilgisi |

## Eğitim

| Sütun | Açıklama |
|---|---|
| `education_level` | Eğitim seviyesi |
| `main_university` | Analizde kullanılan ana üniversite |
| `main_field_of_study` | Ana eğitim alanı/bölüm |
| `degree` | Doğrulanmış akademik derece |

## Meslek

| Sütun | Açıklama |
|---|---|
| `primary_occupation` | Temel meslek/kariyer |
| `occupation_category` | Standartlaştırılmış meslek kategorisi |
| `military_background` | Askerî kariyer geçmişi |
| `academic_background` | Akademik kariyer geçmişi |
| `legal_background` | Hukuk kariyeri geçmişi |
| `business_background` | İş dünyası geçmişi |
| `civil_service_background` | Bürokrasi/kamu görevlisi geçmişi |

## Siyasi Parti

| Sütun | Açıklama |
|---|---|
| `party_id` | Parti kimliği |
| `party_name` | Siyasi parti |
| `party_family` | Geniş siyasi parti ailesi |

## İdeoloji

| Sütun | Açıklama |
|---|---|
| `left_right_score` | Kaynaklandırılmış standartlaştırılmış sol-sağ skoru |
| `ideology_label` | İdeoloji kategorisi |
| `ideology_year` | İdeoloji ölçüm yılı |
| `ideology_source` | İdeoloji veri kaynağı |
| `ideology_comparable` | Standart sol-sağ karşılaştırmasına uygunluk |

## Seçim

| Sütun | Açıklama |
|---|---|
| `selection_method` | Makama geliş yöntemi |
| `directly_elected` | Doğrudan halk tarafından seçilme |
| `election_id` | Seçim kimliği |
| `election_date` | Seçim tarihi |
| `election_round` | Seçim turu |
| `votes_received` | Kazanan adayın aldığı oy |
| `vote_share` | Kazanan adayın oy oranı |
| `runner_up_name` | İkinci aday |
| `runner_up_votes` | İkinci adayın oy sayısı |
| `runner_up_vote_share` | İkinci adayın oy oranı |
| `winning_margin` | Kazanan ve ikinci aday arasındaki yüzde puan farkı |
| `turnout` | Seçime katılım oranı |
| `reelection` | Yeniden seçilme durumu |

## Zaman

| Sütun | Açıklama |
|---|---|
| `year` | Görev başlangıç yılı |
| `decade` | Görev başlangıcının ait olduğu on yıl |
| `era` | Analiz için oluşturulmuş tarihsel dönem |

## Veri Kalitesi

| Sütun | Açıklama |
|---|---|
| `leader_verification_status` | Lider verilerinin doğrulama durumu |
| `election_verification_status` | Seçim verilerinin doğrulama durumu |
| `term_source_url` | Görev dönemi kaynağı |
| `leader_source_url` | Lider/biyografi kaynağı |
| `election_source_url` | Seçim sonucu kaynağı |
"""

CAUTIONS_MD = """# Analizlerde Dikkat Edilecek Noktalar

- Veri setinde **1 satır = 1 görev dönemi**dir.
- Aynı lider birden fazla satırda bulunabilir.
- Kişi bazlı analizlerde benzersiz `leader_id` kullanılmalıdır.
- `acting` ve `interim` kayıtları bazı analizlerde dışarıda bırakılacaktır.
- Oy analizi yalnızca uygun doğrudan halk seçimlerinde yapılacaktır.
- Parlamento seçimlerinde kullanılan oylar halk oyu gibi yorumlanmayacaktır.
- Seçim verilerindeki genel eksiklik oranı tüm görev dönemleri üzerinden değerlendirilmemelidir.
- İdeoloji analizlerinde `ideology_comparable = True` filtresi kullanılmalıdır.
- Sayısal ideoloji analizlerinde ayrıca `left_right_score` mevcut olmalıdır.
- Eksik değerler otomatik olarak `0` kabul edilmeyecektir.
- `birth_date` eksik olsa bile `birth_year` veya `age_at_term_start` kullanılabilir.
- Eğitim görülen kurum ile mezun olunan kurum aynı şey olarak kabul edilmemelidir.
- Korelasyon nedensellik anlamına gelmez.
- Tarihsel devletler günümüz devletleriyle otomatik olarak birleştirilmeyecektir.
"""

SECTION_MARKDOWN = [
    """# 4. Demografik Analizler

## 4.1 Göreve Başlama Yaşı

## 4.2 En Genç ve En Yaşlı Liderler

## 4.3 Yaşın Zaman İçindeki Değişimi

## 4.4 Cinsiyet Dağılımı

## 4.5 Dönemlere Göre Demografik Değişim
""",
    """# 5. Eğitim Analizleri

## 5.1 Eğitim Seviyesi

## 5.2 Mezun Olunan / Eğitim Görülen Bölümler

## 5.3 Üniversiteler

## 5.4 En Fazla Cumhurbaşkanı Yetiştiren Üniversiteler

## 5.5 Eğitim Alanlarının Zaman İçindeki Değişimi

## 5.6 Eğitim ve Seçim Başarısı
""",
    """# 6. Meslek ve Kariyer Analizleri

## 6.1 Önceki Meslekler

## 6.2 Hukukçu Kökenli Liderler

## 6.3 Asker Kökenli Liderler

## 6.4 Akademisyen Kökenli Liderler

## 6.5 Bürokrat / Kamu Görevlisi Kökenli Liderler

## 6.6 İş Dünyası Kökenli Liderler

## 6.7 Mesleklerin Zaman İçindeki Değişimi
""",
    """# 7. Görev Süresi Analizleri

## 7.1 Ortalama Görev Süresi

## 7.2 En Uzun Görev Yapan Liderler

## 7.3 En Kısa Görev Dönemleri

## 7.4 Dönemlere Göre Görev Süresi

## 7.5 Yeniden Seçilme ve Görev Süresi
""",
    """# 8. Seçim ve Oy Analizleri

## 8.1 Makama Geliş Yöntemleri

## 8.2 Doğrudan Halk Seçimlerinin Zaman İçindeki Yaygınlaşması

## 8.3 Kazanan Adayların Oy Oranları

## 8.4 Kazanma Marjları

## 8.5 Seçime Katılım Oranları

## 8.6 Rakip Aday Analizi

## 8.7 Yeniden Seçilme

## 8.8 En Yüksek ve En Düşük Oy Oranları
""",
    """# 9. Siyasi Parti Analizleri

## 9.1 Parti Ailelerinin Dağılımı

## 9.2 Parti Ailelerinin Zaman İçindeki Değişimi

## 9.3 Ülkelere Göre Parti Aileleri

## 9.4 Bağımsız Cumhurbaşkanları
""",
    """# 10. İdeoloji Analizleri

## 10.1 Sol-Sağ Skorlarının Dağılımı

## 10.2 Avrupa'nın İdeolojik Merkezinin Zaman İçindeki Değişimi

## 10.3 Dönemlere Göre Sol-Sağ Dağılımı

## 10.4 Ülkelere Göre İdeolojik Farklılıklar

## 10.5 İdeoloji ve Seçim Başarısı
""",
    """# 11. Zaman İçindeki Büyük Değişimler

## 11.1 1926–1945

## 11.2 1946–1969

## 11.3 1970–1989

## 11.4 1990–2009

## 11.5 2010–2026

## 11.6 100 Yıllık Genel Değişim
""",
    """# 12. Ülke Bazlı Karşılaştırmalar

## 12.1 Lider Sayısı

## 12.2 Ortalama Göreve Başlama Yaşı

## 12.3 Ortalama Görev Süresi

## 12.4 Eğitim Profilleri

## 12.5 Meslek Profilleri

## 12.6 Seçim Katılımı ve Oy Oranları

## 12.7 İdeolojik Profiller
""",
    """# 13. Değişkenler Arası İlişkiler

## 13.1 Yaş ve Oy Oranı

## 13.2 Yaş ve Görev Süresi

## 13.3 Eğitim ve Oy Oranı

## 13.4 Eğitim ve Yeniden Seçilme

## 13.5 Meslek ve Seçim Başarısı

## 13.6 İdeoloji ve Oy Oranı

## 13.7 Katılım ve Kazanma Marjı
""",
    """# 14. İstatistiksel Analizler

## 14.1 Korelasyon Analizi

## 14.2 Grup Karşılaştırmaları

## 14.3 Hipotez Testleri

## 14.4 Regresyon Modelleri

## 14.5 Bulguların İstatistiksel Değerlendirmesi
""",
    """# 15. Öne Çıkan Bulgular

Bu bölümde analiz boyunca elde edilen en önemli ve veri tarafından desteklenen bulgular özetlenecektir.
""",
    """# 16. Veri Setinin Sınırlılıkları

Bu bölümde:

- eksik veriler,
- tarihsel kaynak farklılıkları,
- ideoloji karşılaştırılabilirliği,
- tarihsel devletlerin sınıflandırılması,
- seçim sistemi farklılıkları,
- kaynak kalitesi

gibi metodolojik sınırlılıklar değerlendirilecektir.
""",
    """# 17. Genel Sonuç

Bu bölümde 1926–2026 Avrupa cumhurbaşkanlarının demografik, eğitimsel, mesleki ve siyasi profillerinde gözlenen temel değişimler toplu olarak değerlendirilecektir.
""",
]


def build_notebook() -> dict:
    cells = [
        markdown(TITLE, "cell-01-title"),
        markdown(PLAN, "cell-02-plan"),
        code(IMPORTS, "cell-03-imports"),
        markdown(LOAD_MD, "cell-04-load-heading"),
        code(LOAD_CODE, "cell-05-load"),
        code(DATE_CODE, "cell-06-dates"),
        markdown(CHECK_MD, "cell-07-check-heading"),
        code(STRUCTURE_CODE, "cell-08-structure"),
        code(COMPLETION_CODE, "cell-09-completion"),
        code(EMPTY_CODE, "cell-10-empty"),
        code(MISSING_CODE, "cell-11-missingness"),
        code(DIRECT_CODE, "cell-12-direct-coverage"),
        code(SUBSETS_CODE, "cell-13-subsets"),
        code(FINAL_TECHNICAL_CODE, "cell-14-technical"),
        markdown(COLUMNS_MD, "cell-15-columns"),
        markdown(CAUTIONS_MD, "cell-16-cautions"),
    ]
    for number, source in enumerate(SECTION_MARKDOWN, start=17):
        cells.append(markdown(source, f"cell-{number:02d}-section"))
    return {
        "cells": cells,
        "metadata": {
            "kernelspec": {
                "display_name": "Python 3",
                "language": "python",
                "name": "python3",
            },
            "language_info": {
                "codemirror_mode": {"name": "ipython", "version": 3},
                "file_extension": ".py",
                "mimetype": "text/x-python",
                "name": "python",
                "nbconvert_exporter": "python",
                "pygments_lexer": "ipython3",
                "version": "3.9",
            },
        },
        "nbformat": 4,
        "nbformat_minor": 5,
    }


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(
        json.dumps(build_notebook(), ensure_ascii=False, indent=1) + "\n",
        encoding="utf-8",
    )
    print(f"Created {OUTPUT}")


if __name__ == "__main__":
    main()
