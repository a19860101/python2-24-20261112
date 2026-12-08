import pandas as pd

raw = pd.read_json('./Hotel-json/HotelList.json',encoding='utf-8-sig')
df = pd.json_normalize(raw['Hotels'])
columns = {
    'HotelID':'旅館編號',
    'HotelName':'旅館名稱',
    'Description': '詳細資訊',
    'PostalAddress.City': '縣市',
    'PostalAddress.Town': '鄉鎮市區',
    'PostalAddress.StreetAddress': '地址',
    'LowestPrice':'最低價',
    'CeilingPrice': '最高價',
    'ServiceInfo': '服務資訊'
}
hotels = df[list(columns)].rename(columns=columns).copy()
# 隨機抽住宿
# city = '高雄市'
# budget = 5000
# condition = (
#     (hotels['縣市'] == city)
#     &
#     hotels['最低價'].between(2000, budget)
# )
# condidates = hotels[condition]
# result = condidates.sample(n=1)
# print(result[['旅館名稱','地址', '最低價']])

condition = hotels['最低價'] > 0
valid_hotels = hotels[condition]
sorted_hotels = valid_hotels.sort_values('最低價')
result = sorted_hotels.groupby('縣市').head(3)

result = result.sort_values(['縣市','最低價'])

print(result[['縣市','旅館名稱','最低價']])