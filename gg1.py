import requests

def get_weather(city, api_key):
    base_url = "http://api.openweathermap.org/data/2.5/weather"
    params = {
        "q": city,
        "appid": api_key,  # Use your actual OpenWeatherMap API key
        "units": "metric"
    }
    response = requests.get(base_url, params=params)
    data = response.json()

    if response.status_code == 200:
        weather = data["weather"][0]["description"]
        temp = data["main"]["temp"]
        print(f"Weather in {city}: {weather}, Temperature: {temp}°C")
        return True  # Success
    else:
        print(f"Error: {data.get('message', 'Unknown error')}")
        return False  # Failure

# Example usage
api_key = "your_openweathermap_api_key_here"  # Replace with a real key
while True:
    city = input("Enter city name (or 'quit' to exit): ")
    if city.lower() == "quit":
        break
    if get_weather(city, api_key):
        break  # Exit on success