import seaborn as sns
import matplotlib.pyplot as plt 

tips = sns.load_dataset("tips")

g = sns.FacetGrid(data = tips, col = "time", row = "smoker")
# g.map(sns.distplot, "total_bill")
# plt.show()

g.map(plt.scatter, "total_bill", "tip")
plt.show()
