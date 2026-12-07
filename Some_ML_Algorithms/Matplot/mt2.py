import matplotlib.pyplot as plt 
import numpy as np

x = np.linspace(0,5,11)
y = x ** 2

fig, axes = plt.subplots(1,2)  #to show multiple graphs on a single canvas using OOP method
 
plt.tight_layout()   #fixes the graphs if they are tightly packed on a canvas

for current_ax in axes:      #accessing different axes in the axes list
    current_ax.plot(x,y)

plt.show()

#we can access each axes in the list individually

axes[0].plot(x,y)
axes[1].plot(y,x)
axes[1].set_title("Second plot")

