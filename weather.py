import requests,json

city_name='San Francisco'
state_code='CA'
country_code='US'
API_key='Your API key'

response=requests.get(f'https://api.openweathermap.org/geo/1.0/direct?q={city_name},{state_code},{country_code}&appid={API_key}')
response.raise_for_status()
response_data=json.loads(response.text)

lat=response_data[0]['lat']
lon=response_data[0]['lon']

response = requests.get(f'https://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={API_key}')
response.raise_for_status()
weather_data=json.loads(response.text)

temp_k=weather_data['main']['temp']
temp_c=round(temp_k-273.15,2)
temp_f=round((temp_c * 9/5)+32,2)

feels_like_k=weather_data['main']['feels_like']
feels_like_c=round(feels_like_k-273.15,2)
feels_like_f=round((feels_like_c * 9/5)+32,2)

humidity=weather_data['main']['humidity']
pressure=weather_data['main']['pressure']
wind_speed=weather_data['wind']['speed']
description=weather_data['weather'][0]['description'].title()

print(f'weather in {city_name},{state_code},{country_code}')
print(f'Description: {description}')
print(f'Temperature:{temp_c} degree Celsius or {temp_f} degree Fahrenheit')
print(f'Feels like: {feels_like_c} degree Celsius')
print(f'Pressure: {pressure} hpa')
print(f'Humidity: {humidity}%')
print(f'Wind speed: {wind_speed} m/s')








