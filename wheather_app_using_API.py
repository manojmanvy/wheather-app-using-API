import requests

API_KEY = "ec00cd07fdd38d918000000000"
BASE_URL = "http://api.openweathermap.org/data/2.5/weather"

def get_weather(city):
    """Fetch weather details from OpenWeatherMap API."""
    try:
        params = {
            "q": city,
            "appid": API_KEY,
            "units": "metric"  # Celsius
        }
        response = requests.get(BASE_URL, params=params)
        data = response.json()

        if response.status_code == 200:
            city_name = data["name"]
            country = data["sys"]["country"]
            temperature = data["main"]["temp"]
            humidity = data["main"]["humidity"]
            condition = data["weather"][0]["description"]
            wind_speed = data["wind"]["speed"]

            print("\n Weather in {}, {}:".format(city_name, country))
            print(f"    Temperature : {temperature}°C")
            print(f"    Condition    : {condition.capitalize()}")
            print(f"    Humidity    : {humidity}%")
            print(f"    Wind Speed  : {wind_speed} m/s")
        else:
            print("\n⚠ City not found! Please check the spelling.")

    except Exception as e:
        print(" Error:", str(e))

def main():
    print("=== Weather App (Python + API) ===")
    while True:
        city = input("\nEnter city name (or type 'exit' to quit): ")
        if city.lower() == "exit":
            print("Exiting Weather App. Goodbye!")
            break
        get_weather(city)

if __name__ == "__main__":
    main()
