import matplotlib.pyplot as plt

x = [1,2,3,5,6,7]
area1 = [3,6,2,6,9,2]
area2 = [1,4,7,3,9,0]
area3 = [1,2,3,4,5,6]

plt.stackplot(x,area1,area2,area3 , labels=['area1','area2' ,'area3'])

plt.ylabel("Y-Label")
plt.xlabel("X-Label")
plt.title("Stack-plot Graph")
plt.legend()
plt.show()