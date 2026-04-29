import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# 1. Préparation des données
np.random.seed(42)
n = 200
df = pd.DataFrame({
    "age": np.random.randint(18, 75, n),
    "revenu": np.random.normal(2500, 800, n).round(0),
    "score": np.random.normal(70, 15, n).round(1),
    "ville": np.random.choice(["Paris", "Lyon", "Marseille", "Bordeaux", "Lille"], n),
    "genre": np.random.choice(["Homme", "Femme"], n),
})

# 2. Calcul des métriques
num_rows = df.shape[0]
num_cols = df.shape[1]
missing_pct = round((df.isnull().sum().sum() / (num_rows * num_cols)) * 100, 1)

# 3. Affichage des métriques en colonnes
col1, col2, col3 = st.columns(3)
col1.metric("Nombre de lignes", num_rows)
col2.metric("Nombre de colonnes", num_cols)
col3.metric("Valeurs manquantes (%)", missing_pct)

# 4. Affichage du DataFrame
st.subheader("Visualisation du DataFrame")
st.dataframe(df, use_container_width=True)

# 5. Filtrage et Graphique
st.subheader("Analyse par ville")
villes = ["Toutes"] + sorted(df["ville"].unique().tolist())
ville_selectionnee = st.selectbox("Sélectionnez une ville :", villes)

# Filtrage des données
df_filtre = df if ville_selectionnee == "Toutes" else df[df["ville"] == ville_selectionnee]

# Création du graphique (histogramme des revenus)
fig, ax = plt.subplots()
ax.hist(df_filtre["revenu"], bins=15, color='skyblue', edgecolor='black')
ax.set_title(f"Distribution des revenus - {ville_selectionnee}")
ax.set_xlabel("Revenu")
ax.set_ylabel("Fréquence")

st.pyplot(fig)