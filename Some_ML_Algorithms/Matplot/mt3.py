import numpy as np 
import matplotlib.pyplot as plt 

x = np.linspace(0,5,11)
y = x ** 2

fig = plt.figure()
ax = fig.add_axes([0.1,0.1,0.8,0.8])

ax.plot(x,y,color = "blue", linewidth = 2, alpha = 0.5, linestyle = "--", marker = "o", markersize = 5, markerfacecolor = "yellow", markeredgecolor = "yellow", markeredgewidth = 3)

plt.show()
