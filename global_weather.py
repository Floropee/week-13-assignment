import requests

def get_coordinates(city):
    try:
        url = (f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=1")
        response = requests.get(url)
        if response.status_code!=200:
            print("API returned an error. Please try again.")
            return None
        data=response.json()
        if "results" not in data or not data["results"]:
            print("City not found. Please check the name.")
            return None

        result = data["results"][0]
        return result["latitude"], result["longitude"], result["country"]

    except:
        print("Network error. Check your internet.")
        return None


def get_weather(latitude, longitude):
    try:
        url = (f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current_weather=true")
        response = requests.get(url)
        if response.status_code==200:
            return response.json()
        else:
            print("API returned an error. Please try again.")
            return None
    except:
        print("Network error while fetching weather.")
        return None

def process_weather(data):
    try:
        weather = data["current_weather"]
        return {
            "temperature": weather["temperature"],
            "windspeed": weather["windspeed"],
            "condition_code": weather["weathercode"]
        }
    except (KeyError, TypeError):
        return None


def generate_advice(temperature, wind):
    if temperature < 5:
        advice = "Very cold - stay indoors and study with hot tea. "
    elif 5 <= temperature < 18:
        advice = "Cool weather - great for focus and reading. "
    elif 18 <= temperature <= 26:
        advice = "Perfect temperature - high productivity day. "
    else:
        advice = "Hot day - take breaks and stay hydrated. "

    if wind > 30:
        advice += "\nNote: Strong wind - outdoor study not recommended."
    advice += '\n\nLet the weather guide your day - advice by Gulshoda!'
    return advice


def save_to_file(city, temperature, wind, advice):
    with open("weather_log.txt", "a" ) as file:
        file.write(f"{city}: {temperature}°C, Wind {wind} km/h — {advice}\n")


def main():
    print("\n **Global Weather & Productivity Planner**\n")

    city = input("Enter a city name: ").strip()

    if not city:
        print("Please enter a valid city name.")
        return
    if city.lower() == "khiva":
        print('Wow Gulshoda! This is your hometown!Enjoy the weather updates especially for you!')
    location = get_coordinates(city)

    if not location:
        print("City not found. Try another.")
        return

    latitude, longitude, country = location

    data = get_weather(latitude, longitude)

    if not data:
        print("Weather data unavailable.")
        return

    processed = process_weather(data)

    if not processed:
        print("Error processing weather data.")
        return

    temperature = processed["temperature"]
    wind = processed["windspeed"]

    advice = generate_advice(temperature, wind)

    print("\n---------------------------")
    print(f"Location: {city} ({country})")
    print(f"Temperature: {temperature}°C")
    print(f"Wind Speed: {wind} km/h")
    print("---------------------------")
    print("Productivity Advice:")
    print(advice)
    print("---------------------------")

    choice = input("\nSave this report to file? (yes/no): ").lower()

    if choice == "yes":
        save_to_file(city, temperature, wind, advice)
        print("Saved to weather_log.txt")

main()