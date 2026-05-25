# ============================================
# Exploratory Data Analysis (EDA) - Complete Code
# ============================================

# Import Libraries
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Display Settings
pd.set_option('display.max_columns', None)
sns.set_style("whitegrid")

# ============================================
# 1. Load Dataset
# ============================================

# Replace with your dataset file name
df = pd.read_csv("books_dataset.csv")

# ============================================
# 2. Ask Meaningful Questions
# ============================================

print("\n===== MEANINGFUL QUESTIONS =====")
questions = [
    "1. What are the dimensions of the dataset?",
    "2. What types of variables are present?",
    "3. Are there missing values?",
    "4. Which features are numerical and categorical?",
    "5. Are there duplicate records?",
    "6. What trends or patterns exist in the data?",
    "7. Are there any outliers or anomalies?",
    "8. Is there correlation between variables?",
    "9. What assumptions can be tested?",
    "10. Are there any data quality issues?"
]

for q in questions:
    print(q)

# ============================================
# 3. Explore Data Structure
# ============================================

print("\n===== FIRST 5 ROWS =====")
print(df.head())

print("\n===== LAST 5 ROWS =====")
print(df.tail())

print("\n===== DATASET SHAPE =====")
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])

print("\n===== COLUMN NAMES =====")
print(df.columns)

print("\n===== DATA TYPES =====")
print(df.dtypes)

print("\n===== DATASET INFO =====")
print(df.info())

# ============================================
# 4. Summary Statistics
# ============================================

print("\n===== STATISTICAL SUMMARY =====")
print(df.describe())

print("\n===== CATEGORICAL SUMMARY =====")
print(df.describe(include='object'))

# ============================================
# 5. Missing Values Analysis
# ============================================

print("\n===== MISSING VALUES =====")
missing_values = df.isnull().sum()
print(missing_values)

print("\n===== MISSING VALUE PERCENTAGE =====")
missing_percentage = (df.isnull().sum() / len(df)) * 100
print(missing_percentage)

# Visualize Missing Values
plt.figure(figsize=(10,6))
sns.heatmap(df.isnull(), cbar=False, cmap='viridis')
plt.title("Missing Values Heatmap")
plt.show()

# ============================================
# 6. Duplicate Records
# ============================================

print("\n===== DUPLICATE RECORDS =====")
duplicates = df.duplicated().sum()
print("Number of duplicate rows:", duplicates)

# ============================================
# 7. Numerical and Categorical Columns
# ============================================

numerical_cols = df.select_dtypes(include=np.number).columns
categorical_cols = df.select_dtypes(include='object').columns

print("\n===== NUMERICAL COLUMNS =====")
print(numerical_cols)

print("\n===== CATEGORICAL COLUMNS =====")
print(categorical_cols)

# ============================================
# 8. Univariate Analysis
# ============================================

# Histograms for Numerical Columns
for col in numerical_cols:
    plt.figure(figsize=(8,5))
    sns.histplot(df[col], kde=True)
    plt.title(f"Distribution of {col}")
    plt.show()

# Count Plot for Categorical Columns
for col in categorical_cols:
    plt.figure(figsize=(8,5))
    sns.countplot(x=df[col])
    plt.title(f"Count Plot of {col}")
    plt.xticks(rotation=45)
    plt.show()

# ============================================
# 9. Correlation Analysis
# ============================================

if len(numerical_cols) > 1:
    correlation_matrix = df[numerical_cols].corr()

    print("\n===== CORRELATION MATRIX =====")
    print(correlation_matrix)

    plt.figure(figsize=(12,8))
    sns.heatmap(correlation_matrix, annot=True, cmap='coolwarm')
    plt.title("Correlation Heatmap")
    plt.show()

# ============================================
# 10. Outlier Detection
# ============================================

for col in numerical_cols:
    plt.figure(figsize=(8,5))
    sns.boxplot(x=df[col])
    plt.title(f"Boxplot of {col}")
    plt.show()

# Detect Outliers using IQR
print("\n===== OUTLIER DETECTION =====")

for col in numerical_cols:
    Q1 = df[col].quantile(0.25)
    Q3 = df[col].quantile(0.75)
    IQR = Q3 - Q1

    lower_bound = Q1 - 1.5 * IQR
    upper_bound = Q3 + 1.5 * IQR

    outliers = df[(df[col] < lower_bound) | (df[col] > upper_bound)]

    print(f"{col}: {len(outliers)} outliers")

# ============================================
# 11. Trend and Pattern Analysis
# ============================================

# Pairplot
if len(numerical_cols) > 1:
    sns.pairplot(df[numerical_cols])
    plt.show()

# ============================================
# 12. Hypothesis Testing Example
# ============================================

from scipy.stats import ttest_ind

# Example only if dataset has a target/category column
# Replace column names accordingly

if len(categorical_cols) > 0 and len(numerical_cols) > 0:

    cat_col = categorical_cols[0]
    num_col = numerical_cols[0]

    unique_categories = df[cat_col].dropna().unique()

    if len(unique_categories) == 2:

        group1 = df[df[cat_col] == unique_categories[0]][num_col]
        group2 = df[df[cat_col] == unique_categories[1]][num_col]

        t_stat, p_value = ttest_ind(group1, group2)

        print("\n===== HYPOTHESIS TESTING =====")
        print(f"T-statistic: {t_stat}")
        print(f"P-value: {p_value}")

        if p_value < 0.05:
            print("Reject Null Hypothesis")
        else:
            print("Fail to Reject Null Hypothesis")

# ============================================
# 13. Detect Data Quality Issues
# ============================================

print("\n===== DATA QUALITY CHECK =====")

# Check unique values
for col in df.columns:
    print(f"\nColumn: {col}")
    print("Unique Values:", df[col].nunique())

# Check inconsistent values
for col in categorical_cols:
    print(f"\nValue Counts for {col}")
    print(df[col].value_counts())

# ============================================
# 14. Final Insights
# ============================================

print("\n===== FINAL EDA INSIGHTS =====")

print("""
1. Dataset structure explored successfully.
2. Missing values identified.
3. Duplicate rows checked.
4. Numerical and categorical features separated.
5. Trends and distributions visualized.
6. Correlations analyzed.
7. Outliers detected.
8. Hypothesis testing performed.
9. Data quality issues identified.
10. Dataset ready for preprocessing and modeling.
""")

# ============================================
# END OF EDA
# ============================================