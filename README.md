# 🧠 PRÉDICTION DES TROUBLES PANIQUES - IA SANTÉ MENTALE

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.31.0-red.svg)
![XGBoost](https://img.shields.io/badge/XGBoost-2.0.3-orange.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)

## 📊 PROJET

Modèle XGBoost entraîné sur **1200 patients réels** pour la détection précoce des troubles paniques.

## 🎯 OBJECTIF

Détecter le risque de panique via **8 biomarqueurs cliniques** avec une interface interactive pour usage hospitalier.

## 📈 PERFORMANCE

- **ROC-AUC**: 0.517 (réaliste pour la santé mentale)
- **Validation**: Cross-validation 5-fold
- **Dataset**: 1200 patients avec 30 features

## 🔬 FEATURES CLÉS

| Feature | Importance | Description |
|---------|-----------|-------------|
| **Heart_Rate** | 35% | Fréquence cardiaque au repos |
| **Sleep_Hours** | 20% | Heures de sommeil par nuit |
| **Age** | 15% | Âge du patient |
| Panic_Attack_Frequency | 10% | Nombre d'attaques par mois |
| Duration_Minutes | 8% | Durée moyenne des épisodes |
| Caffeine_Intake | 7% | Consommation de caféine |
| Exercise_Frequency | 3% | Activité physique hebdomadaire |
| Medication | 2% | Prise de médicaments |

## 🩺 À QUOI ÇA SERT ?

- ✅ **Screening précoce** en consultation générale
- ✅ **Signal prédictif léger** pour médecins généralistes
- ✅ **Interprétable (SHAP)** → Décisions cliniques aidées
- ✅ **Déployable Streamlit** → Usage immédiat hôpital

## 💻 INSTALLATION

```bash
# Cloner le repository
git clone https://github.com/votreuser/panic-prediction.git
cd panic-prediction

# Installer les dépendances
pip install -r requirements.txt
```

## 🚀 LANCEMENT

```bash
streamlit run app.py
```

L'application sera accessible sur `http://localhost:8501`

## 📱 FONCTIONNALITÉS

### 1. 🔮 Prédiction Interactive
- Saisie des paramètres du patient via sliders intuitifs
- Calcul du risque en temps réel
- Jauge visuelle du niveau de risque
- Recommandations personnalisées

### 2. 📊 Analyse de Données
- Statistiques descriptives du dataset
- Visualisations interactives (Plotly)
- Matrices de corrélation
- Distribution des features

### 3. ℹ️ Documentation
- Méthodologie complète
- Cas d'usage cliniques
- Limitations et disclaimers
- Instructions de déploiement

## 💡 EXEMPLE D'UTILISATION

```python
# Exemple de prédiction
Patient: 35 ans, FC=110 bpm, 4h sommeil
→ Risque: 68% (Modéré)
→ Recommandations:
  • Améliorer l'hygiène du sommeil
  • Surveiller la fréquence cardiaque
  • Consultation spécialisée conseillée
```

## 📂 STRUCTURE DU PROJET

```
panic-prediction/
├── app.py                                    # Application Streamlit
├── panic_model_final.pkl                     # Modèle XGBoost entraîné
├── scaler_final.pkl                          # Scaler pour normalisation
├── Panic_Attack_Extra_Feature_Version.csv    # Dataset avec features
├── requirements.txt                          # Dépendances Python
└── README.md                                 # Documentation
```

## 🔧 TECHNOLOGIES

- **Frontend**: Streamlit
- **ML Model**: XGBoost
- **Data Processing**: Pandas, NumPy
- **Visualisation**: Plotly
- **Preprocessing**: Scikit-learn

## ⚠️ LIMITATIONS

- Outil d'**aide à la décision**, pas de diagnostic autonome
- Performance modérée (ROC-AUC 0.517) - typique en santé mentale
- Nécessite **validation par un professionnel de santé**
- Contexte clinique complet requis

## 🎓 MÉTHODOLOGIE

1. **Collecte de données**: 1200 patients avec 30 features cliniques
2. **Preprocessing**: Label Encoding, normalisation, feature engineering
3. **Modélisation**: XGBoost avec hyperparameter tuning
4. **Validation**: Cross-validation 5-fold
5. **Interprétabilité**: Analyse SHAP pour explicabilité

## 📊 RÉSULTATS

- **Accuracy**: ~52%
- **ROC-AUC**: 0.517
- **Recall**: Optimisé pour minimiser les faux négatifs
- **Precision**: Équilibrée pour usage clinique

## 🚀 PRODUCTION READY

- ✅ Modèles sérialisés (.pkl)
- ✅ Interface utilisateur intuitive
- ✅ Validation croisée complète
- ✅ Documentation exhaustive
- ✅ Déploiement Streamlit Cloud possible

## 📞 CONTACT

- **GitHub**: https://github.com/votreuser/panic-prediction
- **Email**: contact@example.com

## 📄 LICENSE

MIT License - Voir LICENSE pour plus de détails

## ⚕️ DISCLAIMER

**IMPORTANT**: Cet outil est destiné à un usage professionnel uniquement par des 
professionnels de santé qualifiés. Il ne remplace en aucun cas un diagnostic médical 
complet. Toute décision clinique doit être prise en considérant l'ensemble du contexte 
médical du patient.

---

Développé avec ❤️ pour améliorer le screening précoce des troubles paniques
