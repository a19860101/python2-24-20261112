import pandas as pd

users = [
    {'name':'May','subscribe_date':'2024-02-11'},
    {'name':'Max','subscribe_date':'2018-02-23'},
    {'name':'John','subscribe_date':'2026-11-11'},
    {'name':'Kimmy','subscribe_date':'2025-12-23'},
]
df = pd.DataFrame(users)
df['subscribe_date'] = pd.to_datetime(df['subscribe_date'])

# 15天後的到期日
df['expire_15days'] = df['subscribe_date'] + pd.Timedelta(days=15)
# 3個月後的到期日
df['expire_3months'] = df['subscribe_date'] + pd.DateOffset(months=3)
# 1年後的到期日
df['expire_years'] = df['subscribe_date'] + pd.DateOffset(years=1)
print(df)