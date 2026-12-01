import requests
import tkinter as tk
from config import API_KEY

class WeatherAPI:

    def __init__(self):
        self.api_key = API_KEY
        self.base_url = "https://api.openweathermap.org/data/2.5/weather"

    
    #gets the city and sets up the request for openweather
    def get_weather(self,city):

        request_param = {
            "q" : city,
            "appid" : self.api_key,
            "units" : "imperial"
        }


        response = requests.get(
            self.base_url,
            params=request_param,
            timeout=10
        )

        response.raise_for_status()

        return response.json()

current_unit = "F"

def Toggle_Unit():
    global current_unit

    if current_unit == "F":
        current_unit = "C"

    else:
        current_unit = "F"

    if last_weather_data is not None:
        fahrenheit_temp = last_weather_data["main"]["temp"]
        celsius_temp = (fahrenheit_temp-32) *5 /9

        fahrenheit_feels= last_weather_data["main"]["feels_like"]
        celsius_feels = (fahrenheit_feels -32) *5 /9

        if current_unit == "F":
            weather_label.config(text=f"Temperature: {fahrenheit_temp:.2f}°F")
            feels_label.config(text=f"Feels Like: {fahrenheit_feels:.2f}°F")
            unit_button.config(text="Switch to °C")
        else:
            weather_label.config(text=f"Temperature: {celsius_temp:.2f}°C")
            feels_label.config(text=f"Feels Like: {celsius_feels:.2f}°C")
            unit_button.config(text="Switch to °F")


last_weather_data = None

def search_weather():
    city_name = city_entry.get()
    if not city_name.strip():
        weather_label.config(text="Please enter a city")
        return

    try:
        weather_data = weather_api.get_weather(city_name)
    except requests.exceptions.RequestException:
        weather_label.config(text="City Not Found!")
        city_result.config(text="")
        feels_label.config(text="")
        description_label.config(text="")
        humidity_label.config(text="")
        wind_label.config(text="")
        return


    #saves the data
    global last_weather_data
    last_weather_data = weather_data

    city_result.config(text=f"Weather in {weather_data['name']}")


    #output
    #adds temp
    fahrenheit = weather_data["main"]["temp"]
    celsius = (fahrenheit-32)*5/9

    if current_unit == "F":
        temperature = fahrenheit
        unit = "°F"
        unit_button.config(text="Switch to °C")
    else:
        temperature = celsius
        unit = "°C"
        unit_button.config(text="Switch to °F")

    weather_label.config(text=f"Temperature: {temperature:.2f}{unit}")


    #feels like
    f_feels= weather_data["main"]["feels_like"]
    c_feels = (f_feels - 32) * 5 / 9

    if current_unit == "F":
        feels_label.config(text=f"Feels Like: {f_feels:.2f}°F")
    else:
        feels_label.config(text=f"Feels Like: {c_feels:.2f}°C")
    

    #desciption
    description = weather_data["weather"][0]["description"]
    description_label.config(text=f"Conditions: {description}")


    #humidity
    humidity = weather_data["main"]["humidity"]
    humidity_label.config(text=f"Humidity: {humidity}%")


    #wind label
    wind = weather_data["wind"]["speed"]
    wind_label.config(text=f"Wind Speed: {wind} mph")



if __name__ == "__main__":

    weather_api = WeatherAPI()


    window = tk.Tk()
    window.title("Weather App")
    window.geometry("500x400")

    #input label
    city_label = tk.Label(window, text="Enter a City: ")
    city_label.pack()

    #input
    city_entry = tk.Entry(window)
    city_entry.pack()
    city_entry.bind("<Return>", lambda event: search_weather())

    search_button = tk.Button(window, text="Search", command=search_weather)
    search_button.pack()

    unit_button = tk.Button(window, text="Switch between F and C", command=Toggle_Unit)
    unit_button.pack(pady=10)

    city_result = tk.Label(window, text="")
    city_result.pack()

    weather_label = tk.Label(window, text="")
    weather_label.pack(pady=20)

    feels_label = tk.Label(window, text="")
    feels_label.pack()

    description_label = tk.Label(window, text="")
    description_label.pack()

    humidity_label = tk.Label(window, text="")
    humidity_label.pack()

    wind_label = tk.Label(window, text="")
    wind_label.pack()



    window.mainloop()