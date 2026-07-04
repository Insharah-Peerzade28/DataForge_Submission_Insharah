# Practical 10: Matplotlib & Seaborn Visualizations

## Aim
To generate statistical visualizations using Matplotlib and Seaborn for data analysis.

## Problem Statement
Generate publication-ready statistical plots.

## Software Requirements
- Python 3.x
- Google Colab
- Pandas
- Matplotlib
- Seaborn

## Procedure
1. Import the required libraries.
2. Load the dataset into a DataFrame.
3. Set the Seaborn theme using `sns.set_theme()`.
4. Plot a histogram for the Sales column.
5. Plot a boxplot for the Profit column.
6. Generate a heatmap using the correlation matrix.
7. Save all plots as PNG files.

## Program

```python
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

df = pd.read_excel("dataset_raw (1).csv.xlsx")

sns.set_theme(style="whitegrid")

os.makedirs("plots", exist_ok=True)

# Histogram
plt.figure(figsize=(8,5))
sns.histplot(df["Sales"], kde=True)
plt.savefig("plots/sales_distribution.png")
plt.show()

# Boxplot
plt.figure(figsize=(8,5))
sns.boxplot(y=df["Profit"])
plt.savefig("plots/profit_boxplot.png")
plt.show()

# Heatmap
corr = df.select_dtypes(include='number').corr()

plt.figure(figsize=(10,8))
sns.heatmap(corr, annot=True, cmap="coolwarm")
plt.savefig("plots/correlation_heatmap.png")
plt.show()
```

## Concept
Matplotlib and Seaborn are Python libraries used to create statistical graphics. Histograms display the distribution of numerical data, boxplots identify outliers, and heatmaps visualize the correlation between variables.

## Output
- Histogram of Sales generated.
- Boxplot of Profit generated.
- Correlation heatmap generated.
- All plots saved as PNG images in the `plots` folder.

## Result
The dataset was visualized successfully using Matplotlib and Seaborn. Distribution, outliers, and correlation among numerical variables were effectively represented through statistical plots.


## Insights

1. Technology products have the highest average sales among all categories.
2. The West region contributes the highest total profit.
3. Consumer customers generate the largest share of total sales.
4. Standard Class shipping has the lowest average discount.
5. The bottom 10 products incur significant losses, suggesting they may need pricing or inventory review.