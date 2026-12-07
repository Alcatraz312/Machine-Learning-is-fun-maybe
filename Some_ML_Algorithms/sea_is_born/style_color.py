import seaborn as sns
import matplotlib.pyplot as plt 

tips = sns.load_dataset("tips")

sns.set_style("ticks")
sns.set_context("poster", font_scale=0.5)
sns.countplot(x = "sex", data = tips)
plt.show()

