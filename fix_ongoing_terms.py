import json

with open('notebooks/09_complete_analysis.ipynb', 'r') as f:
    nb = json.load(f)

new_code = """
# Halen görevde olan (term_end'i boş olan) başkanlar için görev süresini bugünün tarihine göre hesaplayalım
from datetime import datetime
today = pd.to_datetime(datetime.today())

# Eğer term_length_years boşsa ve term_start doluysa süreyi hesapla (Yıl bazında)
mask = df['term_length_years'].isna() & df['term_start'].notna()
df.loc[mask, 'term_length_years'] = (today - df.loc[mask, 'term_start']).dt.days / 365.25

print("Devam eden görevlerin süreleri bugünün tarihine göre hesaplandı.")
"""

for cell in nb['cells']:
    if cell['cell_type'] == 'code' and any('Tarih kolonları hazır.' in line for line in cell['source']):
        cell['source'].extend([line + '\n' for line in new_code.split('\n')])
        break

with open('notebooks/09_complete_analysis.ipynb', 'w') as f:
    json.dump(nb, f, indent=1)

print("Notebook updated!")
