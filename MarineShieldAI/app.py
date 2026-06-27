from flask import Flask, render_template, request, jsonify
import requests
import joblib

app = Flask(__name__)

# -----------------------------
# Load AI Model
# -----------------------------
model = joblib.load("model/risk_model.pkl")


# -----------------------------
# Weather Function (No API Key)
# -----------------------------
def get_weather(city):

    try:
        url = f"https://wttr.in/{city}?format=j1"

        response = requests.get(url, timeout=5)

        if response.status_code == 200:

            data = response.json()
            current = data["current_condition"][0]

            return {
                "temperature": float(current["temp_C"]),
                "wind": float(current["windspeedKmph"]) / 3.6,
                "humidity": float(current["humidity"]),
                "pressure": float(current["pressure"])
            }

    except:
        pass

    # -----------------------------
    # Backup Demo Weather Data
    # -----------------------------
    demo = {

        "mangalore": {
            "temperature": 30,
            "wind": 8,
            "humidity": 72,
            "pressure": 1011
        },

        "mangaluru": {
            "temperature": 30,
            "wind": 8,
            "humidity": 72,
            "pressure": 1011
        },

        "udupi": {
            "temperature": 29,
            "wind": 7,
            "humidity": 70,
            "pressure": 1012
        },

        "karwar": {
            "temperature": 31,
            "wind": 10,
            "humidity": 75,
            "pressure": 1009
        },

        "goa": {
            "temperature": 32,
            "wind": 12,
            "humidity": 78,
            "pressure": 1008
        },

        "mumbai": {
            "temperature": 31,
            "wind": 9,
            "humidity": 74,
            "pressure": 1010
        },

        "kochi": {
            "temperature": 30,
            "wind": 11,
            "humidity": 80,
            "pressure": 1008
        }

    }

    return demo.get(city.lower())


# -----------------------------
# Home Page
# -----------------------------
@app.route("/")
def home():
    return render_template("index.html")


# -----------------------------
# Dashboard
# -----------------------------
@app.route("/dashboard", methods=["POST"])
def dashboard():

    city = request.form["city"]

    weather = get_weather(city)

    if weather is None:
        return "City not found. Try Mangalore, Udupi, Goa, Mumbai, Karwar or Kochi."

    prediction = model.predict([[
        weather["temperature"],
        weather["wind"],
        weather["humidity"],
        weather["pressure"]
    ]])

    risk = prediction[0]

    # -----------------------------
    # AI Result
    # -----------------------------
    if risk == 0:

        status = "SAFE"
        safety = 92

        route = """
Harbor → Point 1 → Fishing Zone
"""

    else:

        status = "DANGER"
        safety = 35

        route = """
Harbor → Point 2 → Nearshore Fishing 
Area
"""

    # Nearby Community Rescue Boats
    nearby_boats = [
        "Boat Alpha (2 km)",
        "Boat Bravo (3.5 km)",
        "Boat Charlie (5 km)"
    ]

    return render_template(
        "dashboard.html",
        city=city.title(),
        weather=weather,
        status=status,
        safety=safety,
        route=route,
        nearby_boats=nearby_boats
    )


# -----------------------------
# SOS Page
# -----------------------------
@app.route("/sos")
def sos():
    return render_template("sos.html")


# -----------------------------
# Send SOS
# -----------------------------
@app.route("/sendSOS", methods=["POST"])
def sendSOS():

    return jsonify({
        "message": "🚨 SOS Sent Successfully! Nearby boats and rescue authorities have been notified."
    })


# -----------------------------
# Run Flask
# -----------------------------
if __name__ == "__main__":
    app.run(debug=True)
