import json
import os

BASE = "C:\\Users\\User\\Desktop\\audit_workspace"
INPUT_FILE = os.path.join(BASE, 'output', 'catalogue_rag_cultivars.json')

with open(INPUT_FILE, encoding='utf-8') as f:
    data = json.load(f)

total_plantes = 0
sans_description = 0
sans_image = 0
sans_genre_espece = 0

for item in data:
    if item.get("type") == "plante":
        total_plantes += 1
        if not item.get("description"):
            sans_description += 1
        if not item.get("image"):
            sans_image += 1
        if item.get("genre_espece") in (None, "", "Inconnu"):
            sans_genre_espece += 1

print(f"--- RAPPORT DE COMPLÉTUDE POUR {total_plantes} PLANTES ---")
print(f"Plantes sans description : {sans_description} ({ (sans_description/total_plantes)*100:.1f}%)")
print(f"Plantes sans image : {sans_image} ({ (sans_image/total_plantes)*100:.1f}%)")
print(f"Plantes sans genre/espèce trouvé : {sans_genre_espece} ({ (sans_genre_espece/total_plantes)*100:.1f}%)")