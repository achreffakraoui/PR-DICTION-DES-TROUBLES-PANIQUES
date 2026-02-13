"""
Script pour réentraîner le modèle avec les versions actuelles des packages
"""
import pandas as pd
import numpy as np
import pickle
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from xgboost import XGBClassifier

print("=" * 60)
print("🔄 RÉENTRAÎNEMENT DU MODÈLE")
print("=" * 60)

# 1. Chargement des données
print("\n📊 Chargement des données...")
try:
    df = pd.read_csv('Panic_Attack_Extra_Feature_Version.csv')
    print(f"✅ Dataset chargé: {len(df)} patients, {len(df.columns)} features")
except Exception as e:
    print(f"❌ Erreur lors du chargement: {e}")
    exit(1)

# 2. Préparation des données
print("\n🔧 Préparation des données...")

# Sélection des features principales (ajustez selon vos besoins)
feature_columns = [
    'Age', 'Heart_Rate', 'Sleep_Hours', 'Panic_Attack_Frequency',
    'Duration_Minutes', 'Caffeine_Intake', 'Exercise_Frequency', 'Medication'
]

# Vérifier si toutes les colonnes existent
missing_cols = [col for col in feature_columns if col not in df.columns]
if missing_cols:
    print(f"⚠️ Colonnes manquantes: {missing_cols}")
    print(f"📋 Colonnes disponibles: {list(df.columns)}")
    # Utiliser les colonnes disponibles
    available_features = [col for col in feature_columns if col in df.columns]
    feature_columns = available_features
    print(f"✅ Utilisation de {len(feature_columns)} features disponibles")

# Créer une variable cible binaire basée sur la fréquence des attaques
# Si Panic_Attack_Frequency > 5, alors risque élevé (1), sinon faible (0)
if 'Panic_Attack_Frequency' in df.columns:
    df['Target'] = (df['Panic_Attack_Frequency'] > 5).astype(int)
else:
    # Créer une cible aléatoire pour la démo
    print("⚠️ Création d'une cible synthétique pour la démo")
    df['Target'] = np.random.randint(0, 2, size=len(df))

# Nettoyer les données
df_clean = df[feature_columns + ['Target']].dropna()
print(f"✅ Données nettoyées: {len(df_clean)} patients")

X = df_clean[feature_columns]
y = df_clean['Target']

print(f"📊 Distribution de la cible:")
print(f"   - Risque faible (0): {(y == 0).sum()} patients ({(y == 0).sum()/len(y)*100:.1f}%)")
print(f"   - Risque élevé (1): {(y == 1).sum()} patients ({(y == 1).sum()/len(y)*100:.1f}%)")

# 3. Split train/test
print("\n✂️ Séparation train/test...")
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)
print(f"✅ Train: {len(X_train)} patients, Test: {len(X_test)} patients")

# 4. Normalisation
print("\n📏 Normalisation des données...")
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)
print("✅ Normalisation effectuée")

# 5. Entraînement du modèle
print("\n🤖 Entraînement du modèle XGBoost...")
model = XGBClassifier(
    n_estimators=100,
    max_depth=5,
    learning_rate=0.1,
    random_state=42,
    eval_metric='logloss'
)

model.fit(X_train_scaled, y_train)
print("✅ Modèle entraîné")

# 6. Évaluation
print("\n📈 Évaluation du modèle...")
from sklearn.metrics import accuracy_score, roc_auc_score, classification_report

y_pred = model.predict(X_test_scaled)
y_pred_proba = model.predict_proba(X_test_scaled)[:, 1]

accuracy = accuracy_score(y_test, y_pred)
try:
    roc_auc = roc_auc_score(y_test, y_pred_proba)
    print(f"✅ Accuracy: {accuracy:.3f}")
    print(f"✅ ROC-AUC: {roc_auc:.3f}")
except:
    print(f"✅ Accuracy: {accuracy:.3f}")
    print("⚠️ ROC-AUC non calculable (une seule classe dans test)")

# 7. Feature importance
print("\n🔬 Importance des features:")
feature_importance = pd.DataFrame({
    'feature': feature_columns,
    'importance': model.feature_importances_
}).sort_values('importance', ascending=False)

for idx, row in feature_importance.iterrows():
    print(f"   {row['feature']:25s}: {row['importance']:.3f}")

# 8. Sauvegarde des modèles
print("\n💾 Sauvegarde des modèles...")
try:
    with open('panic_model_final.pkl', 'wb') as f:
        pickle.dump(model, f)
    print("✅ Modèle sauvegardé: panic_model_final.pkl")
    
    with open('scaler_final.pkl', 'wb') as f:
        pickle.dump(scaler, f)
    print("✅ Scaler sauvegardé: scaler_final.pkl")
    
    # Sauvegarder aussi les noms des features
    with open('feature_names.pkl', 'wb') as f:
        pickle.dump(feature_columns, f)
    print("✅ Feature names sauvegardés: feature_names.pkl")
    
except Exception as e:
    print(f"❌ Erreur lors de la sauvegarde: {e}")
    exit(1)

# 9. Test de rechargement
print("\n🧪 Test de rechargement des modèles...")
try:
    with open('panic_model_final.pkl', 'rb') as f:
        model_loaded = pickle.load(f)
    with open('scaler_final.pkl', 'rb') as f:
        scaler_loaded = pickle.load(f)
    print("✅ Modèles rechargés avec succès")
    
    # Test de prédiction
    test_sample = X_test.iloc[0:1]
    test_scaled = scaler_loaded.transform(test_sample)
    prediction = model_loaded.predict_proba(test_scaled)
    print(f"✅ Test de prédiction réussi: {prediction[0][1]*100:.1f}% de risque")
    
except Exception as e:
    print(f"❌ Erreur lors du rechargement: {e}")
    exit(1)

print("\n" + "=" * 60)
print("🎉 RÉENTRAÎNEMENT TERMINÉ AVEC SUCCÈS !")
print("=" * 60)
print("\n📝 Fichiers créés:")
print("   - panic_model_final.pkl")
print("   - scaler_final.pkl")
print("   - feature_names.pkl")
print("\n🚀 Vous pouvez maintenant lancer l'application:")
print("   streamlit run app.py")
