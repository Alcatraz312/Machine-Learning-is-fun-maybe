import numpy as np 
import matplotlib.pyplot as plt

x = np.linspace(0,5,11)
y = x ** 2

# fig = plt.figure(figsize=(3,2), dpi= 100)

fig2, axes = plt.subplots(figsize = (3,2), nrows= 2, ncols= 1)

axes[0].plot(x,y)
axes[1].plot(y,x)

plt.tight_layout()
plt.show()

fig2.savefig("picture.png")
