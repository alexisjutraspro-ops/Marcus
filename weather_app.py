#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script pour afficher la météo de Québec en temps réel via une page web
"""

from flask import Flask, render_template, request, jsonify
import requests
import json
from datetime import datetime
import webbrowser
import threading
import time

app = Flask(__name__)

# Coordonnées de Québec
QUEBEC_LAT = 46.8139
QUEBEC_LON = -71.2080
QUEBEC_CITY = "Québec"

# API Open-Meteo (gratuite, sans clé API nécessaire)
WEATHER_API = "https://api.open-meteo.com/v1/forecast"

def get_weather():
    """
    Récupère les données météorologiques en temps réel pour Québec
    Utilise l'API Open-Meteo qui ne nécessite pas de clé API
    """
    try:
        params = {
            "latitude": QUEBEC_LAT,
            "longitude": QUEBEC_LON,
            "current": "temperature_2m,relative_humidity_2m,weather_code,wind_speed_10m,weather_code",
            "timezone": "America/Toronto"
        }
        
        response = requests.get(WEATHER_API, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()
        
        current = data.get("current", {})
        
        weather_info = {
            "city": QUEBEC_CITY,
            "temperature": round(current.get("temperature_2m", 0), 1),
            "humidity": current.get("relative_humidity_2m", 0),
            "wind_speed": round(current.get("wind_speed_10m", 0), 1),
            "weather_code": current.get("weather_code", 0),
            "timezone": data.get("timezone", ""),
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        
        # Interprétation du code météorologique
        weather_descriptions = {
            0: "Ciel dégagé",
            1: "Partiellement nuageux",
            2: "Nuageux",
            3: "Couvert",
            45: "Brumeux",
            48: "Brumeux givrant",
            51: "Bruine légère",
            53: "Bruine modérée",
            55: "Bruine forte",
            61: "Pluie légère",
            63: "Pluie modérée",
            65: "Pluie forte",
            71: "Neige légère",
            73: "Neige modérée",
            75: "Neige forte",
            77: "Grains de neige",
            80: "Averses légères",
            81: "Averses modérées",
            82: "Averses violentes",
            85: "Averses de neige légères",
            86: "Averses de neige fortes",
            95: "Orage",
            96: "Orage avec grêle légère",
            99: "Orage avec grêle forte"
        }
        
        weather_info["description"] = weather_descriptions.get(
            weather_info["weather_code"], 
            "Condition inconnue"
        )
        
        return weather_info
    
    except requests.exceptions.RequestException as e:
        print(f"Erreur lors de la récupération des données météo: {e}")
        return {
            "city": QUEBEC_CITY,
            "temperature": "N/A",
            "humidity": "N/A",
            "wind_speed": "N/A",
            "description": "Erreur de connexion",
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }

def get_weather_for_coords(lat, lon):
    """
    Récupère les données météorologiques pour des coordonnées spécifiques
    """
    try:
        params = {
            "latitude": lat,
            "longitude": lon,
            "current": "temperature_2m,relative_humidity_2m,weather_code,wind_speed_10m,weather_code",
            "timezone": "America/Toronto"
        }
        
        response = requests.get(WEATHER_API, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()
        
        current = data.get("current", {})
        
        weather_info = {
            "temperature": round(current.get("temperature_2m", 0), 1),
            "humidity": current.get("relative_humidity_2m", 0),
            "wind_speed": round(current.get("wind_speed_10m", 0), 1),
            "weather_code": current.get("weather_code", 0),
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        
        # Interprétation du code météorologique
        weather_descriptions = {
            0: "Ciel dégagé",
            1: "Partiellement nuageux",
            2: "Nuageux",
            3: "Couvert",
            45: "Brumeux",
            48: "Brumeux givrant",
            51: "Bruine légère",
            53: "Bruine modérée",
            55: "Bruine forte",
            61: "Pluie légère",
            63: "Pluie modérée",
            65: "Pluie forte",
            71: "Neige légère",
            73: "Neige modérée",
            75: "Neige forte",
            77: "Grains de neige",
            80: "Averses légères",
            81: "Averses modérées",
            82: "Averses violentes",
            85: "Averses de neige légères",
            86: "Averses de neige fortes",
            95: "Orage",
            96: "Orage avec grêle légère",
            99: "Orage avec grêle forte"
        }
        
        weather_info["description"] = weather_descriptions.get(
            weather_info["weather_code"], 
            "Condition inconnue"
        )
        
        return weather_info
    
    except requests.exceptions.RequestException as e:
        print(f"Erreur lors de la récupération des données météo pour {lat}, {lon}: {e}")
        return {
            "temperature": "N/A",
            "humidity": "N/A",
            "wind_speed": "N/A",
            "description": "Erreur de connexion",
            "weather_code": 0,
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }

@app.route('/')
def index():
    """Route principale qui affiche la page météo"""
    weather_data = get_weather()
    return render_template('index.html', weather=weather_data)

def normalize_longitude(lon):
    """Normaliser la longitude dans l'intervalle [-180, 180]"""
    while lon < -180:
        lon += 360
    while lon > 180:
        lon -= 360
    return lon


@app.route('/api/weather')
def api_weather():
    """API pour récupérer la météo par coordonnées"""
    try:
        lat = request.args.get('lat', type=float)
        lon = request.args.get('lon', type=float)

        if lat is None or lon is None:
            return jsonify({"error": "Paramètres lat et lon requis"}), 400

        # Normaliser longitude pour la cas des valeurs hors plage -180..180
        lon = normalize_longitude(lon)

        # Validation des coordonnées
        if not (-90 <= lat <= 90) or not (-180 <= lon <= 180):
            return jsonify({"error": "Coordonnées invalides"}), 400

        # Récupérer la météo pour ces coordonnées
        weather_data = get_weather_for_coords(lat, lon)

        return jsonify(weather_data)

    except Exception as e:
        return jsonify({"error": str(e)}), 500

def open_browser():
    """Ouvre le navigateur après un court délai pour que le serveur soit prêt"""
    time.sleep(2)  # Attendre que le serveur démarre
    webbrowser.open('http://localhost:5000')

if __name__ == '__main__':
    print("🌤️  Application météo démarrée!")
    print("📍 La page web s'ouvre automatiquement...")
    print("Appuyez sur Ctrl+C pour arrêter le serveur")
    
    # Ouvrir le navigateur dans un thread séparé
    browser_thread = threading.Thread(target=open_browser)
    browser_thread.daemon = True
    browser_thread.start()
    
    app.run(debug=True, host='localhost', port=5000)
