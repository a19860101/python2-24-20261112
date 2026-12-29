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
print('所有站點',len(bike))
# 保留營運中的站點
bike= bike[bike['營運狀態'].astype(str) == '1'].copy()

print('營運中站點',len(bike))