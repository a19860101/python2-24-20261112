# urllib
import urllib.request as req
import bs4
url = 'https://www.ptt.cc/bbs/baseball/index.html'
headers = {
    'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/156.0.0.0 Safari/537.36'
}
request = req.Request(url,headers=headers)
res = req.urlopen(request)
result = res.read().decode('utf-8')

htmlfile = bs4.BeautifulSoup(result,'html.parser')
# articles = htmlfile.find_all('div', class_='r-ent')
# for article in articles:
#     title = article.find('div', class_='title').find('a').text
#     author = article.find('div', class_='author').text
#     date = article.find('div', class_='date').text
#     print(f'標題:{title}')
#     print(f'作者:{author}')
#     print(f'日期:{date}')
#     print('-' * 30)

articles = htmlfile.select('.r-ent')
for article in articles:
    title = article.select_one('.title a').text
    author = article.select_one('.author').text
    date = article.select_one('.date').text
    print(f'標題:{title}')
    print(f'作者:{author}')
    print(f'日期:{date}')
    print('-' * 30)