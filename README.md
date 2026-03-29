# 🌤️ Application Météo - Québec

Une application Python qui affiche la météo en temps réel de Québec via une page web interactive.

## 🚀 Fonctionnalités

- ✅ Récupération de la météo en temps réel pour Québec
- ✅ Page web interactive et responsive
- ✅ Affichage de la température, humidité et vitesse du vent
- ✅ API gratuite (Open-Meteo - pas de clé requise)
- ✅ Actualisation automatique toutes les 5 minutes
- ✅ Design moderne avec gradient et animations

## 📋 Prérequis

- Python 3.7 ou supérieur
- pip (gestionnaire de paquets Python)

## 📦 Installation

1. **Clonez ou ouvrez le projet à partir du dossier:**
   ```bash
   cd "chemin/vers/votre/dossier/Marcus"
   ```

2. **Installez les dépendances:**
   ```bash
   pip install -r requirements.txt
   ```

## 🎯 Utilisation

1. **Lancez l'application:**
   ```bash
   python weather_app.py
   ```

2. **Ouvrez votre navigateur:**
   - Allez à `http://localhost:5000`

3. **Affichage:**
   - Température actuelle en °C
   - Condition météorologique (ciel dégagé, nuageux, pluie, neige, etc.)
   - Humidité relative (%)
   - Vitesse du vent (km/h)
   - Heure de la dernière mise à jour

4. **Arrêt:**
   - Appuyez sur `Ctrl+C` dans le terminal

## 📁 Structure du projet

```
Marcus/
├── weather_app.py          # Application Flask principale
├── requirements.txt        # Dépendances Python
├── README.md              # Ce fichier
└── templates/
    └── index.html         # Page HTML de l'interface
```

## 🔗 API Utilisée

- **Open-Meteo**: https://open-meteo.com/
  - API météo gratuite sans authentification
  - Données en temps réel précises
  - Limites généreuses pour usage personnel

## 🎨 Personnalisation

### Changer de ville
Modifiez les variables dans `weather_app.py`:
```python
QUEBEC_LAT = 46.8139
QUEBEC_LON = -71.2080
QUEBEC_CITY = "Québec"
```

### Changer le port
Modifiez la dernière ligne de `weather_app.py`:
```python
app.run(debug=True, host='localhost', port=5000)  # Changez 5000 à votre port
```

### Changer l'intervalle d'actualisation
Dans `templates/index.html`, modifiez cette ligne:
```javascript
setInterval(function() {
    location.reload();
}, 300000);  // 300000 ms = 5 minutes
```

## 🐛 Dépannage

**Erreur: "ModuleNotFoundError: No module named 'flask'"**
- Solution: Lancez `pip install -r requirements.txt`

**Erreur de connexion à l'API**
- Vérifiez votre connexion Internet
- Vérifiez que le service Open-Meteo est accessible

**Port 5000 déjà utilisé**
- Modifiez le port dans `app.run()` (ex: 5001, 8000, etc.)

## 📝 Licence

Libre d'utilisation pour usage personnel et éducatif.

## 💡 Améliorations futures possibles

- Prévisions sur 7 jours
- Sélection de plusieurs villes
- Graphiques d'historique
- Notifications météorologiques
- Sauvegarde des préférences
- API météo alternative (OpenWeatherMap)

---

**Créé avec ❤️ pour Québec**
