from side_file import key

import requests
import json


url = f"https://api.openweathermap.org/data/3.0/onecall?lat=-37.9420672&lon=145.0573824&appid={key}&exclude=current,minutely,alerts&units=metric"
 
response = requests.get(url)

data = response.json()

timezone = data['timezone']

daily = data ['daily']


"""summary = data['daily'][0]['summary']
high = data['daily'][0]['temp']['max']
lower = data['daily'][0]['temp']['min']

print(summary)"""


def des(data1):
    summary = data1['daily'][0]['summary']
    high = data1['daily'][0]['temp']['max']
    lower = data1['daily'][0]['temp']['min']
    return f'{summary} \nTempreture High of {high}\nTempreture Low of {lower}'

values = des(data)

