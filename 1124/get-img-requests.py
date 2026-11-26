import requests
import bs4
import os
import urllib.request as req

url = 'https://www.tenlong.com.tw/zh_tw/recent'
headers = {
    'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/156.0.0.0 Safari/537.36'
}
res = requests.get(url,headers=headers)

htmlfile = bs4.BeautifulSoup(res.text, 'html.parser')

# imgs = htmlfile.find_all('img')
imgs = htmlfile.select('.single-book img')
os.makedirs('images', exist_ok=True)

opener = req.build_opener()
opener.addheaders = [
    ('User-Agent', headers['User-Agent'])
]
req.install_opener(opener)

for img in imgs:
    # q = 'https://xxx.xxx.jpg?1234'
    # _, ext = os.path.splitext(q)
    # fullname = _ + ext
    # filename = os.path.basename(fullname)
    # print(filename)

    _, ext = os.path.splitext(str(img['src']))
    ext = ext[:4]
    fullname = _ + ext
    filename = os.path.basename(fullname)
    # print(filename)
    req.urlretrieve(fullname,f'images/{filename}')
