from weather import weather_app
app = weather_app("Lahore")
if app.get_coordinates() and app.get_weather_data():
    print(app.get_summary())
else:
    print(app.error)
