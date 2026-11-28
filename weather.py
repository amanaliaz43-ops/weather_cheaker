import requests

codes = {0 : "Clear sky", 1 : "Mainly clear", 2 : "Partly cloudy", 3 : "Overcast", 45 : "Fog", 48 : "Depositing rime fog", 51 : "Drizzle: Light", 53 : "Drizzle: Moderate", 55 : "Drizzle: Dense intensity", 56 : "Freezing Drizzle: Light", 57 : "Freezing Drizzle: Dense intensity", 61 : "Rain: Slight", 63 : "Rain: Moderate", 65 : "Rain: Heavy intensity", 66 : "Freezing Rain: Light", 67 : "Freezing Rain: Heavy intensity", 71 : "Snow fall: Slight", 73 : "Snow fall: Moderate", 75 : "Snow fall: Heavy intensity", 77 : "Snow grains", 80 : "Rain showers: Slight", 81 : "Rain showers: Moderate", 82 : "Rain showers: Violent", 85 : "Snow showers slight", 86 : "Snow showers heavy", 95 : "Thunderstorm: Slight or moderate", 96 : "Thunderstorm with slight hail", 99 : "Thunderstorm with heavy hail"}


class weather_app:
    def __init__(self, city):
        self.city = city
        self.latitude = None
        self.longitude = None
        self.weather_data = None
        self.error = None

    def get_coordinates(self):
        url = f"https://geocoding-api.open-meteo.com/v1/search?name={self.city}&count=1"
        try:
            response = requests.get(url, timeout=10)
            data = response.json()
        except requests.exceptions.RequestException:
            self.error = "Could not connect. Check your internet."
            return False

        if 'results' not in data or len(data['results']) == 0:
            self.error = f"City not found: {self.city}"
            return False

        self.latitude = data['results'][0]['latitude']
        self.longitude = data['results'][0]['longitude']
        return True

    def get_weather_data(self):
        weather_url = f"https://api.open-meteo.com/v1/forecast?latitude={self.latitude}&longitude={self.longitude}&current=temperature_2m,apparent_temperature,relative_humidity_2m,wind_speed_10m,weather_code&daily=temperature_2m_max,temperature_2m_min,precipitation_probability_max&timezone=auto"
        try:
            weather_response = requests.get(weather_url, timeout=10)
            self.weather_data = weather_response.json()
        except requests.exceptions.RequestException:
            self.error = "Could not fetch weather data. Try again."
            return False

        if 'current' not in self.weather_data:
            self.error = self.weather_data.get('reason', 'Weather service error')
            return False

        return True

    def get_summary(self):
        current = self.weather_data['current']
        daily = self.weather_data['daily']

        forecast = []
        for i in range(len(daily['time'])):
            forecast.append({
                "date": daily['time'][i],
                "high": daily['temperature_2m_max'][i],
                "low": daily['temperature_2m_min'][i],
                "rain": daily['precipitation_probability_max'][i],
            })

        return {
            "city": self.city,
            "temperature": current['temperature_2m'],
            "feels_like": current['apparent_temperature'],
            "high": daily['temperature_2m_max'][0],
            "low": daily['temperature_2m_min'][0],
            "humidity": current['relative_humidity_2m'],
            "wind": current['wind_speed_10m'],
            "condition": codes.get(current['weather_code'], 'Unknown'),
            "rain_chance": daily['precipitation_probability_max'][0],
            "forecast": forecast,
        }