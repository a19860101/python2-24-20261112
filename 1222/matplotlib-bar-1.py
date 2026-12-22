import matplotlib.pyplot as plt
x = ['A','B','C','D','E']
y = [20,50,40,60,30]
# plt.bar(x,y, color='pink')

plt.bar(x,y,
        width=0.5,
        color=['skyblue','greenyellow','pink','orange','magenta'])

plt.show()
