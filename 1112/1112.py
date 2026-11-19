# urllib
import urllib.request as req
url = 'https://www.ptt.cc/bbs/baseball/index.html'
# url = 'https://www.tenlong.com.tw/zh_tw/recent'
headers = {
    'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/156.0.0.0 Safari/537.36'
}
request = req.Request(url,headers=headers)

res = req.urlopen(request)

result = res.read().decode('utf-8')

print(result)