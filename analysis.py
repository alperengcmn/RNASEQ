import pandas as pd
import numpy as np
from scipy.stats import ttest_ind
import matplotlib.pyplot as plt
import seaborn as sns

# veri yükle
counts = pd.read_csv("counts.csv", index_col=0)
meta = pd.read_csv("metadata.csv")

# sample grupları
normal_samples = meta[meta["condition"]=="normal"]["sample"]
tumor_samples = meta[meta["condition"]=="tumor"]["sample"]

# log transform
counts_log = np.log2(counts + 1)

results = []

for gene in counts_log.index:
    normal = counts_log.loc[gene, normal_samples]
    tumor = counts_log.loc[gene, tumor_samples]
    
    stat, pval = ttest_ind(tumor, normal)
    logfc = tumor.mean() - normal.mean()
    
    results.append([gene, logfc, pval])

res_df = pd.DataFrame(results, columns=["gene","log2FC","pvalue"])

# significance
res_df["significant"] = res_df["pvalue"] < 0.05

print(res_df)
res_df.to_csv("results.csv", index=False)
plt.figure()

plt.scatter(res_df["log2FC"], -np.log10(res_df["pvalue"]))

plt.xlabel("log2 Fold Change")
plt.ylabel("-log10 p-value")

plt.axhline(-np.log10(0.05), linestyle="--")

plt.savefig("volcano.png")
plt.show()
top = res_df.sort_values("pvalue").head(10)["gene"]

sns.heatmap(counts_log.loc[top], cmap="viridis")

plt.savefig("heatmap.png")
plt.show()