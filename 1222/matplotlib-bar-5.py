import matplotlib.pyplot as plt
import pandas as pd
plt.rc('font',family='Microsoft yahei',)

data = pd.read_csv('出國旅客按目的地統計.csv', header=1)
data = data.dropna(subset=['Month']).copy()
data['Month'] = data['Month'].astype(int)

data['difference'] = data['Japan'].diff()

print(data[['difference','Japan']])

result = data.dropna(subset=['difference'])
colors = []

for v in result['difference']:
    if v > 0:
        colors.append('skyblue')
    else:
        colors.append('red')

plt.bar(result['Month'],result['difference'],color=colors)

plt.axhline(y=0, color='r', linewidth=1,linestyle='--')
plt.title('日本旅客每月增減人次')
plt.xlabel('月份')
plt.ylabel('增減人次')
plt.xticks(result['Month'])
plt.show()