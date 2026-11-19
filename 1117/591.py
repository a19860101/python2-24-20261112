import urllib.request as req
import ssl
import json

url = 'https://bff-house.591.com.tw/v3/web/rent/list?timestamp=1794921878166&regionid=6&sectionid=73&firstRow=30'
ssl._create_default_https_context = ssl._create_unverified_context

headers = {
    'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/156.0.0.0 Safari/537.36',
}
request = req.Request(url, headers=headers)

with req.urlopen(request) as res:
    result = res.read().decode('utf-8')

json_data = json.loads(result)
for rent in json_data['data']['items']:
    print(rent['title'])
    print(rent['ding_kind_name'])
    print(rent['address'])
    print(rent['price'])
    print('-' * 50)