import requests
import json

city = input("Enter city name: ")               
state = input("Enter state name: ")             
country = input("Enter 2-letter country code: ")  

api_key = '2660edd37693c76eb7f1d0e1ad68d14f'

geo_url = f"http://api.openweathermap.org/geo/1.0/direct?q={city},{state},{country}&limit=1&appid={api_key}"
response = requests.get(geo_url)
data = response.json()

if data:
    lat = data[0]['lat']
    lon = data[0]['lon']

    weather_url = f'https://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={api_key}&units=metric'
    data = requests.get(weather_url).json()
    print(json.dumps(data, indent=4))
    weather_main = data['weather'][0]['main']  # "Rain"
    weather_desc = data['weather'][0]['description']  # "light rain"
    wind_speed = data['wind']['speed']  # 2.27
    clouds = data['clouds']['all']  # 100 (% cloudiness)
    rain_1h = data.get('rain', {}).get('1h', 0)  # 0.39 (mm rain in last 1 hour)
    Temparature=data['main']['temp']

    print(f"Weather: {weather_main}")
    print(f"Description: {weather_desc}")
    print(f"Wind Speed: {wind_speed} m/s")
    print(f"Clouds: {clouds}%")
    print(f"Rain (last 1 hour): {rain_1h} mm")
    print(f"Temparature:{Temparature}")
   
else:
    print("City not found. Check the spelling or try a nearby city.")
