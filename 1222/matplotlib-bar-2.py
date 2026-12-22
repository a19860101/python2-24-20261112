import matplotlib.pyplot as plt
import pandas as pd
plt.rc('font',family='Microsoft Jhenghei',)
data = pd.read_csv('出國旅客按目的地統計.csv', header=1)
data = data.dropna(subset=['Month']).copy()
data['Month'] = data['Month'].astype(int)
plt.bar(data['Month'],data['Japan'],label='日本')
plt.bar(data['Month'],data['China'],label='中國')
plt.bar(data['Month'],data['Korea'],label='韓國')
plt.legend()
plt.xticks(data['Month'])
plt.show()
print(data)

