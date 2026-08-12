import json

with open('notebooks/09_complete_analysis.ipynb', 'r') as f:
    nb = json.load(f)

# The cells we will add
cells_to_add = []

def add_md(text):
    cells_to_add.append({
        "cell_type": "markdown",
        "metadata": {},
        "source": [line + '\n' for line in text.split('\n')]
    })

def add_code(text):
    cells_to_add.append({
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": [line + '\n' for line in text.split('\n')]
    })

add_md("### 1. Göreve Başlama Yaşı Dağılımı")
add_code("""import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

plt.style.use('seaborn-v0_8-whitegrid')
sns.set_context("notebook", font_scale=1.1)

df_demo = df.dropna(subset=['age_at_term_start']).copy()
df_demo['term_start_year'] = pd.to_datetime(df_demo['term_start']).dt.year
df_demo['decade'] = (df_demo['term_start_year'] // 10) * 10

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6))

sns.histplot(data=df_demo, x='age_at_term_start', bins=20, kde=True, color='steelblue', ax=ax1)
ax1.set_title('Göreve Başlama Yaşı Dağılımı (1926-2026)', fontsize=14, pad=15)
ax1.set_xlabel('Yaş')
ax1.set_ylabel('Frekans')
ax1.axvline(df_demo['age_at_term_start'].mean(), color='red', linestyle='--', label=f"Ortalama: {df_demo['age_at_term_start'].mean():.1f}")
ax1.legend()

sns.boxplot(data=df_demo, x='decade', y='age_at_term_start', palette='Blues', ax=ax2)
ax2.set_title('Onyıllara Göre Göreve Başlama Yaşındaki Değişim', fontsize=14, pad=15)
ax2.set_xlabel('Onyıl (Decade)')
ax2.set_ylabel('Yaş')
plt.xticks(rotation=45)

plt.tight_layout()
plt.show()""")

add_md("### 2. Kadın Liderler Profili (Büyük ve Detaylı Grafikler)")
add_code("""import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

plt.style.use('seaborn-v0_8-whitegrid')
sns.set_context("notebook", font_scale=1.2)

df_female = df[df['gender'] == 'Female'].copy()
df_gender = df[df['gender'].isin(['Male', 'Female'])].copy()

plt.figure(figsize=(10, 7))
sns.boxplot(data=df_gender, x='gender', y='age_at_term_start', 
            palette={'Male': '#3498db', 'Female': '#e74c3c'}, width=0.5)
plt.title('Göreve Başlama Yaşı (Erkek vs Kadın)', fontsize=16, fontweight='bold', pad=15)
plt.xlabel('Cinsiyet', fontsize=14, labelpad=10)
plt.ylabel('Göreve Başlama Yaşı', fontsize=14, labelpad=10)
plt.xticks([0, 1], ['Erkek', 'Kadın'], fontsize=14)
plt.tight_layout()
plt.show()

plt.figure(figsize=(12, 8))
country_counts = df_female['country'].value_counts().head(10)
sns.barplot(x=country_counts.values, y=country_counts.index, palette='Reds_r')
plt.title('En Çok Kadın Lider Çıkaran Ülkeler', fontsize=16, fontweight='bold', pad=15)
plt.xlabel('Görev Dönemi Sayısı', fontsize=14, labelpad=10)
plt.ylabel('', fontsize=14)
for i, v in enumerate(country_counts.values):
    plt.text(v + 0.05, i, str(v), va='center', fontsize=13, fontweight='bold')
plt.tight_layout()
plt.show()

plt.figure(figsize=(12, 8))
bg_columns = ['military_background', 'legal_background', 'civil_service_background', 'business_background', 'academic_background']
bg_labels = ['Askeri', 'Hukuki (Avukat/Hakim)', 'Devlet Memurluğu', 'İş Dünyası', 'Akademik']
bg_percentages = [df_female[col].fillna(False).mean() * 100 for col in bg_columns]

sns.barplot(x=bg_percentages, y=bg_labels, palette='flare')
plt.title('Kadın Liderlerin Mesleki Geçmişi (%)', fontsize=16, fontweight='bold', pad=15)
plt.xlabel('Oran (%)', fontsize=14, labelpad=10)
plt.xlim(0, 100)
for i, v in enumerate(bg_percentages):
    plt.text(v + 1.5, i, f"%{v:.1f}", va='center', fontsize=13, fontweight='bold')
plt.tight_layout()
plt.show()

print("KADIN LİDERLERİN EĞİTİM SEVİYELERİ:")
print(df_female['education_level'].value_counts().to_string())""")

add_md("### 3. Tarihsel Dönemlere (Era) Göre Demografik Evrim")
add_code("""era_order = ['1926-1945', '1946-1969', '1970-1989', '1990-2009', '2010-2026']
df_era = df.dropna(subset=['age_at_term_start']).copy()

plt.figure(figsize=(12, 7))
sns.violinplot(data=df_era, x='era', y='age_at_term_start', order=era_order, palette='mako', inner='quartile')
plt.title('Tarihsel Dönemlere Göre Göreve Başlama Yaşı Evrimi', fontsize=16, fontweight='bold')
plt.tight_layout()
plt.show()

bg_cols = ['military_background', 'academic_background', 'business_background']
bg_titles = {'military_background': 'Askeri Geçmiş', 'academic_background': 'Akademik Geçmiş', 'business_background': 'İş Dünyası'}

era_bg_data = []
for era in era_order:
    era_df = df[df['era'] == era]
    for col in bg_cols:
        pct = era_df[col].fillna(False).mean() * 100
        era_bg_data.append({'Dönem': era, 'Geçmiş': bg_titles[col], 'Yüzde': pct})

df_era_bg = pd.DataFrame(era_bg_data)

plt.figure(figsize=(12, 7))
sns.lineplot(data=df_era_bg, x='Dönem', y='Yüzde', hue='Geçmiş', marker='o', linewidth=3, markersize=10)
plt.title('Tarihsel Dönemlerde Mesleki Geçmişteki Evrim', fontsize=16, fontweight='bold')
plt.tight_layout()
plt.show()""")

add_md("### 4. Eğitim Bölümleri ve Üniversiteler")
add_code("""fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(18, 7))

# Title case ile Law düzeltmesi
field_counts = df['main_field_of_study'].str.title().value_counts().head(10)
sns.barplot(x=field_counts.values, y=field_counts.index, palette='crest', ax=ax1)
ax1.set_title('Başkanların En Çok Okuduğu 10 Bölüm', fontsize=15, fontweight='bold')

for i, v in enumerate(field_counts.values):
    ax1.text(v + 1, i, str(v), va='center', fontweight='bold')

uni_counts = df['main_university'].str.title().value_counts().head(10)
sns.barplot(x=uni_counts.values, y=uni_counts.index, palette='magma', ax=ax2)
ax2.set_title('En Çok Başkan Mezun Eden 10 Üniversite', fontsize=15, fontweight='bold')

for i, v in enumerate(uni_counts.values):
    ax2.text(v + 0.3, i, str(v), va='center', fontweight='bold')

plt.tight_layout()
plt.show()""")

add_md("### 5. Demografi, İdeoloji ve Kesişimler")
add_code("""df_ideo = df.dropna(subset=['left_right_score']).copy()
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(18, 7))

sns.regplot(data=df_ideo, x='age_at_term_start', y='left_right_score', scatter_kws={'alpha':0.6, 'color':'purple'}, line_kws={'color':'red'}, ax=ax1)
ax1.set_title('Göreve Başlama Yaşına Göre Sol-Sağ Eğilimi', fontsize=15, fontweight='bold')
ax1.axhline(y=5, color='gray', linestyle='--', alpha=0.5)

bg_cols_ideo = ['military_background', 'academic_background', 'business_background']
bg_names = {'military_background': 'Askeri', 'academic_background': 'Akademik', 'business_background': 'İş Dünyası'}

melted_bg = pd.melt(df_ideo, id_vars=['left_right_score'], value_vars=bg_cols_ideo, var_name='Gecmis', value_name='Durum')
melted_bg = melted_bg[melted_bg['Durum'] == True].copy()
melted_bg['Gecmis'] = melted_bg['Gecmis'].map(bg_names)

sns.boxplot(data=melted_bg, x='Gecmis', y='left_right_score', palette='Set2', width=0.5, ax=ax2)
ax2.set_title('Mesleki Geçmişe Göre Siyasi Eğilim', fontsize=15, fontweight='bold')
ax2.axhline(y=5, color='gray', linestyle='--', alpha=0.5)
plt.tight_layout()
plt.show()""")

add_md("### 6. Doğrudan Seçim Analizleri")
add_code("""df_elec = df[(df['directly_elected'] == True) & (df['vote_share'].notna())].copy()
fig = plt.figure(figsize=(20, 15))

ax1 = plt.subplot(2, 2, 1)
sns.regplot(data=df_elec, x='turnout', y='winning_margin', scatter_kws={'alpha':0.6, 'color':'teal'}, line_kws={'color':'red'}, ax=ax1)
ax1.set_title('Katılım Oranı vs Kazanma Farkı', fontsize=15, fontweight='bold')

ax2 = plt.subplot(2, 2, 2)
sns.histplot(data=df_elec, x='winning_margin', bins=20, kde=True, color='indigo', ax=ax2)
ax2.set_title('Kazanma Oy Farklarının Dağılımı', fontsize=15, fontweight='bold')

df_recent_elec = df_elec[df_elec['decade'] >= 1990].copy()
ax3 = plt.subplot(2, 1, 2)
sns.boxplot(data=df_recent_elec, x='decade', y='turnout', palette='Blues', ax=ax3)
ax3.set_title('Onyıllara Göre Seçim Katılım Oranları (1990 Sonrası)', fontsize=15, fontweight='bold')

plt.tight_layout()
plt.show()""")

add_md("### 7. Görev Süresi Analizleri")
add_code("""df_term = df.dropna(subset=['term_length_years']).copy()
fig = plt.figure(figsize=(18, 12))

ax1 = plt.subplot(2, 2, 1)
sns.histplot(data=df_term, x='term_length_years', bins=25, kde=True, color='forestgreen', ax=ax1)
ax1.set_title('Bir Görev Döneminin Uzunluğu (Dağılım)', fontsize=15, fontweight='bold')
ax1.axvline(x=df_term['term_length_years'].mean(), color='red', linestyle='--')

ax2 = plt.subplot(2, 2, 2)
sns.boxplot(data=df_term, x='decade', y='term_length_years', palette='YlGnBu', ax=ax2)
ax2.set_title('Onyıllara Göre Görev Sürelerindeki Değişim', fontsize=15, fontweight='bold')

leader_terms = df_term.groupby('leader_name')['term_length_years'].sum().sort_values(ascending=False).head(10)
ax3 = plt.subplot(2, 1, 2)
sns.barplot(x=leader_terms.values, y=leader_terms.index, palette='rocket', ax=ax3)
ax3.set_title('Avrupa Tarihinde En Uzun Süre Görev Yapan 10 Başkan', fontsize=15, fontweight='bold')

plt.tight_layout()
plt.show()""")

add_md("### 8. Türkiye Özel İncelemesi")
add_code("""df_tr = df[df['country'] == 'Turkey'].sort_values('term_start').copy()
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(20, 8))

df_tr_reversed = df_tr.iloc[::-1]
sns.barplot(data=df_tr_reversed, x='term_length_years', y='leader_name', palette='crest', ax=ax1)
ax1.set_title('Türkiye Cumhurbaşkanlarının Görev Süreleri', fontsize=16, fontweight='bold')

bg_cols_tr = ['military_background', 'legal_background', 'civil_service_background', 'academic_background']
bg_labels_tr = ['Askeri Geçmiş', 'Hukuki (Hakim vs)', 'Bürokrasi/Memuriyet', 'Akademik']
bg_counts = [df_tr[col].fillna(False).sum() for col in bg_cols_tr]

sns.barplot(x=bg_counts, y=bg_labels_tr, palette='Reds_r', ax=ax2)
ax2.set_title('Türkiye Cumhurbaşkanlarının Kariyer Arka Planı', fontsize=16, fontweight='bold')

plt.tight_layout()
plt.show()""")

# Append these cells right after the 6th Pie Chart (Cell 30)
# or at the end of the notebook if we just want to replace empty cells
nb['cells'] = nb['cells'][:31] + cells_to_add

with open('notebooks/09_complete_analysis.ipynb', 'w') as f:
    json.dump(nb, f, indent=1)

print("Notebook fully recovered!")
