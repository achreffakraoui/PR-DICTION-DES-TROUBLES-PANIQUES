"""
Améliorer le modèle pour des prédictions plus nuancées
"""
import pandas as pd
import numpy as np
import pickle
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier
from xgboost import XGBClassifier

print("🔄 Amélioration du modèle...")

# Charger les données
df = pd.read_csv('Panic_Attack_Extra_Feature_Version.csv')

# Features
feature_columns = [
    'Age', 'Heart_Rate', 'Sleep_Hours', 'Panic_Attack_Frequency',
    'Duration_Minutes', 'Caffeine_Intake', 'Exercise_Frequency', 'Medication'
]

# Créer une cible plus nuancée avec un score continu
def calculate_risk_score(row):
    """Calcule un score de risque continu entre 0 et 100"""
    score = 0
    
    # Fréquence des attaques (0-30 points)
    score += min(row['Panic_Attack_Frequency'] * 3, 30)
    
    # Fréquence cardiaque (0-25 points)
    if row['Heart_Rate'] > 80:
        score += min((row['Heart_Rate'] - 80) * 0.5, 25)
    
    # Sommeil (0-20 points) - inversé
    if row['Sleep_Hours'] < 8:
        score += (8 - row['Sleep_Hours']) * 3
    
    # Durée (0-15 points)
    score += min(row['Duration_Minutes'] * 0.4, 15)
    
    # Caféine (0-10 points)
    score += row['Caffeine_Intake'] * 2
    
    # Exercice (0-5 points) - inversé
    if row['Exercise_Frequency'] < 5:
        score += (5 - row['Exercise_Frequency']) * 1
    
    # Médication (0-5 points)
    score += row['Medication'] * 5
    
    # Normaliser entre 0 et 1
    return min(score / 100, 1.0)

# Appliquer la fonction pour créer des probabilités continues
df['Risk_Probability'] = df.apply(calculate_risk_score, axis=1)

# Créer des classes basées sur les probabilités
df['Target'] = (df['Risk_Probability'] > 0.5).astype(int)

print(f"Distribution de la cible:")
print(f"  Risque faible (0): {(df['Target'] == 0).sum()} ({(df['Target'] == 0).sum()/len(df)*100:.1f}%)")
print(f"  Risque élevé (1): {(df['Target'] == 1).sum()} ({(df['Target'] == 1).sum()/len(df)*100:.1f}%)")
print(f"  Probabilité moyenne: {df['Risk_Probability'].mean():.3f}")

# Préparer les données
df_clean = df[feature_columns + ['Target']].dropna()
X = df_clean[feature_columns]
y = df_clean['Target']

# Split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# Scaler
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# Modèle avec paramètres ajustés pour plus de nuance
model = XGBClassifier(
    n_estimators=150,
    max_depth=4,  # Moins profond pour plus de généralisation
    learning_rate=0.1,
    subsample=0.9,
    colsample_bytree=0.9,
    min_child_weight=1,
    gamma=0.1,
    random_state=42,
    eval_metric='logloss'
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

# Tests avec différents profils
print("\n🧪 Tests de prédiction avec différents profils:")

test_cases = [
    {
        'name': 'Très faible risque (jeune, sain)',
        'data': [20, 70, 8.5, 0, 5, 0, 6, 0]
    },
    {
        'name': 'Faible risque',
        'data': [25, 80, 7.5, 2, 10, 1, 4, 0]
    },
    {
        'name': 'Risque modéré-faible',
        'data': [30, 95, 6.5, 4, 15, 2, 3, 0]
    },
    {
        'name': 'Risque modéré',
        'data': [35, 110, 6.0, 5, 20, 3, 2, 0]
    },
    {
        'name': 'Risque modéré-élevé',
        'data': [40, 125, 5.5, 7, 25, 4, 1, 0]
    },
    {
        'name': 'Risque élevé',
        'data': [45, 140, 4.5, 8, 30, 4, 1, 1]
    },
    {
        'name': 'Très haut risque',
        'data': [50, 155, 4.0, 10, 40, 5, 0, 1]
    }
]

for case in test_cases:
    test_df = pd.DataFrame([case['data']], columns=feature_columns)
    test_scaled = scaler.transform(test_df)
    proba = model.predict_proba(test_scaled)[0][1] * 100
    
    if proba < 30:
        level = "🟢 FAIBLE"
    elif proba < 70:
        level = "🟡 MODÉRÉ"
    else:
        level = "🔴 ÉLEVÉ"
    
    print(f"  {case['name']:35s}: {proba:5.1f}% {level}")

print("\n🎉 Terminé! Le modèle devrait maintenant donner des résultats plus variés.")
print("Relancez l'application avec: streamlit run app.py")
