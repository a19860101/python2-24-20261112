import requests
import os
import urllib.request as req

url = 'https://bff-house.591.com.tw/v3/web/rent/list?timestamp=1794921878166&regionid=1&sectionid=5&firstRow=30'
headers = {
    'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/156.0.0.0 Safari/537.36',
}
response = requests.get(url, verify=False, headers=headers)

json_data = response.json()
for item in json_data['data']['items']:
    imgs = item['photoList']
    os.makedirs(f'images/{item['id']}', exist_ok=True)
    print(item)
    with open(f'images/{item["id"]}/info.txt', 'w') as f:
        for k,v in item.items():
            f.write(f'{k}: {v}\n')
        # f.write('詳細資訊\n')
        # f.write(item['title'])
        # f.write('\n')
        # f.write(item['price'])
        # f.write('\n')
        # f.write('==========================')
    for img in imgs:
        print(img)
        filename = os.path.basename(img)
        req.urlretrieve(img, f'images/{item['id']}/{filename}')