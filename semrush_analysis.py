import pandas as pd
import numpy as np

# Données Semrush pour Text to Speech
semrush_data = [
    ["text to speech", 246000, 92, 0.95, "3 semaines"],
    ["text to speech free", 33100, 86, 1.26, "3 semaines"],
    ["ai text to speech", 22200, 90, 0.90, "3 semaines"],
    ["speech to text", 22200, 89, 0.00, "3 semaines"],
    ["text in to speech", 22200, 92, 0.95, "3 semaines"],
    ["free text to speech", 14800, 85, 1.22, "3 semaines"],
    ["google text to speech", 14800, 69, 1.43, "3 semaines"],
    ["text to speech ai", 14800, 79, 1.21, "3 semaines"],
    ["text to speech reader", 14800, 68, 0.80, "3 semaines"],
    ["to text speech", 14800, 93, 0.95, "3 semaines"]
]

# Création du DataFrame
df = pd.DataFrame(semrush_data, columns=[
    "Keyword",
    "Monthly_Volume",
    "SEO_Difficulty",
    "CPC_USD",
    "Trend_Period"
])

# Conversion des types de données
df["Monthly_Volume"] = df["Monthly_Volume"].astype(int)
df["SEO_Difficulty"] = df["SEO_Difficulty"].astype(int)
df["CPC_USD"] = df["CPC_USD"].astype(float)

# Ajout de colonnes calculées pour l'analyse
df["Volume_Category"] = pd.cut(df["Monthly_Volume"],
                              bins=[0, 15000, 25000, 250000],
                              labels=["Low", "Medium", "High"])

df["Difficulty_Category"] = pd.cut(df["SEO_Difficulty"],
                                  bins=[0, 70, 85, 100],
                                  labels=["Easy", "Medium", "Hard"])

df["Opportunity_Score"] = (df["Monthly_Volume"] / 1000) / (df["SEO_Difficulty"] / 10)
df["Opportunity_Score"] = df["Opportunity_Score"].round(2)

# Tri par volume décroissant
df = df.sort_values("Monthly_Volume", ascending=False).reset_index(drop=True)

print("=== SEMRUSH DATA - TEXT TO SPEECH ===\n")
print(df.to_string(index=False))

print("\n=== ANALYSE RAPIDE ===")
print(f"Total keywords: {len(df)}")
print(f"Volume total: {df['Monthly_Volume'].sum():,}")
print(f"Volume moyen: {df['Monthly_Volume'].mean():,.0f}")
print(f"Difficulté moyenne: {df['SEO_Difficulty'].mean():.1f}")
print(f"CPC moyen: ${df['CPC_USD'].mean():.2f}")

print("\n=== TOP 3 OPPORTUNITÉS ===")
top_opportunities = df.nlargest(3, "Opportunity_Score")[["Keyword", "Monthly_Volume", "SEO_Difficulty", "Opportunity_Score"]]
print(top_opportunities.to_string(index=False))

# Sauvegarde en CSV
df.to_csv("semrush_text_to_speech.csv", index=False)
print(f"\n✅ DataFrame sauvegardé: semrush_text_to_speech.csv")