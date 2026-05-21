"""
Audit et Extraction Botanique pour le RAG
Version : CHEMIN DIRECT + FIX NOM NULL
"""

import json
import os
import re

# --- 1. CONFIGURATION DES CHEMINS ---
BASE = "C:\\Users\\User\\Desktop\\audit_workspace"
INPUT_FILE = os.path.join(BASE, 'scripts', 'catalogue_rag.json')
OUTPUT_FILE = os.path.join(BASE, 'output', 'catalogue_rag_cultivars.json')

# Créer le dossier de sortie
os.makedirs(os.path.dirname(OUTPUT_FILE), exist_ok=True)

print("=== DEBUT DE L'AUDIT ET DE LA STRUCTURATION BOTANIQUE ===")

# --- 2. CHARGEMENT DU CATALOGUE ---
try:
    with open(INPUT_FILE, encoding='utf-8') as f:
        data = json.load(f)
except FileNotFoundError:
    print(f"❌ Impossible de trouver le fichier {INPUT_FILE}")
    print("👉 Es-tu sûr qu'il est dans le dossier scripts ? Vérifie son nom exact.")
    exit(1)

plantes_traitees = 0
total_items = len(data)

# --- 3. TRAITEMENT ET APPLICATION DES REGLES ---
for item in data:
    # Règle d'audit 1 : On ne traite QUE les plantes
    if item.get("type") != "plante":
        continue
        
    # --- SÉCURISATION DU NOM (Fix AttributeError NoneType) ---
    nom_brut = item.get("nom")
    if nom_brut is None:
        nom_complet = ""
    else:
        nom_complet = str(nom_brut).strip()
    
    # Si après ça le nom est vide, on passe à la plante suivante pour pas planter
    if not nom_complet:
        continue
    # ---------------------------------------------------------
    
    # Nettoyage rapide des "Copie de..." s'il y en a
    nom_complet = nom_complet.replace('Copie de "', '').replace('"', '')
    
    # --- REGLE 1 & 2 : RECHERCHE DE LA VARIANTE (ENTRE APOSTROPHES) ---
    match_cultivar = re.search(r"'(.*?)'", nom_complet)
    
    if match_cultivar:
        cultivar_name = match_cultivar.group(1).strip()
        partie_avant = nom_complet.split("'")[0].strip()
    else:
        cultivar_name = None
        partie_avant = nom_complet

    # Nettoyage du "x" de croisement
    mots_avant = [m for m in partie_avant.split() if m.lower() != 'x']
    
    # genre_espece = les 2 premiers mots avant l'apostrophe
    if len(mots_avant) >= 2:
        genre_espece = f"{mots_avant[0]} {mots_avant[1]}"
    elif len(mots_avant) == 1:
        genre_espece = mots_avant[0]
    else:
        genre_espece = "Inconnu"

    # --- REGLE 3 : GENERATION DU CULTIVAR_GROUP ---
    if cultivar_name:
        # SI genre seul (1 mot avant l'apostrophe) -> groupe = genre_underscore_variante
        if len(mots_avant) == 1:
            genre_clean = mots_avant[0].lower()
            cultivar_clean = cultivar_name.lower().replace(" ", "_").replace("-", "_")
            cultivar_group = f"{genre_clean}_{cultivar_clean}"
        else:
            # SINON -> groupe = genre_espece en snake_case
            cultivar_group = genre_espece.lower().replace(" ", "_").replace("-", "_")
    else:
        # Pas de variante -> groupe = genre_espece en snake_case
        cultivar_group = genre_espece.lower().replace(" ", "_").replace("-", "_")

    # --- INJECTION DANS LE FICHIER ---
    item["genre_espece"] = genre_espece
    item["cultivar_name"] = cultivar_name
    item["cultivar_group"] = cultivar_group
    
    plantes_traitees += 1

# --- 4. SAUVEGARDE DU CATALOGUE ENRICHI ---
with open(OUTPUT_FILE, 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print(f"=== ✅ FIN DE L'AUDIT ===")
print(f"Total d'éléments dans le fichier : {total_items}")
print(f"Plantes auditées et restructurées avec succès : {plantes_traitees}")
print(f"Nouveau fichier généré dans : {OUTPUT_FILE}")