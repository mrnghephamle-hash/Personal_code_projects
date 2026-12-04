# with open("weather_history.csv", "r") as rfile:
#     data = rfile.readlines()[1:]
#     total = 0
#     count = 0
#     for i in data:
#         total += float(i.split(",")[1])
#         count += 1
#     avg = total/count
#     print(avg)

import requests
import json
import time
# 1. The URL for the data
url = "https://api.open-meteo.com/v1/forecast?latitude=51.50&longitude=-0.12&current_weather=true"
# 2. Fetch the data

while True:
    response = requests.get(url)
    # 3. Convert JSON data into a Python Dictionary
    data = response.json()
    # 4. Extract specific info (navigate the dictionary)
    current_temp = data['current_weather']['temperature']
    current_time = data['current_weather']['time']
    with open("weather_history.csv", "a") as afile:
        afile.write(f"\n{current_time},{current_temp},")
        print("Finished")
    time.sleep(15)