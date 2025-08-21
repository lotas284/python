import requests
""""""
 def get_weather(city):
    api_key = "https://api.open-meteo.com/v1/forecast"
    base_url = "http://api.openweathermap.org/data/2.5/weather"
    params = {
        "q": city,
        "appid": api_key,
        "units": "metric"
    }

    response = requests.get(base_url, params=params)
    data = response.json()

    if response.status_code == 200:
        weather = data["weather"][0]["description"]

        temp = data["main"]["temp"]
        print(f"weather in {city}: {weather}, Temperature: {temp}°C")
    else:
        print("Error fetching weather data!")
        city = input("Enter city name:")
        get_weather(city)
