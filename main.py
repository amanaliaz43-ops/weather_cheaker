import requests

city = input("Enter city name: ")
url = f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=1"
try:
    response = requests.get(url)
    data = response.json()
except requests.exceptions.RequestException as e:
    print(f"Error occurred while making the request: {e}")
    exit()
    
if 'results' not in data or len(data['results']) == 0:
    print(f"No results found for city: {city}")
    exit()

latitude = data['results'][0]['latitude']
longitude = data['results'][0]['longitude']

weather_url = f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current=temperature_2m,apparent_temperature,relative_humidity_2m,wind_speed_10m,weather_code&daily=temperature_2m_max,temperature_2m_min,precipitation_probability_max&timezone=auto"

try:
    weather_response = requests.get(weather_url)
    weather_data = weather_response.json()
except requests.exceptions.RequestException as e:
    print(f"Error occurred while making the request: {e}")
    exit()
current = weather_data['current']


codes = {0 : "Clear sky", 1 : "Mainly clear", 2 : "Partly cloudy", 3 : "Overcast", 45 : "Fog", 48 : "Depositing rime fog", 51 : "Drizzle: Light", 53 : "Drizzle: Moderate", 55 : "Drizzle: Dense intensity", 56 : "Freezing Drizzle: Light", 57 : "Freezing Drizzle: Dense intensity", 61 : "Rain: Slight", 63 : "Rain: Moderate", 65 : "Rain: Heavy intensity", 66 : "Freezing Rain: Light", 67 : "Freezing Rain: Heavy intensity", 71 : "Snow fall: Slight", 73 : "Snow fall: Moderate", 75 : "Snow fall: Heavy intensity", 77 : "Snow grains", 80 : "Rain showers: Slight", 81 : "Rain showers: Moderate", 82 : "Rain showers: Violent", 85 : "Snow showers slight", 86 : "Snow showers heavy", 95 : "Thunderstorm: Slight or moderate", 96 : "Thunderstorm with slight hail", 99 : "Thunderstorm with heavy hail"}

daily = weather_data['daily']

# tempreture and feel like tempreture
print(f"Current temperature in {city}: {current['temperature_2m']}°C")
print(f"Current apparent temperature in {city}: {current['apparent_temperature']}°C")

# High/low tempreture
print(f"Today's High / Low: {daily['temperature_2m_max'][0]}°C / {daily['temperature_2m_min'][0]}°C")

#humidity and wind speed
print(f"Current relative humidity in {city}: {current['relative_humidity_2m']}%")
print(f"Current wind speed in {city}: {current['wind_speed_10m']} km/h")

#weather code
print(f"Current weather in {city}: {codes.get(current['weather_code'], 'Unknown')}")

print(f"Today's precipitation probability in {city}: {daily['precipitation_probability_max'][0]}%")