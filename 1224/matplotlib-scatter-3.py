import matplotlib.pyplot as plt
import pandas as pd

plt.rc('font', family='Microsoft JhengHei')

data = pd.read_csv('出國旅客按目的地統計.csv', header=1)
data = data.dropna(subset=['Month']).copy()
data['Month'] = data['Month'].astype(int)

plt.scatter(
    data['Japan'],
    data['Korea'],
    s=50,
    c='steelblue'
)

for i in data.index:
    # 取得月份
    month = data.loc[i,'Month']
    # x座標Japan
    x = data.loc[i, 'Japan']
    # y座標Korea
    y = data.loc[i, 'Korea']

    plt.annotate(
        f'{month}月',
        xy=(x, y),
        xytext=(5,5),
        textcoords='offset points',
    )


plt.title('日本與韓國的旅客人數關係')
plt.xlabel('日本旅客人數')
plt.ylabel('韓國旅客人數')

plt.show()