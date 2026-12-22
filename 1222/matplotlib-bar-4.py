import matplotlib.pyplot as plt
import pandas as pd
plt.rc('font',family='Microsoft Jhenghei',)

data = pd.read_csv('出國旅客按目的地統計.csv', header=1)
data = data.dropna(subset=['Month']).copy()
data['Month'] = data['Month'].astype(int)

avg = data['Japan'].mean()
colors=[]
print(avg)

for people in data['Japan']:
    if people > avg:
        colors.append('skyblue')
    else:
        colors.append('lightgray')

plt.bar(data['Month'], data['Japan'], color=colors)
plt.xticks(data['Month'])

# 平均線
plt.axhline(y=avg, color='r', linestyle='--', linewidth=.8, label='平均人次')
plt.legend()
plt.show()
