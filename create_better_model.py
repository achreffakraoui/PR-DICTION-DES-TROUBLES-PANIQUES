"""
Créer un modèle amélioré avec de meilleures prédictions
"""
import pandas as pd
import numpy as np
import pickle
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from xgboost import XGBClassifier

print("🔄 Création d'un modèle amélioré...")

# Charger les données
df = pd.read_csv('Panic_Attack_Extra_Feature_Version.csv')

# Features
feature_columns = [
    'Age', 'Heart_Rate', 'Sleep_Hours', 'Panic_Attack_Frequency',
    'Duration_Minutes', 'Caffeine_Intake', 'Exercise_Frequency', 'Medication'
]

# Créer une cible plus nuancée basée sur plusieurs facteurs
def calculate_risk(row):
    """Calcule un score de risque basé sur plusieurs facteurs"""
    risk_score = 0
    
    # Fréquence des attaques (poids: 30%)
    if row['Panic_Attack_Frequency'] > 7:
        risk_score += 30
    elif row['Panic_Attack_Frequency'] > 4:
        risk_score += 15
    
    # Fréquence cardiaque (poids: 25%)
    if row['Heart_Rate'] > 130:
        risk_score += 25
    elif row['Heart_Rate'] > 110:
        risk_score += 15
    elif row['Heart_Rate'] > 90:
        risk_score += 5
    
    # Sommeil (poids: 20%)
    if row['Sleep_Hours'] < 5:
        risk_score += 20
    elif row['Sleep_Hours'] < 6:
        risk_score += 10
    
    # Durée des attaques (poids: 15%)
    if row['Duration_Minutes'] > 30:
        risk_score += 15
    elif row['Duration_Minutes'] > 20:
        risk_score += 8
    
    # Caféine (poids: 10%)
    if row['Caffeine_Intake'] > 4:
        risk_score += 10
    elif row['Caffeine_Intake'] > 3:
        risk_score += 5
    
    # Exercice (inversé - moins d'exercice = plus de risque)
    if row['Exercise_Frequency'] < 2:
        risk_score += 5
    
    # Médication
    if row['Medication'] == 1:
        risk_score += 5
    
    # Convertir en classe binaire
    return 1 if risk_score > 50 else 0

# Appliquer la fonction
df['Target'] = df.apply(calculate_risk, axis=1)

print(f"Distribution de la cible:")
print(f"  Risque faible (0): {(df['Target'] == 0).sum()} ({(df['Target'] == 0).sum()/len(df)*100:.1f}%)")
print(f"  Risque élevé (1): {(df['Target'] == 1).sum()} ({(df['Target'] == 1).sum()/len(df)*100:.1f}%)")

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

# Modèle avec meilleurs paramètres
model = XGBClassifier(
    n_estimators=200,
    max_depth=6,
    learning_rate=0.05,
    subsample=0.8,
    colsample_bytree=0.8,
    random_state=42,
    eval_metric='logloss',
    scale_pos_weight=len(y_train[y_train==0])/len(y_train[y_train==1])  # Équilibrer les classes
)

print("\n🤖 Entraînement du modèle...")
model.fit(X_train_scaled, y_train)

# Évaluation
from sklearn.metrics import accuracy_score, roc_auc_score, classification_report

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
print("\n🧪 Tests de prédiction:")

test_cases = [
    {
        'name': 'Patient à faible risque',
        'data': [25, 75, 8.0, 1, 10, 1, 5, 0]
    },
    {
        'name': 'Patient à risque modéré',
        'data': [35, 110, 6.0, 5, 20, 3, 2, 0]
    },
    {
        'name': 'Patient à risque élevé',
        'data': [45, 145, 4.0, 9, 35, 5, 0, 1]
    }
]

for case in test_cases:
    test_df = pd.DataFrame([case['data']], columns=feature_columns)
    test_scaled = scaler.transform(test_df)
    proba = model.predict_proba(test_scaled)[0][1] * 100
    print(f"  {case['name']:30s}: {proba:.1f}%")

print("\n🎉 Terminé! Relancez l'application.")
