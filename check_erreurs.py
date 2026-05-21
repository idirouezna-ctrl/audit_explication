import json
import os

INPUT_FILE = "C:\\Users\\User\\Desktop\\audit_workspace\\output\\catalogue_rag_cultivars.json"

with open(INPUT_FILE, encoding='utf-8') as f:
    data = json.load(f)

print("🔍 Les 2 plantes mal formatées sont :")
for item in data:
    if item.get("type") == "plante" and item.get("genre_espece") == "Inconnu":
        print(f"- ID {item.get('id')} : Nom brut = '{item.get('nom')}'")