import requests
import json
def get_coordinate (city_name) :
    try:
        response = requests.get("https://geocoding-api.open-meteo.com/v1/search", params={
            "name" : city_name,
            "count" : 1,
            "language" : "en",
            "format" : "json"
    })
        result = response.json()
        if not result.get("results") :
            print ("City not found")
            return 
        city_data = result["results"][0]
        latitude = city_data["latitude"]
        longitude = city_data["longitude"]
        city = city_data["name"]
        print("City: ", city)
        
        return latitude,longitude
    except requests.exceptions.RequestException:
        print("Connection error")

def get_weather (latitude , longitude) :
    response = requests.get("https://api.open-meteo.com/v1/forecast",params={
        "latitude" : latitude,
        "longitude" : longitude,
        "current" : "temperature_2m,relative_humidity_2m,wind_speed_10m"
    })
    result = response.json()
    print("Temperature",result["current"]["temperature_2m"])
    print("Humidity",result["current"]["relative_humidity_2m"])
    print("Wind speed",result["current"]["wind_speed_10m"])

def get_forecast (latitude , longitude) :
    try:
        response = requests.get("https://api.open-meteo.com/v1/forecast",params={
                "latitude" : latitude,
                "longitude" : longitude,
                "forecast_days" :3,
                "daily" : "temperature_2m_max,weather_code"
    })
        response.raise_for_status()
        result = response.json()
        weather_descriptions ={
            0: "Clear sky",
            1: "Mainly clear" ,
            2: "Partly cloudy" ,
            3: "Overcast",
            45: "Fog",
            48: "Depositing rime fog",
            51: "Light drizzle",
            53: "Moderate drizzle",
            55: "Dense drizzle",
            61: "Slight rain",
            63: "Moderate rain",
            65: "Heavy rain",
            71: "Slight snowfall",
            73: "Moderate snowfall",
            75: "Heavy snowfall",
            77: "Snow grains",
            80: "Slight rain showers",
            81: "Moderate rain showers",
            82: "Violent rain showers",
            95: "Thunderstrom",
            96: "Thunderstrom with slight hail",
            99: "Thunderstrom with heavy hail"
        }
        daily = result["daily"]
        dates = daily["time"]
        temperatures = daily["temperature_2m_max"]
        codes = daily["weather_code"]
        
        if not codes :
            print("Weather data is empty")
            return
        
        forecast_data = []
        for i in range(len(dates)) :
            description = weather_descriptions.get(codes[i],"Unkown weather")
            print (f"Date: {dates[i]}")
            print (f"Max temperature : {temperatures[i]}")
            print (f"Weather : {description}")
            
            forecast_data.append({
                "data" : dates[i],
                "temperature" : temperatures[i],
                "weather" : description
                })

        with open ("forecast.json" , "w", encoding="utf-8") as file :
            json.dump(forecast_data,file,indent=4)
    
    except requests.exceptions.JSONDecodeError:
        print("Invalid JSON response")
    except KeyError:
        print("Required data is missing")
    except requests.exceptions.RequestException:
        print("Connection error")
    
    
                            