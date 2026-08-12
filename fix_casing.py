import json

with open('notebooks/09_complete_analysis.ipynb', 'r') as f:
    nb = json.load(f)

new_code = """
# Metin sütunlarındaki büyük/küçük harf uyuşmazlıklarını (örn: 'law' ve 'Law') baştan düzeltelim
text_columns_to_clean = [
    "main_field_of_study",
    "main_university",
    "primary_occupation",
    "education_level"
]

for col in text_columns_to_clean:
    if col in df.columns:
        # Boş olmayan değerlerin sadece baş harfini büyük (Title Case) yapalım
        df[col] = df[col].apply(lambda x: str(x).title() if pd.notna(x) else x)

print("Metin veri temizliği (Büyük/Küçük harf) tamamlandı.")
"""

for cell in nb['cells']:
    if cell['cell_type'] == 'code' and any('Tarih kolonları hazır.' in line for line in cell['source']):
        # Append the new code lines
        cell['source'].extend([line + '\n' for line in new_code.split('\n')])
        break

with open('notebooks/09_complete_analysis.ipynb', 'w') as f:
    json.dump(nb, f, indent=1)

print("Notebook updated!")
