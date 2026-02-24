"""
Title: Sustainable Advertising and Consumer Choice Analysis
Description:
This script analyzes survey data examining whether sustainability-oriented
advertising influences consumer choice and willingness to select sustainable products.

Methods:
- Binomial test
- Welch t-test
- Correlation analysis
- Simple linear regression
- Visualization (bar chart, boxplot, scatter plot)

Author: Parnia
"""


import pandas as pd
from scipy import stats
import matplotlib.pyplot as plt
import numpy as np

# Load data
df = pd.read_excel("sustainable_advertising_and_consumer_choice_1")
df = df.rename(columns=lambda c: c.strip())

choice_col = "Which product would you be more likely to choose"
likelihood_col = "How likely are you to choose the sustainable product"
env_col = "Environmental issues are important to me"

# --- Basic stats ---
n = len(df)
choice_counts = df[choice_col].value_counts()
a = int(choice_counts.get("A", 0))
b = int(choice_counts.get("B", 0))

print("Sample size:", n)
print("Choice counts:", dict(choice_counts))

# Binomial test
binom_test = stats.binomtest(a, n=n, p=0.5)
print("Binomial test p-value:", binom_test.pvalue)

# Likelihood comparison
lik_a = df[df[choice_col] == "A"][likelihood_col].astype(float)
lik_b = df[df[choice_col] == "B"][likelihood_col].astype(float)

t_test = stats.ttest_ind(lik_a, lik_b, equal_var=False)
print("Mean likelihood (A):", lik_a.mean())
print("Mean likelihood (B):", lik_b.mean())
print("Welch t-test p-value:", t_test.pvalue)

# Correlation
r, p = stats.pearsonr(df[env_col].astype(float), df[likelihood_col].astype(float))
print("Correlation (Environmental concern vs Likelihood):", r)
print("Correlation p-value:", p)

# ------------------------
# PLOTS
# ------------------------

# 1) Bar chart: Choice distribution
plt.figure()
(choice_counts.reindex(["A", "B"]).fillna(0)).plot(kind="bar")
plt.title("Product Choice Distribution")
plt.xlabel("Chosen Product")
plt.ylabel("Number of Respondents")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("plot_choice_distribution.png", dpi=200)
plt.show()

# 2) Boxplot: Likelihood by chosen product
plt.figure()
df.boxplot(column=likelihood_col, by=choice_col)
plt.suptitle("")
plt.title("Likelihood by Chosen Product")
plt.xlabel("Chosen Product")
plt.ylabel("Likelihood (1–5)")
plt.tight_layout()
plt.savefig("plot_likelihood_boxplot.png", dpi=200)
plt.show()

# 3) Scatter: Environmental concern vs Likelihood (+ best fit line)
x = df[env_col].astype(float).to_numpy()
y = df[likelihood_col].astype(float).to_numpy()

plt.figure()
plt.scatter(x, y)
m, c = np.polyfit(x, y, 1)
xx = np.linspace(x.min(), x.max(), 100)
plt.plot(xx, m * xx + c)
plt.title("Environmental Concern vs Likelihood")
plt.xlabel("Environmental Concern (1–5)")
plt.ylabel("Likelihood (1–5)")
plt.tight_layout()
plt.savefig("plot_env_vs_likelihood.png", dpi=200)
plt.show()

print("Saved plots:",
      "plot_choice_distribution.png, plot_likelihood_boxplot.png, plot_env_vs_likelihood.png")
