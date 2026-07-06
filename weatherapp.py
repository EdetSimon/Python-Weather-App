from datetime import datetime
import requests

API_KEY = "dd9f82a57ba6177015cc91b4efc01e3f"

while True:

    print("\n===================================")
    print("          WEATHER REPORT        ")
    print("===================================")

    city = input("Enter city: ").strip().title()

    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"


    response = requests.get(url)
    data = response.json()

    if data["cod"] != 200:
        print("City not found. Please try again.")

    else:

        city_name = data["name"]
        country = data["sys"]["country"]

        temperature = data["main"]["temp"]
        feels_like = data["main"]["feels_like"]
        humidity = data["main"]["humidity"]
        pressure = data["main"]["pressure"]

        condition = data["weather"][0]["main"].lower()
        weather_icons = {
            "clear": "☀️",
            "clouds": "☁️",
            "rain": "🌧️",
            "drizzle": "🌦️",
            "thunderstorm": "⛈️",
            "snow": "❄️",
            "mist": "🌫️",
            "fog": "🌫️",
            "haze": "🌫️",
            "smoke": "💨",
            "dust": "🌪️",
            "sand": "🌪️",
            "ash": "🌋",
            "squall": "💨",
            "tornado": "🌪️"
        }
        icon = weather_icons.get(condition, "🌍")

        if condition == "clear":
            advice = "😎 It's a beautiful sunny day, Enjoy the outdoors!"

        elif condition == "clouds":
            advice = "☁ It looks cloudy today."

        elif condition == "rain":
            advice = "🌧 Don't forget your umbrella!"

        elif condition == "Thunderstorm":
            advice = "⛈ Stay indoors if possible."

        elif condition == "Snow":
            advice = "❄ Stay warm!"

        else:
            advice = "🌍 Have a wonderful day!"


        description = data["weather"][0]["description"]

        wind_speed = data["wind"]["speed"]

        visibility = data["visibility"] / 1000
        sunrise = datetime.fromtimestamp(data["sys"]["sunrise"])
        sunset = datetime.fromtimestamp(data["sys"]["sunset"])



        print(f"\n" + "=" * 45)
        print(f"       {icon}   {city_name.upper()} WEATHER")
        print("=" * 45)
        print(f"📍 City: {city_name}, {country}")
        print(f"🌡 Temperature: {temperature}°C")
        print(f"🥵 Feels Like: {feels_like}°C")
        print(f"💧 Humidity: {humidity}%")
        print(f"{icon} Condition: {condition.title()}")
        print(f"{advice}")
        print(f"\n📝 Description: {description.title()}")
        print(f"💨 Wind Speed: {wind_speed} m/s")
        print(f"👀 Visibility: {visibility} km")
        print(f"📈 Pressure: {pressure} hPa")
        print(f"🌅 Sunrise: {sunrise.strftime('%I:%M %p')}")
        print(f"🌇 Sunset: {sunset.strftime('%I:%M %p')}")

        print("========================================")


    again = input("\nSearch another city? (y/n): ").lower()

    if again != "y":
        print("Thanks for using the weather app. Goodbye")
        break
















