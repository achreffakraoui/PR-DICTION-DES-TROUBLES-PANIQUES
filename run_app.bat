@echo off
echo ========================================
echo  LANCEMENT DE L'APPLICATION
echo  Prediction des Troubles Paniques
echo ========================================
echo.

REM Vérifier si Python est installé
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERREUR] Python n'est pas installe ou n'est pas dans le PATH
    echo Telechargez Python depuis https://www.python.org/
    pause
    exit /b 1
)

echo [OK] Python detecte
echo.

REM Vérifier si les dépendances sont installées
echo Verification des dependances...
pip show streamlit >nul 2>&1
if errorlevel 1 (
    echo [INFO] Installation des dependances...
    pip install -r requirements.txt
    if errorlevel 1 (
        echo [ERREUR] Echec de l'installation des dependances
        pause
        exit /b 1
    )
) else (
    echo [OK] Dependances installees
)

echo.
echo ========================================
echo  Lancement de l'application...
echo  L'application s'ouvrira dans votre navigateur
echo  URL: http://localhost:8501
echo ========================================
echo.
echo Appuyez sur Ctrl+C pour arreter l'application
echo.

streamlit run app.py

pause
