from dotenv import load_dotenv
from pprint import pprint
import requests
import os

load_dotenv()

def get_current_weather(city= "kansas city"):
    request_url  = f'https://api.openweathermap.org/data/2.5/weather?appid={os.getenv("API_key")}&q={city}&units=imperial'
    weather_data = requests.get(request_url).json()
    return weather_data
if __name__ == "__main__":
    print('\n*** Get current Weather Conditions***\n')
    city = input("\n please enter a city name: ")
    # check for empty strings
    if not bool(city.strip()):
        city = "kansas City"
    weather_data = get_current_weather(city)
    print("\n")
    print(weather_data)