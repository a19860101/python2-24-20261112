import matplotlib.pyplot as plt
import pandas as pd
plt.rc('font',family='Microsoft yahei',)

data = pd.read_csv('出國旅客按目的地統計.csv', header=1)
data = data.dropna(subset=['Month']).copy()
data['Month'] = data['Month'].astype(int)

countries = data.loc[:,'Japan':'Singapore'].sum()

# 取前三名
top3 = countries.nlargest(3)
others = data['Asia'].sum() - top3.sum()

top3['others'] = others
labels = ['日本','中國','韓國','其他']
plt.pie(
    top3,
    # labels=top3.index,
    labels=labels,
    explode=[.1,0,0,0],
    autopct='%.1f%%',
)
plt.title('亞洲熱門旅遊地區TOP 3')
plt.show()

