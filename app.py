from flask import Flask, render_template, request, jsonify
from weather import weather_app

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api/weather")
def weather():
    city = request.args.get("city", "").strip()
    if not city:
        return jsonify({"error": "Please enter a city name."}), 400

    w = weather_app(city)
    if not w.get_coordinates() or not w.get_weather_data():
        return jsonify({"error": w.error}), 404

    return jsonify(w.get_summary())


if __name__ == "__main__":
    app.run(debug=False)