# 🧬 RNA-seq Analysis

## 🔬 Bioinformatics Pipeline

This project implements a simple RNA-seq analysis workflow:

* Load gene count data
* Apply log2 normalization
* Perform statistical testing (t-test)
* Identify differentially expressed genes
* Visualize results (volcano plot & heatmap)

---

## ⚙️ Tools & Technologies

* Python
* pandas
* numpy
* scipy
* matplotlib
* seaborn
* VS Code

---

## 📂 Dataset

The dataset consists of:

* `counts.csv` → Gene expression count matrix
* `metadata.csv` → Sample condition information (normal vs tumor)

---

## 🗂️ Project Structure

```
bif101_rnaseq/
│
├── analysis.py
├── counts.csv
├── metadata.csv
├── results.csv
├── volcano.png
├── heatmap.png
├── requirements.txt
└── README.md
```

---

## 📊 Results

The analysis produces:

* Differential expression results (`results.csv`)
* Volcano plot showing significant genes
* Heatmap of top differentially expressed genes

Key observations:

* Genes with high log2 fold change and low p-values are considered significant
* Tumor samples show distinct expression patterns compared to normal samples

---

## 👤 Author

Alperen
Bioinformatics Project
