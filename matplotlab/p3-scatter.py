from matplotlib import pyplot as plt

x = [1,2,3,4,5,6,7,8]
y = [8,7,6,5,4,3,2,1]

plt.scatter(x,y, label="no" , color='r',sizes=[150] , alpha=0.6 , marker="*" , edgecolors='green',linewidth=5)

plt.title("SCATTER GRAPH" , fontsize=15 , color='r')
plt.xlabel("no." , fontsize=15 )
plt.ylabel("no.", fontsize=15)
plt.legend(loc='upper center')
plt.show()