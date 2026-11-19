import requests
import bs4
import openpyxl
wb = openpyxl.Workbook()
ws = wb.active

ws.append(['書名','原價','售價'])
for pages in range(1,4):
    url = f'https://www.tenlong.com.tw/zh_tw/recent?page={pages}'

    response = requests.get(url)
    htmlfile = bs4.BeautifulSoup(response.text, 'html.parser')

    # titles = htmlfile.find_all('strong', class_='title')
    # titles = htmlfile.select('strong.title')
    books = htmlfile.select('li.single-book')
    for book in books:
        title = book.select_one('strong.title a').text
        prices = book.select_one('.pricing')
        price = prices.find('del').text
        sale = prices.contents[2].strip()
        # print()
        ws.append([title,price,sale])
wb.save('tenlong_recent.xlsx')