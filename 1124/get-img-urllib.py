import urllib.request as req
import os
import bs4

url = 'https://www.tenlong.com.tw/zh_tw/recent'
headers = {
    'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/156.0.0.0 Safari/537.36'
}

request = req.Request(url, headers=headers)
with req.urlopen(request) as res:
    result = res.read().decode('utf-8')

htmlfile = bs4.BeautifulSoup(result,'html.parser')

opener = req.build_opener()
opener.addheaders = [
    ('User-Agent', headers['User-Agent'])
]
req.install_opener(opener)
imgs = htmlfile.select('.single-book img')
os.makedirs('images', exist_ok=True)
for img in imgs:
    _, ext = os.path.splitext(str(img['src']))
    ext = ext[:4]
    fullname = _ + ext
    filename = os.path.basename(fullname)
    req.urlretrieve(fullname, f'images/{filename}')