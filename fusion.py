def parse_fasta(filepath):
    """Lit un fichier FASTA et retourne une liste de dictionnaires."""
    data = []
    entry = entry_name = organism = ""
    sequence = ""

    with open(filepath, "r") as f:
        for line in f:
            line = line.strip()
            if line.startswith(">"):
                # Sauvegarder la précédente
                if entry:
                    data.append({
                        "entry": entry,
                        "entry_name": entry_name,
                        "organism": organism,
                        "sequence": sequence
                    })
                    sequence = ""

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

    # Ajouter la dernière entrée
    if entry:
        data.append({
            "entry": entry,
            "entry_name": entry_name,
            "organism": organism,
            "sequence": sequence
        })

    return data


def merge_fasta_files(file_list):
    """Fusionne plusieurs fichiers FASTA en un seul DataFrame (liste de dictionnaires)."""
    merged_data = []
    for file in file_list:
        print(f"Lecture de {file} ...")
        merged_data.extend(parse_fasta(file))  # ajoute les lignes du fichier
    return merged_data


def print_dataframe(df):
    """Affiche joliment le DataFrame."""
    if not df:
        print("DataFrame vide.")
        return

    columns = list(df[0].keys())
    widths = {col: max(len(col), max(len(str(row[col])) for row in df)) for col in columns}

    header = " | ".join(f"{col.upper():<{widths[col]}}" for col in columns)
    print(header)
    print("-" * len(header))

    for row in df:
        line = " | ".join(f"{str(row[col])[:widths[col]]:<{widths[col]}}" for col in columns)
        print(line)
def save_as_fasta(df, output_path):
    """Sauvegarde la liste de dictionnaires dans un fichier FASTA."""
    with open(output_path, "w") as f:
        for row in df:
            entry = row.get("entry", "")
            entry_name = row.get("entry_name", "")
            organism = row.get("organism", "")
            sequence = row.get("sequence", "")

            # Écriture du header FASTA
            header = f">sp|{entry}|{entry_name} OS={organism}\n"
            f.write(header)

            # Sépare la séquence en lignes de 60 caractères (comme dans les fichiers FASTA standards)
            for i in range(0, len(sequence), 60):
                f.write(sequence[i:i+60] + "\n")



# Liste de tes 5 fichiers FASTA
files = [
    "bovine.fasta",
    "human.fasta",
    "mouse.fasta",
    "rat.fasta",
    "zibrafish.fasta"
]

# Fusion des fichiers
df_merged = merge_fasta_files(files)


# Nombre total d’entrées
print(f"\nNombre total de séquences fusionnées : {len(df_merged)}")
output_path = "merged_files.fasta"
save_as_fasta(df_merged, output_path)

print(f"\n Fichier FASTA fusionné sauvegardé avec succès dans : {output_path}")