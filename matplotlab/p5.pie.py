from matplotlib import pyplot as plt
import numpy as np

x = [40,50,20]






# pie graph 

# plt.pie(x,labels=['js','py','c++'],labeldistance=0.6 , explode=[0.0,0.0,0.2] , autopct='%0.1f%%'
#         ,startangle=35 , pctdistance=0.4, shadow=True , radius=0.9
#         , textprops={'fontsize':12} , wedgeprops={'edgecolor':'r'} )


# dot pie chart

# plt.pie([1])

# donut pie chart
plt.pie(x,labels=['js','py','c++'],radius=0.8)
plt.pie([1],colors='white' , radius=0.5)


plt.title("PIE GRAPH" , fontsize=15 )
plt.legend()
plt.show()