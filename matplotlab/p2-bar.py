import matplotlib.pyplot as plt
import numpy as np
# x = [1,2,3,4,5]
# y = [1,2,3,4,5]
# width = 0.4
# x1 = [width+e for e in x]
# y1 = [2,1,3,5,4]

# plt.bar(x,y,color ='r' ,label="sales" ,width=width )
# plt.bar(x1,y1,color ='b',label="pop" , width=width)
# plt.xticks([i+width/2 for i in x])
# plt.legend()

# plt.xlabel("X" , loc="center" ,fontsize=20)
# plt.ylabel("Y", loc="center",fontsize=20)
# plt.title("BAR GRAPH", color='r',fontsize=20)
# plt.show()


# #####################################


x = ['js' , 'c' , 'c++' , 'py' , 'java']
y = [143 , 200 , 100 , 300 , 100]
y1 = [150 , 250 , 50 , 250 , 70]
width = 0.4
x1 = np.arange(len(x))
x2 = [width+i for i in x1]

plt.bar(x , y , color ='skyblue' , label = "2024 Users" , width=width , edgecolor='green' , linewidth=2 ,linestyle=':')
plt.bar(x2 , y1 , color ='green' , label = "2025 Users" , width=width , edgecolor='blue' , linewidth=2 , linestyle='--')

plt.xticks([width/2+i for i in x1] , rotation=20)
plt.legend(loc='upper left')

plt.title("Popluar Languages in 2024-2025")
plt.xlabel('Languages')
plt.ylabel('users')
plt.show()
