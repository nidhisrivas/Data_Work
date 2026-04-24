import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Load the data
df = pd.read_csv("Data/students.csv")

# 2. Quick overview
print(df.head())
print(df.describe())          # summary stats for numeric columns [web:161]
print(df["stress_level"].value_counts())  # how many in each stress level

# Histograms for numeric columns
numeric_cols = ["study_hours", "sleep_hours", "social_media_hours", "exam_score"]

df[numeric_cols].hist(bins=10, figsize=(8, 6))
plt.suptitle("Distributions of numeric variables")
plt.tight_layout()
plt.show()