import json

with open('notebooks/09_complete_analysis.ipynb', 'r') as f:
    nb = json.load(f)

new_source = """import pandas as pd
import matplotlib.pyplot as plt

# Şık bir arka plan stili belirleyelim
plt.style.use('seaborn-v0_8-whitegrid')

# 2 satır, 3 sütunluk bir figür oluşturalım (6 pasta grafiği için)
fig, axes = plt.subplots(2, 3, figsize=(18, 12))

# Renk paletlerimiz
colors_gender = ['#3498db', '#e74c3c']  # Mavi (Erkek), Kırmızı (Kadın)
colors_bg = ['#2ecc71', '#95a5a6']      # Yeşil (Var), Gri (Yok)

# 1. Cinsiyet Dağılımı (Kategorik veri kaynaklı hatayı önlemek için doğrudan çekiyoruz)
gender_counts = df['gender'].value_counts()
male_count = gender_counts.get('Male', 0)
female_count = gender_counts.get('Female', 0)

axes[0, 0].pie([male_count, female_count], labels=['Erkek', 'Kadın'], autopct='%1.1f%%', 
               colors=colors_gender, startangle=90, explode=[0, 0.1], 
               textprops={'fontsize': 12})
axes[0, 0].set_title('Cinsiyet Dağılımı', fontsize=15, fontweight='bold', pad=15)

# Çizdirilecek geçmiş (background) sütunları ve Türkçe başlıkları
backgrounds = [
    ('military_background', 'Askeri Geçmiş'),
    ('legal_background', 'Hukuki Geçmiş (Avukat/Hakim)'),
    ('civil_service_background', 'Devlet Memurluğu Geçmişi'),
    ('business_background', 'İş Dünyası Geçmişi'),
    ('academic_background', 'Akademik Geçmiş')
]

# Eksenlerin düz listesi (ilk eksen cinsiyet olduğu için diğerlerinden devam ediyoruz)
axes_flat = axes.flatten()[1:]

# Döngüyle mesleki geçmiş grafiklerini çizdirelim
for ax, (col, title) in zip(axes_flat, backgrounds):
    counts = df[col].fillna(False).value_counts()
    
    var_count = counts.get(True, 0)
    yok_count = counts.get(False, 0)
    
    ax.pie([var_count, yok_count], labels=['Var', 'Yok'], autopct='%1.1f%%',
           colors=colors_bg, startangle=90, explode=[0.05, 0], 
           textprops={'fontsize': 12})
    ax.set_title(title, fontsize=15, fontweight='bold', pad=15)

plt.tight_layout(pad=3.0)
plt.show()
"""

# replace cell 30
for i, cell in enumerate(nb['cells']):
    if cell['cell_type'] == 'code' and any('Cinsiyet Dağılımı' in line for line in cell['source']):
        cell['source'] = [line + '\n' for line in new_source.split('\n')][:-1] # handle newlines correctly
        break

with open('notebooks/09_complete_analysis.ipynb', 'w') as f:
    json.dump(nb, f, indent=1)

print("Notebook updated!")
