from matplotlib import pyplot as plt
import numpy


x = numpy.random.randint(10 , 60 , (60))
x1 = [44, 33, 35, 17, 31, 10, 57, 39, 42, 38, 49, 
      25, 53, 12, 53, 53, 32, 12, 32, 18, 57, 36, 24, 
      38, 49, 41, 28, 45, 28, 55, 58, 13, 29, 21, 46, 51, 
      42, 55, 47, 22, 27, 45, 31, 33, 48, 58, 39, 38, 34, 15, 15, 32, 
      10, 26, 37, 35, 54, 58, 18, 37]


# plt.hist(x1 , color='pink' , edgecolor='g' , histtype='step')
plt.hist(x1 , color='pink' , edgecolor='g', histtype='stepfilled'  ,align='left'
          , cumulative=-1, bins=[10,20,30,40,50,60] , bottom=20 , label='graph'
          , rwidth=0.8)

plt.axvline(45,color='b',label='sepration')

plt.grid()
plt.title("histo GRAPH" , fontsize=15 , color='r')
plt.xlabel("no." , fontsize=15 )
plt.ylabel("no.", fontsize=15)
plt.legend(loc='upper center')
plt.show()