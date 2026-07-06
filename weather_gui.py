import tkinter as tk
from tkinter import messagebox

from PIL import Image, ImageTk

from weather_api import get_weather
from themes import BACKGROUND_IMAGES, ICON_IMAGES
from tkinter import ttk
import json


try:
    with open("recent_searches.json.py", "r") as config_file:
        recent_searches = json.load(config_file)
except:
    recent_searches = []



def run_app():


    def search_weather():

        city = city_entry.get().strip()

        if city == "":
            messagebox.showwarning("Input Error", "Please enter a city name")
            return

        weather = get_weather(city)

        condition = weather["condition"]
        background_path = BACKGROUND_IMAGES.get(condition, "assets/backgrounds/cloudy.png")
        icon_path = ICON_IMAGES.get(condition, "assets/icons/cloudy.png")

        image = Image.open(icon_path)
        image = image.resize((80, 80), Image.LANCZOS)
        weather_icon = ImageTk.PhotoImage(image)

        if weather is None:
            messagebox.showerror("Error", "City not found")
            return


        icon_label.config(image=weather_icon)
        icon_label.image = weather_icon

        background = Image.open(background_path)
        background = background.resize((750, 700), Image.LANCZOS)
        background_image = ImageTk.PhotoImage(background)
        background_label.config(image=background_image)
        background_label.image = background_image


        temperature_label.config(text=f"{weather['temperature']}°C")

        feels_like_label.config(text=f"🌡Feels like: {weather['feels_like']}°C")

        city_label.config(text=f"{weather['city']}, {weather['country']}")

        humidity_label.config(text=f"💧 Humidity: {weather['humidity']}%")

        wind_label.config(text=f"💨 Wind: {weather['wind_speed']} m/s")

        visibility_label.config(text=f"👀 Visibility: {weather['visibility']} km")

        pressure_label.config(text=f"📈 Pressure: {weather['pressure']} hPa")

        sunrise_label.config(text=f"🌅 Sunrise: {weather['sunrise']}")

        sunset_label.config(text=f"🌇 Sunset: {weather['sunset']}")

        description_label.config(text=weather["description"])

        if weather["city"] not in recent_searches:
            recent_searches.insert(0, weather["city"])

        if len(recent_searches) > 7:
            recent_searches.pop()

        city_entry["values"] = recent_searches

        with open("recent_searches.json.py", "w") as file:
            json.dump(recent_searches, file, indent=4)

    root = tk.Tk()

    background_label = tk.Label(root)
    background_label.place(x=0, y=0, relwidth=1, relheight=1)

    root.title("WEATHER APPLICATION")
    root.geometry("750x700")
    root.resizable(False, False)
    root.columnconfigure(0, weight=1)


    title_label = tk.Label(root, text="🌤 WEATHER APPLICATION", font=("Segoe UI", 22, "bold"))
    title_label.grid(row=0, column=0, pady=20)


    search_frame = tk.Frame(root)
    search_frame.grid(row=1, column=0, pady=15)

    city_entry = ttk.Combobox(search_frame, font=("Segoe UI", 15), width=25, justify="center")
    city_entry.grid(row=0, column=0, pady=10)

    search_button = tk.Button(search_frame, text="Get Weather", font=("Segoe UI", 13), width=25, command=search_weather)
    search_button.grid(row=0, column=1)

    weather_frame = tk.Frame(root, relief="ridge", bd=2, padx=40, pady=30)
    weather_frame.grid(row=2, column=0, padx=30, pady=20)

    icon_label = tk.Label(weather_frame)
    icon_label.grid(row=0, column=0, columnspan=2, pady=(0, 10))

    temperature_label = tk.Label(weather_frame, text="--°C", font=("Segoe UI", 36, "bold"))
    temperature_label.grid(row=1, column=0, columnspan=2)

    feels_like_label = tk.Label(weather_frame, text="🌡 Feels Like: --°C", font=("Segoe UI", 12))
    feels_like_label.grid(row=2, column=0, columnspan=2)

    city_label = tk.Label(weather_frame, text="Search for a city", font=("Segoe UI", 18, " bold"))
    city_label.grid(row=3, column=0, columnspan=2, pady=(5, 15))

    humidity_label = tk.Label(weather_frame, text="💧 Humidity: --%")
    humidity_label.grid(row=4, column=0, sticky="w", pady=2)

    wind_label = tk.Label(weather_frame, text="💨 Wind: -- m/s")
    wind_label.grid(row=4, column=1, sticky="w", padx=25)

    visibility_label = tk.Label(weather_frame, text="👀 Visibility: -- km")
    visibility_label.grid(row=5, column=0, sticky="w", pady=2)

    pressure_label  = tk.Label(weather_frame, text="📈 Pressure: -- hPa")
    pressure_label.grid(row=5, column=1, sticky="w", padx=25)

    sunrise_label = tk.Label(weather_frame, text="🌅 Sunrise: --")
    sunrise_label.grid(row=6, column=0, sticky="w", pady=2)

    sunset_label  = tk.Label(weather_frame, text="🌇 Sunset: --")
    sunset_label .grid(row=6, column=1, sticky="w", padx=25)

    description_label = tk.Label(weather_frame, text="", font=("Segoe UI", 13, "italic"))
    description_label.grid(row=7, column=0, columnspan=2, pady=(15, 0))



    background_label.lower()

    title_label.lift()
    search_frame.lift()
    weather_frame.lift()



    # Keep the window open
    root.mainloop()