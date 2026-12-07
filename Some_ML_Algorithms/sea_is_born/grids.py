import seaborn as sns
import matplotlib.pyplot as plt 

iris = sns.load_dataset("iris")

g = sns.PairGrid(iris)
g.map_diag(sns.distplot)
g.map_upper(plt.scatter)
g.map_lower(sns.kdeplot)
plt.show()
