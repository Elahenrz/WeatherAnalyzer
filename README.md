WeatherAnalyzer

A simple Python project that retrieves current weather information and a 3-day weather forecast using the Open-Meteo API.

Features

- Search for a city by name.
- Retrieve city coordinates using the Geocoding API.
- Display current temperature, relative humidity, and wind speed.
- Get a 3-day weather forecast.
- Display daily maximum temperature and weather conditions.
- Handle errors such as invalid city names and internet connection problems.
- Save forecast data in a JSON file.

Technologies Used

- Python
- Requests
- JSON
- Open-Meteo API

Project Structure

WeatherAnalyzer/
│
├── main.py
├── weather_api.py
├── forecast.json
└── README.md

Installation

1. Clone this repository:

git clone YOUR_REPOSITORY_URL

2. Install the required library:

pip install requests

3. Run the project:

python main.py

API

This project uses the free Open-Meteo API:

- https://open-meteo.com/

Author

Created as a Python learning project.