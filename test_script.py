import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('analysis/data/analysis_master.csv', low_memory=False)

plt.style.use('seaborn-v0_8-whitegrid')
fig, axes = plt.subplots(2, 3, figsize=(18, 12))

colors_gender = ['#3498db', '#e74c3c'] 
colors_bg = ['#2ecc71', '#95a5a6']     

df_gender = df[df['gender'].isin(['Male', 'Female'])]
gender_counts = df_gender['gender'].value_counts()
print(f"gender_counts length: {len(gender_counts)}")
print(gender_counts)

gender_labels = ['Erkek' if x == 'Male' else 'Kadın' for x in gender_counts.index]
axes[0, 0].pie(gender_counts, labels=gender_labels, autopct='%1.1f%%', 
               colors=colors_gender, startangle=90, explode=[0, 0.1], 
               textprops={'fontsize': 12})
axes[0, 0].set_title('Cinsiyet Dağılımı', fontsize=15, fontweight='bold', pad=15)

backgrounds = [
    ('military_background', 'Askeri Geçmiş'),
    ('legal_background', 'Hukuki Geçmiş (Avukat/Hakim)'),
    ('civil_service_background', 'Devlet Memurluğu Geçmişi'),
    ('business_background', 'İş Dünyası Geçmişi'),
    ('academic_background', 'Akademik Geçmiş')
]

axes_flat = axes.flatten()[1:]

for ax, (col, title) in zip(axes_flat, backgrounds):
    counts = df[col].fillna(False).value_counts()
    var_count = counts.get(True, 0)
    yok_count = counts.get(False, 0)
    ax.pie([var_count, yok_count], labels=['Var', 'Yok'], autopct='%1.1f%%',
           colors=colors_bg, startangle=90, explode=[0.05, 0], 
           textprops={'fontsize': 12})
    ax.set_title(title, fontsize=15, fontweight='bold', pad=15)

print("Success!")
