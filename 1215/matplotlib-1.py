import matplotlib.pyplot as plt

# data = [30,20,50,120]

dataX = [10,20,30,40,50]
dataY = [98,23,65,58,75]

# plt.plot(dataX, dataY)
plt.plot(dataX, dataY,
         color='hotpink',
         linewidth=1,
         linestyle='-',
         marker='o',
         markersize=2,
         )

plt.show()

"""

color 折線顏色
linestyle 折線樣式 (-, --, -., :)
linewidth 折線寬度
marker 標記
markersize 標記大小

"""