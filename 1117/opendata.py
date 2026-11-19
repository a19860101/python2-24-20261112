import urllib.request as req
import json

url = 'https://data.fda.gov.tw/data/opendata/export/35/json'
header = {}
request = req.Request(url, headers=header)

with req.urlopen(request) as res:
    result = res.read().decode('utf-8')

json_data = json.loads(result)

# print(json_data)

for item in json_data:
    print(item['機構名稱'])