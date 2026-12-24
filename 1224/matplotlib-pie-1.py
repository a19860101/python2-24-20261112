import matplotlib.pyplot as plt

data = [34,21,45,18]
plt.pie(data,
        labels=['A',"B","C","D"],
        # colors=['red','green','blue','yellow'],
        # labeldistance=0.7,
        startangle=0,
        explode=[0,0.2,0,0],
        autopct='%.0f%%',
        )

plt.show()