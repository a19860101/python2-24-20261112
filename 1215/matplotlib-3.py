import matplotlib.pyplot as plt
import pandas as pd

plt.rc('font', family='Microsoft Jhenghei')

data = pd.read_csv('./出國旅客按目的地統計.csv',header=1)
# data = pd.read_csv('./出國旅客按目的地統計.csv',skiprows=1)
data = data.iloc[:-1]
data['Month'] = data['Month'].astype(int)
# print(data)


# 旅遊趨勢
# dataX = data['Month']
# 可自行更換國家
# dataY = data['Thailand']
# plt.plot(dataX, dataY, marker='o', markersize='5')
# plt.xticks(dataX)
# plt.grid( alpha=0.3)
# plt.show()

# 日本韓國趨勢比較
dataX = data['Month']
data_japan = data['Japan']
data_korea = data['Korea']

plt.plot(dataX, data_japan, marker='o', label='日本')
plt.plot(dataX, data_korea, marker='o', label='韓國')

plt.title('日本韓國旅客人數比較')
plt.xlabel('月份')
plt.ylabel('人次')
plt.legend()
plt.xticks(dataX)
plt.grid(axis='y',alpha=0.4, color='red', linestyle='--', linewidth=1)

plt.show()


# 找出旅遊人次最高的月份
# idx = data['Japan'].idxmax()
# month = data.loc[idx, 'Month']
# people = data.loc[idx, 'Japan']
# print(f'日本115年旅遊人次最高月份為{month}')
# print(f'人次為{people}')

# 熱門旅遊
# countries = data.loc[:,'Japan':'Singapore']
# total =countries.sum()
# result = total.sort_values()

# print(total)