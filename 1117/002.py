# urllib
import urllib.request as req
import openpyxl
import bs4
url = 'https://www.ptt.cc/bbs/baseball/index.html'
headers = {
    'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/156.0.0.0 Safari/537.36'
}
request = req.Request(url,headers=headers)
res = req.urlopen(request)
result = res.read().decode('utf-8')

wb = openpyxl.Workbook()
ws = wb.active
ws.append(['日期','標題','作者'])

htmlfile = bs4.BeautifulSoup(result,'html.parser')

articles = htmlfile.select('.r-ent')
for article in articles:
    title = article.select_one('.title a').text
    author = article.select_one('.author').text
    date = article.select_one('.date').text
    print(f'標題:{title}')
    print(f'作者:{author}')
    print(f'日期:{date}')
    print('-' * 30)
    ws.append([date,title,author])

wb.save('ptt_baseball.xlsx')