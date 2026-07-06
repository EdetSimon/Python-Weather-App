# 🌦 Weather Application

A Python desktop weather application that retrieves real-time weather information from an online weather API and presents it through a clean graphical interface.

This project started as a console-based weather application before being redesigned into a desktop GUI application, demonstrating the evolution of the application's architecture while keeping the backend modular and reusable.

---

## Features

* 🌍 Search weather by city
* 🌡 Current temperature
* 🤗 Feels like temperature
* 💧 Humidity information
* 💨 Wind speed
* 🌅 Sunrise time
* 🌇 Sunset time
* 🌤 Weather condition icons
* 🖼 Dynamic background images based on weather conditions
* ⚠ Graceful error handling for invalid locations and API issues

---

## Technologies Used

* Python
* Tkinter
* Requests
* Pillow (PIL)
* OpenWeatherMap API

---

## Project Structure

```
WeatherApp/
│
├── assets/                 # Weather icons and background images
├── config.py               # Configuration and API settings
├── main.py                 # Application entry point
├── weather_gui.py          # GUI implementation
├── weather_api.py          # Weather API logic
├── themes.py               # Image and theme management
├── weatherapp.py           # Original console version
├── recent_searches.json
├── requirements.txt
├── README.md
└── .gitignore
```

---

## Installation

Clone the repository

```bash
git clone https://github.com/EdetSimon/Python-Weather-App.git
```

Install dependencies

```bash
pip install -r requirements.txt
```

Configure your OpenWeatherMap API key inside `config.py`.

---

## Running the Application

```bash
python main.py
```

---

## Screenshots

### Home Screen

![Home](Weather1.png)

### Weather Result

![Weather](Weather2.png)

### Another City

![Search](Weather3.png)

### Another City

![Search](Weather4.png)

### Another City

![Search](Weather5.png)


---

## Future Improvements

* Dark mode
* Light mode
* Search history
* Save favourite cities
* 5-day weather forecast
* Unit conversion (°C / °F)
* Automatic location detection

---

## Author

**Edet Simon**

Python Developer | Backend Developer | Bot Developer
