import matplotlib.pyplot as plt
import pandas as pd
plt.rc('font',family='Microsoft Jhenghei',)



data = pd.read_csv('出國旅客按目的地統計.csv', header=1)
data = data.dropna(subset=['Month']).copy()
data['Month'] = data['Month'].astype(int)

width=0.25
x = data['Month']

plt.bar(x - width,data['Japan'],width=width,label='日本')
plt.bar(x,data['Korea'],width=width,label='韓國')
plt.bar(x + width,data['China'],width=width,label='中國')
plt.title('2026年旅遊目的地人次比較')
plt.xlabel('月份')
plt.ylabel('人次')
plt.legend()
plt.xticks(data['Month'])
plt.show()
print(data)

