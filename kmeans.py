import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# === 1. Chargement des données ===
# Exemple : fichier contenant les fréquences de n-grammes
df = pd.read_csv("F:/tp-datamining/results/ngrams_1.csv")

# On supprime la colonne d'identifiant si elle existe
X = df.iloc[:, 1:].values  # on enlève la colonne ID
n_samples, n_features = X.shape

# === Normalisation ===
X = (X - X.mean(axis=0)) / (X.std(axis=0) + 1e-8)

# === 2. Paramètres ===
k = 3
max_iter = 100
np.random.seed(42)

# === 3. Initialisation ===
indices = np.random.choice(n_samples, k, replace=False)
centroids = X[indices]

# === 4. Boucle principale ===
for i in range(max_iter):
    # Assignation
    distances = np.linalg.norm(X[:, np.newaxis] - centroids, axis=2)
    labels = np.argmin(distances, axis=1)

    # Mise à jour (en évitant les clusters vides)
    new_centroids = []
    for j in range(k):
        points = X[labels == j]
        if len(points) > 0:
            new_centroids.append(points.mean(axis=0))
        else:
            new_centroids.append(X[np.random.choice(n_samples)])
    new_centroids = np.array(new_centroids)

    # Convergence
    if np.allclose(centroids, new_centroids):
        print(f"Convergence atteinte à l'itération {i+1}")
        break

    centroids = new_centroids

# === 5. Résultats ===
df["Cluster"] = labels
df.to_csv("kmeans_manual_results.csv", index=False)

print("✅ Clustering terminé avec succès.")
print(df.head())

# === 6. Visualisation ===
if X.shape[1] >= 2:
    plt.figure(figsize=(8,6))
    for j in range(k):
        plt.scatter(X[labels == j, 0], X[labels == j, 1], label=f'Cluster {j}')
    plt.scatter(centroids[:, 0], centroids[:, 1], c='black', marker='x', s=200, label='Centroids')
    plt.title("Résultat du clustering K-means (implémentation manuelle)")
    plt.legend()
    plt.show()