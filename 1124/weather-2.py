# api.openweathermap.org/data/2.5/forecast?lat={lat}&lon={lon}&appid={API key}
# b1ecbccd638b763d489602917ba47cc3
import requests
# import datetime
from datetime import datetime
url = 'https://api.openweathermap.org/data/2.5/forecast?q=taipei&appid=b1ecbccd638b763d489602917ba47cc3&lang=zh_TW&units=metric'

response = requests.get(url)

weather = response.json()

for w in weather['list']:
    print(datetime.fromtimestamp(w['dt']))
    print(f'現在氣溫:{w['main']['temp']}')
    print(f'體感溫度:{w['main']['feels_like']}')
    print(f'濕度:{w['main']['humidity']}')
    print(f'天氣狀況:{w['weather'][0]['description']}')
    print('-' * 30)

