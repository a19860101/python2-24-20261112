import requests
import pandas as pd

# 取得youbike資料
url = 'https://tcgbusfs.blob.core.windows.net/dotapp/youbike/v2/youbike_immediate.json'
response = requests.get(url, timeout=15)
response.raise_for_status()

data = response.json()

df = pd.DataFrame(data)

columns = {
    'sna': '站點名稱',
    'sarea': '行政區',
    'Quantity': '全部停車格',
    'available_rent_bikes':'可借數量',
    'available_return_bikes':'可還數量',
    'ar':'地址',
    'act':'營運狀態'
}
# 更改欄位名稱
bike = df[list(columns)].rename(columns=columns).copy()
# 保留營運中的站點
bike= bike[bike['營運狀態'].astype(str) == '1'].copy()

# 將欄位轉換成數字
for col in ['全部停車格','可借數量','可還數量']:
    bike[col] = pd.to_numeric(bike[col])

# print(bike['全部停車格'])
# print(bike['可借數量'])
# print(bike['可還數量'])

# 找出某行政區的可借站點
# condition = (bike['行政區'] == '中正區') & (bike['可借數量'] > 0)
#
# result = bike[condition].sort_values(
#     '可借數量',
#     ascending=False
# )
#
# print(result[['站點名稱','可借數量']])

# 找出完全沒有車的站點
# result = bike[bike['可借數量']==0]
# print(result[['站點名稱','可借數量']])
# print(f'目前有{len(result)}站點沒有車輛')

# 統計每一個行政區各有多少站點

# result = bike['行政區'].value_counts()
# print(result)

# 統計每一個行政區有多少車可以借
# result = bike.groupby('行政區')['可借數量'].sum()
# print(result)

result = bike.groupby('行政區').agg({
    '站點名稱':'count',
    '全部停車格':'sum',
    '可借數量':'sum',
    '可還數量':'sum'
})

print(result)