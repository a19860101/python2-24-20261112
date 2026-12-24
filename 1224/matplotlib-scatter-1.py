import matplotlib.pyplot as plt
plt.rc('font',family='Microsoft YaHei')

hours = [1,1,2,2,4,5,6,8,9,10,12,12]

scores = [34,42,55,52,62,70,73,77,80,93,94,100]
# scores = scores[::-1]
# print(scores)

plt.scatter(hours, scores,
            s=150,
            c=scores,
            marker='o',
            # alpha=1,
            # edgecolors='black',
            # linewidths=2,
            cmap='plasma',
            )

plt.colorbar(label='成績')
plt.xlabel('讀書時間')
plt.ylabel('成績')
plt.grid(alpha=0.4)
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