from matplotlib import pyplot as plt
import numpy as np

x = np.linspace(-2 * np.pi, 2 * np.pi, 500)

y_sin = np.sin(x)
y_cos = np.cos(x)


plt.plot(x, y_sin, label='sin(x)', color='blue')
plt.plot(x, y_cos, label='cos(x)', color='red')

plt.fill_between(x,y_sin )
plt.fill_between(x, y_cos )

plt.ylim(-2, 2)
# plt.axhline(0, color='black', linewidth=0.8)
# plt.axvline(0, color='black', linewidth=0.8)

plt.xlabel('x values (radians)')
plt.ylabel('Function values')
plt.title('Sine, Cosine Functions')
# plt.grid()
plt.legend()

plt.show()