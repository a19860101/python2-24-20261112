import pandas as pd
import json

# raw = pd.read_json('./RestaurantList.json', encoding='utf-8-sig')
# df = pd.json_normalize(raw['Restaurants'])
# print(df)

with open('./RestaurantList.json', 'r', encoding='utf-8-sig') as f:
    data = json.load(f)
df = pd.json_normalize(data['Restaurants'])
# print(df.columns)
columns = {
    'RestaurantName':'餐廳名稱',
    'Description':'敘述',
    'Telephones':'電話',
    'PostalAddress.City':'縣市',
    'PostalAddress.Town':'行政區',
    'PostalAddress.StreetAddress':'地址'
}

restaurants = df[list(columns)].rename(columns=columns).copy()

# condition = restaurants['縣市'].str.contains('新北')
condition = restaurants['縣市'] == '新北市'
result = restaurants[condition]

result.to_excel('新北市餐飲.xlsx')