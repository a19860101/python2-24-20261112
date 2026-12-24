import matplotlib.pyplot as plt
import pandas as pd
plt.rc('font',family='Microsoft yahei',)

data = pd.read_csv('出國旅客按目的地統計.csv', header=1)
data = data.dropna(subset=['Month']).copy()
data['Month'] = data['Month'].astype(int)

jp = data['Japan'].sum()
kr = data['Korea'].sum()
ch = data['China'].sum()

datas = [jp,kr,ch]

labels = ['日本','韓國','中國']

plt.pie(datas, labels=labels, autopct='%.1f%%')

plt.show()
