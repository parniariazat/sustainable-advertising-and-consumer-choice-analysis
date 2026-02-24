# Sustainable Advertising & Consumer Choice (Survey + Python Stats)
An applied marketing research project examining how sustainability-focused advertising influences consumer choice and willingness to select sustainable products.

## Project Overview
This repository contains a research project examining the role of **sustainability-oriented advertising** in influencing **consumer choice** and **willingness to select sustainable products**. The study uses primary survey data and statistical analysis in Python to evaluate whether highlighting sustainability attributes in advertising can positively guide consumer decision-making.

---

## Research Question
Does sustainability-oriented advertising increase consumers’ likelihood of choosing sustainable products?

---

## Data
- Primary survey data collected via an online questionnaire  
- Sample size: 50 respondents  
- Two product options:
  - Product A: advertised with sustainability-related attributes
  - Product B: advertised with conventional product attributes

The dataset is stored in an Excel file.

---

## Methodology
The analysis includes:
- Descriptive statistics for product choice and likelihood measures
- Binomial test to assess product choice distribution
- Welch’s t-test to compare likelihood scores between product choices
- Pearson correlation analysis between environmental concern and sustainable choice likelihood
- Simple linear regression to evaluate the predictive role of environmental concern

All analyses were conducted using Python.

---

## Key Findings
- 74% of respondents selected the sustainably advertised product
- Product choice differed significantly from a 50/50 benchmark (p < 0.001)
- Respondents choosing the sustainable product reported significantly higher likelihood scores
- Environmental concern showed a strong positive relationship with sustainable choice likelihood
- Regression results indicate that environmental concern explains a substantial portion of variation in sustainable choice likelihood (R² ≈ 0.65)

---

## Visual Outputs
The repository includes three main result-oriented figures:
- Product choice distribution (bar chart)
- Likelihood by chosen product (boxplot)
- Relationship between environmental concern and sustainable choice likelihood (scatter plot with regression line)

---

## Repository Structure
```
Sustainable Advertising & Consumer Choice Analysis/
│
├── sustainable_advertising_analysis.py
├── Research_Summary.pdf
├── requirements.txt
├── data/
│   └── sustainable_advertising_data.csv
└── results/
    ├── plot_choice_distribution.png
    ├── plot_likelihood_boxplot.png
    ├── plot_env_vs_likelihood.png
    └── research_results.csv
```

---
## Tools
Python, pandas, SciPy, numpy, matplotlib