# 🌦 Weather API Project

A simple Python script that fetches and shows real-time weather data from the *OpenWeatherMap API*.  


---

# 📋 Features
- ✅ Shows temperature in *Celsius* and *Fahrenheit*  
- ✅ Displays *feels like temperature*  
- ✅ Shows *humidity*, *pressure*, and *wind speed*  
- ✅ Prints *weather description*   

---

# 🚀 How to Use

1. Make sure you have *Python* installed.  
2. Install the `requests` library if you haven’t yet:  
   ```bash

   pip install requests
   
```

3.Open weather.py and replace the placeholder API_key with your OpenWeatherMap API key:

  API_key='Your API key'

4.Change the city, state, and country as you want:
  
  city_name='Your city name'
  state_code='Your state code'
  country_code='Your country code'

5.Run the script:

*In PyCharm, click the green run button ▶️

*Or in CMD/Terminal, navigate to the project folder and type:
python weather.py

Example output:

weather in San Francisco,CA,US
Description: Broken Clouds
Temperature:15.1 degree Celsius or 59.18 degree Fahrenheit
Feels like: 14.7 degree Celsius
Pressure: 1017 hpa
Humidity: 78%
Wind speed: 4.63 m/s

## 🧰 Project Structure

PythonProject15_weatherAPI/
├── weather.py          # Main Python script
├── README.md           # Project documentation
├── .gitignore          # Ignore venv, .idea, __pycache__
├── venv/               # Python virtual environment (ignored)
└── .idea/              # PyCharm settings (ignored)

## Author
[LinkedIn](www.linkedin.com/in/sajjat-emon-samrat-27b727330) | [GitHub](https://github.com/SajjatSamrat69)

## ⚡ Notes

- Make sure your API key is valid.

- Recommended to run in a virtual environment to avoid dependency conflicts.

- You can fetch weather for any city by changing city_name, state_code, and country_code.

