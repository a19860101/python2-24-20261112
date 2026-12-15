import matplotlib.pyplot as plt
import pandas as pd

plt.rc('font', family='Microsoft Jhenghei')

data = pd.read_csv('./出國旅客按目的地統計.csv')

# data_japan = [1000,1800,2600]
# data_korea = [3000,1600,1200]
# dataX = [1,2,3]


data_japan = data['日本'][1:11].astype('int')
data_korea = data['韓國'][1:11].astype('int')
data_china = data['中國大陸'][1:11].astype('int')
dataX = range(1,11)

# print(data_japan)

plt.plot(dataX, data_japan, label='Japan', marker='o',markersize=4)
plt.plot(dataX, data_korea, label='Korea', marker='o',markersize=4)
plt.plot(dataX, data_china, label='China', marker='o',markersize=4)
plt.title('2026 1月-10月')
plt.legend()
plt.show()