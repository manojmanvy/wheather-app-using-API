🌦 Weather App using Python and OpenWeather API

A simple Python application that fetches and displays real-time weather information using the OpenWeatherMap API. This project demonstrates how to work with APIs, handle JSON responses, and build beginner-friendly real-world applications.


---

🚀 Features

Get real-time weather details by entering a city name

Shows:

🌡 Temperature (in Celsius)

💧 Humidity

☁ Weather condition/description


Handles invalid inputs gracefully

Uses requests library for HTTP requests



---

🛠 Technologies Used

Python 3

Requests library (for making API calls)

OpenWeatherMap API



---

📦 Installation & Setup

1. Clone this repository:

git clone https://github.com/manojmanvy/weather-app-using-API.git
cd weather-app


2. Install required package:

pip install requests


3. Get your free API key from OpenWeatherMap.


4. Add your API key inside the code:

API_KEY = "your_api_key_here"




---

▶ Usage

Run the script in terminal:

python weather_app.py

Enter your city name:

Enter city name: Chennai

Output:

Weather in Chennai:
Temperature: 31°C
Humidity: 70%
Condition: scattered clouds


---

📚 Concepts Learned

Making HTTP requests in Python

Parsing JSON data

Error handling with try-except

Using API keys securely



---

❓ Interview Questions Covered

What is an API?

How do you make HTTP requests in Python?

What is a JSON response?

How do you parse JSON in Python?

What is status code 200?

What is the role of an API key?



---

🔮 Future Improvements

Add 5-day forecast feature

Create a GUI using Tkinter/Flask


Support multiple units (Celsius, Fahrenheit, Kelvin)
