import requests
import pandas as pd
import matplotlib.pyplot as plt

url = "https://api.open-meteo.com/v1/forecast?latitude=11.2588&longitude=75.7804&hourly=temperature_2m,relative_humidity_2m"

response = requests.get(url)
data = response.json()

time = list(range(len(data["hourly"]["temperature_2m"])))
temp = data["hourly"]["temperature_2m"]
humidity = data["hourly"]["relative_humidity_2m"]

df = pd.DataFrame({
    "Time": time,
    "Temperature": temp,
    "Humidity": humidity
})

print(df.head())

df.to_csv("weather_data.csv", index=False)

# Temperature graph
plt.figure(figsize=(8,5))
plt.plot(time, temp, marker='o')
plt.title("Temperature Trend")
plt.xlabel("Time")
plt.ylabel("Temperature (°C)")
plt.grid(True)
plt.savefig("temperature_trend.png")
plt.show()

# Humidity graph
plt.figure(figsize=(8,5))
plt.plot(time, humidity, marker='o')
plt.title("Humidity Trend")
plt.xlabel("Time")
plt.ylabel("Humidity (%)")
plt.grid(True)
plt.savefig("humidity_trend.png")
plt.show()

print("Project Completed Successfully!")