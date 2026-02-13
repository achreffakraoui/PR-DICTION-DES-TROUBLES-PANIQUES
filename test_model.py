"""
Script de test pour vérifier le chargement et le fonctionnement du modèle
"""
import pickle
import pandas as pd
import numpy as np

def test_model_loading():
    """Test le chargement des modèles"""
    print("🔍 Test de chargement des modèles...")
    
    try:
        with open('panic_model_final.pkl', 'rb') as f:
            model = pickle.load(f)
        print("✅ Modèle chargé avec succès")
        
        with open('scaler_final.pkl', 'rb') as f:
            scaler = pickle.load(f)
        print("✅ Scaler chargé avec succès")
        
        return model, scaler
    except Exception as e:
        print(f"❌ Erreur lors du chargement: {e}")
        return None, None

def test_prediction(model, scaler):
    """Test une prédiction simple"""
    print("\n🔮 Test de prédiction...")
    
    # Exemple de patient
    test_data = pd.DataFrame({
        'Age': [35],
        'Heart_Rate': [110],
        'Sleep_Hours': [4.0],
        'Panic_Attack_Frequency': [7],
        'Duration_Minutes': [20],
        'Caffeine_Intake': [4],
        'Exercise_Frequency': [2],
        'Medication': [0]
    })
    
    print(f"\n📊 Patient test:")
    print(f"  - Âge: 35 ans")
    print(f"  - Fréquence cardiaque: 110 bpm")
    print(f"  - Heures de sommeil: 4h")
    print(f"  - Fréquence attaques: 7/mois")
    
    try:
        # Prédiction
        prediction = model.predict(test_data)[0]
        prediction_proba = model.predict_proba(test_data)[0]
        risk_score = prediction_proba[1] * 100
        
        print(f"\n✅ Prédiction réussie!")
        print(f"  - Classe prédite: {prediction}")
        print(f"  - Probabilité risque: {risk_score:.1f}%")
        print(f"  - Niveau: {'🚨 ÉLEVÉ' if risk_score > 70 else '⚠️ MODÉRÉ' if risk_score > 30 else '✅ FAIBLE'}")
        
        return True
    except Exception as e:
        print(f"❌ Erreur lors de la prédiction: {e}")
        return False

def test_data_loading():
    """Test le chargement des données"""
    print("\n📊 Test de chargement des données...")
    
    try:
        df = pd.read_csv('Panic_Attack_Extra_Feature_Version.csv')
        print(f"✅ Dataset chargé: {len(df)} patients, {len(df.columns)} features")
        print(f"\n📈 Statistiques rapides:")
        print(f"  - Âge moyen: {df['Age'].mean():.1f} ans")
        print(f"  - FC moyenne: {df['Heart_Rate'].mean():.0f} bpm")
        print(f"  - Sommeil moyen: {df['Sleep_Hours'].mean():.1f}h")
        return True
    except Exception as e:
        print(f"❌ Erreur lors du chargement des données: {e}")
        return False

def main():
    print("=" * 60)
    print("🧠 TEST DU SYSTÈME DE PRÉDICTION DES TROUBLES PANIQUES")
    print("=" * 60)
    
    # Test 1: Chargement des modèles
    model, scaler = test_model_loading()
    
    # Test 2: Chargement des données
    data_ok = test_data_loading()
    
    # Test 3: Prédiction
    if model and scaler:
        pred_ok = test_prediction(model, scaler)
    else:
        pred_ok = False
    
    # Résumé
    print("\n" + "=" * 60)
    print("📋 RÉSUMÉ DES TESTS")
    print("=" * 60)
    print(f"Modèles: {'✅ OK' if model and scaler else '❌ ÉCHEC'}")
    print(f"Données: {'✅ OK' if data_ok else '❌ ÉCHEC'}")
    print(f"Prédiction: {'✅ OK' if pred_ok else '❌ ÉCHEC'}")
    
    if model and scaler and data_ok and pred_ok:
        print("\n🎉 Tous les tests sont passés! Vous pouvez lancer l'application:")
        print("   streamlit run app.py")
    else:
        print("\n⚠️ Certains tests ont échoué. Vérifiez les fichiers .pkl et .csv")

if __name__ == "__main__":
    main()
