from config import API_KEY
from datetime import datetime
import requests



def get_weather(city):
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

    response = requests.get(url)
    data = response.json()

    if data["cod"] != 200:
        return None

    condition = data["weather"][0]["main"].lower()
    icon_code = data["weather"][0]["icon"].lower()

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

    return {
        "city": data["name"],
        "country": data["sys"]["country"],
        "temperature": data["main"]["temp"],
        "feels_like": data["main"]["feels_like"],
        "humidity": data["main"]["humidity"],
        "pressure": data["main"]["pressure"],
        "condition": condition.title(),
        "description": data["weather"][0]["description"].title(),
        "wind_speed": data["wind"]["speed"],
        "visibility": data["visibility"] / 1000,
        "sunrise": datetime.fromtimestamp(data["sys"]["sunrise"]).strftime("%I:%M %p"),
        "sunset": datetime.fromtimestamp(data["sys"]["sunset"]).strftime("%I:%M %p"),
        "icon": weather_icons.get(condition, "🌍"),
        "icon_code": icon_code
    }