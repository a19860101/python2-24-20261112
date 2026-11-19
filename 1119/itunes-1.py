import requests
url = 'https://itunes.apple.com/search'
params = {
    'term':'伍佰',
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

