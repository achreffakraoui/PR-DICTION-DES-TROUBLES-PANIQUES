# 🚀 GUIDE DE DÉMARRAGE RAPIDE

## Installation en 3 étapes

### 1️⃣ Installer les dépendances

```bash
pip install -r requirements.txt
```

### 2️⃣ Tester le système (optionnel)

```bash
python test_model.py
```

### 3️⃣ Lancer l'application

```bash
streamlit run app.py
```

L'application s'ouvrira automatiquement dans votre navigateur à l'adresse:
**http://localhost:8501**

---

## 🎯 Utilisation Rapide

### Faire une prédiction

1. Allez dans l'onglet **🔮 Prédiction**
2. Ajustez les paramètres du patient avec les sliders:
   - 👤 Âge
   - ❤️ Fréquence Cardiaque
   - 😴 Heures de Sommeil
   - 🔄 Fréquence Attaques
   - ⏱️ Durée
   - ☕ Caféine
   - 🏃 Exercice
   - 💊 Médication
3. Cliquez sur **🔍 ANALYSER LE RISQUE**
4. Consultez le résultat et les recommandations

### Exemple de test

**Patient type:**
- Âge: 35 ans
- Fréquence cardiaque: 110 bpm
- Sommeil: 4 heures
- Fréquence attaques: 7/mois
- Durée: 20 minutes
- Caféine: 4 tasses/jour
- Exercice: 2 fois/semaine
- Médication: Non

**Résultat attendu:** Risque modéré à élevé avec recommandations d'amélioration du sommeil et réduction de la caféine.

---

## 📊 Explorer les données

1. Allez dans l'onglet **📊 Analyse de Données**
2. Consultez les statistiques du dataset
3. Explorez les graphiques interactifs
4. Visualisez les corrélations entre features

---

## 🐛 Résolution de problèmes

### Erreur: "Module not found"
```bash
pip install --upgrade -r requirements.txt
```

### Erreur: "Cannot load model"
Vérifiez que les fichiers suivants sont présents:
- `panic_model_final.pkl`
- `scaler_final.pkl`
- `Panic_Attack_Extra_Feature_Version.csv`

### Port déjà utilisé
```bash
streamlit run app.py --server.port 8502
```

---

## 🌐 Déploiement en Production

### Streamlit Cloud (Gratuit)

1. Créez un compte sur [streamlit.io](https://streamlit.io)
2. Connectez votre repository GitHub
3. Sélectionnez `app.py` comme fichier principal
4. Déployez en un clic!

### Docker (Avancé)

```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
EXPOSE 8501
CMD ["streamlit", "run", "app.py"]
```

```bash
docker build -t panic-prediction .
docker run -p 8501:8501 panic-prediction
```

---

## 💡 Conseils d'utilisation

- **Screening rapide**: Utilisez les valeurs par défaut et ajustez uniquement les paramètres clés
- **Analyse approfondie**: Explorez l'onglet Analyse pour comprendre les patterns
- **Documentation**: Consultez l'onglet Documentation pour les détails méthodologiques

---

## 📞 Support

En cas de problème:
1. Vérifiez la section "Résolution de problèmes" ci-dessus
2. Consultez le README.md complet
3. Ouvrez une issue sur GitHub

---

**Prêt à commencer? Lancez simplement:**

```bash
streamlit run app.py
```

🎉 **Bonne utilisation!**
