from matplotlib import pyplot as plt
import numpy as np

x = [1,2,3,4,5]
y = [1,2,3,4,5]

plt.subplot(2,2,1)
plt.plot(x,y)


x1 = [1]
plt.subplot(2,2,2)
plt.pie(x1)

x2 = [1,2,3,4,5]
y2 = [1,2,3,4,5]
plt.subplot(2,2,3)
plt.bar(x2,y2)

plt.subplot(2,2,4)
plt.pie(x=[20,40,30,10])

plt.show()
