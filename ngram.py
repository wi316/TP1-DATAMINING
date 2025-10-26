# ================================
# FONCTION : Lecture d’un fichier FASTA
# ================================
def parse_fasta(filepath):
    """Lit un fichier FASTA et retourne une liste de dictionnaires (simule un DataFrame)."""
    data = []
    entry = entry_name = organism = ""
    sequence = ""

    with open(filepath, "r") as f:
        for line in f:
            line = line.strip()
            if line.startswith(">"):
                # Sauvegarde de la séquence précédente
                if entry:
                    data.append({
                        "entry": entry,
                        "entry_name": entry_name,
                        "organism": organism,
                        "sequence": sequence
                    })
                    sequence = ""

                # Extraction de l'identifiant
                parts = line.split()
                id_parts = parts[0].split("|")

                entry = id_parts[1] if len(id_parts) > 1 else ""
                entry_name = id_parts[2] if len(id_parts) > 2 else ""

                organism = ""
                for part in parts:
                    if part.startswith("OS="):
                        organism = part[3:]
                        break
            else:
                sequence += line

    # Ajout de la dernière séquence
    if entry:
        data.append({
            "entry": entry,
            "entry_name": entry_name,
            "organism": organism,
            "sequence": sequence
        })

    return data


# ================================
# FONCTION : Extraction générique des n-grammes
# ================================
def extract_ngrams(df, n=1):
    """Extrait les n-grammes de taille n pour chaque séquence."""
    results = []

    for row in df:
        seq = row["sequence"]
        entry_id = row["entry"]

        # Dictionnaire des fréquences
        grams_counts = {}

        for i in range(len(seq) - n + 1):
            gram = seq[i:i+n]
            grams_counts[gram] = grams_counts.get(gram, 0) + 1

        # Associe l'ID et les fréquences
        features = {"ID": entry_id}
        features.update(grams_counts)
        results.append(features)

    return results


# ================================
# FONCTION : Affichage formaté des résultats
# ================================
def show_results(features, n):
    """Affiche les 10 premières séquences avec leurs n-grammes."""
    if not features:
        print(f"\nAucun {n}-gramme extrait.")
        return

    print(f"\n=== Extraction des {n}-grammes ===")
    print(f"Nombre total de séquences traitées : {len(features)}\n")

    for i, f in enumerate(features[:10]):  # 10 premières séquences
        print(f"--- Séquence {i+1} ---")
        print("ID :", f["ID"])
        grams_sorted = sorted((k, v) for k, v in f.items() if k != "ID")
        for gram, count in grams_sorted:
            print(f"  {gram}: {count}", end="  ")
        print("\n" + "-" * 40)


# ================================
# PROGRAMME PRINCIPAL
# ================================
if __name__ == "__main__":
    import pandas as pd
    import os

    # Ton fichier fusionné
    fasta_path = "F:/tp-datamining/merged_file.fasta"
    output_dir = "F:/tp-datamining/results"
    os.makedirs(output_dir, exist_ok=True)

    # Lecture du fichier
    df = parse_fasta(fasta_path)
    print(f"✅ Fichier chargé : {len(df)} séquences trouvées.")

    # Extraction et sauvegarde des n-grammes
    for n in [1, 2, 3]:
        features = extract_ngrams(df, n=n)
        show_results(features, n)

        # Sauvegarde au format CSV
        output_path = os.path.join(output_dir, f"ngrams_{n}.csv")
        pd.DataFrame(features).fillna(0).to_csv(output_path, index=False)
        print(f"💾 Fichier enregistré : {output_path}")
