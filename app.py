from flask import Flask, render_template_string, request
import requests

app = Flask(__name__)

HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head><title>Weather Forecast App</title></head>
<body style="font-family: Arial; text-align: center; margin-top: 50px;">
    <h2>Simple Weather Forecast App</h2>
    <form method="get">
        <input type="text" name="city" placeholder="Enter city (e.g., Kochi)" value="{{ city }}">
        <button type="submit">Get Weather</button>
    </form>
    {% if weather %}
        <h3>{{ city }}: {{ weather.temperature }}°C | Wind: {{ weather.windspeed }} km/h</h3>
    {% elif error %}
        <p style="color: red;">{{ error }}</p>
    {% endif %}
</body>
</html>
"""

@app.route("/")
def home():
    city = request.args.get("city", "Kochi")
    weather = None
    error = None
    try:
        geo_url = f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=1"
        geo_res = requests.get(geo_url, timeout=5).json()
        if "results" in geo_res:
            lat = geo_res["results"][0]["latitude"]
            lon = geo_res["results"][0]["longitude"]
            w_url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true"
            w_res = requests.get(w_url, timeout=5).json()
            weather = w_res.get("current_weather")
        else:
            error = "City not found!"
    except Exception as e:
        error = f"Error fetching weather: {e}"
    return render_template_string(HTML_TEMPLATE, city=city, weather=weather, error=error)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
