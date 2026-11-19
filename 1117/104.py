import urllib.request as req
import openpyxl
import json

wb = openpyxl.Workbook()
ws = wb.active
ws.append(['公司名稱', '職缺', '薪資','備註'])

url = 'https://www.104.com.tw/jobs/search/api/jobs?area=6001001000&jobsource=index_s&keyword=%E5%B9%B3%E9%9D%A2%E8%A8%AD%E8%A8%88&mode=s&order=15&page=2&pagesize=30'
headers = {
    'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/156.0.0.0 Safari/537.36',
}
request = req.Request(url, headers=headers)
with req.urlopen(request) as res:
    result = res.read().decode('utf-8')

json_data = json.loads(result)
for job in json_data['data']:
    # print(job)
    print(job['custName'])
    print(job['jobName'])
    print(f'{job['salaryLow']} ~ {job['salaryHigh']}')
    print('-' * 50)
    if job['salaryLow'] == 0:
        salary = '面議'
    else:
        salary = f'{job["salaryLow"]} ~ {job["salaryHigh"]}'
    if job['s10'] == 30:
        s = '時薪'
    elif job['s10'] == 50:
        s = '月薪'
    elif job['s10'] == 60:
        s = '年薪'
    ws.append([job['custName'],job['jobName'],salary, s])
wb.save('104.xlsx')
