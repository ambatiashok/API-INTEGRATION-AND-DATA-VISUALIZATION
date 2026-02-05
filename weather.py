import requests
import matplotlib.pyplot as plt

# OpenWeatherMap API details
API_KEY = "ce8ee2ee106b35bf3515b7120981566e"
CITY = "Hyderabad"

URL = f"https://api.openweathermap.org/data/2.5/weather?q={CITY}&appid={API_KEY}&units=metric"

# Fetch data from API
response = requests.get(URL)
data = response.json()

print(data)   # <-- to check API response

# Extract required values
temperature = data["main"]["temp"]
humidity = data["main"]["humidity"]
wind_speed = data["wind"]["speed"]

# Data for visualization
labels = ["Temperature (°C)", "Humidity (%)", "Wind Speed (m/s)"]
values = [temperature, humidity, wind_speed]

# Create visualization dashboard
plt.figure()
plt.bar(labels, values)
plt.title(f"Weather Dashboard for {CITY}")
plt.xlabel("Weather Parameters")
plt.ylabel("Values")

plt.tight_layout()
plt.show()