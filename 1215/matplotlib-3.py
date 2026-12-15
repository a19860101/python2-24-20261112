import matplotlib.pyplot as plt
import pandas as pd

plt.rc('font', family='Microsoft Jhenghei')

data = pd.read_csv('./出國旅客按目的地統計.csv',header=1)
# data = pd.read_csv('./出國旅客按目的地統計.csv',skiprows=1)
data = data.iloc[:-1]
data['Month'] = data['Month'].astype(int)
print(data)