# urllib
import urllib.request as req
import bs4
url = 'https://www.tenlong.com.tw/zh_tw/recent'
headers = {
    'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/156.0.0.0 Safari/537.36'
}
request = req.Request(url,headers=headers)
res = req.urlopen(request)
result = res.read().decode('utf-8')

htmlfile = bs4.BeautifulSoup(result,'html.parser')
# print(htmlfile)
# booknames = htmlfile.find_all('strong')
# print(booknames)
# for bookname in booknames:
#     print(bookname.find('a').getText())
#
# prices = htmlfile.find_all('div',class_='pricing')
# for price in prices:
#     print(price.find('del').getText())
books = htmlfile.find_all('li',class_='single-book')
for book in books:
    price = book.find('div', class_='pricing').find('del')
    name = book.find('strong', class_='title').find('a')
    print(price.text, name.text)

