import requests

url = 'https://tcgbusfs.blob.core.windows.net/dotapp/youbike/v2/youbike_immediate.json'

response = requests.get(url)
json_data = response.json()

for bike in json_data:
    sna = bike['sna']
    ar = bike['ar']
    qty = bike['Quantity']
    n = bike['available_rent_bikes']

    print(f'站點名稱:{sna}\n地址:{ar}\n可借數量:{n}\n')
    print('-'*50)