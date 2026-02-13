#!/bin/bash

echo "========================================"
echo " LANCEMENT DE L'APPLICATION"
echo " Prédiction des Troubles Paniques"
echo "========================================"
echo ""

# Vérifier si Python est installé
if ! command -v python3 &> /dev/null; then
    echo "[ERREUR] Python3 n'est pas installé"
    echo "Installez Python depuis https://www.python.org/"
    exit 1
fi

echo "[OK] Python détecté"
echo ""

# Vérifier si les dépendances sont installées
echo "Vérification des dépendances..."
if ! python3 -c "import streamlit" &> /dev/null; then
    echo "[INFO] Installation des dépendances..."
    pip3 install -r requirements.txt
    if [ $? -ne 0 ]; then
        echo "[ERREUR] Échec de l'installation des dépendances"
        exit 1
    fi
else
    echo "[OK] Dépendances installées"
fi

echo ""
echo "========================================"
echo " Lancement de l'application..."
echo " L'application s'ouvrira dans votre navigateur"
echo " URL: http://localhost:8501"
echo "========================================"
echo ""
echo "Appuyez sur Ctrl+C pour arrêter l'application"
echo ""

streamlit run app.py
