import requests
url = 'https://itunes.apple.com/search'
term = input('請輸入查詢關鍵字：')
params = {
    'term':term,
    'country':'TW',
    'media': 'music',
    'entity': 'album',
    'attribute':'artistTerm',
    # 'limit':20
}
response = requests.get(url, params=params)

datas = response.json()

for data in datas['results']:
    print(data['collectionName'])

