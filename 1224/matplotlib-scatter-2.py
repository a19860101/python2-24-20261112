import matplotlib.pyplot as plt
plt.rc('font',family='Microsoft YaHei')

#氣溫
temp = [16,18,22,26,28,30,32,34]
#銷售量
sales = [45,46,72,87,200,210,240,260]
#營業額
revenue = [2000,2600,8000,8700,10000,12000,15000,15500]

sizes = [money / 20 for money in revenue]

plt.scatter(temp, sales,s=sizes)
plt.show()
'''
cmap顏色:
viridis 紫色綠色黃色
plasma 紫色橘色黃色
coolwarm 藍色白色紅色
RdYlGn 紅色黃色綠色
Blues
Greens
Purples
gray
'''