import pandas as pd

raw = pd.read_json('./Hotel-json/HotelList.json',encoding='utf-8-sig')

# 取出Hotels，並且展開資料
df = pd.json_normalize(raw['Hotels'])

# print(df.columns.tolist())
# print(df.loc[0])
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
# print(list(columns))
#
# print(hotels.loc[45])

# condition = hotels['縣市'] == '桃園市'
# print(hotels[condition]['旅館名稱'])

# 篩選桃園市低於2000元的旅館
condition = (
    (hotels['縣市'] == '桃園市')
    &
    hotels['最低價'].between(1,2000)
)

result = hotels.loc[condition].sort_values('最低價')

print(result[['旅館名稱','鄉鎮市區','地址','最低價']])


# 查詢有多少個缺失值
# print(hotels.isna().sum())