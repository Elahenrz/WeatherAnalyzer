import weather_api
city_name = input ("please enter city name : ")
coordinate=weather_api.get_coordinate(city_name)
if coordinate is not None :
    latitude,longitude =coordinate
    weather_api.get_weather(latitude , longitude)
    weather_api.get_forecast(latitude,longitude)