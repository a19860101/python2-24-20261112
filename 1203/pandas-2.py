import pandas as pd

users = [
    {'name':'John','birthday':'1998-01-01','gender':'m','score':98},
    {'name':'Mike','birthday':'2004-05-21','gender':'m','score':88},
    {'name':'Mary','birthday':'1992-12-04','gender':'f','score':91},
    {'name':'Kim','birthday':'2006-01-01','gender':'m','score':66},
    {'name':'May','birthday':'2012-01-31','gender':'f','score':66},

]

df = pd.DataFrame(users)
# df = pd.DataFrame(users, index=['A','B','C','D'], columns=['name','birthday','gender','score'])
# df.columns = ['姓名','生日','性別']


# print(df.index)
# print(df.columns)
# print(df.shape)
# print(df.size)
#
# print(df['birthday'])
# print(df.loc['D'])
# print(df.iloc[2])

# 條件設定
# condition = df['gender'] == 'f'
# print(df[condition])

# print(df[df['gender']=='m'])

# condition = df['name'].str.contains('M')
# condition = df['name'].str.contains('J|K')
# condition = (
#     df['name'].str.contains('M')
#     &
#     df['name'].str.contains('i')
# )
# print(df[condition])

# 數學計算
# print(df['score'])
# print(df['score'].min())
# print(df['score'].max())
# print(df['score'].mean())
# print(df['score'].median())
# print(df['score'].std())
# print(df['score'].describe())

# 計算年齡
# 將生日欄位從字串轉到datetime
df['birthday'] = pd.to_datetime(df['birthday'])

# 取得今天的日期
today = pd.Timestamp.today()

# print(today.year - df['birthday'].dt.year)
df['age'] = today.year - df['birthday'].dt.year

# 取得未滿18歲的學生
condition = df['age'] < 18
print(df[condition])
