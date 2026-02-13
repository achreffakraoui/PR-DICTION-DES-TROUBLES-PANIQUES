"""
Créer un modèle avec des prédictions plus progressives
"""
import pandas as pd
import numpy as np
import pickle
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import GradientBoostingClassifier

print("🔄 Création d'un modèle avec prédictions progressives...")

# Charger les données
df = pd.read_csv('Panic_Attack_Extra_Feature_Version.csv')

# Features
feature_columns = [
    'Age', 'Heart_Rate', 'Sleep_Hours', 'Panic_Attack_Frequency',
    'Duration_Minutes', 'Caffeine_Intake', 'Exercise_Frequency', 'Medication'
]

# Créer une cible basée sur un score pondéré
def calculate_weighted_risk(row):
    """Score de risque pondéré et normalisé"""
    # Normaliser chaque facteur entre 0 et 1
    age_norm = (row['Age'] - 18) / (65 - 18)
    hr_norm = (row['Heart_Rate'] - 60) / (160 - 60)
    sleep_norm = 1 - ((row['Sleep_Hours'] - 3) / (10 - 3))  # Inversé
    freq_norm = row['Panic_Attack_Frequency'] / 10
    dur_norm = (row['Duration_Minutes'] - 5) / (45 - 5)
    caff_norm = row['Caffeine_Intake'] / 5
    ex_norm = 1 - (row['Exercise_Frequency'] / 7)  # Inversé
    med_norm = row['Medication']
    
    # Poids pour chaque facteur
    score = (
        age_norm * 0.10 +
        hr_norm * 0.25 +
        sleep_norm * 0.20 +
        freq_norm * 0.20 +
        dur_norm * 0.10 +
        caff_norm * 0.05 +
        ex_norm * 0.05 +
        med_norm * 0.05
    )
    
    # Ajouter du bruit pour plus de variabilité
    noise = np.random.normal(0, 0.05)
    score = np.clip(score + noise, 0, 1)
    
    return 1 if score > 0.5 else 0

# Appliquer
np.random.seed(42)
df['Target'] = df.apply(calculate_weighted_risk, axis=1)

print(f"Distribution de la cible:")
print(f"  Risque faible (0): {(df['Target'] == 0).sum()} ({(df['Target'] == 0).sum()/len(df)*100:.1f}%)")
print(f"  Risque élevé (1): {(df['Target'] == 1).sum()} ({(df['Target'] == 1).sum()/len(df)*100:.1f}%)")

# Préparer les données
df_clean = df[feature_columns + ['Target']].dropna()
X = df_clean[feature_columns]
y = df_clean['Target']

# Split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Scaler
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# Utiliser Gradient Boosting avec paramètres pour prédictions plus douces
model = GradientBoostingClassifier(
    n_estimators=100,
    learning_rate=0.05,
    max_depth=3,
    min_samples_split=20,
    min_samples_leaf=10,
    subsample=0.8,
    random_state=42
)

print("\n🤖 Entraînement du modèle...")
model.fit(X_train_scaled, y_train)

# Évaluation
from sklearn.metrics import accuracy_score, roc_auc_score

y_pred = model.predict(X_test_scaled)
y_pred_proba = model.predict_proba(X_test_scaled)[:, 1]

accuracy = accuracy_score(y_test, y_pred)
roc_auc = roc_auc_score(y_test, y_pred_proba)

print(f"\n✅ Accuracy: {accuracy:.3f}")
print(f"✅ ROC-AUC: {roc_auc:.3f}")

# Feature importance
print("\n🔬 Importance des features:")
for feat, imp in zip(feature_columns, model.feature_importances_):
    print(f"  {feat:25s}: {imp:.3f}")

# Sauvegarder
with open('panic_model_final.pkl', 'wb') as f:
    pickle.dump(model, f)
with open('scaler_final.pkl', 'wb') as f:
    pickle.dump(scaler, f)

print("\n💾 Modèles sauvegardés!")

# Tests exhaustifs
print("\n🧪 Tests de prédiction (devrait être progressif):")

test_cases = [
    ('Très faible', [20, 65, 9.0, 0, 5, 0, 7, 0]),
    ('Faible', [25, 75, 8.0, 1, 10, 1, 5, 0]),
    ('Faible-Modéré', [30, 85, 7.0, 2, 12, 1, 4, 0]),
    ('Modéré-Bas', [32, 95, 6.5, 3, 15, 2, 3, 0]),
    ('Modéré', [35, 105, 6.0, 4, 18, 2, 3, 0]),
    ('Modéré', [37, 115, 5.5, 5, 20, 3, 2, 0]),
    ('Modéré-Haut', [40, 125, 5.0, 6, 25, 3, 2, 0]),
    ('Élevé-Bas', [42, 135, 4.5, 7, 28, 4, 1, 0]),
    ('Élevé', [45, 145, 4.0, 8, 32, 4, 1, 1]),
    ('Très Élevé', [50, 155, 3.5, 10, 40, 5, 0, 1]),
]

for name, data in test_cases:
    test_df = pd.DataFrame([data], columns=feature_columns)
    test_scaled = scaler.transform(test_df)
    proba = model.predict_proba(test_scaled)[0][1] * 100
    
    if proba < 30:
        emoji = "🟢"
    elif proba < 70:
        emoji = "🟡"
    else:
        emoji = "🔴"
    
    print(f"  {name:15s}: {proba:5.1f}% {emoji}")

print("\n🎉 Terminé! Relancez l'application.")
