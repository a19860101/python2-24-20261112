import matplotlib.pyplot as plt
import pandas as pd

plt.rc('font', family='Microsoft Jhenghei')
data = pd.read_csv('FMSRFK_2330_2026.csv', encoding='big5', header=1,thousands=',')

# print(data.columns)
print(data)
# print(data['最低價'][:-4])
data = data.dropna(subset=['月份']).copy()
data['月份']=data['月份'].astype(int)
data = data.drop(columns=['Unnamed: 9'])

# data['最高價'] = data['最高價'].astype(float)
plt.plot(data['月份'],data['最高價'],color='red', marker='o', label='最高價')
plt.plot(data['月份'],data['最低價'],color='green', marker='o', label='最低價')
plt.plot(data['月份'],data['加權(A/B)平均價'],color='blue',linestyle='--', marker='o', label='加權(A/B)平均價')

plt.xticks(data['月份'])
plt.grid( alpha=0.3)
plt.legend()
plt.show()