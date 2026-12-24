import matplotlib.pyplot as plt
import pandas as pd
plt.rc('font',family='Microsoft yahei',)

data = pd.read_csv('出國旅客按目的地統計.csv', header=1)
data = data.dropna(subset=['Month']).copy()
data['Month'] = data['Month'].astype(int)

countries = data.loc[:,'Japan':'Singapore']

total = countries.sum()

print(total)

plt.pie(
    total,
    labels=total.index,
    autopct='%.1f%%'
)

plt.title('旅遊目的地人數占比')

plt.show()