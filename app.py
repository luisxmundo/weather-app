from flask import Flask, render_template, request, jsonify
import requests
from datetime import datetime, timedelta

app = Flask(__name__)

GEOCODING_URL = "https://geocoding-api.open-meteo.com/v1/search"
WEATHER_URL = "https://api.open-meteo.com/v1/forecast"


def get_coordinates(city):
    try:
        response = requests.get(GEOCODING_URL, params={"name": city, "count": 1})
        response.raise_for_status()
        data = response.json()

        if "results" not in data or len(data["results"]) == 0:
            return None

        result = data["results"][0]
        return {
            "name": result["name"],
            "latitude": result["latitude"],
            "longitude": result["longitude"]
        }
    except requests.exceptions.RequestException:
        return "error"


def get_weather(lat, lon):
    try:
        today = datetime.utcnow().date()
        start_date = today - timedelta(days=2)
        end_date = today + timedelta(days=2)

        response = requests.get(WEATHER_URL, params={
            "latitude": lat,
            "longitude": lon,
            "daily": "temperature_2m_max,temperature_2m_min",
            "timezone": "auto",
            "start_date": start_date.isoformat(),
            "end_date": end_date.isoformat()
        })
        response.raise_for_status()
        data = response.json()

        return data.get("daily", None)
    except requests.exceptions.RequestException:
        return "error"


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/weather", methods=["POST"])
def weather():
    city = request.json.get("city")

    if not city:
        return jsonify({"error": "Debes ingresar una ciudad"}), 400

    coords = get_coordinates(city)

    if coords == "error":
        return jsonify({"error": "Error de conexión con Geocoding API"}), 500

    if coords is None:
        return jsonify({"error": "Ciudad no encontrada"}), 404

    weather = get_weather(coords["latitude"], coords["longitude"])

    if weather == "error":
        return jsonify({"error": "Error al obtener el clima"}), 500

    if weather is None:
        return jsonify({"error": "Datos no disponibles"}), 500

    return jsonify({
        "city": coords["name"],
        "latitude": coords["latitude"],
        "longitude": coords["longitude"],
        "dates": weather["time"],
        "temp_max": weather["temperature_2m_max"],
        "temp_min": weather["temperature_2m_min"]
    })


if __name__ == "__main__":
    app.run(debug=True)
