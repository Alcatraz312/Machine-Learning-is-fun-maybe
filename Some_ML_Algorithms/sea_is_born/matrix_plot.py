import seaborn as sns
import matplotlib.pyplot as plt 

tips = sns.load_dataset("tips")
flights = sns.load_dataset("flights")

tc = tips[["total_bill","tip","size"]].head().corr()

sns.heatmap(tc, annot = True, cmap = "coolwarm")
plt.show()

fp = flights.pivot_table(index= "month", columns= "year", values = "passengers")

sns.heatmap(fp, cmap = "magma", linewidths= 1, linecolor= "white")
plt.show()

sns.clustermap(fp, standard_scale= 1)
plt.show()
