import requests
# b1ecbccd638b763d489602917ba47cc3
while True:
    q = input('請輸入城市（使用英文）或輸入Q/q結束查詢:')
    if q.upper() == 'Q':
        print('掰')
        break
    url = f'https://api.openweathermap.org/data/2.5/weather?q={q}&appid=b1ecbccd638b763d489602917ba47cc3&units=metric&lang=zh_TW'

    response = requests.get(url)

    weather = response.json()
    print(f'輸入的城市為{q}')
    print(f'現在天氣：{weather['weather'][0]['description']}')
    print(f'氣溫：{weather['main']['temp']}')
    print(f'體感溫度：{weather['main']['feels_like']}')
    print(f'濕度：{weather['main']['humidity']}%')
