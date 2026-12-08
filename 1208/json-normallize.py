import pandas as pd
data = [
    {
        'HotelName': '尊爵大飯店',
        'Address':{
            'City': '台北市',
            'Town': '大安區'
        }
    }
]

df1 = pd.DataFrame(data)

# print(df1)

df2 = pd.json_normalize(data)

# print(df2)

columns = {
    'HotelName': '旅館名稱',
    'Address.City':'縣市',
    'Address.Town': '行政區'
}

# print(list(columns))

hotels = df2[list(columns)].rename(columns=columns).copy()


