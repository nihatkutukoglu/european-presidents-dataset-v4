import json

with open('notebooks/09_complete_analysis.ipynb', 'r') as f:
    nb = json.load(f)

for cell in nb['cells']:
    if cell['cell_type'] == 'code' and any('Kadın Liderlerin Eğitim Seviyeleri' in line for line in cell['source']):
        for i, line in enumerate(cell['source']):
            if 'education_category' in line:
                cell['source'][i] = line.replace('education_category', 'education_level')

with open('notebooks/09_complete_analysis.ipynb', 'w') as f:
    json.dump(nb, f, indent=1)

print("Notebook updated!")
